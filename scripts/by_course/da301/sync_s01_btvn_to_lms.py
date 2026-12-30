# -*- coding: utf-8 -*-
"""
sync_s01_btvn_to_lms.py
================================================================================
Đồng bộ và cập nhật lại toàn bộ 15 Bài tập về nhà (BTVN) của Session 01 môn DA301
lên hệ thống LMS (Course ID: 6af53721cb04c964ce4d75f6) thông qua công cụ lms_update_homework.

Cập nhật đầy đủ:
- Tiêu đề (title) chuẩn hóa.
- Đề bài (description) chứa đầy đủ bối cảnh, bảng dữ liệu mẫu trích xuất, và Control Totals.
- Hướng dẫn nộp bài (tutorial).
- Tiêu chí đánh giá (gradingCriteria - 100% Bullet List).
- Độ khó (difficultyLevel: EASY -> EXCELLENT) và thời gian làm bài (expectedTime: 45/60 phút).
- Định dạng markdown.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import json
import time
import ssl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding='utf-8')

COURSE_ID = "6af53721cb04c964ce4d75f6"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
TOKEN = os.environ.get("LMS_TOKEN", "")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def call_mcp(tool_name, arguments, retries=5):
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments
        }
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')

    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=HEADERS, method="POST")
            with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
                resp_json = json.loads(resp.read().decode("utf-8"))
                if "result" in resp_json and not resp_json.get("result", {}).get("isError"):
                    return resp_json["result"]
                else:
                    print(f"  [Attempt {attempt}] MCP error response: {resp_json}")
        except urllib.error.HTTPError as e:
            print(f"  [Attempt {attempt}] HTTP Error {e.code}: {e.reason}")
            if e.code == 429:
                time.sleep(3.0 * attempt)
        except Exception as e:
            print(f"  [Attempt {attempt}] Error: {e}")
        time.sleep(1.5 * attempt)
    return None

def main():
    payload_file = str(REPO_ROOT / "scripts/by_course/da301/s01_btvn_payloads.json")
    if not os.path.exists(payload_file):
        print(f"Error: Payload file {payload_file} does not exist!")
        sys.exit(1)

    with open(payload_file, "r", encoding="utf-8") as f:
        payloads = json.load(f)

    print(f"Bắt đầu đẩy {len(payloads)} bài BTVN Session 01 môn DA301 lên LMS...")

    success_count = 0
    fail_count = 0

    for idx, (fname, p) in enumerate(payloads.items(), start=1):
        hw_id = p["homeworkId"]
        title = p["title"]
        diff = p["difficultyLevel"]
        exp_time = p["expectedTime"]

        print(f"\n[{idx}/15] Đang cập nhật {fname} (ID: {hw_id}) | Mức: {diff} | Thời gian: {exp_time}p...")

        res = call_mcp("lms_update_homework", p)
        if res:
            res_content = res.get("content", [{}])[0].get("text", "")
            print(f"  -> Thành công: {res_content}")
            success_count += 1
        else:
            print(f"  -> [FAILED] Thất bại khi cập nhật homeworkId: {hw_id}")
            fail_count += 1

        time.sleep(0.5)

    print("\n=======================================================")
    print(f"KẾT QUẢ ĐỒNG BỘ BTVN SESSION 01 LÊN LMS:")
    print(f"  - Thành công: {success_count}/{len(payloads)}")
    print(f"  - Thất bại:   {fail_count}/{len(payloads)}")
    print("=======================================================")

    # Xác thực lại trên LMS bằng lms_get_course_outline
    print("\nĐang kiểm tra lại dữ liệu trên LMS (lms_get_course_outline)...")
    outline_res = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    if outline_res:
        outline_text = outline_res.get("content", [{}])[0].get("text", "")
        outline_data = json.loads(outline_text)
        s1 = outline_data["sessions"][1]
        hw_list = s1.get("homeworks", [])
        print(f"LMS Session: {s1['name']} | Số lượng BTVN hiện có: {len(hw_list)}")
        print("Danh sách BTVN trên LMS:")
        for h in hw_list:
            print(f"  • [{h.get('id')}] {h.get('title')}")

if __name__ == "__main__":
    main()

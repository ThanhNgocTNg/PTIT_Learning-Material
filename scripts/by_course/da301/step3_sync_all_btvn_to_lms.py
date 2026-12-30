# -*- coding: utf-8 -*-
"""
step3_sync_all_btvn_to_lms.py
================================================================================
Đồng bộ toàn bộ 225 Bài tập về nhà (BTVN) đã đính kèm link Google Drive & Google Sheets
Dataset của 15 Sessions môn DA301 lên hệ thống LMS (Course ID: 6af53721cb04c964ce4d75f6).
- Bài đã tồn tại trên LMS: gọi lms_update_homework (ghi đè nội dung mới, không tạo trùng).
- Bài chưa có trên LMS (ví dụ Session 08 / Session 15): gọi lms_add_homework.
- Cuối cùng gọi lms_get_course_outline để đối soát xác nhận 100%.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import glob
import json
import time
import ssl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding="utf-8")

COURSE_ID = "6af53721cb04c964ce4d75f6"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
TOKEN = os.environ.get("LMS_TOKEN", "")
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")

LEVEL_MAP = {
    "M1": ("EASY", 45),
    "M2": ("MEDIUM", 45),
    "M3": ("FAIR", 60),
    "M4": ("GOOD", 60),
    "M5": ("EXCELLENT", 60),
}

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


def call_mcp(tool_name, arguments, retries=6):
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments
        }
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")

    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=HEADERS, method="POST")
            with urllib.request.urlopen(req, timeout=35, context=ctx) as resp:
                resp_json = json.loads(resp.read().decode("utf-8"))
                if "result" in resp_json and not resp_json.get("result", {}).get("isError"):
                    return resp_json["result"]
                print(f"  [Attempt {attempt}] MCP error: {resp_json}", flush=True)
        except urllib.error.HTTPError as e:
            print(f"  [Attempt {attempt}] HTTP {e.code}: {e.reason}", flush=True)
            if e.code == 429:
                time.sleep(3.0 * attempt)
        except Exception as e:
            print(f"  [Attempt {attempt}] Error: {e}", flush=True)
        time.sleep(1.2 * attempt)
    return None


def parse_btvn(content, filename):
    lines = content.strip().split("\n")
    title = lines[0].lstrip("#").strip()

    sections = re.split(r"\n(?=##\s+)", content)
    desc_parts = [sections[0]] if sections else [content]
    rubric = ""
    tutorial = ""

    for sec in sections[1:]:
        header = sec.strip().split("\n")[0].lower()
        if "tiêu chí đánh giá" in header or "rubric" in header:
            rubric = sec.strip()
        elif "hướng dẫn nộp" in header or "yêu cầu nộp" in header or "hướng dẫn thực hiện và nộp" in header:
            tutorial = sec.strip()
        else:
            desc_parts.append(sec.strip())

    description = "\n\n".join(desc_parts)
    assert "drive.google.com" in description and "docs.google.com/spreadsheets" in description, (
        f"Missing Google Drive / Sheets link in {filename} description!"
    )

    m_match = re.search(r"_(M[1-5])_", filename)
    m_key = m_match.group(1) if m_match else "M1"
    diff, exp_time = LEVEL_MAP[m_key]

    return {
        "title": title[:200],
        "description": description,
        "tutorial": tutorial or "Sinh viên hoàn thành bài làm và nộp đúng thời hạn quy định trên hệ thống LMS.",
        "gradingCriteria": rubric or "Đánh giá theo thang điểm 10.0 theo đúng chuẩn đầu ra.",
        "difficultyLevel": diff,
        "expectedTime": exp_time,
        "format": "markdown"
    }


def main():
    print("Đang lấy cấu trúc khóa học DA301 hiện tại trên LMS...", flush=True)
    outline_res = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    if not outline_res:
        print("Không thể lấy outline khóa học từ LMS!", flush=True)
        sys.exit(1)

    outline = json.loads(outline_res["content"][0]["text"])
    lms_sessions = [s for s in outline["sessions"] if s.get("name", "").startswith("Session")]
    local_sessions = sorted([
        d for d in os.listdir(BASE_DIR)
        if os.path.isdir(os.path.join(BASE_DIR, d)) and d.startswith("Session")
    ])
    assert len(lms_sessions) == 15 and len(local_sessions) == 15

    updated_cnt = 0
    added_cnt = 0
    failed_cnt = 0

    for idx, local_s_name in enumerate(local_sessions):
        lms_s = lms_sessions[idx]
        session_id = lms_s["id"]
        existing_map = {hw["title"].strip(): hw["id"] for hw in lms_s.get("homeworks", [])}

        btvn_files = sorted(glob.glob(os.path.join(BASE_DIR, local_s_name, "BTVN", "*.md")))
        print(f"\n--- Đồng bộ {local_s_name[:10]} (LMS ID: {session_id}, hiện có: {len(existing_map)} BTVN) ---", flush=True)

        for bf in btvn_files:
            fname = os.path.basename(bf)
            with open(bf, "r", encoding="utf-8") as f:
                content = f.read()

            parsed = parse_btvn(content, fname)
            title = parsed["title"]

            if title in existing_map:
                hw_id = existing_map[title]
                args = {"homeworkId": hw_id, **parsed}
                res = call_mcp("lms_update_homework", args)
                if res:
                    updated_cnt += 1
                else:
                    print(f"  [FAIL UPDATE] {fname} ({hw_id})", flush=True)
                    failed_cnt += 1
            else:
                args = {"sessionId": session_id, **parsed}
                res = call_mcp("lms_add_homework", args)
                if res:
                    added_cnt += 1
                else:
                    print(f"  [FAIL ADD] {fname} (session {session_id})", flush=True)
                    failed_cnt += 1

            time.sleep(0.25)

        print(f"  -> Hoàn tất {local_s_name[:10]} (Tổng cập nhật: {updated_cnt}, Thêm mới: {added_cnt}, Lỗi: {failed_cnt})", flush=True)

    print("\n======================================================================")
    print(f"TỔNG KẾT ĐỒNG BỘ LMS TOÀN MÔN DA301:")
    print(f"  • Đã cập nhật (lms_update_homework): {updated_cnt}")
    print(f"  • Đã tạo mới  (lms_add_homework):    {added_cnt}")
    print(f"  • Lỗi thất bại:                      {failed_cnt}")
    print("======================================================================")

    # Final verification
    verify_res = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    if verify_res:
        v_outline = json.loads(verify_res["content"][0]["text"])
        v_sessions = [s for s in v_outline["sessions"] if s.get("name", "").startswith("Session")]
        tot_lms_hw = sum(len(s.get("homeworks", [])) for s in v_sessions)
        print(f"\n[VERIFY] Tổng số BTVN hiện có trên LMS qua 15 Sessions: {tot_lms_hw}/225")
        for s in v_sessions:
            print(f"  • {s['name']}: {len(s.get('homeworks', []))}/15 BTVN")


if __name__ == "__main__":
    main()

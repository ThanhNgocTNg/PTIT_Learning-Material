# -*- coding: utf-8 -*-
"""
sync_v2_to_lms.py
================================================================================
Đồng bộ các nội dung cập nhật V2 (Granular DA tasks, Distinct Enterprises) lên LMS:
1. Cập nhật 15 Bài thực hành cấp buổi (lms_update_practice) với nội dung V2 sạch.
2. Cập nhật 9 Bài đọc hướng dẫn thực hành cấp bài học (lms_set_lesson_reading) cho 9 buổi TH/Thi.
3. Cập nhật 35 Bài tập về nhà (lms_update_homework) cho S02, S04, S06, S08, S09, S11, S13.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import json
import time
import re
import ssl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding='utf-8')

COURSE_ID = "6af53721cb04c964ce4d75f6"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
TOKEN = os.environ.get("LMS_TOKEN", "")

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

def call_mcp(tool_name, arguments, retries=5):
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments}
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=HEADERS, method="POST")
            with urllib.request.urlopen(req, context=ctx, timeout=60) as resp:
                body = resp.read().decode('utf-8')
                parsed = json.loads(body)
                if "error" in parsed:
                    raise RuntimeError(f"MCP error: {parsed['error']}")
                result = parsed.get("result", {})
                content = result.get("content", [])
                if content and content[0].get("type") == "text":
                    raw_text = content[0].get("text", "")
                    try:
                        return json.loads(raw_text)
                    except:
                        return raw_text
                return result
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_t = attempt * 3
                print(f"   [Rate limit 429] Tạm dừng {wait_t}s...")
                time.sleep(wait_t)
            else:
                if attempt == retries:
                    raise
                time.sleep(1.5 * attempt)
        except Exception as e:
            if attempt == retries:
                raise
            time.sleep(1.5 * attempt)

def clean_practical_lab(content):
    """Làm sạch Practical Lab: Cắt bỏ Rubric và nhãn thừa cho LMS."""
    # Cắt bỏ phần Rubric nếu có
    for rub_header in ["## 8. Tiêu chí đánh giá sản phẩm (Rubric)", "## 7. Tiêu chí đánh giá sản phẩm (Rubric)", "## 6. Tiêu chí đánh giá sản phẩm (Rubric)", "## Tiêu chí đánh giá sản phẩm (Rubric)"]:
        if rub_header in content:
            content = content.split(rub_header)[0]
            break
        
    # Loại bỏ nhãn thời lượng / điểm thừa
    content = re.sub(r'\(4 TASKS BẮT BUỘC\)', '', content)
    content = re.sub(r'\(15 phút - 2\.5 Điểm\)', '', content)
    content = re.sub(r'\(30 phút - 2\.5 Điểm\)', '', content)
    content = re.sub(r'\(45 phút - 2\.5 Điểm\)', '', content)
    return content.strip()

def parse_btvn_file(filepath):
    """Phân tách file BTVN thành description, tutorial, gradingCriteria."""
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()

    title_m = re.search(r'^#\s*(.+)$', text, re.MULTILINE)
    title = title_m.group(1).strip() if title_m else "Bài tập về nhà"

    time_m = re.search(r'tối đa\s*(\d+)\s*phút', text)
    expected_time = int(time_m.group(1)) if time_m else 45

    desc = ""
    tut = ""
    rubric = ""

    desc_m = re.search(r'(## 2\. Bối cảnh nghiệp vụ.+?)(?=## 4\. Nhiệm vụ thực hành chi tiết|## 5\. Yêu cầu sản phẩm bàn giao|\Z)', text, re.DOTALL)
    if desc_m:
        desc = desc_m.group(1).strip()

    tut_m = re.search(r'(## 4\. Nhiệm vụ thực hành chi tiết.+?)(?=## 7\. Tiêu chí đánh giá sản phẩm \(Rubric\)|\Z)', text, re.DOTALL)
    if tut_m:
        tut = tut_m.group(1).strip()

    rub_m = re.search(r'(## 7\. Tiêu chí đánh giá sản phẩm \(Rubric\).+)', text, re.DOTALL)
    if rub_m:
        rubric = rub_m.group(1).strip()

    return title, expected_time, desc, tut, rubric

def main():
    print("=" * 80)
    print("BẮT ĐẦU ĐỒNG BỘ TOÀN DIỆN NỘI DUNG V2 LÊN HỆ THỐNG LMS (COURSE ID: {})".format(COURSE_ID))
    print("=" * 80)

    # 1. LẤY COURSE OUTLINE HIỆN TẠI
    print("\n[BƯỚC 1] Lấy cấu trúc chi tiết khóa học từ LMS...")
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    sessions = outline.get("sessions", [])
    print(f" -> Đã lấy thành công {len(sessions)} buổi học từ LMS.")

    disk_sessions = sorted([d for d in os.listdir(BASE_COURSE_DIR) if os.path.isdir(os.path.join(BASE_COURSE_DIR, d)) and d.startswith("Session")])

    # 2. CẬP NHẬT 15 BÀI THỰC HÀNH CẤP BUỔI (lms_update_practice)
    print("\n[BƯỚC 2] Cập nhật 15 Bài thực hành cấp buổi (lms_update_practice)...")
    for s in sessions:
        pos = s["position"]
        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder)
        p_file = os.path.join(s_dir, f"DA301_S{pos:02d}_Practical_Lab.md")

        if not os.path.exists(p_file):
            print(f" ⚠️ Không tìm thấy file {p_file}")
            continue

        with open(p_file, 'r', encoding='utf-8') as fp:
            p_content = clean_practical_lab(fp.read())

        practices = s.get("practices", [])
        if practices:
            block_id = practices[0]["id"]
            p_title = practices[0]["title"]
            print(f" -> Cập nhật Practice Session {pos:02d} (Block ID: {block_id})...")
            res = call_mcp("lms_update_practice", {
                "blockId": block_id,
                "title": p_title,
                "content": p_content,
                "format": "markdown",
                "isRequired": True,
                "submissionType": "LINK"
            })
            print(f"    ✅ Session {pos:02d}: Cập nhật Practice thành công.")
            time.sleep(0.4)

    # 3. CẬP NHẬT 9 BÀI ĐỌC HƯỚNG DẪN THỰC HÀNH CẤP BÀI HỌC (lms_set_lesson_reading)
    print("\n[BƯỚC 3] Cập nhật 9 Bài đọc Hướng dẫn Thực hành cấp bài học...")
    th_positions = [2, 4, 6, 8, 9, 11, 13, 14, 15]
    for s in sessions:
        pos = s["position"]
        if pos not in th_positions:
            continue

        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder)
        p_file = os.path.join(s_dir, f"DA301_S{pos:02d}_Practical_Lab.md")

        with open(p_file, 'r', encoding='utf-8') as fp:
            p_content = clean_practical_lab(fp.read())

        lessons = s.get("lessons", [])
        if lessons:
            lesson_id = lessons[0]["id"]
            print(f" -> Cập nhật Hướng dẫn Thực hành Lesson S{pos:02d}_L01 (Lesson ID: {lesson_id})...")
            res = call_mcp("lms_set_lesson_reading", {
                "lessonId": lesson_id,
                "content": p_content,
                "format": "markdown",
                "questions": []
            })
            print(f"    ✅ Lesson S{pos:02d}_L01: Cập nhật thành công.")
            time.sleep(0.4)

    # 4. CẬP NHẬT 35 BTVN CHO CÁC SESSION CÓ DOANH NGHIỆP MỚI (lms_update_homework)
    print("\n[BƯỚC 4] Cập nhật 35 BTVN cho các Session đổi doanh nghiệp (S02, S04, S06, S08, S09, S11, S13)...")
    target_sessions = [2, 4, 6, 8, 9, 11, 13]
    level_map = {0: "EASY", 1: "MEDIUM", 2: "FAIR", 3: "GOOD", 4: "EXCELLENT"}
    m_keys = ["M1", "M2", "M3", "M4", "M5"]

    for s in sessions:
        pos = s["position"]
        if pos not in target_sessions:
            continue

        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder)
        btvn_dir = os.path.join(s_dir, "BTVN")
        homeworks = s.get("homeworks", [])

        # Sắp xếp homeworks theo position
        sorted_hw = sorted(homeworks, key=lambda x: x.get("position", 0))

        for idx, hw in enumerate(sorted_hw):
            hw_id = hw["id"]
            m_key = m_keys[idx]
            diff = level_map[idx]
            fname = f"DA301_S{pos:02d}_BTVN_{m_key}_BT1.md"
            fpath = os.path.join(btvn_dir, fname)

            if not os.path.exists(fpath):
                print(f" ⚠️ Không tìm thấy file {fpath}")
                continue

            title, exp_time, desc, tut, rubric = parse_btvn_file(fpath)
            print(f" -> Cập nhật BTVN S{pos:02d}_{m_key} [{diff}] (HW ID: {hw_id})...")
            res = call_mcp("lms_update_homework", {
                "homeworkId": hw_id,
                "title": title,
                "description": desc,
                "expectedTime": exp_time,
                "difficultyLevel": diff,
                "gradingCriteria": rubric,
                "tutorial": tut,
                "format": "markdown"
            })
            print(f"    ✅ S{pos:02d}_{m_key}: Cập nhật BTVN thành công.")
            time.sleep(0.3)

    print("\n" + "=" * 80)
    print("🟢 HOÀN TẤT ĐỒNG BỘ NỘI DUNG V2 LÊN LMS!")
    print("=" * 80)

if __name__ == "__main__":
    main()


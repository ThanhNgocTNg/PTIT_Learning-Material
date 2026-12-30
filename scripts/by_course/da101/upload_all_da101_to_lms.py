# -*- coding: utf-8 -*-
"""
upload_all_da101_to_lms.py
================================================================================
Kịch bản tự động hóa toàn diện đẩy toàn bộ học liệu DA101 lên hệ thống LMS:
1. Lấy cấu trúc 14 Buổi học (Sessions) và 24 Bài học (Lessons) đã tạo trên LMS.
2. Đồng bộ 17 Bài đọc (Reading) & Câu hỏi tự luận (Essay questions: type=TEXT, points=10.0).
3. Tạo và gắn 17 Bộ đề Lesson Quiz (16 cột phẳng) vào từng bài học lý thuyết.
4. Tạo 14 Ngân hàng Exit Quiz (14 cột phẳng, 45 câu/buổi) vào kho đề LMS.
5. Đẩy 14 Bài thực hành cấp buổi (lms_add_practice) đã làm sạch (cắt bỏ Rubric & nhãn thừa).
6. Đẩy 210 Bài tập về nhà (lms_add_homework) phân cấp độ EASY -> EXCELLENT (15 bài/buổi).
7. Kiểm toán và xác nhận hoàn tất bằng lms_get_course_outline & lms_check_course.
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
import glob
import ssl
import openpyxl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding='utf-8')

# CẤU HÌNH HỆ THỐNG
COURSE_ID = "6aad09bcf00919310d3f136d"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"
TOKEN = os.environ.get("LMS_TOKEN", "")

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS_BASE = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def call_mcp(tool_name, arguments, retries=5):
    """Gọi tool MCP qua API Gateway của LMS."""
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments}
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    headers = {
        **HEADERS_BASE,
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"
    }
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=headers, method="POST")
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
                    except Exception:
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

def parse_essay_file(filepath):
    """Trích xuất 3 câu hỏi tự luận thành format câu hỏi TEXT của LMS."""
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()

    parts = re.split(r'(?=###\s*Câu\s*\d)', text)
    lms_questions = []
    for p in parts[1:]:
        p = p.strip()
        title_m = re.match(r'(###\s*Câu\s*\d:[^\n]+)', p)
        q_title = title_m.group(1).strip() if title_m else '### Câu hỏi'
        q_m = re.search(r'\*\*Câu hỏi:\*\*\s*(.+?)(?=\*\*Câu trả lời:\*\*|\Z)', p, re.DOTALL)
        q_text = q_m.group(1).strip() if q_m else ''
        a_m = re.search(r'\*\*Câu trả lời:\*\*\s*(.+)', p, re.DOTALL)
        a_text = a_m.group(1).strip() if a_m else ''
        lms_questions.append({
            'type': 'TEXT',
            'points': 10.0,
            'content': f'{q_title}\n\n{q_text}',
            'options': [{'content': a_text, 'isCorrect': True}]
        })
    return lms_questions

def clean_practical_lab(content):
    """Cắt bỏ phần Rubric và loại bỏ nhãn thừa theo chuẩn LMS."""
    parts = re.split(r'\n(?=##\s+.*(?:tiêu chí đánh giá|rubric))', content, flags=re.IGNORECASE)
    cleaned = parts[0].strip()
    cleaned = re.sub(r'##\s*\(\d+\s*TASKS\s*BẮT\s*BUỘC\)', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'\(\d+\s*TASKS\s*BẮT\s*BUỘC\)', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'###\s*\(\d+\s*phút\s*-\s*[\d\.]+\s*Điểm\)', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'\(\d+\s*phút\s*-\s*[\d\.]+\s*Điểm\)', '', cleaned, flags=re.IGNORECASE)
    return cleaned.strip()

def parse_btvn(content, filename):
    """Phân rã tệp BTVN thành description, rubric, tutorial theo chuẩn LMS."""
    lines = content.strip().split('\n')
    title = lines[0].lstrip('#').strip()

    sections = re.split(r'\n(?=##\s+)', content)
    rubric = ''
    tutorial = ''
    desc_parts = [sections[0]] if sections else [content]

    for sec in sections[1:]:
        header = sec.strip().split('\n')[0].lower()
        if 'tiêu chí đánh giá' in header or 'rubric' in header:
            rubric = sec.strip()
        elif 'quy định nộp' in header or 'yêu cầu sản phẩm' in header or 'hướng dẫn' in header:
            tutorial = (tutorial + '\n\n' + sec.strip()).strip()
        else:
            desc_parts.append(sec.strip())

    description = '\n\n'.join(desc_parts)

    diff = 'EASY'
    time_min = 45
    if '_M2_' in filename:
        diff = 'MEDIUM'
        time_min = 45
    elif '_M3_' in filename:
        diff = 'FAIR'
        time_min = 60
    elif '_M4_' in filename:
        diff = 'GOOD'
        time_min = 60
    elif '_M5_' in filename:
        diff = 'EXCELLENT'
        time_min = 60

    return {
        'title': title[:200],
        'description': description,
        'gradingCriteria': rubric or 'Đánh giá theo thang điểm 100 theo đúng chuẩn đầu ra môn học.',
        'tutorial': tutorial or 'Sinh viên hoàn thành đầy đủ bài làm và nộp đúng hạn quy định.',
        'difficultyLevel': diff,
        'expectedTime': time_min
    }

def parse_lesson_quiz(filepath):
    """Đọc file Lesson Quiz (16 cột phẳng)."""
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb['Template Import Quiz']
    questions = []
    for r in range(2, ws.max_row + 1):
        q_content = ws.cell(r, 1).value
        if not q_content:
            continue
        ic = str(ws.cell(r, 16).value or '').strip()
        opts = [
            {'content': str(ws.cell(r, 4).value or '').strip(), 'isCorrect': ic == '1'},
            {'content': str(ws.cell(r, 5).value or '').strip(), 'isCorrect': ic == '2'},
            {'content': str(ws.cell(r, 6).value or '').strip(), 'isCorrect': ic == '3'},
            {'content': str(ws.cell(r, 7).value or '').strip(), 'isCorrect': ic == '4'},
        ]
        questions.append({
            'content': str(q_content).strip(),
            'type': 'SINGLE_CHOICE',
            'points': 1,
            'options': opts
        })
    return questions

def parse_exit_quiz(filepath):
    """Đọc file Exit Quiz (14 cột phẳng, 45 câu/ngân hàng)."""
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb['Template Import Quiz']
    questions = []
    for r in range(2, ws.max_row + 1):
        q_content = ws.cell(r, 1).value
        if not q_content:
            continue
        ic = str(ws.cell(r, 10).value or '').strip()
        opts = [
            {'content': str(ws.cell(r, 6).value or '').strip(), 'isCorrect': ic == '1'},
            {'content': str(ws.cell(r, 7).value or '').strip(), 'isCorrect': ic == '2'},
            {'content': str(ws.cell(r, 8).value or '').strip(), 'isCorrect': ic == '3'},
            {'content': str(ws.cell(r, 9).value or '').strip(), 'isCorrect': ic == '4'},
        ]
        questions.append({
            'content': str(q_content).strip(),
            'type': 'SINGLE_CHOICE',
            'points': 1,
            'options': opts
        })
    return questions

def get_existing_quizzes():
    """Lấy danh sách Quiz DA101 đã tạo trên LMS để tránh tạo trùng."""
    quizzes = {}
    url = f"{STAFF_API}/quizzes?search=DA101&limit=200"
    req = urllib.request.Request(url, headers=HEADERS_BASE)
    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            for item in data.get('data', {}).get('items', []):
                quizzes[item.get('title')] = item.get('id')
    except Exception as e:
        print(f"  [Warning] Không thể lấy danh sách quiz: {e}")
    return quizzes

def create_quiz_on_lms(title, questions, existing_quizzes):
    """Tạo bộ đề Quiz trên LMS."""
    if title in existing_quizzes:
        return existing_quizzes[title]

    payload = {
        'title': title,
        'passThreshold': 80,
        'maxAttempts': 3,
        'questions': questions
    }
    url = f"{STAFF_API}/quizzes"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
        headers={**HEADERS_BASE, "Content-Type": "application/json"},
        method='POST'
    )
    for attempt in range(1, 4):
        try:
            with urllib.request.urlopen(req, context=ctx, timeout=45) as resp:
                res_data = json.loads(resp.read().decode('utf-8'))
                quiz_id = res_data.get('data', {}).get('id') or res_data.get('id')
                existing_quizzes[title] = quiz_id
                return quiz_id
        except Exception as e:
            if attempt == 3:
                print(f"  ❌ Lỗi tạo quiz '{title}': {e}")
                return None
            time.sleep(2)

def attach_quiz_to_lesson(lesson_id, quiz_id):
    """Gắn quizId vào Lesson."""
    payload = {"quizId": quiz_id}
    data_bytes = json.dumps(payload).encode('utf-8')
    url = f"{STAFF_API}/lessons/{lesson_id}"
    try:
        req = urllib.request.Request(
            url,
            data=data_bytes,
            headers={**HEADERS_BASE, "Content-Type": "application/json"},
            method="PUT"
        )
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            return resp.status == 200
    except Exception as e:
        print(f"  [Warning] Lỗi gắn quiz vào lesson {lesson_id}: {e}")
        return False

def main():
    print("=" * 80)
    print("🚀 BẮT ĐẦU QUY TRÌNH ĐẨY HỌC LIỆU MÔN DA101 LÊN HỆ THỐNG LMS")
    print("=" * 80)

    # 1. LẤY CẤU TRÚC HIỆN CÓ TRÊN LMS
    print("\n[BƯỚC 1] Lấy cấu trúc khóa học hiện tại trên LMS...")
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    existing_sessions = {s["position"]: s for s in outline.get("sessions", [])}
    print(f" -> Đã có {len(existing_sessions)}/14 Sessions trên LMS.")

    session_id_map = {}
    lesson_id_map = {}
    session_practices = {}
    session_homeworks = {}

    for pos, s in existing_sessions.items():
        session_id_map[pos] = s["id"]
        session_practices[pos] = [p.get("title", "").strip().lower() for p in s.get("practices", [])]
        session_homeworks[pos] = [h.get("title", "").strip().lower() for h in s.get("homeworks", [])]
        for l_idx, l in enumerate(s.get("lessons", []), 1):
            lesson_id_map[(pos, l_idx)] = l["id"]

    disk_sessions = sorted([d for d in os.listdir(BASE_COURSE_DIR) if os.path.isdir(os.path.join(BASE_COURSE_DIR, d)) and d.startswith("Session")])

    # 2. ĐỒNG BỘ BÀI ĐỌC & CÂU HỎI ESSAY (TEXT) CHO CÁC BÀI HỌC LÝ THUYẾT
    print("\n[BƯỚC 2] Đồng bộ Bài đọc & Câu hỏi Essay (type: TEXT) vào 17 bài học lý thuyết...")
    theory_sessions = [1, 2, 4, 6, 9, 10, 12]

    for pos in theory_sessions:
        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder, "Bai_Doc")
        readings = sorted(glob.glob(os.path.join(s_dir, "*_Reading.md")))

        for l_idx, r_file in enumerate(readings, 1):
            l_id = lesson_id_map.get((pos, l_idx))
            if not l_id:
                print(f"  ❌ Không tìm thấy lessonId cho S{pos:02d}_L{l_idx:02d}")
                continue

            e_file = r_file.replace("_Reading.md", "_Essay.md")
            with open(r_file, 'r', encoding='utf-8') as fp:
                reading_content = fp.read()

            lms_questions = parse_essay_file(e_file) if os.path.exists(e_file) else []

            print(f" -> [S{pos:02d}_L{l_idx:02d}] Đẩy Bài đọc ({len(reading_content):,} ký tự) & {len(lms_questions)} câu Essay...")
            res_r = call_mcp("lms_set_lesson_reading", {
                "lessonId": l_id,
                "content": reading_content,
                "format": "markdown",
                "questions": lms_questions
            })
            print(f"    ✅ Thành công S{pos:02d}_L{l_idx:02d}!")
            time.sleep(0.3)

    # 3. ĐẨY 17 BỘ ĐỀ LESSON QUIZ VÀ GẮN VÀO BÀI HỌC
    print("\n[BƯỚC 3] Đẩy 17 Bộ đề Lesson Quiz và gắn vào bài học...")
    existing_quizzes = get_existing_quizzes()
    print(f" -> Quizzes hiện có trên LMS: {len(existing_quizzes)}")

    for pos in theory_sessions:
        s_folder = disk_sessions[pos - 1]
        s_dir = os.path.join(BASE_COURSE_DIR, s_folder, "Quiz")
        l_quizzes = sorted(glob.glob(os.path.join(s_dir, "*_L*_Quiz.xlsx")))

        for l_idx, q_file in enumerate(l_quizzes, 1):
            l_id = lesson_id_map.get((pos, l_idx))
            q_title = f"[DA101] S{pos:02d}_L{l_idx:02d} - Lesson Quiz"

            if q_title in existing_quizzes:
                quiz_id = existing_quizzes[q_title]
                print(f" -> Quiz đã có: '{q_title}' (ID: {quiz_id})")
            else:
                questions = parse_lesson_quiz(q_file)
                quiz_id = create_quiz_on_lms(q_title, questions, existing_quizzes)
                print(f" -> Tạo Quiz mới: '{q_title}' -> ID: {quiz_id}")

            if quiz_id and l_id:
                attached = attach_quiz_to_lesson(l_id, quiz_id)
                if attached:
                    print(f"    ✅ Đã gắn Quiz vào Lesson S{pos:02d}_L{l_idx:02d}")
            time.sleep(0.3)

    # 4. ĐẨY 14 NGÂN HÀNG EXIT QUIZ 45 CÂU VÀO KHO ĐỀ LMS
    print("\n[BƯỚC 4] Đẩy 14 Ngân hàng Exit Quiz (45 câu/buổi) vào kho đề LMS...")
    for pos in range(1, 15):
        s_folder = disk_sessions[pos - 1]
        exit_file = os.path.join(BASE_COURSE_DIR, s_folder, "Quiz", f"DA101_S{pos:02d}_Exit_Quiz.xlsx")
        exit_title = f"[DA101] Session {pos:02d} - Exit Quiz (Ngân hàng 45 câu)"

        if exit_title in existing_quizzes:
            print(f" -> Exit Quiz Session {pos:02d}: Đã có trên LMS (ID: {existing_quizzes[exit_title]})")
        else:
            exit_questions = parse_exit_quiz(exit_file)
            q_id = create_quiz_on_lms(exit_title, exit_questions, existing_quizzes)
            print(f" -> Exit Quiz Session {pos:02d}: Tạo thành công ID {q_id} ({len(exit_questions)} câu)")
            time.sleep(0.3)

    # 5. ĐẨY 14 BÀI THỰC HÀNH CẤP BUỔI (lms_add_practice)
    print("\n[BƯỚC 5] Đẩy 14 Bài thực hành bắt buộc cấp buổi (lms_add_practice)...")
    for pos in range(1, 15):
        s_id = session_id_map[pos]
        s_folder = disk_sessions[pos - 1]
        p_file = os.path.join(BASE_COURSE_DIR, s_folder, "BTTH", f"DA101_S{pos:02d}_Practical_Lab.md")
        s_name = disk_sessions[pos - 1].split("-")[-1].strip()
        pr_title = f"Bài tập thực hành: {s_name}"

        existing_prs = session_practices.get(pos, [])
        if any(pr_title.lower() in p or p in pr_title.lower() for p in existing_prs):
            print(f" -> Session {pos:02d}: Bài thực hành đã tồn tại, bỏ qua.")
        else:
            with open(p_file, 'r', encoding='utf-8') as fp:
                p_content = clean_practical_lab(fp.read())

            print(f" -> Session {pos:02d}: Đang đẩy Bài thực hành '{pr_title}'...")
            res_p = call_mcp("lms_add_practice", {
                "sessionId": s_id,
                "title": pr_title,
                "content": p_content,
                "format": "markdown",
                "submissionType": "LINK",
                "isRequired": True
            })
            print(f"    ✅ Đã đẩy Bài thực hành Session {pos:02d} thành công!")
            session_practices[pos].append(pr_title.lower())
            time.sleep(0.4)

    # 6. ĐẨY 210 BÀI TẬP VỀ NHÀ (lms_add_homework - 15 bài/buổi)
    print("\n[BƯỚC 6] Đẩy 210 Bài tập về nhà (BTVN LMS - 15 bài/buổi)...")
    total_hw_uploaded = 0
    for pos in range(1, 15):
        s_id = session_id_map[pos]
        s_folder = disk_sessions[pos - 1]
        btvn_dir = os.path.join(BASE_COURSE_DIR, s_folder, "BTVN")
        existing_hws = session_homeworks.get(pos, [])

        btvn_files = sorted(os.listdir(btvn_dir))
        print(f"\n📂 [Session {pos:02d}] Rà soát {len(btvn_files)} file BTVN...")

        for bf in btvn_files:
            if not bf.endswith(".md"):
                continue
            bf_path = os.path.join(btvn_dir, bf)
            with open(bf_path, 'r', encoding='utf-8') as fp:
                hw_raw = fp.read()

            hw_info = parse_btvn(hw_raw, bf)
            hw_title = hw_info["title"]

            # Kiểm tra bài đã có trên LMS chưa
            if any(hw_title[:30].lower() in h for h in existing_hws):
                print(f"   ⏭️ Bỏ qua (Đã có): {bf}")
                continue

            print(f"   📤 Đẩy BTVN: {bf} [{hw_info['difficultyLevel']}]...")
            res_hw = call_mcp("lms_add_homework", {
                "sessionId": s_id,
                "title": hw_title,
                "description": hw_info["description"],
                "gradingCriteria": hw_info["gradingCriteria"],
                "tutorial": hw_info["tutorial"],
                "expectedTime": hw_info["expectedTime"],
                "difficultyLevel": hw_info["difficultyLevel"],
                "format": "markdown"
            })
            existing_hws.append(hw_title[:30].lower())
            total_hw_uploaded += 1
            time.sleep(0.3)

    # 7. KIỂM TOÁN VÀ ĐỐI CHIẾU TOÀN DIỆN TRÊN LMS
    print("\n" + "=" * 80)
    print("🔍 [BƯỚC 7] KIỂM TOÁN VÀ ĐỐI CHIẾU TOÀN DIỆN HỌC LIỆU TRÊN LMS")
    print("=" * 80)

    final_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    total_sessions = len(final_outline.get("sessions", []))
    total_lessons = sum(len(s.get("lessons", [])) for s in final_outline.get("sessions", []))
    total_practices = sum(len(s.get("practices", [])) for s in final_outline.get("sessions", []))
    total_homeworks = sum(len(s.get("homeworks", [])) for s in final_outline.get("sessions", []))

    print(f"Tổng số Buổi học (Sessions) trên LMS : {total_sessions}/14")
    print(f"Tổng số Bài học (Lessons) trên LMS   : {total_lessons}/24")
    print(f"Tổng số Bài thực hành cấp buổi       : {total_practices}/14")
    print(f"Tổng số Bài tập về nhà (BTVN LMS)    : {total_homeworks}/210")

    # Kiểm tra bằng lms_check_course
    check_res = call_mcp("lms_check_course", {"courseId": COURSE_ID})
    print("\nKết quả lms_check_course:")
    errors = check_res.get("errors", [])
    warnings = check_res.get("warnings", [])

    print(f" - Lỗi nghiêm trọng (Errors) : {len(errors)}")
    for e in errors:
        print(f"   ❌ {e.get('code')}: {e.get('message')}")

    print(f" - Cảnh báo (Warnings)      : {len(warnings)}")
    for w in warnings:
        print(f"   ⚠️ {w.get('code')}: {w.get('message')}")

    if not errors:
        print("\n🟢 KHÓA HỌC DA101 ĐÃ ĐƯỢC ĐỒNG BỘ LÊN LMS HOÀN TOÀN HỢP LỆ VÀ 0 LỖI!")
    else:
        print("\n🔴 CÒN LỖI CẦN XỬ LÝ TRÊN LMS!")

if __name__ == "__main__":
    main()

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import json
import time
import ssl
import openpyxl
import urllib.request
import urllib.error

sys.stdout.reconfigure(encoding='utf-8')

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

def parse_lesson_quiz(filepath):
    """Đọc file Lesson Quiz (16 cột phẳng)."""
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb['Template Import Quiz'] if 'Template Import Quiz' in wb.sheetnames else wb.active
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

def get_existing_quizzes():
    quizzes = {}
    url = f"{STAFF_API}/quizzes?search=DA101&limit=200"
    req = urllib.request.Request(url, headers=HEADERS_BASE, method="GET")
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            items = data.get('data', {}).get('items', []) or data.get('items', []) or []
            for item in items:
                quizzes[item.get('title')] = item.get('id')
    except Exception as e:
        print(f"  [Warning] Không thể lấy danh sách quiz: {e}")
    return quizzes

def create_quiz_on_lms(title, questions, existing_quizzes):
    if title in existing_quizzes:
        return existing_quizzes[title]

    payload = {
        "title": title,
        "questions": questions
    }
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    headers = {**HEADERS_BASE, "Content-Type": "application/json"}
    url = f"{STAFF_API}/quizzes"
    req = urllib.request.Request(url, data=data_bytes, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            res_data = json.loads(resp.read().decode('utf-8'))
            quiz_id = res_data.get('data', {}).get('id') or res_data.get('id')
            existing_quizzes[title] = quiz_id
            return quiz_id
    except urllib.error.HTTPError as e:
        err_msg = e.read().decode('utf-8')
        print(f"  ❌ Lỗi tạo quiz '{title}': HTTP {e.code} - {err_msg}")
        return None
    except Exception as e:
        print(f"  ❌ Lỗi tạo quiz '{title}': {e}")
        return None

def attach_quiz_to_lesson(lesson_id, quiz_id):
    payload = {"quizId": quiz_id}
    data_bytes = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    headers = {**HEADERS_BASE, "Content-Type": "application/json"}
    url = f"{STAFF_API}/lessons/{lesson_id}"
    req = urllib.request.Request(url, data=data_bytes, headers=headers, method="PUT")
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            return resp.status == 200
    except urllib.error.HTTPError as e:
        err_msg = e.read().decode('utf-8')
        print(f"  [Warning] Lỗi gắn quiz vào lesson {lesson_id}: HTTP {e.code} - {err_msg}")
        return False
    except Exception as e:
        print(f"  [Warning] Lỗi gắn quiz vào lesson {lesson_id}: {e}")
        return False

def main():
    print("=" * 80)
    print("🎯 BẮT ĐẦU HOÀN THIỆN ĐẨY HỌC LIỆU DA101 LÊN LMS")
    print("=" * 80)

    # 1. LẤY OUTLINE
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    existing_sessions = {s["position"]: s for s in outline.get("sessions", [])}
    print(f" -> Outline hiện có: {len(existing_sessions)} sessions")

    lesson_id_map = {}
    for pos, s in existing_sessions.items():
        for l_idx, l in enumerate(s.get("lessons", []), 1):
            lesson_id_map[(pos, l_idx)] = l["id"]

    # 2. XỬ LÝ 4 LESSON QUIZZES CÒN LẠI
    print("\n--- BƯỚC 1: Đẩy & gắn 4 Lesson Quizzes còn lại ---")
    existing_quizzes = get_existing_quizzes()
    target_quizzes = [
        (2, 3, "Session 02 - Tổ chức và làm sạch dữ liệu/Quiz/DA101_S02_L03_Quiz.xlsx"),
        (6, 1, "Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_L01_Quiz.xlsx"),
        (6, 2, "Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_L02_Quiz.xlsx"),
        (6, 3, "Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_L03_Quiz.xlsx"),
    ]

    for pos, l_idx, rel_path in target_quizzes:
        q_path = os.path.join(BASE_COURSE_DIR, rel_path)
        q_title = f"[DA101] S{pos:02d}_L{l_idx:02d} - Lesson Quiz"
        l_id = lesson_id_map.get((pos, l_idx))
        print(f"\nProcessing {q_title} -> Lesson ID: {l_id}")
        questions = parse_lesson_quiz(q_path)
        print(f" -> Parsed {len(questions)} questions")
        for q_i, q in enumerate(questions, 1):
            opt_lens = [len(o['content']) for o in q['options']]
            print(f"    Q{q_i}: '{q['content'][:35]}...' | Opt lens: {opt_lens}")

        quiz_id = create_quiz_on_lms(q_title, questions, existing_quizzes)
        print(f" -> Quiz ID: {quiz_id}")
        if quiz_id and l_id:
            attached = attach_quiz_to_lesson(l_id, quiz_id)
            print(f" -> Attached to lesson: {attached}")
        time.sleep(0.5)

    # 3. GẮN READING CHO 7 BÀI THỰC HÀNH (GIẢI QUYẾT LESSON_NO_MATERIAL)
    print("\n--- BƯỚC 2: Gắn tài liệu đọc thực hành cho 7 buổi TH (giải quyết LESSON_NO_MATERIAL) ---")
    practical_sessions = [3, 5, 7, 8, 11, 13, 14]
    disk_sessions = sorted([d for d in os.listdir(BASE_COURSE_DIR) if os.path.isdir(os.path.join(BASE_COURSE_DIR, d)) and d.startswith("Session")])

    for pos in practical_sessions:
        l_id = lesson_id_map.get((pos, 1))
        s_folder = disk_sessions[pos - 1]
        p_file = os.path.join(BASE_COURSE_DIR, s_folder, "BTTH", f"DA101_S{pos:02d}_Practical_Lab.md")
        
        if not os.path.exists(p_file):
            print(f"  ❌ Không tìm thấy BTTH file: {p_file}")
            continue

        with open(p_file, 'r', encoding='utf-8') as fp:
            lab_content = fp.read()

        print(f" -> [Session {pos:02d}] Gắn hướng dẫn thực hành vào Lesson 1 (ID: {l_id}, {len(lab_content):,} chars)...")
        res_r = call_mcp("lms_set_lesson_reading", {
            "lessonId": l_id,
            "content": lab_content,
            "format": "markdown",
            "questions": []
        })
        print(f"    ✅ Thành công gắn reading thực hành S{pos:02d}_L01!")
        time.sleep(0.5)

    # 4. KIỂM TRA TRẠNG THÁI KHÓA HỌC QUA lms_check_course
    print("\n--- BƯỚC 3: Kiểm tra khóa học qua lms_check_course ---")
    chk = call_mcp("lms_check_course", {"courseId": COURSE_ID})
    print("Course Check Result:")
    print(json.dumps(chk, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()

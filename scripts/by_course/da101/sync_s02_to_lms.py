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

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation/Session 02 - Tổ chức và làm sạch dữ liệu")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

HEADERS_BASE = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream"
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
            req = urllib.request.Request(MCP_URL, data=data_bytes, headers=HEADERS_BASE, method="POST")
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
        except Exception as e:
            if attempt == retries:
                raise
            time.sleep(1.5 * attempt)

def parse_essay_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as fp:
        raw = fp.read()
    sections = raw.strip().split('### ')
    lms_questions = []
    for sec in sections[1:]:
        lines = sec.strip().split('\n')
        q_title = lines[0].strip()
        q_text = ''
        ans_text = ''
        for line in lines[1:]:
            if line.startswith('**Câu hỏi:**'):
                q_text = line.replace('**Câu hỏi:**', '').strip()
            elif line.startswith('**Câu trả lời:**'):
                ans_text = line.replace('**Câu trả lời:**', '').strip()
        if q_text and ans_text:
            lms_questions.append({
                "content": f"### {q_title}\n\n{q_text}",
                "type": "TEXT",
                "points": 10.0,
                "options": [{"content": ans_text, "isCorrect": True}]
            })
    return lms_questions

def parse_lesson_quiz(filepath):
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

def main():
    print("=" * 80)
    print("🔄 ĐỒNG BỘ NỘI DUNG MỚI SESSION 02 LÊN HỆ THỐNG LMS")
    print("=" * 80)

    # 1. ĐỒNG BỘ BÀI ĐỌC & ESSAY LESSON 2
    l2_id = "6b07b6aef1392329f4f083cf"
    r2_file = os.path.join(BASE_COURSE_DIR, "Bai_Doc", "DA101_S02_L02_Reading.md")
    e2_file = os.path.join(BASE_COURSE_DIR, "Bai_Doc", "DA101_S02_L02_Essay.md")

    with open(r2_file, 'r', encoding='utf-8') as fp:
        r2_content = fp.read()
    e2_questions = parse_essay_file(e2_file)

    print(f"\n1. Đang cập nhật Lesson 2 (ID: {l2_id}) - Reading: {len(r2_content):,} ký tự, Essay: {len(e2_questions)} câu...")
    res_l2 = call_mcp("lms_set_lesson_reading", {
        "lessonId": l2_id,
        "content": r2_content,
        "format": "markdown",
        "questions": e2_questions
    })
    print("   ✅ Thành công cập nhật Reading & Essay Lesson 2!")

    # 2. ĐỒNG BỘ BÀI ĐỌC LESSON 3
    l3_id = "6b07b6aff1392329f4f08551"
    r3_file = os.path.join(BASE_COURSE_DIR, "Bai_Doc", "DA101_S02_L03_Reading.md")
    e3_file = os.path.join(BASE_COURSE_DIR, "Bai_Doc", "DA101_S02_L03_Essay.md")

    with open(r3_file, 'r', encoding='utf-8') as fp:
        r3_content = fp.read()
    e3_questions = parse_essay_file(e3_file) if os.path.exists(e3_file) else []

    print(f"\n2. Đang cập nhật Lesson 3 (ID: {l3_id}) - Reading: {len(r3_content):,} ký tự...")
    res_l3 = call_mcp("lms_set_lesson_reading", {
        "lessonId": l3_id,
        "content": r3_content,
        "format": "markdown",
        "questions": e3_questions
    })
    print("   ✅ Thành công cập nhật Reading Lesson 3!")

    # 3. TẠO LẠI VÀ GẮN QUIZ S02_L03 MỚI
    q_file = os.path.join(BASE_COURSE_DIR, "Quiz", "DA101_S02_L03_Quiz.xlsx")
    q_title = "[DA101] S02_L03 - Lesson Quiz (Không dùng công thức)"
    q_questions = parse_lesson_quiz(q_file)

    payload_q = {"title": q_title, "questions": q_questions}
    req_q = urllib.request.Request(f"{STAFF_API}/quizzes", data=json.dumps(payload_q, ensure_ascii=False).encode('utf-8'), headers=HEADERS_BASE, method="POST")
    try:
        with urllib.request.urlopen(req_q, context=ctx, timeout=30) as resp:
            res_data = json.loads(resp.read().decode('utf-8'))
            new_quiz_id = res_data.get('data', {}).get('id') or res_data.get('id')
            print(f"\n3. Tạo Quiz S02_L03 mới trên LMS -> ID: {new_quiz_id}")

            # Gắn vào Lesson 3
            req_att = urllib.request.Request(f"{STAFF_API}/lessons/{l3_id}", data=json.dumps({"quizId": new_quiz_id}).encode('utf-8'), headers=HEADERS_BASE, method="PUT")
            with urllib.request.urlopen(req_att, context=ctx, timeout=30) as r_att:
                print(f"   ✅ Đã gắn Quiz mới vào Lesson 3 (Status: {r_att.status})")
    except Exception as e:
        print(f"   ❌ Lỗi tạo/gắn quiz: {e}")

    # 4. TẠO EXIT QUIZ SESSION 02 MỚI
    exit_file = os.path.join(BASE_COURSE_DIR, "Quiz", "DA101_S02_Exit_Quiz.xlsx")
    exit_title = "[DA101] Session 02 - Exit Quiz (Ngân hàng 45 câu - Không dùng công thức)"
    exit_questions = parse_exit_quiz(exit_file)
    payload_exit = {"title": exit_title, "questions": exit_questions}
    req_exit = urllib.request.Request(f"{STAFF_API}/quizzes", data=json.dumps(payload_exit, ensure_ascii=False).encode('utf-8'), headers=HEADERS_BASE, method="POST")
    try:
        with urllib.request.urlopen(req_exit, context=ctx, timeout=30) as resp:
            res_exit = json.loads(resp.read().decode('utf-8'))
            exit_id = res_exit.get('data', {}).get('id') or res_exit.get('id')
            print(f"\n4. Tạo Exit Quiz Session 02 mới trên kho LMS -> ID: {exit_id} ({len(exit_questions)} câu)")
    except Exception as e:
        print(f"   ❌ Lỗi tạo exit quiz: {e}")

    # 5. KIỂM TRA LẠI KHÓA HỌC
    print("\n5. Kiểm tra tổng thể qua lms_check_course...")
    chk = call_mcp("lms_check_course", {"courseId": COURSE_ID})
    errs = chk.get("errors", [])
    warns = chk.get("warnings", [])
    print(f" -> Kết quả: {len(errs)} errors, {len(warns)} warnings")

if __name__ == "__main__":
    main()

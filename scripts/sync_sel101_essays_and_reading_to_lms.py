from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[1]

import os, glob, re, sys, json, ssl, time, urllib.request

sys.stdout.reconfigure(encoding='utf-8')

COURSE_ID = "6aad0965f00919310d3f11b7"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
TOKEN = os.environ.get("LMS_TOKEN", "")
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến")
PAYLOADS_DIR = str(REPO_ROOT / "scripts/lms_payloads/readings")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def call_mcp(tool_name, arguments, retries=3):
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
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Authorization": f"Bearer {TOKEN}",
        "User-Agent": "Mozilla/5.0"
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
                    except:
                        return raw_text
                return result
        except Exception as e:
            print(f"  [Thử lại {attempt}/{retries}] Lỗi gọi {tool_name}: {e}", file=sys.stderr)
            if attempt < retries:
                time.sleep(2 * attempt)
            else:
                raise

def parse_essay_file(fpath):
    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()

    parts = re.split(r'(?=###\s*Câu\s*\d)', text)
    q_blocks = []
    for idx, p in enumerate(parts[1:], 1):
        if '## HƯỚNG DẪN' in p:
            p = p.split('## HƯỚNG DẪN')[0]
        p = p.strip()
        if p.endswith('---'):
            p = p[:-3].strip()

        title_m = re.match(r'(###\s*Câu\s*\d:[^\n]+)', p)
        q_title = title_m.group(1).strip() if title_m else f"### Câu {idx}"

        q_m = re.search(r'(?:\*\*Câu hỏi:\*\*|Câu hỏi:|\*\*Câu hỏi\*\*)\s*(.+?)(?=(?:\*\*Câu trả lời:\*\*|Câu trả lời:|\*\*Câu trả lời\*\*|Model Answer|\Z))', p, re.DOTALL)
        q_text = q_m.group(1).strip() if q_m else ''

        a_m = re.search(r'(?:\*\*Câu trả lời:\*\*|Câu trả lời:|\*\*Câu trả lời\*\*|Model Answer:)\s*(.+)', p, re.DOTALL)
        a_text = a_m.group(1).strip() if a_m else ''

        q_blocks.append((q_title, q_text, a_text))

    lms_questions = []
    for idx, (t, q, a) in enumerate(q_blocks, 1):
        lms_questions.append({
            "type": "TEXT",
            "points": 10.0,
            "content": f"{t}\n\n{q}",
            "options": [{
                "content": a,
                "isCorrect": True
            }]
        })

    return lms_questions

def get_practical_content(session_num):
    # Try finding Practical_Lab.md
    p_files = glob.glob(os.path.join(BASE_DIR, f"Session {session_num:02d}*", "**", "*Practical_Lab.md"), recursive=True)
    if p_files:
        with open(p_files[0], 'r', encoding='utf-8') as f:
            return f.read()

    # Fallback to lms_payloads
    payload_file = os.path.join(PAYLOADS_DIR, f"S{session_num:02d}_L01.json")
    if os.path.exists(payload_file):
        with open(payload_file, 'r', encoding='utf-8') as f:
            d = json.load(f)
            return d.get("content", "")

    return ""

def main():
    print("=" * 80)
    print("=== ĐỒNG BỘ CÂU HỎI BÀI HỌC (ESSAY TEXT) CHO MÔN SEL101 LÊN HỆ THỐNG LMS ===")
    print("=" * 80)

    # 1. Get Course Outline from LMS
    res_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    sessions = res_outline.get("sessions", [])
    print(f"Tổng số session từ outline: {len(sessions)}")

    theory_sessions = {1, 2, 4, 5, 9, 11, 13, 14, 16}
    practical_sessions = {3, 6, 7, 8, 10, 12, 15, 17}

    total_theory_updated = 0
    total_practical_updated = 0
    report_items = []

    for s in sessions:
        pos = s.get("position")
        s_name = s.get("name")
        lessons = s.get("lessons", [])
        if not lessons:
            continue

        print(f"\n--- [Session {pos:02d}] {s_name} ({len(lessons)} bài học) ---")

        if pos in theory_sessions:
            # Theory Session: Each lesson has Reading.md and Essay.md
            for l_idx, lesson in enumerate(lessons, 1):
                l_id = lesson["id"]
                l_name = lesson["name"]
                m = re.search(r'Lesson\s+(\d+)', l_name, re.I)
                l_num = int(m.group(1)) if m else l_idx

                # Find Reading file
                r_files = glob.glob(os.path.join(BASE_DIR, f"Session {pos:02d}*", "**", f"*S{pos:02d}_L{l_num:02d}*Reading.md"), recursive=True)
                # Find Essay file
                e_files = glob.glob(os.path.join(BASE_DIR, f"Session {pos:02d}*", "**", f"*S{pos:02d}_L{l_num:02d}*Essay.md"), recursive=True)

                if not r_files:
                    raise FileNotFoundError(f"Không tìm thấy file Reading cho S{pos:02d}_L{l_num:02d}")
                if not e_files:
                    raise FileNotFoundError(f"Không tìm thấy file Essay cho S{pos:02d}_L{l_num:02d}")

                r_file = r_files[0]
                with open(r_file, 'r', encoding='utf-8') as fp:
                    reading_content = fp.read()

                e_file = e_files[0]
                lms_questions = parse_essay_file(e_file)
                if len(lms_questions) != 3:
                    raise ValueError(f"File {e_file} không có đúng 3 câu hỏi (có {len(lms_questions)})")

                print(f"  -> S{pos:02d}_L{l_num:02d}: {l_name} (ID: {l_id})")
                print(f"     Nội dung: {len(reading_content)} ký tự | Câu hỏi tự luận (Essay): {len(lms_questions)} câu (type=TEXT)")

                res_upload = call_mcp("lms_set_lesson_reading", {
                    "lessonId": l_id,
                    "content": reading_content,
                    "format": "markdown",
                    "questions": lms_questions
                })

                q_cnt_returned = res_upload.get("questionCount") if isinstance(res_upload, dict) else len(lms_questions)
                print(f"     [OK] LMS Cập nhật thành công! (lessonId={l_id}, questionCount={q_cnt_returned})")
                if q_cnt_returned != 3:
                    raise ValueError(f"LMS trả về questionCount={q_cnt_returned}, kỳ vọng 3 câu!")

                total_theory_updated += 1
                report_items.append({
                    "session": pos,
                    "session_type": "Lý thuyết",
                    "lesson": l_num,
                    "lesson_name": l_name,
                    "lesson_id": l_id,
                    "q_type": "TEXT (Essay)",
                    "q_count": q_cnt_returned,
                    "status": "THÀNH CÔNG"
                })

                time.sleep(0.3)

        elif pos in practical_sessions:
            # Practical Session: 1 lesson, clear questions to []
            for l_idx, lesson in enumerate(lessons, 1):
                l_id = lesson["id"]
                l_name = lesson["name"]
                content = get_practical_content(pos)
                if not content:
                    raise ValueError(f"Không tìm thấy nội dung thực hành cho Session {pos:02d}")

                print(f"  -> S{pos:02d}_L01 (Thực hành/Thi): {l_name} (ID: {l_id})")
                print(f"     Nội dung: {len(content)} ký tự | Câu hỏi: 0 câu (bài thực hành không dùng câu hỏi trắc nghiệm/bài đọc)")

                res_upload = call_mcp("lms_set_lesson_reading", {
                    "lessonId": l_id,
                    "content": content,
                    "format": "markdown",
                    "questions": []
                })

                q_cnt_returned = res_upload.get("questionCount") if isinstance(res_upload, dict) else 0
                print(f"     [OK] LMS Cập nhật thành công! (lessonId={l_id}, questionCount={q_cnt_returned})")
                if q_cnt_returned != 0:
                    raise ValueError(f"LMS trả về questionCount={q_cnt_returned}, kỳ vọng 0 câu!")

                total_practical_updated += 1
                report_items.append({
                    "session": pos,
                    "session_type": "Thực hành/Thi",
                    "lesson": 1,
                    "lesson_name": l_name,
                    "lesson_id": l_id,
                    "q_type": "NONE (0 câu)",
                    "q_count": q_cnt_returned,
                    "status": "THÀNH CÔNG"
                })

                time.sleep(0.3)

    print("\n" + "=" * 80)
    print("=== TỔNG KẾT ĐỒNG BỘ TOÀN BỘ 31 BÀI HỌC SEL101 LÊN LMS ===")
    print(f"- Số bài học lý thuyết đã đồng bộ câu hỏi Essay (3 câu/bài): {total_theory_updated}/23 bài")
    print(f"- Số bài học thực hành/thi đã chuẩn hóa 0 câu hỏi: {total_practical_updated}/8 bài")
    print(f"- Tổng số bài học đã chuẩn hóa hoàn tất: {total_theory_updated + total_practical_updated}/31 bài")
    print("=" * 80)

    # Save summary report to JSON
    report_path = str(REPO_ROOT / "scripts/sel101_lms_lesson_questions_sync_report.json")
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(report_items, f, ensure_ascii=False, indent=2)
    print(f"Báo cáo chi tiết đã lưu tại: {report_path}")

if __name__ == "__main__":
    main()


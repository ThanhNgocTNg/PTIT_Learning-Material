from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os, glob, re, sys, json, ssl, time, urllib.request

sys.stdout.reconfigure(encoding='utf-8')

COURSE_ID = "6a98e37917c71a5181521502"
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
TOKEN = os.environ.get("LMS_TOKEN", "")
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/MAN101 - Quản trị học")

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

def reformat_essay_file(fpath):
    with open(fpath, 'r', encoding='utf-8') as f:
        text = f.read()

    lines = text.strip().split('\n')
    h1 = lines[0].strip()

    parts = re.split(r'(?=###\s*Câu\s*\d)', text)
    q_blocks = []
    for p in parts[1:]:
        if '## HƯỚNG DẪN' in p:
            p = p.split('## HƯỚNG DẪN')[0]
        p = p.strip()
        if p.endswith('---'):
            p = p[:-3].strip()

        # Extract title
        title_m = re.match(r'(###\s*Câu\s*\d:[^\n]+)', p)
        q_title = title_m.group(1).strip() if title_m else ''

        # Extract Question text
        q_m = re.search(r'(?:Đề bài:|\*\*Câu hỏi:\*\*|Câu hỏi:)\s*(.+?)(?=(?:Tiêu chí đánh giá|Rubric|\*\*Câu trả lời:\*\*|Câu trả lời|Model Answer|\Z))', p, re.DOTALL)
        q_text = q_m.group(1).strip() if q_m else ''
        q_text = q_text.lstrip(': \t\r\n').strip()

        # Extract Answer text
        a_m = re.search(r'(?:\*\*Câu trả lời:\*\*|Câu trả lời:|Câu trả lời mẫu chi tiết \(Model Answer\)|Model Answer):\s*(.+)', p, re.DOTALL)
        a_text = a_m.group(1).strip() if a_m else ''
        a_text = a_text.lstrip(': \t\r\n').strip()

        q_blocks.append((q_title, q_text, a_text))

    # Rebuild clean content
    new_c = f"{h1}\n\n"
    for idx, (t, q, a) in enumerate(q_blocks, 1):
        new_c += f"{t}\n\n**Câu hỏi:**\n{q}\n\n**Câu trả lời:**\n{a}\n"
        if idx < len(q_blocks):
            new_c += "\n---\n\n"

    # Build LMS questions array: separation of Question (content) and Answer (options)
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

    return new_c, len(q_blocks), lms_questions

def main():
    print("=" * 70)
    print("=== ĐỒNG BỘ CÂU HỎI BÀI ĐỌC (MAN101) & ĐẨY LÊN HỆ THỐNG LMS ===")
    print("=" * 70)

    # 1. Get Course Outline from LMS
    res_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    sessions = res_outline.get("sessions", [])
    print(f"Tổng số session từ outline: {len(sessions)}")

    total_essays_reformatted = 0
    total_lms_uploaded = 0
    report_items = []

    for s in sessions:
        pos = s.get("position")
        s_name = s.get("name")
        lessons = s.get("lessons", [])
        if not lessons:
            continue

        print(f"\n--- [Session {pos:02d}] {s_name} ({len(lessons)} bài học) ---")

        for l_idx, lesson in enumerate(lessons, 1):
            l_id = lesson["id"]
            l_name = lesson["name"]
            l_num_m = re.search(r'Lesson\s+(\d+)', l_name, re.IGNORECASE)
            l_num = int(l_num_m.group(1)) if l_num_m else l_idx

            # Find Reading file
            r_files = glob.glob(os.path.join(BASE_DIR, f"Session {pos:02d}*", "**", f"*S{pos:02d}_L{l_num:02d}*Reading.md"), recursive=True)
            # Find Essay files (both session root and lesson folder)
            e_files = glob.glob(os.path.join(BASE_DIR, f"Session {pos:02d}*", "**", f"*S{pos:02d}_L{l_num:02d}*Essay.md"), recursive=True)

            if not r_files:
                print(f"  [!] KHÔNG TÌM THẤY file Reading cho S{pos:02d}_L{l_num:02d}")
                continue
            if not e_files:
                print(f"  [!] KHÔNG TÌM THẤY file Essay cho S{pos:02d}_L{l_num:02d}")
                continue

            r_file = r_files[0]
            with open(r_file, 'r', encoding='utf-8') as fp:
                reading_content = fp.read()

            # Parse and reformat essay
            source_essay = e_files[0]
            clean_essay_content, q_count, lms_questions = reformat_essay_file(source_essay)

            # Write clean essay to all copies of essay for this lesson
            for ef in e_files:
                with open(ef, 'w', encoding='utf-8') as fp:
                    fp.write(clean_essay_content)
                total_essays_reformatted += 1

            # Upload to LMS
            print(f"  -> S{pos:02d}_L{l_num:02d}: {l_name} (ID: {l_id})")
            print(f"     Nội dung bài đọc: {len(reading_content)} ký tự | Số câu hỏi bài đọc: {len(lms_questions)} câu")
            
            res_upload = call_mcp("lms_set_lesson_reading", {
                "lessonId": l_id,
                "content": reading_content,
                "format": "markdown",
                "questions": lms_questions
            })

            q_cnt_returned = res_upload.get("questionCount") if isinstance(res_upload, dict) else len(lms_questions)
            print(f"     [OK] LMS Cập nhật thành công! (lessonId={l_id}, questionCount={q_cnt_returned})")
            total_lms_uploaded += 1

            report_items.append({
                "session": pos,
                "lesson": l_num,
                "lesson_name": l_name,
                "lesson_id": l_id,
                "q_count": q_cnt_returned
            })

            time.sleep(0.5)

    print("\n" + "=" * 70)
    print(f"=== TỔNG KẾT HOÀN THÀNH ===")
    print(f"- Số file Essay cục bộ đã chuẩn hóa: {total_essays_reformatted}")
    print(f"- Số bài học đã tải lên LMS: {total_lms_uploaded}/15")
    print("=" * 70)

if __name__ == "__main__":
    main()

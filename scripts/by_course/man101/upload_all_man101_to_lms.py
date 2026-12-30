from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import urllib.request, ssl, sys, os, uuid, json, glob, re, time

sys.stdout.reconfigure(encoding='utf-8')
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

TOKEN = os.environ.get("LMS_TOKEN", "")
MCP_URL = "https://lmsapi.rikkeiedu.com/v1/mcp"
ADMIN_API = "https://lms-admin.rikkei.edu.vn/api/staff"
COURSE_ID = "6a98e37917c71a5181521502"

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/MAN101 - Quản trị học")

headers_base = {
    "Authorization": f"Bearer {TOKEN}",
    "User-Agent": "Mozilla/5.0"
}

def call_mcp(tool_name, arguments, retries=3):
    payload = {
        "jsonrpc": "2.0",
        "id": int(time.time() * 1000) % 1000000,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments}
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
            print(f"  [Attempt {attempt}/{retries}] Error calling {tool_name}: {e}", file=sys.stderr)
            if attempt < retries:
                time.sleep(2 * attempt)
            else:
                raise

def parse_essay(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    parts = re.split(r'(?=###\s*Câu\s*\d)', content)
    questions = []
    for p in parts[1:]:
        pts_m = re.search(r'Thang điểm:\s*(\d+)', p)
        points = float(pts_m.group(1)) if pts_m else 10.0
        questions.append({
            'type': 'TEXT',
            'points': points,
            'content': p.strip()
        })
    return questions

def get_existing_quizzes():
    req = urllib.request.Request(f"{ADMIN_API}/quizzes?search=MAN101&limit=100", headers=headers_base)
    quizzes = {}
    try:
        with urllib.request.urlopen(req, context=ctx) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            for item in data.get('data', {}).get('items', []):
                quizzes[item.get('title')] = item.get('id')
    except Exception as e:
        print(f"Error fetching quizzes: {e}")
    return quizzes

def create_and_attach_quiz(q_file, q_title, lesson_id, existing_quizzes):
    quiz_id = existing_quizzes.get(q_title)
    if quiz_id:
        print(f"    Quiz already exists on LMS: {quiz_id}")
    else:
        # Step A: Upload Excel to import-excel
        boundary = f"----WebKitFormBoundary{uuid.uuid4().hex}"
        with open(q_file, "rb") as f:
            file_bytes = f.read()

        body = bytearray()
        body.extend(f"--{boundary}\r\n".encode('utf-8'))
        body.extend(f'Content-Disposition: form-data; name="file"; filename="{os.path.basename(q_file)}"\r\n'.encode('utf-8'))
        body.extend(b'Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet\r\n\r\n')
        body.extend(file_bytes)
        body.extend(f"\r\n--{boundary}--\r\n".encode('utf-8'))

        url_import = f"{ADMIN_API}/quizzes/import-excel"
        req_import = urllib.request.Request(url_import, data=bytes(body), headers={
            **headers_base,
            "Content-Type": f"multipart/form-data; boundary={boundary}"
        }, method="POST")

        with urllib.request.urlopen(req_import, context=ctx) as resp:
            res_import = json.loads(resp.read().decode('utf-8'))
            questions = res_import.get('data', {}).get('questions', [])
            print(f"    Imported {len(questions)} questions from Excel")

        # Step B: Create Quiz
        quiz_payload = {
            "title": q_title,
            "passThreshold": 100,
            "maxAttempts": 3,
            "questions": questions
        }
        url_quiz = f"{ADMIN_API}/quizzes"
        req_quiz = urllib.request.Request(url_quiz, data=json.dumps(quiz_payload).encode('utf-8'), headers={
            **headers_base,
            "Content-Type": "application/json"
        }, method="POST")

        with urllib.request.urlopen(req_quiz, context=ctx) as resp:
            res_quiz = json.loads(resp.read().decode('utf-8'))
            quiz_id = res_quiz.get('data', {}).get('id')
            existing_quizzes[q_title] = quiz_id
            print(f"    Created quiz ID: {quiz_id}")

    # Step C: Attach quiz to lesson
    url_lesson = f"{ADMIN_API}/lessons/{lesson_id}"
    lesson_payload = {"quizId": quiz_id}
    req_lesson = urllib.request.Request(url_lesson, data=json.dumps(lesson_payload).encode('utf-8'), headers={
        **headers_base,
        "Content-Type": "application/json"
    }, method="PUT")

    with urllib.request.urlopen(req_lesson, context=ctx) as resp:
        pass

    return quiz_id

def main():
    print("=" * 80)
    print("=== BẮT ĐẦU TIẾN TRÌNH TẢI HỌC LIỆU MAN101 LÊN HỆ THỐNG LMS ===")
    print("=" * 80)

    # 1. Fetch current outline from LMS
    print("\n[Bước 1] Lấy cấu trúc khóa học hiện tại trên LMS...")
    outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    sessions = outline.get("sessions", [])
    print(f"Đã tìm thấy {len(sessions)} Session trên LMS.")

    session_map = {s["position"]: s for s in sessions}

    # 2. Get existing quizzes on LMS
    print("\n[Bước 2] Lấy danh sách Quiz hiện có trên LMS...")
    existing_quizzes = get_existing_quizzes()
    print(f"Tổng số Quiz MAN101 hiện có: {len(existing_quizzes)}")

    order_map = [
        ('VDCB', 'BT1', 'EASY'), ('VDCB', 'BT2', 'EASY'), ('VDCB', 'BT3', 'EASY'),
        ('PT', 'BT1', 'MEDIUM'), ('PT', 'BT2', 'MEDIUM'), ('PT', 'BT3', 'MEDIUM'),
        ('VDNC', 'BT1', 'FAIR'), ('VDNC', 'BT2', 'FAIR'), ('VDNC', 'BT3', 'FAIR'),
        ('ST', 'BT1', 'GOOD'), ('ST', 'BT2', 'GOOD'), ('ST', 'BT3', 'GOOD'),
        ('TK', 'BT1', 'EXCELLENT'), ('TK', 'BT2', 'EXCELLENT'), ('TK', 'BT3', 'EXCELLENT')
    ]

    total_readings_uploaded = 0
    total_quizzes_linked = 0
    total_practices_uploaded = 0
    total_homeworks_uploaded = 0

    # Iterate through all sessions 1 to 11
    for pos in range(1, 12):
        if pos not in session_map:
            print(f"\n[CẢNH BÁO] Session position {pos} không tồn tại trên LMS!")
            continue

        sess = session_map[pos]
        s_id = sess["id"]
        s_name = sess["name"]
        print(f"\n" + "-" * 70)
        print(f"--- ĐANG XỬ LÝ SESSION {pos:02d}: {s_name} (ID: {s_id}) ---")
        print("-" * 70)

        # Locate local session folder
        sess_folders = [d for d in os.listdir(BASE_DIR) if d.startswith(f"Session {pos:02d}") and os.path.isdir(os.path.join(BASE_DIR, d))]
        if not sess_folders:
            print(f"  [LỖI] Không tìm thấy thư mục cục bộ cho Session {pos:02d}!")
            continue
        sess_folder = os.path.join(BASE_DIR, sess_folders[0])

        # =====================================================================
        # A. UPLOAD READINGS, READING QUESTIONS & QUIZZES (Cho các bài học)
        # =====================================================================
        lessons = sess.get("lessons", [])
        if lessons:
            print(f"\n  [A] Xử lý {len(lessons)} bài học (Bài đọc + Câu hỏi bài đọc + Quiz lesson)...")
            for l_idx, lesson in enumerate(lessons, 1):
                l_id = lesson["id"]
                l_name = lesson["name"]
                l_num_m = re.search(r'Lesson\s+(\d+)', l_name, re.IGNORECASE)
                l_num = int(l_num_m.group(1)) if l_num_m else l_idx

                print(f"\n    >> Bài học {l_num:02d}: {l_name} (ID: {l_id})")

                # Find Reading file
                r_pattern = os.path.join(sess_folder, f"Lesson {l_num}*", "**", f"MAN101_S{pos:02d}_L{l_num:02d}_Reading.md")
                r_files = glob.glob(r_pattern, recursive=True)
                if not r_files:
                    # fallback
                    r_files = glob.glob(os.path.join(sess_folder, "**", f"MAN101_S{pos:02d}_L{l_num:02d}_Reading.md"), recursive=True)

                # Find Essay file
                e_pattern = os.path.join(sess_folder, f"Lesson {l_num}*", "**", f"MAN101_S{pos:02d}_L{l_num:02d}_Essay.md")
                e_files = glob.glob(e_pattern, recursive=True)
                if not e_files:
                    e_files = glob.glob(os.path.join(sess_folder, "**", f"MAN101_S{pos:02d}_L{l_num:02d}_Essay.md"), recursive=True)

                # Find Quiz file
                q_pattern = os.path.join(sess_folder, f"Lesson {l_num}*", "**", f"MAN101_S{pos:02d}_L{l_num:02d}_Quiz.xlsx")
                q_files = glob.glob(q_pattern, recursive=True)
                if not q_files:
                    q_files = glob.glob(os.path.join(sess_folder, "**", f"MAN101_S{pos:02d}_L{l_num:02d}_Quiz.xlsx"), recursive=True)

                # 1. Upload Reading & Essay Questions
                if r_files and e_files:
                    with open(r_files[0], 'r', encoding='utf-8') as fp:
                        reading_content = fp.read()
                    essay_questions = parse_essay(e_files[0])
                    print(f"      Đang tải Bài đọc ({len(reading_content)} ký tự) & {len(essay_questions)} Câu hỏi bài đọc (Tự luận)...")
                    call_mcp("lms_set_lesson_reading", {
                        "lessonId": l_id,
                        "content": reading_content,
                        "format": "markdown",
                        "questions": essay_questions
                    })
                    total_readings_uploaded += 1
                    print(f"      [OK] Đã tải thành công Bài đọc & Câu hỏi bài đọc cho Lesson {l_num:02d}!")
                else:
                    print(f"      [LỖI] Không tìm thấy file Reading hoặc Essay cho S{pos:02d}_L{l_num:02d}!")

                # 2. Upload and link Quiz Lesson
                if q_files:
                    q_title = f"[MAN101] Session {pos:02d} - Lesson {l_num:02d} mới"
                    print(f"      Đang xử lý Quiz lesson: '{q_title}'...")
                    qid = create_and_attach_quiz(q_files[0], q_title, l_id, existing_quizzes)
                    total_quizzes_linked += 1
                    print(f"      [OK] Đã liên kết Quiz lesson {q_title} (ID: {qid}) tới Lesson {l_num:02d}!")
                else:
                    print(f"      [LỖI] Không tìm thấy file Quiz cho S{pos:02d}_L{l_num:02d}!")

                time.sleep(0.5)

        # =====================================================================
        # B. UPLOAD PRACTICAL LAB (BTTH)
        # =====================================================================
        # S07 is Exam, no BTTH
        if pos != 7:
            print(f"\n  [B] Xử lý Bài thực hành (BTTH)...")
            existing_practices = sess.get("practices", [])
            lab_files = glob.glob(os.path.join(sess_folder, f"MAN101_S{pos:02d}_Practical_Lab.md"))
            if not lab_files:
                lab_files = glob.glob(os.path.join(sess_folder, "**", f"MAN101_S{pos:02d}_Practical_Lab.md"), recursive=True)

            if lab_files:
                with open(lab_files[0], 'r', encoding='utf-8') as fp:
                    lab_content = fp.read()
                first_line = lab_content.strip().split('\n')[0]
                lab_title = first_line.replace('# ', '').strip()

                # Check if practice already exists
                already_exists = any(lab_title.lower() in p.get("title", "").lower() or f"session {pos:02d}" in p.get("title", "").lower() for p in existing_practices)
                if already_exists or len(existing_practices) > 0:
                    print(f"    Bài thực hành đã tồn tại trên LMS: {[p.get('title') for p in existing_practices]} -> Bỏ qua.")
                else:
                    print(f"    Đang tải Bài thực hành: '{lab_title}' ({len(lab_content)} ký tự)...")
                    call_mcp("lms_add_practice", {
                        "sessionId": s_id,
                        "title": lab_title,
                        "content": lab_content,
                        "submissionType": "LINK",
                        "isRequired": True,
                        "format": "markdown"
                    })
                    total_practices_uploaded += 1
                    print(f"    [OK] Đã tạo thành công Bài thực hành cho Session {pos:02d}!")
                    time.sleep(0.5)
            else:
                print(f"    [CẢNH BÁO] Không tìm thấy file BTTH cho Session {pos:02d}!")

        # =====================================================================
        # C. UPLOAD HOMEWORKS (BTVN - 15 BÀI TẬP THEO CHUẨN 5 CẤP ĐỘ ĐỘ KHÓ)
        # =====================================================================
        print(f"\n  [C] Xử lý Bài tập về nhà (BTVN - 15 bài)...")
        existing_hws = {h.get("title"): h for h in sess.get("homeworks", [])}
        print(f"    Số BTVN hiện có trên LMS: {len(existing_hws)}")

        btvn_folder = os.path.join(sess_folder, "BTVN")
        if not os.path.exists(btvn_folder):
            print(f"    [LỖI] Không tìm thấy thư mục BTVN trong Session {pos:02d}!")
            continue

        btvn_files = glob.glob(os.path.join(btvn_folder, "*BTVN*.md"))

        for idx, (lvl, bt, diff) in enumerate(order_map, 1):
            matched = [f for f in btvn_files if f"_{lvl}_{bt}.md" in f]
            if not matched:
                print(f"    [LỖI] Không tìm thấy file BTVN cho {lvl}_{bt}!")
                continue

            hw_file = matched[0]
            with open(hw_file, 'r', encoding='utf-8') as fp:
                hw_content = fp.read()

            first_line = hw_content.strip().split('\n')[0]
            clean_title = first_line.replace('# Bài tập về nhà:', '').strip()
            lms_title = f"Bài tập {idx} - {clean_title}"

            # Check if this homework title already exists
            if any(lms_title.lower() == existing_title.lower() or f"bài tập {idx} -" in existing_title.lower() for existing_title in existing_hws):
                print(f"    Bài tập {idx} đã tồn tại: '{lms_title}' -> Bỏ qua.")
                continue

            # Split description and gradingCriteria (Section 7)
            if '## 7. Tiêu chí đánh giá sản phẩm (Rubric)' in hw_content:
                parts = hw_content.split('## 7. Tiêu chí đánh giá sản phẩm (Rubric)')
                description = parts[0].strip()
                grading_criteria = '## 7. Tiêu chí đánh giá sản phẩm (Rubric)\n\n' + parts[1].strip()
            else:
                description = hw_content
                grading_criteria = ""

            print(f"    Đang tải Bài tập {idx:02d} [{diff:9s}]: '{lms_title}'...")
            call_mcp("lms_add_homework", {
                "sessionId": s_id,
                "title": lms_title,
                "description": description,
                "gradingCriteria": grading_criteria,
                "difficultyLevel": diff,
                "expectedTime": 60,
                "format": "markdown"
            })
            total_homeworks_uploaded += 1
            time.sleep(0.4)

    # =====================================================================
    # D. FINAL VERIFICATION & AUDIT
    # =====================================================================
    print("\n" + "=" * 80)
    print("=== TIẾN HÀNH KIỂM TOÁN VÀ ĐỐI CHIẾU DỮ LIỆU SAU KHI TẢI ===")
    print("=" * 80)

    final_outline = call_mcp("lms_get_course_outline", {"courseId": COURSE_ID})
    final_sessions = final_outline.get("sessions", [])

    print(f"\nTổng số Session trên LMS: {len(final_sessions)}/11")

    total_p = sum(len(s.get("practices", [])) for s in final_sessions)
    total_h = sum(len(s.get("homeworks", [])) for s in final_sessions)
    total_lessons = sum(len(s.get("lessons", [])) for s in final_sessions)
    total_reading_verified = sum(1 for s in final_sessions for l in s.get("lessons", []) if l.get("hasReading"))

    print(f"Tổng số Bài thực hành (BTTH): {total_p}/10 (Session 07 là bài thi không có BTTH)")
    print(f"Tổng số Bài tập về nhà (BTVN): {total_h}/165 (11 Session x 15 bài/Session)")
    print(f"Tổng số Bài học (Lessons): {total_lessons}/15 (7 Session có bài học lý thuyết)")
    print(f"Tổng số Bài đọc đã gắn (Readings): {total_reading_verified}/15")

    # Save final outline to JSON for record
    with open(str(REPO_ROOT / "man101_final_lms_outline.json"), "w", encoding="utf-8") as fp:
        json.dump(final_outline, fp, ensure_ascii=False, indent=2)

    # Check course status
    try:
        check_res = call_mcp("lms_check_course", {"courseId": COURSE_ID})
        print("\nKết quả lms_check_course:", json.dumps(check_res, ensure_ascii=False))
    except Exception as e:
        print(f"\nWarning on lms_check_course: {e}")

    print("\n" + "=" * 80)
    print(f"HOÀN THÀNH TẢI HỌC LIỆU MÔN MAN101 LÊN LMS!")
    print(f"- Bài đọc & Câu hỏi bài đọc mới tải: {total_readings_uploaded}")
    print(f"- Quiz lesson mới tạo & liên kết: {total_quizzes_linked}")
    print(f"- Bài thực hành (BTTH) mới tải: {total_practices_uploaded}")
    print(f"- Bài tập về nhà (BTVN) mới tải: {total_homeworks_uploaded}")
    print("=" * 80)

if __name__ == "__main__":
    main()

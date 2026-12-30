from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import urllib.request, ssl, sys, os, uuid, json, glob, re, time

sys.stdout.reconfigure(encoding='utf-8')
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

token = os.environ.get("LMS_TOKEN", "")

headers_base = {
    "Authorization": f"Bearer {token}",
    "User-Agent": "Mozilla/5.0"
}

# 1. Load outline
with open(str(REPO_ROOT / "sel101_final_lms_outline.json"), "r", encoding="utf-8") as f:
    outline = json.load(f)

base_dir = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến")

# 2. Get all existing SEL101 quizzes
req_search = urllib.request.Request("https://lms-admin.rikkei.edu.vn/api/staff/quizzes?search=SEL101&limit=100", headers=headers_base)
existing_quizzes = {}
try:
    with urllib.request.urlopen(req_search, context=ctx) as resp:
        search_data = json.loads(resp.read().decode('utf-8'))
        for q in search_data.get('data', {}).get('items', []):
            existing_quizzes[q.get('title')] = q.get('id')
    print(f"Existing SEL101 quizzes on LMS: {len(existing_quizzes)}")
    for t, qid in existing_quizzes.items():
        print(f"  {t} -> {qid}")
except Exception as e:
    print(f"Warning searching existing quizzes: {e}")

# 3. Map lessons
mapped = []
for session in outline.get("sessions", []):
    s_id = session["id"]
    s_name = session["name"]
    s_pos = session["position"]
    s_num_m = re.search(r'Session\s+(\d+)', s_name, re.IGNORECASE)
    s_num = int(s_num_m.group(1)) if s_num_m else s_pos
    
    for l_idx, lesson in enumerate(session.get("lessons", [])):
        l_id = lesson["id"]
        l_name = lesson["name"]
        l_pos = lesson.get("position", l_idx + 1)
        l_num_m = re.search(r'Lesson\s+(\d+)', l_name, re.IGNORECASE)
        l_num = int(l_num_m.group(1)) if l_num_m else (l_idx + 1)
        
        pattern = f"SEL101_S{s_num:02d}_L{l_num:02d}_Quiz.xlsx"
        found = glob.glob(os.path.join(base_dir, f"Session {s_num:02d}*", "Quiz", pattern))
        if not found:
            found = glob.glob(os.path.join(base_dir, "*", "Quiz", pattern))
            
        if not found:
            print(f"ERROR: Quiz file not found for S{s_num:02d}_L{l_num:02d}!")
            sys.exit(1)
            
        mapped.append({
            "session_num": s_num,
            "session_name": s_name,
            "session_id": s_id,
            "lesson_num": l_num,
            "lesson_name": l_name,
            "lesson_id": l_id,
            "quiz_file": found[0],
            "quiz_title": f"[SEL101] Session {s_num:02d} - Lesson {l_num:02d}"
        })

print(f"\nTotal lessons to process: {len(mapped)}")

results = []

for idx, item in enumerate(mapped, 1):
    q_title = item["quiz_title"]
    q_file = item["quiz_file"]
    l_id = item["lesson_id"]
    print(f"\n[{idx}/23] Processing {q_title} -> Lesson {l_id}")
    
    quiz_id = existing_quizzes.get(q_title)
    if quiz_id:
        print(f"  Quiz already exists on LMS: {quiz_id}")
    else:
        # Step A: Upload Excel to import-excel
        print(f"  Importing Excel: {os.path.basename(q_file)}")
        boundary = f"----WebKitFormBoundary{uuid.uuid4().hex}"
        with open(q_file, "rb") as f:
            file_bytes = f.read()

        body = bytearray()
        body.extend(f"--{boundary}\r\n".encode('utf-8'))
        body.extend(f'Content-Disposition: form-data; name="file"; filename="{os.path.basename(q_file)}"\r\n'.encode('utf-8'))
        body.extend(b'Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet\r\n\r\n')
        body.extend(file_bytes)
        body.extend(f"\r\n--{boundary}--\r\n".encode('utf-8'))

        url_import = "https://lms-admin.rikkei.edu.vn/api/staff/quizzes/import-excel"
        req_import = urllib.request.Request(url_import, data=bytes(body), headers={
            **headers_base,
            "Content-Type": f"multipart/form-data; boundary={boundary}"
        }, method="POST")

        with urllib.request.urlopen(req_import, context=ctx) as resp:
            res_import = json.loads(resp.read().decode('utf-8'))
            questions = res_import.get('data', {}).get('questions', [])
            print(f"  Imported {len(questions)} questions")

        # Step B: Create Quiz
        quiz_payload = {
            "title": q_title,
            "passThreshold": 100,
            "maxAttempts": 3,
            "questions": questions
        }
        url_quiz = "https://lms-admin.rikkei.edu.vn/api/staff/quizzes"
        req_quiz = urllib.request.Request(url_quiz, data=json.dumps(quiz_payload).encode('utf-8'), headers={
            **headers_base,
            "Content-Type": "application/json"
        }, method="POST")

        with urllib.request.urlopen(req_quiz, context=ctx) as resp:
            res_quiz = json.loads(resp.read().decode('utf-8'))
            quiz_id = res_quiz.get('data', {}).get('id')
            existing_quizzes[q_title] = quiz_id
            print(f"  Created quiz ID: {quiz_id}")

    # Step C: Attach quiz to lesson
    url_lesson = f"https://lms-admin.rikkei.edu.vn/api/staff/lessons/{l_id}"
    lesson_payload = {
        "quizId": quiz_id
    }
    req_lesson = urllib.request.Request(url_lesson, data=json.dumps(lesson_payload).encode('utf-8'), headers={
        **headers_base,
        "Content-Type": "application/json"
    }, method="PUT")

    with urllib.request.urlopen(req_lesson, context=ctx) as resp:
        pass

    # Step D: Verify
    req_verify = urllib.request.Request(url_lesson, headers=headers_base)
    with urllib.request.urlopen(req_verify, context=ctx) as resp:
        res_verify = json.loads(resp.read().decode('utf-8')).get('data', {})
        v_quiz_id = res_verify.get('quizId')
        if v_quiz_id == quiz_id:
            print(f"  SUCCESS! Lesson {l_id} linked with quizId: {quiz_id}")
            results.append({
                "status": "SUCCESS",
                "session": item["session_name"],
                "lesson": item["lesson_name"],
                "lesson_id": l_id,
                "quiz_title": q_title,
                "quiz_id": quiz_id
            })
        else:
            print(f"  FAILED to link quiz! Expected {quiz_id}, got {v_quiz_id}")
            results.append({
                "status": "FAILED",
                "session": item["session_name"],
                "lesson": item["lesson_name"],
                "lesson_id": l_id,
                "quiz_title": q_title,
                "quiz_id": quiz_id,
                "actual_quiz_id": v_quiz_id
            })

    # Slight pause to avoid rate limits
    time.sleep(0.5)

print("\n" + "="*80)
print(f"SUMMARY: {len([r for r in results if r['status'] == 'SUCCESS'])} / {len(results)} Quizzes successfully uploaded and linked!")
print("="*80)

# Save result JSON
with open(str(REPO_ROOT / "sel101_quizzes_upload_result.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

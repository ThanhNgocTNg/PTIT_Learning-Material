from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys
import json
import time
import ssl
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/MAN101 - Quản trị học")
TOKEN = os.environ.get("LMS_TOKEN", "")
URL = 'https://lmsapi.rikkeiedu.com/v1/mcp'
URL_ANALYTICS = 'https://lmsapi.rikkeiedu.com/v1/mcp/analytics'
COURSE_ID = '6a98e37917c71a5181521502'

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def call_mcp(url, method, params, retries=5):
    payload = {
        'jsonrpc': '2.0',
        'id': int(time.time() * 1000) % 1000000,
        'method': 'tools/call',
        'params': {
            'name': method,
            'arguments': params
        }
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={
            'Authorization': f'Bearer {TOKEN}',
            'Content-Type': 'application/json',
            'Accept': 'application/json, text/event-stream',
            'User-Agent': 'Mozilla/5.0'
        },
        method='POST'
    )
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=45, context=ctx) as res:
                return json.loads(res.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait_time = (attempt + 1) * 3
                print(f"   [Rate limit 429] Waiting {wait_time}s...")
                time.sleep(wait_time)
            else:
                if attempt == retries - 1: raise e
                time.sleep(2)
        except Exception as e:
            if attempt == retries - 1: raise e
            time.sleep(2)

def get_course_outline():
    res = call_mcp(URL, 'lms_get_course_outline', {'courseId': COURSE_ID})
    if 'result' in res and 'content' in res['result']:
        return json.loads(res['result']['content'][0]['text'])
    return res

def parse_quiz_questions(raw_quiz):
    questions = []
    for item in raw_quiz:
        opts = []
        correct_ans = item.get('correct_answer', '').strip()
        for opt in item.get('options', []):
            opts.append({
                'content': opt.strip(),
                'isCorrect': (opt.strip() == correct_ans)
            })
        questions.append({
            'content': item.get('question', '').strip(),
            'type': 'SINGLE_CHOICE',
            'points': 1,
            'options': opts
        })
    return questions

def main():
    print("=" * 70)
    print("🎯 BẮT ĐẦU GẮN QUIZ LESSON CHUẨN VÀO TỪNG BÀI HỌC TRÊN LMS (MAN101)")
    print("=" * 70)

    outline = get_course_outline()
    sessions = sorted(outline.get('sessions', []), key=lambda x: x.get('position', 0))

    total_lessons_updated = 0
    total_quiz_questions = 0

    for s in sessions:
        pos = s.get('position', 0)
        s_name = s.get('name')
        lessons = s.get('lessons', [])
        if not lessons:
            continue

        s_folders = [f for f in os.listdir(BASE_COURSE_DIR) if f.startswith(f'Session {pos:02d}')]
        if not s_folders:
            print(f"⚠️ Không tìm thấy folder cho Session {pos:02d}")
            continue
        sp = os.path.join(BASE_COURSE_DIR, s_folders[0])

        print(f"\n📂 [Session {pos:02d}/11] {s_name} ({len(lessons)} bài học)")

        for l in lessons:
            l_id = l.get('id')
            l_name = l.get('name')

            # Find matching lesson folder
            prefix = l_name.split(':')[0].strip().lower()
            m_folders = [d for d in os.listdir(sp) if os.path.isdir(os.path.join(sp, d)) and d.split('-')[0].strip().lower() == prefix]
            if not m_folders:
                m_folders = [d for d in os.listdir(sp) if os.path.isdir(os.path.join(sp, d)) and 'lesson' in d.lower()]

            if not m_folders:
                print(f"   ❌ Không tìm thấy folder bài học cho '{l_name}'")
                continue

            lp = os.path.join(sp, m_folders[0])

            reading_dir = os.path.join(lp, 'Bài đọc')
            quiz_dir = os.path.join(lp, 'Quizz lesson')

            r_files = [f for f in os.listdir(reading_dir) if f.endswith('Reading.md')]
            q_file = os.path.join(quiz_dir, 'quiz.json')

            if not r_files or not os.path.exists(q_file):
                print(f"   ❌ Thiếu file Reading hoặc Quiz cho '{l_name}'")
                continue

            with open(os.path.join(reading_dir, r_files[0]), 'r', encoding='utf-8') as f:
                reading_content = f.read()

            with open(q_file, 'r', encoding='utf-8') as f:
                raw_quiz = json.load(f)

            quiz_questions = parse_quiz_questions(raw_quiz)

            args = {
                'lessonId': l_id,
                'content': reading_content,
                'format': 'markdown',
                'questions': quiz_questions
            }

            res = call_mcp(URL, 'lms_set_lesson_reading', args)
            total_lessons_updated += 1
            total_quiz_questions += len(quiz_questions)

            # Extract result
            res_text = res.get('result', {}).get('content', [{}])[0].get('text', '')
            print(f"   ✅ Đã gắn Quiz vào LMS: '{l_name}' | Folder: '{os.path.basename(lp)}' | {len(quiz_questions)} câu trắc nghiệm | Response: {res_text}")
            time.sleep(0.4)

    print("\n" + "=" * 70)
    print("🔍 BẮT ĐẦU KIỂM TRA & XÁC NHẬN LẠI TRÊN HỆ THỐNG LMS (VERIFICATION)...")
    print("=" * 70)

    verified_count = 0
    for s in sessions:
        pos = s.get('position', 0)
        lessons = s.get('lessons', [])
        if not lessons: continue
        for l in lessons:
            l_id = l.get('id')
            l_name = l.get('name')
            res = call_mcp(URL_ANALYTICS, 'lms_get_lesson_content', {'lessonId': l_id, 'maxChars': 1000})
            if 'result' in res and 'content' in res['result']:
                l_content = json.loads(res['result']['content'][0]['text'])
                q_count = l_content.get('reading', {}).get('questionCount', 0)
                has_r = l_content.get('reading') is not None
                print(f"   🔎 [Session {pos:02d}] {l_name}: questionCount={q_count}, hasReading={has_r}")
                if q_count == 5 and has_r:
                    verified_count += 1
                else:
                    print(f"      ⚠️ Bất thường: questionCount={q_count} (kỳ vọng 5)")
            time.sleep(0.3)

    print("\n" + "=" * 70)
    print(f"🎉 HOÀN THÀNH: {total_lessons_updated}/15 bài học đã được cập nhật thành công!")
    print(f"   - Tổng số câu hỏi Quiz Lesson trắc nghiệm: {total_quiz_questions} câu")
    print(f"   - Số bài học xác nhận đạt chuẩn 100% (5 câu trắc nghiệm): {verified_count}/15 bài")
    print("=" * 70)

if __name__ == '__main__':
    main()

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import sys
import json
import time
import ssl
import urllib.request

sys.stdout.reconfigure(encoding='utf-8')

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/MAN101 - Quản trị học")
TOKEN = os.environ.get("LMS_TOKEN", "")
URL = 'https://lmsapi.rikkeiedu.com/v1/mcp'
COURSE_ID = '6a98e37917c71a5181521502'

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

PRACTICE_TITLES = {
    1: "Bài thực hành Session 01 - Tái thiết cơ cấu vận hành qua chu trình P.O.L.C và mô hình Katz",
    2: "Bài thực hành Session 02 - Phân tích môi trường toàn diện qua khung PESTEL, 5 Forces và lưới lọc VRIO",
    3: "Bài thực hành Session 03 - Nhận diện biến động môi trường, đánh giá tác động và xây dựng ma trận SWOT điều hành",
    4: "Bài thực hành Session 04 - Hoạch định toàn diện qua mục tiêu SMART, ma trận danh mục BCG và tiến trình MBO",
    5: "Bài thực hành Session 05 - Đánh giá 5 yếu tố định hình, thiết kế cơ cấu hỗn hợp và ma trận RACI",
    6: "Bài thực hành Session 06 - Đánh giá căn cứ và lựa chọn cơ cấu tổ chức phù hợp với chiến lược doanh nghiệp",
    8: "Bài thực hành Session 08 - Đánh giá mức độ sẵn sàng, điều chỉnh phong cách theo tình huống và đo lường tác động nhân sự",
    9: "Bài thực hành Session 09 - Thẩm định thông tin, ma trận quyết định có trọng số và phân tích tài chính đầu tư",
    10: "Bài thực hành Session 10 - Thiết lập hàng rào kiểm soát 3 lớp, quy trình 4 bước và đo lường chi phí chất lượng (COQ)",
    11: "Bài thực hành Session 11 - Thực hành tổng hợp Capstone: Tái cấu trúc doanh nghiệp toàn diện với hệ thống 4 chức năng POLC"
}

def call_mcp(method, params, retries=5):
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
        URL,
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
                time.sleep(wait_time)
            else:
                if attempt == retries - 1: raise e
                time.sleep(2)
        except Exception as e:
            if attempt == retries - 1: raise e
            time.sleep(2)

def get_course_outline():
    res = call_mcp('lms_get_course_outline', {'courseId': COURSE_ID})
    if 'result' in res and 'content' in res['result']:
        return json.loads(res['result']['content'][0]['text'])
    return res

def parse_essay_questions(essay_text):
    parts = re.split(r'###\s*Câu\s*\d+:', essay_text)
    questions = []
    for p in parts[1:]:
        lines = p.strip().splitlines()
        title = lines[0].strip()
        m_pts = re.search(r'Thang điểm:\s*(\d+)', p)
        pts = int(m_pts.group(1)) if m_pts else 30
        
        m_debai = re.search(r'Đề bài:\s*\n([^\n]+(?:\n(?!Tiêu chí|\*\*|---)[^\n]+)*)', p)
        debai = m_debai.group(1).strip() if m_debai else title
        
        m_rubric = re.search(r'Tiêu chí đánh giá \(Rubric\):\s*\n([^\n]+(?:\n(?!Câu trả lời|\*\*|---)[^\n]+)*)', p)
        rubric_text = m_rubric.group(1).strip() if m_rubric else ""
        
        content = f"**{title}**\n\n**Đề bài:**\n{debai}"
        if rubric_text:
            content += f"\n\n**Tiêu chí đánh giá (Rubric):**\n{rubric_text}"
            
        questions.append({
            'content': content,
            'type': 'TEXT',
            'points': pts
        })
    return questions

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
    print("======================================================================")
    print("🚀 BẮT ĐẦU ĐỒNG BỘ BÀI ĐỌC, CÂU HỎI BÀI ĐỌC, QUIZ LESSON & BÀI THỰC HÀNH")
    print("======================================================================")
    
    outline = get_course_outline()
    sessions = sorted(outline.get('sessions', []), key=lambda x: x.get('position', 0))
    
    total_reading_synced = 0
    total_quiz_synced = 0
    total_essay_synced = 0
    total_practice_synced = 0
    
    # 1. Đồng bộ Bài đọc + Quiz lesson + Câu hỏi bài đọc cho 15 Lessons
    print("\n📚 [PHẦN 1] ĐỒNG BỘ BÀI ĐỌC & QUIZ & CÂU HỎI TỰ LUẬN CHO 15 LESSONS:")
    for s in sessions:
        pos = s.get('position', 0)
        s_name = s.get('name')
        lessons = s.get('lessons', [])
        if not lessons:
            continue
            
        s_folder = [f for f in os.listdir(BASE_COURSE_DIR) if f.startswith(f'Session {pos:02d}')][0]
        sp = os.path.join(BASE_COURSE_DIR, s_folder)
        
        print(f"\n📂 [Session {pos:02d}/11] {s_name} ({len(lessons)} bài học)")
        
        for l in lessons:
            l_id = l.get('id')
            l_name = l.get('name')
            
            # Match folder
            prefix = l_name.split(':')[0].strip().lower()
            m_folders = [d for d in os.listdir(sp) if os.path.isdir(os.path.join(sp, d)) and d.split('-')[0].strip().lower() == prefix]
            if not m_folders:
                m_folders = [d for d in os.listdir(sp) if os.path.isdir(os.path.join(sp, d)) and 'lesson' in d.lower()]
                
            lp = os.path.join(sp, m_folders[0])
            
            # Read files
            reading_dir = os.path.join(lp, 'Bài đọc')
            quiz_dir = os.path.join(lp, 'Quizz lesson')
            
            r_file = [f for f in os.listdir(reading_dir) if f.endswith('Reading.md')][0]
            e_file = [f for f in os.listdir(reading_dir) if f.endswith('Essay.md')][0]
            q_file = os.path.join(quiz_dir, 'quiz.json')
            
            with open(os.path.join(reading_dir, r_file), 'r', encoding='utf-8') as f:
                reading_content = f.read()
                
            with open(os.path.join(reading_dir, e_file), 'r', encoding='utf-8') as f:
                essay_text = f.read()
                
            with open(q_file, 'r', encoding='utf-8') as f:
                raw_quiz = json.load(f)
                
            # Build question list: Quiz (5 MCQs) + Essay (3 TEXTs)
            quiz_questions = parse_quiz_questions(raw_quiz)
            essay_questions = parse_essay_questions(essay_text)
            all_questions = quiz_questions + essay_questions
            
            args = {
                'lessonId': l_id,
                'content': reading_content,
                'format': 'markdown',
                'questions': all_questions
            }
            
            res = call_mcp('lms_set_lesson_reading', args)
            total_reading_synced += 1
            total_quiz_synced += len(quiz_questions)
            total_essay_synced += len(essay_questions)
            
            print(f"   ✅ [LMS Reading Synced] {l_name}: {len(reading_content)} ký tự | {len(quiz_questions)} Quiz MCQs | {len(essay_questions)} Câu hỏi bài đọc")
            time.sleep(0.35)
            
    # 2. Đồng bộ Bài tập thực hành (Practical Labs) cho các Session
    print("\n🛠️ [PHẦN 2] ĐỒNG BỘ BÀI TẬP THỰC HÀNH CẤP BUỔI (PRACTICE LABS):")
    for s in sessions:
        pos = s.get('position', 0)
        s_id = s.get('id')
        s_name = s.get('name')
        existing_practices = s.get('practices', [])
        
        if pos not in PRACTICE_TITLES:
            print(f"   ⏭️ [Session {pos:02d}/11] {s_name}: Buổi thi/đánh giá (không có Practical Lab)")
            continue
            
        p_title = PRACTICE_TITLES[pos]
        
        # Check if already added
        already_has = any(p_title.split('-')[0].strip().lower() in p.get('title', '').lower() for p in existing_practices)
        if already_has:
            print(f"   ⏭️ [Session {pos:02d}/11] {s_name}: Đã có bài thực hành trên LMS ({existing_practices[0].get('title')})")
            total_practice_synced += 1
            continue
            
        s_folder = [f for f in os.listdir(BASE_COURSE_DIR) if f.startswith(f'Session {pos:02d}')][0]
        lab_file = os.path.join(BASE_COURSE_DIR, s_folder, 'Bài thực hành', f'MAN101_S{pos:02d}_Practical_Lab.md')
        
        if not os.path.exists(lab_file):
            print(f"   ⚠️ [Session {pos:02d}/11] Không tìm thấy file {lab_file}")
            continue
            
        with open(lab_file, 'r', encoding='utf-8') as f:
            lab_content = f.read()
            
        args = {
            'sessionId': s_id,
            'title': p_title,
            'content': lab_content,
            'isRequired': False,
            'submissionType': 'LINK',
            'format': 'markdown'
        }
        
        res = call_mcp('lms_add_practice', args)
        total_practice_synced += 1
        print(f"   ✅ [LMS Practice Created] Session {pos:02d}: {p_title} ({len(lab_content)} ký tự)")
        time.sleep(0.35)
        
    print("\n======================================================================")
    print("🎉 TỔNG KẾT ĐỒNG BỘ HOÀN THIỆN MÔN MAN101 LÊN LMS:")
    print(f"   - Số Bài đọc (Reading) đã đồng bộ:      {total_reading_synced}/15 bài học")
    print(f"   - Số câu hỏi Quiz Lesson (Trắc nghiệm):  {total_quiz_synced} câu")
    print(f"   - Số câu hỏi tự luận Bài đọc (Essay):   {total_essay_synced} câu")
    print(f"   - Số Bài tập thực hành (Practical Lab): {total_practice_synced}/10 buổi học")
    print("======================================================================")

if __name__ == '__main__':
    main()

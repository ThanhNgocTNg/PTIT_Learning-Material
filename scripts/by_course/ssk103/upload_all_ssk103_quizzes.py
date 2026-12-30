from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import urllib.request, json, ssl
import openpyxl, re, os, time, sys

sys.stdout.reconfigure(encoding='utf-8')

token = os.environ.get("LMS_TOKEN", "")
headers = {
    'Authorization': f'Bearer {token}',
    'Content-Type': 'application/json',
    'User-Agent': 'Mozilla/5.0'
}
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

base_dir = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SSK103 - Tư duy phân tích")

quiz_files = [
    ("Session 01 - Tổng quan về tư duy phân tích", "SSK103_S01_L01_Quiz.xlsx", "[SSK103] Session 01 - Lesson 01"),
    ("Session 01 - Tổng quan về tư duy phân tích", "SSK103_S01_L02_Quiz.xlsx", "[SSK103] Session 01 - Lesson 02"),
    ("Session 02 - Phân tích vấn đề và phương pháp khai thác nguyên nhân gốc rễ", "SSK103_S02_L01_Quiz.xlsx", "[SSK103] Session 02 - Lesson 01"),
    ("Session 02 - Phân tích vấn đề và phương pháp khai thác nguyên nhân gốc rễ", "SSK103_S02_L02_Quiz.xlsx", "[SSK103] Session 02 - Lesson 02"),
    ("Session 03 - Phân tích thông tin, bằng chứng và lập luận", "SSK103_S03_L01_Quiz.xlsx", "[SSK103] Session 03 - Lesson 01"),
    ("Session 03 - Phân tích thông tin, bằng chứng và lập luận", "SSK103_S03_L02_Quiz.xlsx", "[SSK103] Session 03 - Lesson 02"),
    ("Session 04 - Tổng hợp kết quả phân tích và ra quyết định", "SSK103_S04_L01_Quiz.xlsx", "[SSK103] Session 04 - Lesson 01"),
    ("Session 04 - Tổng hợp kết quả phân tích và ra quyết định", "SSK103_S04_L02_Quiz.xlsx", "[SSK103] Session 04 - Lesson 02"),
]

def parse_options(options_text, correct_letter):
    lines = options_text.strip().split('\n')
    parsed = []
    pattern = re.compile(r'^([A-D])[\.\:\)]\s*(.*)$')
    current_letter = None
    current_content = []
    for line in lines:
        line_clean = line.strip()
        if not line_clean:
            continue
        m = pattern.match(line_clean)
        if m:
            if current_letter:
                parsed.append({
                    "content": " ".join(current_content).strip(),
                    "isCorrect": (current_letter == correct_letter.strip().upper())
                })
            current_letter = m.group(1).upper()
            current_content = [m.group(2).strip()]
        else:
            if current_letter:
                current_content.append(line_clean)
    if current_letter:
        parsed.append({
            "content": " ".join(current_content).strip(),
            "isCorrect": (current_letter == correct_letter.strip().upper())
        })
    return parsed

def get_existing_quizzes():
    req = urllib.request.Request('https://lmsapi.rikkeiedu.com/v1/staff/quizzes', headers=headers)
    with urllib.request.urlopen(req, context=ctx) as res:
        data = json.loads(res.read().decode('utf-8'))
    items = data.get('data', [])
    existing = {q.get('title'): q.get('id') for q in items}
    return existing

def main():
    print("================================================================")
    print("BẮT ĐẦU ĐẨY BỘ ĐỀ QUIZ LESSON MÔN SSK103 VÀO QUẢN LÝ BỘ ĐỀ TRẮC NGHIỆM")
    print("================================================================")
    
    existing = get_existing_quizzes()
    print(f"Các đề SSK103 đã có trước đó: {[t for t in existing if 'SSK103' in t]}")
    
    created_list = []
    
    for sdir, fname, qtitle in quiz_files:
        if qtitle in existing:
            print(f"⏭️ Bỏ qua {qtitle} (Đã tồn tại với ID: {existing[qtitle]})")
            created_list.append((qtitle, existing[qtitle], "Đã tồn tại"))
            continue
            
        fpath = os.path.join(base_dir, sdir, "Quiz", fname)
        if not os.path.exists(fpath):
            print(f"❌ Không tìm thấy file: {fpath}")
            continue
            
        wb = openpyxl.load_workbook(fpath)
        sheet = wb.active
        
        # Read columns
        headers_row = [str(sheet.cell(1, col).value).strip() if sheet.cell(1, col).value else "" for col in range(1, 15)]
        q_col = -1
        opt_col = -1
        ans_col = -1
        for idx, h in enumerate(headers_row, 1):
            if "câu hỏi" in h.lower():
                q_col = idx
            elif "đáp án" in h.lower():
                opt_col = idx
            elif "kết quả" in h.lower() or "đáp án đúng" in h.lower():
                ans_col = idx
                
        questions = []
        for r in range(2, sheet.max_row + 1):
            q_text = sheet.cell(r, q_col).value if q_col != -1 else None
            opt_text = sheet.cell(r, opt_col).value if opt_col != -1 else None
            ans_text = sheet.cell(r, ans_col).value if ans_col != -1 else None
            if not q_text or not opt_text:
                continue
            opts = parse_options(str(opt_text), str(ans_text))
            questions.append({
                "content": str(q_text).strip(),
                "type": "SINGLE_CHOICE",
                "points": 1,
                "options": opts
            })
            
        payload = {
            "title": qtitle,
            "passThreshold": 100,
            "maxAttempts": 3,
            "questions": questions
        }
        
        req = urllib.request.Request('https://lmsapi.rikkeiedu.com/v1/staff/quizzes', data=json.dumps(payload).encode('utf-8'), headers=headers, method='POST')
        try:
            with urllib.request.urlopen(req, context=ctx) as res:
                res_data = json.loads(res.read().decode('utf-8'))
                quiz_id = res_data.get('data', {}).get('id') or res_data.get('id')
                print(f"✅ Đã tạo thành công: {qtitle} (ID: {quiz_id}, {len(questions)} câu hỏi)")
                created_list.append((qtitle, quiz_id, "Tạo mới"))
        except urllib.error.HTTPError as e:
            print(f"❌ Lỗi HTTP {e.code} khi tạo {qtitle}: {e.read().decode('utf-8')}")
        except Exception as e:
            print(f"❌ Lỗi khi tạo {qtitle}: {e}")
            
        time.sleep(0.5)
        
    print("\n========================================================")
    print("TỔNG KẾT TOÀN BỘ 8 QUIZ LESSON MÔN SSK103 TRÊN QUẢN LÝ BỘ ĐỀ:")
    print("========================================================")
    final_existing = get_existing_quizzes()
    for sdir, fname, qtitle in quiz_files:
        qid = final_existing.get(qtitle, "CHƯA CÓ")
        print(f"📌 {qtitle} -> ID: {qid}")
        
    print("\n🎉 HOÀN TẤT TẠO TOÀN BỘ 8 QUIZ LESSON MÔN SSK103!")

if __name__ == "__main__":
    main()

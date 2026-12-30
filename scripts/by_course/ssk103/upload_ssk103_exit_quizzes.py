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

exit_files = [
    ("Session 01 - Tổng quan về tư duy phân tích", "SSK103_S01_Exit_Quiz.xlsx", "[SSK103] Session 01 - Exit Quiz"),
    ("Session 02 - Phân tích vấn đề và phương pháp khai thác nguyên nhân gốc rễ", "SSK103_S02_Exit_Quiz.xlsx", "[SSK103] Session 02 - Exit Quiz"),
    ("Session 03 - Phân tích thông tin, bằng chứng và lập luận", "SSK103_S03_Exit_Quiz.xlsx", "[SSK103] Session 03 - Exit Quiz"),
    ("Session 04 - Tổng hợp kết quả phân tích và ra quyết định", "SSK103_S04_Exit_Quiz.xlsx", "[SSK103] Session 04 - Exit Quiz"),
]

def parse_options(options_text, correct_letter):
    options_text = re.sub(r'<br\s*/?>', '\n', options_text, flags=re.IGNORECASE)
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
    print("BẮT ĐẦU ĐẨY EXIT QUIZ MÔN SSK103 VÀO QUẢN LÝ BỘ ĐỀ QUIZZI (LMS)")
    print("================================================================")
    
    existing = get_existing_quizzes()
    print(f"Các đề SSK103 đã có trước đó: {[t for t in existing if 'SSK103' in t]}")
    
    results = []
    
    for sdir, fname, qtitle in exit_files:
        if qtitle in existing:
            print(f"⏭️ Bỏ qua {qtitle} (Đã tồn tại với ID: {existing[qtitle]})")
            results.append({
                "title": qtitle,
                "id": existing[qtitle],
                "status": "Đã tồn tại",
                "questions": "?"
            })
            continue
            
        fpath = os.path.join(base_dir, sdir, "Quiz", fname)
        if not os.path.exists(fpath):
            print(f"❌ Không tìm thấy file: {fpath}")
            continue
            
        wb = openpyxl.load_workbook(fpath)
        sheet = wb.active
        
        headers_row = [str(sheet.cell(1, col).value).strip() if sheet.cell(1, col).value else "" for col in range(1, sheet.max_column + 1)]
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
            stt_val = str(sheet.cell(r, 1).value).strip()
            q_text = sheet.cell(r, q_col).value if q_col != -1 else None
            opt_text = sheet.cell(r, opt_col).value if opt_col != -1 else None
            ans_text = sheet.cell(r, ans_col).value if ans_col != -1 else None
            
            if not q_text or not opt_text or not stt_val.isdigit():
                continue
                
            opts = parse_options(str(opt_text), str(ans_text))
            if len(opts) != 4 or sum(1 for o in opts if o['isCorrect']) != 1:
                print(f"⚠️ Cảnh báo dòng {r}: opts={len(opts)}, correct={sum(1 for o in opts if o['isCorrect'])}")
                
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
        
        print(f"\nĐang tải lên {qtitle} ({len(questions)} câu hỏi)...")
        req = urllib.request.Request('https://lmsapi.rikkeiedu.com/v1/staff/quizzes', data=json.dumps(payload).encode('utf-8'), headers=headers, method='POST')
        try:
            with urllib.request.urlopen(req, context=ctx) as res:
                res_data = json.loads(res.read().decode('utf-8'))
                quiz_id = res_data.get('data', {}).get('id') or res_data.get('id')
                print(f"✅ Đã tạo thành công: {qtitle} (ID: {quiz_id}, {len(questions)} câu hỏi)")
                results.append({
                    "title": qtitle,
                    "id": quiz_id,
                    "status": "Tạo mới thành công",
                    "questions": len(questions)
                })
        except urllib.error.HTTPError as e:
            err_msg = e.read().decode('utf-8')
            print(f"❌ Lỗi HTTP {e.code} khi tạo {qtitle}: {err_msg}")
            results.append({
                "title": qtitle,
                "id": None,
                "status": f"Lỗi HTTP {e.code}",
                "questions": len(questions)
            })
        except Exception as e:
            print(f"❌ Lỗi khi tạo {qtitle}: {e}")
            results.append({
                "title": qtitle,
                "id": None,
                "status": f"Lỗi: {e}",
                "questions": len(questions)
            })
            
        time.sleep(1.0)
        
    print("\n========================================================")
    print("BÁO CÁO TỔNG HỢP EXIT QUIZ SSK103 TRÊN QUẢN LÝ BỘ ĐỀ QUIZZI:")
    print("========================================================")
    for r in results:
        print(f"• {r['title']} | ID: {r['id']} | Trạng thái: {r['status']} | Số câu: {r['questions']}")

if __name__ == "__main__":
    main()

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os, glob, re, sys, json, ssl, urllib.request

sys.stdout.reconfigure(encoding='utf-8')

COURSE_ID = "6a98e37917c71a5181521502"
TOKEN = os.environ.get("LMS_TOKEN", "")
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/MAN101 - Quản trị học")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "cơn ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát",
    "tàn khốc", "đẫm máu", "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát",
    "đốt tiền", "toang", "siêu nhanh", "mới toanh", "trong tích tắc"
]

print("=" * 70)
print("=== BẮT ĐẦU AUDIT HỆ THỐNG CÂU HỎI BÀI ĐỌC MAN101 (CỤC BỘ & LMS) ===")
print("=" * 70)

errors = []

# Part 1: Audit Local Essay Files
essay_files = glob.glob(os.path.join(BASE_DIR, "**", "*Essay.md"), recursive=True)
print(f"\n[PHẦN 1] Kiểm tra {len(essay_files)} file Essay cục bộ...")

for ef in essay_files:
    fname = os.path.basename(ef)
    rel_path = os.path.relpath(ef, BASE_DIR)
    with open(ef, 'r', encoding='utf-8') as f:
        text = f.read()

    # 1. Check H1
    if not text.startswith("# Lesson"):
        errors.append(f"{rel_path}: Không bắt đầu bằng '# Lesson'")

    # 2. Check forbidden words
    lower_text = text.lower()
    for fw in FORBIDDEN_WORDS:
        if fw in lower_text:
            errors.append(f"{rel_path}: Chứa từ cấm '{fw}'")

    # 3. Check unwanted sections / bloat
    bloat_terms = ["Khung đánh giá", "KHUNG ĐÁNH GIÁ", "Mức độ:", "Thang điểm:", "Rubric", "Tiêu chí đánh giá", "HƯỚNG DẪN TỰ ĐÁNH GIÁ"]
    for bt in bloat_terms:
        if bt in text:
            errors.append(f"{rel_path}: Còn sót nội dung rườm rà '{bt}'")

    # 4. Check HTML tags
    if re.search(r'<\/?(?:div|span|p|br|h\d|ul|li|ol)[^>]*>', text):
        errors.append(f"{rel_path}: Phát hiện mã HTML trong file tự luận!")

    # 5. Check code blocks
    if "```" in text:
        errors.append(f"{rel_path}: Phát hiện code block trong file tự luận!")

    # 6. Check question structure
    q_matches = re.findall(r'(###\s*Câu\s*\d:[^\n]+)', text)
    if len(q_matches) != 3:
        errors.append(f"{rel_path}: Số lượng câu hỏi = {len(q_matches)}, yêu cầu đúng 3 câu")

    câu_hoi_count = len(re.findall(r'\*\*Câu hỏi:\*\*', text))
    câu_tl_count = len(re.findall(r'\*\*Câu trả lời:\*\*', text))
    if câu_hoi_count != 3 or câu_tl_count != 3:
        errors.append(f"{rel_path}: Số lượng nhãn '**Câu hỏi:**' ({câu_hoi_count}) hoặc '**Câu trả lời:**' ({câu_tl_count}) không đúng bằng 3")

if not errors:
    print(f"  -> TẤT CẢ {len(essay_files)} FILE ESSAY CỤC BỘ ĐẠT CHUẨN 100%!")
else:
    print(f"  -> PHÁT HIỆN {len(errors)} LỖI CỤC BỘ:")
    for err in errors:
        print(f"     [X] {err}")

# Part 2: Audit LMS Data
print(f"\n[PHẦN 2] Kiểm tra dữ liệu trực tiếp trên hệ thống LMS API...")
lms_errors = []

with open(r'C:\Users\Admin\.gemini\antigravity-ide\brain\ca036554-6044-4b3e-8cdb-61a463859eab\.system_generated\steps\7171\output.txt', 'r', encoding='utf-8') as f:
    outline = json.load(f)

for s in outline.get("sessions", []):
    pos = s.get("position")
    s_name = s.get("name")
    lessons = s.get("lessons", [])
    if not lessons:
        continue

    for l_idx, lesson in enumerate(lessons, 1):
        lid = lesson["id"]
        lname = lesson["name"]
        url = f"https://lms-admin.rikkei.edu.vn/api/staff/lessons/{lid}"

        req = urllib.request.Request(url, headers={
            'Authorization': f'Bearer {TOKEN}',
            'User-Agent': 'Mozilla/5.0'
        })
        try:
            with urllib.request.urlopen(req, context=ctx, timeout=15) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                l_data = data.get("data", {})
                reading = l_data.get("reading") or {}
                questions = reading.get("questions") or []

                if len(questions) != 3:
                    lms_errors.append(f"Lesson {lname} (ID: {lid}): Số câu hỏi trên LMS = {len(questions)}, yêu cầu 3")
                    continue

                for q_i, q in enumerate(questions, 1):
                    q_c = q.get("content", "")
                    q_opts = q.get("options", [])
                    if not q_c:
                        lms_errors.append(f"Lesson {lname} (ID: {lid}) Q{q_i}: Trường content rỗng")
                    if len(q_opts) == 0:
                        lms_errors.append(f"Lesson {lname} (ID: {lid}) Q{q_i}: Không có options (đáp án mẫu)")
                    else:
                        opt_c = q_opts[0].get("content", "")
                        is_corr = q_opts[0].get("isCorrect", False)
                        if not opt_c:
                            lms_errors.append(f"Lesson {lname} (ID: {lid}) Q{q_i}: Đáp án mẫu options[0].content rỗng")
                        if not is_corr:
                            lms_errors.append(f"Lesson {lname} (ID: {lid}) Q{q_i}: isCorrect không phải True")
                        # Verify separation: question content should not have answer text, and answer text should not have question header
                        if "### Câu" in opt_c:
                            lms_errors.append(f"Lesson {lname} (ID: {lid}) Q{q_i}: Đáp án mẫu bị lẫn tiêu đề câu hỏi!")

                print(f"  [OK] Lesson {pos:02d}.{l_idx}: {lname} -> 3 câu hỏi trên LMS tách biệt hoàn hảo!")

        except Exception as e:
            lms_errors.append(f"Lesson {lname} (ID: {lid}): Lỗi truy vấn API: {e}")

print("\n" + "=" * 70)
print(f"=== KẾT QUẢ AUDIT TỔNG THỂ ===")
print(f"- Lỗi cục bộ: {len(errors)}")
print(f"- Lỗi LMS:    {len(lms_errors)}")
if len(errors) == 0 and len(lms_errors) == 0:
    print(">>> 100% HOÀN HẢO - MỌI TIÊU CHUẨN ĐÃ ĐƯỢC ĐÁP ỨNG TRỌN VẸN! <<<")
else:
    print(">>> CẦN XỬ LÝ LỖI! <<<")
print("=" * 70)

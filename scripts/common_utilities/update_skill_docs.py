from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# 1. Update AGENTS.md
agents_path = str(REPO_ROOT / ".agents/AGENTS.md")
with open(agents_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_content = [
    '1. **MÔN KỸ NĂNG MỀM, PHÁT TRIỂN BẢN THÂN (SKL, SSK... ví dụ SKL104, SSK101, SSK102, SSK103...):**\n',
    '   - **Kỹ năng chủ đạo:** BẮT BUỘC dùng `soft_skills_material_builder`.\n',
    '   - **Đặc thù tối thượng:** **TUYỆT ĐỐI KHÔNG CẦN CASE STUDY DOANH NGHIỆP**. Không gượng ép đưa tên các tập đoàn vào học liệu; tập trung 100% vào tâm lý học hành vi, tình huống thực tế và phát triển năng lực cá nhân.\n',
    '   - **Mô hình triển khai:** Dựa trên **Dự án Cá nhân Tích lũy (Cumulative Personal Project / Portfolio)** xuyên suốt môn học: Sinh viên tự chọn đề tài, từng session hoàn thiện 1 phần của dự án (đầu ra session trước là đầu vào session sau). BTTH tại lớp làm Part 1 (nháp/thị phạm), BTVN về nhà làm Part 2 (hoàn thiện 100% cột mốc để bàn giao sang session sau).\n',
    '\n',
    '2. **MÔN KINH DOANH, QUẢN TRỊ & KINH TẾ (MAN, SEL, MKT, BI, FIN...):**\n',
    '   - **Bài đọc (Reading):** BẮT BUỘC dùng `ptit_reading_builder` (hoặc `qtkd-lesson-generator`). TUYỆT ĐỐI KHÔNG dùng `reading_generator` (tránh sinh code sandbox/WASM).\n',
    '   - **Bài tập về nhà (BTVN LMS):** BẮT BUỘC dùng `ptit_homework_builder` (7 phần, Rubric dạng list, KHÔNG dùng bảng Markdown Table). TUYỆT ĐỐI KHÔNG dùng `exercise_generator` (tránh sinh bài tập code).\n',
    '   - **Trắc nghiệm (Quiz):** BẮT BUỘC dùng `lxd-quiz-architect` hoặc `quizz_session` (Template 13-14 cột phẳng, chuẩn thang đo Bloom).\n',
    '   - **Case study / Bài tập lớn:** Dùng `btth-case-study-designer`.\n',
    '\n'
]

for i, l in enumerate(lines):
    if 'Chi tiết toàn bộ 29 kỹ năng' in l:
        lines[i] = l.replace('29 kỹ năng', '30 kỹ năng')
    elif '2. **MÔN LẬP TRÌNH' in l:
        lines[i] = l.replace('2.', '3.')
    elif '3. **THIẾT KẾ SLIDE:' in l:
        lines[i] = l.replace('3.', '4.')

idx_target = -1
for i, l in enumerate(lines):
    if '1. **MÔN KINH DOANH, QUẢN TRỊ & KỸ NĂNG' in l:
        idx_target = i
        break

if idx_target != -1:
    # find where section 2 starts
    idx_end = -1
    for j in range(idx_target, len(lines)):
        if '3. **MÔN LẬP TRÌNH' in lines[j] or '2. **MÔN LẬP TRÌNH' in lines[j]:
            idx_end = j
            break
    if idx_end != -1:
        lines = lines[:idx_target] + new_content + lines[idx_end:]
        with open(agents_path, 'w', encoding='utf-8') as f:
            f.writelines(lines)
        print('Updated AGENTS.md successfully!')

# 2. Update DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md
cat_path = str(REPO_ROOT / ".agents/DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md")
if os.path.exists(cat_path):
    # backup first
    dst_cat = str(REPO_ROOT / "backups/output_bak/.agents/DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md")
    os.makedirs(os.path.dirname(dst_cat), exist_ok=True)
    import shutil
    shutil.copy2(cat_path, dst_cat)
    with open(cat_path, 'r', encoding='utf-8') as f:
        cat_c = f.read()
    
    new_skill_entry = """### 30. `soft_skills_material_builder`
- **Tên:** Kỹ năng sản xuất học liệu Môn Kỹ năng mềm (Soft Skills)
- **Mục đích:** Chuyên biệt sản xuất trọn bộ học liệu cho các môn Kỹ năng mềm (mã môn `SKL`, `SSK`... ví dụ SKL104, SSK101, SSK102, SSK103...).
- **Đặc thù tối thượng:** **TUYỆT ĐỐI KHÔNG CẦN CASE STUDY DOANH NGHIỆP**. Thay vào đó, tập trung 100% vào tâm lý học hành vi, tình huống thực tế và **Dự án Cá nhân Tích lũy (Cumulative Personal Project / Portfolio)** tự chọn đề tài xuyên suốt môn học.
- **Phân công BTTH & BTVN:** BTTH tại lớp giải quyết Part 1 (nháp/thị phạm), BTVN về nhà giải quyết Part 2 (hoàn thiện 100% cột mốc để làm đầu vào cho session sau).
- **Đường dẫn:** `d:\\Tài nguyên học tập\\.agents\\skills\\soft_skills_material_builder\\SKILL.md`
"""
    if 'soft_skills_material_builder' not in cat_c:
        cat_c += "\n" + new_skill_entry
        cat_c = cat_c.replace("29 KỸ NĂNG", "30 KỸ NĂNG").replace("29 kỹ năng", "30 kỹ năng")
        with open(cat_path, 'w', encoding='utf-8') as f:
            f.write(cat_c)
        print('Updated DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md successfully!')


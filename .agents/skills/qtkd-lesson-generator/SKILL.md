---
name: qtkd-lesson-generator
description: Tự động hóa sản xuất trọn bộ học liệu môn Quản trị Kinh doanh từ Syllabus theo chuẩn LMS K26 thống nhất (áp dụng chung cho cả K25 & K26), AGENTS.md và FAIR-by-Design. Xuất bản thẳng vào learning_material/output/pms/.
---

# KỸ NĂNG: QTKD LESSON GENERATOR (TẠO TỰ ĐỘNG HỌC LIỆU QTKD CHUẨN LMS)
> **Áp dụng thống nhất 1 tiêu chuẩn LMS (K26) cho toàn bộ các môn Quản trị Kinh doanh, Kinh tế & Dữ liệu**

## 🚀 Quy trình 4 Bước Chuẩn Hóa

### Bước 1: Nạp & Đối chiếu Khung Chương trình PM
1. Đọc file PM tại `D:\Tài nguyên học tập\PMs\01_Course_PMs\[Thư mục khóa]\[Mã môn] - [Tên môn].xlsx`.
2. Xác minh: `course_code`, `session_number`, `session_title`, `lesson_number`, `lesson_title`, mục tiêu KUD và doanh nghiệp xuyên suốt.

### Bước 2: Thiết lập Thư mục Đầu ra Chuẩn Hóa
- Thư mục đích bắt buộc: `D:\Tài nguyên học tập\learning_material\output\pms\[Thư mục khóa]\[Mã môn] - [Tên môn]\Session [XX] - [Tên Buổi]\`
- Chia đúng các thư mục con chuẩn: `Bai_Doc/`, `Quiz/`, `BTTH/`, `BTVN/`, và `Datasets/` (nếu có dữ liệu CSV); tài liệu chung toàn môn đặt tại `00_Tai_Lieu_Chung/`.

### Bước 3: Sinh Học Liệu Theo Tiêu Chuẩn LMS Thống Nhất
1. **Bài đọc (`[Mã]_S[XX]_L[YY]_Reading.md`):** Kích hoạt `ptit_reading_builder` (Single Enterprise per Session, 0 từ cấm, 0 emoji).
2. **Câu hỏi tự luận (`[Mã]_S[XX]_L[YY]_Essay.md`):** 3 câu hỏi mức Nhớ (Bloom 1), 100% Pure Markdown, đồng bộ LMS qua `lms_set_lesson_reading` (`type: "TEXT"`, `points: 10.0`).
3. **Bài tập về nhà (`BTVN/[Mã]_S[XX]_BTVN_M[1-5]_BT[1-3].md`):** Kích hoạt `ptit_homework_builder`.
   - Đủ **15 bài BTVN/buổi** phân hóa kịch bản & dữ liệu độc lập theo đúng trật tự 5 mức độ tăng dần: `M1: VDCB (EASY)`, `M2: VDNC (FAIR)`, `M3: PT (MEDIUM)`, `M4: ST (GOOD)`, `M5: TK (EXCELLENT)` × 3 bài `BT1`, `BT2`, `BT3` (không đảo ngược `M2` và `M3`, không rò rỉ dữ liệu chỉ số cuối môn vào đầu môn).
   - Đủ 7 phần bắt buộc (có khai báo mã `CLO`), thời gian ≤ 60 phút, **Rubric 5 mức chất lượng định dạng 100% Bullet List (CẤM bảng Markdown Table `|---|`, không đứt chữ cuối file)**.
4. **Trắc nghiệm (Quiz – 2 loại riêng biệt, BỎ Quiz Đầu giờ):** Kích hoạt `lxd-quiz-architect`:
   - **Lesson Quiz (`[Mã]_S[XX]_L[YY]_Quiz.xlsx`):** 5 câu tình huống/file theo template duy nhất `Lesson quiz template.xlsx` (16 cột phẳng, 6 dòng, Sheet `Template Import Quiz`).
   - **Exit Quiz / Session Quiz (`[Mã]_S[XX]_Exit_Quiz.xlsx`):** Ngân hàng **45 câu Context-Driven độc lập/file** theo template bắt buộc duy nhất **`learning_material/resources/Exit quiz template.xlsx`** (14 cột phẳng trên Sheet `Template Import Quiz` + giữ nguyên Sheet `Huong dan`, 46 dòng, phương án nhiễu dựa trên nhầm lẫn nghiệp vụ phổ biến, giải thích riêng biệt từng đáp án, 0 ghép chuỗi máy móc, 0 cắt cụt từ).
   - **KHÔNG tạo Entrance Quiz (Quiz Đầu giờ).**
5. **Bài thực hành (`[Mã]_S[XX]_Practical_Lab.md` & `Phieu_Trinh_Bay_Bai_Lam.md`):** Kích hoạt `btth-case-study-designer` (4 Tasks phân tầng Bloom + thời lượng phút, Phiếu bài làm đúng `H1 -> H2` và tách đủ 4 mục sản phẩm 1-1). Khi đẩy LMS (`lms_add_practice` / `lms_update_practice`), **cắt bỏ phần Rubric** và các nhãn thừa, **mặc định đặt `isRequired: false` (không bắt buộc)**. Đồng bộ 100% `00_Tai_Lieu_Chung/` và mọi `SOP / Handout / Rubric` khi nâng cấp Syllabus mới.

### Bước 4: Thẩm Định Chất Lượng & Đồng Bộ LMS
1. Chạy kiểm toán tự động:
   ```powershell
   python "D:\Tài nguyên học tập\scripts\common_utilities\verify_learning_material.py" --course "D:\Tài nguyên học tập\learning_material\output\pms\[Thư mục khóa]\[Mã môn] - [Tên môn]"
   ```
2. Chỉ đồng bộ lên LMS (`lms_*`) sau khi đạt PASS 100% (0 lỗi).

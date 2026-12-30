> Tệp này là **tiêu chuẩn chi tiết của từng loại học liệu**. Đọc [`AGENTS.md`](../AGENTS.md) ở thư mục gốc trước.

# CHỈ THỊ BẢO VỆ DỮ LIỆU & PHẠM VI HOẠT ĐỘNG
- **Phạm vi:** Chỉ hoạt động bên trong thư mục gốc của repo đang làm việc.
- **Môn đã xong thì để nguyên:** không sửa học liệu của môn đã có trong `learning_material/output/pms/` khi chưa được nêu đích danh.
- **Zero-Deletion Policy:** Không tự ý xoá bất kỳ file/folder nào khi chưa có chỉ đạo rõ ràng từ User. Tuyệt đối bảo vệ toàn bộ tài nguyên học tập trong `learning_material/output/`.
- **Backup bắt buộc:** Trước khi chỉnh sửa/ghi đè bất kỳ file nào, sao lưu về `backups/output_bak/` (giữ nguyên cấu trúc đường dẫn tương đối). Không lưu `.bak` hay file tạm trong `learning_material/output/` hoặc `.agents/`.

---

## 🧭 ĐIỀU HƯỚNG KỸ NĂNG (ANTI-CONFUSION SKILL ROUTING)
> Danh mục chi tiết: [DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md](DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md)

1. **MÔN KỸ NĂNG MỀM & PHÁT TRIỂN BẢN THÂN (`SKL`, `SSK`...):**
   - **Skill chủ đạo:** `soft_skills_material_builder`.
   - **Đặc thù:** KHÔNG gượng ép Case Study doanh nghiệp; tập trung tâm lý học hành vi, tình huống thực tế và **Dự án Cá nhân Tích lũy (Portfolio)** xuyên suốt môn học.
2. **MÔN KINH DOANH, QUẢN TRỊ, KINH TẾ & DỮ LIỆU (`MAN`, `SEL`, `MKT`, `BI`, `FIN`, `DA`, `AI`...):**
   - **Điều phối tổng thể:** `direct_material_generator` / `qtkd-lesson-generator`.
   - **Bài đọc (Reading):** `ptit_reading_builder`.
   - **Bài tập về nhà (BTVN LMS):** `ptit_homework_builder` (7 phần, Rubric 100% Bullet List, KHÔNG bảng Markdown Table).
   - **Trắc nghiệm (Quiz):** `lxd-quiz-architect` / `quizz_session`.
   - **Bài thực hành (BTTH / Case Study):** `btth-case-study-designer`.
3. **MÔN DỰ ÁN TÍCH HỢP CUỐI KỲ (`PRJ101`, `PRJ202`, `PRJ301`, `PRJ303`, `PRJ404`...):**
   - **Skill chủ đạo:** `capstone_project_builder` (mô hình Dự án Cuối Học kỳ 3 K25 `PRJ301/PRJ303`).
   - **Đặc thù:** Cấu trúc 2 khối **`Giảng viên/`** (`01_Đáp án vấn đề ẩn`, `02_Kế hoạch giảng dạy 10 buổi`, `03_Rubric và vai trò` — 5 vai trò nhóm, cơ cấu điểm 70/30 + hệ số đóng góp đồng đẳng `0,7–1,1`) và **`Bộ đề theo ngành/`** (8–9 ngành thương hiệu thật – tình huống & dữ liệu giả định; mỗi ngành gồm `01_Ho_so_moi_tu_van_RFP.docx`, `02_Hướng dẫn từng buổi/` 10 buổi có 2 Checkpoints & Demo Day, `03_Mẫu báo cáo tiến độ/` 10 phiên cho chuỗi sản phẩm `SP1–SP9`, và `datasets/` đa bảng hàng trăm nghìn dòng kèm `ERD.md` + `data_dictionary.md` cài sẵn 11 lỗi chất lượng dữ liệu & 6–8 vấn đề kinh doanh ẩn liên bảng).
4. **BÀI ĐỌC HTML TƯƠNG TÁC:** `html-course-builder`, dựng từ `Reading.md` vào `learning_material/output/html/<Mã môn>/`.
5. **SLIDE POWERPOINT (`.pptx`):** `rikkei-course-slides`, lưu tại `learning_material/output/slides/<Mã môn>/`. Bộ `skill-1`, `skill-2`, `skill-3` là dự phòng, chỉ dùng khi được yêu cầu dựng theo template khác.
6. **ĐƯA BÀI ĐỌC LÊN LMS:** `lms-reading-upload`, chỉ khi người phụ trách yêu cầu.
7. **KIỂM TOÁN CHẤT LƯỢNG (QUALITY GATE):** `learning_material_verifier`, `fact_citation_auditor`, `fair-material-auditor`.

---

## 🎓 TIÊU CHUẨN SẢN XUẤT HỌC LIỆU LMS THỐNG NHẤT (ÁP DỤNG CHUNG CHO K25, K26 & VỀ SAU)

> [!IMPORTANT]
> **HỢP NHẤT 1 TIÊU CHUẨN LMS DUY NHẤT (CHUẨN K26 LMS):**
> Cả khóa K25 và K26 đã đồng bộ lên cùng một hệ thống LMS. Bỏ hoàn toàn tiêu chuẩn QLĐT cũ của K25 và **BỎ KHÔNG SẢN XUẤT QUIZ ĐẦU GIỜ (Entrance Quiz)**. Mọi môn học sản xuất mới/nâng cấp đều áp dụng duy nhất chuẩn cấu trúc thư mục và chuẩn học liệu LMS sau:

### 0. Cấu trúc Thư mục Chuẩn Duy Nhất (Áp dụng cho mọi môn học)
```text
learning_material/output/pms/[QTKD K25 | QTKD K26]/[Mã môn] - [Tên môn]/
├── 00_Tai_Lieu_Chung/                     (Chỉ tạo khi môn có Glossary, Workbook, Rubric tổng...)
└── Session [XX] - [Tên Buổi Học]/
    ├── Bai_Doc/                           (Reading + Essay của các Lesson)
    ├── Quiz/                              (Lesson Quiz 16 cột + Exit Quiz 14 cột)
    ├── BTTH/                              (Practical Lab + Phiếu bài làm + SOP/Template/Rubric buổi)
    ├── BTVN/                              (15 bài BTVN: M1..M5 × BT1..BT3; môn SKL/SSK: 1 bài)
    └── Datasets/                          (Chỉ tạo khi buổi có file CSV + DATA_DICTIONARY.md)
```
- **CẤM tuyệt đối** lưu script `.py`/`.ps1`, file `.bak` hay thư mục `_Archive` bên trong `learning_material/output/pms/`.

### 1. Hệ thống Trắc nghiệm (2 loại Quiz với 2 Template riêng biệt — Bỏ Quiz Đầu giờ)
- **Random vị trí đáp án đúng:** Xáo trộn tự nhiên (dao động 20%–30%/vị trí, không vượt trần 33%–35%, không 3 câu liên tiếp cùng đáp án, cấm luôn đặt ở đáp án 1/A, cấm fix cứng máy móc 25.0%). Tỷ lệ độ dài 4 phương án `max/min <= 1.35`.
- **Lesson Quiz (Quiz Bài học – 5 câu/bài học):**
  - File: `[Mã]_S[XX]_L[YY]_Quiz.xlsx`
  - **Template bắt buộc duy nhất:** `learning_material/resources/Lesson quiz template.xlsx`
  - Định dạng **16 cột phẳng** (1 dòng/câu), Sheet `Template Import Quiz`, đúng **5 câu** (6 dòng cả header):
    - 16 cột: `question_content`, `type`, `points`, `answer_1`, `answer_2`, `answer_3`, `answer_4`, `answer_5`, `answer_6`, `right_1`, `right_2`, `right_3`, `right_4`, `right_5`, `right_6`, `isCorrect`.
    - `type`: `SINGLE_CHOICE` (mặc định; hỗ trợ thêm `MULTIPLE_CHOICE`, `TEXT`, `FILL_BLANK`, `MATCHING`, `REORDER`); `points`: `1` (hoặc `20`); `isCorrect`: số nguyên `1`, `2`, `3`, hoặc `4` (hoặc `1,2,3` cho `MULTIPLE_CHOICE`); các cột không dùng để trống.
- **Exit Quiz (Quiz Cuối giờ / Session Quiz – Ngân hàng 45 câu/buổi):**
  - File: `[Mã]_S[XX]_Exit_Quiz.xlsx`
  - **Template bắt buộc duy nhất:** `learning_material/resources/Exit quiz template.xlsx`
  - Giữ nguyên cả 2 sheet gốc của template (`Template Import Quiz` + `Huong dan`).
  - Định dạng **14 cột phẳng** (1 dòng/câu), Sheet `Template Import Quiz`, đúng **45 câu hỏi độc lập hoàn toàn** (46 dòng cả header) để LMS random 15 câu:
    - 14 cột: `question_content`, `type`, `points`, `category`, `difficulty`, `answer_1`, `answer_2`, `answer_3`, `answer_4`, `isCorrect`, `explanation_1`, `explanation_2`, `explanation_3`, `explanation_4`.
    - `type`: `SINGLE_CHOICE` (mặc định) | `MULTIPLE_CHOICE`; `points`: số nguyên `1`; `category`: `BAI_MOI` (hoặc `BAI_CU` / `NONE`).
    - `difficulty`: theo sheet `Huong dan` của `Exit quiz template.xlsx` (`10` = `APPLICATION` / Vận dụng [18 câu], `11` = `ANALYSIS` / Phân tích [15 câu], `6` = `CREATIVE` / Sáng tạo [12 câu]).
    - `isCorrect`: `'1'`, `'2'`, `'3'`, hoặc `'4'` (hoặc `1,2,3` cho `MULTIPLE_CHOICE`).
    - `explanation_1..explanation_4`: Bắt buộc điền giải thích **riêng biệt, cụ thể cho TỪNG đáp án** (cả đúng lẫn sai: `Đúng. Vì ...` cho đáp án đúng, 3 câu `Sai. Vì ...` khác nhau giải thích đúng lý do sai của từng phương án nhiễu; cấm tiền tố kép `"Sai. Đúng."`, cấm copy-paste 1 câu giải thích chung cho 3 đáp án sai).
    - **Chống nhân bản, chống công thức ghép chuỗi & chống lộ đáp án:**
      + Cấm tuyệt đối dùng công thức ghép chuỗi cơ học cho câu dẫn (*"Khi triển khai... liên quan đến... (vận dụng tình huống XX), quyết định nào chuẩn xác nhất?"*) hoặc mở đầu đáp án bằng `"Thực hiện <cụm danh từ>..."` gây sai ngữ pháp tiếng Việt. Bắt buộc viết theo hướng **Context-Driven** (cho bối cảnh + số liệu/dấu hiệu thực tế → yêu cầu chẩn đoán nguyên nhân, chỉ ra lỗi logic hoặc chọn quyết định xử lý).
      + Cấm tuyệt đối dùng 3 phương án nhiễu rập khuôn, cực đoan hoặc vô lý hiển nhiên (*"Sao chép y nguyên đối thủ..."*, *"Bỏ qua hoàn toàn..."*, *"Cắt giảm toàn bộ chi phí..."*, *"Sa thải toàn bộ nhân sự..."*, *"Tắt máy chủ ban đêm..."*). Các phương án nhiễu phải là **lỗi nhầm lẫn nghiệp vụ phổ biến** (ví dụ: nhầm `Channel` với `Touchpoint`, nhầm `Reach` với `Traffic`, lệch mục tiêu `TOFU` và `BOFU`, chạy theo `Vanity Metrics`).
      + Độ khó nội dung câu hỏi phải tương xứng thực chất với mã `difficulty` (`10` Vận dụng, `11` Phân tích có số liệu đối chiếu, `6` Sáng tạo/tối ưu có ràng buộc).
      + Cấm nhân bản (clone) bộ 4 phương án qua nhiều câu hỏi; cấm mở đầu đáp án đúng hàng loạt bằng từ khóa gợi ý (`"Bắt buộc..."`, `"Luôn luôn..."`); cấm chèn cụm đệm giống hệt nhau ở đuôi 4 phương án; cấm cắt cụt từ tiếng Việt ở cuối phương án/giải thích; cấm lồng ngoặc kép `(...(...))` khi Việt hóa thuật ngữ.
- **TUYỆT ĐỐI KHÔNG sản xuất Entrance Quiz (Quiz Đầu giờ)** và **TUYỆT ĐỐI KHÔNG dùng lẫn template** giữa Lesson Quiz và Exit Quiz.

### 2. Bộ 15 Bài tập về nhà (BTVN LMS) mỗi Session
> **Ngoại lệ:** môn kỹ năng (`SKL`, `SSK`) làm **1 bài mỗi Session** (`[Mã]_S[XX]_BTVN.md`), theo `soft_skills_material_builder`. Chuẩn 15 bài dưới đây áp dụng cho môn chuyên ngành; quy định Rubric áp dụng cho cả hai.

- Mỗi Session sản xuất đủ **15 bài BTVN** = **5 mức độ Bloom tăng dần × 3 bài/mức (`BT1`, `BT2`, `BT3`)** phục vụ cơ chế bốc bài trên LMS (tuyệt đối không đảo ngược `M2` và `M3`):
  - `M1` (`EASY` / VDCB – Vận dụng cơ bản, 40–45 phút): `BT1`, `BT2`, `BT3`
  - `M2` (`FAIR` / VDNC – Vận dụng nâng cao, 45 phút): `BT1`, `BT2`, `BT3`
  - `M3` (`MEDIUM` / PT – Phân tích, 50 phút): `BT1`, `BT2`, `BT3`
  - `M4` (`GOOD` / ST – Sáng tạo, 55 phút): `BT1`, `BT2`, `BT3`
  - `M5` (`EXCELLENT` / TK – Thiết kế, 60 phút): `BT1`, `BT2`, `BT3`
- **Phân hóa độc lập & chống rò rỉ kiến thức (Zero Boilerplate & Anti-Scope-Leakage):**
  - Cả 15 bài trong Session phải khác biệt thực chất ở Bối cảnh (`## 2`), Tình huống (`## 3`), Dữ liệu đầu vào (`## 4`), Nhiệm vụ (`## 5`), Sản phẩm đầu ra (`## 6`) và Rubric (`## 7`), nâng dần mức tự chủ và độ sâu tư duy từ `M1` đến `M5` (trong khung `<= 60 phút`).
  - Khai báo đầy đủ mã `CLO` trong `## 1. Thông tin bài tập`. Tuyệt đối không đưa bảng chỉ số tài chính/hiệu suất của các buổi cuối môn (`CTR, CR, CPA, ROAS`, ngân sách) vào các buổi định tính/hành vi/nội dung đầu môn.
- **Rubric BTVN chuẩn LMS:** 100% **Bullet List** thiết kế đủ 5 mức chất lượng (*Xuất sắc, Giỏi, Khá, Trung bình, Yếu/Kém*), TUYỆT ĐỐI CẤM bảng Markdown Table `|---|` và kiểm tra không bị cắt cụt chữ cuối file.

### 3. Bài thực hành tại lớp (Practical Lab) & Học liệu Bổ trợ Dự án chuẩn LMS
- `Practical_Lab.md` lưu đầy đủ bối cảnh, dữ liệu, Rubric và **4 Tasks phân tầng rõ cấp độ Bloom kèm thời lượng phút từng Task** (`<= 60 phút`). `Phieu_Trinh_Bay_Bai_Lam.md` tuân thủ phân cấp `H1 -> H2` (cấm nhảy `# -> ###`) và tách đủ **4 mục sản phẩm độc lập 1-1** với 4 Tasks (cấm gộp chung `Task 2 & 3`).
- Khi nâng cấp Syllabus phiên bản mới (Ver 2...): Bắt buộc rà soát và đồng bộ 100% tài liệu chung (`00_Tai_Lieu_Chung/Workbook.xlsx`, `Workbook_Guide.md`, `Glossary.md`) và toàn bộ `SOP / Handout / Template / Rubric` (khớp số lượng & tên Tab, trọng số chấm điểm, gỡ bỏ triệt để mọi khái niệm/công cụ/chỉ số đã lược bỏ, kiểm tra chéo ví dụ mẫu khớp ngưỡng Benchmark nội tại, sản xuất đủ mọi học liệu bổ trợ trong Syllabus).
- Khi đẩy lên LMS (`lms_add_practice` / `lms_update_practice`): **CẮT BỎ phần Rubric**, loại bỏ các nhãn thừa (`(4 TASKS BẮT BUỘC)`, `(15 phút - 2.5 Điểm)`) và **mặc định đặt `isRequired: false` (không bắt buộc)**. Với các buổi Thực hành/Bảo vệ chưa có Lesson trên LMS, tạo `Lesson 1` gắn bài đọc Handout/SOP/Quy chế để triệt tiêu lỗi `SESSION_NO_LESSON`.

### 4. Bài đọc & Câu hỏi tự luận (Readings & Essays)
- **Bài đọc (`[Mã]_S[XX]_L[YY]_Reading.md`):** Dung lượng **`1.200 – 1.800 từ` văn bản thuần**; phân cấp chuẩn `H1 -> H2 -> H3` (có `<h1>`/`#` đầu bài, cấm nhảy `H1 -> H3` hoặc `H2 -> H4`); đủ 8 thành phần đúng thứ tự (`Mục tiêu` → `Kết nối bài học` bắt buộc ở mọi bài → `Tình huống dẫn nhập` có sơ đồ `mermaid` chuẩn, nêu mâu thuẫn nghiệp vụ và kết thúc bằng câu hỏi `?` → `Lý thuyết cốt lõi` bao phủ 100% ý trong Syllabus đúng trình tự tiên quyết → `Vận dụng giải quyết tình huống` → `Tổng kết` đứng trước `Lưu ý` → `Tài liệu tham khảo` tối thiểu 3–5 nguồn APA 7th); thuật ngữ tiếng Anh bọc `<dfn title="...">`, bảng Markdown bọc `<div class="overflow-x-auto">`, 0 Text Emoji Unicode, 0 từ cấm (`QUY_CHUAN_TU_NGU_HOC_THUAT.md`).
- **Câu hỏi tự luận (`[Mã]_S[XX]_L[YY]_Essay.md`):** Đúng **3 câu hỏi**, tuân thủ phân cấp `H1 -> H2 -> H3` (có thẻ `##` trước `### Câu 1..3`), gắn ngữ cảnh bài học tránh hỏi chép lại định nghĩa. Khi nạp lên LMS qua `lms_set_lesson_reading`: nạp 3 câu vào `questions` với `type: "TEXT"`, `points: 10.0` kèm Model Answer chuẩn.

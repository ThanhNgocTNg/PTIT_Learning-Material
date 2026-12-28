---
name: lxd-quiz-architect
description: Chuyên gia thiết kế hệ thống câu hỏi Quiz chuẩn LMS thống nhất (Lesson Quiz 5 câu theo Lesson quiz template.xlsx 16 cột phẳng và Exit Quiz / Session Quiz cuối giờ 45 câu theo Exit quiz template.xlsx 14 cột phẳng; bỏ Quiz đầu giờ). Đáp ứng thang đo Bloom, chống nhân bản đáp án và giải thích riêng biệt từng phương án.
skill_id: lxd-quiz-architect
domain: Curriculum Design & Assessment
evidence_strength: Strong
evidence_sources:
  - "Anderson, L. W., & Krathwohl, D. R. (2001). A taxonomy for learning, teaching, and assessing. Longman."
  - "Haladyna, T. M., & Rodriguez, M. C. (2013). Developing and validating test items. Routledge."
inputs:
  quiz_type: "Loại Quiz: Lesson (5 câu) hoặc Exit / Session (ngân hàng 45 câu). Bỏ không dùng Quiz đầu giờ."
  topic_content: "Nội dung lý thuyết hoặc bối cảnh bài học/buổi học cần kiểm tra"
  bloom_distribution: "Phân bổ số lượng câu hỏi theo thang đo Bloom (tùy chọn)"
outputs:
  excel_file: "File .xlsx chuẩn LMS (Lesson Quiz: template Lesson quiz template.xlsx 16 cột phẳng 5 câu; Exit Quiz: template Exit quiz template.xlsx 14 cột phẳng + sheet Huong dan, 45 câu để LMS bốc 15 câu)"
tags:
  - quiz-design
  - assessment
  - bloom-taxonomy
  - excel
  - lxd
---

# KỸ NĂNG: LXD QUIZ ARCHITECT (CHUYÊN GIA THIẾT KẾ QUIZ CHUẨN LMS)

Thiết kế 2 loại bộ đề trắc nghiệm chuẩn LMS thống nhất cho mọi môn học (**bỏ không dùng Quiz đầu giờ**).

## 🧠 Nguyên tắc Khảo thí & Ra đề (Psychometric Principles)
1. **Context-Driven & Cấm công thức ghép chuỗi cơ học (Anti-Template-Boilerplate):**
   - Mọi câu hỏi (cả Lesson Quiz lẫn Exit Quiz) bắt buộc đặt trong tình huống doanh nghiệp thực tế có số liệu hoặc dấu hiệu cụ thể (1–3 dòng), yêu cầu chẩn đoán nguyên nhân, chỉ ra lỗi logic hoặc chọn quyết định xử lý.
   - **Cấm tuyệt đối** hỏi học thuộc lòng định nghĩa (*"Theo tác giả X, khái niệm... là gì?"*) và **cấm tuyệt đối** dùng một khuôn ghép chuỗi lặp lại hàng loạt (*"Khi triển khai hoạt động... liên quan đến... (vận dụng tình huống XX), quyết định nào chuẩn xác nhất?"*).
   - **Cấm tuyệt đối** ghép công thức `"Thực hiện + <cụm danh từ>"` ở đầu đáp án gây sai ngữ pháp tiếng Việt, và cấm nhân bản (clone) bộ 4 phương án qua nhiều câu hỏi.
2. **Phương án nhiễu hợp lý & Chống lộ đáp án (Plausible Distractors & Anti-Giveaway):**
   - 3 phương án sai bắt buộc phản ánh **các nhầm lẫn nghiệp vụ phổ biến** (ví dụ: nhầm `Channel` với `Touchpoint`, nhầm `Reach` với `Traffic`, lệch mục tiêu `TOFU` và `BOFU`, dồn quá mức nội dung bán hàng làm giảm Organic Reach, chạy theo `Vanity Metrics`).
   - **Cấm tuyệt đối** các đáp án sai cực đoan, phi thực tế hoặc vô lý hiển nhiên (*"Sao chép y nguyên đối thủ..."*, *"Bỏ qua hoàn toàn..."*, *"Cắt giảm toàn bộ chi phí..."*, *"Sa thải toàn bộ nhân sự..."*, *"Tắt hệ thống máy chủ ban đêm..."*).
   - Cấm *"Tất cả đều đúng/sai"*; cấm lặp từ khóa mở đầu gợi ý ở đáp án đúng (`"Bắt buộc..."`, `"Luôn luôn..."`); cấm để lộ ngoặc tiếng Anh đơn lẻ ở riêng đáp án đúng.
3. **Độ dài đồng nhất tự nhiên & Chống đứt chữ:** Tỷ lệ độ dài phương án dài nhất / ngắn nhất $\le 1.35$; viết cân xứng tự nhiên, không nối đuôi cụm từ đệm vô nghĩa giống nhau cho cả 4 đáp án; **tuyệt đối không cắt chuỗi theo ký tự (`s[:N]`) làm đứt từ tiếng Việt** ở cuối phương án hoặc lời giải thích.
4. **Giải thích sâu bản chất cho TỪNG đáp án (Per-Option Specific Explanations):** Trong Exit Quiz, bắt buộc giải thích rõ cơ chế chuyên môn *"Tại sao đúng / Tại sao sai"* cho cả 4 phương án (`Đúng. Vì ...` cho đáp án đúng, và **3 câu `Sai. Vì ...` hoàn toàn khác nhau** chỉ rõ điểm sai nghiệp vụ của từng phương án nhiễu; cấm copy-paste 1 câu giải thích chung cho 3 phương án sai; cấm chỉ lặp lại câu khẳng định hời hợt; cấm tiền tố kép `"Sai. Đúng."`).
5. **Độ khó thực chất khớp mã `difficulty` & Chống thiên kiến vị trí:** Câu gán mã `10` (Vận dụng), `11` (Phân tích có số liệu đối chiếu), `6` (Sáng tạo/tối ưu có ràng buộc) phải có độ sâu tư duy tương xứng thực chất (không gán nhãn `10/11/6` cho câu mức Nhớ/Hiểu). Phân bổ tự nhiên đáp án đúng ở 4 vị trí (20%–30%/vị trí, tối đa 33%–35%, không 3 câu liên tiếp trùng đáp án).
6. **Chuẩn thuật ngữ học thuật tiếng Việt:** 0 emoji, 0 từ cấm theo `QUY_CHUAN_TU_NGU_HOC_THUAT.md` (*mổ xẻ, giải phẫu, rơi rụng, nhức nhối, ép khách, nhồi nhét, ảo tưởng...*), không lồng ngoặc kép `(...(...))` khi chú thích thuật ngữ tiếng Anh.

---

## 🛠️ Hướng dẫn Thực thi theo Loại Quiz (2 Template riêng biệt)

### 1. `quiz_type = "Lesson"` (Quiz Bài học – 5 Câu)
- **Template bắt buộc duy nhất:** `learning_material/resources/Lesson quiz template.xlsx`
- **Tên tệp:** `[Mã]_S[XX]_L[YY]_Quiz.xlsx`
- **Tên Sheet:** `Template Import Quiz`
- **Cấu trúc (16 cột phẳng, 1 dòng/câu):**
  `question_content`, `type`, `points`, `answer_1`, `answer_2`, `answer_3`, `answer_4`, `answer_5`, `answer_6`, `right_1`, `right_2`, `right_3`, `right_4`, `right_5`, `right_6`, `isCorrect`
- **Giá trị chuẩn:** `type` = `SINGLE_CHOICE` (mặc định; hỗ trợ thêm `MULTIPLE_CHOICE`, `TEXT`, `FILL_BLANK`, `MATCHING`, `REORDER`); `points` = `1` (hoặc `20`); `answer_1..4` = 4 phương án; `isCorrect` = `'1'`, `'2'`, `'3'`, hoặc `'4'` (hoặc `'1,2,3'` cho `MULTIPLE_CHOICE`); cột không dùng để trống.
- **Tổng số dòng:** Đúng **5 câu** (**6 dòng** cả header).
- **Phân bổ 5 câu:** Câu 1 Thông hiểu; Câu 2–3 Vận dụng; Câu 4–5 Phân tích.

### 2. `quiz_type = "Exit"` / `"Session"` (Quiz Cuối giờ / Session Quiz – Ngân hàng 45 Câu)
- **Template bắt buộc duy nhất:** `learning_material/resources/Exit quiz template.xlsx` (load trực tiếp từ file gốc, giữ nguyên cả 2 sheet `Template Import Quiz` và `Huong dan`).
- **Tên tệp:** `[Mã]_S[XX]_Exit_Quiz.xlsx`
- **Tên Sheet dữ liệu:** `Template Import Quiz`
- **Cấu trúc (14 cột phẳng, 1 dòng/câu):**
  `question_content`, `type`, `points`, `category`, `difficulty`, `answer_1`, `answer_2`, `answer_3`, `answer_4`, `isCorrect`, `explanation_1`, `explanation_2`, `explanation_3`, `explanation_4`
- **Giá trị chuẩn theo Sheet `Huong dan` của `Exit quiz template.xlsx`:**
  - `type`: `SINGLE_CHOICE` (mặc định) | `MULTIPLE_CHOICE`
  - `points`: Số nguyên `1`
  - `category`: `BAI_MOI` (hoặc `BAI_CU` | `NONE`)
  - `difficulty`: Số nguyên `10` (`APPLICATION` / Vận dụng, 18 câu: Câu 1–18), `11` (`ANALYSIS` / Phân tích, 15 câu: Câu 19–33), `6` (`CREATIVE` / Sáng tạo, 12 câu: Câu 34–45)
  - `isCorrect`: `'1'`, `'2'`, `'3'`, hoặc `'4'` (hoặc `'1,2,3'` nếu `MULTIPLE_CHOICE`)
  - `explanation_1..4`: Điền đủ 4 lời giải thích **riêng biệt cho từng phương án** (`Đúng. Vì ...` cho đáp án đúng; 3 câu `Sai. Vì ...` riêng biệt cho 3 phương án sai)
- **Tổng số dòng:** **46 dòng** trên `Template Import Quiz` (1 header + **45 câu hỏi độc lập**) để LMS bốc ngẫu nhiên 15 câu.

*(Lưu ý: **KHÔNG sản xuất Quiz Đầu giờ / Entrance Quiz**.)*

---

## 🔍 Checklist trước khi Xuất File
- [ ] Đúng template riêng biệt: Lesson Quiz dùng duy nhất `Lesson quiz template.xlsx` (16 cột phẳng, 5 câu); Exit Quiz (Session Quiz) dùng duy nhất `Exit quiz template.xlsx` (14 cột phẳng + sheet `Huong dan`, 45 câu).
- [ ] Không dùng lẫn template giữa Lesson Quiz và Exit Quiz.
- [ ] 45 câu hỏi Exit Quiz có 45 bộ đáp án hoàn toàn độc lập (0 clone), 0 từ khóa lộ đáp án (`"Bắt buộc..."`), 0 ngoặc lồng lỗi `(...(...))`.
- [ ] Tỷ lệ độ dài 4 phương án $\le 1.35$; phân bổ vị trí đáp án đúng tự nhiên (20%–30%, không 3 câu liên tiếp trùng đáp án).
- [ ] Exit Quiz đủ 4 cột giải thích riêng biệt cho từng phương án (`Đúng. Vì ...` / 3 câu `Sai. Vì ...` khác nhau), 0 tiền tố kép, 0 từ cấm, 0 emoji.

---
name: quizz_session
description: Generate comprehensive session-level Exit Quizzes (Session Quiz / Quiz Cuối giờ - 45 questions bank) strictly adhering to the official 14-column flat template (learning_material/resources/Exit quiz template.xlsx). Entrance Quiz is deprecated. Target output language is 100% Accented Vietnamese.
---

# Session Exit Quiz Generator Skill — Official `Exit quiz template.xlsx` Standard

## 1. Mục tiêu (Objective)
Thiết kế ngân hàng câu hỏi **Exit Quiz (Session Quiz / Quiz Cuối giờ)** bám sát tuyệt đối file template chuẩn **`learning_material/resources/Exit quiz template.xlsx`** (giữ nguyên cả 2 sheet `Template Import Quiz` và `Huong dan`), định dạng phẳng **14 cột**, chứa đúng **45 câu hỏi tình huống hoàn toàn độc lập** (46 dòng cả header) để LMS bốc ngẫu nhiên 15 câu cho mỗi lượt làm bài của sinh viên.

> **Lưu ý bắt buộc:**
> - Hệ thống **BỎ KHÔNG DÙNG QUIZ ĐẦU GIỜ (Entrance Quiz)**.
> - **Lesson Quiz (5 câu/bài):** Dùng duy nhất `learning_material/resources/Lesson quiz template.xlsx` (16 cột phẳng).
> - **Exit Quiz / Session Quiz (45 câu/buổi):** Dùng duy nhất **`learning_material/resources/Exit quiz template.xlsx`** (14 cột phẳng + sheet `Huong dan`). Tuyệt đối không dùng tên template cũ hay dùng lẫn 2 template!

## 2. Phân bổ 45 Câu Ngân Hàng Exit Quiz (`category = 'BAI_MOI'`)
- **STT 1–18 (18 câu):** Vận dụng nghiệp vụ (`difficulty = 10` — tương ứng `APPLICATION` / `Vận dụng` theo sheet `Huong dan`).
- **STT 19–33 (15 câu):** Phân tích & chẩn đoán lỗi (`difficulty = 11` — tương ứng `ANALYSIS` / `Phân tích` theo sheet `Huong dan`).
- **STT 34–45 (12 câu):** Sáng tạo & thiết kế giải pháp tối ưu (`difficulty = 6` — tương ứng `CREATIVE` / `Sáng tạo` theo sheet `Huong dan`).
- *Bảng mã `difficulty` hợp lệ theo sheet `Huong dan` của `Exit quiz template.xlsx`:*
  `1 = EASY = Dễ | 2 = MEDIUM = Trung bình | 3 = HARD = Khó | 4 = ADVANCED_APPLICATION = Vận dụng chuyên sâu | 5 = ADVANCED_ANALYSIS = Phân tích chuyên sâu | 6 = CREATIVE = Sáng tạo | 7 = COMPREHENSION = Thông hiểu | 8 = BASIC_APPLICATION = Vận dụng sơ bộ | 9 = BASIC_ANALYSIS = Phân tích sơ bộ | 10 = APPLICATION = Vận dụng | 11 = ANALYSIS = Phân tích`.

## 3. Quy chuẩn Khảo thí & Chống Lỗi Nghiêm Ngặt (Mandatory Psychometric Guardrails)
1. **Context-Driven & 45 câu hỏi hoàn toàn độc lập (Zero Boilerplate & Zero Cloning):**
   - Mỗi câu hỏi phải đưa ra bối cảnh doanh nghiệp + con số/hiện tượng thực tế cụ thể và yêu cầu chẩn đoán vấn đề hoặc ra quyết định quản trị tương xứng thực chất với mã `difficulty` (`10` Vận dụng, `11` Phân tích số liệu, `6` Sáng tạo/tối ưu có ràng buộc).
   - **Cấm tuyệt đối** dùng khuôn ghép chuỗi cơ học (*"Khi triển khai... liên quan đến... (vận dụng tình huống XX), quyết định nào chuẩn xác nhất?"*), cấm ghép `"Thực hiện + <cụm danh từ>"` gây sai ngữ pháp tiếng Việt, và cấm nhân bản (clone) bộ 4 phương án trả lời qua nhiều câu hỏi.
2. **Phương án nhiễu nghiệp vụ thực tế & Tự hàm chứa ngữ cảnh (Plausible Distractors):**
   - 3 phương án sai bắt buộc là **nhầm lẫn nghiệp vụ phổ biến** (ví dụ: nhầm `Channel` vs `Touchpoint`, `Reach` vs `Traffic`, `TOFU` vs `BOFU`, `Vanity Metrics` vs `Actionable Metrics`).
   - **Cấm tuyệt đối** các phương án nhiễu vô lý/rập khuôn (*"Sao chép y nguyên đối thủ..."*, *"Bỏ qua hoàn toàn..."*, *"Cắt giảm toàn bộ chi phí..."*, *"Sa thải toàn bộ nhân sự..."*); cấm cụm tham chiếu phụ thuộc (*"trong slide"*, *"theo bài đọc"*).
3. **Chống lộ đáp án (Anti-Giveaway):**
   - Cấm mở đầu đáp án đúng lặp đi lặp lại bằng từ khóa gợi ý như `"Bắt buộc ..."`, `"Luôn luôn ..."`.
   - Cấm để riêng đáp án đúng chứa cụm thuật ngữ tiếng Anh trong ngoặc `(English)` trong khi 3 đáp án nhiễu không có.
   - Cấm *"Tất cả đều đúng/sai"*, *"Cả A và B"*.
4. **Đồng nhất độ dài tự nhiên & Chống đứt chữ cuối câu:** Tỷ lệ độ dài $\max(\text{len}) / \min(\text{len}) \le 1.35$. Viết 4 phương án cân xứng tự nhiên; **cấm** nối thêm cùng một cụm từ đệm máy móc vào cuối các phương án và **tuyệt đối không cắt chuỗi theo ký tự làm đứt từ tiếng Việt** ở cuối phương án hoặc ô giải thích.
5. **Giải thích riêng biệt cho TỪNG phương án (`explanation_1..explanation_4`):**
   - Theo đúng yêu cầu tại sheet `Huong dan` của `Exit quiz template.xlsx`: *"Giải thích cho TỪNG đáp án (đúng lẫn sai) — sinh viên xem lại bài sẽ thấy giải thích của mọi đáp án"*.
   - Phương án đúng bắt đầu bằng `Đúng. Vì ...` (nêu rõ cơ chế/nguyên lý đúng).
   - **3 phương án sai bắt buộc có 3 lời giải thích KHÁC NHAU** (`Sai. Vì ...`), chỉ rõ tại sao từng phương án cụ thể đó sai trong bối cảnh câu hỏi. **CẤM TUYỆT ĐỐI** copy-paste cùng một câu giải thích chung chung cho cả 3 phương án sai!
   - Cấm tiền tố kép `"Sai. Đúng."` hoặc `"Đúng. Sai."`.
6. **Chống thiên kiến vị trí (Anti-Position Bias):** Phân bổ tự nhiên đáp án đúng ở 4 vị trí `1, 2, 3, 4` (dao động 20%–30%/vị trí, không quá 33%–35%, không 3 câu liên tiếp trùng vị trí đáp án đúng).
7. **Ngôn ngữ & Thuật ngữ chuẩn:** 100% tiếng Việt có dấu chuẩn xác, 0 từ cấm, 0 emoji Unicode. Khi Việt hóa thuật ngữ chuyên môn dạng `Tiếng Việt (English)`, kiểm tra kỹ để **tuyệt đối không sinh lỗi lồng ngoặc kép** `(...(...))`.

## 4. Đặc tả Kỹ thuật 14 Cột Phẳng (`learning_material/resources/Exit quiz template.xlsx`)
- **Cách khởi tạo file chuẩn:** Load trực tiếp workbook từ `learning_material/resources/Exit quiz template.xlsx` bằng `openpyxl.load_workbook(...)`, sao chép style chuẩn của dòng mẫu (font Calibri 11, wrap_text, border), xóa 3 dòng ví dụ mẫu của template rồi ghi đúng 45 câu hỏi vào dòng `2..46` trên sheet `Template Import Quiz`, đồng thời **giữ nguyên vẹn sheet `Huong dan`**.
- **Tên tệp xuất bản:** `[Mã_Môn]_S[XX]_Exit_Quiz.xlsx` (đặt trong thư mục `Session [XX] - [Tên Buổi Học]/Quiz/`).
- **14 cột trên Sheet `Template Import Quiz`:**
  1. `question_content` *(Bắt buộc)*: Nội dung câu hỏi tình huống (không đánh số `Câu 1:` ở đầu).
  2. `type`: `'SINGLE_CHOICE'` (mặc định) | `'MULTIPLE_CHOICE'`.
  3. `points`: Số nguyên `1` (mặc định `1`).
  4. `category`: `'BAI_MOI'` (hoặc `'BAI_CU'` | `'NONE'`).
  5. `difficulty`: Số nguyên `10` (câu 1–18), `11` (câu 19–33), `6` (câu 34–45).
  6. `answer_1`, `answer_2`, `answer_3`, `answer_4`: Nội dung 4 phương án trả lời.
  7. `isCorrect` *(Bắt buộc)*: Thứ tự đáp án đúng `'1'`, `'2'`, `'3'`, hoặc `'4'` (hoặc `'1,2,3'` nếu `MULTIPLE_CHOICE`).
  8. `explanation_1`, `explanation_2`, `explanation_3`, `explanation_4`: Giải thích chi tiết, riêng biệt cho từng đáp án `1..4` (`Đúng. Vì ...` / `Sai. Vì ...`).

---
name: soft_skills_material_builder
description: >-
  Kỹ năng chuyên biệt sản xuất trọn bộ học liệu cho các môn Kỹ năng mềm (Soft Skills - mã môn SKL, SSK... như SKL104, SSK101, SSK102, SSK103...). Đặc thù cốt lõi: TUYỆT ĐỐI KHÔNG CẦN CASE STUDY DOANH NGHIỆP, tập trung 100% vào phát triển năng lực cá nhân, tâm lý học hành vi, tình huống thực tế và Dự án Cá nhân Tích lũy (Cumulative Personal Project / Portfolio) xuyên suốt môn học theo chuẩn LMS K26 thống nhất.
---

# KỸ NĂNG: SOFT SKILLS MATERIAL BUILDER (SẢN XUẤT HỌC LIỆU MÔN KỸ NĂNG MỀM CHUẨN LMS)
> **Chuyên môn hóa sản xuất học liệu các môn Kỹ năng mềm theo 1 tiêu chuẩn LMS K26 duy nhất**

---

## 🧭 TRIẾT LÝ SƯ PHẠM CỐT LÕI (3 NGUYÊN TẮC BẤT BIẾN)
1. **TUYỆT ĐỐI KHÔNG CẦN CASE STUDY DOANH NGHIỆP:** Không gượng ép đưa các tập đoàn (FPT, VinFast, Viettel, Base...) vào làm bối cảnh; tập trung vào phát triển năng lực cá nhân, tâm lý học hành vi, tình huống thực tế đời thường/công sở và phương pháp thực hành ngay.
2. **DỰ ÁN CÁ NHÂN TÍCH LŨY XUYÊN SUỐT (PORTFOLIO):** Mỗi sinh viên tự chọn 01 đề tài cá nhân; từng Session hoàn thiện một cột mốc mà đầu ra buổi trước là đầu vào buổi sau, cuối môn xuất bản 01 sản phẩm cá nhân hoàn chỉnh.
3. **PHÂN CÔNG MẬT THIẾT BTTH (TẠI LỚP) – BTVN (VỀ NHÀ):** BTTH tại lớp làm Part 1 (nháp/thị phạm/nhận góp ý); BTVN về nhà làm Part 2 (hoàn thiện 100% cột mốc để bàn giao sang Session sau).

---

## 🏗️ QUY CHUẨN ĐÓNG GÓI TỪNG LOẠI TÀI NGUYÊN HỌC LIỆU
- **Cấu trúc thư mục chuẩn mỗi buổi học (`Session [XX] - [Tên Buổi]/`):** `Bai_Doc/` (Reading + Essay), `Quiz/` (Lesson Quiz + Exit Quiz), `BTTH/` (Practical Lab), `BTVN/` (1 bài BTVN). Tài liệu chung toàn môn (nếu có) đặt tại `00_Tai_Lieu_Chung/`.

### 1. BÀI ĐỌC (`[Mã môn]_S[XX]_L[YY]_Reading.md`)
- **`# Lesson X: [Tên chính xác 100% trong Khung PM]`** (bỏ tiền tố `Bài Đọc X.Y:`).
- **`## 1. Mục tiêu bài học`:** 3–4 gạch đầu dòng gắn động từ Bloom và mã CLO.
- **`## 2. Tình huống dẫn nhập: [Tên tình huống ngắn gọn]`:** *(Quy chuẩn riêng cho môn Kỹ năng mềm — khác với các môn QTKD/Dữ liệu)* BẮT BUỘC mở đầu bằng tiền tố **`Tình huống dẫn nhập: `** theo sau là tên tình huống thực tế cá nhân/công sở ngắn gọn (Ví dụ: `## 2. Tình huống dẫn nhập: Cú sốc phòng thi của Huyền`), kết thúc bằng `**Câu hỏi dẫn nhập:**`.
- **`## 3. Nội dung chính chi tiết`:** Đề mục cấp 3 (`### 1.1...`) khớp 100% Khung PM, giải nghĩa thuật ngữ và bảng so sánh rõ ràng.
- **`## 4. Vận dụng kiến thức giải quyết tình huống: [Tên giải pháp ngắn gọn]`:** Bắt đầu bằng tiền tố **`Vận dụng kiến thức giải quyết tình huống: `**, hướng dẫn từng bước áp dụng lý thuyết Phần 3 giải quyết bài toán Phần 2.
- **`## 5. Tổng kết`:** Summary Box cô đọng 3 thông điệp then chốt. Đặt trước Lưu ý, như chuẩn chung.
- **`## 6. Lưu ý`:** Hộp Đỏ Cảnh báo rủi ro & Hộp Xanh Định hướng giải pháp (hoặc bảng lỗi – nguyên nhân – giải pháp).
- **`## 7. Tài liệu tham khảo`:** 3–5 nguồn học thuật chuẩn quốc tế (APA).

### 2. BÀI THỰC HÀNH TẠI LỚP (`[Mã môn]_S[XX]_Practical_Lab.md`)
- **Không ghi mốc thời lượng cố định** (số phút) trong Header và tiêu đề nhiệm vụ để giảng viên chủ động điều phối.
- **Khi đẩy LMS (`lms_add_practice`):** Cắt bỏ hoàn toàn mục Rubric và các nhãn thừa (`(4 TASKS BẮT BUỘC)`, `(15 phút - 2.5 Điểm)`).
- Cuối bài có hộp chỉ dẫn kế thừa sản phẩm sang phần BTVN.

### 3. BÀI TẬP VỀ NHÀ (1 BÀI MỖI BUỔI)
> [!IMPORTANT]
> Môn kỹ năng làm **1 bài tập về nhà mỗi Session**, không làm bộ 15 bài `M1..M5 × BT1..BT3` của môn chuyên ngành. Đây là quyết định tạm thời của người phụ trách (28/12/2026), áp dụng cho cả môn mới như SSK204, SSK205 cho đến khi có thông báo khác.

- Lưu tại `Session [XX] - [Tên Buổi]/BTVN/[Mã môn]_S[XX]_BTVN.md`; mã bài tập trong mục 1 là `[Mã môn]_S[XX]_BTVN`.
- Bài tập là Phần 2 của BTTH: dùng sản phẩm nháp làm tại lớp làm đầu vào, hoàn thiện cột mốc của Dự án Cá nhân Tích lũy, và sản phẩm nộp là đầu vào của buổi sau.
- Đủ 7 phần theo `ptit_homework_builder`, thời gian không quá 60 phút, hình thức cá nhân. Mục "Mức độ" ghi `Vận dụng thực tế (Nối tiếp BTTH Part 1)`. Các quy định riêng cho bộ 15 bài trong skill đó không áp dụng.
- Tham khảo cách nối BTTH với BTVN: `SKL104_S02_BTVN.md`, `SKL105_S02_BTVN.md` (chỉ đọc; không lấy làm mẫu từ ngữ vì viết trước quy chuẩn).
- **Rubric:** 100% Bullet List phân cấp, **TUYỆT ĐỐI CẤM bảng Markdown Table `|---|`**.

### 4. CÂU HỎI TỰ LUẬN (`[Mã môn]_S[XX]_L[YY]_Essay.md`)
- Đúng **3 câu hỏi/file**, gắn với tình huống của bài để kiểm tra mức độ hiểu, không hỏi chép lại định nghĩa; 100% Pure Markdown, đồng bộ LMS qua `lms_set_lesson_reading` (`type: "TEXT"`, `points: 10.0`).

### 5. HỆ THỐNG TRẮC NGHIỆM CHUẨN LMS (2 LOẠI QUIZ — BỎ QUIZ ĐẦU GIỜ)
Mỗi môn học trang bị **2 loại Quiz** theo 2 template riêng biệt (**KHÔNG sản xuất Entrance Quiz / Quiz Đầu giờ**):
1. **Lesson Quiz (5 câu/bài học):**
   - File `[Mã môn]_S[XX]_L[YY]_Quiz.xlsx`, template duy nhất `learning_material/resources/Lesson quiz template.xlsx` (16 cột phẳng: `question_content`, `type`, `points`, `answer_1..6`, `right_1..6`, `isCorrect`, Sheet `Template Import Quiz`, 6 dòng).
2. **Exit Quiz / Session Quiz (Quiz Cuối giờ – Ngân hàng 45 câu/buổi):**
   - File `[Mã môn]_S[XX]_Exit_Quiz.xlsx`, template bắt buộc duy nhất **`learning_material/resources/Exit quiz template.xlsx`** (**14 cột phẳng** trên Sheet `Template Import Quiz` + giữ nguyên Sheet `Huong dan`, 46 dòng), đủ 45 câu độc lập (18 câu `difficulty=10`, 15 câu `difficulty=11`, 12 câu `difficulty=6`, `category=BAI_MOI`) để LMS bốc ngẫu nhiên 15 câu.
   - Đủ 4 cột giải thích riêng biệt cho từng đáp án (`Đúng. Vì ...` / 3 câu `Sai. Vì ...` khác nhau), cấm tiền tố kép `"Sai. Đúng."`, cấm nhân bản bộ đáp án.
3. **Anti-Position Bias & Độ dài:** Tỷ lệ độ dài 4 phương án $\le 1.35$; phân bổ vị trí đáp án đúng dao động tự nhiên 20%–30% (không quá 33%–35%, không 3 câu liên tiếp trùng đáp án).

### 6. QUY TẮC TIÊU ĐỀ & NGÔN NGỮ THUẦN VIỆT
- Tiêu đề H1/H2/H3 ngắn gọn (dưới 8–10 từ), đặt thẳng vào trọng tâm; badge/pill đặt ở dòng riêng biệt.
- Văn phong tiếng Việt tự nhiên, hạn chế tối đa mở ngoặc dịch tiếng Anh cạnh thuật ngữ thông dụng (chỉ giữ viết tắt quốc tế phổ biến: SCQA, PREP, CTA, Q&A, SEO, PDF, PPTX).
- 0 từ cấm, 0 text emoji.

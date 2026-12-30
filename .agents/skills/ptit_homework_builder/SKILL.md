---
name: ptit_homework_builder
description: >-
  Kỹ năng tự động hóa quy trình xây dựng, chuẩn hóa và đóng gói nội dung "Bài tập về nhà / Bài thực hành" (Homework / BTVN) theo Tiêu chuẩn Cấu trúc LMS AI (áp dụng từ tháng 9.2026) cho dự án giáo trình điện tử PTIT x Rikkei Education. Sử dụng skill này khi tạo mới, chỉnh sửa, rà soát hoặc đồng bộ các file *BTVN*.md cho mọi môn học (MAN, MKT, HRM, QDA, FIN, SEL...).
---

# Tiêu chuẩn Xây dựng Bài tập về nhà (BTVN) theo Cấu trúc LMS AI (Áp dụng từ tháng 9.2026)

Tài liệu này quy định kiến trúc và tiêu chuẩn bắt buộc khi Agent tạo mới, chỉnh sửa hoặc rà soát Bài tập về nhà (BTVN / Homework) cho bất kỳ môn học nào trong toàn bộ dự án giáo trình điện tử PTIT x Rikkei Education.

---

## 1. Mục đích Cốt lõi
- Bài tập về nhà (BTVN) được thiết kế nhằm giúp sinh viên chuyển hóa kiến thức lý thuyết đã học thành **năng lực vận dụng và giải quyết vấn đề thực tiễn trong bối cảnh doanh nghiệp**.
- BTVN phải mô phỏng tương đối gần với cách một nhân sự hoặc nhà quản trị thực thụ xử lý vấn đề trong thực tế, thay vì chỉ kiểm tra khả năng ghi nhớ hoặc nhắc lại kiến thức sách vở.
- Tạo ra công cụ đánh giá mức độ đạt được của người học thông qua **sản phẩm đầu ra có thể quan sát, định lượng và đánh giá được**.

---


## 1.1. Quy định Lưu trữ Tệp Sao lưu (.bak / Backup)
- **TUYỆT ĐỐI KHÔNG lưu file .bak hoặc file tạm** trực tiếp trong thư mục BTVN/ của learning_material/output/.
- Mọi tệp sao lưu trước khi chỉnh sửa BẮT BUỘC lưu vào backups/output_bak/... theo đúng cấu trúc cây thư mục.

## 2. Tiêu chuẩn Đặt tên Bài tập trên LMS và Tiêu đề File
- **Tiêu đề bài tập trên hệ thống LMS:**
  Bắt buộc tuân thủ định dạng chuẩn:
  **`Bài tập [STT] - [Hành động / Công cụ + Tình huống / Doanh nghiệp thực tế]`**
  - **Tuyệt đối KHÔNG viết capslock toàn bộ tiêu đề bài tập.** Chỉ viết hoa chữ cái đầu tiên của câu/mệnh đề và giữ nguyên các từ viết tắt chuyên môn quốc tế (P.O.L.C, PESTEL, SWOT, BCG, SMART, KPIs, BSC, AI, CSR, ESG...) cùng tên riêng doanh nghiệp (VinFast, Fahasa, Biti's, Highlands Coffee, Vingroup...).
  - Ví dụ chuẩn:
    - `Bài tập 1 - Phân tích hệ thống vận hành P.O.L.C tại chuỗi F&B`
    - `Bài tập 1 - Phân tích mô hình PESTEL thâm nhập thị trường Châu Âu tại VinFast`
    - `Bài tập 2 - Phân tích 5 lực lượng cạnh tranh trước làn sóng số tại Fahasa`
    - `Bài tập 7 - Thiết kế ma trận danh mục đầu tư BCG cho Tập đoàn Vingroup`
- **Tiêu đề H1 trong file `.md`:**
  **`# Bài tập về nhà: [Tên bài tập viết hoa chữ cái đầu, tuyệt đối không capslock]`**
  - Ví dụ: `# Bài tập về nhà: Phân tích hệ thống vận hành P.O.L.C tại chuỗi F&B`

---

## 3. Cấu trúc 7 Phần Bắt buộc của Mỗi Bài tập về nhà
Mỗi file BTVN (`.md`) bắt buộc phải có đầy đủ đúng thứ tự **7 phần** sau:

### ## 1. Thông tin bài tập
- **Mã bài tập:** `[MÃ MÔN]_S[XX]_L[XX]_BTVN_M[1-5]_BT[X]` (Ví dụ: `MAN101_S02_L01_BTVN_M3_BT1`)
- **Học phần:** Tên môn học (Ví dụ: `MAN101 - Quản trị học`)
- **Session:** Số thứ tự và Tên Session theo đúng Khung chương trình (Syllabus)
- **Lesson:** Số thứ tự và Tên Lesson theo đúng Khung chương trình (Syllabus)
- **Chuẩn đầu ra (CLO):** Mã CLO tương ứng của môn học (Ví dụ: `CLO1`, `CLO2`...)
- **Mức độ:** Ghi rõ mức độ Bloom theo đúng trật tự tăng dần (TUYỆT ĐỐI KHÔNG đảo ngược Mức 2 và Mức 3):
  - Mức 1: Vận dụng cơ bản (VDCB) - `EASY`
  - Mức 2: Vận dụng nâng cao (VDNC) - `FAIR`
  - Mức 3: Phân tích (PT) - `MEDIUM`
  - Mức 4: Sáng tạo (ST) - `GOOD`
  - Mức 5: Thiết kế (TK) - `EXCELLENT`
- **Thời gian làm bài dự kiến:** Bắt buộc ghi rõ, phân hóa hợp lý theo độ khó và **không vượt quá 60 phút** (Mức 1: 40 phút; Mức 2: 45 phút; Mức 3: 50 phút; Mức 4: 55 phút; Mức 5: 60 phút — với M4/M5 cần khoanh vùng phạm vi nhiệm vụ vừa sức trong 55–60 phút).
- **Hình thức thực hiện:** Cá nhân / Nhóm.

### ## 2. Bối cảnh
- Được xây dựng trên cơ sở **doanh nghiệp có thật, ngành/thị trường có thật, vấn đề quản trị có cơ sở thực tế** (VinFast, Fahasa, Biti's, Highlands Coffee, Thế Giới Di Động, Viettel, Vingroup, Masan, Shopee, Boeing, Google...).
- Cung cấp đủ thông tin để sinh viên hiểu môi trường phát sinh vấn đề nhưng không biến thành kể chuyện dài dòng.

### ## 3. Tình huống
- Đặt sinh viên vào một **vai trò nghề nghiệp cụ thể** (thực tập sinh, nhân viên hoặc chuyên viên của đúng bộ phận; không giao vai giám đốc, trưởng phòng cho sinh viên năm nhất).
- Mô tả **vấn đề quản trị cần xử lý**, thay vì chỉ mô tả hoạt động doanh nghiệp. Tình huống bắt buộc phải có ít nhất một trong các yếu tố: Vấn đề phát sinh, Khoảng cách giữa mục tiêu và thực tế, Xung đột liên chức năng, Sai lệch quy trình, Quyết định cần lựa chọn, hoặc Ràng buộc cần tháo gỡ. Tuyệt đối không biến thành câu hỏi lý thuyết.

### ## 4. Dữ liệu / Thông tin đầu vào
- Thông tin và số liệu ưu tiên thuộc 10 năm gần nhất.
- Trình bày dưới dạng **Bảng biểu số liệu, báo cáo chỉ số vận hành, thông tin thị trường hoặc các phương án lựa chọn**.
- **Quy tắc bắt buộc:** Nếu là dữ liệu giả định, bắt buộc phải có dòng ghi chú chuẩn:
  `*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*`

### ## 5. Nhiệm vụ thực hành
- Sử dụng động từ hành động chuẩn mực: *xác định, phân loại, bóc tách, tính toán, phân tích, đánh giá, so sánh, lựa chọn, đề xuất, thiết kế...*
- Phân hóa số lượng và độ sâu nhiệm vụ tương xứng với mức độ tư duy:
  - Mức 1 & 2 (Vận dụng cơ bản, Vận dụng nâng cao): 2 – 3 nhiệm vụ tập trung.
  - Mức 3, 4 & 5 (Phân tích, Sáng tạo, Thiết kế): **Chuẩn hóa thành 3 – 4 nhiệm vụ chuyên sâu** theo chuỗi logic (Bóc tách & đối chiếu dữ liệu -> Phân tích nguyên nhân/cơ chế sai lệch -> Đánh giá đánh đổi/tối ưu kịch bản -> Thiết kế ma trận/quy trình hành động có ràng buộc). *(Lưu ý: Tuyệt đối KHÔNG dùng từ cấm "mổ xẻ" hay "giải phẫu").*

### ## 6. Yêu cầu sản phẩm đầu ra
- Quy định rõ ràng hình thức nộp (01 báo cáo Word, Google Docs hoặc PDF; bảng tính Excel hoặc Google Sheets...). Không yêu cầu sinh viên nộp tệp Markdown.
- Quy định rõ dung lượng (Từ 450 - 600 từ cho mức cơ bản; 600 - 800 từ cho mức nâng cao).
- Cấu trúc chi tiết của sản phẩm sinh viên cần nộp tương ứng với từng nhiệm vụ.

### ## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Chấm theo **thang điểm 10.0** với danh sách tiêu chí phân cấp rõ ràng theo tỷ lệ % và điểm số, gắn trực tiếp với các đầu ra ở Mục 5 & Mục 6.
- Thiết kế đầy đủ **5 mức độ hoàn thành** cho từng tiêu chí đánh giá: *Xuất sắc, Giỏi, Khá, Trung bình, Yếu/Kém (Không đạt)*.
- **Tuân thủ Điều 10 GEMINI.md:** 100% dạng Markdown thuần túy (danh sách phân cấp Bullet List), **tuyệt đối KHÔNG kẻ bảng (markdown table `|---|`)**.
- Khi tiêu chí đánh giá có công thức tính toán/hàm số/chỉ số, bắt buộc ghi tường minh công thức và cú pháp (không ghi chung chung).
- **Kiểm tra toàn vẹn cuối file:** Bắt buộc kiểm tra câu cuối cùng của Mục 7 kết thúc trọn vẹn bằng dấu chấm `.`, tuyệt đối không để xảy ra lỗi cắt cụt chuỗi ở cuối tệp.

---

## 4. Bảng Quy ước Chuyển đổi Độ khó khi Upload lên LMS (Điều 13 GEMINI.md)
Khi đồng bộ bài tập lên LMS qua API (`lms_add_homework`, `lms_update_homework`), bắt buộc map đúng:
- **`VDCB` (Mức 1 – Vận dụng cơ bản)** ➔ Gán `difficultyLevel`: `"EASY"`
- **`VDNC` (Mức 2 – Vận dụng nâng cao)** ➔ Gán `difficultyLevel`: `"FAIR"`
- **`PT` (Mức 3 – Phân tích)** ➔ Gán `difficultyLevel`: `"MEDIUM"`
- **`ST` (Mức 4 – Sáng tạo)** ➔ Gán `difficultyLevel`: `"GOOD"`
- **`TK` (Mức 5 – Thiết kế / Tổng kết)** ➔ Gán `difficultyLevel`: `"EXCELLENT"`

---

## 5. Quy tắc Văn phong & Chuẩn mực Học thuật (`QUY_CHUAN_TU_NGU_HOC_THUAT.md`)
- **Tuyệt đối KHÔNG dùng từ ngữ giật gân, cực đoan, khẩu ngữ:** *Thảm họa, Ác mộng, Chết người, Tự sát, Đẫm máu, Đốt tiền, Vỡ trận, Toang, Mổ xẻ, Giải phẫu, Nhức nhối, Rơi rụng, Ép khách, Nhồi nhét, Ảo tưởng, Học vẹt, Mới toanh, Sống còn, Sinh tử, Tê liệt, Bỏ bê, Thần tốc, Chắp vá, Xả kho, Chợ rao vặt, Chăm chăm, Viển vông, Bơm thêm tiền, Hóc búa, Vụng về...*
- **Tuyệt đối KHÔNG dùng Text Emoji Unicode** trong toàn bộ tệp `.md`.
- **Sử dụng từ ngữ trung tính, học thuật:** *Sự cố nghiêm trọng, Khủng hoảng, Thách thức lớn, Rủi ro trọng yếu, Phân tích chuyên sâu, Thất thoát khách hàng (Drop-off), Tỷ lệ tiêu hao vốn cao (Burn-rate)...*

---

## 6. Ràng buộc Chống Tái Phạm Lỗi Hệ Thống (Anti-Regression Guardrails từ Feedback MKT101)
> Các quy định về bộ 15 bài dành cho môn chuyên ngành. Môn kỹ năng (`SKL`, `SSK`) làm 1 bài mỗi buổi theo `soft_skills_material_builder`, vẫn đủ 7 phần và Rubric dạng danh sách.

1. **Cấm tuyệt đối nhân bản công nghiệp (Zero Boilerplate Cloning across 15 BTVNs):**
   - Trong cùng 1 Session (15 bài `M1_BT1` .. `M5_BT3`), **CẤM TUYỆT ĐỐI** dùng chung một đoạn văn `## 2. Bối cảnh`, `## 3. Tình huống` hay dùng chung một bảng số liệu cố định `## 4. Dữ liệu` cho cả 15 bài.
   - Mỗi bài phải có kịch bản vi mô, tập dữ liệu riêng và nâng dần mức độ tự chủ: `M1` cho sẵn dữ liệu nền để nhận diện/phân loại; `M2` tính toán/điều chỉnh khi biến số thay đổi; `M3` đối chiếu đa chiều để chẩn đoán nguyên nhân gốc; `M4` đề xuất phương án sáng tạo xử lý xung đột; `M5` thiết kế ma trận ưu tiên / quy trình phối hợp / kế hoạch phân bổ dưới ràng buộc nguồn lực.
2. **Chống rò rỉ kiến thức chưa học & Lệch pha dữ liệu (Anti-Scope-Leakage & Domain Alignment):**
   - Tuyệt đối không đưa bảng chỉ số tài chính / hiệu suất quảng cáo của các buổi cuối môn (như `CTR, CR, CPA, ROAS`, phân bổ ngân sách tiền mặt của buổi Ngân sách/Đo lường) vào các buổi đầu môn mang tính nghiên cứu hành vi, phân khúc, Persona, CJM, định vị, Content Pillars hay SEO. Dữ liệu mục `## 4` bắt buộc phản ánh đúng công cụ và chuẩn đầu ra `CLO/LLO` của chính buổi học đó.
3. **Liên kết xuyên suốt với Dự án Môn học (Master Project Workbook Alignment):**
   - Với các môn học triển khai theo đồ án tích lũy (như `MKT101`), nhiệm vụ và sản phẩm đầu ra cần gắn kết rõ với cấu phần/Tab tương ứng của Dự án môn học mà không vi phạm thời lượng `<= 60 phút`.

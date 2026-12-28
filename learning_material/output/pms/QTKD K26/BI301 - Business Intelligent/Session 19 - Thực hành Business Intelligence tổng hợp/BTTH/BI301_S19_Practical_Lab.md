# BÀI THỰC HÀNH: SESSION 19: THỰC HÀNH BUSINESS INTELLIGENCE TỔNG HỢP
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Dự án Doanh nghiệp Bán lẻ Đa kênh (Omnichannel Retail Capstone)  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Dự án Doanh nghiệp Bán lẻ Đa kênh (Omnichannel Retail Capstone) bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Trong phiên thực hành tổng hợp áp chót của học phần BI301, sinh viên làm việc theo nhóm dự án để tích hợp toàn bộ kỹ năng đã tích lũy từ Session 01 đến Session 18 vào Dự án Tốt nghiệp Môn học (Final BI Capstone Project). Nhóm của bạn đóng vai trò là Đội ngũ Tư vấn BI chuyên nghiệp, nhận bàn giao tập dữ liệu thực tế đa nguồn từ một tập đoàn bán lẻ đa kênh gồm 4 bảng dữ liệu lớn (Khách Hàng, Đơn Hàng Giao Dịch, Sản Phẩm Tồn Kho, Chi Phí Tiếp Thị). Nhiệm vụ của buổi học là kết nối mô hình dữ liệu, hoàn thiện Dashboard tương tác và chuẩn bị hồ sơ báo cáo chuyên môn phục vụ buổi bảo vệ chính thức tại Session 20.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Dự án Doanh nghiệp Bán lẻ Đa kênh (Omnichannel Retail Capstone) để phục vụ phiên thực hành:

| Hạng Mục Dự Án | Nội Dung Yêu Cầu Kỹ Thuật | Tiêu Chuẩn Nghiệm Thu | Tiến Độ Hoàn Thành Kỳ Vọng (%) | Ghi Chú Phân Công Nhóm |
| :--- | :--- | :--- | :--- | :--- |
| Mô Hình Dữ Liệu | Chuẩn hóa Star Schema, thiết lập khóa kết nối Fact-Dim | 0 bản ghi lỗi, dữ liệu toàn vẹn 100% | 100% | Thành viên 1 phụ trách Data Modeling |
| Bảng Chỉ Số KPI | Xây dựng hệ thống 10 chỉ số cốt lõi (Doanh thu, Lợi nhuận, AOV, RFM, Funnel) | Công thức minh bạch, tính toán chuẩn xác | 100% | Thành viên 2 phụ trách KPI & Formulas |
| Thiết Kế Dashboard | Xây dựng Dashboard quản trị trên Excel hoặc Lark Base | Tuân thủ Data-Ink, Gestalt, lưới 12 cột | 100% | Cả nhóm phối hợp thiết kế giao diện |
| Báo Cáo Insight | Phân tích sâu, Data Storytelling theo mô hình SCR/BLUF | Tối thiểu 3 Insights sâu sắc + Đề xuất SMART | 100% | Thành viên 3 phụ trách Storytelling |
| Slide Thuyết Trình | Soạn bộ Slide trình chiếu báo cáo trước Hội đồng | Định dạng chuẩn mực, trực quan, cô đọng | 100% | Trưởng nhóm kiểm duyệt và diễn tập |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Kiểm tra và hoàn thiện mô hình dữ liệu quan hệ Star Schema: Xác thực tính toàn vẹn của các mối quan hệ 1-Nhiều giữa Bảng Fact và các Bảng Dim.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Rà soát tính chính xác của hệ thống công thức tính toán chỉ số đo lường trên toàn bộ các khía cạnh: Tăng trưởng tài chính, Hiệu suất vận hành, Hành vi khách hàng và Hiệu quả chuyển đổi phễu.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Kiểm thử tương tác người dùng trên Dashboard: Thử nghiệm các kịch bản lọc dữ liệu bằng Slicer/Timeline để bảo đảm tốc độ phản hồi nhanh và số liệu hiển thị không bị lỗi.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Đóng gói trọn bộ Hồ sơ Dự án BI bao gồm: Tệp dữ liệu & Dashboard hoàn thiện, Bản báo cáo phân tích chuyên sâu (Full Project Report), và Bộ Slide thuyết trình 10-12 trang sẵn sàng cho buổi bảo vệ.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* Bộ hồ sơ Capstone hoàn chỉnh (File Dashboard Excel/Lark Base + File Báo cáo Phân tích Word/Markdown + Slide thuyết trình) nộp lên hệ thống trước 23h59.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S19_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

---

## 💯 6. TIÊU CHÍ ĐÁNH GIÁ (PRACTICAL LAB RUBRIC)

Đánh giá bài thực hành được thực hiện trên thang điểm 100 theo 4 tiêu chí trọng tâm:

### Tiêu chí 1: Xử lý và Thẩm định Dữ liệu (25 Điểm)
* **Yêu cầu chi tiết**:
  * Nhập liệu chính xác, làm sạch và xử lý triệt để các bản ghi lỗi hoặc dị biệt: 15 Điểm.
  * Thiết lập cấu trúc dữ liệu khoa học, định danh trường rõ ràng: 10 Điểm.
* **Thang điểm**:
  * *Xuất sắc (23 - 25 Điểm)*: Dữ liệu sạch 100%, không còn bản ghi lỗi, cấu trúc bảng tối ưu.
  * *Tốt (19 - 22 Điểm)*: Làm sạch cơ bản tốt, còn sót 1-2 lỗi định dạng không ảnh hưởng kết quả.
  * *Đạt (13 - 18 Điểm)*: Chưa xử lý hết các giá trị khuyết thiếu hoặc trùng lặp.
  * *Chưa đạt (Dưới 13 Điểm)*: Dữ liệu lộn xộn, tính toán trên dữ liệu lỗi.

### Tiêu chí 2: Tính toán Chỉ số & Phương pháp Phân tích (35 Điểm)
* **Yêu cầu chi tiết**:
  * Áp dụng chính xác công thức toán học và hàm phân tích dữ liệu: 20 Điểm.
  * Bóc tách đa chiều logic, liên kết chặt chẽ với mục tiêu kinh doanh: 15 Điểm.
* **Thang điểm**:
  * *Xuất sắc (32 - 35 Điểm)*: Tính toán chuẩn xác tuyệt đối, công thức chuyên nghiệp, logic phân rã sắc bén.
  * *Tốt (27 - 31 Điểm)*: Tính đúng hầu hết các chỉ số, có phân tích đa chiều hợp lý.
  * *Đạt (18 - 26 Điểm)*: Có một vài sai sót công thức nhỏ, phân tích còn đơn giản.
  * *Chưa đạt (Dưới 18 Điểm)*: Tính sai chỉ số cốt lõi, không nắm vững phương pháp phân tích.

### Tiêu chí 3: Chiều sâu Phát hiện & Đề xuất Quyết định (30 Điểm)
* **Yêu cầu chi tiết**:
  * Đưa ra các phát hiện (Findings) dựa trên bằng chứng định lượng rõ ràng: 15 Điểm.
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Dự án Doanh nghiệp Bán lẻ Đa kênh (Omnichannel Retail Capstone): 15 Điểm.
* **Thang điểm**:
  * *Xuất sắc (27 - 30 Điểm)*: Phát hiện sắc sảo, chỉ rõ nguyên nhân gốc rễ; giải pháp thực tế, tính khả thi cao.
  * *Tốt (23 - 26 Điểm)*: Phát hiện đúng bản chất; giải pháp phù hợp nhưng cần chi tiết hóa lộ trình.
  * *Đạt (15 - 22 Điểm)*: Phát hiện mang tính bề mặt (mới dừng ở quan sát); giải pháp chung chung.
  * *Chưa đạt (Dưới 15 Điểm)*: Không chỉ ra được phát hiện có ý nghĩa; giải pháp thiếu căn cứ số liệu.

### Tiêu chí 4: Kỷ luật Trình bày & Tiến độ Hoàn thành (10 Điểm)
* **Yêu cầu chi tiết**:
  * Báo cáo trình bày sạch đẹp, khoa học, định dạng chuẩn mực: 5 Điểm.
  * Hoàn thành và nộp đúng thời hạn 120 phút quy định: 5 Điểm.
* **Thang điểm**:
  * *Xuất sắc (9 - 10 Điểm)*: Trình bày chuyên nghiệp, nộp bài đúng hạn.
  * *Tốt (7 - 8 Điểm)*: Trình bày rõ ràng, nộp bài đúng hạn.
  * *Đạt (5 - 6 Điểm)*: Trình bày sơ sài hoặc nộp trễ dưới 15 phút.
  * *Chưa đạt (Dưới 5 Điểm)*: Báo cáo cẩu thả hoặc nộp trễ quá thời gian quy định.

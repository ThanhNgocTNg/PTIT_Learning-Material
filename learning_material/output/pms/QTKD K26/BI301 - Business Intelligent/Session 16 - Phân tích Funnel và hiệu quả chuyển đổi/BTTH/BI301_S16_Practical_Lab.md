# BÀI THỰC HÀNH: SESSION 16: PHÂN TÍCH FUNNEL VÀ HIỆU QUẢ CHUYỂN ĐỔI
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: TopCV Việt Nam  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp TopCV Việt Nam bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Chuyên viên Phân tích Sản phẩm Số (Product BI Analyst) tại Nền tảng tuyển dụng TopCV Việt Nam. Trong chiến dịch tuyển dụng việc làm mùa cao điểm đầu năm, nền tảng ghi nhận hơn 500.000 lượt truy cập vào các trang tin tuyển dụng, tuy nhiên số lượng hồ sơ nộp thành công chỉ đạt mức 15.000 ứng viên. Ban Quản trị Sản phẩm đặt nghi vấn quy trình nộp đơn trên giao diện Web và App đang gặp trục trặc kỹ thuật hoặc trải nghiệm người dùng quá phức tạp. Bạn được giao nhiệm vụ mô hình hóa Phễu chuyển đổi 5 bước, tính toán tỷ lệ rơi rớt (Drop-off Rate) và khoanh vùng điểm nghẽn cổ chai (Bottleneck) lớn nhất.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của TopCV Việt Nam để phục vụ phiên thực hành:

| Bước Phễu | Tên Hành Động Của Người Dùng | Số Lượng Người Dùng | Tỷ Lệ Chuyển Đổi Từng Bước (%) | Tỷ Lệ Rơi Rớt Drop-off (%) | Tỷ Lệ Chuyển Đổi Toàn Phễu (%) |
| :--- | :--- | :--- | :--- | :--- |
| Bước 1 | Xem Danh Sách Tin Tuyển Dụng (View Job List) | 500.000 | 100.0% | 0.0% | 100.0% |
| Bước 2 | Nhấp Xem Chi Tiết Tin Tuyển Dụng (View Job Detail) | 225.000 | 45.0% | 55.0% | 45.0% |
| Bước 3 | Nhấp Nút Ứng Tuyển Ngay (Click Apply Button) | 67.500 | 30.0% | 70.0% | 13.5% |
| Bước 4 | Tải Lên CV / Chọn CV Có Sẵn (Upload/Select CV) | 20.250 | 30.0% | 70.0% | 4.05% |
| Bước 5 | Xác Nhận Và Hoàn Tất Nộp Đơn (Submit Complete) | 15.188 | 75.0% | 25.0% | 3.04% |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Mô hình hóa quy trình trải nghiệm ứng viên qua 5 nấc thang phễu chuyển đổi chuẩn và phân biệt Macro-conversion (Hoàn tất nộp đơn) với các Micro-conversions (từng bước thành phần).
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Tính toán chính xác 3 chỉ số phễu: Tỷ lệ chuyển đổi từng bước = User_Bước_N / User_Bước_N-1; Tỷ lệ rơi rớt = 1 - Tỷ lệ chuyển đổi từng bước; Tỷ lệ chuyển đổi toàn phễu = User_Bước_N / User_Bước_1.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Thực hiện phân tích điểm nghẽn (Bottleneck Analysis): So sánh độ rơi rớt giữa các bước để xác định bước nào gây thất thoát ứng viên nghiêm trọng nhất (ước tính số lượng ứng viên bị mất đi).
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* So sánh sơ bộ hiệu quả phễu giữa hai nhóm đối tượng: Người dùng truy cập qua Máy tính để bàn (Desktop) và Người dùng qua Điện thoại di động (Mobile App).
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Sơ đồ Phễu chuyển đổi 5 bước có hiển thị các chỉ số phần trăm + Bản phân tích chẩn đoán điểm nghẽn Bottleneck + Bảng ước lượng chi phí cơ hội bị thất thoát.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S16_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp TopCV Việt Nam: 15 Điểm.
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

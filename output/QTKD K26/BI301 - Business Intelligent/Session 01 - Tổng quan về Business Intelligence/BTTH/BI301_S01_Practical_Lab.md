# BÀI THỰC HÀNH: SESSION 01: TỔNG QUAN VỀ BUSINESS INTELLIGENCE
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Grab Việt Nam  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Grab Việt Nam bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Chuyên viên Phân tích Dữ liệu (Data Analyst) tại khối Grab Mobility & Delivery. Ban Điều hành nhận thấy trong khung giờ cao điểm sáng (7h00 - 9h00), tỷ lệ hủy chuyến của dịch vụ đặt xe máy GrabBike tại khu vực Quận 1 và Bình Thạnh tăng vọt từ mức bình thường 4.2% lên đến 14.8%, khiến doanh thu thất thoát ước tính 180 triệu đồng/tuần. Giám đốc Vận hành yêu cầu bạn phân biệt rõ các khái niệm Data, Information, Finding, Insight và đưa ra đề xuất quyết định kinh doanh dựa trên bộ dữ liệu vận hành 10 cuốc xe đại diện.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Grab Việt Nam để phục vụ phiên thực hành:

| Mã Cuốc Xe | Khung Giờ | Điểm Đón | Thời Gian Chờ Tài Xế (Phút) | Giá Cước (VNĐ) | Trạng Thái Cuốc | Lý Do Hủy (Nếu Có) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GB1001 | 07:15 | Quận 1 (Bến Nghé) | 8.5 | 45.000 | Hoàn tất | - |
| GB1002 | 07:22 | Bình Thạnh (Hàng Xanh) | 14.2 | 32.000 | Khách hủy | Đợi tài xế quá lâu (>12 phút) |
| GB1003 | 07:30 | Quận 1 (Đa Kao) | 12.0 | 50.000 | Khách hủy | Tìm được phương tiện khác |
| GB1004 | 07:45 | Bình Thạnh (Điện Biên Phủ) | 16.5 | 28.000 | Khách hủy | Tài xế không di chuyển trên bản đồ |
| GB1005 | 08:00 | Quận 1 (Nguyễn Thái Bình) | 6.0 | 65.000 | Hoàn tất | - |
| GB1006 | 08:15 | Bình Thạnh (Bạch Đằng) | 15.0 | 35.000 | Tài xế hủy | Kẹt xe nghiêm trọng không tiếp cận được |
| GB1007 | 08:25 | Quận 1 (Phạm Ngũ Lão) | 5.5 | 40.000 | Hoàn tất | - |
| GB1008 | 08:35 | Bình Thạnh (Xô Viết Nghệ Tĩnh) | 13.8 | 42.000 | Khách hủy | Đợi tài xế quá lâu (>10 phút) |
| GB1009 | 08:45 | Quận 1 (Tân Định) | 7.2 | 55.000 | Hoàn tất | - |
| GB1010 | 08:55 | Bình Thạnh (Nơ Trang Long) | 14.5 | 30.000 | Khách hủy | Đợi tài xế quá lâu (>12 phút) |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Bóc tách bộ dữ liệu thô: Nhận diện và phân loại rạch ròi đâu là Dữ liệu thô (Data), Thông tin tổng hợp (Information), Phát hiện định lượng (Finding), Hiểu biết bản chất (Insight) và Quyết định can thiệp (Decision) theo kim tự tháp DIKW.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Xác định 03 chỉ số đo lường hiệu suất cốt lõi (KPI) để giám sát chất lượng vận hành dịch vụ đặt xe trong khung giờ cao điểm (ví dụ: Tỷ lệ hủy chuyến, Thời gian đón khách trung bình ETA, Doanh thu thất thoát).
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Phân tích so sánh hiệu suất giữa 2 khu vực Quận 1 và Bình Thạnh: Tính toán tỷ lệ hủy chuyến theo từng địa bàn và chỉ ra nguyên nhân dẫn đến sự chênh lệch.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Đóng gói bảng báo cáo tóm tắt tình hình vận hành gửi Giám đốc Vận hành Grab và đề xuất 02 quyết định kinh doanh cụ thể nhằm giảm tỷ lệ hủy chuyến xuống dưới 5% trong tuần tới.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Bảng phân loại DIKW hoàn chỉnh + Bảng so sánh chỉ số vận hành 2 quận + Báo cáo tóm tắt khuyến nghị gửi Giám đốc Vận hành.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S01_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Grab Việt Nam: 15 Điểm.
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

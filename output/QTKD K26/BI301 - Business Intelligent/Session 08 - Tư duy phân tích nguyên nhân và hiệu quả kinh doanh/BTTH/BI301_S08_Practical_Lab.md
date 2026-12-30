# BÀI THỰC HÀNH: SESSION 08: TƯ DUY PHÂN TÍCH NGUYÊN NHÂN VÀ HIỆU QUẢ KINH DOANH
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: ShopeeFood Việt Nam  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp ShopeeFood Việt Nam bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Chuyên viên Phân tích Hiệu suất Kinh doanh tại Ứng dụng giao thức ăn ShopeeFood Việt Nam. Báo cáo kinh doanh tháng vừa qua ghi nhận một hiện tượng bất thường: Tổng doanh thu toàn sàn sụt giảm 15% so với tháng trước nhưng tổng số lượng đơn hàng đặt thành công chỉ giảm nhẹ 3%. Ban Giám đốc đặt câu hỏi: Tại sao số đơn hàng gần như giữ nguyên mà doanh thu lại sụt giảm mạnh? Bạn được yêu cầu vận dụng kỹ thuật phân rã biến động (Variance Decomposition: Hiệu ứng Giá - Hiệu ứng Lượng - Hiệu ứng Cơ cấu) và xây dựng Cây phân tích nguyên nhân (Issue Tree) theo nguyên lý MECE để điều tra nguyên nhân gốc rễ.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của ShopeeFood Việt Nam để phục vụ phiên thực hành:

| Phân Khúc Đơn Hàng | Số Đơn Tháng Trước (Đơn) | Số Đơn Tháng Này (Đơn) | Giá Trị Đơn TB Tháng Trước (VNĐ) | Giá Trị Đơn TB Tháng Này (VNĐ) | Doanh Thu Tháng Trước (Triệu) | Doanh Thu Tháng Này (Triệu) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Đơn Hàng Bữa Sáng (Sinh viên / Cá nhân) | 85.000 | 102.000 | 38.000 | 32.000 | 3.230 | 3.264 |
| Đơn Hàng Bữa Trưa (Văn phòng / Cá nhân) | 140.000 | 145.000 | 55.000 | 48.000 | 7.700 | 6.960 |
| Đơn Hàng Nhóm Trưa (Văn phòng >3 người) | 65.000 | 42.000 | 185.000 | 140.000 | 12.025 | 5.880 |
| Đơn Trà Sữa / Xế Chiều (Nhóm bạn) | 90.000 | 95.000 | 65.000 | 52.000 | 5.850 | 4.940 |
| Đơn Bữa Tối (Gia đình) | 40.000 | 25.000 | 160.000 | 135.000 | 6.400 | 3.375 |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Tính toán và phân rã tổng độ lệch doanh thu (Total Revenue Variance) thành 3 cấu phần toán học: Hiệu ứng do Thay đổi Khối lượng đơn (Volume Effect), Hiệu ứng do Thay đổi Giá trị đơn trung bình AOV (Price/Ticket Effect), và Hiệu ứng do Thay đổi Cơ cấu giỏ hàng (Mix Effect).
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Xây dựng Cây phân tích nguyên nhân (Issue Tree / Driver Tree) bóc tách toàn diện hiện tượng AOV suy giảm theo cấu trúc MECE (không trùng lặp, không bỏ sót).
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Ứng dụng phương pháp 5 Whys (Năm lần hỏi Tại sao) để đào sâu vào phân khúc Đơn Hàng Nhóm Trưa Văn Phòng - nhóm có mức sụt giảm doanh thu nặng nề nhất.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Xây dựng danh mục các Giả thuyết kinh doanh (Business Hypotheses) có thể kiểm chứng được và xác định các trường dữ liệu cần tiếp tục thu thập để kiểm định.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Bảng tính phân rã Variance chi tiết + 01 Sơ đồ Issue Tree chuẩn MECE + Báo cáo kết quả 5 Whys và Bảng danh mục giả thuyết kiểm định.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S08_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp ShopeeFood Việt Nam: 15 Điểm.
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

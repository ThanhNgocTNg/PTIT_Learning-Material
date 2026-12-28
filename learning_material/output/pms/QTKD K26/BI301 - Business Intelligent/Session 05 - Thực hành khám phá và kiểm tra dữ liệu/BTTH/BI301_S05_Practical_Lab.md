# BÀI THỰC HÀNH: SESSION 05: THỰC HÀNH KHÁM PHÁ VÀ KIỂM TRA DỮ LIỆU
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Coolmate D2C E-commerce  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Coolmate D2C E-commerce bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Tiếp nhận tệp dữ liệu giao dịch mở rộng gồm 5.000 bản ghi xuất từ cổng bán hàng D2C của Coolmate, Đội ngũ BI cần tiến hành làm sạch, thẩm định chất lượng và đóng gói Từ điển Dữ liệu (Data Dictionary) chuẩn trước khi đưa vào mô hình phân tích. Với vai trò Chuyên viên Kiểm soát Chất lượng Dữ liệu, bạn sẽ trực tiếp thao tác trên bảng tính để khám phá các mẫu hình bất thường, xử lý dữ liệu khuyết thiếu và tài liệu hóa cấu trúc dữ liệu doanh nghiệp.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Coolmate D2C E-commerce để phục vụ phiên thực hành:

| ID Giao Dịch | Thời Điểm Đặt | ID Khách Hàng | Giới Tính | Tỉnh/Thành Phố | Mã Sản Phẩm | Số Lượng Mua | Doanh Thu Bán (VNĐ) | Đánh Giá Sao |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TRX-001 | 2024-10-01 08:12:00 | KH001 | Nam | TP. Hồ Chí Minh | SP-AO-01 | 2 | 398.000 | 5 |
| TRX-002 | 2024-10-01 09:30:15 | KH002 | Nữ | Hà Nội | SP-QUAN-02 | 1 | 280.000 | 4 |
| TRX-003 | 2024-10-01 10:05:00 | KH003 | Nam | Đà Nẵng | SP-PHUKIEN-03 | 3 | 150.000 | NULL |
| TRX-004 | 2024-10-01 11:22:30 | KH004 | Khác | Hải Phòng | SP-AO-01 | 1 | 199.000 | 5 |
| TRX-005 | 2024-10-01 12:45:00 | KH005 | Nam | Cần Thơ | SP-AO-02 | 0 | 0 | 1 |
| TRX-006 | 2024-10-01 13:10:00 | KH006 | Nam | Binh Duong | SP-QUAN-01 | 2 | 450.000 | 4 |
| TRX-007 | 2024-10-01 14:15:20 | KH007 | Nữ | TP.HCM | SP-AO-01 | 1 | 199.000 | 5 |
| TRX-008 | 2024-10-01 15:00:00 | KH008 | Nam | Hà Nội | SP-PHUKIEN-01 | 4 | 200.000 | 3 |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Sử dụng công cụ bảng tính (Excel/Power Query) để trích xuất thống kê mô tả: Tổng số dòng, số bản ghi hợp lệ, số giá trị bị thiếu (NULL/Blank), tỷ lệ hoàn chỉnh từng cột.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Xử lý chuẩn hóa các trường thông tin không nhất quán: Chuẩn hóa tên địa phương ('TP. Hồ Chí Minh', 'TP.HCM', 'Binh Duong' thành định dạng có dấu chuẩn); xử lý các dòng số lượng mua bằng 0 hoặc giá trị âm.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Xây dựng Từ điển Dữ liệu (Data Dictionary) chi tiết bao gồm: Tên trường, Kiểu dữ liệu, Mô tả ý nghĩa nghiệp vụ, Giá trị mẫu, Quy tắc ràng buộc (Constraint) và Nguồn dữ liệu.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Lập Bảng tổng kết đánh giá chất lượng dữ liệu (Data Health Scorecard) và đề xuất các giải pháp kỹ thuật tại nguồn nhằm nâng cao tỷ lệ dữ liệu sạch của Coolmate lên trên 98%.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Tệp dữ liệu đã làm sạch + 01 Bảng Từ điển Dữ liệu Data Dictionary chuẩn + Báo cáo Đánh giá chất lượng dữ liệu Data Health Scorecard.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S05_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Coolmate D2C E-commerce: 15 Điểm.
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

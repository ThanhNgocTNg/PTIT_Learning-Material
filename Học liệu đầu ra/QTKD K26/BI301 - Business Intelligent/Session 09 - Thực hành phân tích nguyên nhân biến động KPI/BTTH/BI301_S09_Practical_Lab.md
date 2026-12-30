# BÀI THỰC HÀNH: SESSION 09: THỰC HÀNH PHÂN TÍCH NGUYÊN NHÂN BIẾN ĐỘNG KPI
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

Tiếp tục bài toán phân tích ShopeeFood ở Session 08, bạn nhận được tệp dữ liệu chi tiết kiểm định hành vi người dùng và chương trình khuyến mãi của sàn trong 2 tháng gần nhất. Nhiệm vụ của bạn là kiểm chứng giả thuyết: 'Việc ShopeeFood thay đổi chính sách voucher (cắt giảm mã giảm giá cho đơn nhóm từ 200.000 đồng và chuyển sang hỗ trợ phí ship cho đơn nhỏ dưới 50.000 đồng) là nguyên nhân trực tiếp làm phân rã hành vi đặt đơn nhóm của giới văn phòng, khiến khách hàng chia nhỏ đơn hoặc chuyển sang nền tảng đối thủ'. Bạn sẽ thực hiện kiểm định số liệu và đưa ra kết luận chẩn đoán nguyên nhân cốt lõi.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của ShopeeFood Việt Nam để phục vụ phiên thực hành:

| Mã Nhóm KH | Phân Khúc Người Dùng | Tỷ Lệ Đơn Áp Mã Nhóm (%) | Giá Trị Giảm Giá TB (VNĐ) | Phí Ship TB (VNĐ) | Tần Suất Đặt / Tuần | Tỷ Lệ Rời Bỏ Churn (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SEG-01 | Văn phòng trung tâm (Quận 1, 3) | Giảm từ 68% xuống 18% | 15.000 (cũ: 45.000) | 22.000 | 2.1 (cũ: 4.5) | 28.5% (cũ: 8.2%) |
| SEG-02 | Sinh viên các trường ĐH | Tăng từ 22% lên 45% | 12.000 (cũ: 10.000) | 5.000 | 3.8 (cũ: 2.9) | 9.0% (cũ: 12.0%) |
| SEG-03 | Nhân viên công sở ngoại thành | Giảm từ 52% xuống 25% | 18.000 (cũ: 35.000) | 30.000 | 1.8 (cũ: 3.2) | 22.4% (cũ: 10.5%) |
| SEG-04 | Hộ gia đình | Giảm từ 40% xuống 20% | 20.000 (cũ: 50.000) | 25.000 | 1.2 (cũ: 2.0) | 19.8% (cũ: 9.1%) |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Kiểm định định lượng Giả thuyết 1: Đối chiếu biến động tỷ lệ áp mã giảm giá đơn nhóm với mức độ sụt giảm giá trị đơn hàng trung bình (AOV) của phân khúc văn phòng.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Kiểm định định lượng Giả thuyết 2: Đánh giá mối tương quan giữa chính sách trợ giá phí ship và sự gia tăng tần suất đặt đơn nhỏ của phân khúc sinh viên.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Tổng hợp kết quả kiểm định thành Ma trận Xác thực Giả thuyết (Hypothesis Validation Matrix): Giả thuyết nào được số liệu chứng minh (Confirmed), giả thuyết nào bị bác bỏ (Rejected).
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Soạn thảo Báo cáo Kết luận Chẩn đoán (Diagnostic Conclusion Report) và đề xuất phương án điều chỉnh cấu trúc chính sách khuyến mãi nhằm phục hồi AOV mà không làm mất khách hàng cá nhân.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Ma trận Xác thực Giả thuyết + 01 Báo cáo Kết luận Chẩn đoán nguyên nhân cốt lõi kèm biểu đồ kiểm chứng + Đề xuất chính sách khuyến mãi mới.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S09_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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

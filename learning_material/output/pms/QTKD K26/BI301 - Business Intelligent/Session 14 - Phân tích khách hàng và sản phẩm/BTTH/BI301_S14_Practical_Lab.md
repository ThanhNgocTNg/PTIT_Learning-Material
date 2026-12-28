# BÀI THỰC HÀNH: SESSION 14: PHÂN TÍCH KHÁCH HÀNG VÀ SẢN PHẨM
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Hasaki Beauty & Clinic  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Hasaki Beauty & Clinic bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Chuyên viên Phân tích Tăng trưởng (Growth Analyst) tại Chuỗi mỹ phẩm và phòng khám da liễu Hasaki Beauty & Clinic. Doanh nghiệp sở hữu cơ sở dữ liệu hơn 2 triệu khách hàng thành viên và 15.000 mã sản phẩm làm đẹp. Trong bối cảnh chi phí quảng cáo trực tuyến ngày càng đắt đỏ, Ban Lãnh đạo chủ trương chuyển dịch từ chiến lược thu hút khách hàng mới sang tối ưu hóa giá trị trọn đời (Customer Lifetime Value - CLV) của khách hàng hiện hữu và tái cơ cấu danh mục sản phẩm. Bạn được yêu cầu vận dụng mô hình phân khúc RFM, ma trận danh mục BCG và nguyên lý Pareto 80/20 để định vị lại nguồn lực kinh doanh.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Hasaki Beauty & Clinic để phục vụ phiên thực hành:

| Mã Khách Hàng | Ngày Mua Gần Nhất | Số Lần Mua (Frequency) | Tổng Chi Tiêu (Monetary - VNĐ) | Nhóm Sản Phẩm Mua Nhiều Nhất | Kênh Mua Ưa Thích | Điểm Hài Lòng |
| :--- | :--- | :--- | :--- | :--- |
| HSK-001 | 3 ngày trước | 14 | 18.500.000 | Dược Mỹ Phẩm Trị Mụn | Cửa hàng | 5 |
| HSK-002 | 120 ngày trước | 1 | 250.000 | Son Dưỡng Môi | Online App | 4 |
| HSK-003 | 15 ngày trước | 8 | 9.200.000 | Kem Chống Nắng Cao Cấp | Cửa hàng | 5 |
| HSK-004 | 90 ngày trước | 2 | 850.000 | Nước Tẩy Trang | Shopee | 3 |
| HSK-005 | 5 ngày trước | 11 | 14.800.000 | Serum Chống Lão Hóa | Cửa hàng | 5 |
| HSK-006 | 180 ngày trước | 6 | 7.500.000 | Dược Mỹ Phẩm | Online App | 4 |
| HSK-007 | 25 ngày trước | 5 | 4.600.000 | Mặt Nạ Dưỡng Da | Cửa hàng | 4 |
| HSK-008 | 210 ngày trước | 1 | 180.000 | Sữa Rửa Mặt Mini | Shopee | 2 |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Áp dụng mô hình RFM: Tính toán 3 chỉ số Recency (R - Độ mới mua hàng), Frequency (F - Tần suất giao dịch) và Monetary (M - Giá trị chi tiêu tích lũy) cho từng khách hàng và chia thành các bậc điểm từ 1 đến 5.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Phân nhóm khách hàng thành 4 phân khúc chiến lược: Khách hàng VIP / Trung thành (Champions), Khách hàng Tiềm năng (Potential Loyalists), Khách hàng Cần giữ chân (At Risk), và Khách hàng Rời bỏ (Lost).
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Phân loại danh mục mỹ phẩm theo Ma trận BCG (Stars - Ngôi sao, Cash Cows - Bò sữa, Question Marks - Dấu hỏi, Dogs - Chó cưng) dựa trên Tốc độ tăng trưởng thị trường và Thị phần tương đối.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Vận dụng nguyên lý Pareto 80/20 để chứng minh quy luật: 20% nhóm khách hàng VIP đóng góp bao nhiêu phần trăm doanh thu toàn chuỗi và đề xuất chiến lược phân bổ ngân sách chăm sóc tương ứng.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Bản phân tích ma trận RFM và BCG hoàn chỉnh + Biểu đồ phân bổ doanh thu Pareto 80/20 + Đề xuất chính sách Marketing cá nhân hóa cho từng nhóm khách hàng.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S14_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Hasaki Beauty & Clinic: 15 Điểm.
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

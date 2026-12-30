# BÀI THỰC HÀNH: SESSION 06: TƯ DUY PHÂN TÍCH DỮ LIỆU ĐA CHIỀU
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: FPT Shop & F.Studio  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp FPT Shop & F.Studio bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Chuyên viên Phân tích Bán lẻ (Retail BI Analyst) tại Chuỗi cửa hàng công nghệ FPT Shop. Trong mùa mở bán dòng sản phẩm cao cấp Apple iPhone 15 Series, Ban Giám đốc nhận thấy tổng doanh thu ngành hàng điện thoại tăng trưởng 12% so với quý trước nhưng lợi nhuận gộp lại sụt giảm 4.5%. Bạn được giao nhiệm vụ vận dụng tư duy khối dữ liệu OLAP đa chiều, thực hiện các thao tác Cắt lát (Slice), Xúc xắc (Dice), Khoan sâu (Drill-down) và Cuộn tổng hợp (Roll-up) để giải mã bức tranh kinh doanh thực sự ẩn sau con số tăng trưởng tổng thể.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của FPT Shop & F.Studio để phục vụ phiên thực hành:

| Chi Nhánh | Vùng Kinh Doanh | Nhóm Sản Phẩm | Dòng Sản Phẩm | Kênh Bán | Doanh Thu Thực Tế (Triệu) | Kế Hoạch Target (Triệu) | Doanh Thu Kỳ Trước (Triệu) | Lợi Nhuận Gộp (Triệu) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FPT-Cầu Giấy | Miền Bắc | Smartphone | iPhone 15 Pro Max | Cửa hàng | 4.500 | 4.200 | 3.800 | 360 |
| FPT-Cầu Giấy | Miền Bắc | Smartphone | iPhone 15 Thường | Online | 1.200 | 1.500 | 1.400 | 144 |
| FPT-Hoàn Kiếm | Miền Bắc | Smartphone | iPhone 15 Pro Max | Cửa hàng | 3.800 | 3.500 | 3.200 | 304 |
| FPT-Hải Châu | Miền Trung | Smartphone | iPhone 15 Pro Max | Cửa hàng | 2.600 | 2.800 | 2.500 | 208 |
| FPT-Nguyễn Trãi | Miền Nam | Smartphone | iPhone 15 Pro Max | Cửa hàng | 5.200 | 4.800 | 4.400 | 416 |
| FPT-Nguyễn Trãi | Miền Nam | Smartphone | iPhone 15 Thường | Online | 1.800 | 2.200 | 2.000 | 216 |
| FPT-Thủ Đức | Miền Nam | Smartphone | iPhone 15 Pro Max | Cửa hàng | 3.100 | 3.000 | 2.700 | 248 |
| FPT-Ninh Kiều | Miền Nam | Smartphone | iPhone 15 Thường | Cửa hàng | 950 | 1.100 | 1.050 | 114 |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Áp dụng thao tác Cắt lát (Slice) và Xúc xắc (Dice): Phân tích hiệu suất doanh thu riêng cho dòng iPhone 15 Pro Max trên 3 vùng địa lý (Miền Bắc, Miền Trung, Miền Nam).
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Thực hiện thao tác Khoan sâu (Drill-down): Đi sâu từ cấp độ Toàn quốc -> Vùng kinh doanh -> Từng cửa hàng -> Kênh bán hàng (Cửa hàng trực tiếp vs Bán online) để xác định điểm nghẽn doanh thu.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Tính toán 5 thước đo phân tích kinh doanh căn bản: Xu hướng (Trend), Tăng trưởng (Growth MoM), Chênh lệch kế hoạch (Variance), Xếp hạng hiệu suất (Ranking) và Tỷ trọng đóng góp (Contribution Rate).
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Tổng hợp 3 phát hiện cốt lõi (Core Findings) giải thích lý do tại sao doanh thu tăng nhưng biên lợi nhuận sụt giảm (gợi ý: cơ cấu sản phẩm và chiết khấu kích cầu bán online).
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Bảng phân tích đa chiều Excel + Báo cáo tính toán 5 chỉ số phân tích + Bản ghi nhận 3 phát hiện kinh doanh có đối chiếu biểu đồ.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S06_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp FPT Shop & F.Studio: 15 Điểm.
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

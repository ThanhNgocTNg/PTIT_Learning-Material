# BÀI THỰC HÀNH: SESSION 20: TRÌNH BÀY VÀ BẢO VỆ DỰ ÁN BUSINESS INTELLIGENCE
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Hội đồng Đánh giá & Ban Quản trị Doanh nghiệp (Board of Directors)  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Hội đồng Đánh giá & Ban Quản trị Doanh nghiệp (Board of Directors) bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Đây là buổi thi kết thúc học phần BI301. Từng nhóm sinh viên đóng vai trò là Đội ngũ Tư vấn Phân tích Dữ liệu Cấp cao (Senior BI Analysts) bước vào phòng họp để trình bày và bảo vệ Dự án BI trước 'Hội đồng Quản trị Doanh nghiệp' (do Giảng viên chuyên môn và Chuyên gia Doanh nghiệp đóng vai trò phản biện). Mỗi nhóm có đúng 12 phút để thuyết trình báo cáo và trình diễn Dashboard tương tác thực tế, sau đó dành 8 phút để trả lời các câu hỏi chất vấn hóc búa từ Hội đồng về phương pháp luận phân tích, độ tin cậy của dữ liệu và tính khả thi của các quyết định kinh doanh được đề xuất.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Hội đồng Đánh giá & Ban Quản trị Doanh nghiệp (Board of Directors) để phục vụ phiên thực hành:

| Tiêu Chí Đánh Giá Bảo Vệ | Trọng Số (%) | Nội Dung Yêu Cầu Trọng Tâm | Mức Độ Kỳ Vọng Của Hội Đồng | Điểm Tối Đa |
| :--- | :--- | :--- | :--- | :--- |
| Chất Lượng Dashboard | 25% | Tính tương tác, bố cục khoa học, tỷ lệ Data-Ink, trải nghiệm người dùng | Thao tác mượt mà, phản hồi ngay lập tức khi lọc dữ liệu | 25 Điểm |
| Chiều Sâu Phân Tích & Insight | 30% | Tính xác thực của số liệu, khả năng bóc tách nguyên nhân, độ sắc bén của Insight | Vượt qua quan sát bề mặt, chỉ đúng điểm nghẽn cốt lõi | 30 Điểm |
| Tính Khả Thi Của Khuyến Nghị | 20% | Đề xuất giải pháp hành động cụ thể, tiêu chuẩn SMART, khung phân nhiệm RACI | Khả thi cao, có lộ trình triển khai và dự trù ngân sách | 20 Điểm |
| Kỹ Năng Thuyết Trình & Storytelling | 15% | Cấu trúc câu chuyện SCR/BLUF, diễn đạt tự tin, trực quan hóa thuyết phục | Tác phong chuyên nghiệp, truyền tải thông điệp mạch lạc | 15 Điểm |
| Bản Lĩnh Phản Biện & Q&A | 10% | Khả năng bảo vệ phương pháp luận, trả lời đúng trọng tâm chất vấn | Bình tĩnh, lập luận dựa trên số liệu thực chứng | 10 Điểm |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Tiến hành thuyết trình Dự án BI trong thời lượng 12 phút chuẩn mực: Mở đầu ấn tượng bằng thông điệp cốt lõi BLUF, dẫn dắt bối cảnh bài toán theo cấu trúc SCR, và trình diễn bảng điều khiển Dashboard động trực tiếp trên màn hình chiếu.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Bảo vệ các phát hiện và hiểu biết sâu sắc (Insights): Chứng minh tính đúng đắn của các kết luận phân tích bằng cách đào sâu vào các lát cắt dữ liệu khi được Hội đồng yêu cầu.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Bảo vệ tính khả thi của các kiến nghị kinh doanh: Giải thích lý do lựa chọn các giải pháp ưu tiên, cách thức đo lường hiệu quả sau triển khai và phương án kiểm soát rủi ro vận hành.
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Lắng nghe, ghi nhận ý kiến nhận xét của Hội đồng Giám khảo; tiếp nhận đánh giá điểm số chính thức và hoàn thành hồ sơ nghiệm thu môn học BI301.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* Biên bản đánh giá bảo vệ đồ án tốt nghiệp môn học BI301 có chữ ký xác nhận của Hội đồng Đánh giá + Tệp dự án lưu trữ chính thức.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S20_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Hội đồng Đánh giá & Ban Quản trị Doanh nghiệp (Board of Directors): 15 Điểm.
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

# BÀI THỰC HÀNH: SESSION 18: TỪ DASHBOARD ĐẾN INSIGHT VÀ QUYẾT ĐỊNH
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: TikTok Shop Việt Nam  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp TikTok Shop Việt Nam bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Trưởng nhóm Phân tích BI (Head of BI) tại TikTok Shop Việt Nam. Sau đợt Siêu Sale Ngày Đôi (Mega Campaign 11.11), bạn nhận được một bảng điều khiển Dashboard đồ sộ với hơn 30 chỉ số và biểu đồ đo lường hiệu suất bán hàng qua các phiên phát sóng trực tiếp (Livestream Shopping). Tổng Giám đốc chuẩn bị có cuộc họp chiến lược với các nhà bán hàng và nhà sáng tạo nội dung hàng đầu. Ông yêu cầu bạn: 'Tôi không cần xem lại từng con số thống kê; hãy rút gọn Dashboard này thành một Báo cáo Chiến lược Điều hành (Executive Briefing) dài đúng 1 trang theo nguyên lý BLUF (Bottom Line Up Front), chỉ rõ Insight kinh doanh sâu sắc và đề xuất các quyết định hành động có thể triển khai ngay'.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của TikTok Shop Việt Nam để phục vụ phiên thực hành:

| Chỉ Số Vận Hành Mega Sale | Giá Trị Thực Đạt | So Với Mục Tiêu (%) | So Với Đợt Sale Trước (%) | Nhận Xét Quan Sát Thô (Observation) |
| :--- | :--- | :--- | :--- | :--- |
| Tổng Giá Trị Hàng Hóa GMV (Tỷ VNĐ) | 320.5 | +14.5% (Vượt chỉ tiêu) | +28.0% | Doanh thu tăng trưởng mạnh mẽ trên toàn sàn |
| Lượt Xem Livestream (Triệu Lượt) | 85.0 | +21.4% | +35.0% | Lượng người xem phiên live đạt mức kỷ lục |
| Tỷ Lệ Chuyển Đổi Đơn Từ Livestream (%) | 2.1% | -30.0% (Không đạt) | -1.2% điểm | Người xem đông nhưng tỷ lệ chốt đơn sụt giảm |
| Tỷ Lệ Hủy Đơn & Hoàn Hàng (%) | 22.8% | +52.0% (Vượt ngưỡng đỏ) | +8.5% điểm | Tỷ lệ hoàn hàng tăng cao bất thường sau phiên live |
| Thời Gian Giao Hàng Trung Bình (Ngày) | 4.8 | +37.1% (Chậm trễ) | +1.5 ngày | Đơn vị vận chuyển quá tải trong 3 ngày đầu |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Chuyển đổi dữ liệu: Viết 5 Quan sát thô (Observations), sau đó nâng cấp thành 3 Phát hiện có bằng chứng (Findings), và chắt lọc thành 2 Hiểu biết sâu sắc (Insights) giải mã nguyên nhân tỷ lệ hoàn hàng tăng vọt.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Ứng dụng kỹ thuật Kể chuyện bằng Dữ liệu (Data Storytelling) theo khung SCR (Situation - Tình huống thị trường, Complication - Trở ngại điểm nghẽn, Resolution - Giải pháp đột phá).
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Soạn thảo Bản tóm tắt điều hành Executive Summary dài 5 câu hoàn chỉnh theo nguyên lý BLUF (đưa thông điệp quan trọng nhất lên đầu câu).
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Xây dựng 02 Khuyến nghị quản trị hành động (Recommendations) đáp ứng tiêu chuẩn SMART, kèm theo Ma trận phân công trách nhiệm RACI (Responsible, Accountable, Consulted, Informed).
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Bản báo cáo Executive Briefing 1 trang hoàn chỉnh theo cấu trúc BLUF - SCR - SMART - RACI sẵn sàng trình bày trước Ban Giám Đốc TikTok Shop.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S18_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp TikTok Shop Việt Nam: 15 Điểm.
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

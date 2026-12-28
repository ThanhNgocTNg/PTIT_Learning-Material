# BÀI THỰC HÀNH: SESSION 11: NGUYÊN TẮC THIẾT KẾ DASHBOARD
**Học phần**: BI301 - Business Intelligent  
**Chương trình**: Cử nhân Công nghệ Thông tin & Kinh tế số (PTIT x Rikkei Education)  
**Thời lượng thực hành**: 120 phút  
**Doanh nghiệp nghiên cứu thực tiễn**: Pharmacity Việt Nam  

---

## 🎯 1. MỤC TIÊU THỰC HÀNH (LEARNING OBJECTIVES)

Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3 - Application)**:
  * Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Pharmacity Việt Nam bằng các công cụ phân tích hiện đại (Microsoft Excel / Power Query / Lark Base).
  * Vận dụng thành thạo các mô hình lý thuyết và quy trình phân tích chuẩn mực để bóc tách bài toán kinh doanh.
* **Mức độ Phân tích (Bloom Level 4 - Analysis)**:
  * Tính toán chính xác các chỉ số đo lường hiệu suất cốt lõi, phát hiện các điểm dị biệt và xu hướng phân hóa giữa các phân khúc.
  * Phân rã nguyên nhân gốc rễ của sự biến động chỉ số dựa trên số liệu thực chứng, loại bỏ các phỏng đoán cảm tính chủ quan.
* **Kỹ năng chuyên môn & Thái độ nghề nghiệp**:
  * Rèn luyện tư duy phản biện dựa trên dữ liệu (Data-driven Mindset).
  * Đóng gói báo cáo và sản phẩm phân tích đạt chuẩn mực quản trị doanh nghiệp.

---

## 📋 2. TÌNH HUỐNG THỰC HÀNH (BUSINESS SCENARIO)

Bạn là Chuyên viên Thiết kế Giao diện BI (BI UI/UX Designer) tại Chuỗi bán lẻ dược phẩm Pharmacity với hơn 1.000 nhà thuốc toàn quốc. Ban Giám đốc nhận được hai bản mẫu Dashboard từ bộ phận kỹ thuật nhưng phản ánh: 'Bảng điều khiển quá nhiều màu sắc sặc sỡ, biểu đồ 3D rối mắt, thiếu hệ thống phân cấp thị giác và không thể trả lời được câu hỏi kinh doanh trong vòng 5 giây'. Bạn được giao nhiệm vụ đánh giá các lỗi thiết kế trên 2 mẫu dashboard hiện tại, áp dụng tỷ lệ Data-Ink Ratio của Edward Tufte, nguyên tắc Gestalt và phác thảo một bản thiết kế khung (Wireframe) chuẩn mực trên lưới 12 cột cho Giám đốc Vận hành chuỗi.

---

## 📊 3. DỮ LIỆU ĐẦU VÀO MÔ PHỎNG (DATASET / RAW DATA)

Dưới đây là tập dữ liệu mẫu trích xuất từ hệ thống quản trị vận hành của Pharmacity Việt Nam để phục vụ phiên thực hành:

| Cấu Phần Dashboard | Hiện Trạng Mẫu 1 (Lỗi Thiết Kế) | Hiện Trạng Mẫu 2 (Lỗi Thiết Kế) | Nguyên Tắc Khoa Học Vi Phạm | Giải Pháp Chuẩn Hóa Đề Xuất |
| :--- | :--- | :--- | :--- | :--- |
| Vùng Thẻ Chỉ Số (KPI Cards) | 12 thẻ kích thước nhỏ, font chữ 9pt | Không có thẻ tổng quan, chỉ có bảng số thô | Quy tắc 5 giây & Tải trọng nhận thức | Tinh gọn còn 4 thẻ KPI chính ở góc trên bên trái |
| Lựa Chọn Biểu Đồ | Dùng biểu đồ tròn 3D chia 15 phần | Dùng biểu đồ radar phức tạp cho doanh số | Khả năng ước lượng thị giác của mắt người | Thay bằng biểu đồ thanh ngang (Bar Chart) xếp hạng |
| Phối Màu Sắc | Dùng 8 màu sắc rực rỡ ngẫu nhiên | Toàn bộ màu đỏ cảnh báo gây ức chế thị giác | Nguyên tắc Gestalt & Tâm lý học màu sắc | Dùng tông màu trung tính (Xám/Xanh Navy), tạo điểm nhấn cam |
| Tổ Chức Bố Cục | Bố cục dàn trải không theo trật tự | Đặt biểu đồ chi tiết lên đầu trang | Bố cục đọc hình chữ F và chữ Z | Đặt KPI tổng quan -> Xu hướng -> Chi tiết danh mục |
| Tỷ Lệ Data-Ink | Viền khung đậm, đổ bóng 3D, nền sọc caro | Đường lưới dày đặc che khuất đường dữ liệu | Data-Ink Ratio (Edward Tufte) | Xóa bỏ toàn bộ đường viền thừa, làm mờ đường lưới phụ |

---

## 📝 4. HƯỚNG DẪN THỰC HÀNH TỪNG BƯỚC (STEP-BY-STEP EXECUTION)

### 🔹 Bước 1: Khám phá, Thẩm định và Chuẩn bị Dữ liệu (25 Phút)
* Rà soát và chỉ rõ ít nhất 5 lỗi thiết kế nghiêm trọng trên 2 Dashboard mẫu của Pharmacity dựa trên các nguyên tắc khoa học thị giác.
* Thực hiện rà soát các kiểu dữ liệu, phát hiện giá trị khuyết thiếu và áp dụng quy tắc làm sạch sơ bộ.

### 🔹 Bước 2: Xây dựng Mô hình Chỉ số & Phân tích Đa chiều (35 Phút)
* Xác định chân dung và nhu cầu thông tin của Giám đốc Vận hành (COO): Cần theo dõi những chỉ số nào, tần suất cập nhật và hành động can thiệp tương ứng.
* Sử dụng các hàm tính toán chuyên sâu hoặc kỹ thuật tổng hợp dữ liệu để thiết lập hệ thống đo lường hiệu suất.

### 🔹 Bước 3: Đào sâu Phân tích & Bóc tách Nguyên nhân (35 Phút)
* Phác thảo bản thiết kế khung Dashboard Wireframe phân cấp trên hệ thống lưới (Grid System) gồm 3 khu vực: Vùng tổng quan cấp cao (Header & KPI Cards), Vùng xu hướng & so sánh (Trends & Comparisons), và Vùng chi tiết phân rã (Breakdown Table).
* Đối chiếu kết quả phân tích giữa các phân nhóm, phát hiện các quy luật ẩn sâu và xây dựng luận cứ giải thích biến động.

### 🔹 Bước 4: Đóng gói Báo cáo & Đề xuất Quyết định Quản trị (25 Phút)
* Xây dựng Bảng quy chuẩn giao diện (Style Guide) quy định bảng màu thương hiệu, kích thước phông chữ, quy cách đặt tên biểu đồ và cơ chế tương tác bộ lọc.
* Tổng hợp các phát hiện then chốt thành bản tóm tắt điều hành (Executive Summary) ngắn gọn, súc tích và đề xuất giải pháp hành động cụ thể.

---

## 📦 5. SẢN PHẨM ĐẦU RA KỲ VỌNG (DELIVERABLES)

Mỗi sinh viên (hoặc nhóm sinh viên) cần hoàn thành và nộp lên hệ thống học tập LMS các sản phẩm sau:
* 01 Bản báo cáo phân tích lỗi thiết kế + 01 Bản vẽ Dashboard Wireframe (bằng giấy hoặc công cụ vẽ Draw.io/Figma) + Bảng Style Guide chuẩn hóa.
* Quy chuẩn đặt tên tệp nộp bài: `BI301_S11_Lab_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.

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
  * Đề xuất giải pháp hành động cụ thể, khả thi, gắn liền với bối cảnh doanh nghiệp Pharmacity Việt Nam: 15 Điểm.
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

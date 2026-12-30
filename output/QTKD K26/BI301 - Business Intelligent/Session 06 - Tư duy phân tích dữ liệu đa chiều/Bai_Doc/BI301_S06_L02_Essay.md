# Lesson 2: Drill-down và phân rã vấn đề

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: 5 Thao Tác Đại Số Cơ Bản trên Khối Dữ Liệu OLAP

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày định nghĩa và cơ chế hoạt động của 5 thao tác đại số cơ bản trên khối dữ liệu đa chiều: Cắt lớp (Slice), Cắt khối (Dice), Khoan sâu (Drill-down), Cuộn tổng hợp (Roll-up), và Xoay chiều (Pivot).

**Tiêu chí đánh giá (Rubric):**
- Nêu đúng tên và định nghĩa chính xác cả 5 thao tác: 15 Điểm.
- Nêu rõ sự khác biệt giữa Drill-down (tăng độ chi tiết) và Roll-up (giảm độ chi tiết): 10 Điểm.
- Văn phong chuẩn xác, rõ ràng: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
5 thao tác đại số kinh điển trên khối dữ liệu đa chiều OLAP:
1. Cắt lớp (Slice): Thao tác cố định một giá trị cụ thể trên một chiều phân tích để thu được một không gian con có số chiều ít hơn một chiều (ví dụ: Cố định Chiều Thời gian tại giá trị Năm 2024 để chỉ xem xét ma trận Sản phẩm x Khu vực).
2. Cắt khối (Dice): Thao tác thiết lập các điều kiện lọc đồng thời trên nhiều chiều phân tích để trích xuất một khối lập phương con nhỏ hơn (ví dụ: Lọc [Sản phẩm = 'Điện thoại'] AND [Khu vực = 'Miền Nam'] AND [Thời gian = 'Quý 3']).
3. Khoan sâu (Drill-down): Thao tác di chuyển từ cấp bậc dữ liệu tổng quan xuống cấp bậc dữ liệu chi tiết hơn dọc theo cấu trúc phân cấp (Hierarchy) của một chiều phân tích (ví dụ: Đi từ Doanh thu cấp Năm -> Quý -> Tháng -> Ngày).
4. Cuộn tổng hợp (Roll-up): Thao tác ngược lại với Drill-down, gộp nhóm dữ liệu từ cấp độ chi tiết thành cấp độ tổng quan cấp cao hơn (ví dụ: Gộp doanh thu của từng Cửa hàng thành Doanh thu Thành phố, hoặc từ Thành phố thành Miền).
5. Xoay chiều (Pivot / Rotate): Thao tác hoán đổi vị trí giữa các trục tọa độ phân tích (ví dụ: chuyển một trường từ Vùng Hàng sang Vùng Cột trên bảng Pivot Table) nhằm cung cấp một góc nhìn đối sánh trực quan mới về mặt kinh doanh.

---

### Câu 2: So Sánh Drill-down Theo Cấp Bậc (Hierarchical) và Phân Tích Chéo Chiều (Cross-dimensional)

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích sự khác biệt giữa Khoan sâu theo cấp bậc nội tại của một chiều (Hierarchical Drill-down) và Khoan sâu chéo sang một chiều phân tích khác (Cross-dimensional Drill-down). Trong trường hợp nào việc phân tích chéo chiều đem lại cái nhìn đột phá cho nhà quản lý?

**Tiêu chí đánh giá (Rubric):**
- Định nghĩa và so sánh rõ cơ chế của Hierarchical Drill-down và Cross-dimensional Drill-down: 15 Điểm.
- Phân tích bối cảnh áp dụng và giá trị đột phá của Cross-dimensional Drill-down: 15 Điểm.
- Trình bày mạch lạc, logic: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Sự khác biệt giữa hai phương pháp khoan sâu dữ liệu:
- Khoan sâu theo Cấp bậc (Hierarchical Drill-down): Di chuyển theo một lộ trình phân cấp cố định đã được định nghĩa sẵn bên trong cùng một Chiều dữ liệu duy nhất (ví dụ: Chiều Thời gian đi từ Năm -> Quý -> Tháng; Chiều Địa lý đi từ Vùng miền -> Tỉnh -> Cửa hàng). Phương pháp này giúp nhà quản lý xác định chính xác địa bàn hoặc đơn vị thời gian phát sinh biến động.
- Khoan sâu Chéo Chiều (Cross-dimensional Drill-down): Chuyển hướng khảo sát từ một chiều phân tích này sang một chiều phân tích hoàn toàn độc lập khác để tìm kiếm mối liên hệ nhân quả (ví dụ: Sau khi nhận diện Cửa hàng FPT Shop Cầu Giấy bị sụt giảm doanh thu [Chiều Địa lý], nhà phân tích lập tức khoan sâu sang Chiều Nhóm Khách hàng để xem nhóm khách hàng nào ngừng mua sắm, rồi tiếp tục khoan sâu sang Chiều Kênh Tiếp thị để xem tỷ lệ tiếp cận chiến dịch quảng cáo).

Giá trị đột phá của Cross-dimensional Drill-down:
Khoan sâu theo cấp bậc chỉ trả lời được câu hỏi "Biến động xảy ra ở đâu, vào lúc nào?". Nhưng để trả lời câu hỏi "Tại sao điều đó xảy ra và đối tượng nào gây ra?", nhà phân tích bắt buộc phải thực hiện khoan sâu chéo chiều. Đây chính là chìa khóa mở ra các phát hiện kinh doanh (Insights) đột phá, giúp tổ chức nhìn thấy sự tương tác phức tạp giữa hành vi người dùng, chủng loại sản phẩm và hiệu quả của các kênh phân phối.

---

### Câu 3: Ứng Dụng Quy Trình 4 Bước Phân Rã Vấn Đề tại Chuỗi FPT Shop

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Giả sử bạn là Chuyên viên BI tại FPT Shop. Báo cáo kinh doanh tuần chỉ ra: 'Tỷ lệ hàng hoàn trả của ngành hàng Phụ kiện cao cấp tăng vọt từ 1.8% lên 6.5%'. Hãy áp dụng quy trình 4 bước phân rã dữ liệu (Overview -> Slice & Dice -> Hierarchical Drill-down -> Cross-dimensional Finding) để khoanh vùng và xác định nguyên nhân sự cố.

**Tiêu chí đánh giá (Rubric):**
- Vận dụng đúng quy trình 4 bước phân rã có cấu trúc: 15 Điểm.
- Đưa ra giả định logic, phù hợp với nghiệp vụ bán lẻ phụ kiện công nghệ: 15 Điểm.
- Đề xuất được giải pháp khắc phục cụ thể: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Áp dụng quy trình 4 bước phân rã dữ liệu điều tra sự cố hoàn trả phụ kiện tại FPT Shop:

1. Bước 1: Tổng quan (Overview):
   - Đánh giá hiện trạng: Tỷ lệ hoàn trả ngành hàng Phụ kiện cao cấp toàn chuỗi tăng vọt lên 6.5%, vượt xa ngưỡng kiểm soát tiêu chuẩn (Threshold) là 2.0%, gây tổn thất chi phí vận hành và làm giảm điểm hài lòng khách hàng.
2. Bước 2: Cắt lớp & Cắt khối (Slice & Dice):
   - Cắt lớp Chiều Kênh Bán Hàng: Tỷ lệ hoàn trả tại Cửa hàng vật lý chỉ là 1.2%, trong khi trên kênh Bán hàng Online (Website và sàn TMĐT) tăng vọt lên 12.8%. Vấn đề tập trung hoàn toàn ở kênh Online.
   - Cắt khối Chiều Nhóm Hàng: Trong các phụ kiện online, nhóm Ốp lưng và Cáp sạc có tỷ lệ hoàn bình thường (dưới 1.5%), nhưng nhóm 'Kính cường lực màn hình dòng điện thoại mới' có tỷ lệ hoàn trả lên tới 24.5%.
3. Bước 3: Khoan sâu theo Cấp bậc (Hierarchical Drill-down):
   - Khoan sâu từ Cấp Nhóm Hàng xuống Cấp Mã Hàng chi tiết (SKU Level): Phát hiện 90% số lượng đơn hoàn tập trung vào đúng 2 SKU kính cường lực của Nhà cung cấp X dành riêng cho mẫu điện thoại màn hình cong mới ra mắt.
4. Bước 4: Khoan sâu Chéo Chiều (Cross-dimensional Finding):
   - Khoan sâu sang Chiều Lý do Hoàn hàng (Return Reason Dimension) kết hợp với Chiều Lô Hàng Nhập (Inventory Batch): Dữ liệu phản hồi của khách hàng ghi nhận 88% khách khiếu nại "Kính bị hở mép viền, không thể dán khít vào màn hình điện thoại". Đối chiếu với lô hàng nhập khẩu ngày 15/9 cho thấy nhà sản xuất đã cắt sai thông số khuôn 0.3mm.

Kết luận & Hành động: Vấn đề không phải do nhân viên đóng gói hay đơn vị vận chuyển làm vỡ, mà do lỗi kỹ thuật khuôn đúc từ lô sản xuất của Nhà cung cấp X. FPT Shop lập tức tạm dừng bán 2 SKU này trên toàn hệ thống online, yêu cầu nhà cung cấp thu hồi đổi lô mới, đồng thời gửi thông báo xin lỗi và tặng voucher đền bù cho các khách hàng bị ảnh hưởng.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

# Lesson 1: Từ dữ liệu đến quyết định kinh doanh

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Tháp DIKW và Các Tầng Chuyển Hóa Giá Trị

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày định nghĩa và đặc điểm của 4 tầng trong Tháp nhận thức DIKW (Data - Information - Knowledge - Wisdom) trong bối cảnh quản trị doanh nghiệp. Nêu rõ sự khác biệt căn bản về mặt giá trị gia tăng và ngữ cảnh giữa tầng Dữ liệu (Data) và tầng Thông tin (Information).

**Tiêu chí đánh giá (Rubric):**
- Trình bày chính xác định nghĩa và bản chất 4 tầng Data, Information, Knowledge, Wisdom: 15 Điểm.
- Phân biệt rõ sự khác nhau cốt lõi giữa Data và Information (vai trò của ngữ cảnh, sự xử lý): 10 Điểm.
- Trình bày mạch lạc, sử dụng thuật ngữ học thuật chuẩn xác: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Tháp nhận thức DIKW là mô hình phân cấp kinh điển mô tả hành trình biến đổi từ các dữ kiện thô sơ thành năng lực hành động mang lại giá trị cao trong quản trị:
1. Tầng Dữ liệu (Data): Là các sự kiện, con số, ký tự thô rời rạc, chưa qua xử lý, ghi nhận các giao dịch phát sinh nhưng chưa có ngữ cảnh cụ thể (ví dụ: con số 45.000, chuỗi ký tự Q1_HCM).
2. Tầng Thông tin (Information): Là dữ liệu đã được gán ngữ cảnh, làm sạch, tổng hợp và định dạng theo các chiều phân tích để trả lời các câu hỏi Ai, Cái gì, Ở đâu, Khi nào (ví dụ: Doanh thu cuốc xe GrabBike tại Quận 1 đạt 45.000 đồng vào lúc 8h30 sáng).
3. Tầng Tri thức (Knowledge): Là thông tin được đối chiếu, liên kết với quy luật kinh doanh, hiểu biết ngành và mô hình vận hành nhằm trả lời câu hỏi Như thế nào và Tại sao (ví dụ: Hiểu rằng doanh thu giảm do tỷ lệ tài xế bật app tại khu vực sụt giảm vì mưa lớn).
4. Tầng Trí tuệ / Định hướng (Wisdom): Là cấp độ cao nhất, tích hợp tri thức với tầm nhìn chiến lược, đạo đức kinh doanh và dự báo xu hướng để ban hành quyết định hành động tối ưu (ví dụ: Thiết lập chính sách thưởng động Dynamic Pricing để cân bằng cung cầu tự động).

Sự khác biệt căn bản giữa Data và Information nằm ở yếu tố Ngữ cảnh (Context) và Khả năng hiểu (Meaning). Data mang tính khách quan thụ động và không thể dùng trực tiếp để ra quyết định; trong khi Information đã mang tính định hướng, giúp người quản lý nắm bắt được trạng thái thực tế của hệ thống kinh doanh.

---

### Câu 2: So sánh Hệ thống Vận hành OLTP và Hệ thống Phân tích BI

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích sự khác biệt giữa Hệ thống Xử lý Giao dịch Trực tuyến (OLTP) và Hệ thống Trí tuệ Doanh nghiệp (BI / OLAP). Vì sao một doanh nghiệp hiện đại không thể trực tiếp chạy các truy vấn phân tích quản trị phức tạp trên cơ sở dữ liệu vận hành OLTP?

**Tiêu chí đánh giá (Rubric):**
- So sánh chi tiết các tiêu chí: Mục tiêu, Cấu trúc dữ liệu, Thao tác dữ liệu, Tần suất cập nhật giữa OLTP và BI: 15 Điểm.
- Giải thích sâu sắc nguyên nhân kỹ thuật và nghiệp vụ không thể truy vấn phân tích trực tiếp trên OLTP (khóa bảng, suy giảm hiệu năng giao dịch): 15 Điểm.
- Lập luận logic, cấu trúc câu mạch lạc: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Sự khác biệt cốt lõi giữa hệ thống OLTP và hệ thống BI:
- Về Mục tiêu: OLTP (Online Transaction Processing) được thiết kế để phục vụ hoạt động vận hành thường nhật, xử lý hàng triệu giao dịch phát sinh tức thời với độ trễ tính bằng mili-giây. Hệ thống BI (Business Intelligence / OLAP) được thiết kế nhằm phục vụ phân tích dữ liệu đa chiều, tổng hợp thông tin lịch sử để hỗ trợ ra quyết định quản trị chiến lược.
- Về Cấu trúc dữ liệu: OLTP tổ chức theo mô hình Chuẩn hóa (Normalized - 3NF) nhằm triệt tiêu dữ liệu dư thừa, đảm bảo tính toàn vẹn dữ liệu khi Thêm, Sửa, Xóa. BI tổ chức theo mô hình Phi chuẩn hóa (Denormalized - Star Schema hoặc Snowflake Schema) tối ưu hóa tốc độ đọc và tổng hợp số liệu lớn.
- Về Thao tác: OLTP thực hiện liên tục các lệnh INSERT, UPDATE, DELETE trên từng dòng riêng lẻ. BI chủ yếu thực hiện các truy vấn đọc SELECT phức tạp trên hàng triệu dòng dữ liệu lịch sử.

Doanh nghiệp hiện đại bắt buộc phải tách biệt kho dữ liệu BI khỏi OLTP vì 2 lý do kỹ thuật cốt tử:
Thứ nhất, việc thực hiện các câu lệnh truy vấn phân tích quét toàn bộ dữ liệu lịch sử (Table Scan, Aggregate) trên cơ sở dữ liệu OLTP sẽ chiếm dụng toàn bộ tài nguyên CPU, bộ nhớ RAM và gây khóa bảng (Table Locking). Điều này làm tê liệt hệ thống tiếp nhận giao dịch thực tế của khách hàng (ví dụ: ứng dụng đặt xe bị treo, khách không thể thanh toán).
Thứ hai, dữ liệu OLTP phân mảnh rải rác trên hàng trăm bảng nghiệp vụ khác nhau, khiến việc trích xuất báo cáo quản trị tổng thể tốn rất nhiều công sức nối bảng (JOIN), làm chậm tiến độ ra quyết định của ban lãnh đạo.

---

### Câu 3: Ứng dụng Chu trình BI Giải quyết Bài toán Cung Cầu tại Grab Việt Nam

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Dựa vào Case Study Grab Việt Nam trong bài đọc, hãy phân tích cách Grab chuyển hóa dữ liệu vận hành từ chuỗi sự kiện hủy chuyến thành quyết định kinh doanh. Chỉ rõ vai trò của việc phân tích nguyên nhân gốc rễ thay vì vội vã đưa ra các chương trình khuyến mãi giảm giá cước vô căn cứ.

**Tiêu chí đánh giá (Rubric):**
- Trình bày đúng dòng chảy từ Data (cuốc xe bị hủy, thời gian chờ) đến Insight và Quyết định trong trường hợp Grab: 15 Điểm.
- Phân tích sâu sắc sự khác biệt giữa giải pháp cắt cội rễ (điều phối cung cầu tài xế) và giải pháp triệu chứng (giảm giá cước): 15 Điểm.
- Đúc kết bài học hành động cho nhà phân tích BI: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Trong Case Study Grab Việt Nam, dòng chảy chuyển hóa dữ liệu diễn ra bài bản qua các tầng nấc:
- Tầng Dữ liệu thô: Hệ thống ghi nhận hàng loạt log sự cố: Khách hàng chờ xe quá 7 phút, tỷ lệ tài xế từ chối nhận chuyến tăng lên 34% tại các quận trung tâm vào khung giờ 17h30 - 19h00.
- Tầng Thông tin: Dữ liệu được tổng hợp theo chiều Địa lý (Geo-spatial) và Thời gian (Time-series), chỉ ra rằng tỷ lệ hủy cuốc không phân bổ đồng đều mà tập trung cao độ tại các điểm nóng như tòa nhà văn phòng, khu vực ngập nước sau cơn mưa lớn.
- Tầng Tri thức & Insight: Đội ngũ BI bóc tách nguyên nhân và phát hiện ra rằng vấn đề không phải do khách hàng chê cước đắt, mà do sự thiếu hụt tài xế cục bộ tại hiện trường. Tài xế ngần ngại di chuyển vào các tuyến đường ùn tắc vì lo sợ kẹt xe kéo dài làm giảm thu nhập trên giờ.
- Tầng Quyết định (Decision): Grab không lựa chọn tung voucher giảm giá cho hành khách (vì giảm giá chỉ làm tăng thêm nhu cầu gọi xe, khiến tình trạng thiếu hụt tài xế càng trở nên nghiêm trọng). Thay vào đó, Grab kích hoạt thuật toán Nhân giá động (Surge Pricing) kết hợp Thưởng nóng theo khu vực (Heatmap Bonus) để thu hút tài xế từ các vùng phụ cận di chuyển vào tâm điểm nóng.

Bài học thực tiễn: Người làm phân tích BI chuyên nghiệp không bao giờ dừng lại ở triệu chứng bề mặt. Việc giải quyết đúng căn nguyên thiếu hụt nguồn cung đã giúp Grab bảo vệ biên lợi nhuận, giữ chân khách hàng bằng chất lượng phục vụ ổn định thay vì tiêu hao ngân sách vào các chiến dịch giảm giá thiếu hiệu quả.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

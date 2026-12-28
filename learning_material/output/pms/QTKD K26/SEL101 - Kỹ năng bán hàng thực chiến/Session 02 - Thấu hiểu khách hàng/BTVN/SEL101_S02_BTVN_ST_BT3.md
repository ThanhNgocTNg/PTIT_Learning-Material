# Bài tập về nhà: Xây dựng chiến lược tư vấn cá nhân hóa dựa trên dữ liệu lịch sử mua sắm đa kênh

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S02_L01_BTVN_ST_BT3
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 02 - Thấu hiểu khách hàng
- **Lesson:** Lesson 1: Thấu hiểu chân dung khách hàng
- **Mức độ:** Mức 4: Sáng tạo (ST) - Giỏi
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Hệ sinh thái MWG sở hữu dữ liệu mua sắm khổng lồ của hơn 25 triệu khách hàng trên chuỗi Thế Giới Di Động, Điện Máy Xanh, Bách Hóa Xanh và chuỗi nhà thuốc An Khang.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Tư vấn & Trải nghiệm Khách hàng

Bạn được giao thiết kế hệ thống 'Trợ lý Bán hàng Thông minh (Smart Sales Assistant App)' trên máy tính bảng của nhân viên: Khi khách hàng bước vào cửa hàng và quét mã thành viên, hệ thống lập tức hiển thị chân dung khách hàng, lịch sử mua sắm và gợi ý chính xác sản phẩm khách hàng đang có nhu cầu cao nhất.

## 4. Dữ liệu / Thông tin đầu vào
| Trường thông tin khách hàng trên App | Dữ liệu khách hàng Chị Lan (32 tuổi) | Gợi ý hành động cho nhân viên tư vấn |
| :--- | :--- | :--- |
| **Lịch sử mua sắm 12 tháng qua** | Mua máy giặt Electrolux, mua thuốc bổ cho trẻ em tại An Khang | Gia đình có con nhỏ, chú trọng sức khỏe và tiện nghi gia đình |
| **Thiết bị điện thoại hiện tại** | Đang dùng iPhone 11 (mua từ năm 2020, bộ nhớ 64GB) | Máy đã cũ 4 năm, dung lượng thấp, khả năng cao sắp hết bộ nhớ |
| **Hành vi lướt App gần đây** | Đã 3 lần xem trang chi tiết máy lọc không khí và iPhone 15 Plus | Đang cân nhắc thiết bị bảo vệ hô hấp cho con và muốn đổi điện thoại pin trâu |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế giao diện hiển thị 1 màn hình (One-page Dashboard) cho nhân viên
Bố trí 5 trường thông tin quan trọng nhất giúp nhân viên nắm bắt nhanh chân dung khách trong 15 giây.

### Nhiệm vụ 2: Sáng tạo kịch bản mở đầu hội thoại dựa trên dữ liệu (Data-driven Icebreaker)
Soạn lời chào và câu hỏi gợi mở khéo léo kết nối từ việc chăm sóc con cái sang giải pháp máy lọc không khí mà không làm khách giật mình vì bị theo dõi thông tin.

### Nhiệm vụ 3: Thiết kế thuật toán gợi ý sản phẩm mua kèm thông minh (Next-Best-Action)
Xây dựng logic tự động đề xuất: Nếu khách quan tâm máy lọc không khí, gợi ý gói vệ sinh màng lọc định kỳ và ưu đãi đổi điện thoại dung lượng lớn để lưu ảnh gia đình.

### Nhiệm vụ 4: Quy định nguyên tắc bảo mật và quyền riêng tư đạo đức (Data Ethics Policy)
Thiết lập 3 điều nghiêm cấm khi nhân viên sử dụng dữ liệu khách hàng nhằm bảo vệ quyền riêng tư cá nhân.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Thiết kế giao diện One-page Dashboard nhân viên.
- Phần 2: Kịch bản mở đầu hội thoại Data-driven tinh tế.
- Phần 3: Ma trận gợi ý Next-Best-Action logic.
- Phần 4: Quy chế đạo đức dữ liệu bảo vệ quyền riêng tư.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Thiết kế Dashboard trực quan (2.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Bố cục khoa học, màu sắc nhận diện trạng thái khách hàng nhanh gọn (1.25 điểm).
- Thông tin súc tích, dễ đọc lướt trong 15 giây khi khách đang bước vào (1.25 điểm).

2. Tiêu chí 2: Kịch bản mở đầu hội thoại tự nhiên (2.5 điểm)
- Lời chào ấm áp, kết nối duyên dáng với nhu cầu chăm sóc con nhỏ (1.25 điểm).
- Tuyệt đối không nói 'em thấy trên hệ thống chị vừa xem máy lọc không khí' gây cảm giác bị rình rập (1.25 điểm).

3. Tiêu chí 3: Logic Next-Best-Action (2.5 điểm)
- Mối liên kết giữa các sản phẩm trong hệ sinh thái hợp lý, giá trị gia tăng cao (1.25 điểm).
- Tối ưu hóa tỷ lệ chuyển đổi bán chéo chéo ngành hàng (Cross-selling) (1.25 điểm).

4. Tiêu chí 4: Quy chế đạo đức dữ liệu (2.5 điểm)
- Tuân thủ nghiêm ngặt Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân (1.25 điểm).
- Chế tài kỷ luật rõ ràng nếu nhân viên làm lộ lọt thông tin của khách (1.25 điểm).

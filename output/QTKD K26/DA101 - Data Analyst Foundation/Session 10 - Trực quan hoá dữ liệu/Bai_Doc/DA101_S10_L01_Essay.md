# Câu hỏi ôn tập bài đọc — Lesson 1: Các dạng biểu đồ trong phân tích dữ liệu

## Danh sách câu hỏi tự luận

### Câu 1: Ma trận lựa chọn biểu đồ theo ba mục tiêu phân tích

**Câu hỏi:** Nêu các dạng biểu đồ ưu tiên lựa chọn tương ứng với ba mục tiêu phân tích gồm So sánh (Comparison), Xu hướng (Trend) và Cơ cấu (Composition).

**Câu trả lời:** Với mục tiêu So sánh giữa các danh mục, ưu tiên dùng biểu đồ cột dọc (`Column Chart`) khi ít nhóm và nhãn ngắn, hoặc biểu đồ thanh ngang (`Bar Chart`) khi có nhiều nhóm hay nhãn dài. Với mục tiêu phân tích Xu hướng biến động liên tục theo thời gian, ưu tiên dùng biểu đồ đường (`Line Chart`). Với mục tiêu thể hiện Cơ cấu tỷ trọng trong một tổng thể 100%, ưu tiên dùng biểu đồ tròn hoặc vành khuyên (`Pie / Donut Chart`) khi có từ 2 đến 5 nhóm rõ nét, hoặc biểu đồ cột chồng 100% khi cần so cơ cấu qua nhiều kỳ.

### Câu 2: Khái niệm Chart Junk và nguyên tắc trục tung cho biểu đồ cột

**Câu hỏi:** Chart Junk (nhiễu thị giác trên biểu đồ) là gì và vì sao biểu đồ cột/thanh bắt buộc phải có trục giá trị bắt đầu từ `0`?

**Câu trả lời:** Chart Junk là các chi tiết trang trí thừa thãi không mang thông tin dữ liệu như hiệu ứng 3D, nền màu rối, viền đậm hoặc đường lưới dày đặc làm phân tán sự chú ý khỏi thông điệp chính. Biểu đồ cột và thanh bắt buộc bắt đầu trục giá trị từ `0` vì mắt người ước lượng độ lớn thông qua tỷ lệ chiều dài cột; nếu cắt bỏ phần gốc trục từ `0`, sự chênh lệch nhỏ sẽ bị phóng đại sai lệch và gây hiểu nhầm cho người ra quyết định.

### Câu 3: Vận dụng chọn biểu đồ, giới hạn lát cắt và viết Action Title chính xác

**Câu hỏi:** Trong báo cáo chiến dịch 11.11 của Sunhouse Mall, bạn có ba bảng số liệu: (a) Doanh thu 5 nhóm hàng có tên dài (Nồi chiên không dầu dẫn đầu 1.420/4.000 triệu đồng, 35,5%); (b) Doanh thu theo 24 khung giờ; và (c) Cơ cấu nguồn lưu lượng gồm 4 kênh (Shopee Live 46%, Shopee Ads 31%, Tự nhiên 17%, Affiliate & Khác 6%). Hãy chọn dạng biểu đồ phù hợp cho từng bảng, giải thích ngắn gọn và viết một câu Action Title chính xác cho biểu đồ cơ cấu lưu lượng (tránh nhầm với doanh thu).

**Câu trả lời:** (a) Dùng **Bar Chart** sắp xếp giảm dần, trục giá trị bắt đầu từ 0 vì tên nhóm hàng dài và cần thể hiện rõ thứ hạng; (b) Dùng **Line Chart** vì dữ liệu biến động liên tục theo 24 mốc thời gian; (c) Dùng **Donut / Pie Chart** (tối đa 5 lát cắt, ở đây có đúng 4 kênh tổng 100%). Action Title chuẩn cho biểu đồ cơ cấu lưu lượng: *"Shopee Live chiếm 46% tổng lưu lượng truy cập chiến dịch 11.11, vượt xa Shopee Ads (31%)"* — tuyệt đối không viết nhầm là "46% doanh thu" vì tỷ trọng lưu lượng không đồng nghĩa với tỷ trọng doanh thu.

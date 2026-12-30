# Câu hỏi ôn tập bài đọc — Lesson 2: Lọc và phân tích dữ liệu với Pivot Table

## Danh sách câu hỏi tự luận

### Câu 1: Phân biệt Pivot Filter và Slicer

**Câu hỏi:** So sánh `Pivot Filter` và `Slicer` trên Google Sheets theo vị trí thiết lập, mục đích sử dụng và nêu điều kiện bắt buộc để một `Slicer` có thể tác động đồng bộ lên nhiều bảng Pivot Table và biểu đồ.

**Câu trả lời:** `Pivot Filter` được thiết lập bên trong Pivot Table Editor theo danh sách giá trị hoặc điều kiện (`Filter by condition`), phù hợp để duy trì các điều kiện lọc nền ổn định như chỉ giữ đơn hàng `Hoàn thành`. Trong khi đó, `Slicer` là thanh lọc tương tác đặt trực tiếp trên trang báo cáo, hiển thị rõ trạng thái đang chọn để người quản lý tự lọc linh hoạt theo Khu vực/Kênh ngay trong buổi họp. Điều kiện bắt buộc để `Slicer` đồng bộ nhiều bảng Pivot và biểu đồ là tất cả các đối tượng đó phải sử dụng **cùng một phạm vi dữ liệu nguồn** phù hợp.

### Câu 2: Vận dụng thao tác sắp xếp theo giá trị (Sort by Values)

**Câu hỏi:** Vì sao nên chuyển từ sắp xếp mặc định sang `Sort by Values` trên Pivot Table? Nêu các bước thao tác để xếp hạng ngành hàng theo tổng doanh thu giảm dần.

**Câu trả lời:** Mặc định Pivot Table sắp xếp nhãn hàng theo thứ tự chữ cái (`A → Z`), khiến người đọc khó nhận ra ngay nhóm đóng góp lớn nhất hoặc yếu nhất. Để xếp hạng theo doanh thu giảm dần: trong Pivot Table Editor tại mục `Rows` chọn trường ngành hàng → đổi `Sort by` từ tên trường sang chỉ số `SUM of Net_Revenue` → chọn `Order: Descending`. Khi đó, ngành hàng có doanh thu cao nhất (ví dụ Sữa nước: 631,30 tỷ đồng) sẽ nằm ngay dòng đầu tiên để ưu tiên theo dõi.

### Câu 3: Đọc bảng chéo đa chiều và kết hợp số tuyệt đối với phần trăm

**Câu hỏi:** Giả sử bảng chéo Ngành hàng × Kênh cho thấy Quý 2 so với Quý 1: Kênh MT tăng từ 250 tỷ lên 295 tỷ (+18,0%), còn Kênh GT tăng từ 400 tỷ lên 407,93 tỷ (+2,0%), nhưng riêng Sữa bột kênh GT giảm từ 76,00 tỷ xuống 62,63 tỷ (-17,6%). Hãy phân tích vì sao cần lập bảng chéo đa chiều và đọc song song chênh lệch tuyệt đối với tỷ lệ tăng trưởng trong tình huống này, đồng thời đưa ra một khuyến nghị hành động.

**Câu trả lời:** Nếu chỉ xem tổng toàn quốc (+52,93 tỷ, +8,1% QoQ), người quản lý sẽ bị "trung bình đánh lừa" và bỏ sót sự sụt giảm mạnh của Sữa bột tại kênh GT (-13,37 tỷ, -17,6% QoQ). Đặt chênh lệch tuyệt đối cạnh phần trăm tăng trưởng cho thấy kênh MT đóng góp tới +45,00 tỷ (85% mức tăng trưởng toàn hệ thống), còn mức giảm -13,37 tỷ của Sữa bột GT kéo lùi gần hết đà tăng của các ngành hàng khác trong kênh GT. Khuyến nghị: tăng cường giao vận lạnh đáp ứng đà tăng kênh MT và rà soát ngay chính sách giá, trưng bày ngành Sữa bột tại kênh GT.

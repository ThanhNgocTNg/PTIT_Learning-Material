# Câu hỏi ôn tập bài đọc — Lesson 2: Tạo biểu đồ trong Google Sheet

## Danh sách câu hỏi tự luận

### Câu 1: Phân biệt vai trò hai thẻ Setup và Customize trong Chart Editor

**Câu hỏi:** Nêu chức năng chính của hai thẻ `Setup` và `Customize` trong công cụ Chart Editor trên Google Sheets.

**Câu trả lời:** Thẻ `Setup` dùng để thiết lập cấu trúc dữ liệu cốt lõi của biểu đồ, bao gồm chọn loại biểu đồ (`Chart type`), xác định vùng dữ liệu nguồn (`Data range`), thiết lập trục hoành (`X-axis`) và các chuỗi giá trị (`Series`). Thẻ `Customize` dùng để tùy chỉnh hình thức hiển thị và thẩm mỹ như đặt tiêu đề hành động (`Chart & axis titles`), phối màu và bật nhãn số liệu (`Series`), bố trí chú giải (`Legend`), thiết lập gốc trục số và tinh chỉnh độ mờ đường lưới (`Gridlines`).

### Câu 2: Lưu ý bắt buộc khi tạo biểu đồ từ Pivot Table

**Câu hỏi:** Vì sao khi dựng biểu đồ trực tiếp từ Pivot Table trên Google Sheets, người phân tích phải tránh chọn dòng `Grand Total`?

**Câu trả lời:** Vì dòng `Grand Total` có giá trị bằng tổng tất cả các nhóm thành phần cộng lại, nên nếu đưa vào vùng dữ liệu biểu đồ, nó sẽ tạo ra một cột tổng cao vọt làm nén thấp và mất khả năng so sánh giữa các nhóm thành phần (ở biểu đồ cột/thanh), hoặc chiếm đúng 50% tổng diện tích vòng tròn (ở biểu đồ tròn), làm sai lệch hoàn toàn tỷ lệ hiển thị thực tế.

### Câu 3: Thực hành cấu hình Combo Chart trên bảng Pivot 6 tuần

**Câu hỏi:** Giả sử bảng Pivot Table (`A1:C8`) của Sunhouse Mall gồm dòng tiêu đề (`A1:C1`), 6 tuần (`A2:C7`: Tuần 41–46 với Doanh thu đạt đỉnh 2.350 triệu ở Tuần 45 và Tỷ suất lợi nhuận ròng giảm từ 18,5% xuống 12,8% ở Tuần 46) và dòng `Grand Total` ở hàng 8. Hãy nêu chính xác vùng `Data range` cần chọn, các bước cấu hình `Combo Chart` có trục phụ (`Right axis`) trong Chart Editor và viết một câu `Action Title` phù hợp.

**Câu trả lời:** Chọn `Data range` là `A1:C7` (loại bỏ hàng 8 `Grand Total` để không nén bẹp các tuần thành phần). Trong thẻ `Setup`, chọn `Chart type: Combo chart`, kiểm tra `X-axis` là cột Tuần và hai chuỗi `Series` là Doanh thu thuần (cột) và Tỷ suất lợi nhuận ròng (đường). Trong thẻ `Customize → Series`, chọn riêng chuỗi `Tỷ suất lợi nhuận ròng`, chuyển `Axis` sang `Right axis` (trục phải) để tách thang đo `%` khỏi triệu đồng, đồng thời đặt trục giá trị bên trái bắt đầu từ `0`. Action Title phù hợp: *"Doanh thu đạt đỉnh Tuần 45 (2.350 triệu) nhưng tỷ suất lợi nhuận giảm còn 12,8% ở Tuần 46"*.

# Câu hỏi ôn tập bài đọc — Lesson 1: Bảng tổng hợp trong Google Sheet/Excel (Pivot Table)

## Danh sách câu hỏi tự luận

### Câu 1: Khái niệm và giá trị cốt lõi của Pivot Table

**Câu hỏi:** Pivot Table (Bảng tổng hợp đa chiều) là gì và công cụ này mang lại ba giá trị nền tảng nào cho chuyên viên phân tích dữ liệu?

**Câu trả lời:** Pivot Table là công cụ tích hợp sẵn trong Google Sheets và Excel giúp tự động phân loại, gom nhóm, tính toán và xoay chiều các bảng dữ liệu phẳng quy mô lớn thành bảng tóm tắt cô đọng mà không cần viết công thức lặp thủ công. Ba giá trị nền tảng của công cụ này gồm: tốc độ và tính linh hoạt cao khi thay đổi góc nhìn phân tích, giảm thiểu sai sót do lỗi công thức thủ công, và bảo toàn nguyên vẹn dữ liệu nguồn vì bảng tổng hợp hoạt động trên trang tính độc lập.

### Câu 2: Cấu hình bốn khu vực Pivot Table cho tình huống phân phối
**Câu hỏi:** Cho bảng dữ liệu giao dịch sạch gồm các cột `Region`, `Channel`, `Outlet_ID`, `Order_Status` và `Net_Revenue`. Hãy thiết kế cấu hình bốn khu vực trong Pivot Table Editor (`Rows`, `Columns`, `Values`, `Filters`) để lập báo cáo tổng doanh thu, tỷ trọng doanh thu và số điểm bán hoạt động của các đơn hàng `Hoàn thành` theo từng khu vực và kênh bán, đồng thời nêu cách kiểm định kết quả trước khi trình bày.

**Câu trả lời:** Cấu hình Pivot Table gồm: `Rows` đặt `Region` (chiều phân loại chính); `Columns` đặt `Channel` (chiều đối chiếu ít nhóm); `Filters` đặt `Order_Status` và chỉ chọn `Hoàn thành` để loại trừ đơn hủy/hoàn; `Values` đưa ba chỉ số: `Net_Revenue` (`Summarize by: SUM`, `Show as: Default`), `Net_Revenue` (`Summarize by: SUM`, `Show as: % of grand total`) và `Outlet_ID` (`Summarize by: COUNTUNIQUE` để đếm điểm bán không trùng). Trước khi gửi báo cáo, cần đối chiếu dòng `Grand Total` của Pivot Table với tổng `SUMIFS` đơn hoàn thành trên bảng nguồn để bảo đảm khớp 100%, sau đó mới rút ra nhận định quản trị.

### Câu 3: Phân biệt `Summarize by` và `Show as` trong khu vực Values
**Câu hỏi:** Hãy phân biệt sự khác nhau giữa thuộc tính `Summarize by` (`SUM`, `COUNTA`, `COUNTUNIQUE`) và chế độ hiển thị `Show as` (`% of grand total`, `% of column`) trong khu vực `Values` của Pivot Table.

**Câu trả lời:** `Summarize by` quyết định **phép tính toán học** áp dụng lên trường dữ liệu: `SUM` cộng tổng giá trị số (doanh thu, sản lượng); `COUNTA` đếm mọi ô không rỗng kể cả văn bản (số dòng giao dịch); `COUNTUNIQUE` chỉ đếm số giá trị duy nhất không lặp (số điểm bán hoặc số mã SKU có phát sinh bán). Trong khi đó, `Show as` không đổi phép tính mà thay đổi **chế độ hiển thị kết quả** sang phần trăm tỷ trọng (ví dụ `% of grand total` chia từng ô cho tổng toàn bảng, `% of column` chia cho tổng cột) để phục vụ phân tích cơ cấu đóng góp.

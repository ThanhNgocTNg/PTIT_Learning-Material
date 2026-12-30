# Câu hỏi tự luận: Xử lý các lỗi dữ liệu liên quan đến ngày tháng

## Danh sách câu hỏi tự luận

### Câu 1: Bản chất kiểu Ngày (Date) và lỗi Locale trên Google Sheets
**Câu hỏi:** Trong Google Sheets, kiểu dữ liệu Ngày (Date) được lưu trữ ngầm dưới dạng gì và thiết lập Locale (Vùng miền) ảnh hưởng như thế nào đến việc đọc ngày tháng?
**Câu trả lời:** Trong Google Sheets, một giá trị Ngày hợp lệ được lưu trữ ngầm dưới dạng số nguyên liên tục (Date Serial Number) tính từ mốc gốc 30/12/1899 nên tự động căn lề phải và thực hiện được phép trừ ngày. Thiết lập Locale quyết định quy ước đọc thứ tự ngày – tháng: Locale United States đọc theo MM/DD/YYYY (tháng trước, ngày sau), còn Locale Vietnam đọc theo DD/MM/YYYY (ngày trước, tháng sau); nếu dữ liệu nguồn khác với Locale trang tính sẽ xảy ra lỗi đảo ngược ngày tháng hoặc chuyển thành chuỗi văn bản.

### Câu 2: Công dụng của bộ hàm DAY, MONTH và YEAR
**Câu hỏi:** Hãy nêu cú pháp và chức năng của ba hàm `DAY`, `MONTH`, `YEAR` trong Google Sheets.
**Câu trả lời:** Ba hàm trích xuất thành phần thời gian từ một ô chứa dữ liệu Ngày hợp lệ gồm: `=DAY(date)` trả về số nguyên biểu diễn ngày trong tháng (từ 1 đến 31); `=MONTH(date)` trả về số nguyên biểu diễn tháng trong năm (từ 1 đến 12); và `=YEAR(date)` trả về số nguyên 4 chữ số biểu diễn năm.

### Câu 3: Phân biệt hàm DATEVALUE và hàm DATE khi chuyển đổi ngày tháng
**Câu hỏi:** Hãy nêu chức năng của hàm `DATEVALUE` và hàm `DATE` trong việc xử lý dữ liệu ngày tháng bị lỗi dạng văn bản.
**Câu trả lời:** Hàm `=DATEVALUE(date_string)` dùng để chuyển đổi một chuỗi văn bản biểu diễn ngày tháng (phù hợp với định dạng Locale hiện tại hoặc chuẩn ISO YYYY-MM-DD) sang số thứ tự kiểu Ngày chuẩn. Hàm `=DATE(year, month, day)` dùng để ghép ba con số năm, tháng, ngày riêng biệt (thường trích xuất từ chuỗi văn bản) thành một giá trị kiểu Ngày chuẩn xác mà hoàn toàn không phụ thuộc vào thiết lập Locale của trang tính.

# Câu hỏi tự luận: Các hàm chuẩn hoá dữ liệu

## Danh sách câu hỏi tự luận

### Câu 1: Chức năng của hàm TRIM và bộ ba hàm UPPER, LOWER, PROPER
**Câu hỏi:** Hãy trình bày chức năng của hàm `TRIM` và phân biệt mục đích sử dụng giữa ba hàm `UPPER`, `LOWER`, `PROPER` trên Google Sheets.
**Câu trả lời:** Hàm `TRIM` dùng để loại bỏ toàn bộ khoảng trắng thừa ở đầu, ở cuối chuỗi và rút gọn nhiều khoảng trắng liên tiếp ở giữa các từ về đúng một dấu cách. Ba hàm chuẩn hóa chữ gồm: `UPPER` chuyển toàn bộ chuỗi thành chữ in hoa (phù hợp chuẩn hóa mã sản phẩm, mã cửa hàng); `LOWER` chuyển toàn bộ chuỗi thành chữ in thường (phù hợp chuẩn hóa email hoặc đưa về một dạng trước khi thay thế); và `PROPER` viết hoa chữ cái đầu tiên của mỗi từ (phù hợp chuẩn hóa họ tên khách hàng).

### Câu 2: Chức năng của hàm SUBSTITUTE và hàm VALUE
**Câu hỏi:** Nêu cú pháp, chức năng của hàm `SUBSTITUTE` và hàm `VALUE`, đồng thời giải thích vì sao hai hàm này thường đi cùng nhau khi làm sạch cột tiền tệ.
**Câu trả lời:** Hàm `=SUBSTITUTE(text, search_for, replace_with)` dùng để thay thế một chuỗi ký tự cụ thể bằng chuỗi khác (hoặc chuỗi rỗng `""` để xóa bỏ). Hàm `=VALUE(text)` dùng để chuyển đổi một chuỗi văn bản chứa chữ số sang kiểu dữ liệu Số (Number). Hai hàm này thường đi cùng nhau vì cột tiền tệ bị lỗi thường dính kèm đơn vị như "VNĐ", "đ" hoặc khoảng trắng; cần dùng `SUBSTITUTE` gỡ bỏ ký tự chữ trước, sau đó dùng `VALUE` ép kiểu sang số để thực hiện được các phép tính tổng hợp.

### Câu 3: Nguyên tắc lồng hàm làm sạch chuỗi từ trong ra ngoài
**Câu hỏi:** Giải thích thứ tự hoạt động của công thức lồng hàm `=VALUE(SUBSTITUTE(TRIM(A2), " VNĐ", ""))` khi xử lý ô `A2` chứa giá trị `"  450000 VNĐ "`.
**Câu trả lời:** Công thức hoạt động theo thứ tự từ trong ra ngoài qua ba bước: trước tiên hàm `TRIM(A2)` xóa khoảng trắng thừa đầu và cuối để thu được `"450000 VNĐ"`; tiếp theo hàm `SUBSTITUTE(..., " VNĐ", "")` xóa bỏ chuỗi `" VNĐ"` để còn lại chuỗi chữ số `"450000"`; cuối cùng hàm `VALUE(...)` chuyển đổi chuỗi văn bản `"450000"` thành giá trị kiểu Số `450000` có thể tính toán được.

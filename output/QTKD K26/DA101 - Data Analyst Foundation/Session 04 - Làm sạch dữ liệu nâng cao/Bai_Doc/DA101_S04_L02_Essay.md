# Câu hỏi tự luận: Tính năng tách dữ liệu thành nhiều cột

## Danh sách câu hỏi tự luận

### Câu 1: Phân biệt Split text to columns và hàm SPLIT
**Câu hỏi:** Hãy nêu điểm khác nhau cơ bản giữa công cụ `Split text to columns` và hàm `=SPLIT()` trên Google Sheets.
**Câu trả lời:** Công cụ `Split text to columns` là thao tác tách tĩnh một lần, biến dữ liệu thành giá trị cố định (không chứa công thức) và có thể ghi đè lên các cột bên phải nếu không chèn sẵn cột trống. Ngược lại, hàm `=SPLIT(text, delimiter)` là công thức động, tự động cập nhật kết quả tách mỗi khi dữ liệu gốc thay đổi và bảo toàn nguyên vẹn cột dữ liệu nguồn, nhưng sẽ báo lỗi `#REF!` nếu có dữ liệu chắn ngang ở các ô đích bên phải.

### Câu 2: Chức năng của bộ ba hàm LEFT, RIGHT và MID
**Câu hỏi:** Hãy trình bày cú pháp và chức năng của ba hàm `LEFT`, `RIGHT` và `MID` trong trích xuất dữ liệu văn bản trên Google Sheets.
**Câu trả lời:** Ba hàm trích xuất ký tự theo vị trí gồm: `=LEFT(string, num_chars)` lấy một số lượng ký tự xác định tính từ đầu bên trái của chuỗi; `=RIGHT(string, num_chars)` lấy một số lượng ký tự xác định tính từ cuối bên phải của chuỗi; và `=MID(string, start_at, length)` trích xuất một đoạn ký tự có độ dài xác định bắt đầu từ vị trí `start_at` nằm ở giữa chuỗi.

### Câu 3: So sánh toán tử &, hàm CONCATENATE và hàm TEXTJOIN
**Câu hỏi:** Nêu chức năng chung của toán tử `&`, hàm `CONCATENATE`, hàm `TEXTJOIN` và cho biết ưu điểm nổi bật nhất của hàm `TEXTJOIN`.
**Câu trả lời:** Cả toán tử `&`, hàm `CONCATENATE` và hàm `TEXTJOIN` đều dùng để nối dữ liệu từ nhiều ô hoặc chuỗi văn bản thành một chuỗi duy nhất. Ưu điểm nổi bật nhất của hàm `=TEXTJOIN(delimiter, ignore_empty, range)` là cho phép chỉ định một lần duy nhất ký tự phân cách cho cả vùng dữ liệu và tự động bỏ qua các ô trống khi đặt tham số `ignore_empty` là `TRUE`, tránh tạo ra các dấu phân cách thừa.

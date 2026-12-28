# Câu hỏi tự luận: Các thành phần trong tổ chức dữ liệu

## Danh sách câu hỏi tự luận

### Câu 1: Các thành phần cơ bản của bảng dữ liệu
**Câu hỏi:** Hãy nêu và giải thích ngắn gọn ba thành phần cơ bản của một bảng dữ liệu chuẩn trong Google Sheets gồm Header, Field và Record.
**Câu trả lời:** Ba thành phần cơ bản của bảng dữ liệu chuẩn gồm: (1) Header (Dòng tiêu đề): là dòng đầu tiên duy nhất của bảng chứa tên gọi ngắn gọn, không trùng lặp của từng cột; (2) Field (Trường thông tin / Cột): là mỗi cột dọc đại diện cho một thuộc tính duy nhất của đối tượng và chứa cùng một kiểu dữ liệu; (3) Record (Bản ghi / Hàng): là mỗi hàng ngang bên dưới dòng tiêu đề đại diện cho một đối tượng hoặc một sự kiện giao dịch đơn lẻ.

### Câu 2: Bốn kiểu dữ liệu cơ bản và định dạng hiển thị số trong Google Sheets
**Câu hỏi:** Hãy kể tên bốn kiểu dữ liệu cơ bản trong Google Sheets, phân biệt chúng với định dạng hiển thị Tiền tệ (Currency)/Phần trăm (Percent) và nêu cách căn lề mặc định của từng kiểu.
**Câu trả lời:** Bốn kiểu dữ liệu cốt lõi trong Google Sheets gồm: Văn bản (Text), Số (Number), Ngày/Giờ (Date/Time) và Luận lý (Boolean). Tiền tệ (Currency) và Phần trăm (Percent) thực chất chỉ là định dạng hiển thị bên ngoài của kiểu Số (Number), bản chất lưu trữ vẫn là số thuần để tính toán. Về căn lề mặc định khi chưa chỉnh thủ công: kiểu Văn bản tự động căn trái; kiểu Số và Ngày/Giờ tự động căn phải; kiểu Luận lý (TRUE/FALSE) tự động căn giữa.

### Câu 3: Nguyên tắc tổ chức bảng tính sạch phục vụ phân tích
**Câu hỏi:** Hãy trình bày bốn nguyên tắc thực hành tổ chức bảng tính sạch (theo Broman & Woo, 2018) và chỉ ra điểm khác biệt với ba nguyên tắc nền tảng của Tidy Data (Wickham, 2014).
**Câu trả lời:** Bốn nguyên tắc tổ chức bảng tính sạch theo Broman & Woo (2018) gồm: (1) Chỉ sử dụng duy nhất 1 dòng tiêu đề (Header) ở đầu bảng; (2) Không gộp ô (Merged Cells) ở tiêu đề hay trong thân bảng; (3) Không chèn dòng trống ngăn cách hoặc dòng tổng phụ (Subtotal/Total) xen vào giữa bảng dữ liệu; (4) Mỗi cột chỉ lưu một kiểu dữ liệu thống nhất và tách biệt giá trị số với đơn vị hiển thị. Trong khi đó, Tidy Data của Wickham (2014) xác lập ba nguyên tắc nền tảng ở mức cấu trúc dữ liệu: mỗi biến là một cột, mỗi quan sát là một dòng và mỗi loại đơn vị quan sát là một bảng.

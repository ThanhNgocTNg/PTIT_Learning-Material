# Câu hỏi tự luận: Xử lý các lỗi dữ liệu cơ bản

## Danh sách câu hỏi tự luận

### Câu 1: Sử dụng Filter views và lưu ý khi sắp xếp dữ liệu
**Câu hỏi:** Tính năng Filter views trên Google Sheets khác với Filter thông thường ở điểm nào và nguyên tắc an toàn quan trọng nhất khi sử dụng tính năng sắp xếp (Sort range) là gì?
**Câu trả lời:** Filter views cho phép từng người dùng tạo bộ lọc riêng để xem và kiểm tra dữ liệu mà không làm thay đổi giao diện hiển thị của những đồng nghiệp khác đang cùng mở tệp Google Sheets. Nguyên tắc an toàn quan trọng nhất khi dùng Sort range là luôn chọn toàn bộ vùng bảng dữ liệu và tích chọn ô "Data has header row", tuyệt đối không sắp xếp riêng lẻ một cột đơn vì sẽ làm lệch thông tin giữa các hàng.

### Câu 2: Lưu ý khi dùng Find and Replace và Remove Duplicates
**Câu hỏi:** Nêu lưu ý quan trọng khi sử dụng công cụ Find and Replace để thay thế tên viết tắt và khi chọn cột khóa trong công cụ Remove Duplicates.
**Câu trả lời:** Khi dùng Find and Replace để thay tên viết tắt (như "HN" thành "Hà Nội"), cần giới hạn phạm vi ở đúng cột cần sửa (Specific range) và bật tùy chọn khớp toàn bộ nội dung ô (Match entire cell contents) để tránh thay nhầm các ký tự nằm bên trong mã đơn hàng. Khi dùng Remove Duplicates, cần xác định đúng cột khóa định danh (ví dụ dùng khóa ghép Mã đơn + Mã sản phẩm nếu một hóa đơn có nhiều dòng sản phẩm) để không xóa nhầm bản ghi hợp lệ.

### Câu 3: Phân biệt Conditional Formatting và Data Validation
**Câu hỏi:** Hãy phân biệt vai trò của Conditional Formatting (Định dạng có điều kiện) và Data Validation (Xác thực dữ liệu) trong việc kiểm soát chất lượng dữ liệu trên Google Sheets.
**Câu trả lời:** Conditional Formatting có vai trò phát hiện và cảnh báo trực quan bằng cách tự động tô màu các ô dữ liệu thỏa mãn điều kiện lỗi (như số lượng âm, ô trùng lặp hoặc ô bị bỏ trống). Trong khi đó, Data Validation có vai trò phòng ngừa lỗi ngay từ đầu nguồn nhập liệu bằng cách thiết lập quy tắc ràng buộc (như danh sách chọn thả xuống Dropdown hoặc chỉ cho phép nhập số dương) và từ chối các giá trị nhập sai quy chuẩn.

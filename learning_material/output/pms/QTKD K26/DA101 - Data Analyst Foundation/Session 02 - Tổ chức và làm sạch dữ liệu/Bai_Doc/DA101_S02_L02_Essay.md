# Câu hỏi tự luận: Các lỗi thường gặp trong tổ chức dữ liệu

## Danh sách câu hỏi tự luận

### Câu 1: Bốn nhóm lỗi dữ liệu phổ biến trong bảng tính
**Câu hỏi:** Hãy liệt kê bốn nhóm lỗi dữ liệu phổ biến nhất trong tổ chức dữ liệu kinh doanh và nêu một ví dụ minh họa cho mỗi nhóm.
**Câu trả lời:** Bốn nhóm lỗi dữ liệu phổ biến gồm: (1) Dữ liệu thiếu và trùng lặp (Missing & Duplicates), ví dụ ô tỉnh thành bị bỏ trống hoặc một mã đơn hàng xuất hiện hai lần; (2) Dữ liệu sai kiểu và sai định dạng (Wrong Type/Format), ví dụ cột tiền tệ chứa chữ "VNĐ" bị lưu dưới dạng văn bản hoặc ngày tháng bị xung đột định dạng vùng; (3) Dữ liệu không nhất quán (Inconsistent), ví dụ cùng một thành phố nhưng ghi thành "HCM", "TP.HCM" và "Hồ Chí Minh"; (4) Dữ liệu không hợp lệ và ngoại lai (Invalid & Outliers), ví dụ số lượng đặt hàng ghi giá trị âm hoặc đơn giá bị gõ thừa chữ số 0.

### Câu 2: Phân biệt ngoại lai hợp lệ và dữ liệu không hợp lệ
**Câu hỏi:** Hãy phân biệt giữa giá trị ngoại lai hợp lệ (Valid Outlier) và dữ liệu không hợp lệ (Invalid Data) trong phân tích dữ liệu kinh doanh.
**Câu trả lời:** Giá trị ngoại lai hợp lệ là những con số chênh lệch rất lớn so với mặt bằng chung nhưng phản ánh sự kiện kinh doanh có thật (ví dụ đơn hàng doanh nghiệp mua 120 sản phẩm đồng phục), cần tách nhóm phân tích chứ không tự ý xóa bỏ. Ngược lại, dữ liệu không hợp lệ là các giá trị vi phạm quy tắc logic hoặc do lỗi nhập liệu (ví dụ số lượng sản phẩm bằng -2 hoặc ngày giao trước ngày đặt), cần được đối chiếu chứng từ gốc để chỉnh sửa hoặc loại bỏ.

### Câu 3: Nhận diện lỗi hiển thị và công cụ trực quan phát hiện lỗi trên Google Sheets
**Câu hỏi:** Trình bày nguyên nhân xuất hiện lỗi hiển thị `###`, cảnh báo tam giác đỏ `Invalid` và cách dùng quy tắc căn lề mặc định kết hợp thanh trạng thái (Status Bar) để phát hiện con số bị lưu nhầm dạng văn bản trên Google Sheets.
**Câu trả lời:** Trên Google Sheets, lỗi hiển thị `###` xuất hiện chủ yếu do độ rộng cột quá hẹp không đủ hiển thị con số hoặc ngày tháng (xử lý bằng cách nhấp đúp vào đường phân cách cột để tự động mở rộng) hoặc do ngày tháng bị âm. Cảnh báo tam giác đỏ `Invalid` ở góc ô xuất hiện khi dữ liệu nhập vào vi phạm quy tắc Xác thực dữ liệu (Data Validation) đã cài đặt trước đó. Để phát hiện số bị lưu nhầm dạng văn bản: quan sát quy tắc căn lề mặc định (số tự động căn phải, văn bản tự động căn trái; nếu cột số có ô căn trái là bị lưu nhầm dạng Text), đồng thời dùng chuột bôi đen cột để kiểm tra thanh trạng thái (Status Bar) ở góc dưới bên phải màn hình (nếu dính ô Text thì chỉ số `Sum` sẽ biến mất hoặc chỉ hiển thị mỗi `Count`).

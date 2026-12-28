# Lesson 1: Thiết kế Data Ingestion Workflow và tích hợp dữ liệu đa nguồn.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày đặc điểm kỹ thuật và những rủi ro dữ liệu thường gặp của 3 nhóm nguồn dữ liệu doanh nghiệp phổ biến trong quy trình tiếp nhận dữ liệu (Data Ingestion).

**Câu trả lời:**
Ba nhóm nguồn dữ liệu doanh nghiệp phổ biến bao gồm:
1. Tệp dữ liệu phẳng (Flat Files - CSV, Excel, Parquet): Dữ liệu lưu trữ dưới dạng các tệp độc lập trên máy trạm hoặc lưu trữ đám mây. Rủi ro thường gặp đối với CSV và Excel là lỗi bảng mã ký tự tiếng Việt, tên cột bị người dùng chỉnh sửa tùy tiện giữa các kỳ báo cáo, sai lệch định dạng ngày tháng hoặc lẫn dòng tổng cộng vào giữa các dòng dữ liệu chi tiết. Định dạng Parquet khắc phục tốt hơn nhờ lưu trữ theo cột kèm lược đồ kiểu dữ liệu cố định.
2. Cơ sở dữ liệu quan hệ (Relational Databases - SQL như PostgreSQL, MySQL, Oracle, SQL Server): Dữ liệu được quản lý tập trung trong các bảng chuẩn hóa có khóa chính và khóa ngoại. Rủi ro thường gặp khi trích xuất là dữ liệu bị phân tách qua nhiều bảng khác nhau và sự chênh lệch múi giờ lưu trữ hệ thống (ví dụ lưu theo giờ chuẩn UTC thay vì múi giờ kinh doanh địa phương UTC+7).
3. Giao diện lập trình ứng dụng và luồng sự kiện (REST APIs / Webhooks): Dữ liệu truyền tải trực tuyến từ các hệ thống đối tác bên ngoài dưới định dạng JSON phân cấp nhiều tầng. Rủi ro thường gặp là cấu trúc lồng nhau phức tạp không thể tính toán trực tiếp dưới dạng bảng phẳng, giới hạn số lượt gọi truy vấn trong một khoảng thời gian và hiện tượng khuyết trường dữ liệu khi giá trị trả về bị rỗng.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu chi tiết 4 bước trong quy trình hợp nhất dữ liệu đa nguồn (Data Ingestion & Consolidation Workflow) và giải thích vai trò của bước chuẩn hóa khóa liên kết.

**Câu trả lời:**
Quy trình 4 bước hợp nhất dữ liệu đa nguồn bao gồm:
1. Bước 1 - Thu thập và kiểm tra sơ bộ (Extract / Ingest & Pre-flight Check): Kết nối tới các nguồn dữ liệu, kiểm tra sự tồn tại và dung lượng tệp, xác nhận bảng mã ký tự và ghi nhận tổng số dòng ban đầu của từng nguồn.
2. Bước 2 - Ánh xạ cấu trúc và chuẩn hóa khóa liên kết (Schema Mapping & Key Normalization): Đồng nhất tên các trường dữ liệu tương đương từ các nguồn khác nhau về từ điển dữ liệu chung và làm sạch định dạng của các cột dùng làm khóa kết nối.
3. Bước 3 - Kết nối bảng dữ liệu (Data Joining): Thực hiện ghép nối các bảng dữ liệu theo quan hệ nghiệp vụ thông qua các phép nối Inner Join, Left Join hoặc Full Outer Join.
4. Bước 4 - Đối soát tính toàn vẹn sau tích hợp (Post-join Integrity Reconciliation): Kiểm tra chéo số lượng dòng, tổng giá trị tiền tệ và tỷ lệ khóa không khớp sau khi nối để đảm bảo không xảy ra sai lệch.
Vai trò của bước chuẩn hóa khóa liên kết: Trong thực tế, cùng một mã đối tác hoặc mã đơn hàng ở các hệ thống khác nhau thường bị dư khoảng trắng, khác biệt chữ hoa chữ thường, mất số 0 ở đầu hoặc gắn thêm tiền tố ký hiệu. Nếu không chuẩn hóa khóa liên kết trước khi thực hiện phép nối, máy tính sẽ coi đó là các giá trị khác nhau, dẫn đến việc bỏ sót hàng loạt bản ghi hợp lệ.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Giải thích bản chất của hiện tượng nhân bản bản ghi (Fan-out Trap) khi kết nối bảng dữ liệu một-nhiều và trình bày quy tắc kỹ thuật để phòng chống lỗi này.

**Câu trả lời:**
Bản chất của hiện tượng nhân bản bản ghi (Fan-out Trap): Xảy ra khi thực hiện phép kết nối trực tiếp giữa một bảng chính có độ chi tiết 1 dòng trên mỗi khóa định danh (ví dụ bảng Đơn hàng với mỗi mã đơn hàng là một dòng duy nhất) và một bảng phụ có quan hệ một-nhiều (ví dụ bảng Lịch sử giao hàng hoặc bảng Thanh toán nhiều đợt, trong đó một mã đơn hàng xuất hiện trên nhiều dòng). Khi nối trực tiếp hai bảng này theo mã đơn hàng, mỗi dòng ở bảng chính sẽ bị nhân bản theo số dòng tương ứng ở bảng phụ. Hệ quả là khi tính tổng doanh thu hoặc phí vận chuyển trên bảng sau khi nối, các giá trị tiền tệ của bảng chính bị cộng lặp lại nhiều lần, làm sai lệch hoàn toàn báo cáo tài chính.
Quy tắc kỹ thuật phòng chống:
1. Kiểm tra tính duy nhất của khóa kết nối (Key Uniqueness Check) trên cả hai bảng trước khi thực hiện phép nối.
2. Thực hiện gom nhóm và tổng hợp trước (Pre-aggregation / Group By) đối với bảng phụ có quan hệ nhiều-một để đưa bảng phụ về đúng cấp độ chi tiết 1 dòng trên mỗi khóa định danh, sau đó mới thực hiện phép nối 1-1 với bảng chính.
3. Đối chiếu bất biến tổng số dòng (Row Count Invariant) và bất biến tổng giá trị tiền tệ (Control Total Invariant) của bảng chính trước và sau khi nối bảng.

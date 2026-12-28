# Lesson 2: Kết hợp MCP, Tools và Skills trong quy trình phân tích dữ liệu.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích vai trò và sự phối hợp giữa 3 lớp kỹ thuật MCP Connectors, Deterministic Tools và Analytics Skills trong hệ thống AI Agent phân tích dữ liệu.

**Câu trả lời:**
Trong hệ thống AI Agent phân tích dữ liệu, ba lớp kỹ thuật được phân tách trách nhiệm rõ ràng và phối hợp chặt chẽ như sau:
1. Lớp MCP Connectors (Cổng kết nối dữ liệu chuẩn hóa): Đóng vai trò giao tiếp an toàn theo chế độ chỉ đọc (Read-only) với các nguồn dữ liệu và hệ thống phần mềm bên ngoài như cơ sở dữ liệu SQL, kho lưu trữ đám mây hoặc cổng API của doanh nghiệp. Lớp này giúp AI Agent tra cứu danh mục bảng, kiểm tra cấu trúc cột và trích xuất dữ liệu nguồn.
2. Lớp Deterministic Tools (Công cụ tính toán xác định): Bao gồm các kịch bản xử lý dữ liệu chạy độc lập bên ngoài bộ nhớ hội thoại của mô hình ngôn ngữ. Lớp này đảm nhận toàn bộ các phép lọc dữ liệu lớn, chuẩn hóa khóa liên kết, kết nối bảng đa nguồn và tính toán các chỉ số thống kê, đảm bảo kết quả số học luôn chính xác 100%.
3. Lớp Analytics Skills (Gói kỹ năng phân tích nghiệp vụ): Định nghĩa quy trình nghiệp vụ chuẩn mực, công thức tính toán KPI, quy tắc ánh xạ bảng và các tiêu chí kiểm tra chất lượng dữ liệu. Lớp này đóng vai trò kim chỉ nam hướng dẫn AI Agent biết phải gọi MCP Connector nào, kích hoạt Deterministic Tool nào theo thứ tự ra sao và diễn giải kết quả số liệu thành nhận định quản trị như thế nào.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Chiến lược chống quá tải bộ nhớ thông tin (Context Offloading Strategy) là gì và tại sao không được phép nạp trực tiếp hàng chục nghìn dòng dữ liệu thô vào cửa sổ hội thoại của AI Agent?

**Câu trả lời:**
Chiến lược chống quá tải bộ nhớ thông tin (Context Offloading Strategy) là phương pháp thiết kế quy trình trong đó AI Agent tách biệt luồng điều khiển khỏi luồng dữ liệu thô: mô hình ngôn ngữ chỉ đọc cấu trúc bảng (Schema), mẫu dữ liệu đại diện (từ 5 đến 10 dòng) và các bảng kết quả tổng hợp cô đọng, còn toàn bộ việc xử lý tập dữ liệu chi tiết được giao cho các công cụ tính toán thực hiện và lưu trữ qua các tệp trung gian trên ổ đĩa.
Không được nạp trực tiếp hàng chục nghìn dòng dữ liệu thô vào cửa sổ hội thoại của AI Agent vì 3 lý do cốt lõi:
1. Gây tràn giới hạn cửa sổ ngữ cảnh, làm hệ thống bị ngắt lỗi hoặc tự động cắt cụt mất các dòng dữ liệu quan trọng mà người dùng không hề hay biết.
2. Làm suy giảm nghiêm trọng khả năng chú ý và suy luận của mô hình ngôn ngữ đối với các thông tin nằm ở phần giữa của văn bản dài, dẫn đến việc bỏ sót điều kiện nghiệp vụ và tính toán sai lệch.
3. Làm tăng vọt thời gian phản hồi và lãng phí chi phí vận hành mô hình ngôn ngữ cho những tác vụ đọc dòng dữ liệu lặp đi lặp lại mà công cụ tính toán có thể xử lý trong chưa đầy một giây.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 4 thành phần bắt buộc trong Quy chuẩn bàn giao dữ liệu (Data Handover Specification) giữa các công cụ và kỹ năng trong một quy trình phân tích dữ liệu đa bước.

**Câu trả lời:**
Khi một công cụ hoặc kỹ năng hoàn tất một bước xử lý dữ liệu và bàn giao cho bước kế tiếp trong quy trình Agentic Workflow, gói thông tin bàn giao bắt buộc phải có đủ 4 thành phần:
1. Đường dẫn tài nguyên đầu ra (Output Artifact Path): Địa chỉ lưu trữ chính xác của tệp dữ liệu sạch hoặc bảng tổng hợp vừa được công cụ xuất ra trên không gian làm việc để bước tiếp theo đọc trực tiếp.
2. Thống kê quy mô bản ghi (Row and Column Metrics): Báo cáo số lượng dòng đầu vào, số lượng dòng hợp lệ đầu ra, số lượng dòng bị tách vào danh sách cách ly lỗi và danh sách các cột hiện có.
3. Chỉ số đối soát bảo toàn (Control Totals): Giá trị tổng cộng của các trường số lượng hoặc tiền tệ trọng yếu trước và sau khi xử lý nhằm giúp bước kế tiếp kiểm tra tính toàn vẹn dữ liệu.
4. Trạng thái cổng kiểm định (Validation Status): Cờ xác nhận trạng thái đạt chuẩn (PASS) hoặc vi phạm quy tắc (FAIL) kèm thông tin cảnh báo chi tiết để AI Agent quyết định tiếp tục chạy bước sau hay dừng lại xử lý lỗi.

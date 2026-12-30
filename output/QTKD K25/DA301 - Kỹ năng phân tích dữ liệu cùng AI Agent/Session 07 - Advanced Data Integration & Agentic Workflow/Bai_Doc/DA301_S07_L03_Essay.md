# Lesson 3: Xây dựng cơ chế kiểm soát, xử lý lỗi và tự động hóa Data Pipeline.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Định nghĩa tính chất Chạy lại an toàn (Idempotency) trong thiết kế Data Pipeline và trình bày 3 phương pháp kỹ thuật giúp ngăn chặn hiện tượng nhân đôi bản ghi khi chạy lại quy trình.

**Câu trả lời:**
Định nghĩa tính chất Chạy lại an toàn (Idempotency): Là đặc tính kỹ thuật đảm bảo rằng khi một quy trình tích hợp dữ liệu được thực thi lặp lại nhiều lần trên cùng một lô dữ liệu đầu vào thì trạng thái dữ liệu tại bảng đích vẫn hoàn toàn giống hệt như khi chỉ thực thi đúng một lần duy nhất, không làm sinh thêm bản ghi trùng lặp và không làm cộng dồn sai lệch các chỉ số tài chính.
Ba phương pháp kỹ thuật đảm bảo tính chạy lại an toàn bao gồm:
1. Phương pháp Ghi đè theo phân vùng kỳ dữ liệu (Overwrite by Partition / Batch Window): Trước khi nạp kết quả xử lý của một kỳ hoặc một lô dữ liệu cụ thể, hệ thống tự động làm sạch phân vùng của đúng kỳ đó tại bảng đích rồi mới ghi toàn bộ kết quả mới hoàn chỉnh vào.
2. Phương pháp Cập nhật hoặc Chèn mới theo khóa chính (Upsert / Merge on Primary Key): Đối chiếu từng bản ghi theo mã định danh duy nhất (như mã đơn hàng hoặc mã giao dịch). Nếu mã định danh đã tồn tại trong bảng đích thì hệ thống chỉ cập nhật lại giá trị mới nhất; nếu chưa tồn tại thì mới chèn thành bản ghi mới.
3. Phương pháp Khử trùng lặp và Kiểm tra mã băm lô dữ liệu (Batch Hash Deduplication): Tự động lọc bỏ các dòng trùng lặp khóa chính trong tập dữ liệu hợp nhất và đối chiếu mã kiểm tra của tệp nguồn để tránh nạp lặp lại cùng một lô dữ liệu đã xử lý thành công.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày chi tiết Cơ chế xử lý lỗi 3 tầng (3-Tier Error Handling) trong vận hành Data Pipeline tự động bằng AI Agent.

**Câu trả lời:**
Cơ chế xử lý lỗi 3 tầng phân loại sự cố theo mức độ ảnh hưởng và áp dụng phản ứng tương ứng như sau:
1. Tầng 1 - Lỗi kết nối tạm thời (Transient Network / Timeout Error): Xảy ra khi đường truyền mạng hoặc cổng truy vấn cơ sở dữ liệu/API bị gián đoạn ngắn hạn. AI Agent áp dụng cơ chế tự động thử lại theo chu kỳ thời gian tăng dần (Retry with Exponential Backoff, tối đa 3 lần) để hệ thống tự phục hồi mà không làm dừng quy trình.
2. Tầng 2 - Lỗi dữ liệu vi phạm quy tắc ở một số bản ghi (Record-level Data Error): Xảy ra khi một tỷ lệ nhỏ bản ghi vi phạm điều kiện nghiệp vụ (như thiếu thông tin bắt buộc, giá trị âm vô lý). AI Agent tách riêng các bản ghi lỗi này đưa vào danh sách cách ly (Quarantine Log) kèm lý do lỗi cụ thể để kiểm tra sau, đồng thời tiếp tục xử lý phần dữ liệu hợp lệ còn lại để không làm chậm trễ báo cáo chung.
3. Tầng 3 - Lỗi cấu trúc nghiêm trọng (Schema Drift / Critical Failure): Xảy ra khi tệp dữ liệu nguồn bị mất cột bắt buộc, đổi cấu trúc lược đồ hoặc tỷ lệ bản ghi lỗi vượt ngưỡng an toàn cho phép. AI Agent lập tức kích hoạt cầu chì tự ngắt (Circuit Breaker) tại chốt kiểm tra để dừng đường ống, bảo toàn dữ liệu sạch của kỳ trước tại bảng đích và gửi cảnh báo khẩn cấp cho con người kiểm duyệt (Human-in-the-loop Alert).

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu vai trò của 3 chốt kiểm tra chất lượng dữ liệu (Data Validation Checkpoints) và hệ thống Nhật ký vận hành (Structured Logging) trong một Data Pipeline tự động.

**Câu trả lời:**
Ba chốt kiểm tra chất lượng dữ liệu đóng vai trò như các cổng kiểm soát an toàn tại từng giai đoạn của đường ống:
1. Chốt kiểm tra đầu vào (Pre-ingestion Checkpoint): Kiểm tra sự tồn tại của tệp, sự đầy đủ của các cột bắt buộc theo lược đồ chuẩn và kiểu dữ liệu ngay trước khi bắt đầu xử lý.
2. Chốt kiểm tra sau chuyển đổi (Post-transformation Checkpoint): Kiểm tra miền giá trị hợp lệ sau khi làm sạch, chuẩn hóa khóa và giám sát tỷ lệ phần trăm bản ghi bị đưa vào danh sách cách ly.
3. Chốt kiểm tra trước xuất bản (Pre-publish Checkpoint): Đối soát tổng kiểm tra (Control Totals) và số lượng dòng sau khi nối bảng để xác nhận tính toàn vẹn trước khi ghi dữ liệu vào bảng báo cáo chính thức.
Vai trò của Nhật ký vận hành có cấu trúc (Structured Logging): Ghi lại đầy đủ dấu vết của từng lần thực thi (mã phiên chạy, thời gian, số dòng đầu vào, số dòng hợp lệ, số dòng cách ly, các lần thử lại kết nối và kết quả tại từng chốt kiểm tra), giúp doanh nghiệp dễ dàng kiểm toán độ tin cậy của số liệu và khoanh vùng chính xác nguyên nhân khi có sự cố phát sinh.

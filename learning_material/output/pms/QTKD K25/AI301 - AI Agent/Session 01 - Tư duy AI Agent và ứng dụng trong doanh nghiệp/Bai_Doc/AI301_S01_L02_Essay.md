# Lesson 2: Tư duy phân tích và phân rã bài toán doanh nghiệp (Business Problem & Task Decomposition).

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 5 thành tố cốt lõi trong khung định hình bài toán kinh doanh (GIC-IO Framework) khi thiết kế AI Agent.

**Câu trả lời:**
Năm thành tố cốt lõi trong khung GIC-IO bao gồm:
1. Mục tiêu (Goal): Kết quả định lượng cụ thể, có thể đo lường được mà Agent bắt buộc phải đạt được sau khi kết thúc chu trình thực thi.
2. Đầu vào (Inputs): Toàn bộ nguồn dữ liệu đầu vào mà Agent được tiếp nhận để xử lý (bảng tính Excel, tệp JSON, văn bản email, cơ sở dữ liệu quan hệ).
3. Ràng buộc (Constraints): Các giới hạn nghiệp vụ, ngân sách chiết khấu, quy định pháp lý hoặc tiêu chuẩn bảo mật mà Agent không được phép phép vượt qua.
4. Đầu ra (Outputs): Hình thức và cấu trúc của sản phẩm bàn giao cuối cùng (báo cáo Markdown, bản ghi CRM, thông báo cho khách hàng).
5. Ngữ cảnh (Context): Bối cảnh hoạt động, ngành nghề kinh doanh, đối tượng người dùng tương tác và vai trò nghiệp vụ được giao cho Agent.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** So sánh ưu điểm và nhược điểm giữa cách tiếp cận viết một câu lệnh tổng thể duy nhất (Monolithic Prompting) và phương pháp phân rã nhiệm vụ đa tầng (Task Decomposition).

**Câu trả lời:**
Cách tiếp cận Gộp tất cả yêu cầu vào một câu lệnh lớn (Monolithic Prompting) có ưu điểm là triển khai nhanh chóng, cấu hình đơn giản nhưng có nhược điểm chí mạng là độ chính xác rất thấp, mô hình dễ bị quá tải ngữ cảnh dẫn đến ảo giác, không thể kiểm soát các trường hợp ngoại lệ và cực kỳ khó gỡ lỗi khi có sai sót phát sinh. Ngược lại, phương pháp Phân rã nhiệm vụ đa tầng (Task Decomposition) chia nhỏ bài toán thành các bước con tuần tự hoặc phân cấp. Phương pháp này có ưu điểm vượt trội về độ chính xác, giảm thiểu ảo giác, dễ dàng kiểm thử và gỡ lỗi từng bước, đồng thời cho phép tái sử dụng các module kỹ năng độc lập. Nhược điểm duy nhất là đòi hỏi chuyên viên thiết kế phải có tư duy phân tích nghiệp vụ sâu sắc và mất thời gian thiết kế kiến trúc luồng dữ liệu ban đầu.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 3 mô hình phân rã nhiệm vụ phổ biến (Chuỗi tuần tự, Cây phân cấp, Điều kiện nhánh) và nêu một ví dụ nghiệp vụ tương ứng cho từng mô hình.

**Câu trả lời:**
Ba mô hình phân rã nhiệm vụ phổ biến bao gồm:
1. Phân rã Chuỗi tuần tự (Linear Sequential Pipeline): Chia quy trình thành các bước nối tiếp nhau theo thứ tự thời gian, đầu ra của bước trước làm đầu vào của bước kế tiếp. Ví dụ: Quy trình phân tích dữ liệu bán hàng gồm các bước: Thu thập dữ liệu -> Làm sạch -> Tính toán KPI -> Sinh báo cáo.
2. Phân rã Cây phân cấp (Hierarchical Tree Decomposition): Chia một bài toán phức tạp thành các nhánh chuyên trách độc lập thực thi song song rồi tổng hợp lại. Ví dụ: Nghiên cứu thị trường chia thành nhánh phân tích khách hàng, nhánh quét đối thủ và nhánh xu hướng công nghệ, sau đó tổng hợp thành báo cáo chiến lược.
3. Phân rã Điều kiện nhánh (Conditional Branching): Điều hướng luồng công việc dựa trên việc đánh giá các điều kiện logic nghiệp vụ cụ thể. Ví dụ: Phân loại khách hàng tiềm năng, nếu điểm đánh giá trên 80 thì kích hoạt kịch bản liên hệ khẩn cấp của nhân viên bán hàng, nếu dưới 80 thì đưa vào chu trình gửi email tiếp thị nuôi dưỡng định kỳ.

# Lesson 1: Quy trình xây dựng Agent và thiết kế Agent Blueprint (Goal – Input – Workflow – Output).

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 4 giai đoạn chuẩn mực trong quy trình phát triển một hệ thống AI Agent cấp doanh nghiệp.

**Câu trả lời:**
Bốn giai đoạn chuẩn mực trong quy trình phát triển AI Agent bao gồm:
1. Khảo sát Nghiệp vụ & Xác định Phạm vi (Scope & Requirements): Làm việc chặt chẽ với các chuyên gia nghiệp vụ để xác định rõ bài toán kinh doanh, ranh giới nhiệm vụ của AI Agent và các tiêu chí đo lường hiệu quả định lượng (KPIs).
2. Thiết kế Bản kiến trúc Agent Blueprint: Xây dựng bản đặc tả kỹ thuật chi tiết theo khung GIWO (Goal, Input, Workflow, Output), quy định rõ các nguồn dữ liệu, luồng công việc logic và các hàng rào an toàn bắt buộc.
3. Phát triển & Đóng gói Agent Skills: Lập trình và cấu hình các bộ kỹ năng chuyên biệt (SKILL.md, tài liệu hướng dẫn, các script tự động hóa), tích hợp công cụ thông qua các giao thức kết nối và chạy trên môi trường chuyên dụng như Google Antigravity.
4. Kiểm thử Đánh giá & Giám sát Vận hành: Kiểm thử đối chuẩn với các bộ dữ liệu thực tế, kiểm tra khả năng xử lý lỗi ngoại lệ và thiết lập cơ chế phê duyệt của con người (Human-in-the-loop) trước khi đưa vào vận hành thực tế.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích 4 thành tố cốt lõi trong khung thiết kế Agent Blueprint (GIWO Framework) và nêu ý nghĩa của từng thành tố đối với độ ổn định của Agent.

**Câu trả lời:**
Bốn thành tố cốt lõi trong khung GIWO bao gồm:
1. Mục tiêu (Goal): Định nghĩa kết quả cuối cùng mà Agent phải đạt được theo tiêu chuẩn SMART. Thành tố này giúp Agent luôn duy trì định hướng hành động nhất quán và không bị lạc đề trong suốt quá trình suy luận.
2. Đầu vào (Input): Quy định cụ thể các loại dữ liệu, định dạng file, các trường thông tin bắt buộc và tài liệu nghiệp vụ tham chiếu. Nhờ đó, Agent không xử lý thiếu dữ liệu và tránh được việc nhầm lẫn ngữ cảnh.
3. Quy trình (Workflow): Mô tả chuỗi các bước thực thi logic tuần tự, các điều kiện rẽ nhánh nghiệp vụ, công cụ cần kích hoạt và cách thức ứng phó khi gặp lỗi. Quy trình rõ ràng giúp loại bỏ hành vi suy luận ngẫu hứng của mô hình ngôn ngữ lớn.
4. Đầu ra (Output): Đặc tả chính xác định dạng sản phẩm bàn giao (JSON Schema, Markdown), phong cách ngôn từ và các hàng rào an toàn (Guardrails). Thành tố này đảm bảo dữ liệu đầu ra có thể tích hợp liền mạch vào các hệ thống phần mềm khác của doanh nghiệp.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Tại sao việc thiết lập Hàng rào an toàn (Guardrails) trong Bản thiết kế Agent Blueprint lại là yêu cầu bắt buộc đối với các ứng dụng AI trong tài chính và bán hàng?

**Câu trả lời:**
Trong lĩnh vực tài chính và bán hàng, mọi thông tin về giá cả, lãi suất, chính sách chiết khấu và cam kết hợp đồng đều gắn liền với trách nhiệm pháp lý và uy tín thương hiệu của doanh nghiệp. Các mô hình ngôn ngữ lớn bản chất là mô hình xác suất, có xu hướng dễ tạo ra thông tin không có thật (ảo giác) hoặc đưa ra những lời hứa hẹn quá thẩm quyền khi bị người dùng dẫn dắt qua prompt. Việc thiết lập Hàng rào an toàn (Guardrails) trong Agent Blueprint là bắt buộc nhằm:
1. Ngăn chặn Agent cam kết các điều khoản vượt quá thẩm quyền chính thức (như tự ý duyệt giảm giá hoặc cam kết lãi suất cố định).
2. Phòng chống các cuộc tấn công bẻ khóa chỉ dẫn (Prompt Injection) từ phía người dùng xấu.
3. Đảm bảo toàn bộ câu trả lời tư vấn luôn tuân thủ đúng khung pháp lý hiện hành và chính sách nội bộ được ban giám đốc phê duyệt.

# Lesson 3: MCP, Tool Use và kết hợp Skills với công cụ, nguồn dữ liệu bên ngoài.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày cơ chế 4 nhịp của quá trình Gọi công cụ (Tool Use) khi AI Agent tiếp nhận và giải quyết một yêu cầu nghiệp vụ thực tế.

**Câu trả lời:**
Cơ chế 4 nhịp của quá trình Tool Use bao gồm:
1. Khai báo Schema Công cụ (Tool Schema Definition): Hệ thống cung cấp danh mục các công cụ cho Agent dưới dạng đặc tả JSON Schema, nêu rõ tên hàm, mô tả chức năng, các tham số đầu vào bắt buộc và kiểu dữ liệu trả về.
2. Quyết định Gọi Công cụ từ LLM (Tool Selection & Invocation): Khi nhận yêu cầu của người dùng, bộ não LLM nhận thức ngữ cảnh và xác định cần công cụ nào để lấy dữ liệu thực tế. Thay vì sinh văn bản dự đoán, LLM xuất ra một đoạn mã JSON chứa tên công cụ và giá trị cụ thể của các tham số.
3. Thực thi Hàm trong Môi trường Runtime (Runtime Execution): Môi trường máy chủ (như Google Antigravity) tiếp nhận yêu cầu JSON, trực tiếp gọi hàm phần mềm, truy vấn cơ sở dữ liệu hoặc gọi API thật ra bên ngoài và thu về kết quả trả về có cấu trúc.
4. Diễn giải Kết quả và Phản hồi (Result Interpretation): Môi trường chuyển ngược kết quả này vào cửa sổ ngữ cảnh của LLM. LLM đọc hiểu dữ liệu thực tế và tổng hợp thành câu trả lời văn phong tự nhiên hoàn chỉnh cho người dùng.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích bản chất của Giao thức Bối cảnh Mô hình (Model Context Protocol - MCP) và giải thích tại sao MCP lại được ví như chuẩn 'USB-C dành cho AI Agent'.

**Câu trả lời:**
Model Context Protocol (MCP) là một chuẩn giao thức truyền thông mở quy định cách thức kết nối an toàn, tiêu chuẩn hóa hai chiều giữa các ứng dụng trí tuệ nhân tạo (MCP Hosts) và các nguồn dữ liệu, công cụ phần mềm bên ngoài (MCP Servers).
MCP được ví như chuẩn 'USB-C dành cho AI Agent' vì:
- Tính chuẩn hóa toàn diện: Trước khi có USB-C, mỗi thiết bị điện tử dùng một loại dây sạc và cổng cắm khác nhau. Tương tự, trước khi có MCP, mỗi mô hình AI muốn kết nối với cơ sở dữ liệu phải viết một mã tích hợp riêng lẻ (Custom Code). MCP đóng vai trò là một cổng giao tiếp duy nhất chuẩn mực.
- Khả năng cắm và chạy (Plug & Play): Một MCP Server được viết một lần (ví dụ: Server kết nối cơ sở dữ liệu PostgreSQL) có thể cắm và chạy ngay lập tức trên mọi môi trường AI Agent hỗ trợ chuẩn MCP (như Google Antigravity, Claude) mà không cần lập trình viên phải sửa đổi mã nguồn của AI Agent.
- Độc lập kiến trúc: Giúp phân tách rành mạch giữa môi trường phát triển AI và hệ sinh thái dữ liệu doanh nghiệp, tăng tính linh hoạt và dễ dàng nâng cấp bảo trì.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân biệt sự khác nhau về bản chất và vai trò giữa Agent Skills và MCP Tools trong kiến trúc hệ thống AI Agent doanh nghiệp.

**Câu trả lời:**
Sự khác biệt bản chất và vai trò giữa Agent Skills và MCP Tools:
1. Về bản chất:
 - Agent Skills là các gói tri thức nghiệp vụ, quy trình thao tác chuẩn (SOP), tài liệu tra cứu tĩnh và kịch bản tư duy được đóng gói dạng thư mục có cấu trúc (`SKILL.md`, `instructions/`, `references/`, `scripts/`).
 - MCP Tools là các giao diện lập trình kỹ thuật (APIs/Functions) được cung cấp bởi các MCP Server độc lập bên ngoài nhằm thực thi các thao tác can thiệp hệ thống hoặc trích xuất dữ liệu thật.
2. Về vai trò và sự phối hợp:
 - Agent Skills đóng vai trò là "Bộ quy chuẩn nghiệp vụ" (The Brain & The SOP): Hướng dẫn cho Agent biết khi nào nên làm việc gì, thứ tự các bước phân tích ra sao, công thức tài chính nào cần áp dụng và tiêu chí kiểm chứng dữ liệu thế nào.
 - MCP Tools đóng vai trò là "Đôi bàn tay thực thi" (The Hands & Capability): Cung cấp phương tiện để Agent vươn tay ra môi trường bên ngoài để đọc dữ liệu từ máy chủ cơ sở dữ liệu thật hoặc ghi kết quả vào phần mềm CRM.
Skills là người định hướng quy trình, còn Tools là công cụ để hoàn thành quy trình đó.

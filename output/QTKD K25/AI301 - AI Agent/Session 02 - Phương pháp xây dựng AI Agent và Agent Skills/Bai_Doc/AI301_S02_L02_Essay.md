# Lesson 2: Cấu trúc Agent Skills: SKILL.md, Instructions, References, Scripts.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày cấu trúc 4 thành phần tiêu chuẩn của một Agent Skill chuẩn mực và nêu rõ nhiệm vụ chuyên biệt của từng thành phần.

**Câu trả lời:**
Bốn thành phần tiêu chuẩn của một Agent Skill chuẩn mực bao gồm:
1. `SKILL.md`: Tệp điều hướng trung tâm chứa phần khai báo YAML Frontmatter (tên kỹ năng, mô tả tóm tắt, từ khóa kích hoạt) và chỉ dẫn tổng quan giúp Agent nhận diện đúng thời điểm cần kích hoạt kỹ năng.
2. `instructions/` (hoặc Instructions section): Chứa tài liệu quy trình thao tác chuẩn (SOP), các bước thực hiện chi tiết, các điều kiện rẽ nhánh nghiệp vụ, tiêu chuẩn chất lượng và những hành vi nghiêm cấm AI Agent thực hiện.
3. `references/`: Thư mục lưu trữ các tài liệu tra cứu tĩnh chuyên sâu như bảng biểu giá niêm yết, thông số kỹ thuật sản phẩm, từ điển dữ liệu (Data Dictionary), chính sách pháp lý dưới dạng JSON, CSV hoặc Markdown.
4. `scripts/`: Chứa các tệp mã lệnh thực thi tự động (Python, Node.js, Shell script) giúp Agent thực hiện các phép tính số học phức tạp, kiểm tra logic chặt chẽ hoặc tương tác với API bên ngoài mà không lo bị lỗi ảo giác.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích tại sao việc đóng gói năng lực theo kiến trúc Modular Agent Skills lại vượt trội hơn hẳn so với cách tiếp cận gom tất cả tri thức vào một System Prompt duy nhất (Monolithic Prompt).

**Câu trả lời:**
Kiến trúc Modular Agent Skills vượt trội hơn cách tiếp cận Monolithic Prompt ở 4 điểm cốt lõi:
1. Tối ưu hóa chi phí và ngữ cảnh: Thay vì phải nạp hàng chục nghìn từ vào bộ nhớ mỗi lượt hỏi đáp gây lãng phí chi phí token, Agent chỉ nạp đúng kỹ năng được kích hoạt theo ngữ cảnh thực tế.
2. Loại bỏ hiện tượng lạc trôi ngữ cảnh (Context Drift): Khi prompt quá dài, mô hình dễ nhầm lẫn thông tin giữa các sản phẩm; cấu trúc kỹ năng độc lập giúp mô hình luôn tập trung vào đúng bài toán đang xử lý.
3. Độ chính xác số học tuyệt đối: Các phép tính toán tài chính phức tạp được giao cho Scripts lập trình thực thi chính xác, loại bỏ hoàn toàn rủi ro tính nhẩm sai số liệu của mô hình ngôn ngữ lớn.
4. Dễ dàng bảo trì và tái sử dụng: Doanh nghiệp có thể cập nhật bảng giá hoặc chính sách trong thư mục `references/` một cách độc lập mà không làm ảnh hưởng đến logic của các kỹ năng khác, đồng thời có thể chia sẻ kỹ năng dùng chung cho nhiều AI Agent khác nhau.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày vai trò của phần YAML Frontmatter trong tệp `SKILL.md` và giải thích tại sao trường `description` và `triggers` lại quyết định sự thành bại của cơ chế nạp động kỹ năng (Skill Discovery).

**Câu trả lời:**
YAML Frontmatter là khối siêu dữ liệu (Metadata) nằm ở đầu tệp `SKILL.md`, đóng vai trò như bản tóm tắt định danh để môi trường runtime (như Google Antigravity) và bộ não của Agent nhận biết năng lực của kỹ năng.
Trường `description` và `triggers` giữ vai trò quyết định vì:
1. `description` cung cấp bản tóm tắt ngắn gọn, súc tích về chức năng, phạm vi giải quyết vấn đề và các tác vụ cụ thể mà kỹ năng đảm nhận. Bộ não Agent sẽ quét qua mô tả này để đối chiếu với câu hỏi của người dùng và quyết định xem kỹ năng này có phù hợp để kích hoạt hay không.
2. `triggers` chứa danh sách các từ khóa hoặc cụm từ thường xuất hiện trong ngữ cảnh thực tế của người dùng. Khi xuất hiện các từ khóa này, hệ thống sẽ ưu tiên nạp nhanh kỹ năng vào ngữ cảnh làm việc. Nếu mô tả mơ hồ hoặc danh sách từ khóa không chính xác, Agent có thể bỏ qua kỹ năng cần thiết hoặc kích hoạt nhầm kỹ năng gây lãng phí tài nguyên.

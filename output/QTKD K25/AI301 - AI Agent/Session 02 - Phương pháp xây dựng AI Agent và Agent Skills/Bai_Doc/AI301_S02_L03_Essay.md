# Lesson 3: Phương pháp xây dựng, kết hợp và kiểm thử Custom Skills.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày quy trình 4 bước chuẩn mực để xây dựng một Custom Skill mới cho AI Agent trong doanh nghiệp.

**Câu trả lời:**
Quy trình 4 bước chuẩn mực để xây dựng một Custom Skill mới bao gồm:
1. Đặc tả Nghiệp vụ & Ranh giới Kỹ năng (Scope & Boundary Definition): Xác định rõ ràng bài toán kinh doanh cụ thể mà kỹ năng cần giải quyết, quy định quy chuẩn dữ liệu đầu vào (Input Contract) và sản phẩm đầu ra mong đợi (Output Format).
2. Soạn thảo Tệp Điều hướng SKILL.md & Quy trình SOP: Tạo phần YAML Frontmatter với tên gọi, mô tả súc tích và các từ khóa kích hoạt (triggers), đồng thời viết tài liệu hướng dẫn quy trình thao tác chuẩn kèm các quy tắc nghiệp vụ bắt buộc.
3. Chuẩn hóa Dữ liệu Tham chiếu & Viết Đoạn Code Tự động hóa: Tập hợp các tài liệu tra cứu tĩnh (bảng giá, quy định, thông số) vào thư mục `references/`, viết các script tính toán số học bằng Python hoặc Node.js trong thư mục `scripts/` kèm cơ chế bắt lỗi ngoại lệ.
4. Đăng ký Kỹ năng & Thử nghiệm Môi trường Runtime: Đặt thư mục kỹ năng vào cấu trúc thư viện `skills/` của môi trường làm việc Google Antigravity và thực hiện các thử nghiệm đối chuẩn để hoàn thiện kỹ năng.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích nguyên lý hoạt động của Cơ chế Kết hợp Kỹ năng (Skill Chaining & Composition) và nêu một ví dụ thực tế trong quy trình bán hàng B2B.

**Câu trả lời:**
Nguyên lý của Cơ chế Kết hợp Kỹ năng (Skill Chaining) là khả năng của AI Agent trong việc tự động phân rã một yêu cầu phức tạp của khách hàng thành chuỗi các nhiệm vụ nối tiếp nhau, trong đó mỗi nhiệm vụ được giải quyết bởi một Custom Skill chuyên biệt. Đầu ra có cấu trúc của kỹ năng đứng trước sẽ được Agent sử dụng làm đầu vào cho kỹ năng đứng sau mà không cần con người can thiệp thủ công.
Ví dụ thực tế trong quy trình bán xe điện VinFast:
- Bước 1: Kích hoạt Skill 'lead_scoring' để phân tích thông tin khách hàng, xác định khách hàng thuộc nhóm tiềm năng cao và chọn dòng xe phù hợp (VF 8).
- Bước 2: Dữ liệu dòng xe và hồ sơ được chuyển tiếp cho Skill 'ev_tco_calculator' để chạy script tính toán tổng chi phí sở hữu so với xe xăng trong 5 năm.
- Bước 3: Kết quả số liệu tiết kiệm được chuyển sang Skill 'sales_quote_generator' để tự động tạo một bản chào giá cá nhân hóa và soạn thư mời lái thử gửi cho khách hàng.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 3 cấp độ kiểm thử trong mô hình Testing Pyramid dành cho Custom Skills và giải thích mục đích của từng cấp độ.

**Câu trả lời:**
Ba cấp độ kiểm thử trong mô hình Testing Pyramid dành cho Custom Skills bao gồm:
1. Kiểm thử Đơn vị Scripts (Unit Testing): Kiểm thử độc lập từng tệp code lập trình trong thư mục `scripts/` với các bộ dữ liệu mẫu, bao gồm cả các giá trị biên và dữ liệu rác nhằm đảm bảo mã nguồn tính toán số học chính xác 100% và không bị dừng chương trình đột ngột.
2. Kiểm thử Khớp Lệnh Kích Hoạt (Trigger & Discovery Testing): Kiểm thử khả năng nhận diện của Agent khi người dùng đưa ra nhiều câu lệnh với cách diễn đạt ngôn ngữ tự nhiên khác nhau, nhằm đảm bảo Agent kích hoạt chính xác kỹ năng cần dùng với tỷ lệ trên 95%.
3. Kiểm thử Đối kháng & Bẫy lỗi (Adversarial Testing): Cố tình đưa vào các kịch bản lừa đảo, giả mạo dữ liệu hoặc các câu lệnh bẻ khóa prompt (Prompt Injection) để kiểm tra xem hàng rào an toàn của kỹ năng có từ chối yêu cầu sai trái và tuân thủ đúng chính sách doanh nghiệp hay không.

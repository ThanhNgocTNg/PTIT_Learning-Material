# Lesson 3: Kiến trúc AI Agent thực chiến, Kỹ năng nghiệp vụ và Đánh giá các Nền tảng phát triển.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 4 thành phần cơ bản cấu thành một AI Agent thực chiến trong doanh nghiệp.

**Câu trả lời:**
Bốn thành phần kỹ thuật cơ bản của một AI Agent thực chiến bao gồm:
1. Bộ não điều phối (LLM Core): Trung tâm suy luận logic, phân tích ý định người dùng và ra quyết định kích hoạt công cụ phù hợp.
2. Bộ nhớ ngữ cảnh (Memory): Gồm bộ nhớ ngắn hạn lưu vết phiên hội thoại hiện tại và bộ nhớ dài hạn tra cứu lịch sử từ hệ thống CRM.
3. Kỹ năng nghiệp vụ (Agent Skills): Các gói chuyên môn hóa khép kín (như tính điểm Lead, tính lãi suất) chứa quy trình chuẩn (SOP), bảng tham chiếu và script thực thi.
4. Môi trường thực thi (Execution Runtime): Không gian làm việc cho phép Agent trực tiếp đọc tệp CSV, chạy mã Python kiểm tra số học và ghi tệp báo cáo.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích lý do tại sao doanh nghiệp cần xây dựng Kỹ năng nghiệp vụ (Agent Skills) thay vì dồn toàn bộ dữ liệu vào một câu lệnh Prompt gộp chung quá dài (Monolithic Prompt).

**Câu trả lời:**
Doanh nghiệp cần chuyển sang kiến trúc Kỹ năng nghiệp vụ (Agent Skills) vì 3 lý do vận hành cốt lõi:
1. Tiết kiệm chi phí token: Dồn vào prompt khiến mỗi lượt gọi tốn 5.000 - 10.000 tokens, làm tăng chi phí API gấp 10-20 lần; tách skill giúp prompt điều phối chỉ còn 200-400 tokens, tiết kiệm 80-90% chi phí.
2. Triệt tiêu ảo giác và quá tải bộ nhớ thông tin: Prompt quá dài khiến mô hình nhầm lẫn quy tắc; tách skill giúp Agent chỉ tập trung vào một nhiệm vụ tại một thời điểm với độ chính xác cao.
3. Dễ bảo trì và nâng cấp: Khi chính sách nghiệp vụ thay đổi (ví dụ đổi lãi suất ngân hàng), kỹ sư chỉ cần cập nhật một tệp dữ liệu CSV trong thư mục của Skill mà không làm xáo trộn hoặc gãy vỡ hệ thống prompt điều phối chung.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** So sánh điểm mạnh, điểm yếu và chi phí thực tế giữa Google Antigravity và Claude Code khi triển khai trong dự án thực tế.

**Câu trả lời:**
1. Google Antigravity:
- Điểm mạnh: Hỗ trợ chuyên sâu cho luồng làm việc AI Agent (Agentic Workspaces), tích hợp sẵn chuẩn Agent Skills, chạy code Python cục bộ an toàn, quản lý tệp nghiệp vụ trực quan.
- Điểm yếu: Đòi hỏi người dùng nắm vững cấu trúc đóng gói kỹ năng; tập trung vào tự động hóa quy trình nghiệp vụ hơn là sinh code nhanh theo dòng.
- Chi phí: Tích hợp trong gói Google Workspace / Google Cloud API quota doanh nghiệp, tối ưu chi phí theo lượt dùng.
2. Claude Code:
- Điểm mạnh: Suy luận ngữ cảnh sâu sắc trên toàn bộ kho mã nguồn lớn (Codebase-wide Reasoning), tự động đọc lỗi và sửa code trực tiếp trên Terminal rất mạnh.
- Điểm yếu: Chạy thuần dòng lệnh (CLI Terminal), tiêu hao lượng token rất lớn khi quét kho code nặng, phụ thuộc hoàn toàn vào API Anthropic.
- Chi phí: Trả phí theo lượng token thực tế (Pay-as-you-go), trung bình $5 - $20 USD cho mỗi ngày làm việc chuyên sâu.

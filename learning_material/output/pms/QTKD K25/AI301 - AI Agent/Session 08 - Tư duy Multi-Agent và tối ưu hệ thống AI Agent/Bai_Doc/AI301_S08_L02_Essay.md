# Lesson 2: Agent Orchestration và phương pháp phối hợp các Agent chuyên trách thông qua Skills, Tools.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 4 nhiệm vụ cốt lõi của một AI Agent Điều phối Trung tâm (Master Orchestrator) trong hệ thống Multi-Agent doanh nghiệp.

**Câu trả lời:**
Bốn nhiệm vụ cốt lõi của một Master Orchestrator bao gồm:
1. Định tuyến Thông minh (Intelligent Routing): Phân tích mục tiêu ban đầu từ người dùng, giải mã ý định nghiệp vụ và phân bổ chính xác nhiệm vụ cho Subagent có kỹ năng và công cụ chuyên môn phù hợp nhất.
2. Quản lý Không gian Trạng thái Chung (State Management): Duy trì bảng trạng thái dữ liệu trung tâm (Shared State Dictionary), theo dõi tiến độ hoàn thành của từng AI Agent thành viên và đảm bảo toàn bộ hệ thống luôn có cái nhìn nhất quán về bức tranh tổng thể.
3. Kiểm soát Giao thức Bàn giao (Hand-off Protocol Control): Thẩm định tính hợp lệ và cấu trúc của dữ liệu chuyển giao giữa các mắt xích AI Agent (thông qua lược đồ JSON Schema), ngăn ngừa hiện tượng sai lệch ngữ cảnh hoặc đứt gãy luồng thông tin.
4. Xử lý Sự cố & Khắc phục Ngoại lệ (Exception Handling & Recovery): Giám sát thời gian thực thi, phát hiện các AI Agent bị rơi vào vòng lặp vô tận, lỗi mạng hoặc trả về kết quả rỗng để kích hoạt kịch bản thử lại (Retry), tái định tuyến hoặc thông báo yêu cầu con người can thiệp.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** So sánh ưu điểm và nhược điểm giữa hai cơ chế truyền tin: Truyền thông điệp trực tiếp (Direct Message Passing) và Không gian trạng thái chung (Shared State / Blackboard Architecture).

**Câu trả lời:**
So sánh hai cơ chế truyền tin giữa các Agent:
1. Truyền thông điệp trực tiếp (Direct Message Passing):
 - Ưu điểm: Mô phỏng tự nhiên các cuộc đối thoại 1:1, phù hợp cho các quy trình phản biện đa chiều, đàm phán hoặc yêu cầu thông tin đột xuất giữa hai AI Agent.
 - Nhược điểm: Dễ làm phức tạp hóa mạng lưới kết nối khi số lượng AI Agent tăng lên (tạo thành đồ thị kết nối chằng chịt), khó khăn cho người quản trị trong việc giám sát toàn cảnh tiến độ của dự án.
2. Không gian trạng thái chung (Shared State / Blackboard Architecture):
 - Ưu điểm: Tính minh bạch và nhất quán rất cao; mọi Agent đều đọc và ghi vào một bảng dữ liệu trung tâm duy nhất, giúp Orchestrator dễ dàng giám sát, lưu vết và gỡ lỗi toàn bộ quy trình.
 - Nhược điểm: Đòi hỏi thiết kế quy chuẩn dữ liệu đầu vào và đầu ra rất chặt chẽ ngay từ đầu để tránh hiện tượng xung đột ghi đè dữ liệu (Race Conditions) giữa các Agent chạy song song.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Tại sao Quy chuẩn Bàn giao Dữ liệu (Hand-off Contract) dạng JSON Schema lại là yếu tố sống còn quyết định sự thành bại của một hệ thống Multi-Agent?

**Câu trả lời:**
Quy chuẩn Bàn giao Dữ liệu (Hand-off Contract) dạng JSON Schema là yếu tố sống còn vì:
1. Loại bỏ hoàn toàn sự mơ hồ của ngôn ngữ tự nhiên: Khi một Agent xuất ra văn bản tự do, Agent kế tiếp phải mất tài nguyên token để đọc hiểu và rất dễ suy diễn sai các chi tiết quan trọng. Cấu trúc JSON Schema ép dữ liệu phải tường minh với các trường định danh, kiểu số học và giá trị rõ ràng.
2. Đảm bảo tính toàn vẹn và tự động hóa kiểm định: Hệ thống có thể dùng mã lệnh lập trình để kiểm tra ngay tính hợp lệ của dữ liệu (Validation) trước khi đánh thức Agent tiếp theo. Nếu thiếu một trường dữ liệu bắt buộc (ví dụ: thiếu Mã số thuế công ty), hệ thống sẽ yêu cầu Agent trước bổ sung ngay lập tức.
3. Phân tách rành mạch trách nhiệm: Xác định rõ ranh giới sản phẩm đầu ra của từng mắt xích, giúp việc kiểm thử, đo lường KPI và truy cứu nguyên nhân khi xảy ra lỗi trở nên minh bạch và chuẩn xác.

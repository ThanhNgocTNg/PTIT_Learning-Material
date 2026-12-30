# Lesson 3: Thiết kế Analytics Workflow và chiến lược phối hợp Skills.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Liệt kê 6 chặng trong Quy trình phân tích dữ liệu đầu cuối (End-to-End Analytics Workflow) của hệ thống Agentic Analytics.

**Câu trả lời:**
Sáu chặng trong Quy trình phân tích dữ liệu đầu cuối bao gồm:
1. Chặng 1 - Thu nhận dữ liệu (Data Ingestion): Kết nối nguồn dữ liệu và kiểm tra sự sẵn sàng của lược đồ.
2. Chặng 2 - Hồ sơ hóa & Làm sạch dữ liệu (Data Profiling & Cleaning): Đánh giá chất lượng, chuẩn hóa định dạng, khử trùng lặp và cách ly bản ghi lỗi.
3. Chặng 3 - Khám phá dữ liệu (Exploratory Data Analysis - EDA): Thống kê mô tả phân phối, phân tích độ lệch và hình thành các giả thuyết ban đầu.
4. Chặng 4 - Tính toán chỉ số KPI & Phân tích chẩn đoán (KPI Calculation & Diagnostic Analysis): Tính toán các chỉ số kinh doanh trong môi trường an toàn và phân rã nguyên nhân biến động.
5. Chặng 5 - Tổng hợp nhận định (Insight Synthesis): Kiểm chứng giả thuyết bằng bằng chứng số liệu và thiết lập các khuyến nghị hành động.
6. Chặng 6 - Xuất bản báo cáo (Report Generation): Đối soát tổng kiểm tra và xuất bản bản báo cáo quản trị hoàn chỉnh.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày vai trò và nguyên tắc hoạt động của 3 điểm chốt kiểm tra chất lượng dữ liệu (Validation Checkpoints) giữa các Kỹ năng phân tích.

**Câu trả lời:**
Ba điểm chốt kiểm tra chất lượng dữ liệu đóng vai trò như các cổng kiểm soát an toàn bảo đảm tính toàn vẹn của dữ liệu:
1. Chốt kiểm tra dữ liệu đầu vào (Input Schema Check): Kiểm tra cấu trúc bảng dữ liệu, đảm bảo có đầy đủ các cột bắt buộc và đúng định dạng kiểu dữ liệu trước khi nạp vào Kỹ năng tiếp theo.
2. Chốt kiểm tra tính hợp lý (Sanity Check): Rà soát các miền giá trị kết quả sau khi tính toán để phát hiện các bất thường vô lý (như tỷ lệ phần trăm âm, doanh thu vượt ngưỡng giới hạn vật lý).
3. Chốt đối soát tổng kiểm tra (Control Total Check): Thực hiện so khớp tổng kiểm tra giữa tập dữ liệu tổng và các tập dữ liệu thành phần sau khi phân tách hoặc tổng hợp, đảm bảo không có dòng dữ liệu nào bị thất thoát hoặc nhân đôi sai lệch.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích lợi ích của việc phân tách các Kỹ năng phân tích chuyên biệt (Specialized Analytics Skills) thay vì gộp chung vào một Kỹ năng duy nhất.

**Câu trả lời:**
Lợi ích của việc phân tách Kỹ năng chuyên biệt:
1. Tối ưu hóa độ chính xác và giảm thiểu lỗi: Mỗi kỹ năng tập trung giải quyết một nhiệm vụ nguyên tử duy nhất (như chuyên làm sạch, chuyên tính toán số học, chuyên lập báo cáo), giúp dễ dàng kiểm soát chất lượng và sửa lỗi khi phát sinh sự cố.
2. Tái sử dụng linh hoạt: Các kỹ năng chuẩn hóa (như `data_cleaning` hay `kpi_calculation`) có thể được tái sử dụng qua nhiều quy trình phân tích khác nhau mà không cần viết lại từ đầu.
3. Tránh quá tải bộ nhớ thông tin: Phân tách kỹ năng giúp mỗi bước chỉ tiếp nhận đúng lượng dữ liệu và câu lệnh chỉ dẫn cần thiết, ngăn ngừa tình trạng mô hình ngôn ngữ bị phân tâm hoặc suy diễn sai lệch.

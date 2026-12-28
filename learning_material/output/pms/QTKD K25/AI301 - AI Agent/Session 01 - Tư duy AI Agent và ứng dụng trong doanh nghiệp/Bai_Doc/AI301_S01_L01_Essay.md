# Lesson 1: Tổng quan AI Agent, Agentic Workflow và nguyên lý hoạt động.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày sự khác biệt bản chất giữa mô hình ngôn ngữ lớn thuần túy (LLM), hệ thống tự động hóa tuyến tính (RPA) và AI Agent.

**Câu trả lời:**
Mô hình ngôn ngữ lớn thuần túy (LLM) là mô hình dự đoán từ tiếp theo dựa trên xác suất thống kê văn bản, mang tính phi trạng thái (Stateless), không có nhận thức thời gian thực và không thể tự thực hiện hành động làm thay đổi môi trường bên ngoài. Hệ thống tự động hóa tuyến tính (RPA) thực thi các tác vụ theo tập luật cứng nhắc được lập trình sẵn (If-This-Then-That), có thể thao tác trên giao diện phần mềm nhưng hoàn toàn thiếu năng lực suy luận logic và sẽ đứt gãy ngay khi gặp dữ liệu biến đổi ngoài kịch bản. Trong khi đó, AI Agent là một thực thể tính toán tự chủ kết hợp sức mạnh suy luận của LLM, hệ thống bộ nhớ, khả năng lập kế hoạch và bộ công cụ phần mềm. Agent có thể tự nhận thức mục tiêu, phân rã bài toán phức tạp thành các bước con, chủ động gọi các công cụ số để tác động lên môi trường và tự rà soát và điều chỉnh hiệu chỉnh hành động để hoàn thành nhiệm vụ được giao.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Mô tả chi tiết 5 giai đoạn trong chu trình làm việc tự chủ (Agentic Workflow) của một AI Agent và nêu rõ vai trò của từng giai đoạn.

**Câu trả lời:**
Chu trình làm việc tự chủ (Agentic Workflow) bao gồm 5 giai đoạn cốt lõi tạo thành vòng lặp phản hồi kín:
1. Nhận thức (Perception): Agent tiếp nhận các thông điệp, dữ liệu hoặc tín hiệu thay đổi trạng thái từ môi trường bên ngoài để thấu hiểu bài toán ban đầu.
2. Lập kế hoạch (Planning): Bộ não LLM phân tích mục tiêu tổng thể, phân rã bài toán thành các nhiệm vụ con theo trình tự logic và xác định công cụ thích hợp cần sử dụng.
3. Hành động (Action): Agent trực tiếp gọi các công cụ bên ngoài (gọi API, thực thi câu lệnh truy vấn cơ sở dữ liệu hoặc chạy mã lệnh) nhằm tác động vào hệ sinh thái phần mềm.
4. Quan sát (Observation): Agent đón nhận kết quả trả về từ môi trường sau khi thực thi hành động để nắm bắt trạng thái cập nhật mới nhất.
5. Tự rà soát và điều chỉnh (Reflection): Agent so sánh kết quả thu được với mục tiêu kỳ vọng. Nếu phát sinh lỗi hoặc kết quả chưa đạt chuẩn, Agent tự phân tích nguyên nhân và điều chỉnh kế hoạch hành động tiếp theo cho đến khi hoàn thành mục tiêu.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu 4 thành phần cấu tạo nền tảng của một AI Agent cấp doanh nghiệp và phân tích ngắn gọn chức năng của từng thành phần.

**Câu trả lời:**
Bốn thành phần cấu tạo nền tảng của một AI Agent cấp doanh nghiệp bao gồm:
1. Bộ não Lập luận (Core Brain): Đóng vai trò hạt nhân điều khiển (thường là mô hình ngôn ngữ lớn tiên tiến), chịu trách nhiệm suy luận logic, giải mã ý định người dùng và lập kế hoạch hành động.
2. Hệ thống Bộ nhớ (Memory): Lưu trữ thông tin ngữ cảnh đối thoại ngắn hạn (Working Memory) và tri thức nghiệp vụ dài hạn (Long-term Vector Memory) giúp Agent duy trì sự nhất quán qua nhiều phiên làm việc.
3. Hệ thống Công cụ (Tools): Các giao diện lập trình ứng dụng (APIs), module truy vấn cơ sở dữ liệu và script thực thi giúp Agent tương tác trực tiếp với các phần mềm quản trị doanh nghiệp.
4. Kỹ năng Nghiệp vụ (Agent Skills): Các gói chỉ dẫn chuyên môn hóa, mẫu tài liệu chuẩn và quy tắc kiểm soát đóng gói độc lập để Agent tự động kích hoạt xử lý chính xác từng tình huống nghiệp vụ đặc thù.

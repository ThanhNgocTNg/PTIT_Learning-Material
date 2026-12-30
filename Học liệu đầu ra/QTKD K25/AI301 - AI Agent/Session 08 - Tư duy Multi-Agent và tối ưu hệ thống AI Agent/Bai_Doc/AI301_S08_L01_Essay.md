# Lesson 1: Kiến trúc Single Agent và Multi-Agent; nguyên tắc lựa chọn và phân chia nhiệm vụ.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích sự khác biệt bản chất giữa Kiến trúc AI Agent Đơn lẻ (Single Agent) và Hệ thống Đa AI Agent (Multi-Agent Systems) trong xử lý nghiệp vụ doanh nghiệp.

**Câu trả lời:**
Sự khác biệt bản chất giữa Single Agent và Multi-Agent Systems thể hiện ở 3 khía cạnh:
1. Không gian ngữ cảnh và tri thức: Single Agent sử dụng một phiên ngữ cảnh duy nhất để gánh toàn bộ yêu cầu, chỉ dẫn và tài liệu, dẫn đến nguy cơ quá tải thông tin và lạc trôi ngữ cảnh khi bài toán lớn. Trong khi đó, Multi-Agent chia nhỏ bài toán cho nhiều AI Agent độc lập, mỗi AI Agent sở hữu không gian ngữ cảnh cô đọng và tri thức chuyên biệt hóa cao.
2. Sự phân tách vai trò nghiệp vụ: Single Agent khó duy trì tính khách quan khi phải đóng nhiều vai trò xung đột (vừa viết nội dung vừa kiểm toán rủi ro). Multi-Agent cho phép thiết lập các vai trò đối trọng độc lập, tăng tính phản biện và loại bỏ điểm mù nhận thức.
3. Độ phức tạp và khả năng mở rộng: Single Agent dễ cấu hình ban đầu nhưng rất khó nâng cấp khi nghiệp vụ mở rộng. Multi-Agent đòi hỏi thiết kế giao thức điều phối và truyền tin phức tạp hơn, nhưng có khả năng mở rộng vô hạn bằng cách bổ sung thêm các AI Agent mới mà không phá vỡ hệ thống hiện có.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 3 mô hình kiến trúc Multi-Agent phổ biến (Phân cấp Trưởng nhóm - Nhân viên, Dây chuyền nối tiếp, Hợp tác phản biện ngang hàng) và nêu một tình huống ứng dụng thực tế cho từng mô hình.

**Câu trả lời:**
Ba mô hình kiến trúc Multi-Agent phổ biến bao gồm:
1. Mô hình Phân cấp Trưởng nhóm - Nhân viên (Hierarchical / Leader-Worker): AI Agent Trưởng nhóm nhận yêu cầu từ người dùng, phân tích mục tiêu, chia nhỏ nhiệm vụ và phân bổ cho các Subagents chuyên trách, sau đó tổng hợp kết quả bàn giao. Ví dụ: Quản lý chiến dịch tiếp thị tổng thể phân công cho Copywriter Agent, Designer Agent và Data Analyst Agent.
2. Mô hình Dây chuyền Nối tiếp (Sequential Pipeline): Dòng dữ liệu di chuyển tuần tự qua các Agent, đầu ra của bước trước là đầu vào của bước kế tiếp. Ví dụ: Dây chuyền thẩm định hồ sơ vay mua xe: Agent trích xuất thông tin khách hàng -> Agent thẩm định điểm tín dụng -> Agent soạn thảo hợp đồng tín dụng.
3. Mô hình Hợp tác Phản biện Ngang hàng (Collaborative Debate & Peer Review): Các AI Agent ngang hàng với các góc nhìn chuyên môn đối lập cùng thảo luận và phản biện đa chiều về một vấn đề trước khi ra quyết định cuối cùng. Ví dụ: Hội đồng thẩm định đầu tư dự án gồm Đề xuất cơ hội (Investment Agent) và Chỉ ra rủi ro (Risk Auditor Agent) tranh luận để đưa ra khuyến nghị an toàn nhất cho ban giám đốc.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu 5 nguyên tắc vàng giúp chuyên viên thiết kế quyết định khi nào nên giữ mô hình Single Agent và khi nào bắt buộc phải nâng cấp lên Multi-Agent Systems.

**Câu trả lời:**
Năm nguyên tắc vàng bao gồm:
1. Quy mô và ranh giới ngữ cảnh (Context Constraints): Khi lượng tài liệu hoặc độ phức tạp của bài toán vượt quá khả năng xử lý chính xác của một cửa sổ ngữ cảnh đơn lẻ, bắt buộc phải phân rã cho Multi-Agent.
2. Xung đột vai trò và quan điểm (Persona Conflict): Khi nghiệp vụ đòi hỏi sự đối trọng khách quan (như người thực thi và người kiểm toán, người bán hàng và người duyệt chiết khấu), cần tách thành các AI Agent độc lập.
3. Giới hạn số lượng công cụ (Tool Sprawl): Khi số lượng công cụ vượt quá 8-10 công cụ, tỷ lệ gọi nhầm công cụ tăng cao; cần chia thành các Agent với bộ công cụ chuyên biệt (2-3 công cụ mỗi Agent).
4. Cân nhắc chi phí token và độ trễ (Cost & Latency): Với các tác vụ ngắn, đơn giản và có luồng tuyến tính rõ ràng, ưu tiên dùng Single Agent để tiết kiệm chi phí và giảm thời gian phản hồi.
5. Yêu cầu kiểm soát an toàn và phân quyền (Security & Isolation): Khi các tác vụ yêu cầu mức độ bảo mật khác nhau (ví dụ: Agent nội bộ được truy cập database nhạy cảm, Agent bên ngoài chỉ giao tiếp khách hàng), bắt buộc phải dùng Multi-Agent để thiết lập hàng rào cách ly an toàn.

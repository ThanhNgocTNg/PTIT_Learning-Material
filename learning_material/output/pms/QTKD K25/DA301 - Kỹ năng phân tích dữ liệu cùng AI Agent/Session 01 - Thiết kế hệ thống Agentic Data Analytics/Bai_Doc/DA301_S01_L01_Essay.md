# Lesson 1: Kiến trúc Agentic Analytics và các mức độ tự động hóa phân tích dữ liệu.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 4 mức độ tự động hóa phân tích dữ liệu trong doanh nghiệp và nêu rõ sự khác biệt bản chất giữa Mức 2 (AI-assisted Analytics) và Mức 3 (Agentic Analytics).

**Câu trả lời:**
Bốn mức độ tự động hóa phân tích dữ liệu trong doanh nghiệp bao gồm:
1. Mức 0 - Phân tích thủ công (Manual Analytics): Con người thực hiện thủ công toàn bộ quy trình từ thu thập, làm sạch trên bảng tính đến tính toán và vẽ biểu đồ.
2. Mức 1 - Báo cáo hỗ trợ bằng công cụ (Tool-assisted BI): Hệ thống hiển thị bảng điều khiển trực quan cố định cập nhật tự động theo lịch, nhưng con người vẫn phải tự quan sát và suy luận nguyên nhân.
3. Mức 2 - Phân tích hỗ trợ bởi AI (AI-assisted Analytics / Copilot): Mô hình ngôn ngữ hỗ trợ trả lời câu hỏi đơn lẻ hoặc đề xuất công thức theo từng lượt trao đổi bị động khi người dùng yêu cầu.
4. Mức 3 - Phân tích tự chủ bằng AI Agent (Agentic Analytics): Hệ thống AI Agent tiếp nhận mục tiêu kinh doanh, tự lập kế hoạch phân tích nhiều bước, chủ động kích hoạt các công cụ kiểm tra dữ liệu, tính toán số học trong môi trường an toàn và xuất bản báo cáo có đối soát.
Sự khác biệt bản chất: Mức 2 mang tính phản hồi bị động theo từng lượt hỏi đáp rời rạc và con người phải tự xâu chuỗi các bước; trong khi Mức 3 có tính tự chủ cao, Agent tự phân rã mục tiêu thành quy trình khép kín, chủ động gọi chuỗi công cụ nghiệp vụ và tự kiểm tra chất lượng kết quả trước khi bàn giao.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Liệt kê 5 tầng chức năng trong Kiến trúc hệ thống Data Analytics Agent và nêu vai trò của Tầng 4 (Môi trường tính toán số học cô lập).

**Câu trả lời:**
Năm tầng chức năng trong Kiến trúc hệ thống Data Analytics Agent bao gồm:
1. Tầng 1 - Tiếp nhận & Kết nối dữ liệu (Data Ingestion Layer).
2. Tầng 2 - Lập kế hoạch & Điều phối phân tích (Analytical Planner & Orchestrator).
3. Tầng 3 - Hệ thống Kỹ năng phân tích chuyên biệt (Specialized Analytics Skills).
4. Tầng 4 - Môi trường tính toán số học cô lập (Deterministic Calculation Sandbox).
5. Tầng 5 - Lớp Kiểm soát, Đối soát & Phê duyệt (Verification Guardrails & Human-in-the-loop).
Vai trò của Tầng 4: Đảm nhận việc thực thi toàn bộ các phép tính số học, công thức tài chính, phép toán thống kê và kết nối dữ liệu trong môi trường chuyên dụng độc lập. Tầng này đảm bảo kết quả tính toán chính xác 100%, triệt tiêu hoàn toàn rủi ro mô hình ngôn ngữ tự tính nhẩm dẫn đến việc bịa đặt số liệu trong báo cáo.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu 3 cơ chế kiểm soát rủi ro vận hành bắt buộc khi triển khai Data Analytics Agent tại doanh nghiệp.

**Câu trả lời:**
Ba cơ chế kiểm soát rủi ro vận hành bắt buộc bao gồm:
1. Cơ chế kiểm soát quyền truy cập dữ liệu chỉ đọc (Read-only Data Guard): Giới hạn phạm vi quyền của Agent chỉ được đọc dữ liệu nguồn, tuyệt đối không cấp quyền ghi đè hoặc chỉnh sửa cơ sở dữ liệu giao dịch gốc.
2. Cơ chế bắt buộc gọi công cụ tính toán số học (Deterministic Tool Enforcement): Toàn bộ các chỉ số đo lường, tổng tiền và tỷ lệ phần trăm bắt buộc phải chạy qua công cụ tính toán độc lập, cấm Agent ước lượng bằng trực giác.
3. Cơ chế cổng phê duyệt của con người (Human-in-the-loop Gate): Thiết lập chốt kiểm tra bắt buộc yêu cầu chuyên viên dữ liệu hoặc cấp quản trị kiểm tra và bấm nút phê duyệt đối với các báo cáo chiến lược quan trọng trước khi gửi đi.

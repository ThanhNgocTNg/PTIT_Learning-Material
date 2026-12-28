# Lesson 3: Kiểm thử, tối ưu và kiểm soát hoạt động của Agent (Evaluation & Human-in-the-loop).

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 4 nhóm chỉ số định lượng trong Khung đánh giá năng lực AI Agent (The 4-Metric Evaluation Framework) và nêu ý nghĩa nghiệp vụ của từng chỉ số.

**Câu trả lời:**
Bốn nhóm chỉ số định lượng bao gồm:
1. Tỷ lệ Hoàn thành Nhiệm vụ (Task Completion Rate - TCR): Đo lường phần trăm các tác vụ mà Agent thực hiện trọn vẹn từ đầu đến cuối theo đúng yêu cầu mà không bị dừng đột ngột hoặc bỏ dở giữa chừng. Chỉ số này phản ánh năng lực vận hành ổn định và độ tin cậy của AI Agent trong thực tế.
2. Độ chính xác Sử dụng Công cụ (Tool Selection Accuracy - TA): Đo lường tỷ lệ Agent lựa chọn đúng công cụ cần thiết và truyền chính xác các tham số đầu vào theo quy định của lược đồ kỹ thuật. Chỉ số này đánh giá khả năng tương tác chính xác của AI Agent với hệ sinh thái phần mềm bên ngoài.
3. Tỷ lệ Ảo giác (Hallucination Rate - HR): Đo lường tỷ lệ các câu trả lời chứa thông tin sai sự thật, bịa đặt số liệu hoặc trích dẫn các quy định không có căn cứ thực tế. Đây là chỉ số an toàn sống còn để bảo vệ doanh nghiệp khỏi các rủi ro pháp lý và uy tín thương hiệu.
4. Hiệu quả Chi phí & Thời gian Phản hồi (Cost & Latency Efficiency): Đo lường lượng token tiêu thụ trung bình và thời gian thực thi cho mỗi tác vụ. Chỉ số này giúp doanh nghiệp tối ưu hóa ngân sách vận hành công nghệ và đảm bảo trải nghiệm khách hàng nhanh chóng.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích mô hình phân tầng kiểm soát 3 vùng màu (Vùng Xanh, Vùng Vàng, Vùng Đỏ) trong cơ chế Con người Kiểm soát (Human-in-the-loop) và nêu một ví dụ tương ứng cho từng vùng.

**Câu trả lời:**
Mô hình phân tầng kiểm soát 3 vùng màu trong cơ chế Human-in-the-loop bao gồm:
1. Vùng Xanh (Tự động hóa hoàn toàn - Read & Analyze): Áp dụng cho các tác vụ chỉ đọc dữ liệu, phân tích thông tin nội bộ không làm thay đổi trạng thái hệ thống và không tạo ra cam kết bên ngoài. Ví dụ: Agent tự động đọc tệp dữ liệu bán hàng, phân tích KPI và dự thảo báo cáo phân tích hiệu suất tuần.
2. Vùng Vàng (Thông báo giám sát - Low-impact Write): Áp dụng cho các hành động thay đổi dữ liệu nội bộ có mức độ ảnh hưởng thấp. Agent được phép tự động thực thi nhưng hệ thống sẽ gửi thông báo và lưu nhật ký để chuyên viên con người hậu kiểm. Ví dụ: Agent tự động cập nhật phân loại nhóm khách hàng tiềm năng vào phần mềm CRM nội bộ.
3. Vùng Đỏ (Điểm dừng phê duyệt bắt buộc - High-impact Actions): Áp dụng cho các hành động có rủi ro pháp lý, tài chính lớn hoặc tương tác trực tiếp với khách hàng bên ngoài. Agent bắt buộc phải dừng lại, xuất trình bản thảo và chờ con người bấm nút phê duyệt mới được thực hiện. Ví dụ: Agent soạn thảo thư chào giá có chiết khấu cao hoặc gửi email cam kết tiến độ hợp đồng cho đối tác doanh nghiệp.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 3 kỹ thuật tối ưu hóa hoạt động của AI Agent trong doanh nghiệp (Tinh chỉnh chỉ thị từ Failure Logs, Bộ nhớ đệm ngữ nghĩa, và Cô đọng ngữ cảnh động).

**Câu trả lời:**
Ba kỹ thuật tối ưu hóa hoạt động của AI Agent bao gồm:
1. Tinh chỉnh Chỉ thị từ Nhật ký Thất bại (Prompt Refinement from Failure Logs): Thu thập toàn bộ các trường hợp Agent xử lý sai lệch trong thực tế, bóc tách nguyên nhân và bổ sung trực tiếp các quy tắc ranh giới (Negative Constraints) và hướng dẫn tình huống biên vào tệp `instructions.md` nhằm ngăn chặn AI Agent lặp lại sai lầm tương tự.
2. Bộ nhớ Đệm Ngữ nghĩa (Semantic Caching): Lưu trữ lại các câu trả lời hoặc kết quả tính toán của những câu hỏi có nội dung ngữ nghĩa tương tự nhau trong quá khứ. Khi người dùng mới đặt câu hỏi tương tự, hệ thống lấy ngay kết quả từ bộ nhớ đệm mà không cần gọi lại mô hình ngôn ngữ lớn, giúp tiết kiệm 40-50% chi phí token và phản hồi gần như tức thì.
3. Cô đọng Ngữ cảnh Động (Dynamic Context Compaction): Trong các phiên làm việc kéo dài, hệ thống tự động tóm tắt các đoạn hội thoại cũ và chỉ giữ lại các biến trạng thái, quyết định quan trọng, loại bỏ các chi tiết thừa thãi. Kỹ thuật này giúp giữ cho cửa sổ ngữ cảnh luôn cô đọng, tránh hiện tượng quá tải token và ngăn ngừa hiện tượng mô hình bị lạc trôi ngữ cảnh.

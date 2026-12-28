# Lesson 3: Đánh giá, giám sát và tối ưu hệ thống Data Analytics Agent.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày Khung đánh giá 3 trụ cột (3D Evaluation Framework) dành cho hệ thống Data Analytics Agent trong doanh nghiệp và tiêu chuẩn chấp thuận của từng trụ cột.

**Câu trả lời:**
Khung đánh giá 3 trụ cột (3D Evaluation Framework) bao gồm:
1. Trụ cột 1 - Độ chính xác số liệu (Data Accuracy):
   - Bản chất: Đo lường mức độ trùng khớp giữa các con số tính toán của AI Agent so với kết quả kiểm chuẩn thực tế trên tập dữ liệu chuẩn.
   - Tiêu chuẩn chấp thuận: Yêu cầu đạt độ chính xác 100%, tỷ lệ ảo giác số liệu bằng 0% (Zero Hallucination) và đối soát hoàn toàn khớp với sổ cái kế toán.
2. Trụ cột 2 - Chất lượng nhận định (Insight Quality):
   - Bản chất: Đánh giá xem các kết luận kinh doanh do Agent rút ra có phản ánh đúng mối quan hệ nhân quả thực tế hay không, có kèm theo minh chứng định lượng cụ thể và có khả năng chuyển hóa thành hành động hay không.
   - Tiêu chuẩn chấp thuận: Phải chỉ ra đúng nguyên nhân gốc rễ, vượt qua bài kiểm tra chống bẫy tương quan ngụy biện và đưa ra đề xuất thực thi khả thi.
3. Trụ cột 3 - Độ tin cậy vận hành quy trình (Workflow Reliability):
   - Bản chất: Đo lường tính ổn định kỹ thuật của quy trình tự động hóa từ đầu đến cuối, khả năng xử lý khi gặp lỗi và việc tuân thủ thứ tự các bước làm việc.
   - Tiêu chuẩn chấp thuận: Tỷ lệ hoàn thành tác vụ không lỗi đạt từ 99,5% trở lên; có khả năng tự động cách ly các bản ghi lỗi và kích hoạt cầu chì ngắt mạch an toàn khi cấu trúc dữ liệu bị sai lệch nghiêm trọng.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân biệt 3 kịch bản kiểm thử trong Bộ kịch bản kiểm thử chuẩn (Analytics Agent Test Suite): Golden Path Test, Edge-case & Dirty Data Test, và Anti-Hallucination & Causality Trap Test.

**Câu trả lời:**
Phân biệt 3 kịch bản kiểm thử:
1. Kiểm thử Luồng chuẩn (Golden Path Test):
   - Dữ liệu đầu vào: Tập dữ liệu sạch hoàn hảo, đầy đủ cấu trúc và đã được các chuyên gia tính toán trước đáp án chuẩn mực.
   - Mục tiêu: Kiểm tra xem thuật toán và công thức tính toán cốt lõi của Agent có hoạt động chính xác trong điều kiện lý tưởng hay không.
2. Kiểm thử Dữ liệu biên và Dữ liệu bẩn (Edge-case & Dirty Data Test):
   - Dữ liệu đầu vào: Các tập dữ liệu thực tế bị khiếm khuyết (chứa bản ghi trùng lặp, giá trị âm vô lý, sai định dạng ngày tháng, hoặc bảng dữ liệu rỗng).
   - Mục tiêu: Kiểm tra khả năng tự bảo vệ và xử lý lỗi của hệ thống: Đảm bảo Agent không âm thầm nuốt lỗi để tính toán sai mà phải tự động đưa các dòng bẩn vào danh sách cách ly (Quarantine Log) hoặc ngắt mạch an toàn.
3. Kiểm thử Chống ảo giác và Bẫy ngụy biện nhân quả (Anti-Hallucination & Causality Trap Test):
   - Dữ liệu đầu vào: Các bộ dữ liệu cố tình tạo ra mối tương quan thống kê giả tạo giữa các biến số không có quan hệ thực tế.
   - Mục tiêu: Thử thách năng lực lập luận của Agent: Đảm bảo Agent không suy diễn ngụy biện rằng hai biến số biến thiên cùng chiều là có quan hệ nhân quả với nhau, tránh đưa ra các quyết sách sai lầm cho ban lãnh đạo.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày vai trò của Cơ chế phê duyệt của con người (Human-in-the-loop) và các giải pháp tối ưu hóa chi phí token trong quá trình vận hành hệ thống AI Analytics Agent.

**Câu trả lời:**
1. Vai trò của Cơ chế phê duyệt của con người (Human-in-the-loop):
   - Đảm bảo an toàn tài chính tuyệt đối: Thiết lập các ngưỡng kiểm soát tự động đối với các quyết định kinh doanh trọng yếu (ví dụ: điều chỉnh ngân sách tiếp thị vượt hạn mức, thay đổi giá niêm yết sản phẩm, hoặc ký kết đơn đặt hàng quy mô lớn). Những tác vụ này bắt buộc phải dừng lại chờ sự phê duyệt xác nhận của nhà quản lý có thẩm quyền.
   - Gắn kết trách nhiệm giải trình: Đảm bảo rằng dù AI tự động hóa việc tính toán và phân tích nhưng con người vẫn giữ vai trò chốt kiểm soát cuối cùng chịu trách nhiệm pháp lý và đạo đức kinh doanh.
2. Các giải pháp tối ưu hóa chi phí token:
   - Sử dụng bộ nhớ đệm ngữ nghĩa (Semantic Caching): Lưu trữ tạm thời kết quả của các truy vấn và phép tính toán lặp lại phổ biến; khi có câu hỏi tương tự, hệ thống lấy kết quả trực tiếp từ bộ nhớ đệm thay vì gọi lại toàn bộ mô hình ngôn ngữ lớn, giúp tiết kiệm 50% - 70% chi phí.
   - Tóm tắt và nén dữ liệu trung gian (Context Compaction): Trước khi nạp dữ liệu vào cửa sổ ngữ cảnh của Agent, hệ thống chạy các công cụ nén để chuyển đổi hàng nghìn bản ghi chi tiết thành bảng tổng hợp thống kê cô đọng, vừa tiết kiệm số lượng token tiêu thụ, vừa ngăn ngừa hiện tượng quá tải ngữ cảnh gây sai lệch kết quả.

# Lesson 2: Thiết kế Data Analytics Skills và phương pháp kiểm chứng dữ liệu, kết quả.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày cấu trúc và chức năng chuyên biệt của bộ ba Data Analytics Skills cốt lõi (`data_cleaner`, `kpi_calculator`, `result_verifier`) trong hệ thống AI Agent doanh nghiệp.

**Câu trả lời:**
Bộ ba Data Analytics Skills cốt lõi được phân rã chuyên biệt như sau:
1. `data_cleaner` (Kỹ năng Làm sạch): Chịu trách nhiệm thẩm định chất lượng dữ liệu nguồn (Data Profiling), phát hiện và xử lý các giá trị khuyết thiếu (null), lọc bỏ các bản ghi trùng lặp và chuẩn hóa định dạng ngày tháng, tiền tệ thành cấu trúc đồng nhất.
2. `kpi_calculator` (Kỹ năng Tính toán KPI): Đảm nhận việc thực thi các thuật toán kinh tế và chỉ số vận hành bằng các đoạn code Python chuyên dụng (Pandas, NumPy) nhằm tính toán chính xác tuyệt đối các con số như GMV, AOV, tỷ suất lợi nhuận gộp, vòng quay tồn kho mà không để LLM đoán mò.
3. `result_verifier` (Kỹ năng Kiểm chứng Kết quả): Hoạt động như một cổng kiểm soát chất lượng độc lập (Quality Gate), chạy các bài kiểm tra logic toán học, kiểm định tính hợp lý (Sanity Checks) và đối chiếu chéo số liệu giữa các bảng tính để đảm bảo số liệu chuẩn xác 100% trước khi cho phép xuất bản.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích nguyên lý của Phương pháp Kiểm chứng Đối chiếu Chéo (Cross-reconciliation) và giải thích cách phương pháp này ngăn chặn sai lệch số liệu trong phân tích bán hàng.

**Câu trả lời:**
Phương pháp Kiểm chứng Đối chiếu Chéo (Cross-reconciliation) hoạt động dựa trên nguyên lý tính toán một chỉ số kinh doanh theo hai hoặc nhiều con đường độc lập từ các nguồn dữ liệu khác nhau, sau đó so sánh kết quả thu được.
Trong phân tích bán hàng, phương pháp này ngăn chặn sai lệch bằng cách:
- Đối chiếu số tổng: So sánh tổng doanh thu tính bằng cách cộng tất cả các dòng chi tiết sản phẩm với tổng doanh thu ghi nhận trên hóa đơn thanh toán tại quầy thu ngân.
- Đối chiếu số lượng: So sánh tổng số lượng hàng hóa xuất kho với tổng số lượng sản phẩm được quét mã vạch thành công tại máy POS.
Nếu xuất hiện sự chênh lệch (dù là rất nhỏ), hệ thống sẽ nhận diện ngay có sự bất thường (do lỗi đường truyền gửi lặp giao dịch, lỗi nhân viên quét mã thiếu hoặc dữ liệu bị can thiệp trái phép), lập tức kích hoạt cảnh báo đỏ và tạm dừng xuất bản báo cáo, giúp ban lãnh đạo không bị dẫn dắt bởi số liệu sai lệch.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày vai trò của các câu lệnh khẳng định (Assertions) và kiểm định tính hợp lý (Sanity Checks) trong việc loại bỏ lỗi ảo giác của AI Agent khi xử lý số liệu.

**Câu trả lời:**
Các câu lệnh khẳng định (Assertions) và kiểm định tính hợp lý (Sanity Checks) đóng vai trò như các chốt chặn an toàn toán học cứng rắn được cài đặt trực tiếp trong mã nguồn của Agent Skills.
Vai trò cụ thể bao gồm:
1. Thiết lập ranh giới chân lý vật lý và kinh tế: Bằng cách đặt các điều kiện bắt buộc như `assert 0 <= margin_rate <= 100` hoặc `assert revenue >= 0`, hệ thống sẽ chặn đứng ngay lập tức nếu mô hình đưa ra các con số vô lý (như tỷ suất lợi nhuận 150% hoặc doanh thu âm).
2. Phát hiện sớm lỗi logic: Nếu một điều kiện khẳng định bị vi phạm (AssertionError), quá trình thực thi sẽ dừng lại ngay tại mắt xích phát sinh lỗi và ném ra thông báo lỗi tường minh, giúp Agent nhận thức được sai lệch và chuyển sang trạng thái tự rà soát và điều chỉnh hiệu chỉnh hoặc báo cáo cho kỹ sư con người.
3. Loại bỏ hoàn toàn sự tự tin thái quá của LLM: Cho dù mô hình ngôn ngữ lớn có đưa ra câu trả lời văn phong thuyết phục đến đâu, nếu không vượt qua được các hàm kiểm định toán học định lượng thì kết quả đó vẫn bị từ chối xuất bản.

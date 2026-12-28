# Lesson 2: Phân tích kịch bản và mô phỏng các quyết định kinh doanh.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày vai trò và đặc điểm của 3 kịch bản kinh doanh chuẩn (Kịch bản Cơ sở, Kịch bản Khả quan, Kịch bản Thận trọng) trong việc hỗ trợ ra quyết định quản trị.

**Câu trả lời:**
Vai trò và đặc điểm của 3 kịch bản kinh doanh chuẩn:
1. Kịch bản Cơ sở (Baseline Scenario):
   - Đặc điểm: Được xây dựng dựa trên giả định rằng các điều kiện kinh doanh, sức mua thị trường và môi trường vận hành tiếp tục diễn biến theo đúng xu hướng trung bình lịch sử. Xác suất xảy ra thường cao nhất (50% - 60%).
   - Vai trò: Đóng vai trò là cột mốc chuẩn mực để lập ngân sách hoạt động, định mức nhân sự và ký kết các hợp đồng kinh tế khung dài hạn.
2. Kịch bản Khả quan (Optimistic / High-Growth Scenario):
   - Đặc điểm: Mô phỏng trạng thái thị trường thuận lợi vượt kỳ vọng, doanh số tăng mạnh nhờ chiến dịch kích cầu lan tỏa hoặc sức mua bùng nổ. Xác suất xảy ra thường dao động từ 20% đến 25%.
   - Vai trò: Giúp doanh nghiệp chủ động chuẩn bị các phương án mở rộng năng lực phục vụ, dự phòng nguồn hàng bổ sung để tối đa hóa doanh thu và mở rộng thị phần mà không bị nghẽn vận hành.
3. Kịch bản Thận trọng (Conservative / Downside Scenario):
   - Đặc điểm: Mô phỏng trạng thái thị trường đối mặt với khó khăn, lạm phát khiến sức mua thu hẹp hoặc chi phí nguyên liệu đầu vào tăng cao. Xác suất xảy ra thường từ 20% đến 25%.
   - Vai trò: Xác định ngưỡng đáy chịu đựng của dòng tiền, giúp ban lãnh đạo chuẩn bị sẵn các biện pháp phòng vệ tài chính, cắt giảm chi phí linh hoạt và kiểm soát tồn kho chặt chẽ nhằm tránh đọng vốn và thua lỗ.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích giả định What-if (độ nhạy tham số) là gì và tại sao nhà phân tích dữ liệu bắt buộc phải xác lập các giả định định lượng rõ ràng trước khi chạy mô phỏng?

**Câu trả lời:**
Định nghĩa: Phân tích giả định What-if là phương pháp đo lường sự thay đổi của các chỉ số kết quả đầu ra (như lợi nhuận, doanh thu, dòng tiền) khi một hoặc nhiều tham số đầu vào (như giá bán, mức chiết khấu, sản lượng tiêu thụ, chi phí vận chuyển) thay đổi theo các giả thiết khác nhau.
Tại sao bắt buộc phải xác lập các giả định định lượng rõ ràng:
1. Loại bỏ tính mơ hồ và chủ quan: Nếu chỉ đưa ra giả định chung chung bằng lời văn định tính thì mô hình máy tính không thể lượng hóa được tác động tài chính.
2. Giúp mô hình toán học tính toán nhất quán: Giả định định lượng bằng số cụ thể (ví dụ: sức mua giảm 10%, giá đầu vào tăng 5%) cho phép AI Agent áp dụng công thức giải tích chuẩn xác để xuất ra bảng số liệu dự phóng.
3. Đảm bảo tính minh bạch và có thể kiểm chứng: Các bên liên quan và cấp lãnh đạo có thể đối chiếu trực tiếp các giả thiết đầu vào với thực tế thị trường để đánh giá mức độ tin cậy của kết quả mô phỏng trước khi ra quyết định đầu tư.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu tầm quan trọng của việc kiểm tra giới hạn công suất thực tế (Capacity Constraint Validation) trong quá trình mô phỏng các kịch bản tăng trưởng kinh doanh.

**Câu trả lời:**
Tầm quan trọng của việc kiểm tra giới hạn công suất thực tế:
1. Ngăn chặn các kịch bản viển vông, phi thực tế: Trong mô hình số học thuần túy, việc giả định doanh số tăng 100% là rất dễ dàng; tuy nhiên trên thực tế, doanh nghiệp luôn bị ràng buộc bởi các rào cản vật lý hữu hạn như diện tích kho bãi, số lượng xe vận chuyển, năng lực phục vụ của nhân viên và trần hạn mức tín dụng ngân hàng.
2. Tránh lãng phí và thất thoát nguồn lực: Nếu không kiểm tra giới hạn công suất, doanh nghiệp có thể đặt mua lượng hàng quá lớn vượt xa sức chứa của hệ thống kho lạnh hoặc kho lưu trữ quầy kệ, dẫn đến việc hàng hóa bị hư hỏng, quá hạn bảo quản hoặc phải trả phí lưu bãi phạt rất cao.
3. Định hướng đầu tư năng lực kịp thời: Việc đối chiếu nhu cầu kịch bản với trần công suất thực tế giúp nhà quản trị nhận biết chính xác điểm nghẽn cổ chai (Bottleneck) nằm ở khâu nào, từ đó đưa ra quyết định mở rộng kho bãi hoặc thuê thêm đối tác hậu cần bên ngoài trước khi triển khai chiến dịch kích cầu.

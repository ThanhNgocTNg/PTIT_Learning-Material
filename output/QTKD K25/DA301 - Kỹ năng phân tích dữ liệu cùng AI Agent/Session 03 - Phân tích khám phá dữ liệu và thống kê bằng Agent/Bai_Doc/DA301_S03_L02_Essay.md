# Lesson 2: Tích hợp thống kê mô tả và phân tích mối quan hệ giữa các biến.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày định nghĩa và công thức tính của Hệ số biến thiên (Coefficient of Variation - CV) và nêu ý nghĩa của chỉ số này khi đánh giá độ ổn định doanh số bán hàng.

**Câu trả lời:**
Định nghĩa và công thức tính Hệ số biến thiên (CV):
- Định nghĩa: Là đại lượng thống kê đo lường mức độ biến động phân tán tương đối của một tập dữ liệu so với giá trị trung bình của chính nó, giúp so sánh mức độ dao động giữa các chuỗi dữ liệu có quy mô hoặc đơn vị đo lường khác nhau.
- Công thức: CV = (Standard Deviation / Mean) * 100%.
Ý nghĩa quản trị:
Khi đánh giá doanh số giữa các chi nhánh hoặc ngành hàng, độ lệch chuẩn thô có thể bị ảnh hưởng bởi quy mô doanh thu lớn. Chỉ số CV chuẩn hóa mức độ dao động thành tỷ lệ phần trăm: nếu CV < 15%, doanh thu của quán có tính ổn định cao và dễ dự báo; nếu CV nằm trong khoảng 15% - 30%, doanh thu có độ biến động trung bình; nếu CV > 30%, doanh thu biến động rất mạnh và tiềm ẩn rủi ro tồn kho hoặc thất thoát doanh số cần kiểm soát chặt.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân biệt điều kiện áp dụng giữa Hệ số tương quan tuyến tính Pearson và Hệ số tương quan hạng Spearman.

**Câu trả lời:**
Sự phân biệt điều kiện áp dụng:
1. Hệ số tương quan tuyến tính Pearson (r):
   - Điều kiện: Áp dụng cho hai biến định lượng liên tục có mối quan hệ tuyến tính, dữ liệu có phân phối xấp xỉ chuẩn và không xuất hiện các giá trị ngoại lai dị biệt quá lớn.
   - Bản chất: Đo lường mức độ biến thiên đồng thời xung quanh giá trị trung bình của các điểm dữ liệu thô.
2. Hệ số tương quan hạng Spearman (rho):
   - Điều kiện: Áp dụng khi dữ liệu không thỏa mãn phân phối chuẩn (phân phối lệch mạnh), xuất hiện giá trị ngoại lai hoặc khi một trong hai biến là biến thứ bậc (Ordinal).
   - Bản chất: Chuyển đổi các giá trị thực tế thành thứ hạng (Rank) rồi mới đo lường tương quan, do đó có tính bền vững cao trước các giá trị cực đoan và phát hiện được các mối quan hệ phi tuyến dạng đơn điệu.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Tại sao trong phân tích dữ liệu kinh doanh, chuyên viên bắt buộc phải phân biệt rạch ròi giữa Kết quả thống kê (Statistical Fact) và Suy diễn của AI (AI Inference)?

**Câu trả lời:**
Chuyên viên bắt buộc phải phân biệt rạch ròi vì:
1. Bản chất kỹ thuật khác nhau: Kết quả thống kê là dữ kiện khách quan, được tính toán bằng các công thức toán học xác định trong môi trường tính toán độc lập, đảm bảo độ chính xác 100%. Trong khi đó, suy diễn của AI là nhận định định tính do mô hình ngôn ngữ tạo ra dựa trên suy luận văn bản, có thể chứa đựng giả định chủ quan hoặc nhầm lẫn giữa tương quan và quan hệ nhân quả.
2. Tránh các quyết định sai lầm do tương quan ngẫu nhiên: Hai biến số có thể có hệ số tương quan rất cao nhưng lại do một biến thứ ba chi phối (ví dụ: doanh số bán kem và số lượng người đi bơi cùng tăng vào mùa hè do nhiệt độ cao, chứ việc ăn kem không làm tăng số người đi bơi).
3. Duy trì tính minh bạch và trách nhiệm giải trình: Việc phân tách rõ ràng giúp ban lãnh đạo biết rõ đâu là con số thực chứng đã được kiểm nghiệm, đâu là giả định chiến lược cần thử nghiệm thêm trước khi quyết định đầu tư ngân sách lớn.

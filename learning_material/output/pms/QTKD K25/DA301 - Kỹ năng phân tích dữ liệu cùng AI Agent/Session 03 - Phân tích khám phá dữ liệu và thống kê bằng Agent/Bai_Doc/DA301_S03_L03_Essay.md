# Lesson 3: Phát triển Analytics Skills cho phát hiện bất thường và hình thành giả thuyết.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày nguyên lý và công thức xác định ngưỡng ngoại lai trên và ngưỡng ngoại lai dưới theo Phương pháp Khoảng tứ phân vị (IQR Method).

**Câu trả lời:**
Nguyên lý và công thức Phương pháp Khoảng tứ phân vị (IQR Method):
- Nguyên lý: Dựa trên phân vị của tập dữ liệu để xác định vùng giá trị trung tâm chứa 50% số quan sát (từ phân vị thứ 25 là Q1 đến phân vị thứ 75 là Q3), sau đó mở rộng một khoảng cách bằng 1.5 lần khoảng tứ phân vị (IQR) về hai phía để tạo thành hàng rào ranh giới an toàn. Bất kỳ giá trị nào vượt ra ngoài hàng rào này đều được gắn cờ là điểm bất thường.
- Công thức:
  Khoảng tứ phân vị: IQR = Q3 - Q1.
  Ngưỡng ngoại lai dưới (Lower Fence) = Q1 - 1.5 * IQR.
  Ngưỡng ngoại lai trên (Upper Fence) = Q3 + 1.5 * IQR.
  Một điểm dữ liệu X được xem là ngoại lai nếu: X < Ngưỡng ngoại lai dưới hoặc X > Ngưỡng ngoại lai trên.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Nêu 3 thành phần cấu tạo bắt buộc của một Giả thuyết kinh doanh chuẩn có thể kiểm chứng được (Testable Business Hypothesis).

**Câu trả lời:**
Ba thành phần cấu tạo bắt buộc của một Giả thuyết kinh doanh chuẩn bao gồm:
1. Thành phần Nguyên nhân / Biến tác động (Actionable Driver): Chỉ rõ hành động hoặc sự thay đổi của biến độc lập cần thử nghiệm (Ví dụ: *"Nếu triển khai gói ưu đãi buổi sáng..."*).
2. Thành phần Tác động dự kiến / Biến phụ thuộc (Expected Business Impact): Xác định chỉ số kinh doanh mục tiêu cụ thể và chiều hướng biến động mong đợi (Ví dụ: *"...thì giá trị đơn hàng trung bình AOV sẽ tăng tối thiểu 20%..."*).
3. Thành phần Tiêu chí & Ngưỡng kiểm chứng (Validation Criteria & Measurement Threshold): Xác định nguồn dữ liệu đo lường, thời gian thử nghiệm và mức ngưỡng định lượng để kết luận giả thuyết được chấp nhận hay bị bác bỏ (Ví dụ: *"...được kiểm chứng qua số liệu nhật ký giao dịch POS trong 30 ngày thử nghiệm tại 50 quán đối chứng"*).

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích lý do tại sao không nên tự động loại bỏ các điểm dữ liệu bất thường (Outliers) mà bắt buộc phải phân loại và kiểm tra nguyên nhân nghiệp vụ.

**Câu trả lời:**
Không nên tự động loại bỏ các điểm dữ liệu bất thường vì:
1. Điểm ngoại lai có thể phản ánh cơ hội kinh doanh mới: Trong bán lẻ, những đơn hàng có giá trị cao đột biến thường đại diện cho nhóm khách hàng doanh nghiệp B2B mua số lượng lớn hoặc sự kiện đặc biệt. Nếu tự ý xóa bỏ, doanh nghiệp sẽ đánh mất cơ hội tiếp cận và nhân rộng phân khúc khách hàng tiềm năng này.
2. Điểm ngoại lai có thể là tín hiệu cảnh báo rủi ro hoặc gian lận: Những giao dịch có tỷ lệ chiết khấu bất thường hoặc thời gian phục vụ quá lâu có thể xuất phát từ lỗ hổng quy trình, gian lận nội bộ hoặc sự cố kỹ thuật hạ tầng. Việc giữ lại và cách ly giúp bộ phận kiểm soát nội bộ kịp thời phát hiện và khắc phục điểm nghẽn.
3. Đảm bảo tính trung thực của dữ liệu: Tự ý xóa dữ liệu ngoại lai mà không có căn cứ rõ ràng sẽ làm sai lệch các chỉ số thống kê và đánh mất tính toàn vẹn của dữ liệu phục vụ công tác kiểm toán.

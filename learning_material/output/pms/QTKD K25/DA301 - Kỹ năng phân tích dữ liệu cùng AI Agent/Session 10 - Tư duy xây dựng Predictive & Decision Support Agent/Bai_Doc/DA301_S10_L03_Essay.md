# Lesson 3: Thiết kế Decision Support Skills và đánh giá chất lượng dự báo.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày công thức, đơn vị đo và ý nghĩa thực tiễn của bộ 3 chỉ số đo lường sai số dự báo: MAE, RMSE và MAPE.

**Câu trả lời:**
Bộ 3 chỉ số đo lường sai số dự báo chuẩn:
1. MAE (Mean Absolute Error - Sai số tuyệt đối trung bình):
   - Công thức: MAE bằng tổng các độ lệch tuyệt đối giữa giá trị thực tế và giá trị dự báo chia cho số kỳ quan sát.
   - Đơn vị đo: Cùng đơn vị đo lường với tập dữ liệu gốc (ví dụ: kg, sản phẩm, đồng).
   - Ý nghĩa: Cho biết quy mô sai lệch trung bình của mỗi kỳ dự báo, rất trực quan và dễ giải thích cho đội ngũ quản lý vận hành.
2. RMSE (Root Mean Squared Error - Căn bậc hai sai số bình phương trung bình):
   - Công thức: RMSE bằng căn bậc hai của trung bình cộng các bình phương độ lệch giữa thực tế và dự báo.
   - Đơn vị đo: Cùng đơn vị đo lường với tập dữ liệu gốc.
   - Ý nghĩa: Do lấy bình phương độ lệch nên RMSE phạt rất nặng các kỳ có sai số lớn đột biến, giúp phát hiện các mô hình có độ bất ổn cao hoặc các lần dự báo chệch hướng nghiêm trọng.
3. MAPE (Mean Absolute Percentage Error - Sai số phần trăm tuyệt đối trung bình):
   - Công thức: MAPE bằng trung bình cộng của tỷ lệ phần trăm giữa độ lệch tuyệt đối so với giá trị thực tế của từng kỳ.
   - Đơn vị đo: Phần trăm (%).
   - Ý nghĩa: Cung cấp thước đo tương đối không phụ thuộc vào quy mô đơn vị, cho phép so sánh khách quan chất lượng dự báo giữa các ngành hàng có doanh số rất chênh lệch nhau.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Giải thích Quy tắc Đối chiếu chuẩn cơ sở (Naive Baseline Comparison) và nêu lý do tại sao một mô hình AI Agent phải vượt qua quy tắc này trước khi được phê duyệt vận hành.

**Câu trả lời:**
Giải thích Quy tắc Đối chiếu chuẩn cơ sở (Naive Baseline Comparison):
Quy tắc này quy định rằng bất kỳ một mô hình dự báo nâng cao nào (dù sử dụng học máy hay thuật toán AI Agent phức tạp) đều phải được so sánh trực tiếp với một phương pháp dự báo ngây thơ (Naive Baseline - ví dụ: lấy giá trị thực tế của kỳ liền trước hoặc cùng kỳ chu kỳ trước làm dự báo cho kỳ tiếp theo).
Lý do bắt buộc phải vượt qua quy tắc này:
1. Xác thực giá trị gia tăng thực tế: Doanh nghiệp đầu tư chi phí hạ tầng máy chủ và nhân lực để xây dựng AI Agent, do đó mô hình bắt buộc phải chứng minh được nó tạo ra sai số thấp hơn đáng kể (thường yêu cầu cải thiện tối thiểu 15% - 20%) so với cách làm giản đơn không tốn chi phí.
2. Tránh bẫy phức tạp hóa không hiệu quả: Nếu một mô hình thuật toán phức tạp mà sai số dự báo ngang bằng hoặc thậm chí kém hơn phương pháp Naive thì việc đưa vào vận hành sẽ chỉ làm tăng rủi ro lỗi kỹ thuật, khó bảo trì và lãng phí thời gian tính toán của hệ thống.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân tích sự đánh đổi giữa Chi phí thiếu hàng (Underage Cost) và Chi phí thừa hàng (Overage Cost) trong bài toán hỗ trợ ra quyết định đặt hàng kinh doanh.

**Câu trả lời:**
Sự đánh đổi giữa hai loại chi phí trong bài toán đặt hàng:
1. Chi phí thiếu hàng (Underage Cost - Cu):
   - Xảy ra khi số lượng đặt hàng thấp hơn nhu cầu thực tế của khách hàng.
   - Thiệt hại bao gồm: Lợi nhuận gộp biên bị mất trên từng sản phẩm không có sẵn để bán, làm suy giảm uy tín thương hiệu và nguy cơ khách hàng chuyển dịch sang mua sắm tại đối thủ cạnh tranh.
2. Chi phí thừa hàng (Overage Cost - Co):
   - Xảy ra khi số lượng đặt hàng vượt quá nhu cầu hấp thụ của thị trường.
   - Thiệt hại bao gồm: Chi phí vốn bị đọng trong hàng tồn, chi phí lưu kho bảo quản và đặc biệt là tổn thất tài chính khi phải bán giảm giá xả lỗ hoặc tiêu hủy hoàn toàn đối với các mặt hàng có hạn sử dụng ngắn ngày (thực phẩm tươi sống, hàng thời trang theo mùa).
3. Ý nghĩa trong việc ra quyết định quản trị:
   - Mục tiêu tối ưu không phải là triệt tiêu hoàn toàn sai số mà là tìm điểm cân bằng kinh tế (thường xác định qua tỷ số phục vụ tới hạn Cu / (Cu + Co)).
   - Nếu Cu lớn hơn Co (mặt hàng lãi cao, ít hỏng), doanh nghiệp nên chủ động đặt dư để giữ chân khách; ngược lại nếu Co lớn hơn Cu (hàng tươi sống nhanh hỏng), doanh nghiệp phải ưu tiên sự thận trọng để bảo toàn dòng tiền.

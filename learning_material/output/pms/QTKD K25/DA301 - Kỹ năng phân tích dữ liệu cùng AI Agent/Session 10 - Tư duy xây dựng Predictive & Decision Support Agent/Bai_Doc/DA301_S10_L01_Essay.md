# Lesson 1: Thiết kế Predictive Analytics Workflow và lựa chọn phương pháp dự báo.

### Câu 1: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Trình bày 5 bước trong Quy trình Dự báo kinh doanh bằng AI Agent (Predictive Analytics Workflow) và nêu rõ vai trò của bước Kiểm định sai số trên tập kiểm thử (Backtesting).

**Câu trả lời:**
Quy trình 5 bước Dự báo kinh doanh bằng AI Agent bao gồm:
1. Bước 1 - Xác định mục tiêu, khung thời gian và độ chi tiết: Xác định rõ chỉ số cần dự báo (doanh thu, sản lượng), chân trời dự báo (ngày, tuần, tháng) và cấp độ chi tiết (theo mã hàng, nhóm hàng hoặc cửa hàng).
2. Bước 2 - Chuẩn bị chuỗi thời gian và xử lý bất thường: Làm sạch chuỗi dữ liệu lịch sử, xử lý các ngày bị khuyết thiếu số liệu và gắn nhãn các điểm ngoại lai bất thường do các biến cố ngẫu nhiên.
3. Bước 3 - Phân rã thành phần chuỗi thời gian: Bóc tách chuỗi dữ liệu thành 3 thành phần cấu thành gồm Xu hướng dài hạn (Trend), Tính mùa vụ chu kỳ (Seasonality) và Nhiễu ngẫu nhiên (Residual).
4. Bước 4 - Lựa chọn và thực thi mô hình dự báo: Chọn kỹ thuật toán học phù hợp với đặc thù dữ liệu (SMA/WMA, Làm trơn hàm mũ có mùa vụ, hoặc Hồi quy tuyến tính) và ước lượng các tham số mô hình.
5. Bước 5 - Kiểm định sai số trên tập kiểm thử (Backtesting): Đánh giá chất lượng mô hình trên một tập dữ liệu kiểm thử độc lập (không tham gia vào quá trình xây dựng mô hình).
Vai trò của bước Kiểm định Backtesting: Giúp nhà phân tích đo lường chính xác năng lực dự báo trong điều kiện thực tế, phát hiện và ngăn chặn hiện tượng quá khớp (Overfitting), đảm bảo mô hình chỉ được đưa vào vận hành khi mang lại độ tin cậy vượt trội so với phương pháp dự báo ngây thơ.

### Câu 2: Câu hỏi ôn tập kiến thức
**Câu hỏi:** Phân biệt 3 thành phần cấu thành một chuỗi thời gian kinh doanh (Xu hướng, Tính mùa vụ, Nhiễu ngẫu nhiên) và nêu ý nghĩa của từng thành phần trong ngành bán lẻ.

**Câu trả lời:**
Ba thành phần cấu thành chuỗi thời gian kinh doanh bao gồm:
1. Xu hướng dài hạn (Trend): Là sự chuyển động tăng trưởng hoặc sụt giảm mang tính định hướng xuyên suốt qua thời gian dài. Trong ngành bán lẻ, xu hướng phản ánh sự gia tăng lượng khách hàng trung thành, sự mở rộng mạng lưới phân phối hoặc sự thoái trào tự nhiên của một dòng sản phẩm theo vòng đời.
2. Tính mùa vụ (Seasonality): Là quy luật biến động lặp đi lặp lại có chu kỳ cố định và có thể đo lường trước được (ví dụ: chu kỳ ngày trong tuần, chu kỳ tháng, hoặc chu kỳ lễ Tết). Trong bán lẻ, tính mùa vụ thể hiện rất rõ ở sức mua tăng vọt vào các ngày cuối tuần và các đợt mua sắm giáp Tết Nguyên Đán.
3. Nhiễu ngẫu nhiên (Residual / Irregular): Là các dao động đột biến ngẫu nhiên, không theo quy luật định kỳ và không giải thích được bằng xu hướng dài hạn (ví dụ: một đợt bão lớn làm cửa hàng đóng cửa hoặc sự cố giao thông làm gián đoạn chuỗi cung ứng). Ý nghĩa: Cần tách biệt phần nhiễu để tránh đưa các yếu tố ngẫu nhiên vào công thức dự báo tương lai.

### Câu 3: Câu hỏi ôn tập kiến thức
**Câu hỏi:** So sánh phương pháp Trung bình trượt đơn giản (SMA) và phương pháp Làm trơn hàm mũ kết hợp Chỉ số mùa vụ (Seasonal Index) về ưu điểm, hạn chế và trường hợp áp dụng phù hợp trong doanh nghiệp.

**Câu trả lời:**
So sánh hai phương pháp:
1. Phương pháp Trung bình trượt đơn giản (SMA):
   - Ưu điểm: Cách tính toán đơn giản, trực quan, dễ hiểu đối với nhân sự vận hành và làm phẳng tốt các dao động nhiễu ngắn hạn.
   - Hạn chế: Luôn có độ trễ thời gian so với thực tế và hoàn toàn bất lực trong việc nắm bắt các đỉnh sóng mùa vụ lặp lại định kỳ.
   - Trường hợp áp dụng phù hợp: Thích hợp cho các mặt hàng tiêu dùng thiết yếu có nhu cầu ổn định, ít biến động theo mùa vụ như muối, dầu ăn, đường tinh luyện.
2. Phương pháp Làm trơn hàm mũ kết hợp Chỉ số mùa vụ (Seasonal Index):
   - Ưu điểm: Tự động gán trọng số suy giảm theo hàm mũ cho dữ liệu quá khứ và nắm bắt chính xác các nhịp tăng giảm doanh số theo từng ngày trong tuần hoặc từng tháng trong năm.
   - Hạn chế: Đòi hỏi dữ liệu lịch sử đủ dài (tối thiểu 2 chu kỳ mùa hoàn chỉnh) và quy trình chuẩn hóa chỉ số phức tạp hơn.
   - Trường hợp áp dụng phù hợp: Cực kỳ phù hợp cho các ngành bán lẻ hàng tiêu dùng nhanh, thực phẩm tươi sống, thời trang hoặc dịch vụ ẩm thực nơi sức mua biến động mạnh mẽ theo ngày làm việc và ngày nghỉ cuối tuần.

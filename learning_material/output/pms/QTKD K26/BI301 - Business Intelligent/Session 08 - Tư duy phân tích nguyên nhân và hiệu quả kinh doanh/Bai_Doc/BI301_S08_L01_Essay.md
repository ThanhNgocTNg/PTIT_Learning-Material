# Lesson 1: Phân tích hiệu suất và chênh lệch KPI

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Phân Biệt Chênh Lệch Tuyệt Đối và Chênh Lệch Tương Đối

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày định nghĩa và công thức tính Chênh lệch Tuyệt đối (Absolute Variance) và Chênh lệch Tương đối (Percentage / Relative Variance). Phân tích ý nghĩa của việc kết hợp cả hai chỉ số khi đánh giá hiệu suất của các chi nhánh có quy mô kinh doanh chênh lệch lớn.

**Tiêu chí đánh giá (Rubric):**
- Nêu đúng công thức và định nghĩa của Absolute Variance và Relative Variance: 15 Điểm.
- Phân tích sự cần thiết phải kết hợp cả hai chỉ số để tránh bẫy thiên lệch quy mô: 10 Điểm.
- Văn phong chuẩn mực, ví dụ dễ hiểu: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Định nghĩa và công thức:
1. Chênh lệch Tuyệt đối (Absolute Variance): Là độ lệch bằng số học giữa Kết quả Thực tế (Actual) và Mức Chuẩn đối chiếu (Target hoặc Previous Period):
   `Absolute Variance = Actual - Target` (đơn vị tính cùng với đơn vị của chỉ số, ví dụ: VNĐ, số lượng đơn).
2. Chênh lệch Tương đối (Relative Variance): Là tỷ lệ phần trăm chênh lệch so với mức chuẩn ban đầu:
   `Percentage Variance = (Actual - Target) / Target * 100%` (đơn vị tính là %).

Ý nghĩa của việc kết hợp cả hai chỉ số khi quản lý mạng lưới chi nhánh:
- Bẫy quy mô khi chỉ nhìn Chênh lệch Tương đối: Một chi nhánh nhỏ ở vùng ngoại thành có doanh số mục tiêu là 100 triệu, thực tế đạt 150 triệu, tương ứng mức tăng trưởng phần trăm vượt bậc `+50%`. Trong khi đó, một chi nhánh trung tâm có mục tiêu 10 tỷ, thực tế đạt 10.5 tỷ, chỉ tăng `+5%`. Nếu chỉ nhìn vào %, ban giám đốc sẽ đánh giá chi nhánh nhỏ xuất sắc hơn gấp 10 lần, dù chi nhánh trung tâm đóng góp khoản tiền chênh lệch tuyệt đối lớn gấp 10 lần (+500 triệu so với +50 triệu).
- Bẫy khi chỉ nhìn Chênh lệch Tuyệt đối: Ngược lại, nếu chỉ thưởng theo số tiền tuyệt đối, các chi nhánh nhỏ sẽ không bao giờ có cơ hội được vinh danh, làm suy giảm động lực của đội ngũ ở thị trường mới mở.
Do đó, hệ thống BI chuyên nghiệp luôn đặt hai chỉ số này song song: Dùng Chênh lệch Tuyệt đối để đo lường mức độ tác động lên dòng tiền và bảng cân đối tài chính; dùng Chênh lệch Tương đối để đo lường hiệu quả nỗ lực vận hành trên quy mô tài nguyên được giao.

---

### Câu 2: Mô Hình Phân Rã Hiệu Ứng Sản Lượng và Giá (Volume-Price Mix Variance)

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích bản chất của phương pháp phân rã biến động doanh thu thành hai thành tố: Hiệu ứng Sản lượng (Volume Variance) và Hiệu ứng Giá / Giảm giá (Price / Discount Variance). Trình bày công thức toán học và giải thích vì sao doanh thu tăng nhưng lợi nhuận lại sụt giảm.

**Tiêu chí đánh giá (Rubric):**
- Trình bày chính xác công thức phân rã Volume Variance và Price Variance: 15 Điểm.
- Giải thích sâu sắc tình huống doanh thu tăng nhưng lợi nhuận giảm (bán nhiều nhưng giá rớt hoặc voucher quá sâu): 15 Điểm.
- Lập luận logic, chặt chẽ: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Mô hình Phân rã Biến động Doanh thu (Price-Volume Variance Analysis):
Biến động Doanh thu tổng thể (`Delta Revenue = Revenue_Actual - Revenue_Budget`) bắt nguồn từ hai động lực cơ bản:
1. Hiệu ứng Sản lượng (Volume Variance): Đo lường sự thay đổi doanh thu thuần túy do bán được nhiều hơn hoặc ít hơn số lượng sản phẩm dự kiến, giữ nguyên mức giá kế hoạch:
   `Volume Variance = (Actual_Quantity - Budget_Quantity) * Budget_Price`
2. Hiệu ứng Giá & Chiết khấu (Price Variance): Đo lường sự thay đổi doanh thu thuần túy do sự chênh lệch giữa giá bán thực tế (sau khi trừ khuyến mãi) so với giá kế hoạch, tính trên sản lượng thực tế đã bán:
   `Price Variance = (Actual_Price - Budget_Price) * Actual_Quantity`
Tổng hòa: `Delta Revenue = Volume Variance + Price Variance`.

Tại sao Doanh thu tăng nhưng Lợi nhuận lại sụt giảm?
Hiện tượng này xảy ra phổ biến khi doanh nghiệp rơi vào tình trạng "Bán bia kèm lạc" hoặc lạm dụng khuyến mãi giảm giá quá đà:
- Đội ngũ bán hàng chạy theo chỉ tiêu doanh số bằng cách tung ra các mã giảm giá cực sâu (Ví dụ: Giảm giá 40% giá bán). Động thái này kích thích người tiêu dùng mua hàng ồ ạt, khiến Sản lượng tăng vọt (`Volume Variance` dương rất lớn). Doanh thu gộp tăng lên.
- Tuy nhiên, giá bán thực tế thu về trên mỗi đơn vị sản phẩm lại bị sụt giảm nghiêm trọng (`Price Variance` âm nặng nề).
- Do chi phí giá vốn (COGS) và chi phí vận hành vẫn phát sinh tương ứng theo từng sản phẩm bán ra, doanh thu gia tăng thêm không đủ bù đắp chi phí hàng bán và chi phí khuyến mãi. Kết quả là lợi nhuận gộp và lợi nhuận ròng bị xói mòn nghiêm trọng. Phân tích phân rã Price-Volume giúp ban giám đốc nhìn thấy ngay cái bẫy "bán nhiều nhưng lỗ nặng".

---

### Câu 3: Bóc Tách Sự Cố Doanh Thu Giảm nhưng Đơn Hàng Ổn Định tại ShopeeFood

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Trong Quý 2, nền tảng đặt đồ ăn ShopeeFood đối mặt với hiện tượng nghịch lý: 'Tổng số lượng đơn hàng giao thành công duy trì mức tăng trưởng nhẹ +2%, nhưng Tổng giá trị giao dịch hàng hóa (GMV) lại sụt giảm tới 14%'. Hãy áp dụng tư duy phân tích chênh lệch để phân rã nguyên nhân và đề xuất các góc nhìn dữ liệu cần kiểm tra tiếp.

**Tiêu chí đánh giá (Rubric):**
- Bóc tách đúng bản chất vấn đề nằm ở Giá trị trung bình mỗi đơn hàng (AOV sụt giảm mạnh): 15 Điểm.
- Đưa ra các giả thuyết kinh doanh sát với thị trường giao đồ ăn trực tuyến (hành vi người tiêu dùng, cơ cấu món ăn, chính sách phí sàn): 15 Điểm.
- Đề xuất kế hoạch truy vấn dữ liệu kiểm chứng cụ thể: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Phân rã biến động tại ShopeeFood:
Công thức nền tảng: `GMV = Tổng Số Đơn Hàng (Orders) x Giá Trị Trung Bình Mỗi Đơn Hàng (AOV)`.
Khi Orders tăng `+2%` nhưng GMV lại giảm `-14%`, điều này chứng minh chắc chắn rằng nguyên nhân gốc rễ dẫn đến sự sụt giảm GMV nằm ở sự sụt giảm nghiêm trọng của chỉ số Giá trị trung bình mỗi đơn (AOV giảm xấp xỉ `15.7%`). Khách hàng vẫn đặt đồ ăn đều đặn trên ShopeeFood, nhưng số tiền chi trả cho mỗi lần đặt đã giảm mạnh.

Phân rã sâu tìm kiếm nguyên nhân sụt giảm AOV:
Đội ngũ BI của ShopeeFood cần kiểm tra tiếp 3 chiều dữ liệu trọng yếu:
1. Chiều Cơ cấu món ăn & Nhà hàng (Basket Composition Dimension):
   - Kiểm tra xem khách hàng có xu hướng chuyển dịch từ việc đặt các bữa ăn gia đình / nhóm văn phòng giá trị cao (lẩu, đồ nướng, combo 4-5 người) sang các suất ăn cá nhân giá rẻ (cơm bình dân, bánh mì, trà sữa 1 ly) do thắt chặt chi tiêu trong bối cảnh kinh tế khó khăn hay không.
2. Chiều Hành vi Tách đơn do Chính sách Trợ giá (Free-shipping Policy Dimension):
   - Kiểm tra chính sách khuyến mại vận chuyển gần đây. Nếu ShopeeFood tung ra mã miễn phí vận chuyển không áp dụng giá trị đơn hàng tối thiểu, người dùng sẽ có xu hướng tách một đơn lớn thành 3 đơn nhỏ riêng biệt để tận dụng tối đa voucher của từng quán. Đây là nguyên nhân khiến số lượng đơn hàng tăng ảo nhưng giá trị mỗi đơn bị băm nhỏ.
3. Chiều Cơ cấu Khách hàng (User Cohort Dimension):
   - Phân tích xem nhóm khách hàng chi tiêu lớn (High-spenders) có bị sụt giảm tần suất đặt hàng hay không, trong khi sàn lại thu hút lượng lớn khách hàng học sinh, sinh viên chỉ săn deal 0 đồng.

Hành động quản trị: ShopeeFood cần lập tức điều chỉnh ngưỡng giá trị đơn hàng tối thiểu để được hưởng mã freeship (ví dụ: áp dụng cho đơn từ 80.000 VNĐ trở lên), đồng thời tung các combo ưu đãi cho nhóm để khuyến khích người dùng gộp đơn, nâng AOV trở lại mức kỳ vọng.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

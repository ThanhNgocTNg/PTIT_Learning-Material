# Bài tập về nhà: Sáng tạo mô hình phân quyền điều hành linh hoạt tại Chuỗi Siêu thị WinMart

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S05_L01_BTVN_ST_BT2

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 05 - Các mô hình cơ cấu tổ chức doanh nghiệp phổ biến

- **Lesson:** Lesson 1: Các yếu tố định hình cơ cấu tổ chức doanh nghiệp

- **Mức độ:** Mức 4: Sáng tạo (ST) - Giỏi

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân / Nhóm

## 2. Bối cảnh

Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (thành viên Tập đoàn Masan, vận hành chuỗi siêu thị WinMart và chuỗi cửa hàng tiện lợi WinMart+) là nhà bán lẻ nhu yếu phẩm lớn nhất Việt Nam với hơn 130 siêu thị và gần 3.600 cửa hàng phủ rộng khắp 62 tỉnh thành. Để đảm bảo tính chuẩn mực về giá bán và kiểm soát chi phí mua hàng quy mô lớn, WinMart từ trước đến nay áp dụng cơ chế **Tập quyền cao độ (High Centralization)**: Mọi quyết định nhập loại hàng hóa nào, ký hợp đồng với nhà cung cấp nào, áp dụng chương trình khuyến mãi nào và mức giảm giá rau củ cuối ngày ra sao đều do Hội sở chính tại Hà Nội và TP.HCM độc quyền quyết định.

## 3. Tình huống

Trong vai trò Giám đốc Tái cấu trúc Vận hành Bán lẻ (Retail Operations Restructuring Director), bạn phát hiện ra mô hình tập quyền quan liêu này đang gây tổn thất kinh tế khổng lồ: Tại siêu thị WinMart Đà Lạt, hàng nghìn du khách có nhu cầu mua dâu tây tươi và atiso đặc sản địa phương làm quà nhưng siêu thị không có hàng bán, vì các mặt hàng này không nằm trong danh mục NCC được Hội sở duyệt. Ngược lại, tại các siêu thị miền Tây, các loại rau củ tươi nhập từ kho tổng miền Bắc về bị hư hỏng, héo úa do thời gian vận chuyển dài, nhưng Giám đốc Siêu thị không có quyền tự quyết giảm giá xả hàng trong ngày, dẫn đến tỷ lệ hủy hàng lên tới 18%. Bạn nhận nhiệm vụ thiết kế một Đề án Phân quyền Điều hành Linh hoạt (Smart Decentralization Policy) cho cấp Giám đốc Siêu thị thành viên.

## 4. Dữ liệu / Thông tin đầu vào

Bảng thống kê sự sai lệch và tổn thất do cơ chế tập quyền cứng nhắc tại WinMart:

| Khía cạnh vận hành chuỗi | Cơ chế Tập quyền hiện tại của Hội sở | Thực tế phát sinh tại siêu thị địa phương | Hậu quả tài chính &amp; thị phần |
| --- | --- | --- | --- |
| **Nhập hàng nông sản &amp; Đặc sản địa phương** | 100% nhà cung cấp phải qua Hội sở đàm phán hợp đồng khung, thời gian xét duyệt mất 45 - 60 ngày. | Nông sản tươi ngon tại địa phương có giá rẻ hơn 25% nhưng siêu thị không được phép tự mua trực tiếp từ nhà vườn. | Bỏ lỡ doanh thu mùa vụ; khách hàng chuyển sang mua tại chợ truyền thống và siêu thị Co.opmart. |
| **Quyền quyết định giảm giá rau củ quả cuối ngày** | Phải gửi email xin phê duyệt từ Giám đốc Khối Bán lẻ vùng; thời gian chờ duyệt mất 4 - 6 giờ. | Đến 19h hàng ngày, rau củ tươi bắt đầu xuống mã, cần giảm giá 30% - 50% để xả hàng ngay trong tối. | Khi nhận được email đồng ý thì siêu thị đã đóng cửa; tỷ lệ rau củ phải tiêu hủy vứt bỏ lên tới 18.2%. |
| **Tuyển dụng nhân sự thời vụ và ca kíp** | Phòng Nhân sự Hội sở trực tiếp phỏng vấn và duyệt lương cho cả nhân viên thu ngân và bảo vệ. | Vào dịp lễ Tết, khách tăng đột biến 300% nhưng siêu thị thiếu 15 nhân viên đóng gói, không được tự thuê ngoài. | Khách hàng xếp hàng chờ thanh toán 30 phút, bỏ giỏ hàng ra về, đánh giá dịch vụ 1 sao trên mạng xã hội. |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ sáng tạo chuyên sâu sau:

### Nhiệm vụ 1: Mổ xẻ 03 nghịch lý của sự Tập quyền quan liêu trong ngành bán lẻ

Phân tích tại sao mô hình tập quyền tuyệt đối chỉ phù hợp với các sản phẩm đóng hộp công nghiệp có hạn sử dụng dài, và tại sao nó lại trở thành sự cố nghiêm trọng đối với nhóm hàng tươi sống (Fresh Food) đòi hỏi tốc độ xử lý tính theo từng giờ.

### Nhiệm vụ 2: Thiết kế Chính sách "Phân quyền Cục bộ Thông minh" (Smart Local Empowerment)

Sáng tạo cơ chế phân quyền cho Giám đốc Siêu thị WinMart:

- Trao quyền tự chủ ngân sách mua hàng địa phương (Local Procurement Quota): Cho phép Giám đốc siêu thị tự ký hợp đồng với nông dân/HTX địa phương cho tối đa 20% danh mục nông sản tươi sống đạt chuẩn VietGAP.

- Trao quyền linh hoạt giá xả hàng cuối ngày (Dynamic Markdown): Trao quyền cho Trưởng ca tự động kích hoạt mức giảm giá từ 20% đến 50% sau 19h30 qua ứng dụng POS mà không cần chờ duyệt.

### Nhiệm vụ 3: Thiết kế Hạn mức Phân quyền Tài chính và Nhân sự cho Giám đốc Siêu thị

Xây dựng bảng khung phân quyền chi tiết về thẩm quyền duyệt chi phí sửa chữa cơ sở vật chất khẩn cấp (dưới 20 triệu VNĐ) và quyền chủ động ký hợp đồng nhân viên thời vụ mùa cao điểm lễ Tết trong hạn mức quỹ lương đã duyệt.

### Nhiệm vụ 4: Xây dựng cơ chế kiểm soát rủi ro phân quyền bằng công nghệ số

Để ngăn chặn tình trạng Giám đốc siêu thị lạm quyền hoặc thông đồng với nhà cung cấp địa phương để trục lợi, hãy thiết kế 02 công cụ kiểm soát từ xa: Ứng dụng quản trị ERP kiểm tra đối soát giá mua so với giá thị trường và quy trình kiểm toán nội bộ đột xuất.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Đề án phân quyền điều hành chuỗi siêu thị bán lẻ (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Luận cứ phân tích mặt trái của tập quyền đối với ngành hàng thực phẩm tươi sống.

- Bản thiết kế chính sách Phân quyền Nông sản địa phương và Cơ chế giảm giá động.

- Khung hạn mức phân quyền tài chính, nhân sự cho Giám đốc Siêu thị.

- Hệ thống kiểm soát rủi ro phân quyền trên nền tảng ERP và kiểm toán hậu kiểm.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Thấu cảm thực tiễn ngành bán lẻ và tư duy tổ chức nhạy bén (2.5 điểm)**

Nhận diện đúng: Bán lẻ là "cuộc chiến của các chi tiết tại điểm bán" (Retail is Detail), tập quyền quá mức sẽ làm đứt gãy sự nhạy bén với khách hàng địa phương (1.25 điểm).

- Phân tích sâu sắc bài toán chi phí hủy hàng tươi sống ăn mòn biên lợi nhuận mỏng của siêu thị (1.25 điểm).

- **Tiêu chí 2: Tính sáng tạo của giải pháp phân quyền giảm giá động (2.5 điểm)**

Thiết kế chính sách giảm giá linh hoạt (Dynamic Pricing) theo khung giờ khoa học, biến lượng rau củ sắp hỏng thành doanh thu thu hồi vốn (1.5 điểm).

- Cắt giảm tỷ lệ hủy hàng từ 18.2% xuống dưới mức tiêu chuẩn ngành 4.5% (1.0 điểm).

- **Tiêu chí 3: Bản thiết kế hạn mức trao quyền rõ ràng và khả thi (2.5 điểm)**

Thiết lập công thức tỷ lệ danh mục 80/20: 80% hàng hóa công nghiệp do Hội sở mua chung để hưởng chiết khấu quy mô, 20% nông sản tươi sống do địa phương tự chủ (1.5 điểm).

- Trao quyền tuyển dụng thời vụ linh hoạt giải quyết dứt điểm điểm nghẽn thanh toán dịp lễ Tết (1.0 điểm).

- **Tiêu chí 4: Hệ thống kiểm soát rủi ro phân quyền chặt chẽ (2.5 điểm)**

Ứng dụng thuật toán so sánh giá mua địa phương với giá bình quân thị trường; nếu chênh lệch quá 5% hệ thống sẽ tự động khóa và cảnh báo kiểm toán (1.5 điểm).

- Duy trì trách nhiệm giải trình cá nhân của Giám đốc Siêu thị gắn liền với chỉ số P&amp;L của điểm bán (1.0 điểm).
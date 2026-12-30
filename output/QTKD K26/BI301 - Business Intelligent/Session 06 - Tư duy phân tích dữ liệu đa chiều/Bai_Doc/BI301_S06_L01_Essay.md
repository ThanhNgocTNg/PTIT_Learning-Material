# Lesson 1: Phân tích dữ liệu theo nhiều chiều

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Khái Niệm Khối Dữ Liệu Đa Chiều (OLAP Cube)

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày định nghĩa Khối dữ liệu đa chiều (OLAP Cube). Nêu rõ bản chất của các Chiều phân tích (Dimensions), Cấp bậc phân cấp (Hierarchies) và Độ đo (Measures) trong kiến trúc khối OLAP.

**Tiêu chí đánh giá (Rubric):**
- Định nghĩa chuẩn xác khối OLAP Cube: 10 Điểm.
- Phân tích chi tiết 3 thành phần: Dimensions, Hierarchies, Measures: 15 Điểm.
- Văn phong học thuật, diễn đạt chính xác: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Khối dữ liệu đa chiều (OLAP Cube - Online Analytical Processing Cube) là một cấu trúc dữ liệu đa hướng được thiết kế để tối ưu hóa việc phân tích nhanh chóng và linh hoạt các khối lượng dữ liệu khổng lồ. Thay vì nhìn dữ liệu dưới dạng bảng phẳng hai chiều (Dòng và Cột) truyền thống, khối OLAP tổ chức dữ liệu thành một khối không gian N-chiều (Hypercube).

Ba thành phần cấu trúc căn bản của khối OLAP:
1. Chiều phân tích (Dimensions): Là các trục tọa độ định tính mô tả bối cảnh kinh doanh của dữ liệu, trả lời các câu hỏi Ai, Cái gì, Ở đâu, Khi nào. Ví dụ: Chiều Thời gian, Chiều Sản phẩm, Chiều Khu vực địa lý, Chiều Kênh bán hàng.
2. Cấp bậc phân cấp (Hierarchies): Là cấu trúc thứ bậc có tính chất gộp nhóm từ chi tiết lên tổng quan bên trong một Chiều phân tích.
   - Ví dụ Chiều Thời gian: Ngày -> Tháng -> Quý -> Năm.
   - Ví dụ Chiều Địa lý: Cửa hàng -> Quận/Huyện -> Tỉnh/Thành phố -> Vùng miền.
   - Cấp bậc phân cấp là nền tảng để thực hiện các thao tác mở rộng hoặc thu gọn dữ liệu.
3. Độ đo (Measures / Facts): Là các giá trị số học định lượng nằm tại các giao điểm của các chiều phân tích (Cell values). Đây là các chỉ số hiệu suất mà doanh nghiệp muốn theo dõi (ví dụ: Doanh thu bán lẻ, Số lượng máy bán ra, Biên lợi nhuận gộp).

---

### Câu 2: So Sánh Ba Kiến Trúc ROLAP, MOLAP và HOLAP

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích sự khác biệt về mặt kiến trúc, cơ chế lưu trữ và hiệu năng truy vấn giữa ba mô hình OLAP: ROLAP (Relational OLAP), MOLAP (Multidimensional OLAP) và HOLAP (Hybrid OLAP). Doanh nghiệp nên cân nhắc các yếu tố nào khi lựa chọn giữa ROLAP và MOLAP?

**Tiêu chí đánh giá (Rubric):**
- So sánh chi tiết cơ chế hoạt động của ROLAP, MOLAP và HOLAP: 15 Điểm.
- Phân tích ưu và nhược điểm về tốc độ truy vấn, dung lượng đĩa và thời gian tải dữ liệu: 15 Điểm.
- Đưa ra khuyến nghị lựa chọn công nghệ phù hợp: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Sự khác biệt căn bản giữa 3 mô hình xử lý phân tích đa chiều:
1. ROLAP (Relational OLAP):
   - Cơ chế: Dữ liệu được lưu trữ nguyên bản trong các bảng cơ sở dữ liệu quan hệ (RDBMS) theo mô hình Star Schema hoặc Snowflake Schema. Khi người dùng thực hiện thao tác phân tích, hệ thống sẽ sinh ra các câu lệnh SQL phức tạp để truy vấn trực tiếp vào cơ sở dữ liệu quan hệ.
   - Ưu điểm: Khả năng mở rộng quy mô dữ liệu rất lớn (hàng Terabyte/Petabyte), không tốn thời gian tiền xử lý khối trước.
   - Nhược điểm: Tốc độ phản hồi truy vấn có thể bị chậm khi quét hàng trăm triệu dòng dữ liệu.
2. MOLAP (Multidimensional OLAP):
   - Cơ chế: Dữ liệu được trích xuất từ nguồn và tính toán sẵn (Pre-aggregated), sau đó lưu trữ trong các mảng đa chiều chuyên biệt (Proprietary Array-based Storage).
   - Ưu điểm: Tốc độ phản hồi truy vấn cực nhanh (tính bằng mili-giây) vì mọi chỉ số giao điểm giữa các chiều đã được tính toán sẵn từ trước.
   - Nhược điểm: Thời gian nạp và xử lý khối (Cube Processing) kéo dài; bị giới hạn về dung lượng và dễ phát sinh hiện tượng dữ liệu ma trận thưa (Data Sparsity).
3. HOLAP (Hybrid OLAP):
   - Cơ chế: Kết hợp ưu thế của cả hai mô hình. Dữ liệu chi tiết mức độ thấp nhất (Detailed Data) vẫn lưu ở cơ sở dữ liệu quan hệ ROLAP, trong khi các cấp độ tổng hợp cấp cao (Aggregations) được tính sẵn và nạp vào bộ nhớ MOLAP.

Tiêu chí lựa chọn: Nếu doanh nghiệp có khối lượng dữ liệu khổng lồ thay đổi liên tục theo thời gian thực và đòi hỏi phân tích tới từng dòng giao dịch chi tiết, ROLAP là lựa chọn phù hợp. Ngược lại, nếu doanh nghiệp cần xây dựng các Dashboard điều hành với độ trễ thấp và các chiều phân tích tương đối cố định cho ban giám đốc, MOLAP là lựa chọn vượt trội.

---

### Câu 3: Khắc Phục Hiện Tượng Bù Trừ Dữ Liệu tại Hệ Thống FPT Shop

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Chuỗi bán lẻ công nghệ FPT Shop ghi nhận báo cáo tổng thể: 'Doanh thu toàn quốc trong tháng 9 tăng trưởng 8% so với tháng trước'. Tuy nhiên, khi phân tích đa chiều theo Khu vực và Dòng sản phẩm, đội ngũ BI phát hiện ra những rủi ro nghiêm trọng đang bị che khuất. Hãy phân tích cơ chế của hiện tượng 'Bù trừ số liệu' (Aggregation Camouflage) và cách tư duy đa chiều giúp ban lãnh đạo nhận diện rủi ro.

**Tiêu chí đánh giá (Rubric):**
- Giải thích bản chất hiện tượng bù trừ số liệu khi nhìn ở cấp độ vĩ mô: 15 Điểm.
- Phân tích tình huống thực tế của FPT Shop khi bóc tách đa chiều (ví dụ: dòng iPhone mới bù trừ cho sự sụt giảm của dòng Laptop văn phòng và sự chênh lệch giữa các vùng miền): 15 Điểm.
- Rút ra bài học quản trị cho giám đốc bán lẻ: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Bản chất của Hiện tượng Bù trừ số liệu (Aggregation Camouflage / Bẫy số trung bình):
Khi dữ liệu được gộp chung ở cấp độ tổng thể toàn quốc, sự tăng trưởng vượt bậc của một nhóm sản phẩm đột phá có thể che giấu hoàn toàn sự suy thoái nghiêm trọng của các ngành hàng cốt lõi còn lại. Số liệu tổng kết 8% tạo ra ảo tưởng rằng mọi hoạt động đều đang tiến triển thuận lợi.

Phân tích đa chiều tại FPT Shop:
Khi đội ngũ BI bóc tách khối dữ liệu theo 2 chiều kết hợp: Chiều Dòng Sản Phẩm x Chiều Khu Vực:
- Chiều Sản phẩm: Mức tăng 8% toàn hệ thống thực chất được kéo lên nhờ sự bùng nổ của đợt mở bán dòng iPhone thế hệ mới tại chuỗi F.Studio (doanh số iPhone tăng tới 45%). Ngược lại, ngành hàng Laptop văn phòng và máy tính bảng học tập lại sụt giảm tới 22% do đã qua mùa tựu trường.
- Chiều Khu vực: Doanh số tại Hà Nội và TP.HCM tăng trưởng mạnh 18% nhờ tập trung lượng khách hàng có thu nhập cao mua sắm thiết bị cao cấp; trong khi hơn 300 cửa hàng tại khu vực tỉnh lẻ sụt giảm doanh số 12% do sức mua tiêu dùng đại chúng suy yếu.

Tác động quản trị:
Nếu ban lãnh đạo chỉ nhìn vào con số tăng trưởng 8% mà vội vàng thưởng chung và tiếp tục nhập thêm hàng hóa ồ ạt, FPT Shop sẽ đối mặt với rủi ro tồn kho khổng lồ đối với nhóm Laptop và thiết bị tầm trung tại các chi nhánh tỉnh. Nhờ phân tích dữ liệu đa chiều, ban giám đốc đã kịp thời điều phối lại cơ cấu hàng hóa: Thu hẹp hạn mức nhập Laptop, tập trung dồn nguồn lực tiếp thị cho các sản phẩm công nghệ chủ lực tại các thành phố lớn và triển khai chương trình kích cầu trả góp 0% tại các tỉnh.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

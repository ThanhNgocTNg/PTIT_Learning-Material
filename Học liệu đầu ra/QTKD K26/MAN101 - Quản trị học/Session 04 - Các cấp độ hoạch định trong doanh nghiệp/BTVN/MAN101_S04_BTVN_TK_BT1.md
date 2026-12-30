# Bài tập về nhà: Thiết kế cơ chế phân bổ thác đổ mục tiêu MBO Cascading tại Công ty Cổ phần Di chuyển Xanh và Thông minh (GSM - Xanh SM)

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S04_L01_BTVN_TK_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 04 - Các cấp độ hoạch định trong doanh nghiệp

- **Lesson:** Lesson 2: Các công cụ hỗ trợ hoạch định

- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân / Nhóm

## 2. Bối cảnh

Công ty Cổ phần Di chuyển Xanh và Thông minh (GSM - vận hành dịch vụ taxi thuần điện Xanh SM) là doanh nghiệp dịch vụ gọi xe phát triển với tốc độ kỷ lục tại Việt Nam và khu vực. Để đạt được mục tiêu chiến lược phủ sóng 100% taxi điện trên toàn quốc và mở rộng sang các nước Đông Nam Á, Ban Lãnh đạo áp dụng mô hình Quản trị theo Mục tiêu phân bổ theo cơ chế thác đổ (MBO Cascading Architecture). Cơ chế này đảm bảo mục tiêu cấp tập đoàn được phân rã một cách khoa học, xuyên suốt từ Ban Giám đốc xuống Khối, Phòng ban, Đội xe và từng Tài xế đối tác.

## 3. Tình huống

Trong vai trò Giám đốc Kiến trúc Quản trị Chiến lược &amp; Hiệu suất (Chief Performance Officer) của GSM, bạn nhận trọng trách thiết kế trọn bộ: Kiến trúc phân bổ thác đổ mục tiêu (MBO Cascading Framework) cho năm 2026. Mục tiêu chiến lược cấp công ty (Company Strategic Objective) do Chủ tịch Hội đồng Quản trị giao là: **"Đạt mốc 100 triệu chuyến xe an toàn, duy trì chỉ số hài lòng dịch vụ 5 sao đạt trên 95% và đưa biên lợi nhuận hoạt động EBITDA toàn hệ thống đạt điểm hòa vốn trong năm 2026"**.

## 4. Dữ liệu / Thông tin đầu vào

Sơ đồ cơ cấu tổ chức 4 cấp quản trị của GSM phục vụ phân bổ thác đổ mục tiêu:

| Cấp bậc quản trị | Đơn vị / Chức danh chịu trách nhiệm | Phạm vi trách nhiệm chính trong chuỗi giá trị |
| --- | --- | --- |
| **Cấp 1: Cấp Công ty (Company Level)** | Tổng Giám đốc (CEO) | Chịu trách nhiệm toàn diện về Doanh thu, Lợi nhuận EBITDA, và Hình ảnh thương hiệu dịch vụ taxi điện 5 sao toàn quốc. |
| **Cấp 2: Cấp Khối Chức năng (Functional Level)** | Giám đốc Khối Vận hành Đội xe (Fleet Operations) &amp; Giám đốc Khối Công nghệ App (Product &amp; Tech) | Khối Vận hành: Quản lý 50.000 xe taxi điện và 70.000 tài xế. Khối Công nghệ: Duy trì hệ thống server app gọi xe và thuật toán ghép cuốc. |
| **Cấp 3: Cấp Phòng / Đội xe Khu vực (Department Level)** | Trưởng phòng Điều hành Taxi Khu vực Hà Nội &amp; TP.HCM | Trực tiếp điều phối mạng lưới trạm sạc, phân ca làm việc, tỷ lệ xe hoạt động (On-road Ratio) và kiểm soát chất lượng phục vụ. |
| **Cấp 4: Cấp Cơ sở / Cá nhân (Individual Level)** | Đội trưởng Đội xe (Fleet Captain) &amp; Từng Tài xế taxi Xanh SM | Trực tiếp thực thi chuyến xe đón trả khách, thái độ phục vụ khách hàng, tuân thủ quy tắc ứng xử mở cửa chào hỏi khách. |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ thiết kế chuyên sâu sau:

### Nhiệm vụ 1: Thiết kế Sơ đồ Cây Thác đổ Mục tiêu (MBO Cascading Tree)

Vẽ sơ đồ hoặc mô tả cấu trúc phân rã mục tiêu xuyên suốt 4 tầng nấc (Cấp công ty -&gt; Cấp Khối -&gt; Cấp Phòng/Khu vực -&gt; Cấp Cá nhân tài xế); chỉ rõ mũi tên chuyển giao mục tiêu đảm bảo nguyên tắc: Mục tiêu của cấp dưới là phương tiện thực thi mục tiêu của cấp trên.

### Nhiệm vụ 2: Thiết kế Ma trận phân rã chỉ số SMART cho từng cấp bậc

Lập bảng ma trận phân rã chi tiết mục tiêu cấp công ty "100 triệu chuyến xe an toàn và CSAT &gt; 95%" thành các chỉ số SMART cụ thể tương ứng cho cả 4 cấp quản trị đã nêu ở bảng dữ liệu.

### Nhiệm vụ 3: Thiết kế cơ chế điều chỉnh và phản hồi ngược từ dưới lên (Bottom-up Feedback Loop)

Để tránh bẫy áp đặt cơ học một chiều, hãy thiết kế quy trình phản hồi ngược: Nếu các đội xe khu vực phản ánh hạ tầng trạm sạc bị quá tải vào giờ cao điểm khiến tỷ lệ hủy chuyến tăng, quy trình MBO sẽ điều chỉnh mục tiêu và điều phối xe như thế nào?

### Nhiệm vụ 4: Xây dựng hệ thống khen thưởng và chế tài gắn liền kết quả MBO

Thiết kế chính sách đãi ngộ kết hợp: Thưởng hiệu suất tài xế đạt chuẩn 5 sao (sao vàng chất lượng), cơ chế thăng cấp từ Tài xế lên Đội phó/Đội trưởng, và chế tài đào tạo lại đối với các trường hợp vi phạm quy tắc ứng xử dịch vụ.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản hồ sơ thiết kế kiến trúc MBO Cascading hoàn chỉnh (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Sơ đồ Cây Thác đổ Mục tiêu 4 cấp độ quản trị.

- Ma trận phân rã chỉ số SMART chi tiết cho 4 cấp.

- Quy chế phản hồi hai chiều và cơ chế điều chỉnh mục tiêu cuốn chiếu.

- Khung chính sách khen thưởng và chế tài gắn với hiệu suất MBO.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Thiết kế kiến trúc Thác đổ MBO chuẩn mực và liên kết chặt chẽ (2.5 điểm)**

Thể hiện sự nhất quán hoàn hảo: Không có mục tiêu nào của cấp dưới bị lệch pha với mục tiêu tối thượng của cấp công ty (1.5 điểm).

- Trình bày trực quan, phân định rõ ranh giới trách nhiệm giữa các cấp (1.0 điểm).

- **Tiêu chí 2: Thiết lập chỉ số SMART phân rã sắc bén (2.5 điểm)**

Cấp Công ty: 100 triệu chuyến xe, CSAT 95%, EBITDA hòa vốn (0.5 điểm).

- Cấp Khối: Tỷ lệ xe hoạt động On-road &gt; 90%, App không lỗi Crash 99.99%, Thời gian đón khách &lt; 5 phút (0.75 điểm).

- Cấp Khu vực: Phủ kín 100% các điểm nóng giao thông, tỷ lệ xử lý khiếu nại trong 24h &gt; 98% (0.75 điểm).

- Cấp Tài xế: Hoàn thành 22 cuốc xe/ngày, đánh giá trung bình &gt; 4.9 sao, 0 vụ vi phạm an toàn giao thông (0.5 điểm).

- **Tiêu chí 3: Thiết kế vòng lặp phản hồi hai chiều linh hoạt (2.5 điểm)**

Thiết lập quy trình phản hồi ngược từ tài xế lên phòng vận hành qua app nội bộ trong 15 phút (1.25 điểm).

- Cơ chế rà soát và điều chỉnh hạn ngạch cuốc xe theo mùa vụ hoặc điều kiện thời tiết (1.25 điểm).

- **Tiêu chí 4: Tính khả thi của chính sách tưởng thưởng gắn với MBO (2.5 điểm)**

Gắn trực tiếp kết quả MBO với cơ chế thưởng lũy tiến theo tuần và tháng (1.5 điểm).

- Tạo động lực nội tại để tài xế tự giác giữ gìn xe sạch sẽ và chào đón khách lịch thiệp (1.0 điểm).
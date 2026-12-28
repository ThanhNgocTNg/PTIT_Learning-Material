# Lesson 2: Data Visualization và tổ chức thông tin

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Tỷ Lệ Mực Dữ Liệu (Data-Ink Ratio) của Edward Tufte

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày nguyên lý Tỷ lệ Mực Dữ liệu (Data-Ink Ratio) của chuyên gia Edward Tufte. Nêu công thức tính và giải thích khái niệm 'Rác thị giác' (Chartjunk) trên bảng điều khiển.

**Tiêu chí đánh giá (Rubric):**
- Nêu đúng định nghĩa và công thức Data-Ink Ratio của Edward Tufte: 10 Điểm.
- Giải thích bản chất của Data-Ink (Mực dữ liệu) và Non-Data-Ink (Mực thừa): 10 Điểm.
- Định nghĩa Chartjunk và liệt kê 3 ví dụ thực tế về Chartjunk cần loại bỏ: 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Nguyên lý Tỷ lệ Mực Dữ liệu (Data-Ink Ratio) của Edward Tufte:
Edward Tufte - bậc thầy về trực quan hóa dữ liệu - đã khẳng định rằng một thiết kế trực quan xuất sắc là thiết kế truyền tải tối đa lượng thông tin hữu ích với sự tiêu hao tối thiểu lượng mực in (hoặc pixel màn hình).
- Công thức: `Data-Ink Ratio = Lượng mực thể hiện dữ liệu cốt lõi / Tổng lượng mực sử dụng trong biểu đồ`.
- Mục tiêu tối thượng của nhà thiết kế BI là tối đa hóa tỷ lệ Data-Ink Ratio tiệm cận mức 1.0 (100%), bằng cách loại bỏ tất cả những chi tiết thừa thãi không mang lại giá trị gia tăng về mặt nhận thức.

Khái niệm 'Rác thị giác' (Chartjunk):
Chartjunk là thuật ngữ Tufte dùng để chỉ tất cả các yếu tố trang trí thị giác rườm rà, thừa thãi, không trực tiếp hỗ trợ cho việc thấu hiểu dữ liệu, thậm chí còn làm phân tán sự chú ý và bóp méo nhận thức của người xem.
Ba ví dụ kinh điển về Chartjunk trên Dashboard:
1. Biểu đồ hình khối 3D giả lập (3D Charts): Tạo ra góc nhìn xiên làm sai lệch tỷ lệ thể tích thực tế của cột hoặc miếng bánh, khiến người xem không thể so sánh số liệu chính xác.
2. Đường lưới kẻ quá đậm (Heavy Gridlines) và khung viền bao quanh sặc sỡ: Chiếm đoạt sự tập trung thị giác khỏi các thanh dữ liệu chính.
3. Sử dụng quá nhiều màu sắc trang trí không có ý nghĩa phân loại (Rainbow Palette): Dùng màu sắc ngẫu nhiên chỉ để biểu đồ nhìn sặc sỡ mà không gán với quy tắc ngữ nghĩa nào.

---

### Câu 2: Các Nguyên Lý Thị Giác Gestalt trong Bố Cục Dashboard

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích ứng dụng của các Định luật Tâm lý học Thị giác Gestalt (Nguyên lý Gần kề - Proximity, Nguyên lý Tương đồng - Similarity, và Nguyên lý Đóng kín - Enclosure) trong việc sắp xếp bố cục thông tin trên một Dashboard trực quan.

**Tiêu chí đánh giá (Rubric):**
- Giải thích chuẩn xác bản chất của 3 nguyên lý Gestalt: 15 Điểm.
- Phân tích cơ chế não bộ tự động nhóm thông tin dựa trên các quy luật thị giác: 10 Điểm.
- Minh họa cách ứng dụng cụ thể trên giao diện Dashboard quản trị: 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Ứng dụng các nguyên lý tâm lý học thị giác Gestalt trong thiết kế Dashboard:
Não bộ con người có cơ chế tự động tổ chức các kích thích thị giác rời rạc thành các nhóm có ý nghĩa trước khi chúng ta kịp suy nghĩ có ý thức. Áp dụng các nguyên lý Gestalt giúp người dùng đọc hiểu cấu trúc trang báo cáo chỉ trong chớp mắt:
1. Nguyên lý Gần kề (Proximity):
   - Bản chất: Các vật thể nằm ở vị trí gần nhau trong không gian sẽ tự động được não bộ coi là thuộc về cùng một nhóm logic.
   - Ứng dụng: Đặt thẻ số liệu KPI chính (ví dụ: Tổng doanh thu) ngay sát cạnh biểu đồ đường thể hiện xu hướng của chính chỉ số đó, và tạo khoảng cách đệm (White-space) lớn hơn với các nhóm chỉ số khác. Khoảng trống trắng này giúp phân tách các khối nghiệp vụ tự nhiên mà không cần kẻ đường phân cách cứng nhắc.
2. Nguyên lý Tương đồng (Similarity):
   - Bản chất: Các yếu tố có cùng màu sắc, kích thước, hình dạng hoặc kiểu chữ sẽ được nhận thức là có cùng chức năng hoặc cùng mức độ quan trọng.
   - Ứng dụng: Nhất quán về mặt ngữ nghĩa màu sắc trên toàn bộ Dashboard. Ví dụ: Màu xanh lá cây luôn đại diện cho Thực tế vượt chỉ tiêu, màu đỏ luôn đại diện cho Thâm hụt dưới ngưỡng; tất cả các tiêu đề mục đều dùng chung một font chữ và kích thước.
3. Nguyên lý Đóng kín / Bao bọc (Enclosure):
   - Bản chất: Các yếu tố được bao bọc bên trong một đường viền hoặc một mảng màu nền riêng biệt sẽ được não bộ xem là một thực thể độc lập khép kín.
   - Ứng dụng: Sử dụng các thẻ thông tin (Cards) có nền xám nhẹ hoặc đổ bóng vi tế để gom nhóm các chỉ số cùng một mảng hoạt động (ví dụ: Nhóm chỉ số Khách hàng nằm trong một thẻ, Nhóm chỉ số Kho vận nằm trong một thẻ riêng).

---

### Câu 3: Khắc Phục Lỗi Lựa Chọn Biểu Đồ Sai trong Quản Trị Chuỗi Pharmacity

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Một báo cáo nội bộ tại Pharmacity trình bày doanh số của 15 nhóm mặt hàng bằng một Biểu đồ Tròn (Pie Chart) với 15 lát cắt đủ màu sắc sặc sỡ; đồng thời dùng Biểu đồ Cột (Column Chart) có trục Y không bắt đầu từ số 0 để so sánh doanh số giữa các chi nhánh. Hãy chỉ ra các sai lầm nhận thức của 2 cách trực quan hóa này và đề xuất giải pháp thay thế chuẩn mực.

**Tiêu chí đánh giá (Rubric):**
- Chỉ rõ nhược điểm của Pie Chart khi có quá nhiều lát cắt (mắt người khó so sánh góc, nhãn đè nhau): 15 Điểm.
- Phân tích rủi ro bóp méo nhận thức khi trục Y của Column Chart bị cắt cụt (Truncated Y-axis): 15 Điểm.
- Đề xuất biểu đồ thay thế chuẩn mực (Bar Chart nằm ngang, trục Y bắt đầu từ 0): 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Phân tích sai lầm và giải pháp khắc phục:

1. Sai lầm thứ nhất: Sử dụng Biểu đồ Tròn (Pie Chart) cho 15 nhóm mặt hàng:
   - Sai lầm nhận thức: Mắt người có cấu tạo sinh học rất kém trong việc ước lượng và so sánh độ lớn của các góc quạt hoặc diện tích cong. Khi có tới 15 lát cắt, các lát cắt nhỏ sẽ bị bóp nghẹt thành các dải mỏng dính, các nhãn số liệu đè lên nhau gây rối loạn thị giác, và người xem bắt buộc phải liên tục liếc qua lại giữa bảng chú giải màu sắc với hình vẽ.
   - Giải pháp chuẩn mực: Thay thế hoàn toàn bằng Biểu đồ Thanh Nằm Ngang (Horizontal Bar Chart) được sắp xếp thứ tự từ cao xuống thấp (Ranking từ Top 1 đến Top 15). Dạng thanh ngang cho phép mắt người so sánh chiều dài thanh cực kỳ chuẩn xác và có đủ không gian rộng rãi để đọc trọn vẹn tên các nhóm thuốc dài (ví dụ: 'Thực phẩm bảo vệ sức khỏe hệ tim mạch').

2. Sai lầm thứ hai: Biểu đồ Cột có Trục Y không bắt đầu từ số 0 (Truncated Y-axis):
   - Sai lầm nhận thức: Chiều cao của cột trực quan đại diện trực tiếp cho độ lớn của số liệu. Nếu trục Y bị cắt cụt (ví dụ: bắt đầu từ 95 triệu thay vì số 0), một chi nhánh đạt doanh số 105 triệu sẽ có cột cao gấp 3 lần chi nhánh đạt 98 triệu, tạo ra ảo giác thị giác nghiêm trọng rằng chi nhánh kia vượt trội gấp ba lần, trong khi thực tế mức chênh lệch chỉ là khoảng 7%. Điều này bóp méo sự thật và có thể dẫn đến các quyết định khen thưởng - kỷ luật sai lệch.
   - Giải pháp chuẩn mực: Với Biểu đồ Cột hoặc Thanh (Bar/Column Chart), quy tắc bắt buộc không thể thương lượng là Trục tung Y luôn phải bắt đầu từ số 0. Nếu người quản lý muốn tập trung quan sát các biến động nhỏ phần trăm giữa các đơn vị mà không muốn nhìn cột đầy đủ, giải pháp khoa học là sử dụng Biểu đồ Chênh lệch (Variance Chart) thể hiện phần trăm vượt chỉ tiêu so với đường cơ sở (Baseline 0%).

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

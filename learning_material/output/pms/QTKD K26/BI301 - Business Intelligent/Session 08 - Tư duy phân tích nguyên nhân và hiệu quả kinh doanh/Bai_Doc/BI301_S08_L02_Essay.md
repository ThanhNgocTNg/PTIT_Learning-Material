# Lesson 2: Tư duy tìm nguyên nhân

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Kỹ Thuật 5 Whys và Biểu Đồ Xương Cá Ishikawa

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày nguyên lý và phương pháp vận hành của hai công cụ phân tích nguyên nhân gốc rễ kinh điển: Kỹ thuật 5 Whys (5 Câu hỏi Tại sao) của Sakichi Toyoda và Biểu đồ Xương cá (Ishikawa / Fishbone Diagram) theo khung 6M.

**Tiêu chí đánh giá (Rubric):**
- Trình bày đúng bản chất và quy tắc vận hành của kỹ thuật 5 Whys: 10 Điểm.
- Trình bày cấu trúc và 6 nhánh chuẩn (6M) của Biểu đồ Xương cá: 15 Điểm.
- Diễn đạt khoa học, chuẩn mực: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Hai công cụ phân tích nguyên nhân gốc rễ kinh điển:
1. Kỹ thuật 5 Whys (5 Câu hỏi Tại sao):
   - Bản chất: Là phương pháp truy vấn lặp đi lặp lại câu hỏi "Tại sao?" (thường là 5 lần) để bóc tách dần các lớp triệu chứng bề ngoài, vượt qua các lời giải thích cảm tính để chạm đến nguyên nhân cốt lõi sâu nhất nằm ở cấp độ hệ thống hoặc quy trình.
   - Nguyên tắc: Không dừng lại ở việc đổ lỗi cho cá nhân; mỗi câu trả lời phải là tiền đề nhân quả trực tiếp cho câu hỏi tiếp theo; câu trả lời cuối cùng phải chỉ ra được lỗi trong thiết kế chính sách, quy trình hoặc hạ tầng công nghệ.
2. Biểu đồ Xương cá Ishikawa (Fishbone Diagram):
   - Bản chất: Là công cụ trực quan hóa có cấu trúc giúp phân loại và liệt kê toàn diện tất cả các nguyên nhân tiềm ẩn dẫn đến một kết quả hoặc sự cố bất lợi cụ thể (được đặt ở Đầu cá).
   - Khung 6M kinh điển phân loại các nhánh xương chính:
     - Manpower (Con người): Kỹ năng, thái độ, sự thiếu hụt đào tạo của nhân sự.
     - Machine (Máy móc / Công nghệ): Lỗi phần cứng, phần mềm, độ trễ hệ thống, máy chủ quá tải.
     - Method (Phương pháp / Quy trình): Các bước thao tác rườm rà, thiếu tiêu chuẩn vận hành SOP.
     - Material (Nguyên vật liệu / Dữ liệu): Chất lượng hàng hóa đầu vào, dữ liệu bị sai lệch.
     - Measurement (Đo lường): Các chỉ số KPI thiết lập sai lệch, công cụ đo thiếu chính xác.
     - Milieu / Mother Nature (Môi trường): Yếu tố thời tiết, thị trường, đối thủ cạnh tranh, pháp lý.

---

### Câu 2: Ma Trận Phân Tích Nguyên Nhân Gốc Rễ (RCA Matrix)

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích cấu trúc và vai trò của Ma trận Phân tích Nguyên nhân Gốc rễ (RCA Matrix). Làm thế nào một nhà phân tích BI có thể dùng dữ liệu định lượng để chứng minh một nguyên nhân là Căn nguyên thực sự (Root Cause) chứ không phải là một Sự trùng hợp ngẫu nhiên (Spurious Correlation)?

**Tiêu chí đánh giá (Rubric):**
- Trình bày cấu trúc các cột của Ma trận RCA: 10 Điểm.
- Phân biệt rõ giữa Tương quan (Correlation) và Nhân quả thực chất (Causation) bằng dữ liệu: 15 Điểm.
- Nêu các phương pháp kiểm chứng (kiểm định độ trễ thời gian, biến kiểm soát, can thiệp thực nghiệm): 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Cấu trúc và vai trò của Ma trận RCA (Root Cause Analysis Matrix):
Ma trận RCA là bảng tổng hợp có cấu trúc gồm các cột: `Sự cố quan sát (Symptom) -> Giả thuyết nguyên nhân (Hypothesis) -> Căn cứ dữ liệu kiểm chứng (Data Evidence) -> Mức độ tác động đo lường được (Impact Score) -> Biện pháp khắc phục hệ thống (Systemic Action) -> Người chịu trách nhiệm (Owner)`. Ma trận này giúp chuyển hóa các buổi thảo luận cảm tính thành một quy trình thẩm định dữ liệu có căn cứ.

Phương pháp chứng minh Căn nguyên thực sự bằng dữ liệu, tránh bẫy Tương quan ảo:
Trong thống kê, hai biến số có thể biến thiên cùng chiều nhưng không hề có mối quan hệ nhân quả (ví dụ: số lượng kem bán ra tăng cùng lúc với số vụ chết đuối tăng - thực chất cả hai đều do thời tiết mùa hè nắng nóng chi phối). Để chứng minh một biến X là Root Cause của biến Y:
1. Kiểm tra Tính trước sau về Thời gian (Temporal Precedence): Biến cố X phải luôn xuất hiện trước khi sự cố Y xảy ra. Nếu lỗi cập nhật app diễn ra lúc 10h và tỷ lệ hủy đơn bắt đầu tăng từ 10h05, điều kiện thời gian được thỏa mãn.
2. Kiểm tra với Biến Kiểm soát (Controlling for Confounders): Tách riêng tác động của các yếu tố ngoại cảnh (như mưa bão, ngày lễ) để xem khi cố định các yếu tố này thì mối liên hệ giữa X và Y có còn tồn tại không.
3. Kiểm tra bằng Can thiệp Thực nghiệm (Intervention / Counterfactual Test): Nếu chúng ta loại bỏ X (hoặc sửa lỗi X), thì hiện tượng Y có biến mất hay không? Nếu vá lỗi hệ thống và tỷ lệ hủy đơn lập tức quay về mức chuẩn, đây chính là bằng chứng xác thực về mối quan hệ nhân quả.

---

### Câu 3: Áp Dụng 5 Whys Giải Quyết Sự Cố Tỷ Lệ Hủy Đơn Tăng tại ShopeeFood

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Tại một quận trọng điểm, hệ thống ShopeeFood ghi nhận: 'Tỷ lệ khách hàng bấm hủy đơn món ăn vào giờ ăn trưa tăng vọt lên 18% (so với mức trung bình 3.5%)'. Hãy xây dựng một chuỗi phân tích 5 Whys liên hoàn dựa trên dữ liệu thực tế để tìm ra nguyên nhân gốc rễ và đề xuất giải pháp quy trình/công nghệ.

**Tiêu chí đánh giá (Rubric):**
- Xây dựng đủ 5 bước hỏi-đáp liên hoàn theo đúng logic nhân quả: 15 Điểm.
- Từng bước đi từ triệu chứng bề mặt đến lỗi quy trình/thuật toán phân bổ: 15 Điểm.
- Đề xuất giải pháp khắc phục triệt để ở cấp độ hệ thống: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Chuỗi phân tích 5 Whys xử lý sự cố tỷ lệ hủy đơn trưa tăng vọt tại ShopeeFood:

- Tại sao 1: Tại sao tỷ lệ hủy đơn của khách hàng giờ ăn trưa tăng vọt lên 18%?
  -> Dữ liệu log ứng dụng ghi nhận: 85% khách hàng chọn lý do "Thời gian chờ tài xế đến giao quá lâu, vượt quá 45 phút hiển thị dự kiến".
- Tại sao 2: Tại sao thời gian giao hàng thực tế lại vượt quá 45 phút?
  -> Dữ liệu GPS hành trình chỉ ra: Tài xế mất trung bình 28 phút đứng chờ tại quán để nhận món (Kitchen Wait Time), trong khi thời gian chạy xe trên đường chỉ mất 12 phút.
- Tại sao 3: Tại sao tài xế phải đứng chờ tại quán quá lâu trong giờ trưa?
  -> Báo cáo thiết bị quán ăn cho thấy: Các nhà hàng đối tác bị quá tải đơn dồn dập vào khung giờ 11h45 - 12h15, nhân viên bếp không kịp chế biến món theo thứ tự.
- Tại sao 4: Tại sao các nhà hàng bị quá tải đơn mà ứng dụng vẫn liên tục bắn thêm đơn mới vào quán?
  -> Do thuật toán tiếp nhận đơn hàng của hệ thống ShopeeFood Merchant tự động xác nhận đơn (Auto-accept) mà không có cơ chế tính toán năng lực phục vụ tối đa (Kitchen Capacity Limit) theo thời gian thực của bếp.
- Tại sao 5: Tại sao thuật toán không tính toán năng lực phục vụ thực tế của bếp? (CĂN NGUYÊN GỐC RỄ)
  -> Do hệ thống điều phối của ShopeeFood chỉ gán tài xế dựa trên khoảng cách địa lý gần nhất mà thiếu tính năng thông minh "Dự báo thời gian bếp nấu xong (Prep-time Estimation)" tích hợp với cảm biến tải đơn của quán, dẫn đến việc gọi tài xế đến quá sớm khi quán chưa kịp chuẩn bị món.

Giải pháp can thiệp hệ thống:
1. Nâng cấp Thuật toán Điều phối Thông minh (Smart Dispatching): Hệ thống tự động tính toán thời gian nấu dự kiến dựa trên số lượng món và số lượng đơn đang chờ tại bếp. Chỉ phát cuốc xe cho tài xế khi thời gian nấu món còn lại khoảng 5 phút, giải phóng tài xế đi giao các cuốc khác thay vì đứng chờ vô ích.
2. Bổ sung Tính năng Quản trị Tải cho Nhà hàng: Cho phép nhà hàng bật chế độ "Quán đang bận" để tự động kéo dài thời gian cam kết giao hàng trên app của khách thêm 15 phút, giúp điều tiết kỳ vọng của khách hàng và ngăn chặn hành vi hủy đơn.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

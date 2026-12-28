# Bài tập về nhà: Thiết kế ma trận quyết định có trọng số lựa chọn địa điểm mở quán The Coffee House

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S09_L03_BTVN_TK_BT2

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 09 - Các mô hình ra quyết định quản trị

- **Lesson:** Lesson 3: Các mô hình ra quyết định phổ biến

- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Chuỗi cửa hàng cà phê The Coffee House đang tái khởi động chiến dịch mở rộng mạng lưới điểm bán sau giai đoạn tái cấu trúc mô hình kinh doanh. Ban Lãnh đạo đặt mục tiêu tìm kiếm và mở một cửa hàng Flagship mới tại một quận trung tâm để gia tăng nhận diện thương hiệu và phục vụ phân khúc khách hàng mục tiêu: Giới trẻ, sinh viên và nhân viên văn phòng có nhu cầu không gian học tập, làm việc sáng tạo.

Sau 1 tháng khảo sát thực địa, Phòng Phát triển Mặt bằng đã chọn lọc được 3 địa điểm tiềm năng:

- **Địa điểm A (Mặt tiền gần cụm các trường Đại học lớn):** Lưu lượng người đi bộ trẻ tuổi qua lại cực kỳ đông đúc; giá thuê ở mức trung bình; tuy nhiên diện tích sàn tương đối hẹp và không có chỗ đỗ ô tô.

- **Địa điểm B (Gian hàng tầng 1 trong Trung tâm Thương mại sầm uất):** Cơ sở vật chất sang trọng, bãi đỗ xe rộng rãi, lưu lượng khách gia đình và mua sắm cuối tuần rất cao; nhưng giá thuê mặt bằng và chi phí quản lý dịch vụ đắt đỏ nhất.

- **Địa điểm C (Nhà phố cổ điển trong ngõ sâu yên tĩnh):** Không gian sân vườn thoáng đạt, giá thuê mặt bằng rất tiết kiệm; tuy nhiên khả năng nhận diện từ mặt đường kém và lưu lượng khách vãng lai tự nhiên rất thấp.

## 3. Tình huống

Sinh viên trong vai trò Giám đốc Phát triển Chuỗi (Head of Expansion) của The Coffee House, phải thiết kế và áp dụng Ma trận Quyết định có Trọng số (Weighted Decision Matrix) để định lượng hóa quá trình ra quyết định, triệt tiêu tính cảm tính chủ quan và lựa chọn địa điểm mở quán tối ưu nhất.

Ma trận quyết định có trọng số là một công cụ ra quyết định định lượng đa tiêu chí (Multi-criteria Decision Analysis), trong đó nhà quản trị xác định các tiêu chí đánh giá cốt lõi, gán trọng số phần trăm phản ánh mức độ ưu tiên chiến lược, chấm điểm từng phương án theo thang đo chuẩn mực và tính tổng điểm có trọng số theo công thức toán học.

## 4. Dữ liệu / Thông tin đầu vào

Bảng tổng hợp tiêu chí đánh giá và thang đo hiện trạng của 3 địa điểm:

| Nhóm tiêu chí đánh giá | Trọng số tiêu chí (W_i) | Địa điểm A: Gần trường Đại học | Địa điểm B: Trong Trung tâm Thương mại | Địa điểm C: Ngõ sâu yên tĩnh |
| --- | --- | --- | --- | --- |
| **1. Chi phí thuê và vận hành mặt bằng** | 20% (0.20) | Mức thuê trung bình: 65 triệu/tháng | Mức thuê rất đắt: 120 triệu/tháng | Mức thuê rất rẻ: 35 triệu/tháng |
| **2. Lưu lượng khách hàng mục tiêu** | 35% (0.35) | Rất đông sinh viên &amp; học sinh | Đông khách mua sắm gia đình | Lưu lượng vãng lai rất thấp |
| **3. Không gian &amp; Trải nghiệm làm việc** | 25% (0.25) | Hẹp, ồn ào vào giờ tan tầm | Hiện đại nhưng thiếu tính riêng tư | Không gian sân vườn lý tưởng, yên tĩnh |
| **4. Thuận tiện giao thông &amp; Chỗ đỗ xe** | 20% (0.20) | Chỉ đỗ được xe máy, hay ùn tắc | Đỗ ô tô, xe máy cực kỳ thuận tiện | Ngõ hẹp, ô tô không vào được |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên môn sau:

### Nhiệm vụ 1: Nhận diện hiện trạng và thiết lập Ma trận quyết định có trọng số

Thiết kế bảng Ma trận Quyết định có Trọng số: Sử dụng thang điểm từ 1 đến 5 (1: Kém nhất, 5: Xuất sắc nhất) để chấm điểm cho cả 3 địa điểm trên từng tiêu chí trong số 4 tiêu chí quản trị đã xác định.

### Nhiệm vụ 2: Lượng hóa tổng điểm có trọng số bằng công thức toán học

Áp dụng công thức tính tổng điểm có trọng số: Tổng điểm = SUM(Điểm_tiêu_chí_i * Trọng_số_tiêu_chí_i). Trình bày chi tiết từng phép nhân và phép cộng cho Địa điểm A, Địa điểm B và Địa điểm C. Xác định địa điểm đạt điểm số cao nhất.

### Nhiệm vụ 3: Đánh giá đánh đổi chiến lược và phân tích độ nhạy trọng số

Phân tích sự đánh đổi chiến lược giữa Địa điểm A (tập trung lưu lượng sinh viên) và Địa điểm B (tập trung hình ảnh sang trọng): Nếu The Coffee House chuyển dịch định vị thương hiệu từ "Cà phê học tập giá hợp lý" sang "Không gian trải nghiệm cao cấp", trọng số của Tiêu chí Không gian và Bãi đỗ xe sẽ thay đổi như thế nào và tác động ra sao đến thứ hạng của Địa điểm B?

### Nhiệm vụ 4: Thiết lập kế hoạch khắc phục nhược điểm cho địa điểm được chọn

Dựa trên địa điểm chiến thắng trong ma trận quyết định, xây dựng kế hoạch 3 điểm nhằm khắc phục các nhược điểm còn tồn tại của địa điểm đó (ví dụ: giải pháp thuê bãi gửi xe phụ trợ, giải pháp cách âm hoặc chiến lược khuyến mãi giờ thấp điểm).

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo thẩm định mặt bằng kinh doanh (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bảng Ma trận quyết định có trọng số hoàn chỉnh kèm điểm số chi tiết.

- Phép tính định lượng chi tiết tổng điểm cho 3 địa điểm.

- Phân tích đánh đổi chiến lược và kiểm tra độ nhạy trọng số.

- Kế hoạch hành động khắc phục điểm yếu của mặt bằng được chọn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Thiết kế cấu trúc Ma trận quyết định chuẩn mực (3.0 điểm)**

Thiết kế bảng ma trận đầy đủ 4 tiêu chí, trọng số chuẩn hóa tổng bằng 100% (0.20 + 0.35 + 0.25 + 0.20 = 1.00) (1.5 điểm).

- Chấm điểm khách quan theo thang 1 - 5 phản ánh sát thực tế mô tả của đề bài cho cả 3 địa điểm (1.5 điểm).

- **Tiêu chí 2: Tính toán chính xác công thức điểm số có trọng số (3.0 điểm)**

Giả định thang điểm hợp lý:

Địa điểm A: Chi phí (3), Lưu lượng (5), Không gian (2), Giao thông (2). Tính đúng: Tổng A = (3 * 0.20) + (5 * 0.35) + (2 * 0.25) + (2 * 0.20) = 0.60 + 1.75 + 0.50 + 0.40 = 3.25 điểm (1.0 điểm).

- Địa điểm B: Chi phí (1), Lưu lượng (4), Không gian (3), Giao thông (5). Tính đúng: Tổng B = (1 * 0.20) + (4 * 0.35) + (3 * 0.25) + (5 * 0.20) = 0.20 + 1.40 + 0.75 + 1.00 = 3.35 điểm (1.0 điểm).

- Địa điểm C: Chi phí (5), Lưu lượng (1), Không gian (5), Giao thông (1). Tính đúng: Tổng C = (5 * 0.20) + (1 * 0.35) + (5 * 0.25) + (1 * 0.20) = 1.00 + 0.35 + 1.25 + 0.20 = 2.80 điểm (0.5 điểm).

- Kết luận và xếp hạng chính xác thứ tự ưu tiên các địa điểm dựa trên kết quả tính toán (0.5 điểm).

- **Tiêu chí 3: Phân tích độ nhạy và đánh đổi chiến lược (2.5 điểm)**

Phân tích sâu sắc sự phụ thuộc của kết quả ma trận vào việc phân bổ trọng số tiêu chí (1.5 điểm).

- Chứng minh được rằng khi thay đổi định vị khách hàng mục tiêu, thứ hạng giữa Địa điểm A và B sẽ đảo chiều (1.0 điểm).

- **Tiêu chí 4: Tính thực tế của giải pháp khắc phục nhược điểm (1.5 điểm)**

Đề xuất được các giải pháp khả thi xử lý điểm nghẽn của mặt bằng chiến thắng (1.0 điểm).

- Không sử dụng từ cấm, định dạng Markdown chuẩn mực (0.5 điểm).
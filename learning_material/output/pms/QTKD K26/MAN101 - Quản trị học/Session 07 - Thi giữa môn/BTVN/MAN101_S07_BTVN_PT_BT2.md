# Bài tập về nhà: Ứng dụng ma trận quyết định có trọng số thẩm định phương án mở rộng mạng lưới phân phối xe điện VinFast

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S07_L01_BTVN_VDNC_BT2

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 07 - Thi giữa môn

- **Lesson:** Lesson 1: Ôn tập và kiểm tra giữa môn

- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC) - Khá

- **Thời gian làm bài dự kiến:** 50 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Giai đoạn đầu thâm nhập thị trường, VinFast áp dụng mô hình phân phối trực tiếp (Direct-to-Consumer - D2C) thông qua hệ thống Showroom do chính hãng sở hữu và vận hành đặt tại các trung tâm thương mại Vincom trên toàn quốc nhằm kiểm soát tuyệt đối chất lượng trải nghiệm của khách hàng. Tuy nhiên, khi chuyển sang giai đoạn phổ cập xe điện đại trà với dải sản phẩm rộng (VF 3, VF 5, VF 6) và mục tiêu chiếm lĩnh thị phần nông thôn lẫn đô thị cấp 2-3, mô hình tự đầu tư Showroom bộc lộ áp lực vốn đầu tư cố định (CAPEX) cực lớn. VinFast quyết định chuyển dịch sang mô hình kết hợp, mở rộng hệ thống đại lý ủy quyền trên toàn quốc.

## 3. Tình huống

Trong vai trò Giám đốc Phát triển Kênh Bán hàng của VinFast, bạn được Hội đồng Quản trị giao chủ trì thẩm định việc lựa chọn giữa ba phương án chiến lược mở rộng mạng lưới phân phối trong 3 năm tới: (Phương án 1) Duy trì 100% Showroom trực thuộc sở hữu của hãng; (Phương án 2) Chuyển đổi 100% sang hệ thống Đại lý ủy quyền tư nhân (Franchised Dealerships); (Phương án 3) Áp dụng mô hình kết hợp (Hybrid): Hãng giữ Showroom cờ đầu (Flagship Showroom) tại các đô thị lớn loại 1, đồng thời hợp tác đại lý ủy quyền tại các tỉnh thành còn lại.

## 4. Dữ liệu / Thông tin đầu vào

Hội đồng Quản trị thống nhất bộ 05 tiêu chí thẩm định với trọng số và thang điểm đánh giá từ 1 đến 10 (10 là tối ưu nhất) cho từng phương án:

| Tiêu chí thẩm định chiến lược | Trọng số (Weight) | Ý nghĩa đánh giá tiêu chí | Phương án 1: 100% Showroom chính hãng | Phương án 2: 100% Đại lý ủy quyền | Phương án 3: Mô hình kết hợp (Hybrid) |
| --- | --- | --- | --- | --- | --- |
| **Chi phí vốn đầu tư ban đầu (CAPEX)** | 25.0% (0.25) | Khả năng tiết kiệm ngân sách đầu tư cơ sở vật chất cho hãng | 4.0 điểm (Rất tốn kém chi phí thuê mặt bằng và nội thất) | 9.0 điểm (Đại lý tự bỏ vốn đầu tư mặt bằng và xây dựng) | 7.5 điểm (Hãng chỉ đầu tư số lượng ít showroom trọng điểm) |
| **Tốc độ phủ sóng thị trường** | 25.0% (0.25) | Tốc độ mở rộng số lượng điểm bán tiếp cận khách hàng | 5.0 điểm (Chậm do phụ thuộc vào tiến độ giải ngân của hãng) | 9.5 điểm (Cực nhanh nhờ tận dụng mặt bằng có sẵn của đối tác) | 8.5 điểm (Kết hợp mở nhanh đại lý và chọn lọc điểm cờ đầu) |
| **Khả năng kiểm soát trải nghiệm khách hàng** | 20.0% (0.20) | Đảm bảo tính chuẩn mực về dịch vụ, giá bán và bảo hành | 9.5 điểm (Kiểm soát 100% theo tiêu chuẩn dịch vụ 5 sao) | 5.5 điểm (Dễ xảy ra hiện tượng chênh giá hoặc dịch vụ không đều) | 8.0 điểm (Giữ chuẩn tại showroom lớn và giám sát chặt đại lý) |
| **Biên lợi nhuận bán hàng ròng** | 15.0% (0.15) | Tỷ lệ lợi nhuận giữ lại sau khi trừ chi phí kênh phân phối | 6.0 điểm (Gánh nặng chi phí vận hành mặt bằng và nhân sự cao) | 7.0 điểm (Chia sẻ hoa hồng cho đại lý nhưng không chịu định phí) | 8.0 điểm (Tối ưu hóa điểm hòa vốn và dòng tiền đại lý) |
| **Tính linh hoạt thích ứng thị trường** | 15.0% (0.15) | Khả năng đóng mở điểm bán hoặc đổi vị trí khi thị trường biến động | 4.5 điểm (Ký hợp đồng thuê dài hạn khó rút lui nhanh) | 8.0 điểm (Chuyển giao rủi ro tồn kho và mặt bằng cho đại lý) | 7.5 điểm (Linh hoạt phân bổ chỉ tiêu và cơ cấu dòng xe) |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên sâu sau:

### Nhiệm vụ 1: Lập ma trận quyết định có trọng số (Weighted Decision Matrix)

Áp dụng công thức tính toán để tính điểm có trọng số của từng tiêu chí và tổng điểm cuối cùng cho cả ba phương án; lập bảng so sánh kết quả tường minh.

### Nhiệm vụ 2: Phân tích kết quả và ra quyết định chiến lược

Dựa trên bảng điểm tổng hợp, kết luận phương án tối ưu nhất; lập luận phân tích vì sao phương án này tạo ra sự cân bằng tốt nhất giữa mục tiêu tài chính (tiết kiệm vốn) và mục tiêu thương hiệu (giữ chuẩn dịch vụ).

### Nhiệm vụ 3: Phân tích độ nhạy (Sensitivity Analysis) của quyết định

Giả định bối cảnh thị trường xảy ra khủng hoảng niềm tin về chất lượng dịch vụ ô tô, Ban Lãnh đạo quyết định nâng trọng số tiêu chí "Khả năng kiểm soát trải nghiệm khách hàng" từ 20.0% lên 40.0% (đồng thời giảm trọng số tiêu chí Tốc độ phủ sóng xuống 15.0% và CAPEX xuống 15.0%). Hãy tính toán lại và kiểm tra xem phương án lựa chọn tối ưu có bị thay đổi hay không.

### Nhiệm vụ 4: Xây dựng cơ chế quản trị rủi ro cho phương án được chọn

Đề xuất 03 biện pháp kiểm soát nghiêm ngặt đối với hệ thống đại lý ủy quyền nhằm ngăn chặn tình trạng bán chênh giá (bán bia kèm lạc) và vi phạm cam kết bảo hành của hãng.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo thẩm định phương án chiến lược (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bảng tính ma trận quyết định có trọng số gốc kèm công thức chi tiết.

- Phân tích lựa chọn phương án tối ưu dựa trên số liệu.

- Bảng kiểm tra độ nhạy (Sensitivity Analysis) trong kịch bản biến động trọng số.

- Bộ quy chế kiểm soát kênh đại lý ủy quyền.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Tính toán ma trận quyết định chính xác tuyệt đối (2.5 điểm)**

Công thức tính: Điểm_phương_án = SUM(Điểm_tiêu_chí_i * Trọng_số_i) (0.5 điểm).

- Tính đúng điểm Phương án 1:

Điểm = (4.0 * 0.25) + (5.0 * 0.25) + (9.5 * 0.20) + (6.0 * 0.15) + (4.5 * 0.15)

- = 1.0 + 1.25 + 1.90 + 0.90 + 0.675 = 5.725 điểm (0.6 điểm).

- Tính đúng điểm Phương án 2:

Điểm = (9.0 * 0.25) + (9.5 * 0.25) + (5.5 * 0.20) + (7.0 * 0.15) + (8.0 * 0.15)

- = 2.25 + 2.375 + 1.10 + 1.05 + 1.20 = 7.975 điểm (0.7 điểm).

- Tính đúng điểm Phương án 3:

Điểm = (7.5 * 0.25) + (8.5 * 0.25) + (8.0 * 0.20) + (8.0 * 0.15) + (7.5 * 0.15)

- = 1.875 + 2.125 + 1.60 + 1.20 + 1.125 = 7.925 điểm (0.7 điểm).

- **Tiêu chí 2: Lập luận ra quyết định và phân tích đánh đổi (2.5 điểm)**

So sánh sát sao giữa PA2 (7.975 điểm) và PA3 (7.925 điểm) - chênh lệch chỉ 0.05 điểm (1.25 điểm).

- Lập luận chọn PA3 là thực tế và bền vững hơn vì chỉ tiêu trải nghiệm khách hàng của PA3 vượt trội (8.0 so với 5.5 của PA2), tránh tổn hại tài sản thương hiệu (1.25 điểm).

- **Tiêu chí 3: Thực hiện phân tích độ nhạy chuẩn xác (2.5 điểm)**

Tính lại điểm với bộ trọng số mới (Kiểm soát 40%, CAPEX 15%, Tốc độ 15%, Biên lợi nhuận 15%, Linh hoạt 15%):

PA1 mới = (4.0*0.15) + (5.0*0.15) + (9.5*0.40) + (6.0*0.15) + (4.5*0.15) = 0.6 + 0.75 + 3.8 + 0.9 + 0.675 = 6.725 điểm (0.75 điểm).

- PA2 mới = (9.0*0.15) + (9.5*0.15) + (5.5*0.40) + (7.0*0.15) + (8.0*0.15) = 1.35 + 1.425 + 2.2 + 1.05 + 1.2 = 7.225 điểm (0.75 điểm).

- PA3 mới = (7.5*0.15) + (8.5*0.15) + (8.0*0.40) + (8.0*0.15) + (7.5*0.15) = 1.125 + 1.275 + 3.2 + 1.2 + 1.125 = 7.925 điểm (0.75 điểm).

- Kết luận: PA3 vươn lên dẫn đầu tuyệt đối khi yếu tố trải nghiệm được đề cao, khẳng định tính vững chắc của mô hình Hybrid (0.25 điểm).

- **Tiêu chí 4: Xây dựng cơ chế kiểm soát đại lý khả thi (2.5 điểm)**

Đề xuất mô hình "Khách hàng bí mật" (Mystery Shopper) và phạt nặng đại lý vi phạm cam kết giá (1.5 điểm).

- Ứng dụng hệ thống DMS (Dealer Management System) kết nối dữ liệu bán hàng thời gian thực với hãng (1.0 điểm).
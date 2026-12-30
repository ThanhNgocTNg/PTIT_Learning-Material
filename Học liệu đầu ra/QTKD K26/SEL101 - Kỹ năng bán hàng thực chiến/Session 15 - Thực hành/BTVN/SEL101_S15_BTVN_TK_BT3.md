# Bài tập về nhà: Thiết kế hệ thống Đánh giá Hiệu quả Chốt sale & Chăm sóc Khách hàng cho Con Cưng

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S15_L01_BTVN_TK_BT3
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 15 - Thực hành
- **Lesson:** Thực hành chốt hợp đồng và chăm sóc khách hàng sau bán
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Con Cưng là chuỗi bán lẻ phục vụ mẹ và bé lớn nhất Việt Nam với hơn 800 cửa hàng trên toàn quốc.

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Kiểm soát Chất lượng Bán lẻ & Dịch vụ Khách hàng Toàn quốc

Khách hàng của chuỗi Con Cưng là các bà mẹ mang thai và nuôi con nhỏ - nhóm đối tượng cực kỳ nhạy cảm về nguồn gốc sản phẩm, hạn sử dụng sữa tã và thái độ phục vụ. Một nhân viên bán hàng tư vấn tốt nhưng chốt đơn vụng về sẽ làm mất đi đơn hàng giá trị cao; một nhân viên giải quyết khiếu nại thiếu tế nhị khi sữa bị vón cục sẽ khiến cả cộng đồng các bà mẹ trên mạng xã hội tẩy chay cửa hàng. Bạn hãy thiết kế một Hệ thống Kiểm toán & Đánh giá Hiệu quả Chốt sale và Chăm sóc Khách hàng Toàn diện (Sales Closing & Retention Audit System) ứng dụng phương pháp Khách hàng bí mật (Mystery Shopper) và phân tích dữ liệu hóa đơn.

## 4. Dữ liệu / Thông tin đầu vào
| Trụ cột kiểm toán chất lượng | Chỉ số đo lường cốt lõi | Phương pháp thu thập dữ liệu | Tiêu chuẩn chất lượng Con Cưng |
| :--- | :--- | :--- | :--- |
| **Trụ cột 1: Kỹ năng chốt đơn & Bán thêm (Closing & Upsell)** | Tỷ lệ giao dịch có mua kèm sản phẩm phụ (Basket Size / Items per Cart) | Dữ liệu hệ thống POS thời gian thực | Bình quân >= 3.5 sản phẩm/hóa đơn; tỷ lệ mua kèm tã + khăn ướt >= 65% |
| **Trụ cột 2: Thái độ phục vụ & Tư vấn dinh dưỡng** | Điểm số đánh giá trải nghiệm thực tế tại quầy | Khách hàng bí mật (Mystery Shopper) ghé thăm định kỳ 2 lần/tháng | Đạt điểm chất lượng >= 90/100 điểm |
| **Trụ cột 3: Xử lý khiếu nại & Đổi trả hàng** | Thời gian giải quyết khiếu nại sản phẩm lỗi và tỷ lệ hài lòng | Báo cáo CRM tổng đài và Zalo Mini App | Giải quyết đổi mới trong 15 phút tại quầy; CSAT sau xử lý khiếu nại >= 95% |
| **Trụ cột 4: Giữ chân khách hàng & Tái mua (Retention)** | Tỷ lệ mẹ bầu tiếp tục mua sắm khi bé bước sang giai đoạn ăn dặm | Phân tích phân khúc khách hàng CRM theo độ tuổi của bé | Tỷ lệ duy trì hội viên sau 12 tháng sinh con >= 78% |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế kiến trúc hệ thống kiểm toán 4 trụ cột tại chuỗi bán lẻ
Mô tả mục tiêu, nguồn dữ liệu và tần suất đánh giá của từng trụ cột từ khâu tư vấn chốt đơn đến duy trì lòng trung thành.

### Nhiệm vụ 2: Xây dựng kịch bản kiểm tra của Khách hàng bí mật (Mystery Shopping Protocol)
Thiết kế 2 tình huống thử thách nhân viên cửa hàng: Tình huống nhân viên chốt mua combo bỉm sữa, và tình huống khách hàng mang lon sữa đã mở nắp đến thắc mắc chất lượng.

### Nhiệm vụ 3: Thiết lập cơ chế Khen thưởng & Cải tiến khắc phục (Corrective Action Plan)
Quy định chính sách thưởng hiệu quả cho các cửa hàng đạt danh hiệu 'Cửa hàng Phục vụ Xuất sắc' và quy trình tái đào tạo bắt buộc đối với nhân sự không đạt chuẩn.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Khung kiến trúc Hệ thống Kiểm toán Chất lượng Chốt sale & Chăm sóc sau bán.
- Phần 2: Cẩm nang triển khai Khách hàng bí mật (Mystery Shopping) và biểu mẫu đánh giá chi tiết.
- Phần 3: Cơ chế vinh danh khen thưởng và quy trình hành động khắc phục lỗi dịch vụ toàn hệ thống.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Thiết kế hệ thống kiểm toán bán lẻ toàn diện, hiện đại (5.0 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Bao quát đầy đủ 4 trụ cột then chốt, kết hợp hài hòa giữa dữ liệu định lượng POS và trải nghiệm định tính Mystery Shopper (2.5 điểm).
- Tiêu chuẩn đánh giá sát hợp với đặc thù tâm lý khách hàng mẹ và bé của chuỗi Con Cưng (2.5 điểm).

2. Tiêu chí 2: Tính thực thi vận hành và cơ chế cải tiến dịch vụ liên tục (5.0 điểm)
- Kịch bản khách hàng bí mật tinh vi, phản ánh đúng tình huống thử thách đạo đức nghề nghiệp và kỹ năng chốt đơn (2.5 điểm).
- Cơ chế khen thưởng và khắc phục minh bạch, tạo động lực thi đua nâng cao trải nghiệm khách hàng trong toàn chuỗi (2.5 điểm).

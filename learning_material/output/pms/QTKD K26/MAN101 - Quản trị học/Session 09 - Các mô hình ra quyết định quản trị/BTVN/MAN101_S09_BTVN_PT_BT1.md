# Bài tập về nhà: Ứng dụng tiêu chuẩn Maximin và Maximax mở xưởng may bảo hộ tại thị trường bất định May 10

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S09_L03_BTVN_VDNC_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 09 - Các mô hình ra quyết định quản trị

- **Lesson:** Lesson 3: Các mô hình ra quyết định phổ biến

- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC) - FAIR

- **Thời gian làm bài dự kiến:** 55 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Tổng công ty May 10 - CTCP (May 10) đang nghiên cứu dự án chiến lược: Đầu tư mở một xưởng sản xuất trang phục và thiết bị bảo hộ y tế xuất khẩu đặt tại một quốc gia đang phát triển thuộc khu vực Tây Phi. Dự án này nhằm tận dụng ưu đãi thuế quan hiệp định thương mại tự do và chi phí nhân công bản địa cạnh tranh.

Tuy nhiên, thị trường mục tiêu này nằm trong điều kiện Bất định hoàn toàn (Uncertainty): Do thiếu dữ liệu lịch sử và tình hình địa chính trị biến động phức tạp, Viện Nghiên cứu Kinh tế không thể xác định được phân phối xác suất xảy ra của các trạng thái thị trường. Thị trường trong 3 năm tới có thể rơi vào 3 trạng thái: Tăng trưởng bùng nổ, Tăng trưởng vừa phải, hoặc Khủng hoảng kinh tế.

## 3. Tình huống

Sinh viên trong vai trò Giám đốc Phát triển Dự án Quốc tế của May 10, phải sử dụng Ma trận Lợi nhuận (Payoff Matrix) và các tiêu chuẩn ra quyết định trong điều kiện bất định: Tiêu chuẩn Maximin (Tiêu chuẩn Wald - Người bi quan), Tiêu chuẩn Maximax (Người lạc quan tuyệt đối), và Tiêu chuẩn Cơ hội đồng đều Laplace để tham mưu cho Ban Tổng Giám đốc.

Quyết định lựa chọn quy mô đầu tư mang tính sống còn đối với May 10: Quy mô lớn đòi hỏi vốn đầu tư lớn và chịu rủi ro cao nếu thị trường suy thoái; Quy mô nhỏ an toàn nhưng không khai thác được lợi thế kinh tế theo quy mô (Economies of Scale) khi thị trường bùng nổ.

## 4. Dữ liệu / Thông tin đầu vào

Ma trận kết quả lợi nhuận kỳ vọng (Payoff Matrix) của May 10 (Đơn vị tính: Tỷ đồng):

| Phương án quy mô đầu tư | Trạng thái S1: Thị trường tăng trưởng bùng nổ | Trạng thái S2: Thị trường tăng trưởng vừa phải | Trạng thái S3: Thị trường suy thoái kinh tế | Kết quả tối thiểu (Min) | Kết quả tối đa (Max) |
| --- | --- | --- | --- | --- | --- |
| **Quy mô lớn (Nhà xưởng 5 dây chuyền)** | +120 tỷ đồng | +50 tỷ đồng | -40 tỷ đồng (Thua lỗ nặng do định phí cao) | -40 tỷ đồng | +120 tỷ đồng |
| **Quy mô vừa (Nhà xưởng 3 dây chuyền)** | +70 tỷ đồng | +40 tỷ đồng | +10 tỷ đồng (Bảo toàn vốn và có lãi nhẹ) | +10 tỷ đồng | +70 tỷ đồng |
| **Quy mô nhỏ (Nhà xưởng 1 dây chuyền)** | +30 tỷ đồng | +25 tỷ đồng | +15 tỷ đồng (Rất an toàn) | +15 tỷ đồng | +30 tỷ đồng |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên môn sau:

### Nhiệm vụ 1: Nhận diện hiện trạng và áp dụng Tiêu chuẩn Maximin (Wald)

Định nghĩa nguyên lý của Tiêu chuẩn Maximin (Cực đại hóa kết quả tối thiểu - Tiêu chuẩn bi quan). Dựa vào Ma trận Lợi nhuận, tìm kết quả xấu nhất của từng phương án và lựa chọn phương án tối ưu theo tiêu chuẩn này. Giải thích ý nghĩa quản trị đối với một doanh nghiệp coi trọng an toàn vốn.

### Nhiệm vụ 2: Mổ xẻ cơ hội và áp dụng Tiêu chuẩn Maximax

Định nghĩa nguyên lý của Tiêu chuẩn Maximax (Cực đại hóa kết quả tối đa - Tiêu chuẩn lạc quan, chấp nhận mạo hiểm). Xác định phương án tối ưu theo tiêu chuẩn Maximax từ bảng dữ liệu. Phân tích điều kiện tiên quyết về tiềm lực tài chính để một doanh nghiệp dám theo đuổi chiến lược này.

### Nhiệm vụ 3: Đánh giá phân tích theo Tiêu chuẩn Laplace (Xác suất đồng đều)

Giả định 3 trạng thái thị trường có xác suất xảy ra bằng nhau (P = 1/3 = 0.333). Tính toán giá trị lợi nhuận kỳ vọng trung bình cho 3 phương án theo công thức: Kỳ vọng = (S1 + S2 + S3) / 3. So sánh kết quả và chỉ ra phương án dẫn đầu theo tiêu chuẩn Laplace.

### Nhiệm vụ 4: Đánh giá đánh đổi chiến lược và khuyến nghị lộ trình đầu tư phân kỳ

Tổng hợp kết quả từ 3 tiêu chuẩn (Maximin chọn Quy mô nhỏ, Maximax chọn Quy mô lớn, Laplace chọn Quy mô vừa). Phân tích sự đánh đổi giữa mức độ an toàn và chi phí cơ hội. Đề xuất chiến lược đầu tư theo giai đoạn (Stage-gate investment) cho May 10 để dung hòa rủi ro thị trường bất định.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích định lượng ra quyết định đầu tư quốc tế (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bảng tổng hợp tính toán các tiêu chuẩn Maximin, Maximax và Laplace.

- Luận giải ý nghĩa quản trị của từng tiêu chuẩn gắn với thái độ chấp nhận rủi ro.

- Phân tích đánh đổi giữa an toàn tuyệt đối và tối đa hóa lợi nhuận.

- Đề xuất lộ trình đầu tư phân kỳ kiểm soát rủi ro thực tế.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Áp dụng chuẩn xác Tiêu chuẩn Maximin (2.5 điểm)**

Xác định đúng giá trị nhỏ nhất của 3 phương án: Quy mô lớn (-40 tỷ), Quy mô vừa (+10 tỷ), Quy mô nhỏ (+15 tỷ) (1.25 điểm).

- Chọn đúng giá trị lớn nhất trong các giá trị nhỏ nhất là Max(-40, 10, 15) = +15 tỷ đồng, kết luận chọn "Quy mô nhỏ" (1.25 điểm).

- **Tiêu chí 2: Áp dụng chuẩn xác Tiêu chuẩn Maximax (2.5 điểm)**

Xác định đúng giá trị lớn nhất của 3 phương án: Quy mô lớn (+120 tỷ), Quy mô vừa (+70 tỷ), Quy mô nhỏ (+30 tỷ) (1.25 điểm).

- Chọn đúng Max(120, 70, 30) = +120 tỷ đồng, kết luận chọn "Quy mô lớn" và giải thích đúng tâm lý mạo hiểm của nhà quản trị (1.25 điểm).

- **Tiêu chí 3: Kỹ năng tính toán theo Tiêu chuẩn Laplace (2.5 điểm)**

Tính đúng trung bình Quy mô lớn: (120 + 50 - 40) / 3 = 130 / 3 = 43.33 tỷ đồng (0.75 điểm).

- Tính đúng trung bình Quy mô vừa: (70 + 40 + 10) / 3 = 120 / 3 = 40.00 tỷ đồng (0.75 điểm).

- Tính đúng trung bình Quy mô nhỏ: (30 + 25 + 15) / 3 = 70 / 3 = 23.33 tỷ đồng (0.5 điểm).

- Kết luận theo Laplace chọn "Quy mô lớn" vì đạt giá trị kỳ vọng trung bình cao nhất (0.5 điểm).

- **Tiêu chí 4: Tư duy chiến lược và khuyến nghị quản trị thực tế (2.5 điểm)**

Phân tích sắc sảo mâu thuẫn giữa 3 tiêu chuẩn và đề xuất giải pháp khả thi: Bắt đầu ở Quy mô vừa (hoặc Quy mô nhỏ) nhưng thiết kế hạ tầng sẵn sàng mở rộng khi thị trường xác lập xu hướng tăng trưởng (1.5 điểm).

- Trình bày mạch lạc, không dùng từ cấm, công thức tường minh (1.0 điểm).
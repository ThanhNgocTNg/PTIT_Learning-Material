# Bài tập về nhà: Vận dụng ma trận IFE xử lý khủng hoảng tài xế đình công tại Giao Hàng Nhanh (GHN)

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S03_L01_BTVN_VDCB_BT2

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 03 - Nhận diện và Phân tích môi trường quản trị của doanh nghiệp

- **Lesson:** Lesson 1: Thực hành phân tích môi trường quản trị

- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Dễ

- **Thời gian làm bài dự kiến:** 45 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Công ty Cổ phần Dịch vụ Giao Hàng Nhanh (GHN Express) là một trong những doanh nghiệp logistics hàng đầu tại Việt Nam trong lĩnh vực chuyển phát thương mại điện tử. Doanh nghiệp đầu tư hàng chục triệu USD vào hệ thống phân loại hàng tự động và ứng dụng thuật toán AI điều phối đơn hàng thông minh. Tuy nhiên, sự cạnh tranh khốc liệt về phí ship từ các sàn thương mại điện tử khiến ban điều hành buộc phải tăng tỷ lệ chiết khấu thu từ tài xế, dẫn đến làn sóng đình công cục bộ của tài xế giao hàng tại các thành phố lớn.

## 3. Tình huống

Trong vai trò Giám đốc Vận hành (COO) của GHN, bạn chủ trì cuộc họp khẩn cấp để xử lý cuộc khủng hoảng đình công. Khi rà soát Ma trận IFE của công ty, bạn nhận thấy một sự tương phản sâu sắc: Yếu tố "Hệ thống công nghệ &amp; App điều phối tự động" được chấm điểm tối đa (Trọng số 0.20, Điểm phân loại 4 - Rất mạnh, Điểm có trọng số 0.80); nhưng yếu tố "Chính sách đãi ngộ và gắn kết tài xế" lại bị chấm điểm thấp nhất (Trọng số 0.25, Điểm phân loại 1 - Rất yếu, Điểm có trọng số 0.25).

## 4. Dữ liệu / Thông tin đầu vào

Trích xuất dữ liệu ma trận IFE liên quan đến công nghệ và nhân sự tại GHN:

| Yếu tố nội bộ (Internal Factor) | Trọng số (Weight) | Điểm phân loại (Rating: 1 - 4) | Điểm có trọng số (Weighted Score) | Đánh giá thực trạng vận hành |
| --- | --- | --- | --- | --- |
| **Hệ thống phần mềm &amp; App điều phối AI** | 0.20 | 4 (Điểm mạnh lớn) | 0.20 * 4 = **0.80** | Tự động tối ưu hóa tuyến đường giao hàng trong 2 giây; độ chính xác định vị 99.5%. |
| **Chính sách đãi ngộ &amp; thu nhập tài xế** | 0.25 | 1 (Điểm yếu lớn) | 0.25 * 1 = **0.25** | Tăng chiết khấu thu từ 18% lên 24%; tài xế làm việc 11 tiếng/ngày nhưng thu nhập thực nhận giảm 15%. |
| **Mạng lưới bưu cục giao dịch toàn quốc** | 0.15 | 3 (Điểm mạnh nhỏ) | 0.15 * 3 = **0.45** | Hơn 1.000 bưu cục phủ kín 63 tỉnh thành, tiếp nhận đơn thuận tiện. |
| **Văn hóa gắn kết và đối thoại nội bộ** | 0.15 | 1 (Điểm yếu lớn) | 0.15 * 1 = **0.15** | Thiếu kênh tiếp nhận ý kiến đóng góp; tài xế cảm thấy bị đối xử như công cụ thuật toán. |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ vận dụng cơ bản sau:

### Nhiệm vụ 1: Tính toán và phân tích sự chênh lệch điểm số trong IFE

Tính điểm có trọng số của 2 yếu tố Công nghệ và Đãi ngộ nhân sự; giải thích tại sao một hệ thống App điều phối cực kỳ thông minh lại không thể phát huy tác dụng khi yếu tố Nhân sự bị đánh giá ở mức "Rất yếu" (Rating = 1).

### Nhiệm vụ 2: Mổ xẻ nguyên nhân khủng hoảng từ góc độ quản trị

Chỉ ra nguyên nhân vì sao Ban Điều hành mắc bẫy "Thiên lệch công nghệ" (Tech-centric Bias): Đầu tư quá nhiều cho thuật toán nhưng bỏ quên đối tượng trực tiếp thực thi dịch vụ tại điểm chạm khách hàng (Last-mile Delivery).

### Nhiệm vụ 3: Đề xuất giải pháp hóa giải đình công khi quỹ lương không thể tăng

Trong bối cảnh áp lực tài chính không cho phép giảm tỷ lệ chiết khấu về mức cũ, hãy đề xuất 02 giải pháp phi tiền tệ (Non-monetary Incentives) để cải thiện điểm số yếu tố Nhân sự và Văn hóa đối thoại trong IFE.

### Nhiệm vụ 4: Xây dựng cơ chế cảnh báo sớm chỉ số nhân sự

Thiết lập 02 chỉ số đo lường định kỳ giúp Ban Điều hành phát hiện sớm sự bất mãn của tài xế trước khi bùng phát thành đình công trên diện rộng.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích IFE và phương án xử lý khủng hoảng (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Bảng tính toán điểm trọng số và phân tích nghịch lý Công nghệ vs Con người.

- Phân tích nguyên nhân gốc rễ thiên lệch công nghệ.

- Gói giải pháp phi tiền tệ xoa dịu khủng hoảng tài xế.

- Bộ chỉ số cảnh báo sớm rủi ro nhân sự giao vận.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Tính toán và nắm vững nguyên lý ma trận IFE (2.5 điểm)**

Tính đúng công thức: Điểm_trọng_số = Trọng_số * Điểm_phân_loại (0.5 điểm).

- Bóc tách đúng: Công nghệ đóng góp 0.80 điểm (rất cao) nhưng Đãi ngộ chỉ đạt 0.25 điểm và Gắn kết đạt 0.15 điểm (1.0 điểm).

- Phân tích chuẩn xác: Dịch vụ logistics là chuỗi giá trị con người thực thi; app dù tối ưu đến đâu nhưng không có tài xế nhận đơn thì toàn bộ chuỗi cung ứng lập tức tê liệt (1.0 điểm).

- **Tiêu chí 2: Khả năng nhận diện bẫy thiên lệch quản trị (2.5 điểm)**

Mổ xẻ đúng tâm lý ỷ lại vào công nghệ và coi nhẹ cảm xúc, đời sống của người lao động phổ thông (1.25 điểm).

- Chỉ ra sự thiếu hụt chức năng Lãnh đạo (Leading) và Lắng nghe trong mô hình P.O.L.C (1.25 điểm).

- **Tiêu chí 3: Tính thực tiễn của giải pháp phi tài chính (2.5 điểm)**

Đề xuất các chính sách thực tế: Bảo hiểm tai nạn hỗ trợ, chương trình tặng điểm thưởng đổi quà cho con em tài xế, trạm nghỉ chân miễn phí có nước mát/wifi (1.5 điểm).

- Thành lập kênh đối thoại trực tiếp hàng tuần giữa Tổng Giám đốc và đại diện tài xế (1.0 điểm).

- **Tiêu chí 4: Thiết kế chỉ số cảnh báo sớm hiệu quả (2.5 điểm)**

Đề xuất chỉ số Tỷ lệ từ chối cuốc xe (Cancellation Rate) và Thời gian online trung bình của tài xế (1.5 điểm).

- Thiết lập ngưỡng kích hoạt can thiệp khẩn cấp khi tỷ lệ tài xế tắt app vượt quá 15% (1.0 điểm).
# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 05

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: XỬ LÝ DỮ LIỆU BẤT THƯỜNG VÀ ĐÓNG GÓI DATA DICTIONARY TẠI COOLMATE</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 05: <strong>Session 05: Thực hành khám phá và kiểm tra dữ liệu</strong> | Doanh nghiệp: <strong>Coolmate D2C E-commerce</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Tiếp tục công tác xử lý dữ liệu tại Coolmate, bạn nhận được tệp dữ liệu giao dịch mở rộng với các chuỗi ký tự địa chỉ không nhất quán và phản hồi sao bị thiếu. Bạn sẽ thực hành sử dụng các hàm xử lý văn bản, logic và thống kê để làm sạch tập dữ liệu và đóng gói hồ sơ Data Health Scorecard.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| ID Đơn | Ngày Giao Dịch | Mã KH | Giới Tính | Tỉnh Thành Phố Thô | Mã SP | Số Lượng | Đơn Giá | Doanh Thu Bán | Đánh Giá Sao |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TR-01 | 2024-10-01 | KH01 | Nam | TP. Hồ Chí Minh | SP-01 | 2 | 199.000 | 398.000 | 5 |
| TR-02 | 2024-10-01 | KH02 | Nữ | Hà Nội | SP-02 | 1 | 280.000 | 280.000 | 4 |
| TR-03 | 2024-10-02 | KH03 | Nam | TP.HCM | SP-03 | 3 | 50.000 | 150.000 | NULL |
| TR-04 | 2024-10-02 | KH04 | Nam | Binh Duong | SP-01 | 1 | 199.000 | 199.000 | 5 |
| TR-05 | 2024-10-03 | KH05 | Nữ | tp ho chi minh | SP-02 | 2 | 280.000 | 560.000 | 4 |
| TR-06 | 2024-10-03 | KH06 | Nam | Ha Noi | SP-01 | 1 | 199.000 | 199.000 | 5 |
| TR-07 | 2024-10-04 | KH07 | Nam | Đa Nang | SP-03 | 4 | 50.000 | 200.000 | NULL |
| TR-08 | 2024-10-04 | KH08 | Nữ | TP. Hồ Chí Minh | SP-02 | 1 | 280.000 | 280.000 | 3 |
| TR-09 | 2024-10-05 | KH09 | Nam | Bình Dương | SP-01 | 2 | 199.000 | 398.000 | 4 |
| TR-10 | 2024-10-05 | KH10 | Nam | Cần Thơ | SP-03 | 2 | 50.000 | 100.000 | 5 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày tầm quan trọng của việc chuẩn hóa dữ liệu định danh (Categorical Standardization) trong hệ thống BI và hậu quả của việc để tồn tại nhiều biến thể tên tỉnh thành ('TP.HCM', 'tp ho chi minh', 'TP. Hồ Chí Minh').

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích 3 phương pháp xử lý dữ liệu khuyết thiếu (Missing Value Imputation): Xóa bỏ dòng, Thay thế bằng giá trị trung bình/trung vị, và Gán nhãn phân loại riêng biệt ('Chưa đánh giá'). Khi nào nên áp dụng phương pháp nào?

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện xử lý dữ liệu bằng các công thức Excel chuyên sâu:
- Tại cột K (ô K4), chuẩn hóa tên tỉnh thành bằng công thức lồng ghép điều kiện: `=IF(OR(E4="TP. Hồ Chí Minh", E4="TP.HCM", E4="tp ho chi minh"), "TP. Hồ Chí Minh", IF(OR(E4="Hà Nội", E4="Ha Noi"), "Hà Nội", IF(OR(E4="Binh Duong", E4="Bình Dương"), "Bình Dương", IF(E4="Đa Nang", "Đà Nẵng", E4))))` và sao chép xuống K13.
- Tại ô J14, tính Điểm đánh giá sao trung bình của các đơn có dữ liệu bằng hàm: `=AVERAGE(J4:J13)` (bỏ qua NULL, kỳ vọng 4.38 sao).
- Tại ô J15, đếm số đơn hàng chưa đánh giá sao bằng hàm: `=COUNTBLANK(J4:J13)` (kỳ vọng 2 đơn).
- Tại ô I14, tính Tổng doanh thu sau khi làm sạch bằng hàm: `=SUM(I4:I13)` (kỳ vọng 2.764.000 VNĐ).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Đóng gói bảng Từ điển Dữ liệu (Data Dictionary) chuẩn hóa cho 5 trường thông tin: ID Đơn, Thời Gian, Mã KH, Tỉnh Thành Chuẩn Hóa, và Đánh Giá Sao.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Lập Báo cáo Đánh giá Sức khỏe Dữ liệu (Data Health Scorecard) tính toán tỷ lệ sạch trên từng cột và kiến nghị 2 thay đổi trên giao diện ứng dụng giỏ hàng của Coolmate để triệt tiêu lỗi nhập liệu từ người dùng.

---

## 💯 4. TIÊU CHÍ ĐÁNH GIÁ (HOMEWORK RUBRIC)

Đánh giá bài tập về nhà được thực hiện nghiêm ngặt trên thang điểm 100 theo hình thức danh sách phân cấp Markdown thuần túy (không sử dụng bảng):

### Tiêu chí 1: Mức độ Tái hiện Kiến thức & Bản chất Học thuật (35 Điểm)
- **Yêu cầu chi tiết**:
  - Trình bày chính xác định nghĩa, mô hình lý thuyết và quy chuẩn phân loại: 15 Điểm.
  - Phân tích sâu sắc bản chất cơ chế vận hành, chỉ rõ nguyên nhân - kết quả và phân biệt các khái niệm: 20 Điểm.
- **Thang điểm xếp loại**:
  - *Xuất sắc (32 - 35 Điểm)*: Định nghĩa chuẩn xác 100%, lập luận học thuật sắc bén, ví dụ thực tế phong phú.
  - *Tốt (27 - 31 Điểm)*: Nắm vững kiến thức cốt lõi, giải thích rõ ràng, còn thiếu 1 ví dụ thực tiễn.
  - *Đạt (18 - 26 Điểm)*: Tái hiện được khái niệm nhưng giải thích còn mang tính lý thuyết giáo điều.
  - *Cần cải thiện (Dưới 18 Điểm)*: Nhầm lẫn khái niệm cơ bản hoặc sao chép nguyên văn không có phân tích.

### Tiêu chí 2: Mức độ Vận dụng Tính toán & Cú pháp Công thức (25 Điểm)
- **Yêu cầu chi tiết**:
  - Viết đúng công thức chuẩn hóa tên tỉnh thành tại ô K4: `=IF(OR(E4="TP. Hồ Chí Minh", E4="TP.HCM", E4="tp ho chi minh"), "TP. Hồ Chí Minh", IF(OR(E4="Hà Nội", E4="Ha Noi"), "Hà Nội", IF(OR(E4="Binh Duong", E4="Bình Dương"), "Bình Dương", IF(E4="Đa Nang", "Đà Nẵng", E4))))` (10 Điểm). Tính chuẩn xác hàm `=AVERAGE(J4:J13)` cho 4.38 sao, `=COUNTBLANK(J4:J13)` cho 2 đơn và `=SUM(I4:I13)` cho 2.764.000 VNĐ (15 Điểm).
- **Thang điểm xếp loại**:
  - *Xuất sắc (23 - 25 Điểm)*: Áp dụng đúng 100% công thức, tọa độ ô tham chiếu chính xác, định dạng số/phần trăm chuẩn mực, kết quả khớp tuyệt đối.
  - *Tốt (19 - 22 Điểm)*: Tính đúng hầu hết công thức, có 1 lỗi định dạng nhỏ không ảnh hưởng bản chất kết quả.
  - *Đạt (13 - 18 Điểm)*: Có sai sót trong việc cố định ô tham chiếu ($) hoặc nhầm lẫn hàm điều kiện.
  - *Cần cải thiện (Dưới 13 Điểm)*: Sai lệch công thức cốt lõi, không đưa ra được cú pháp hàm yêu cầu.

### Tiêu chí 3: Mức độ Phân tích Đa chiều & Phát hiện Cốt lõi (25 Điểm)
- **Yêu cầu chi tiết**:
  - Khai thác dữ liệu theo nhiều lát cắt, nhận diện đúng điểm dị biệt và xu hướng biến động: 15 Điểm.
  - Bóc tách nguyên nhân gốc rễ dựa trên bằng chứng số liệu thực chứng, không phỏng đoán cảm tính: 10 Điểm.
- **Thang điểm xếp loại**:
  - *Xuất sắc (23 - 25 Điểm)*: Phát hiện sâu sắc, bóc tách đa chiều toàn diện, liên kết chặt chẽ với bối cảnh kinh doanh.
  - *Tốt (19 - 22 Điểm)*: Nhận diện đúng các xu hướng chính, phân tích nguyên nhân hợp lý.
  - *Đạt (13 - 18 Điểm)*: Nhận xét còn mang tính quan sát bề mặt, chưa chỉ ra được nguyên nhân cốt lõi.
  - *Cần cải thiện (Dưới 13 Điểm)*: Bỏ sót các phân khúc quan trọng hoặc nhận định sai lệch so với dữ liệu.

### Tiêu chí 4: Mức độ Đánh giá & Tính Khả thi của Đề xuất Quyết định (15 Điểm)
- **Yêu cầu chi tiết**:
  - Đề xuất giải pháp hành động cụ thể, tuân thủ nguyên tắc SMART: 10 Điểm.
  - Định dạng bài làm khoa học, trình bày chuyên nghiệp và nộp bài đúng hạn: 5 Điểm.
- **Thang điểm xếp loại**:
  - *Xuất sắc (14 - 15 Điểm)*: Đề xuất xuất sắc, tính khả thi cao, có dự trù nguồn lực; bài làm trình bày hoàn hảo, nộp đúng hạn.
  - *Tốt (11 - 13 Điểm)*: Đề xuất phù hợp thực tế, bài làm sạch đẹp, nộp đúng hạn.
  - *Đạt (8 - 10 Điểm)*: Đề xuất còn chung chung (ví dụ: 'tăng cường quảng cáo'), nộp trễ dưới 12 giờ.
  - *Cần cải thiện (Dưới 8 Điểm)*: Giải pháp phi thực tế, thiếu căn cứ số liệu, nộp trễ quá 24 giờ.

---

## 💡 5. HƯỚNG DẪN GIẢI MẪU (MODEL GUIDELINES)

- **Nguyên tắc phân tích**: Luôn kiểm tra tính toàn vẹn của dữ liệu và tính hợp lý của kết quả trước khi đưa ra nhận định kinh doanh.
- **Cú pháp hàm khuyến nghị**: Sử dụng kết hợp linh hoạt các hàm phân tích bảng tính (IF, AND, OR, SUM, AVERAGE, COUNTA, COUNTIF, COUNTIFS, SUMIF, SUMIFS, RANK.EQ).

---

## 📤 6. HƯỚNG DẪN NỘP BÀI

Để đảm bảo tính nhất quán trong công tác chấm điểm và lưu trữ học liệu:
1. **Hình thức nộp bài**: Hoàn thành bài làm trên tệp bảng tính Excel (.xlsx) kèm file báo cáo giải trình (.md hoặc Google Docs).
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S05_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

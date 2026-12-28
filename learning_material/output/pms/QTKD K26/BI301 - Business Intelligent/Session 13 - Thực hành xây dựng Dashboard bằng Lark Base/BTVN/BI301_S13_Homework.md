# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 13

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: THIẾT LẬP CƠ SỞ DỮ LIỆU ĐÁM MÂY VÀ DASHBOARD VIEW TRÊN LARK BASE TẠI PHARMACITY</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 13: <strong>Session 13: Thực hành xây dựng Dashboard bằng Lark Base</strong> | Doanh nghiệp: <strong>Pharmacity Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Để quản lý dữ liệu ca trực và đơn thuốc theo thời gian thực trên thiết bị di động, Pharmacity triển khai nền tảng Lark Base. Bạn được giao nhiệm vụ thiết lập quan hệ bảng, tính toán các chỉ số vận hành và cấu hình Dashboard View với các Widget chuyên dụng.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã Đơn | Ngày | Mã Nhà Thuốc | Dược Sĩ Phụ Trách | Nhóm Bệnh Lý | Doanh Số Đơn (VNĐ) | Thời Gian Tư Vấn (Phút) | Mức Hài Lòng (1-5 Sao) | Trạng Thái Đơn |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| RX-01 | 2024-06-10 | PMC-01 | Dược sĩ Lan | Tiêu Hóa | 185.000 | 4.5 | 5 | Hoàn tất |
| RX-02 | 2024-06-10 | PMC-01 | Dược sĩ Tuấn | Tim Mạch | 450.000 | 8.0 | 5 | Hoàn tất |
| RX-03 | 2024-06-10 | PMC-02 | Dược sĩ Mai | Hô Hấp | 120.000 | 3.5 | 4 | Hoàn tất |
| RX-04 | 2024-06-11 | PMC-04 | Dược sĩ Hùng | Da Liễu | 280.000 | 6.0 | 5 | Hoàn tất |
| RX-05 | 2024-06-11 | PMC-05 | Dược sĩ Hương | Cơ Xương Khớp | 620.000 | 10.5 | 4 | Hoàn tất |
| RX-06 | 2024-06-11 | PMC-03 | Dược sĩ Bình | Tiêu Hóa | 210.000 | 5.0 | 3 | Hoàn tất |
| RX-07 | 2024-06-12 | PMC-01 | Dược sĩ Lan | Hô Hấp | 150.000 | 4.0 | 5 | Hoàn tất |
| RX-08 | 2024-06-12 | PMC-04 | Dược sĩ Hùng | Tim Mạch | 530.000 | 7.5 | 4 | Hoàn tất |
| RX-09 | 2024-06-12 | PMC-02 | Dược sĩ Mai | Tiêu Hóa | 195.000 | 4.2 | 4 | Hoàn tất |
| RX-10 | 2024-06-12 | PMC-05 | Dược sĩ Hương | Hô Hấp | 165.000 | 4.8 | 5 | Hoàn tất |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày ưu thế vượt trội của cơ sở dữ liệu quan hệ đám mây (Cloud Relational Base như Lark Base) so với bảng tính Excel truyền thống trong bài toán quản trị vận hành bán lẻ đa điểm.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích cơ chế liên kết bảng One-to-Many giữa Bảng Danh mục Nhà thuốc và Bảng Nhật ký Giao dịch Đơn thuốc trên Lark Base.

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán các chỉ số vận hành bằng công thức bảng tính:
- Tại ô F14, tính Tổng doanh thu toàn bộ đơn thuốc bằng hàm: `=SUM(F4:F13)` (kỳ vọng 2.905.000 VNĐ).
- Tại ô F15, tính Doanh số đơn bình quân bằng hàm: `=AVERAGE(F4:F13)` (kỳ vọng 290.500 VNĐ).
- Tại ô G14, tính Thời gian tư vấn trung bình bằng hàm: `=AVERAGE(G4:G13)` (kỳ vọng 5.80 phút).
- Tại ô H14, tính Điểm hài lòng CSAT trung bình bằng hàm: `=AVERAGE(H4:H13)` (kỳ vọng 4.40 sao).
- Tại ô H15, tính Tỷ lệ đơn thuốc đạt điểm tuyệt đối (5 sao) bằng công thức: `=COUNTIF(H4:H13, 5)/COUNTA(H4:H13)` (kỳ vọng 50.0%).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Tính tổng doanh số đơn thuốc riêng của nhóm bệnh Tim Mạch bằng hàm: `=SUMIF(E4:E13, "Tim Mạch", F4:F13)` (kỳ vọng 980.000 VNĐ) và nhóm Hô Hấp bằng hàm: `=SUMIF(E4:E13, "Hô Hấp", F4:F13)` (kỳ vọng 435.000 VNĐ).

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Thiết kế cấu hình 4 Widget trên Dashboard View của Lark Base và đề xuất quy trình tự động hóa gửi thông báo (Automated Bot Message) khi có đơn thuốc bị chấm điểm CSAT dưới 3 sao.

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
  - Tính đúng Tổng doanh thu tại F14: `=SUM(F4:F13)` (2.905.000 VNĐ), AOV tại F15: `=AVERAGE(F4:F13)` (290.500 VNĐ) và CSAT trung bình tại H14: `=AVERAGE(H4:H13)` (4.40 sao) (10 Điểm). Tính đúng Tỷ lệ 5 sao tại H15: `=COUNTIF(H4:H13, 5)/COUNTA(H4:H13)` (50.0%), Doanh thu Tim Mạch: `=SUMIF(E4:E13, "Tim Mạch", F4:F13)` (980.000 VNĐ) và Hô Hấp (435.000 VNĐ) (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S13_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

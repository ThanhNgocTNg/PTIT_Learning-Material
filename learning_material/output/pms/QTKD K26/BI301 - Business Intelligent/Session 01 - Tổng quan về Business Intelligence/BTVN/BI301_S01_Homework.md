# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 01

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: CHUYỂN ĐỔI TỪ DỮ LIỆU ĐẾN QUYẾT ĐỊNH KINH DOANH VẬN HÀNH TẠI GRAB</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 01: <strong>Session 01: Tổng quan về Business Intelligence</strong> | Doanh nghiệp: <strong>Grab Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Bạn là Chuyên viên Phân tích Dữ liệu độc lập được Khối Vận hành Grab Việt Nam giao nhiệm vụ giải quyết bài toán: Tỷ lệ hủy chuyến tăng cao bất thường trong giờ cao điểm sáng tại các quận trung tâm, gây sụt giảm doanh thu và ảnh hưởng xấu đến trải nghiệm người dùng. Bạn cần sử dụng kim tự tháp DIKW, phân rã số liệu và thiết lập các công thức tính toán tường minh để hỗ trợ Ban Giám đốc ra quyết định điều phối tài xế.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã Cuốc Xe | Khung Giờ | Địa Bàn | Thời Gian Đón ETA (Phút) | Doanh Số Dự Kiến (VNĐ) | Trạng Thái Cuốc | Lý Do Ghi Nhận |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GB-101 | 07:15 | Quận 1 | 8.5 | 45.000 | Hoàn tất | - |
| GB-102 | 07:20 | Bình Thạnh | 14.5 | 32.000 | Khách hủy | Chờ quá 12 phút |
| GB-103 | 07:30 | Quận 1 | 12.0 | 50.000 | Khách hủy | Tìm được phương tiện khác |
| GB-104 | 07:45 | Bình Thạnh | 16.0 | 28.000 | Khách hủy | Tài xế đứng yên |
| GB-105 | 08:00 | Quận 1 | 6.0 | 65.000 | Hoàn tất | - |
| GB-106 | 08:15 | Bình Thạnh | 15.5 | 35.000 | Tài xế hủy | Ùn tắc nghiêm trọng |
| GB-107 | 08:25 | Quận 1 | 5.5 | 40.000 | Hoàn tất | - |
| GB-108 | 08:35 | Bình Thạnh | 13.8 | 42.000 | Khách hủy | Chờ quá 10 phút |
| GB-109 | 08:45 | Quận 1 | 7.2 | 55.000 | Hoàn tất | - |
| GB-110 | 08:55 | Bình Thạnh | 14.0 | 30.000 | Khách hủy | Chờ quá 12 phút |
| GB-111 | 07:10 | Quận 3 | 7.0 | 38.000 | Hoàn tất | - |
| GB-112 | 07:35 | Quận 3 | 13.5 | 45.000 | Khách hủy | Đổi kế hoạch di chuyển |
| GB-113 | 08:05 | Quận 3 | 6.5 | 42.000 | Hoàn tất | - |
| GB-114 | 08:30 | Bình Thạnh | 15.0 | 36.000 | Khách hủy | Chờ lâu |
| GB-115 | 08:50 | Quận 1 | 6.8 | 48.000 | Hoàn tất | - |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Tái hiện định nghĩa 4 tầng trong Kim tự tháp DIKW (Data - Information - Knowledge/Insight - Wisdom/Decision) và phân biệt rạch ròi bản chất giữa Business Intelligence (BI), Báo cáo vận hành (Reporting) và Phân tích dữ liệu (Data Analysis).

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Giải thích tại sao việc tỷ lệ hủy chuyến tăng cao lại là một 'triệu chứng bề mặt' (Symptom), còn sự mất cân đối cung - cầu tài xế theo khu vực và thời gian đón khách quá dài (ETA > 12 phút) mới là 'vấn đề thực chất' (Problem).

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán trên bảng dữ liệu tại các ô chỉ định:
- Tại ô E19, tính Tổng số cuốc xe bằng hàm: `=COUNTA(A4:A18)`.
- Tại ô E20, tính Số cuốc bị hủy bằng hàm: `=COUNTIF(F4:F18, "Khách hủy") + COUNTIF(F4:F18, "Tài xế hủy")`.
- Tại ô E21, tính Tỷ lệ hủy chuyến toàn sàn bằng công thức: `=E20/E19` và định dạng hiển thị phần trăm 1 chữ số thập phân (kỳ vọng 46.7%).
- Tại ô E22, tính Tổng doanh thu thất thoát do hủy chuyến bằng hàm: `=SUMIF(F4:F18, "*hủy*", E4:E18)` (kỳ vọng 248.000 VNĐ).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Phân tích bóc tách đa chiều giữa 2 khu vực trọng điểm:
- Tính Tỷ lệ hủy chuyến riêng cho Bình Thạnh tại ô G20: `=COUNTIFS(C4:C18, "Bình Thạnh", F4:F18, "*hủy*")/COUNTIF(C4:C18, "Bình Thạnh")` (kỳ vọng 83.3%).
- Tính Tỷ lệ hủy chuyến riêng cho Quận 1 tại ô G21: `=COUNTIFS(C4:C18, "Quận 1", F4:F18, "*hủy*")/COUNTIF(C4:C18, "Quận 1")` (kỳ vọng 16.7%).
- So sánh và rút ra 2 phát hiện cốt lõi về nguyên nhân chênh lệch giữa hai địa bàn.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Đóng vai trò Chuyên viên Phân tích BI, đề xuất 2 quyết định quản trị kinh doanh cụ thể theo nguyên tắc SMART nhằm kéo giảm tỷ lệ hủy chuyến tại Bình Thạnh xuống dưới 10% trong vòng 2 tuần tới mà không làm tăng chi phí trợ giá.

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
  - Tính đúng công thức Tỷ lệ hủy chuyến tại ô E21: `=E20/E19` và định dạng phần trăm 1 chữ số thập phân; tính đúng Tổng doanh thu thất thoát tại ô E22: `=SUMIF(F4:F18, "*hủy*", E4:E18)` cho kết quả 248.000 VNĐ (10 Điểm). Tính đúng Tỷ lệ hủy chuyến phân rã cho Bình Thạnh tại ô G20: `=COUNTIFS(C4:C18, "Bình Thạnh", F4:F18, "*hủy*")/COUNTIF(C4:C18, "Bình Thạnh")` đạt 83.3% và Quận 1 tại ô G21 đạt 16.7% (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S01_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

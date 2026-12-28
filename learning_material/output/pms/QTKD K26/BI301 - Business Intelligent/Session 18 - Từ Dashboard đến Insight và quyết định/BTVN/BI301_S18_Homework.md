# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 18

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: CHUYỂN HÓA SỐ LIỆU THÀNH INSIGHT VÀ KỂ CHUYỆN DATA STORYTELLING TẠI TIKTOK SHOP</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 18: <strong>Session 18: Từ Dashboard đến Insight và quyết định</strong> | Doanh nghiệp: <strong>TikTok Shop Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Sau chiến dịch Mega Sale 11.11, TikTok Shop ghi nhận doanh số GMV kỷ lục nhưng tỷ lệ hoàn hàng tăng đột biến làm giảm biên lợi nhuận ròng. Bạn được yêu cầu chuyển đổi số liệu thô thành Insight sâu sắc, áp dụng cấu trúc kể chuyện SCR và nguyên lý BLUF để trình bày trước Ban Giám Đốc.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Ngành Hàng Mega Sale | GMV Đạt (Tỷ VNĐ) | GMV Kế Hoạch (Tỷ) | Tổng Đơn Đặt (Nghìn Đơn) | Đơn Hoàn Hủy (Nghìn Đơn) | AOV Trung Bình (VNĐ) | Thời Gian Giao (Ngày) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Thời Trang Nữ | 125.0 | 110.0 | 625.0 | 175.0 | 200.000 | 5.2 |
| Mỹ Phẩm Làm Đẹp | 85.0 | 75.0 | 340.0 | 40.8 | 250.000 | 3.5 |
| Thiết Bị Điện Tử Mini | 65.0 | 60.0 | 130.0 | 18.2 | 500.000 | 4.8 |
| Đồ Gia Dụng Thông Minh | 45.5 | 40.0 | 151.7 | 27.3 | 300.000 | 5.5 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày sự khác biệt bản chất giữa Observation (Quan sát bề mặt), Finding (Phát hiện định lượng) và Insight (Hiểu biết bản chất). Cho ví dụ cụ thể tương ứng với ngành hàng Thời Trang Nữ tại TikTok Shop.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích kỹ thuật Kể chuyện bằng Dữ liệu (Data Storytelling) theo khung SCR (Situation - Tình huống, Complication - Trở ngại, Resolution - Giải pháp) và Nguyên lý BLUF (Bottom Line Up Front).

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán các chỉ số chất lượng vận hành trên Excel:
- Tại ô H4, tính Tỷ lệ hoàn hủy đơn hàng của ngành Thời Trang Nữ bằng công thức: `=E4/D4` và sao chép xuống H7 (kỳ vọng Thời Trang Nữ là 28.0%, Mỹ Phẩm là 12.0%, Điện Tử là 14.0%, Gia Dụng là 18.0%).
- Tại ô I4, tính Giá trị GMV thất thoát do hoàn hủy bằng công thức: `=(E4*1000)*(F4/1000000000)` (kỳ vọng Thời Trang Nữ thất thoát 35.0 tỷ VNĐ).
- Tại ô J4, thiết lập công thức cảnh báo chất lượng: `=IF(H4>=0.2, "Báo Động Đỏ Hoàn Hàng", IF(H4>=0.15, "Cảnh Báo Vàng", "Vùng An Toàn"))`.
- Tại ô B8, tính Tổng GMV toàn sàn bằng hàm: `=SUM(B4:B7)` (kỳ vọng 320.5 tỷ VNĐ) và tính Tổng GMV thất thoát tại ô I8 bằng hàm: `=SUM(I4:I7)` (kỳ vọng 57.5 tỷ VNĐ).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Viết một đoạn phân tích Insight chuyên sâu giải thích tại sao ngành hàng Thời Trang Nữ lại có tỷ lệ hoàn hàng lên tới 28.0% (mối liên hệ giữa việc livestream chốt đơn cảm xúc, giao hàng chậm trễ 5.2 ngày và chính sách kiểm hàng đồng kiểm).

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo Bản tóm tắt điều hành Executive Summary 5 câu theo đúng cấu trúc BLUF - SCR và thiết lập Ma trận phân nhiệm RACI cho đề xuất 'Rút ngắn thời gian giao hàng xuống dưới 3 ngày'.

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
  - Tính đúng Tỷ lệ hoàn hủy tại H4: `=E4/D4` (28.0% cho Thời Trang Nữ), GMV thất thoát tại I4: `=(E4*1000)*(F4/1000000000)` (35.0 tỷ VNĐ) (10 Điểm). Thiết lập chuẩn xác cảnh báo tại J4: `=IF(H4>=0.2, "Báo Động Đỏ Hoàn Hàng", IF(H4>=0.15, "Cảnh Báo Vàng", "Vùng An Toàn"))`, tính tổng GMV B8: `=SUM(B4:B7)` (320.5 tỷ) và Tổng thất thoát I8: `=SUM(I4:I7)` cho 57.5 tỷ VNĐ (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S18_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

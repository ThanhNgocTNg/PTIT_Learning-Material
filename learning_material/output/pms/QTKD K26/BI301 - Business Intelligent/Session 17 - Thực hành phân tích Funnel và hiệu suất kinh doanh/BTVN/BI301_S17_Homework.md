# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 17

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: PHÂN TÍCH PHỄU ĐA KÊNH VÀ TỐI ƯU CHI PHÍ CPA TẠI TOPCV</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 17: <strong>Session 17: Thực hành phân tích Funnel và hiệu suất kinh doanh</strong> | Doanh nghiệp: <strong>TopCV Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Ban Giám đốc TopCV cần đánh giá hiệu quả kinh tế của 3 kênh tiếp cận ứng viên để phân bổ ngân sách tiếp thị. Bạn sẽ tính toán tỷ lệ chuyển đổi qua các bước và đo lường chi phí trên mỗi đơn nộp thành công (CPA).

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Kênh Tiếp Cận | Chi Phí Kênh (Triệu) | Lượt Xem Tin (B1) | Xem Chi Tiết (B2) | Nhấp Ứng Tuyển (B3) | Tải Lên CV (B4) | Nộp Thành Công (B5) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Tìm Kiếm Tự Nhiên (SEO) | 150 | 250.000 | 120.000 | 42.000 | 14.700 | 11.760 |
| Quảng Cáo Trả Phí (Paid Ads) | 1.200 | 200.000 | 75.000 | 18.000 | 3.600 | 2.160 |
| Bản Tin Email (Email MKT) | 80 | 50.000 | 30.000 | 7.500 | 1.950 | 1.268 |
| Mạng Xã Hội (Social Organic) | 120 | 150.000 | 60.000 | 15.000 | 4.200 | 2.940 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày tầm quan trọng của việc phân tích phễu đa kênh (Multi-channel Funnel Analysis) và giải thích tại sao không nên chỉ đánh giá kênh dựa trên số lượng truy cập ban đầu (Bước 1).

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Định nghĩa chỉ số Chi phí trên mỗi chuyển đổi (Cost Per Acquisition - CPA). Phân tích sự đánh đổi giữa Quy mô (Volume) và Hiệu quả chi phí (Cost Efficiency).

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán hiệu quả phễu và kinh tế trên Excel:
- Tại ô H4, tính Tỷ lệ chuyển đổi toàn phễu của kênh SEO bằng công thức: `=G4/C4` và sao chép xuống H7 (kỳ vọng SEO đạt 4.70%, Paid Ads đạt 1.08%, Email đạt 2.54%, Social đạt 1.96%).
- Tại ô I4, tính Chi phí trên mỗi hồ sơ nộp thành công (CPA) của kênh SEO bằng công thức: `=(B4*1000000)/G4` (kỳ vọng SEO là 12.755 VNĐ, Paid Ads là 555.556 VNĐ, Email là 63.091 VNĐ).
- Tại ô J4, thiết lập công thức đánh giá hiệu quả kinh tế kênh: `=IF(I4<=50000, "Kênh Hiệu Quả Vượt Trội", IF(I4<=200000, "Kênh Chấp Nhận Được", "Kênh Chi Phí Quá Cao"))`.
- Tại ô B8, tính Tổng chi phí tiếp thị toàn bộ các kênh bằng hàm: `=SUM(B4:B7)` (kỳ vọng 1.550 triệu VNĐ) và tính Tổng số hồ sơ nộp thành công tại ô G8 bằng hàm: `=SUM(G4:G7)` (kỳ vọng 18.128 hồ sơ).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Tính chỉ số CPA trung bình toàn nền tảng tại ô I8 bằng công thức: `=(B8*1000000)/G8` (kỳ vọng 85.503 VNĐ) và so sánh sự chênh lệch gấp hơn 43 lần giữa kênh Paid Ads và kênh SEO.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo bản đề xuất tái cơ cấu ngân sách tiếp thị: Đề xuất cắt giảm 40% ngân sách Paid Ads để tái đầu tư nâng cấp hạ tầng SEO và hệ thống cá nhân hóa Email Marketing.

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
  - Tính đúng Tỷ lệ chuyển đổi toàn phễu tại H4: `=G4/C4` (4.70%) và CPA tại I4: `=(B4*1000000)/G4` (12.755 VNĐ cho SEO, 555.556 VNĐ cho Paid Ads) (10 Điểm). Thiết lập chuẩn xác logic đánh giá tại J4: `=IF(I4<=50000, "Kênh Hiệu Quả Vượt Trội", IF(I4<=200000, "Kênh Chấp Nhận Được", "Kênh Chi Phí Quá Cao"))`, tính đúng Tổng chi phí B8: `=SUM(B4:B7)` (1.550 triệu), Tổng đơn G8: `=SUM(G4:G7)` (18.128 đơn) và CPA trung bình I8: `=(B8*1000000)/G8` cho 85.503 VNĐ (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S17_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

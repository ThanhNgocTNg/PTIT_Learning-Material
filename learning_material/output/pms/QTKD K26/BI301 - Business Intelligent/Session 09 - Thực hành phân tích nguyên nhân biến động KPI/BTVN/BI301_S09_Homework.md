# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 09

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: KIỂM ĐỊNH GIẢ THUYẾT VÀ CHẨN ĐOÁN NGUYÊN NHÂN CỐT LÕI TẠI SHOPEEFOOD</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 09: <strong>Session 09: Thực hành phân tích nguyên nhân biến động KPI</strong> | Doanh nghiệp: <strong>ShopeeFood Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Dựa trên các giả thuyết đã đề xuất ở Session 08, bạn nhận được dữ liệu hành vi sử dụng mã voucher của 4 phân khúc khách hàng trọng điểm. Bạn sẽ thực hiện kiểm định số liệu thực nghiệm để chứng minh hoặc bác bỏ giả thuyết về chính sách khuyến mãi.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Phân Khúc KH | Tỷ Lệ Áp Mã Cũ (%) | Tỷ Lệ Áp Mã Mới (%) | AOV Cũ (VNĐ) | AOV Mới (VNĐ) | Tần Suất Cũ (Đơn/Tuần) | Tần Suất Mới (Đơn/Tuần) | Churn Rate Cũ (%) | Churn Rate Mới (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Văn Phòng Trung Tâm | 68.0% | 18.0% | 185.000 | 140.000 | 4.5 | 2.1 | 8.2% | 28.5% |
| Sinh Viên Đại Học | 22.0% | 45.0% | 38.000 | 32.000 | 2.9 | 3.8 | 12.0% | 9.0% |
| Công Sở Ngoại Thành | 52.0% | 25.0% | 120.000 | 95.000 | 3.2 | 1.8 | 10.5% | 22.4% |
| Hộ Gia Đình | 40.0% | 20.0% | 160.000 | 135.000 | 2.0 | 1.2 | 9.1% | 19.8% |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày chu trình kiểm định giả thuyết trong phân tích kinh doanh: Từ Quan sát hiện tượng -> Hình thành giả thuyết -> Xác định dữ liệu kiểm chứng -> Đo lường tương quan -> Kết luận nguyên nhân.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân biệt sự khác biệt bản chất giữa Mối tương quan (Correlation) và Mối quan hệ Nhân quả (Causation). Đưa ra ví dụ cảnh báo về việc nhầm lẫn giữa tương quan và nhân quả trong phân tích khuyến mãi.

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán kiểm định trên Excel:
- Tại ô J4, tính Tỷ lệ thay đổi AOV của phân khúc Văn Phòng bằng công thức: `=(E4-D4)/D4` (kỳ vọng giảm -24.3%).
- Tại ô K4, tính Tỷ lệ thay đổi Tần suất đặt hàng bằng công thức: `=(G4-F4)/F4` (kỳ vọng giảm -53.3%).
- Tại ô L4, tính Độ lệch Churn Rate (Tỷ lệ rời bỏ) bằng công thức: `=I4-H4` (kỳ vọng tăng vọt +20.3% điểm).
- Tại ô M4, thiết lập công thức xác thực giả thuyết: `=IF(AND(J4<-0.15, L4>0.1), "Xác Thực Giả Thuyết (Confirmed)", "Bác Bỏ (Rejected)")`.

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Đóng gói Ma trận Xác thực Giả thuyết (Hypothesis Validation Matrix) cho cả 4 phân khúc và làm rõ sự phân hóa hành vi đối lập giữa nhóm Sinh viên và nhóm Văn phòng.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo Báo cáo Kết luận Chẩn đoán (Diagnostic Conclusion Report) dài 1 trang và đề xuất chính sách voucher phân tầng mới cho ShopeeFood.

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
  - Tính đúng Tỷ lệ thay đổi AOV tại ô J4: `=(E4-D4)/D4` (-24.3%), Tỷ lệ thay đổi tần suất tại K4: `=(G4-F4)/F4` (-53.3%) (10 Điểm). Tính đúng độ lệch Churn Rate tại L4: `=I4-H4` (+20.3% điểm) và công thức logic xác thực tại M4: `=IF(AND(J4<-0.15, L4>0.1), "Xác Thực Giả Thuyết (Confirmed)", "Bác Bỏ (Rejected)")` (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S09_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

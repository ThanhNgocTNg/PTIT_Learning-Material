# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 16

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: MÔ HÌNH HÓA PHỄU TUYỂN DỤNG VÀ PHÂN TÍCH ĐIỂM NGHẼN TẠI TOPCV</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 16: <strong>Session 16: Phân tích Funnel và hiệu quả chuyển đổi</strong> | Doanh nghiệp: <strong>TopCV Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Nền tảng tuyển dụng TopCV ghi nhận lượng ứng viên rời bỏ quy trình ứng tuyển tăng cao. Bạn được giao nhiệm vụ mô hình hóa Phễu chuyển đổi 5 bước, tính toán tỷ lệ Drop-off và xác định điểm nghẽn cổ chai (Bottleneck) lớn nhất.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Bước Phễu | Tên Hành Động | Số Lượng User | Số User Kỳ Trước | Tỷ Lệ Chuyển Đổi Từng Bước (%) | Tỷ Lệ Rơi Rớt Drop-off (%) | Tỷ Lệ Toàn Phễu (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Bước 1 | Xem Danh Sách Tin Tuyển Dụng | 500.000 | 450.000 | 100.0% | 0.0% | 100.0% |
| Bước 2 | Xem Chi Tiết Tin Tuyển Dụng | 225.000 | 210.000 | - | - | - |
| Bước 3 | Nhấp Nút Ứng Tuyển Ngay | 67.500 | 70.000 | - | - | - |
| Bước 4 | Tải Lên / Chọn Hồ Sơ CV | 20.250 | 24.500 | - | - | - |
| Bước 5 | Xác Nhận Nộp Đơn Thành Công | 15.188 | 18.000 | - | - | - |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày định nghĩa Phễu chuyển đổi (Conversion Funnel) và phân biệt sự khác nhau giữa Macro-conversion (Mục tiêu chuyển đổi cốt lõi) và Micro-conversions (Các bước chuyển đổi thành phần).

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Định nghĩa Điểm nghẽn cổ chai (Bottleneck) và Tỷ lệ rơi rớt (Drop-off Rate). Tại sao một bước có tỷ lệ Drop-off cao chưa chắc đã là điểm nghẽn gây thiệt hại lớn nhất nếu lượng lưu lượng đầu vào của bước đó quá nhỏ?

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán các chỉ số phễu trên bảng dữ liệu Excel:
- Tại ô E5, tính Tỷ lệ chuyển đổi từng bước của Bước 2 bằng công thức: `=C5/C4` và sao chép xuống E8 (kỳ vọng Bước 2 là 45.0%, Bước 3 là 30.0%, Bước 4 là 30.0%, Bước 5 là 75.0%).
- Tại ô F5, tính Tỷ lệ rơi rớt Drop-off từng bước bằng công thức: `=1-E5` và sao chép xuống F8 (kỳ vọng Bước 2 rớt 55.0%, Bước 3 rớt 70.0%, Bước 4 rớt 70.0%, Bước 5 rớt 25.0%).
- Tại ô G5, tính Tỷ lệ chuyển đổi toàn phễu bằng công thức: `=C5/$C$4` và sao chép xuống G8 (kỳ vọng Bước 5 hoàn tất nộp đơn đạt 3.04%).
- Tại ô H5, thiết lập công thức xác định điểm rơi lớn nhất: `=IF(F5=MAX($F$5:$F$8), "Điểm Nghẽn Cổ Chai (Bottleneck)", "Bình Thường")`.

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Tính số lượng ứng viên bị thất thoát tuyệt đối giữa Bước 3 và Bước 4 tại ô C10 bằng công thức: `=C6-C7` (kỳ vọng mất đi 47.250 ứng viên tiềm năng) và giải thích nguyên nhân tâm lý/công nghệ khiến người dùng bỏ cuộc ở bước nộp CV.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Đề xuất 2 giải pháp tối ưu hóa tỷ lệ chuyển đổi (CRO) tại Bước 4: Ứng dụng tính năng 'Nộp nhanh bằng hồ sơ TopCV Profile 1-Click' và cơ chế tự động điền thông tin bằng AI.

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
  - Tính đúng Tỷ lệ chuyển đổi từng bước tại E5: `=C5/C4` (45.0%), Tỷ lệ rơi rớt tại F5: `=1-E5` (55.0%) (10 Điểm). Tính đúng Tỷ lệ toàn phễu tại G5: `=C5/$C$4` (đạt 3.04% tại Bước 5), công thức logic Bottleneck tại H5: `=IF(F5=MAX($F$5:$F$8), "Điểm Nghẽn Cổ Chai (Bottleneck)", "Bình Thường")` và số ứng viên thất thoát C10: `=C6-C7` cho 47.250 ứng viên (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S16_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 02

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: XÂY DỰNG CÂY CHỈ SỐ KPI TREE CHO CHUỖI CÀ PHÊ PHÚC LONG</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 02: <strong>Session 02: Từ vấn đề kinh doanh đến hệ thống chỉ số</strong> | Doanh nghiệp: <strong>Phúc Long Coffee & Tea</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Doanh thu chuỗi Phúc Long tại TP.HCM sụt giảm 15 tỷ đồng trong Quý 3. Giám đốc Kinh doanh cho rằng 'khách hàng lười ra đường', trong khi Giám đốc Tiếp thị lại đề xuất 'giảm giá 50% toàn bộ đồ uống'. Bạn được giao nhiệm vụ phân rã bài toán kinh doanh bằng Cây chỉ số KPI Tree 3 tầng, phân biệt rõ Leading và Lagging Indicators và áp dụng các công thức tính toán chuẩn xác.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã Cửa Hàng | Quận | Doanh Thu Thực Tế (Triệu) | Doanh Thu Target (Triệu) | Lượt Khách (Lượt) | AOV Thực Tế (VNĐ) | Tỷ Lệ Khách Quay Lại (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PL-01 | Quận 1 | 1.850 | 2.200 | 28.500 | 64.912 | 42.0% |
| PL-02 | Quận 1 | 1.920 | 2.100 | 29.000 | 66.207 | 44.5% |
| PL-03 | Quận 3 | 1.420 | 1.650 | 23.200 | 61.207 | 38.0% |
| PL-04 | Quận 3 | 1.380 | 1.550 | 22.800 | 60.526 | 36.5% |
| PL-05 | Quận 5 | 980 | 1.200 | 18.100 | 54.144 | 31.0% |
| PL-06 | Quận 7 | 1.650 | 1.800 | 25.000 | 66.000 | 45.0% |
| PL-07 | Quận 10 | 1.350 | 1.700 | 24.500 | 55.102 | 29.0% |
| PL-08 | Bình Thạnh | 1.250 | 1.450 | 21.000 | 59.524 | 35.0% |
| PL-09 | Tân Bình | 1.100 | 1.300 | 20.000 | 55.000 | 28.0% |
| PL-10 | Thủ Đức | 1.550 | 1.600 | 27.200 | 56.985 | 33.0% |
| PL-11 | Gò Vấp | 1.050 | 1.250 | 19.500 | 53.846 | 27.5% |
| PL-12 | Phú Nhuận | 1.280 | 1.400 | 21.500 | 59.535 | 34.0% |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày sự khác biệt bản chất giữa Measure (Số đo), Metric (Chỉ số) và KPI (Chỉ số hiệu suất cốt lõi) qua các ví dụ thực tế tại Phúc Long.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích mối quan hệ nhân quả giữa Leading Indicators (Chỉ số dẫn dắt) và Lagging Indicators (Chỉ số kết quả). Chỉ ra 2 Leading Indicators có thể giúp Phúc Long dự báo sớm sự sụt giảm doanh thu.

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán trên bảng dữ liệu tại các ô chỉ định:
- Tại ô G4, tính Tỷ lệ đạt kế hoạch doanh thu của cửa hàng PL-01 bằng công thức: `=C4/D4` và sao chép xuống G15 (kỳ vọng PL-01 đạt 84.1%).
- Tại ô H4, tính Độ lệch tuyệt đối The Gap bằng công thức: `=C4-D4` và sao chép xuống H15 (kỳ vọng PL-01 lệch -350 triệu đồng).
- Tại ô C16, tính Tổng doanh thu thực tế toàn chuỗi bằng hàm: `=SUM(C4:C15)` (kỳ vọng 16.780 triệu đồng).
- Tại ô D16, tính Tổng target giao bằng hàm: `=SUM(D4:D15)` (kỳ vọng 19.200 triệu đồng).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Vẽ sơ đồ Cây chỉ số KPI Tree phân cấp 3 tầng: Tầng 1 (Doanh thu) = Tầng 2 (Lượt khách x AOV). Phân rã tiếp Tầng 3 của Lượt khách (Khách mới + Khách quay lại) và AOV (Số lượng món x Đơn giá trung bình). Đối chiếu số liệu của cửa hàng có độ lệch The Gap lớn nhất (PL-07 tại Quận 10 lệch -350 triệu, đạt 79.4%).

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Đánh giá đề xuất 'giảm giá 50% toàn bộ đồ uống' của Giám đốc Tiếp thị dựa trên cơ chế vận hành của KPI Tree và đề xuất giải pháp thay thế tập trung vào việc gia tăng món kèm (Cross-selling) để kéo tăng AOV.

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
  - Tính đúng công thức Tỷ lệ đạt kế hoạch tại ô G4: `=C4/D4` định dạng phần trăm 1 chữ số thập phân, sao chép đến G15 (10 Điểm). Tính đúng công thức Độ lệch The Gap tại ô H4: `=C4-D4`, tổng doanh thu tại C16: `=SUM(C4:C15)` cho 16.780 triệu và tổng target tại D16: `=SUM(D4:D15)` cho 19.200 triệu đồng (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S02_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

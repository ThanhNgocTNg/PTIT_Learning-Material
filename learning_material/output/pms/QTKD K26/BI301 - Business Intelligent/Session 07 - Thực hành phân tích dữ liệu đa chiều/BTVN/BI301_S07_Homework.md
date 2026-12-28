# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 07

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: XÂY DỰNG BÁO CÁO PIVOTTABLE ĐA CHIỀU VÀ CALCULATED FIELDS TẠI FPT SHOP</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 07: <strong>Session 07: Thực hành phân tích dữ liệu đa chiều</strong> | Doanh nghiệp: <strong>FPT Shop & F.Studio</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Để phục vụ cuộc họp giao ban hàng tháng, Ban Giám đốc FPT Shop yêu cầu xây dựng báo cáo phân tích hiệu suất kinh doanh kết hợp PivotTable, các trường tính toán Calculated Fields và bộ lọc Slicer tương tác.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Tháng | Vùng Kinh Doanh | Ngành Hàng | Doanh Thu Bán (Tỷ) | Doanh Thu Target (Tỷ) | Doanh Thu Kỳ Trước (Tỷ) | Chi Phí Bán Hàng (Triệu) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2024-05 | Miền Bắc | Smartphone | 45.2 | 42.0 | 38.5 | 850 |
| 2024-05 | Miền Bắc | Laptop | 28.6 | 30.0 | 27.2 | 620 |
| 2024-05 | Miền Nam | Smartphone | 58.4 | 55.0 | 50.1 | 1.100 |
| 2024-05 | Miền Nam | Phụ Kiện | 12.5 | 15.0 | 11.8 | 350 |
| 2024-06 | Miền Bắc | Smartphone | 48.0 | 44.0 | 40.2 | 900 |
| 2024-06 | Miền Bắc | Laptop | 32.1 | 31.0 | 29.0 | 650 |
| 2024-06 | Miền Nam | Smartphone | 62.0 | 58.0 | 52.5 | 1.250 |
| 2024-06 | Miền Nam | Phụ Kiện | 11.8 | 16.0 | 12.2 | 380 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày các bước thiết lập PivotTable đa chiều trên Excel với các vùng Rows (Hàng), Columns (Cột), Values (Giá trị) và Filters (Bộ lọc).

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân biệt sự khác nhau giữa Calculated Field (Trường tính toán trên tổng) và Calculated Item (Phần tử tính toán) trong PivotTable. Khi nào nên dùng loại nào?

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán trên bảng dữ liệu bằng công thức chuyên sâu:
- Tại ô H4, tính Tỷ lệ chi phí bán hàng trên doanh thu bằng công thức: `=(G4/1000)/D4` và sao chép xuống H11 (kỳ vọng Smartphone Miền Bắc Tháng 5 chiếm 1.88%).
- Tại ô I4, tính Tốc độ tăng trưởng doanh thu so với kỳ trước bằng công thức: `=(D4-F4)/F4` (kỳ vọng đạt +17.4%).
- Tại ô J4, tính Độ lệch doanh thu tuyệt đối bằng công thức: `=D4-E4` (kỳ vọng vượt +3.2 tỷ VNĐ).
- Tại ô D12, tính Tổng doanh thu toàn bộ các kỳ bằng hàm: `=SUM(D4:D11)` (kỳ vọng 298.6 tỷ VNĐ).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Xây dựng bảng tổng hợp 2 chiều: Dòng là Ngành Hàng, Cột là Vùng Kinh Doanh, Giá trị là Tổng Doanh Thu Tháng 06. Nhận xét ngành hàng nào đang có sức bật tăng trưởng mạnh mẽ nhất.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo Bản ghi nhớ Phát hiện Kinh doanh (Business Findings Memo) tóm tắt 3 kết luận then chốt gửi Giám đốc Kinh doanh Vùng Miền Nam.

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
  - Tính đúng Tỷ lệ chi phí trên doanh thu tại ô H4: `=(G4/1000)/D4` (10 Điểm). Tính đúng Tăng trưởng tại I4: `=(D4-F4)/F4`, Độ lệch tại J4: `=D4-E4` và Tổng doanh thu tại D12: `=SUM(D4:D11)` cho 298.6 tỷ VNĐ (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S07_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

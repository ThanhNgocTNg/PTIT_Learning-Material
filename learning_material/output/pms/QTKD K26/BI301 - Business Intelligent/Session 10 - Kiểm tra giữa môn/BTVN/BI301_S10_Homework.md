# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 10

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: BÀI TẬP TỔNG HỢP KIỂM TRA ĐÁNH GIÁ NĂNG LỰC GIỮA MÔN BI301</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 10: <strong>Session 10: Kiểm tra giữa môn</strong> | Doanh nghiệp: <strong>Tập đoàn Bán lẻ Tiêu dùng Đa ngành</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Bài tập về nhà tổng hợp giữa môn yêu cầu sinh viên tích hợp toàn diện các chuẩn đầu ra từ Session 01 đến Session 09 trên bộ dữ liệu kinh doanh đa ngành gồm 12 dòng giao dịch. Sinh viên cần rà soát dữ liệu, tính toán các chỉ số tài chính, phân rã đa chiều và đề xuất giải pháp quản trị.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã Đơn | Ngày | Mã KH | Nhóm Hàng | Doanh Số Thực Tế (Triệu) | Doanh Số Target (Triệu) | Giá Vốn COGS (Triệu) | Trạng Thái Dữ Liệu |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MD-01 | 2024-06-01 | KH-101 | F&B | 12.5 | 10.0 | 7.5 | Hợp lệ |
| MD-02 | 2024-06-01 | KH-102 | FMCG | 8.2 | 9.0 | 5.8 | Hợp lệ |
| MD-03 | 2024-06-02 | NULL | Gia Dụng | 15.0 | 14.0 | 9.0 | Thiếu Mã KH |
| MD-04 | 2024-06-02 | KH-104 | FMCG | 7.8 | 8.5 | 5.2 | Hợp lệ |
| MD-05 | 2024-06-03 | KH-105 | Thời Trang | 22.0 | 18.0 | 11.0 | Hợp lệ |
| MD-06 | 2024-06-03 | KH-102 | FMCG | 8.2 | 9.0 | 5.8 | Trùng Lặp |
| MD-07 | 2024-06-04 | KH-107 | Gia Dụng | -5.0 | 12.0 | 3.0 | Giá Trị Âm |
| MD-08 | 2024-06-04 | KH-108 | Thời Trang | 120.0 | 20.0 | 60.0 | Giá Trị Ngoại Lai |
| MD-09 | 2024-06-05 | KH-109 | F&B | 14.0 | 12.0 | 8.4 | Hợp lệ |
| MD-10 | 2024-06-05 | KH-110 | FMCG | 9.5 | 9.5 | 6.2 | Hợp lệ |
| MD-11 | 2024-06-06 | KH-111 | Gia Dụng | 11.0 | 13.0 | 7.0 | Hợp lệ |
| MD-12 | 2024-06-06 | KH-112 | Thời Trang | 18.5 | 16.0 | 9.5 | Hợp lệ |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Tái hiện và phân biệt 4 chuẩn mực cốt lõi đã học: Mô hình DIKW, Mô hình Star Schema, Phân loại MECE và 5 nhóm lỗi chất lượng dữ liệu.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Giải thích mối liên kết từ Business Problem -> Business Question -> KPI Tree -> Phân tích Đa chiều -> Chẩn đoán Nguyên nhân trong một dự án BI hoàn chỉnh.

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán trên bảng dữ liệu bằng các công thức chuẩn mực:
- Tại ô I4, tính Tỷ lệ đạt KPI Doanh thu của đơn MD-01 bằng công thức: `=E4/F4` (kỳ vọng 125.0%).
- Tại ô J4, tính Lợi nhuận gộp bằng công thức: `=E4-G4` (kỳ vọng 5.0 triệu VNĐ).
- Tại ô K4, tính Biên lợi nhuận gộp Gross Margin % bằng công thức: `=J4/E4` (kỳ vọng 40.0%).
- Tại ô L4, thiết lập công thức đánh giá toàn diện: `=IF(OR(H4="Trùng Lặp", H4="Giá Trị Âm", H4="Giá Trị Ngoại Lai"), "Loại Bỏ", IF(AND(I4>=1, K4>=0.3), "Hiệu Quả Cao", "Bình Thường"))`.

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Loại bỏ 3 bản ghi dị biệt (MD-06, MD-07, MD-08) và tính lại Doanh thu thực tế chuẩn tại ô E16 bằng hàm: `=SUMIFS(E4:E15, L4:L15, "<>Loại Bỏ")` (kỳ vọng đạt 102.5 triệu VNĐ).

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo Báo cáo Quản trị Điều hành tổng kết nửa đầu môn học, chỉ ra ngành hàng có tỷ suất sinh lời tốt nhất và đề xuất định hướng chiến lược bán hàng quý tới.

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
  - Tính đúng Tỷ lệ đạt KPI tại I4: `=E4/F4`, Lợi nhuận gộp tại J4: `=E4-G4` và Biên lợi nhuận gộp tại K4: `=J4/E4` (10 Điểm). Thiết lập đúng công thức logic đánh giá tại L4: `=IF(OR(H4="Trùng Lặp", H4="Giá Trị Âm", H4="Giá Trị Ngoại Lai"), "Loại Bỏ", IF(AND(I4>=1, K4>=0.3), "Hiệu Quả Cao", "Bình Thường"))` và tính đúng doanh thu chuẩn tại E16: `=SUMIFS(E4:E15, L4:L15, "<>Loại Bỏ")` cho 102.5 triệu VNĐ (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S10_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

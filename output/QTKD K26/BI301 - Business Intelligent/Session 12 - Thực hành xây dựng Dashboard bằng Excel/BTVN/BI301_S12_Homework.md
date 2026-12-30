# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 12

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: XÂY DỰNG BẢNG ĐIỀU KHIỂN QUẢN TRỊ KINH DOANH TRÊN EXCEL TẠI PHARMACITY</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 12: <strong>Session 12: Thực hành xây dựng Dashboard bằng Excel</strong> | Doanh nghiệp: <strong>Pharmacity Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Bạn nhận được tập dữ liệu tổng hợp kết quả kinh doanh 6 tháng của 8 chi nhánh nhà thuốc Pharmacity trọng điểm. Bạn sẽ thực hành tổ chức kiến trúc 3 tầng bảng tính và áp dụng các công thức liên kết để xây dựng Dashboard quản trị tự động.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã Chi Nhánh | Quận | Vùng | Doanh Thu Thực Tế (Triệu) | Target Doanh Thu (Triệu) | Chi Phí Vận Hành (Triệu) | Lượt Khách (Lượt) | Doanh Thu Kỳ Trước (Triệu) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PMC-01 | Quận 1 | TP.HCM | 1.850 | 1.700 | 380 | 15.200 | 1.620 |
| PMC-02 | Quận 3 | TP.HCM | 1.420 | 1.500 | 320 | 12.800 | 1.390 |
| PMC-03 | Bình Thạnh | TP.HCM | 1.680 | 1.600 | 350 | 14.500 | 1.550 |
| PMC-04 | Cầu Giấy | Hà Nội | 1.950 | 1.800 | 410 | 16.800 | 1.720 |
| PMC-05 | Hoàn Kiếm | Hà Nội | 1.750 | 1.650 | 370 | 14.900 | 1.600 |
| PMC-06 | Đống Đa | Hà Nội | 1.350 | 1.450 | 310 | 11.800 | 1.300 |
| PMC-07 | Hải Châu | Đà Nẵng | 1.250 | 1.300 | 280 | 10.500 | 1.180 |
| PMC-08 | Ninh Kiều | Cần Thơ | 1.100 | 1.200 | 250 | 9.500 | 1.050 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày cấu trúc 3 tầng chuẩn mực của một tệp Excel Dashboard chuyên nghiệp: Tầng 1 (Raw_Data), Tầng 2 (Calculations / Staging), Tầng 3 (Dashboard_View). Nêu lý do tại sao không bao giờ vẽ biểu đồ trực tiếp từ dữ liệu thô.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích vai trò của bộ lọc Slicer, Timeline và Camera Tool trong việc tạo trải nghiệm tương tác mượt mà cho người dùng Excel.

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán trên bảng số liệu bằng các công thức chuẩn mực:
- Tại ô I4, tính Giá trị đơn trung bình AOV của chi nhánh PMC-01 bằng công thức: `=(D4*1000000)/G4` và sao chép xuống I11 (kỳ vọng đạt 121.711 VNĐ).
- Tại ô J4, tính Tỷ lệ đạt kế hoạch Target bằng công thức: `=D4/E4` (kỳ vọng đạt 108.8%).
- Tại ô K4, tính Tốc độ tăng trưởng MoM bằng công thức: `=(D4-H4)/H4` (kỳ vọng đạt +14.2%).
- Tại ô L4, tính Lợi nhuận gộp ước tính bằng công thức: `=D4-F4` (kỳ vọng 1.470 triệu VNĐ).
- Tại ô M4, tính Xếp hạng doanh thu toàn chuỗi bằng hàm: `=RANK.EQ(D4, $D$4:$D$11, 0)` (kỳ vọng PMC-04 Cầu Giấy hạng 1, PMC-01 Quận 1 hạng 2).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Tại ô D12, tính Tổng doanh thu toàn chuỗi bằng hàm: `=SUM(D4:D11)` (kỳ vọng 12.350 triệu VNĐ) và tính Doanh thu bình quân mỗi chi nhánh tại ô D13 bằng hàm: `=AVERAGE(D4:D11)` (kỳ vọng 1.543,75 triệu VNĐ). Tính riêng Tổng doanh thu khu vực Hà Nội bằng hàm: `=SUMIF(C4:C11, "Hà Nội", D4:D11)` (kỳ vọng 5.050 triệu VNĐ).

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo báo cáo tóm tắt 3 phát hiện hiệu suất gửi Giám đốc Bán lẻ Toàn quốc, chỉ rõ chi nhánh cần cải thiện tỷ lệ đạt kế hoạch.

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
  - Tính đúng công thức AOV tại I4: `=(D4*1000000)/G4` (121.711 VNĐ), Tỷ lệ đạt target tại J4: `=D4/E4` (108.8%), Tăng trưởng MoM tại K4: `=(D4-H4)/H4` (14.2%) (10 Điểm). Tính đúng Lợi nhuận tại L4: `=D4-F4`, Xếp hạng tại M4: `=RANK.EQ(D4, $D$4:$D$11, 0)`, Tổng doanh thu tại D12: `=SUM(D4:D11)` cho 12.350 triệu và Tổng doanh thu Hà Nội `=SUMIF(C4:C11, "Hà Nội", D4:D11)` cho 5.050 triệu VNĐ (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S12_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

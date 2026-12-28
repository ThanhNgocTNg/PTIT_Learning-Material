# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 03

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: XÂY DỰNG HỒ SƠ BI REQUIREMENT BRIEF VÀ HỆ THỐNG THRESHOLD TẠI PHÚC LONG</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 03: <strong>Session 03: Thực hành xác định vấn đề và xây dựng KPI</strong> | Doanh nghiệp: <strong>Phúc Long Coffee & Tea</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Dự án BI tại Phúc Long bước vào giai đoạn thiết lập tài liệu yêu cầu nghiệp vụ chính thức. Ban Giám đốc yêu cầu bạn xây dựng hệ thống ngưỡng cảnh báo (Threshold) đa cấp và hoàn thiện Từ điển chỉ số KPI Dictionary để phục vụ việc tự động hóa cảnh báo vận hành.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã KPI | Tên Chỉ Số Đo Lường | Đơn Vị Tính | Kỳ Trước | Target Kỳ Này | Thực Tế Đạt | Tần Suất Đo | Trọng Số (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| KPI-01 | Doanh Thu Bán Hàng Thuần | Tỷ VNĐ | 95.0 | 100.0 | 85.0 | Tuần / Tháng | 25% |
| KPI-02 | Tổng Lượt Giao Dịch | Triệu Lượt | 1.55 | 1.60 | 1.45 | Ngày / Tuần | 15% |
| KPI-03 | Giá Trị Đơn Trung Bình AOV | VNĐ | 61.300 | 62.500 | 58.600 | Ngày / Tuần | 15% |
| KPI-04 | Tỷ Lệ Khách Hàng Thân Thiết | % | 38.0% | 40.0% | 32.5% | Tháng | 15% |
| KPI-05 | Thời Gian Phục Vụ Trung Bình | Phút | 4.8 | 4.5 | 6.8 | Giờ / Ngày | 10% |
| KPI-06 | Tỷ Lệ Hao Hụt Nguyên Liệu | % | 2.1% | 2.0% | 3.4% | Tuần | 10% |
| KPI-07 | Điểm Hài Lòng Khách Hàng CSAT | Điểm (1-5) | 4.3 | 4.5 | 3.8 | Tuần / Tháng | 10% |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày cấu trúc tiêu chuẩn của một Hồ sơ Yêu cầu Nghiệp vụ BI (BI Requirement Brief) và giải thích vai trò của ma trận phân quyền Stakeholder.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích nguyên lý thiết lập 3 ngưỡng quản trị: Ngưỡng Xanh (Đạt kỳ vọng), Ngưỡng Vàng (Cảnh báo biến động), và Ngưỡng Đỏ (Báo động can thiệp khẩn cấp). Tại sao chỉ số thời gian phục vụ và tỷ lệ hao hụt lại có quy tắc ngưỡng ngược chiều so với chỉ số doanh thu?

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán trên bảng dữ liệu tại các ô chỉ định:
- Tại ô I4, tính Tỷ lệ hoàn thành KPI Doanh thu bằng công thức: `=F4/E4` (kỳ vọng 85.0%).
- Tại ô I8, tính Tỷ lệ hoàn thành KPI Thời gian phục vụ (chỉ số càng thấp càng tốt) bằng công thức: `=E8/F8` (kỳ vọng 66.2%).
- Tại ô J4, thiết lập công thức lồng điều kiện xác định Trạng thái Ngưỡng cảnh báo: `=IF(I4>=0.95, "Xanh Đạt", IF(I4>=0.85, "Vàng Cảnh Báo", "Đỏ Báo Động"))`.
- Tại ô K4, tính Điểm hiệu suất có trọng số bằng công thức: `=I4*H4` và sao chép xuống K10. Tính Tổng điểm hiệu suất toàn chuỗi tại K11 bằng hàm: `=SUM(K4:K10)`.

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Lập Bảng Từ điển Chỉ số (KPI Dictionary) chi tiết cho 2 chỉ số có mức độ suy giảm nặng nề nhất (Thời gian phục vụ và Tỷ lệ khách thân thiết), bao gồm: Mục tiêu quản trị, Công thức toán học, Nguồn dữ liệu, Bên chịu trách nhiệm và Hành động khi chạm ngưỡng đỏ.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo bản thông báo khẩn cấp (Operational Alert) gửi Giám đốc Vận hành chuỗi chỉ ra 2 điểm nghẽn nghiêm trọng tại cửa hàng và đề xuất quy trình phản ứng nhanh trong 48 giờ.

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
  - Tính đúng công thức Tỷ lệ hoàn thành tại I4: `=F4/E4`, công thức nghịch đảo tại I8: `=E8/F8` (10 Điểm). Thiết lập chuẩn xác công thức logic phân ngưỡng tại ô J4: `=IF(I4>=0.95, "Xanh Đạt", IF(I4>=0.85, "Vàng Cảnh Báo", "Đỏ Báo Động"))` và tính đúng Tổng điểm hiệu suất có trọng số tại K11: `=SUM(K4:K10)` (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S03_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

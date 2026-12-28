# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 15

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: XÂY DỰNG BIỂU ĐỒ PARETO 80/20 VÀ BÁO CÁO HIỆU SUẤT TẠI HASAKI</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 15: <strong>Session 15: Thực hành phân tích khách hàng và sản phẩm</strong> | Doanh nghiệp: <strong>Hasaki Beauty & Clinic</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Tiếp tục bài toán tối ưu danh mục tại Hasaki, bạn nhận được dữ liệu doanh số của 8 ngành hàng mỹ phẩm chủ lực. Bạn sẽ thực hành tính toán tỷ trọng tích lũy, phân nhóm ABC và vẽ biểu đồ Pareto 80/20.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã Ngành Hàng | Tên Ngành Hàng Mỹ Phẩm | Doanh Số Tháng (Triệu VNĐ) | Số Lượng Bán (Sản Phẩm) | Biên Lợi Nhuận Gộp (%) | Xếp Hạng Doanh Số |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CAT-01 | Kem Chống Nắng Phổ Rộng | 3.500 | 14.000 | 38.0% | 1 |
| CAT-02 | Nước Tẩy Trang Sâu | 2.800 | 18.500 | 32.0% | 2 |
| CAT-03 | Serum Phục Hồi B5 | 1.700 | 6.800 | 45.0% | 3 |
| CAT-04 | Kem Dưỡng Ẩm Chuyên Sâu | 900 | 4.500 | 35.0% | 4 |
| CAT-05 | Mặt Nạ Giấy Dưỡng Ẩm | 550 | 15.000 | 28.0% | 5 |
| CAT-06 | Sữa Rửa Mặt Tạo Bọt | 450 | 5.200 | 30.0% | 6 |
| CAT-07 | Sữa Tắm Dưỡng Thể | 350 | 3.200 | 25.0% | 7 |
| CAT-08 | Dụng Cụ Trang Điểm | 250 | 4.800 | 40.0% | 8 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày nguyên lý Pareto 80/20 trong quản trị danh mục sản phẩm và giải thích cơ chế phân loại hàng tồn kho theo phương pháp ABC.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích mối quan hệ giữa Doanh số và Biên lợi nhuận: Tại sao ngành hàng Serum B5 dù doanh số đứng thứ 3 nhưng lại là 'ngôi sao lợi nhuận' của chuỗi?

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán các chỉ số Pareto trên Excel:
- Tại ô C12, tính Tổng doanh số toàn bộ ngành hàng bằng hàm: `=SUM(C4:C11)` (kỳ vọng 10.500 triệu VNĐ).
- Tại ô G4, tính Tỷ trọng doanh số từng ngành hàng bằng công thức: `=C4/$C$12` và sao chép xuống G11 (kỳ vọng CAT-01 chiếm 33.3%).
- Tại ô H4, tính Tỷ trọng doanh số tích lũy bằng công thức: `=SUM($C$4:C4)/$C$12` và sao chép xuống H11 (kỳ vọng CAT-01 là 33.3%, CAT-02 là 60.0%, CAT-03 là 76.2%, CAT-04 là 84.8%).
- Tại ô I4, thiết lập công thức phân nhóm ABC: `=IF(H4<=0.8, "Nhóm A (Trọng Yếu)", IF(H4<=0.95, "Nhóm B (Thứ Cấp)", "Nhóm C (Ít Giá Trị)"))`.

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Tính Tổng lợi nhuận gộp danh mục mỹ phẩm tại ô J4 bằng công thức: `=C4*E4` và tính Tổng lợi nhuận gộp toàn bộ tại ô J12 bằng hàm: `=SUM(J4:J11)` (kỳ vọng 3.655 triệu VNĐ).

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo bản kiến nghị tối ưu hóa danh mục gồm 3 hành động cụ thể: Ưu tiên tồn kho cho Nhóm A, đóng gói combo bán kèm cho Nhóm B và thanh lý tinh gọn Nhóm C.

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
  - Tính đúng Tổng doanh số tại C12: `=SUM(C4:C11)` (10.500 triệu), Tỷ trọng tại G4: `=C4/$C$12` (33.3%) và Tỷ trọng tích lũy tại H4: `=SUM($C$4:C4)/$C$12` (10 Điểm). Thiết lập chuẩn xác logic phân nhóm ABC tại I4: `=IF(H4<=0.8, "Nhóm A (Trọng Yếu)", IF(H4<=0.95, "Nhóm B (Thứ Cấp)", "Nhóm C (Ít Giá Trị)"))` và tính đúng Tổng lợi nhuận gộp tại J12: `=SUM(J4:J11)` cho 3.655 triệu VNĐ (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S15_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

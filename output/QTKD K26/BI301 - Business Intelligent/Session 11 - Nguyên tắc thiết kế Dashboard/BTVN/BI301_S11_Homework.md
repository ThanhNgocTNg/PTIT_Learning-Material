# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 11

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: ĐÁNH GIÁ DATA-INK RATIO VÀ THIẾT KẾ WIREFRAME TẠI PHARMACITY</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 11: <strong>Session 11: Nguyên tắc thiết kế Dashboard</strong> | Doanh nghiệp: <strong>Pharmacity Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Ban Điều hành Pharmacity yêu cầu chuẩn hóa giao diện bảng điều khiển nội bộ nhằm giảm tải trọng nhận thức của người dùng. Bạn được giao nhiệm vụ đánh giá tỷ lệ Data-Ink Ratio của Edward Tufte, nguyên tắc Gestalt và phác thảo bản Dashboard Wireframe 3 tầng trên lưới 12 cột cho Giám đốc Vận hành chuỗi.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Cấu Phần Dashboard | Pixel Dữ Liệu Hữu Ích (Ink) | Tổng Pixel Hiển Thị (Total) | Số Yếu Tố Rối Mắt (Chartjunk) | Điểm Tuân Thủ Gestalt (1-10) | Nhóm Stakeholder Sử Dụng |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Thẻ KPI Tổng Quan | 4.500 | 5.200 | 1 | 8.5 | Giám Đốc Điều Hành (CEO) |
| Biểu Đồ Xu Hướng Doanh Thu | 12.800 | 18.000 | 4 | 7.0 | Giám Đốc Vận Hành (COO) |
| Biểu Đồ Cơ Cấu Sản Phẩm | 6.200 | 14.500 | 8 | 4.5 | Trưởng Ngành Hàng Dược Phẩm |
| Bảng Xếp Hạng Chi Nhánh | 15.000 | 22.000 | 3 | 8.0 | Giám Đốc Vùng Bán Lẻ |
| Biểu Đồ Phân Bổ Tồn Kho | 5.100 | 16.000 | 9 | 3.5 | Trưởng Phòng Kho Vận |
| Thẻ Cảnh Báo Thuốc Hết Hạn | 3.800 | 4.200 | 0 | 9.0 | Dược Sĩ Trưởng Cửa Hàng |
| Biểu Đồ CSAT Khách Hàng | 4.200 | 7.500 | 2 | 7.5 | Trưởng Bộ Phận Dịch Vụ Khách Hàng |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày định nghĩa và công thức Tỷ lệ Data-Ink Ratio của Edward Tufte. Giải thích tại sao việc loại bỏ Chartjunk (yếu tố trang trí thừa) lại nâng cao hiệu quả ra quyết định quản trị.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích 4 nguyên tắc Gestalt trong thiết kế Dashboard: Proximity (Gần nhau), Similarity (Tương đồng), Enclosure (Bao bọc), và Continuity (Liên tục). Nêu ví dụ ứng dụng trên giao diện Pharmacity.

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán trên bảng số liệu bằng công thức Excel:
- Tại ô G4, tính Tỷ lệ Data-Ink Ratio của Thẻ KPI Tổng Quan bằng công thức: `=B4/C4` và sao chép xuống G10 (kỳ vọng đạt 86.5%).
- Tại ô H4, thiết lập công thức đánh giá Tải trọng nhận thức: `=IF(G4>=0.7, "Tối Ưu", IF(G4>=0.5, "Trung Bình", "Quá Tải"))` (kỳ vọng Thẻ KPI là 'Tối Ưu', Biểu đồ cơ cấu sản phẩm G6 đạt 42.8% là 'Quá Tải').
- Tại ô B11, tính Tổng Pixel dữ liệu hữu ích bằng hàm: `=SUM(B4:B10)` (kỳ vọng 51.600 pixel).
- Tại ô C11, tính Tổng Pixel hiển thị toàn màn hình bằng hàm: `=SUM(C4:C10)` (kỳ vọng 87.400 pixel).
- Tại ô G11, tính Tỷ lệ Data-Ink trung bình toàn Dashboard bằng công thức: `=B11/C11` (kỳ vọng 59.0%).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Thiết kế một bản vẽ Wireframe hoàn chỉnh trên lưới 12 cột cho Giám đốc Vận hành (COO) đáp ứng quy tắc 5 giây và bố cục đọc chữ F (gồm Vùng KPI Header, Vùng Xu hướng và Vùng Bảng chi nhánh).

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo Bảng Tiêu chuẩn Trực quan hóa Dữ liệu (Data Visualization Style Guide) gồm quy định về bảng màu, phông chữ và loại biểu đồ cấm sử dụng (ví dụ: Biểu đồ tròn 3D chia quá nhiều phần).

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
  - Tính đúng công thức Data-Ink Ratio tại ô G4: `=B4/C4` định dạng phần trăm 1 chữ số thập phân (86.5%), sao chép đến G10 (10 Điểm). Thiết lập chuẩn xác công thức logic đánh giá tải trọng tại H4: `=IF(G4>=0.7, "Tối Ưu", IF(G4>=0.5, "Trung Bình", "Quá Tải"))`, tính tổng pixel hữu ích B11: `=SUM(B4:B10)` (51.600) và tỷ lệ Data-Ink toàn màn hình G11: `=B11/C11` cho kết quả 59.0% (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S11_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

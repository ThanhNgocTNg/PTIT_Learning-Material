# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 04

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: THIẾT KẾ MÔ HÌNH DỮ LIỆU STAR SCHEMA VÀ KIỂM SOÁT CHẤT LƯỢNG TẠI COOLMATE</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 04: <strong>Session 04: Hiểu và tổ chức dữ liệu phục vụ BI</strong> | Doanh nghiệp: <strong>Coolmate D2C E-commerce</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Dữ liệu bán hàng trực tuyến của Coolmate ghi nhận nhiều sai lệch do thiếu chuẩn hóa giữa các kênh Shopee, Website và TikTok Shop. Bạn được giao nhiệm vụ phân loại dữ liệu thành Fact Table và Dimension Tables, xác định rõ Grain và phát hiện 5 vấn đề chất lượng dữ liệu để thiết lập bộ kiểm tra tự động.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã Giao Dịch | Thời Gian Đặt | Mã Khách | Mã SKU | Kênh Bán | Số Lượng Mua | Đơn Giá (VNĐ) | Doanh Số (VNĐ) | Trạng Thái Đơn |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CM-101 | 2024-10-15 08:30 | KH-089 | CM-AT-01 | Website | 2 | 199.000 | 398.000 | Hoàn tất |
| CM-102 | 2024-10-15 09:15 | KH-104 | CM-QL-02 | Shopee | 5 | 79.000 | 395.000 | Hoàn tất |
| CM-103 | NULL | KH-215 | CM-SM-05 | TikTok | 1 | 349.000 | 349.000 | Đang giao |
| CM-104 | 2024-10-15 11:20 | KH-089 | CM-TAT-01 | Website | 3 | 29.000 | 87.000 | Hoàn tất |
| CM-102 | 2024-10-15 09:15 | KH-104 | CM-QL-02 | Shopee | 5 | 79.000 | 395.000 | Hoàn tất |
| CM-105 | 2024-10-16 14:00 | KH-999 | NULL | Lazada | -1 | 450.000 | -450.000 | Hủy đơn |
| CM-106 | 2024-10-32 16:45 | KH-302 | CM-QS-03 | Website | 2 | 189.000 | 378.000 | Hoàn tất |
| CM-107 | 2024-10-17 10:10 | KH-412 | CM-PO-04 | Shopee | 100 | 299.000 | 29.900.000 | Hoàn tất |
| CM-108 | 2024-10-17 11:30 | KH-501 | CM-AT-01 | TikTok | 1 | 199.000 | 199.000 | Hoàn tất |
| CM-109 | 2024-10-17 15:20 | KH-602 | CM-QL-02 | Shopee | 2 | 79.000 | 158.000 | Hoàn tất |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày sự khác biệt bản chất giữa Bảng Sự kiện (Fact Table) và Bảng Chiều (Dimension Table) trong mô hình Star Schema. Nêu rõ Primary Key và Foreign Key trong mối quan hệ giữa chúng.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Định nghĩa khái niệm Grain (Độ chi tiết của dữ liệu). Nếu một dòng trong bảng đại diện cho 'Một sản phẩm trong một đơn hàng' thì điều gì sẽ xảy ra nếu ta nhập dữ liệu ở cấp độ 'Toàn bộ đơn hàng'?

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán và kiểm tra dữ liệu bằng công thức Excel:
- Tại ô J4, kiểm tra dữ liệu dòng CM-101 bằng công thức logic: `=IF(OR(ISBLANK(B4), ISBLANK(C4), ISBLANK(D4), F4<=0, G4<=0), "Lỗi Dữ Liệu", "Hợp Lệ")` và sao chép xuống J13.
- Tại ô J14, đếm tổng số bản ghi lỗi bằng hàm: `=COUNTIF(J4:J13, "Lỗi Dữ Liệu")` (kỳ vọng 4 bản ghi lỗi gồm CM-103, CM-102 trùng lặp, CM-105 số lượng âm, CM-106 ngày sai).
- Tại ô J15, tính Tỷ lệ bản ghi hợp lệ bằng công thức: `=(COUNTA(J4:J13)-J14)/COUNTA(J4:J13)` và định dạng hiển thị phần trăm (kỳ vọng 60.0%).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Phân loại chi tiết 4 bản ghi bị lỗi trong bộ dữ liệu vào đúng 5 nhóm vi phạm chất lượng dữ liệu: Missing, Duplicate, Invalid, Inconsistent, Outlier và giải thích tác hại của từng lỗi đến báo cáo doanh thu.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Xây dựng Bảng kiểm tra chất lượng dữ liệu (Data Quality Checklist) gồm 4 quy tắc kiểm tra tự động (Business Rules) cần áp dụng tại tầng tiếp nhận dữ liệu trước khi đẩy vào Data Warehouse.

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
  - Thiết lập đúng công thức kiểm tra tính hợp lệ tại ô J4: `=IF(OR(ISBLANK(B4), ISBLANK(C4), ISBLANK(D4), F4<=0, G4<=0), "Lỗi Dữ Liệu", "Hợp Lệ")` (10 Điểm). Tính đúng tổng số bản ghi lỗi tại ô J14: `=COUNTIF(J4:J13, "Lỗi Dữ Liệu")` đạt 4 bản ghi và tính đúng tỷ lệ dữ liệu hợp lệ tại J15: `=(COUNTA(J4:J13)-J14)/COUNTA(J4:J13)` cho kết quả 60.0% (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S04_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 14

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: PHÂN KHÚC KHÁCH HÀNG RFM VÀ MA TRẬN SẢN PHẨM BCG TẠI HASAKI</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 14: <strong>Session 14: Phân tích khách hàng và sản phẩm</strong> | Doanh nghiệp: <strong>Hasaki Beauty & Clinic</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Chuỗi mỹ phẩm Hasaki cần tối ưu hóa giá trị trọn đời khách hàng (CLV) và phân bổ ngân sách chăm sóc khách hàng. Bạn được giao nhiệm vụ tính điểm mô hình RFM, phân chia phân khúc khách hàng và phân loại danh mục sản phẩm theo Ma trận BCG.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Mã Khách Hàng | Điểm R (Recency 1-5) | Điểm F (Frequency 1-5) | Điểm M (Monetary 1-5) | Tổng Chi Tiêu (Triệu VNĐ) | Nhóm Dịch Vụ Mua | Kênh Mua Chính | Số Lần Đến Clinic |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| HSK-01 | 5 | 5 | 5 | 28.5 | Dược Mỹ Phẩm & Clinic | Cửa hàng | 8 |
| HSK-02 | 5 | 4 | 4 | 14.2 | Mỹ Phẩm Cao Cấp | Cửa hàng | 2 |
| HSK-03 | 4 | 4 | 5 | 18.0 | Dịch Vụ Clinic | Cửa hàng | 6 |
| HSK-04 | 4 | 3 | 3 | 7.5 | Dược Mỹ Phẩm | Online App | 0 |
| HSK-05 | 3 | 3 | 4 | 9.8 | Mỹ Phẩm Cao Cấp | Cửa hàng | 1 |
| HSK-06 | 2 | 4 | 4 | 12.0 | Chăm Sóc Da | Online App | 0 |
| HSK-07 | 2 | 2 | 2 | 2.8 | Dược Mỹ Phẩm | Shopee | 0 |
| HSK-08 | 1 | 5 | 5 | 22.0 | Dược Mỹ Phẩm & Clinic | Cửa hàng | 5 |
| HSK-09 | 1 | 2 | 2 | 1.8 | Phụ Kiện Làm Đẹp | Shopee | 0 |
| HSK-10 | 1 | 1 | 1 | 0.4 | Mặt Nạ Giấy | Online App | 0 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày bản chất 3 thành phần trong mô hình RFM (Recency, Frequency, Monetary) và giải thích tại sao mô hình này lại là công cụ phân khúc khách hàng kinh điển trong ngành bán lẻ.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích 4 góc phần tư trong Ma trận BCG (Stars - Ngôi sao, Cash Cows - Bò sữa, Question Marks - Dấu hỏi, Dogs - Chó cưng). Chiến lược phân bổ nguồn lực tương ứng cho từng nhóm là gì?

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán chỉ số RFM bằng công thức Excel:
- Tại ô J4, ghép chuỗi điểm RFM Score của khách hàng HSK-01 bằng công thức: `=B4&C4&D4` và sao chép xuống J13 (kỳ vọng HSK-01 là '555', HSK-08 là '155').
- Tại ô K4, tính Điểm RFM tổng hợp có trọng số bằng công thức: `=B4*0.2 + C4*0.3 + D4*0.5` (kỳ vọng HSK-01 đạt 5.0 điểm, HSK-08 đạt 3.7 điểm).
- Tại ô L4, thiết lập công thức phân khúc khách hàng tự động: `=IF(K4>=4.5, "Champions (Khách VIP)", IF(K4>=3.5, "Potential Loyalists (Tiềm Năng)", IF(B4<=2, "At Risk (Nguy Cơ Rời Bỏ)", "Regular (Bình Thường)")))`.
- Tại ô E14, tính Tổng doanh thu toàn bộ tập khách hàng bằng hàm: `=SUM(E4:E13)` (kỳ vọng 117.0 triệu VNĐ).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Tính tỷ trọng đóng góp doanh thu của Top 3 khách hàng VIP (HSK-01, HSK-03, HSK-08) tại ô E15 bằng công thức: `=(E4+E6+E11)/E14` (kỳ vọng 58.5% doanh thu đến từ 30% khách hàng) và đối chiếu với nguyên lý Pareto 80/20.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Xây dựng 2 kịch bản Marketing Automation cá nhân hóa: Kịch bản tri ân đặc quyền cho nhóm Champions và Kịch bản kích hoạt lại (Win-back Campaign) cho khách hàng VIP có nguy cơ rời bỏ (HSK-08).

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
  - Ghép đúng chuỗi RFM tại J4: `=B4&C4&D4`, tính đúng điểm trọng số tại K4: `=B4*0.2 + C4*0.3 + D4*0.5` (10 Điểm). Thiết lập chuẩn xác logic phân khúc tại L4: `=IF(K4>=4.5, "Champions (Khách VIP)", IF(K4>=3.5, "Potential Loyalists (Tiềm Năng)", IF(B4<=2, "At Risk (Nguy Cơ Rời Bỏ)", "Regular (Bình Thường)")))`, tính tổng doanh thu E14: `=SUM(E4:E13)` (117.0 triệu) và tỷ trọng Top 3 tại E15: `=(E4+E6+E11)/E14` đạt 58.5% (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S14_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

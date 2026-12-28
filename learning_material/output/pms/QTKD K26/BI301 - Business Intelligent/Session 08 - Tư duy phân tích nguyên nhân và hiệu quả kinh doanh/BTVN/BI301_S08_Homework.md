# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 08

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: PHÂN RÃ BIẾN ĐỘNG VARIANCE VÀ CÂY NGUYÊN NHÂN MECE TẠI SHOPEEFOOD</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 08: <strong>Session 08: Tư duy phân tích nguyên nhân và hiệu quả kinh doanh</strong> | Doanh nghiệp: <strong>ShopeeFood Việt Nam</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Doanh thu ShopeeFood giảm 15% trong khi số lượng đơn hàng chỉ giảm 3%. Bạn được giao nhiệm vụ phân rã biến động doanh thu thành Hiệu ứng Giá (Price Effect), Hiệu ứng Lượng (Volume Effect) và Hiệu ứng Cơ cấu (Mix Effect), đồng thời dựng Cây nguyên nhân Issue Tree chuẩn MECE.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Phân Khúc Đơn Hàng | Đơn Kỳ Trước (Q1) | Đơn Kỳ Này (Q2) | AOV Kỳ Trước (P1 - VNĐ) | AOV Kỳ Này (P2 - VNĐ) | Doanh Thu Kỳ Trước (R1 - Triệu) | Doanh Thu Kỳ Này (R2 - Triệu) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Đơn Bữa Sáng Cá Nhân | 85.000 | 102.000 | 38.000 | 32.000 | 3.230 | 3.264 |
| Đơn Bữa Trưa Cá Nhân | 140.000 | 145.000 | 55.000 | 48.000 | 7.700 | 6.960 |
| Đơn Nhóm Văn Phòng | 65.000 | 42.000 | 185.000 | 140.000 | 12.025 | 5.880 |
| Đơn Trà Sữa Xế Chiều | 90.000 | 95.000 | 65.000 | 52.000 | 5.850 | 4.940 |
| Đơn Bữa Tối Gia Đình | 40.000 | 25.000 | 160.000 | 135.000 | 6.400 | 3.375 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày nguyên lý phân rã biến động (Variance Decomposition) trong quản trị kinh doanh: Giải thích bản chất toán học của Hiệu ứng Lượng (Volume Effect) và Hiệu ứng Giá (Price Effect).

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Định nghĩa Nguyên lý MECE (Mutually Exclusive, Collectively Exhaustive). Tại sao một cây phân tích nguyên nhân nếu vi phạm tính MECE sẽ dẫn đến việc lãng phí nguồn lực giải quyết sai vấn đề?

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán phân rã biến động doanh thu cho từng phân khúc:
- Tại ô H4, tính Hiệu ứng Lượng (Volume Effect) bằng công thức: `=(C4-B4)*(D4/1000000)` (kỳ vọng Đơn Bữa Sáng đóng góp +646 triệu VNĐ).
- Tại ô I4, tính Hiệu ứng Giá (Price/Ticket Effect) bằng công thức: `=C4*((E4-D4)/1000000)` (kỳ vọng Đơn Bữa Sáng làm giảm -612 triệu VNĐ).
- Tại ô J4, tính Tổng độ lệch phân rã bằng công thức: `=H4+I4` (kỳ vọng khớp chính xác với `G4-F4` = +34 triệu VNĐ).
- Tại ô H9, tính Tổng Hiệu ứng Lượng toàn sàn bằng hàm: `=SUM(H4:H8)` và tại ô I9, tính Tổng Hiệu ứng Giá bằng hàm: `=SUM(I4:I8)`.

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Xây dựng sơ đồ Cây nguyên nhân (Issue Tree) bóc tách hiện tượng 'Doanh thu Đơn Nhóm Văn Phòng sụt giảm 6.145 triệu VNĐ' thành các nhánh giả thuyết con tuân thủ nguyên lý MECE.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Ứng dụng phương pháp 5 Whys (Năm lần hỏi Tại sao) để điều tra nguyên nhân sâu xa dẫn đến việc khách hàng văn phòng dừng đặt đơn nhóm.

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
  - Tính đúng Hiệu ứng Lượng tại H4: `=(C4-B4)*(D4/1000000)` (+646 triệu) và Hiệu ứng Giá tại I4: `=C4*((E4-D4)/1000000)` (-612 triệu) (10 Điểm). Tính đúng công thức tổng độ lệch tại J4: `=H4+I4`, tổng hiệu ứng lượng tại H9: `=SUM(H4:H8)` và tổng hiệu ứng giá tại I9: `=SUM(I4:I8)` (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S08_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

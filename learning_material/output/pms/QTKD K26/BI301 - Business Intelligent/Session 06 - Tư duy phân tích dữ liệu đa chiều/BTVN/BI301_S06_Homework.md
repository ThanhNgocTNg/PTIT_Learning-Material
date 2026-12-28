# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 06

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: PHÂN TÍCH KHỐI DỮ LIỆU ĐA CHIỀU OLAP TẠI CHUỖI BÁN LẺ FPT SHOP</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 06: <strong>Session 06: Tư duy phân tích dữ liệu đa chiều</strong> | Doanh nghiệp: <strong>FPT Shop & F.Studio</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Doanh thu chuỗi FPT Shop biến động phức tạp giữa các dòng máy Apple iPhone và Laptop qua các kênh Online và Cửa hàng. Bạn được giao nhiệm vụ thực hiện các thao tác Cắt lát (Slice), Xúc xắc (Dice), Khoan sâu (Drill-down) và tính toán 5 chỉ số phân tích kinh doanh căn bản (Trend, Growth, Variance, Ranking, Contribution).

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Cửa Hàng | Vùng | Dòng Sản Phẩm | Kênh Bán | Doanh Thu Thực Tế (Triệu) | Doanh Thu Target (Triệu) | Doanh Thu Kỳ Trước (Triệu) | Chi Phí Vốn COGS (Triệu) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FPT-Cầu Giấy | Miền Bắc | iPhone 15 Pro Max | Cửa hàng | 4.500 | 4.200 | 3.800 | 3.825 |
| FPT-Cầu Giấy | Miền Bắc | iPhone 15 Thường | Online | 1.200 | 1.500 | 1.400 | 1.056 |
| FPT-Hoàn Kiếm | Miền Bắc | iPhone 15 Pro Max | Cửa hàng | 3.800 | 3.500 | 3.200 | 3.230 |
| FPT-Hải Châu | Miền Trung | iPhone 15 Pro Max | Cửa hàng | 2.600 | 2.800 | 2.500 | 2.210 |
| FPT-Nguyễn Trãi | Miền Nam | iPhone 15 Pro Max | Cửa hàng | 5.200 | 4.800 | 4.400 | 4.420 |
| FPT-Nguyễn Trãi | Miền Nam | iPhone 15 Thường | Online | 1.800 | 2.200 | 2.000 | 1.584 |
| FPT-Thủ Đức | Miền Nam | iPhone 15 Pro Max | Cửa hàng | 3.100 | 3.000 | 2.700 | 2.635 |
| FPT-Ninh Kiều | Miền Nam | iPhone 15 Thường | Cửa hàng | 950 | 1.100 | 1.050 | 836 |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày 4 thao tác phân tích dữ liệu đa chiều trong mô hình OLAP: Slice (Cắt lát), Dice (Xúc xắc), Drill-down (Khoan sâu) và Roll-up (Cuộn tổng hợp). Nêu ví dụ thực tế tương ứng với bộ dữ liệu FPT Shop.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Giải thích tại sao một doanh nghiệp có thể rơi vào tình huống 'Doanh thu tăng trưởng nhưng Lợi nhuận gộp lại sụt giảm'? Phân tích vai trò của cơ cấu sản phẩm (Product Mix) và chiết khấu kênh bán.

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán các chỉ số phân tích kinh doanh trên Excel:
- Tại ô I4, tính Tỷ lệ Tăng trưởng MoM của FPT-Cầu Giấy bằng công thức: `=(E4-G4)/G4` và sao chép xuống I11 (kỳ vọng đạt +18.4%).
- Tại ô J4, tính Độ lệch Variance so với Target bằng công thức: `=(E4-F4)/F4` và sao chép xuống J11 (kỳ vọng đạt +7.1%).
- Tại ô K4, tính Lợi nhuận gộp bằng công thức: `=E4-H4` (kỳ vọng 675 triệu VNĐ).
- Tại ô L4, tính Tỷ suất Lợi nhuận gộp (Gross Margin %) bằng công thức: `=K4/E4` (kỳ vọng đạt 15.0%).
- Tại ô M4, tính Tỷ trọng đóng góp doanh thu (Contribution Rate) bằng công thức: `=E4/SUM($E$4:$E$11)` và định dạng hiển thị phần trăm 1 chữ số thập phân (kỳ vọng FPT-Nguyễn Trãi iPhone 15 Pro Max đóng góp 22.5%).

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Xếp hạng doanh thu các dòng sản phẩm tại cột N bằng hàm: `=RANK.EQ(E4, $E$4:$E$11, 0)` và rút ra 3 phát hiện quan trọng về sự chênh lệch hiệu suất giữa kênh Online và Cửa hàng.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Đề xuất chính sách điều chỉnh hoa hồng bán hàng và cơ cấu hàng nhập cho FPT Shop Quý tới nhằm tối ưu hóa biên lợi nhuận toàn chuỗi.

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
  - Tính đúng công thức MoM Growth tại ô I4: `=(E4-G4)/G4` (18.4%), Variance tại ô J4: `=(E4-F4)/F4` (7.1%), Gross Profit tại ô K4: `=E4-H4` (10 Điểm). Tính đúng Margin % tại L4: `=K4/E4`, Tỷ trọng Contribution tại M4: `=E4/SUM($E$4:$E$11)` và Xếp hạng tại N4: `=RANK.EQ(E4, $E$4:$E$11, 0)` (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S06_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

# BÀI TẬP VỀ NHÀ (HOMEWORK SUITE) - SESSION 19

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 20px 24px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.3em;">🏠 BỘ BÀI TẬP VỀ NHÀ: TỔNG HỢP HỆ THỐNG CHỈ SỐ VÀ CHUẨN BỊ BẢO VỆ DỰ ÁN CAPSTONE ĐA KÊNH</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Session 19: <strong>Session 19: Thực hành Business Intelligence tổng hợp</strong> | Doanh nghiệp: <strong>Tập đoàn Bán lẻ Đa kênh Omnichannel Capstone</strong><br>
    Cấu trúc: <strong>5 Cấp độ tiến bộ theo Thang đo nhận thức Bloom</strong> | Hình thức: Tự luận phân tích & Bảng tính thực hành.
  </p>
</div>

---

## 🎯 1. BỐI CẢNH NHIỆM VỤ THỰC CHIẾN

Trong bài tập tổng hợp chuẩn bị cho phiên bảo vệ cuối khóa, sinh viên thực hiện đánh giá toàn diện các chỉ số tài chính, vận hành, khách hàng và phễu chuyển đổi để hoàn thiện hồ sơ nghiệm thu dự án BI Capstone.

---

## 📄 2. DỮ LIỆU MẪU (RAW DATA)

Dưới đây là bảng trích xuất dữ liệu vận hành kinh doanh thực tế phục vụ làm bài tập:

| Trụ Cột Đo Lường | Chỉ Số Hiệu Suất Cốt Lõi | Giá Trị Thực Đạt | Mục Tiêu Kế Hoạch | Trọng Số Đánh Giá (%) | Điểm Tự Đánh Giá (1-10) | Mức Độ Hoàn Thiện (%) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Tài Chính & Bán Hàng | Doanh Thu Bán Hàng (Tỷ VNĐ) | 125.0 | 120.0 | 25% | 9.0 | 104.2% |
| Tài Chính & Bán Hàng | Biên Lợi Nhuận Gộp (%) | 34.5% | 32.0% | 15% | 8.5 | 107.8% |
| Khách Hàng | Tỷ Lệ Khách VIP Tái Mua (%) | 68.0% | 65.0% | 15% | 8.0 | 104.6% |
| Vận Hành & Giao Hàng | Tỷ Lệ Giao Đúng Hạn OTIF (%) | 94.2% | 95.0% | 15% | 7.5 | 99.2% |
| Chuyển Đổi Phễu | Tỷ Lệ Chuyển Đổi Toàn Phễu (%) | 3.2% | 3.5% | 15% | 7.0 | 91.4% |
| Chất Lượng Dữ Liệu | Tỷ Lệ Bản Ghi Sạch 100% (%) | 98.5% | 98.0% | 15% | 9.5 | 100.5% |

---

## 📝 3. NỘI DUNG BÀI TẬP (5 CẤP ĐỘ NHẬN THỨC BLOOM)

### 🔹 Cấp độ 1: Nhớ (Recall / Khái niệm & Chuẩn bị dữ liệu - 15 Điểm)
Trình bày cấu trúc tổng thể của một giải pháp Business Intelligence hoàn chỉnh cho doanh nghiệp bán lẻ đa kênh: Từ tầng Nguồn dữ liệu (Data Sources) -> Tầng Tích hợp ETL -> Kho dữ liệu DW (Star Schema) -> Tầng Trực quan hóa Dashboard -> Tầng Quyết định Quản trị.

### 🔹 Cấp độ 2: Thông hiểu (Understand / Phân tích bản chất - 20 Điểm)
Phân tích tầm quan trọng của việc cân bằng giữa các thước đo tài chính ngắn hạn (Doanh thu, Lợi nhuận) và các thước đo sức khỏe dài hạn (Sự hài lòng khách hàng, Chất lượng dữ liệu).

### 🔹 Cấp độ 3: Vận dụng (Apply / Thực hành tính toán với hàm & công thức cụ thể - 25 Điểm)
Thực hiện tính toán tổng hợp đánh giá dự án Capstone:
- Tại ô G4, tính Tỷ lệ hoàn thành mục tiêu chỉ số bằng công thức: `=C4/D4` (kỳ vọng Doanh thu đạt 104.2%).
- Tại ô H4, tính Điểm hiệu suất có trọng số của trụ cột bằng công thức: `=F4*E4` và sao chép xuống H9 (kỳ vọng Trụ cột Doanh thu đóng góp 2.25 điểm).
- Tại ô H10, tính Tổng điểm hiệu suất toàn diện dự án Capstone bằng hàm: `=SUM(H4:H9)` (kỳ vọng đạt 8.35/10 điểm).
- Tại ô I4, thiết lập công thức xếp loại hiệu suất: `=IF(G4>=1, "Vượt Chỉ Tiêu", IF(G4>=0.95, "Đạt Chuẩn", "Cần Cải Thiện"))`.

### 🔹 Cấp độ 4: Vận dụng cao / Phân tích (Analyze / Bóc tách sâu & so sánh đối chiếu - 25 Điểm)
Lập danh mục kiểm tra (Checklist) nghiệm thu kỹ thuật cho Dashboard Capstone gồm 5 tiêu chí: Không lỗi tham chiếu (#REF!, #VALUE!), Bộ lọc Slicer liên kết đầy đủ, Tỷ lệ Data-Ink tối ưu, Nhãn dữ liệu rõ ràng và Tốc độ làm mới dưới 3 giây.

### 🔹 Cấp độ 5: Đánh giá & Sáng tạo (Evaluate & Create / Đề xuất giải pháp & ra quyết định quản trị - 15 Điểm)
Soạn thảo Đề cương Báo cáo Thuyết trình Bảo vệ Dự án (Capstone Defense Outline) gồm 6 phần chuẩn mực gửi Hội đồng Giám khảo trước ngày bảo vệ.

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
  - Tính đúng Tỷ lệ hoàn thành tại G4: `=C4/D4` (104.2%), Điểm có trọng số tại H4: `=F4*E4` (2.25 điểm) (10 Điểm). Tính đúng Tổng điểm hiệu suất toàn diện H10: `=SUM(H4:H9)` cho kết quả 8.35 điểm và thiết lập chuẩn xác logic xếp loại tại I4: `=IF(G4>=1, "Vượt Chỉ Tiêu", IF(G4>=0.95, "Đạt Chuẩn", "Cần Cải Thiện"))` (15 Điểm).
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
2. **Quy chuẩn đặt tên tệp nộp bài**: `BI301_S19_Homework_[Họ_Và_Tên]_[Mã_Sinh_Viên]`.
3. **Thời hạn nộp bài**: Nộp trực tiếp trên hệ thống LMS trước 23h59 ngày hôm trước buổi học kế tiếp.

# Bài tập về nhà: Thực hành làm sạch dữ liệu đơn hàng đa kênh theo từ điển chuẩn tại Coolmate

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S03_BTVN_M1_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành trọn vẹn quy trình thu thập, kiểm toán chất lượng và làm sạch dữ liệu kinh doanh đa nguồn ở mức cơ bản)
- **Session:** Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Coolmate** (thương hiệu thời trang nam D2C đa kênh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **tháng 03/2025**. Hệ thống nội bộ xuất ra tệp dữ liệu `coolmate_multichannel_orders_dirty.csv` quy mô **520 dòng × 12 cột**, phản ánh hoạt động thực tế theo các chiều Tỉnh/Thành phố (`Province`), Kênh bán hàng (`Sales_Channel`), Dòng sản phẩm (`Product_Line`) và Trạng thái đơn (`Order_Status`). Đồng thời, bạn có từ điển chuẩn hóa Tỉnh & Kênh (`coolmate_province_channel_dict.csv`, 16 dòng × 8 cột) quy định ánh xạ từ mã viết tắt/sai chính tả sang giá trị chuẩn và mức phí vận chuyển chuẩn để làm căn cứ đối chiếu. Tệp đơn hàng đa kênh tháng 03/2025 (`520` dòng thô) của Coolmate tích hợp từ nhiều sàn TMĐT nên phát sinh đồng thời 6 dạng lỗi: `20` dòng trùng lặp, tên tỉnh/kênh viết tắt không đồng nhất, `8` ô trống, `6` dòng số lượng không hợp lệ, `2` dòng ngoại lai số lượng, `5` dòng phí vận chuyển âm và `6` dòng mâu thuẫn giữa trạng thái `Hoàn thành` nhưng vẫn ghi `Return_Reason` (tất cả số đếm lỗi tính trên `500` dòng sau khử trùng). Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng (M1), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.

## 3. Tình huống
Đóng vai **Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)** tại **Coolmate**, bạn được giao xử lý trọn bộ dữ liệu `coolmate_multichannel_orders_dirty.csv` (520 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu cơ bản*. Ở mức độ **M1**, yêu cầu đặt ra là thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng bằng đúng nhóm công cụ của buổi học (quy trình làm sạch 5 bước chuẩn (Sao lưu -> Chuẩn hóa danh mục bằng Find & Replace theo từ điển -> Remove Duplicates -> Xử lý giá trị thiếu/ngoại lai -> Data Validation & Conditional Formatting cơ bản), lọc chéo Filter phát hiện mâu thuẫn logic và đối soát Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Coolmate.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 03):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1nQBy9FIPNUG2f-zCjCKbWfX4hNyTwleq)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`coolmate_multichannel_orders_dirty.csv`** *(520 dòng × 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1alglWkabeNDF2TPQ7fF-WSnQLZLWy6TnOeYHRUyZuXk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ZQ8pvoJlu-G0c-gSk-TV1cuk-wBT4lLC/view)
  - **`coolmate_province_channel_dict.csv`** *(16 dòng × 8 cột — Coolmate — Từ điển chuẩn hóa Tỉnh & Kênh)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1fuKiKKlF1V6hb47ISlNWONwI3RP8yHoLnnd95U2hhvo/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1KrHHSg1EdZbmQA9cx_-NtSlZtIATFzif/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1j5nMxknVV-H7LiY8ce8IzX67R6zhyJt2/view)

#### Bảng trích xuất mẫu `coolmate_multichannel_orders_dirty.csv` (5/520 dòng đầu — hiển thị 9/12 cột tiêu biểu):
<div class="overflow-x-auto">

| Order_ID | Order_Date | Province | Sales_Channel | Product_Line | Quantity | Unit_Price_VND | Shipping_Fee_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CMQ1-2046 | 2025-03-15 | HCM | Shopee Mall | Áo thun thể thao | 3 | 199000 | 32000 | Hoàn thành |
| CMQ1-2297 | 2025-03-18 | BD | Shopee Mall | Quần Short thể thao | 2 | 249000 | 0 | Hoàn thành |
| CMQ1-2425 | 2025-03-22 | BD | TikTok Shop | Áo khoác gió | 1 | 449000 | 32000 | Hoàn thành |
| CMQ1-2195 | 2025-03-09 | TP.HCM | Shopee Mall | Áo khoác gió | 1 | 449000 | 28000 | Hoàn thành |
| CMQ1-2391 | 2025-03-19 | HCM | Shopee Mall | Áo thun thể thao | 3 | 199000 | 28000 | Đã hủy |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`coolmate_multichannel_orders_dirty.csv`:** **520 dòng × 12 cột** thô tháng 03/2025; sau khi khử **20 bản ghi trùng lặp** còn **500 dòng duy nhất**.
  - Các lỗi kiểm toán tính trên **500 dòng sau khử trùng**: **8** ô trống, **6** dòng `Quantity` lỗi, **2** dòng ngoại lai `Quantity`, **5** dòng `Shipping_Fee_VND < 0` và **6** dòng mâu thuẫn trạng thái (`Hoàn thành` nhưng có `Return_Reason`).
  - Cơ cấu trạng thái sau khử trùng và chuẩn hóa: `Hoàn thành` (382), `Đã hủy` (60), `Hoàn trả` (56), `(Trống)` (2).
  - **Quy tắc đối soát Doanh thu thuần chuẩn** *(sau khử trùng + chuẩn hóa + loại `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **376 đơn** | Doanh thu thuần: **207.472.000 VNĐ**.
- **`coolmate_province_channel_dict.csv`:** Bảng tham chiếu chuẩn gồm **16 dòng × 8 cột** — Coolmate — Từ điển chuẩn hóa Tỉnh & Kênh.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Sao lưu và kiểm toán lỗi ban đầu:** Mở tệp `coolmate_multichannel_orders_dirty.csv`, giữ nguyên toàn bộ 520 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` và lập tab `03_Audit_Log` ghi nhận các nhóm lỗi theo 6 chiều chất lượng dữ liệu kết hợp đối chiếu bảng chuẩn `coolmate_province_channel_dict.csv`.
2. **Thực hiện quy trình làm sạch dữ liệu cơ bản:** Sao lưu dữ liệu gốc, đối chiếu `coolmate_province_channel_dict.csv` để chuẩn hóa toàn bộ tên `Province` và `Sales_Channel` bằng Find & Replace, sau đó chạy Remove Duplicates khử 20 bản ghi trùng về đúng 500 dòng duy nhất.
3. **Đối soát Control Totals và phân tích sau làm sạch:** Lập `03_Audit_Log` ghi nhận đủ số dòng lỗi trên 500 bản ghi sau khử trùng và lọc đối soát đúng `376` đơn Hoàn thành hợp lệ / `207.472.000 VNĐ` qua Status Bar.

*Lưu ý quan trọng: Ở Session 03, sinh viên hoàn thiện quy trình làm sạch bằng công cụ bảng tính cơ bản và kiểm tra đối soát qua Filter/Status Bar, chưa yêu cầu tự viết các hàm tổng hợp có điều kiện.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **200 – 300 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (520 dòng gốc), `02_Clean_Data` (đã làm sạch đúng trình tự) và `03_Audit_Log` (nhật ký lỗi theo 6 chiều chất lượng, ghi rõ số lượng trước – sau khử trùng).
  2. **Báo cáo kết quả theo từng nhiệm vụ (200 – 300 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Diễn giải kết quả cơ bản cho Coolmate:** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn tháng 03/2025 đúng yêu cầu Mục 5.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `coolmate_multichannel_orders_dirty.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 520 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 520 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `coolmate_multichannel_orders_dirty.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật lập Audit Log cơ bản, Find & Replace, Remove Duplicates và đối soát Status Bar (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Lập `03_Audit_Log` nhận diện đủ các nhóm lỗi theo 6 chiều chất lượng, chuẩn hóa chữ hoa/thường và chính tả bằng `Find & Replace`, khử trùng chính xác bằng `Remove Duplicates`, lọc bỏ `Quantity <= 0` và đối soát khớp 100% Control Totals qua `Filter + Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Khử trùng và đối soát khớp Control Totals nhưng `03_Audit_Log` còn thiếu ghi chú ở 1 nhóm lỗi nhỏ hoặc chưa ghi rõ số dòng trước – sau khử trùng.
  - *Khá (2.25 – < 2.8 điểm):* Thực hiện được `Find & Replace` và `Remove Duplicates` nhưng làm sai thứ tự hoặc sót vài dòng `Quantity <= 0` gây lệch nhẹ Control Totals.
  - *Trung bình (1.75 – < 2.25 điểm):* Xử lý thủ công từng ô rời rạc, bỏ qua `03_Audit_Log` hoặc không đối soát bằng `Filter + Status Bar`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không thực hiện quy trình làm sạch hoặc xóa nhầm dữ liệu hợp lệ làm sai lệch nghiêm trọng tập dữ liệu.
- **Tiêu chí 3 — Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho Coolmate (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Trình bày chính xác các con số đối soát khớp Control Totals của `coolmate_multichannel_orders_dirty.csv` trong giai đoạn tháng 03/2025, diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.
  - *Giỏi (2.4 – < 2.7 điểm):* Đối soát đúng số liệu tổng của Coolmate và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.
  - *Khá (1.95 – < 2.4 điểm):* Nêu lại được số liệu tổng từ `coolmate_multichannel_orders_dirty.csv` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.
  - *Trung bình (1.5 – < 1.95 điểm):* Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `coolmate_multichannel_orders_dirty.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `coolmate_multichannel_orders_dirty.csv` hoặc bỏ trống phần diễn giải kết quả.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 200 – 300 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M1, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

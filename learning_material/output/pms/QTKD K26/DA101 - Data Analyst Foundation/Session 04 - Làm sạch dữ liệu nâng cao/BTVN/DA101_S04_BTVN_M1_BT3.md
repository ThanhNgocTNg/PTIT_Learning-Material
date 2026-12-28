# Bài tập về nhà: Thực hành chuẩn hóa hóa đơn chiến dịch khuyến mãi và tách mã SKU tại Routine

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S04_BTVN_M1_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Xử lý chuẩn hóa ngày tháng đa định dạng, tách ghép chuỗi và làm sạch văn bản – số liệu bằng hàm xử lý chuỗi cơ bản trên Google Sheets)
- **Session:** Session 04 - Làm sạch dữ liệu nâng cao
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Routine** (thương hiệu thời trang công sở và ứng dụng nam nữ) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `routine_campaign_invoices_raw.csv` quy mô **380 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Store_Region`), Tên chiến dịch (`Campaign_Name`), Mã ưu đãi (`Promo_Code`) và Dòng sản phẩm/Màu/Size (tách từ `SKU_Combo`). Tệp hóa đơn chiến dịch khuyến mãi năm 2025 của Routine (`380` dòng thô) bị trùng `16` hóa đơn, chứa `5` dòng số lượng lỗi, cột `Invoice_Date_Raw` trộn 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), cột `SKU_Combo` gộp 4 phần (`RT02-QuanTaySlim-Den-31`) và `Customer_Name_Raw` lộn xộn chữ hoa/thường. Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng (M1), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.

## 3. Tình huống
Đóng vai **Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)** tại **Routine**, bạn được giao xử lý trọn bộ dữ liệu `routine_campaign_invoices_raw.csv` (380 bản ghi) trong phạm vi kiến thức *Làm sạch dữ liệu nâng cao*. Ở mức độ **M1**, yêu cầu đặt ra là thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng bằng đúng nhóm công cụ của buổi học (nhận diện và chuẩn hóa 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) bằng `DATE/LEFT/MID/RIGHT`, tách cột bằng `SPLIT` (kèm lưu ý giữ số 0 đầu và bọc `TRIM`), chuẩn hóa chuỗi bằng `TRIM/PROPER/UPPER/LOWER`, chuyển chuỗi tiền tệ sang số bằng `SUBSTITUTE/VALUE` và gắn cờ kiểm tra `Valid_Flag` bằng hàm `IF` cơ bản), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Routine.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 04):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1ASTsuHxFWI-o-SwB-NAGzo4juloMpaCp)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`routine_campaign_invoices_raw.csv`** *(380 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1WafxHr5EVGofCG9iRJPHH9uICCkHHpExLqT20AIAv6c/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1SmiiNJTvao5hnIOgHl92bdQ9_ZYMGIP9/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1Uk7gS53JrGbxB9MC7nPX_1X7FEUqJjAg/view)

#### Bảng trích xuất mẫu `routine_campaign_invoices_raw.csv` (5/380 dòng đầu — hiển thị 9/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Invoice_ID | Invoice_Date_Raw | Store_Region | Campaign_Name | SKU_Combo | Customer_Name_Raw | Promo_Code | Net_Revenue_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| ROUT04-1061 | 2025-08-18 | TP.HCM | Tri ân Hội viên Routine | RT02-QuanTaySlim-Den-31 | hồ   THU  Hùng | MEMBER50K | 549000 | Hoàn thành |
| ROUT04-1076 | 06/01/2025 | Hà Nội | Flash Sale Ngày Đôi | RT01-AoSoMiLinen-Trang-L | VÕ QUỐC   TRANG | MEMBER50K | 419000 | Hoàn thành |
| ROUT04-1209 | 02/08/2025 | Cần Thơ | Chiến dịch Xuân Hè 2025 | RT01-AoSoMiLinen-Trang-L | LÊ  văn   long | DOUBLE15 | 918000 | hoàn thành |
| ROUT04-1341 | 12-21-2025 | Hải Phòng | Tri ân Hội viên Routine | RT02-QuanTaySlim-Den-31 | Nguyễn   Thị  TUẤN | NONE | 1797000 | Hoàn trả |
| ROUT04-1083 | 2025-08-11 | Cần Thơ | Tri ân Hội viên Routine | RT02-QuanTaySlim-Den-31 | LÝ VĂN   LONG | DOUBLE15 | 1767000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`routine_campaign_invoices_raw.csv`:** **380 dòng × 17 cột** thô cả năm 2025 (Q1–Q4/2025); sau khi khử **16 bản ghi trùng lặp** còn **364 dòng duy nhất**.
  - **Quy ước định dạng ngày:** cột ngày thô trộn 3 định dạng gồm `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`**.
  - Số dòng `Quantity` bất hợp lệ sau khử trùng: **5** dòng.
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa + loại `5` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **285 đơn** | Doanh thu thuần: **250.360.500 VNĐ** | Lợi nhuận gộp: **126.603.500 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo và khảo sát định dạng lỗi nâng cao:** Mở tệp `routine_campaign_invoices_raw.csv`, giữ nguyên 380 dòng gốc tại tab `01_Raw_Data`, nhân bản sang tab `02_Clean_Data` và nhận diện các cột cần chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách chuỗi hoặc làm sạch đơn vị tiền tệ.
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Khử 16 dòng trùng về 364 hóa đơn, chuẩn hóa `Customer_Name_Raw` bằng `TRIM/PROPER` và tách `SKU_Combo` thành 4 cột (`SKU_Code`, `Product_Line`, `Color`, `Size`) bằng `SPLIT` bọc `TRIM`.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Gắn cột `Valid_Flag` bằng hàm `IF` lọc bỏ 5 dòng `Quantity <= 0` và giữ hóa đơn `Hoàn thành`, đối soát Status Bar khớp `285` hóa đơn hợp lệ / `250.360.500 VNĐ`.

*Lưu ý quan trọng: Ở Session 04, sinh viên tập trung vào nhóm hàm chuẩn hóa ngày, tách chuỗi, chuyển đổi số và hàm `IF` cơ bản; phần đối chiếu tổng hợp sử dụng Filter kết hợp Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **200 – 300 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (380 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức `TRIM/PROPER`, `SPLIT`, `SUBSTITUTE/VALUE` và cờ `Valid_Flag` (`IF`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (200 – 300 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Diễn giải kết quả cơ bản cho Routine:** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn cả năm 2025 (Q1–Q4/2025) đúng yêu cầu Mục 5.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `routine_campaign_invoices_raw.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `routine_campaign_invoices_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật hàm chuỗi (`TRIM/PROPER`), tách cột (`SPLIT`), chuyển số (`SUBSTITUTE/VALUE`) và cờ `IF` cơ bản (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Áp dụng chính xác 100% các hàm yêu cầu ở M1 (`TRIM/PROPER`, `SPLIT` bọc `TRIM`, `SUBSTITUTE/VALUE` và hàm `IF` cơ bản gắn `Valid_Flag`/`SLA_Flag`, cùng khử trùng nếu tệp có trùng), sạch lỗi `#VALUE!` và đối soát khớp 100% Control Totals qua `Filter + Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Công thức chuẩn hóa và `Valid_Flag` cho kết quả khớp Control Totals nhưng còn thiếu `TRIM` ở 1 cột tách phụ hoặc định dạng hiển thị tiền chưa đồng nhất.
  - *Khá (2.25 – < 2.8 điểm):* Viết đúng hướng các hàm chuỗi/số và `IF` cơ bản nhưng còn sót vài ô lỗi `#VALUE!` hoặc lỗi khoảng trắng thừa làm lệch nhẹ kết quả lọc.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉnh sửa thủ công phần lớn dữ liệu thay vì viết công thức, hoặc công thức `SPLIT`/`SUBSTITUTE` lỗi ở nhiều dòng.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không sử dụng nhóm hàm làm sạch cơ bản của buổi học hoặc làm sai lệch hoàn toàn dữ liệu.
- **Tiêu chí 3 — Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho Routine (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Trình bày chính xác các con số đối soát khớp Control Totals của `routine_campaign_invoices_raw.csv` trong giai đoạn cả năm 2025 (Q1–Q4/2025), diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.
  - *Giỏi (2.4 – < 2.7 điểm):* Đối soát đúng số liệu tổng của Routine và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.
  - *Khá (1.95 – < 2.4 điểm):* Nêu lại được số liệu tổng từ `routine_campaign_invoices_raw.csv` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.
  - *Trung bình (1.5 – < 1.95 điểm):* Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `routine_campaign_invoices_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `routine_campaign_invoices_raw.csv` hoặc bỏ trống phần diễn giải kết quả.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 200 – 300 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M1, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

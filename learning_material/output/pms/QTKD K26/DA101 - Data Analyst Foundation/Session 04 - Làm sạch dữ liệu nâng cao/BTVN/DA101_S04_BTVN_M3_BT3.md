# Bài tập về nhà: Thực hành chuẩn hóa hóa đơn chiến dịch khuyến mãi và tách mã SKU tại Routine

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S04_BTVN_M3_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Xử lý chuẩn hóa ngày tháng đa định dạng, tách ghép chuỗi và làm sạch văn bản – số liệu bằng hàm xử lý chuỗi cơ bản trên Google Sheets)
- **Session:** Session 04 - Làm sạch dữ liệu nâng cao
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Routine** (thương hiệu thời trang công sở và ứng dụng nam nữ) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `routine_campaign_invoices_raw.csv` quy mô **380 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Store_Region`), Tên chiến dịch (`Campaign_Name`), Mã ưu đãi (`Promo_Code`) và Dòng sản phẩm/Màu/Size (tách từ `SKU_Combo`). Tệp hóa đơn chiến dịch khuyến mãi năm 2025 của Routine (`380` dòng thô) bị trùng `16` hóa đơn, chứa `5` dòng số lượng lỗi, cột `Invoice_Date_Raw` trộn 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), cột `SKU_Combo` gộp 4 phần (`RT02-QuanTaySlim-Den-31`) và `Customer_Name_Raw` lộn xộn chữ hoa/thường. Tại vòng phân tích chuyên sâu (M3), nhóm nghiệp vụ cần bóc tách cơ cấu dữ liệu theo nhiều chiều Khu vực (`Store_Region`), Tên chiến dịch (`Campaign_Name`), Mã ưu đãi (`Promo_Code`) và Dòng sản phẩm/Màu/Size (tách từ `SKU_Combo`) để giải thích rõ điểm chênh lệch và nguyên nhân tác động đến hiệu quả kinh doanh.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu Kinh doanh (Business Data Analyst)** tại **Routine**, bạn được giao xử lý trọn bộ dữ liệu `routine_campaign_invoices_raw.csv` (380 bản ghi) trong phạm vi kiến thức *Làm sạch dữ liệu nâng cao*. Ở mức độ **M3**, yêu cầu đặt ra là đối chiếu đa chiều không có gợi ý từng bước để chẩn đoán nguyên nhân sai lệch hoặc chênh lệch hiệu suất bằng đúng nhóm công cụ của buổi học (nhận diện và chuẩn hóa 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) bằng `DATE/LEFT/MID/RIGHT`, tách cột bằng `SPLIT` (kèm lưu ý giữ số 0 đầu và bọc `TRIM`), chuẩn hóa chuỗi bằng `TRIM/PROPER/UPPER/LOWER`, chuyển chuỗi tiền tệ sang số bằng `SUBSTITUTE/VALUE` và gắn cờ kiểm tra `Valid_Flag` bằng hàm `IF` cơ bản), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Routine.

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
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Lọc đối chiếu `Campaign_Name` × `Order_Status` (`Hoàn thành`, `Hoàn trả`, `Đã hủy`) và điểm đánh giá `Invoice_Rating_5` để đánh giá chiến dịch nào mang lại doanh thu thực tốt nhất và chiến dịch nào bị hoàn trả nhiều.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Phân tích nhóm sản phẩm và size tách từ `SKU_Combo` kết hợp `Invoice_Note` để chỉ ra nguyên nhân đổi/trả hàng.

*Lưu ý quan trọng: Ở Session 04, sinh viên tập trung vào nhóm hàm chuẩn hóa ngày, tách chuỗi, chuyển đổi số và hàm `IF` cơ bản; phần đối chiếu tổng hợp sử dụng Filter kết hợp Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 450 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (380 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức chuẩn hóa và cờ kiểm tra `Valid_Flag` (`IF/AND`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 450 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Chẩn đoán nguyên nhân cho Routine:** Chỉ rõ nguyên nhân cốt lõi gây ra sự chênh lệch/sai lệch trong giai đoạn cả năm 2025 (Q1–Q4/2025) bằng chứng cứ số liệu từ `routine_campaign_invoices_raw.csv`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `routine_campaign_invoices_raw.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `routine_campaign_invoices_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Phối hợp cờ `IF`/`AND`, bộ lọc đa điều kiện và phân tích đối chiếu trên các trường vừa tách (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Xây dựng chính xác cột kiểm tra logic `Valid_Flag` bằng `IF`/`AND` (kèm `03_Audit_Log` đầy đủ nếu tệp có trùng/lỗi) và phối hợp `Filter` đa điều kiện trên các cột vừa tách/chuẩn hóa để đối chiếu chính xác số liệu theo các lát cắt đa chiều.
  - *Giỏi (2.8 – < 3.15 điểm):* Lập đúng cột `Valid_Flag` và đối chiếu đúng các chiều chính nhưng còn thiếu 1 lát cắt phụ hoặc ghi chú lỗi trên `03_Audit_Log` chưa thật đầy đủ.
  - *Khá (2.25 – < 2.8 điểm):* Cờ `Valid_Flag` mới kiểm tra được 1 điều kiện đơn lẻ (chưa kết hợp `AND`) hoặc lọc đối chiếu còn sót vài dòng bất hợp lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Không tách bạch rõ các dòng hợp lệ với dòng hủy/hoàn trả/trễ hạn khi đối chiếu số liệu.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Viết sai logic hàm `IF`/`AND` hoặc dùng hàm vượt phạm vi buổi học.
- **Tiêu chí 3 — Phân tích nguyên nhân chênh lệch đa chiều có bằng chứng dữ liệu cho Routine (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Phân tích sắc nét theo nhiều chiều dữ liệu thực có (Khu vực (`Store_Region`), Tên chiến dịch (`Campaign_Name`), Mã ưu đãi (`Promo_Code`) và Dòng sản phẩm/Màu/Size (tách từ `SKU_Combo`)), tách bạch rõ số liệu mô tả với chẩn đoán nguyên nhân cốt lõi của sự chênh lệch/sai lệch tại Routine trong giai đoạn cả năm 2025 (Q1–Q4/2025), mọi lập luận đều có con số dẫn chứng trực tiếp từ `routine_campaign_invoices_raw.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, chỉ ra được nguyên nhân chính có số liệu từ `routine_campaign_invoices_raw.csv` nhưng chưa làm rõ hết mối tương tác giữa các chiều dữ liệu.
  - *Khá (1.95 – < 2.4 điểm):* Nêu đúng điểm chênh lệch nổi bật của Routine nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Lập luận cảm tính, suy diễn nguyên nhân không có số liệu kiểm chứng từ `routine_campaign_invoices_raw.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Phân tích mâu thuẫn với dữ liệu thực tế hoặc bỏ trống phần chẩn đoán nguyên nhân.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 450 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M3, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

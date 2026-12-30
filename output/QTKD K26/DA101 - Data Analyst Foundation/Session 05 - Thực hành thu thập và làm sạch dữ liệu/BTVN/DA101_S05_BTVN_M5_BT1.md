# Bài tập về nhà: Thực hành tổng hợp làm sạch dữ liệu xuất thô Quý 1 đầu-cuối tại Biti's Hunter

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S05_BTVN_M5_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Thực hành tổng hợp quy trình thu thập, kiểm toán và làm sạch dữ liệu nâng cao đầu-cuối sẵn sàng cho phân tích)
- **Session:** Session 05 - Thực hành thu thập và làm sạch dữ liệu
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Biti's Hunter** (thương hiệu giày thể thao phân phối đa kênh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **Quý 1/2025 (01/2025 – 03/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `bitis_hunter_q1_dirty_export.csv` quy mô **540 dòng × 9 cột**, phản ánh hoạt động thực tế theo các chiều Kênh bán chuẩn (`Standard_Channel`), Tỉnh/Thành (tách từ `Customer_Full_Info`), Dòng giày/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái đơn (`Order_Status_Clean`). Đồng thời, bạn có bảng chuẩn SLA & Kênh bán hàng (`bitis_hunter_channel_sla_ref.csv`, 7 dòng × 8 cột) ánh xạ tên kênh viết sai (`Raw_Channel_Alias` -> `Standard_Channel`) kèm chuẩn SLA xác nhận, giao hàng và trần tỷ lệ hủy đơn để làm căn cứ đối chiếu. Tệp xuất thô Quý 1/2025 (`540` dòng) của Biti's Hunter hội tụ đầy đủ lỗi thực tế: `20` bản ghi trùng lặp, `12` dòng số lượng không hợp lệ, cột ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tên kênh viết tắt lộn xộn (`cua hang`, `Website`...), cột `Customer_Full_Info` gộp `Họ tên | Mã tỉnh`, cột `SKU_Spec_Combo` gộp 4 thông tin, đơn giá/chiết khấu dính đơn vị tiền tệ và trạng thái viết hoa/thường lẫn lộn. Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **Biti's Hunter**, bạn được giao xử lý trọn bộ dữ liệu `bitis_hunter_q1_dirty_export.csv` (540 bản ghi) trong phạm vi kiến thức *Thực hành thu thập và làm sạch dữ liệu*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (Audit Log, khử trùng lặp, chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách trường ghép bằng `SPLIT/LEFT/MID/RIGHT`, làm sạch chuỗi và đơn vị tiền tệ bằng `TRIM/PROPER/SUBSTITUTE/VALUE`, gắn cờ hợp lệ `Valid_Flag` (hoặc `SLA_Flag`) bằng hàm `IF` cơ bản và đối soát qua Filter/Status Bar), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Biti's Hunter.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1sW4zxfsb-B3-DEg6Ei2Q-afsXLOzF1sj)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`bitis_hunter_q1_dirty_export.csv`** *(540 dòng × 9 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1GW2Cai1rFfo_pY2iGCHleBc8YiCQ-TW1SFjIOiBpNu8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1yqiz1vJuB5qmA__-rQAAYMNjxFbLMs4Z/view)
  - **`bitis_hunter_channel_sla_ref.csv`** *(7 dòng × 8 cột — Biti's Hunter — Chuẩn SLA & Kênh bán hàng)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1IMo91kcIJejS4pRrY8uxTLyp2tSnsUUCviXHtI1EMS0/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ustTOu0znnlf6rrycm05g6iL1rSZ9QHe/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1q6MFK1t-Sunxc0MQF0jfgMeUH5JLq5fE/view)

#### Bảng trích xuất mẫu `bitis_hunter_q1_dirty_export.csv` (5/540 dòng đầu — hiển thị 9/9 cột tiêu biểu):
<div class="overflow-x-auto">

| Order_ID | Order_Date_Raw | Channel_Raw | Customer_Full_Info | SKU_Spec_Combo | Quantity | Unit_Price_Raw | Promo_Discount_Raw | Order_Status_Raw |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| BHQ1-4087 | 21/01/2025 | Website | LÝ  thu   huyền   \| HP | HSW25-Street-Trang-43 | 3 | 999.000 VNĐ | 50.000 đ | hoàn thành |
| BHQ1-4086 | 01-13-2025 | cua hang | Trịnh   BẢO  Tuấn  \| DN | HSM25-HunterX-Xam-43 | 2 | 1390000 | 50000 | Hoàn thành |
| BHQ1-4325 | 2025-03-27 | Shopee | Hoàng   THỊ  Long  \| HP | HSM25-HunterX-Den-38 | 1 | 1,390,000 VND | 0đ | Đã hủy |
| BHQ1-4375 | 02-26-2025 | web | Võ   PHƯƠNG  Chi  \| HN | HSW25-Street-Trang-42 | 1 | 999.000 VNĐ | 50,000 VND | Hoàn thành |
| BHQ1-4398 | 2025-03-04 | Store | HỒ  đức   nam   \| HP | HSM25-HunterX-Xam-43 | 1 | 1390000 | 100,000 VND | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`bitis_hunter_q1_dirty_export.csv`:** **540 dòng × 9 cột** thô Quý 1/2025; sau khi khử **20 bản ghi trùng lặp** còn **520 dòng duy nhất**.
  - **Quy ước định dạng ngày trong `Order_Date_Raw`:** trộn 3 định dạng `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`**.
  - Số dòng `Quantity` bất hợp lệ sau khử trùng: **12** dòng; số đơn `Đã hủy` sau khử trùng: **89** đơn.
  - **Quy tắc đối soát chuẩn** *(sau khử trùng + chuẩn hóa + loại `12` dòng `Quantity` lỗi + chỉ tính đơn `Hoàn thành`)*: **421 đơn** | Tổng số lượng: **648 đôi** | Doanh thu thuần: **790.277.000 VNĐ**.
- **`bitis_hunter_channel_sla_ref.csv`:** Bảng tham chiếu chuẩn gồm **7 dòng × 8 cột** — Biti's Hunter — Chuẩn SLA & Kênh bán hàng.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo và khảo sát định dạng lỗi nâng cao:** Mở tệp `bitis_hunter_q1_dirty_export.csv`, giữ nguyên 540 dòng gốc tại tab `01_Raw_Data`, nhân bản sang tab `02_Clean_Data` và nhận diện các cột cần chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách chuỗi hoặc làm sạch đơn vị tiền tệ kết hợp đối chiếu bảng chuẩn `bitis_hunter_channel_sla_ref.csv`.
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Thiết kế trọn gói workbook làm sạch đầu-cuối 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) cho 540 bản ghi Biti's Hunter, đảm bảo 100% đối soát Control Totals (`421` đơn / `648` đôi / `790.277.000 VNĐ`).
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Tổng hợp bảng đối chiếu theo 3 chiều (`Standard_Channel`, `Province_Code`, `Model_Line`) bằng Status Bar kèm bộ 03 khuyến nghị quản trị chất lượng dữ liệu đa kênh.
4. **Kiểm định toàn vẹn sau chuẩn hóa:** Kiểm tra không còn lỗi `#VALUE!`, khoảng trắng thừa hay ngày nằm ngoài phạm vi Quý 1/2025 (01/2025 – 03/2025), đồng thời hoàn thiện đề xuất cải thiện cho Biti's Hunter.

*Lưu ý quan trọng: Ở Session 05, sinh viên thực hành trọn vẹn quy trình làm sạch nâng cao đầu-cuối với nhóm hàm chuỗi/ngày/`IF` cơ bản; việc tổng hợp đối soát thực hiện qua Filter và Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (540 dòng gốc) và tab `02_Clean_Data` chứa pipeline công thức chuẩn hóa đầu-cuối (ngày 3 định dạng, `SPLIT/TRIM/PROPER/SUBSTITUTE/VALUE`, `IF/AND/ISNUMBER`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho Biti's Hunter:** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu Quý 1/2025 (01/2025 – 03/2025), nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `bitis_hunter_q1_dirty_export.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 540 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 540 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `bitis_hunter_q1_dirty_export.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế hoàn chỉnh pipeline làm sạch nâng cao đầu-cuối 3 tab bằng 100% công thức động sạch lỗi (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế trọn gói pipeline chuẩn hóa đầu-cuối trên bộ 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) chuyển đổi toàn bộ cột thô sang bảng chuẩn (ngày 3 định dạng, `SPLIT/TRIM/PROPER/SUBSTITUTE/VALUE`, `IF/AND/ISNUMBER`), đạt 0 lỗi `#VALUE!` và đối soát khớp 100% Control Totals theo 3 lát cắt qua `Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Hoàn thiện đủ pipeline 3 tab sạch lỗi `#VALUE!` và khớp Control Totals nhưng cách bố trí cột phụ trợ hoặc ghi chú quy tắc chuyển đổi còn chưa thật gọn.
  - *Khá (2.25 – < 2.8 điểm):* Hoàn thành hầu hết các bước chuẩn hóa nhưng còn thiếu 1 bước kiểm định hoặc chưa đối soát đủ 3 lát cắt theo yêu cầu.
  - *Trung bình (1.75 – < 2.25 điểm):* Pipeline còn thiếu bước khử trùng/chuẩn hóa ngày hoặc phải chỉnh tay một số dòng để khớp tổng.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không xây dựng được pipeline công thức động hoặc kết quả sai lệch Control Totals.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho Biti's Hunter (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của Biti's Hunter giai đoạn Quý 1/2025 (01/2025 – 03/2025) trên toàn bộ các lát cắt (Kênh bán chuẩn (`Standard_Channel`), Tỉnh/Thành (tách từ `Customer_Full_Info`), Dòng giày/Màu/Size (tách từ `SKU_Spec_Combo`) và Trạng thái đơn (`Order_Status_Clean`)) đối chiếu đầy đủ `bitis_hunter_channel_sla_ref.csv`, xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của Biti's Hunter nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `bitis_hunter_q1_dirty_export.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

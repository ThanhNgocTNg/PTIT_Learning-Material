# Bài tập về nhà: Thực hành chuẩn hóa ngày tháng đa định dạng, tách mã SKU và làm sạch chuỗi tiền tệ tại Biti's Hunter

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S04_BTVN_M5_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Xử lý chuẩn hóa ngày tháng đa định dạng, tách ghép chuỗi và làm sạch văn bản – số liệu bằng hàm xử lý chuỗi cơ bản trên Google Sheets)
- **Session:** Session 04 - Làm sạch dữ liệu nâng cao
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Biti's Hunter** (thương hiệu giày thể thao nội địa dẫn đầu thị trường) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **Quý 1/2025 (01/2025 – 03/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `bitis_hunter_raw_transactions.csv` quy mô **420 dòng × 8 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Order_Month`), Vùng bán hàng (`Store_Region`), Dòng sản phẩm (`Model_Code`), Màu sắc (`Color`) và Kích cỡ (`Size`). Đồng thời, bạn có danh mục SKU chuẩn 4 dòng giày (`bitis_hunter_sku_catalog.csv`, 4 dòng × 8 cột) ghi rõ `Model_Code`, tên sản phẩm, phân khúc và giá niêm yết chuẩn để làm căn cứ đối chiếu. Tệp giao dịch Quý 1/2025 (`420` dòng) của Biti's Hunter chưa thể tính toán trực tiếp do 4 rào cản kỹ thuật: cột `Order_Date_Raw` trộn lẫn 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang `MM-DD-YYYY`, ví dụ `02-08-2025` là ngày 08/02/2025); cột `Product_Code_Combo` gộp 3 thông tin `Model-Màu-Size` (vd `HSM0061-Xanh-41`); cột `Customer_Name_Raw` thừa khoảng trắng và lộn xộn chữ hoa/thường; hai cột `Unit_Price_Raw` và `Discount_Raw` dính đơn vị tiền tệ (`VNĐ`, `VND`, `đ`, dấu chấm). Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **Biti's Hunter**, bạn được giao xử lý trọn bộ dữ liệu `bitis_hunter_raw_transactions.csv` (420 bản ghi) trong phạm vi kiến thức *Làm sạch dữ liệu nâng cao*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (nhận diện và chuẩn hóa 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) bằng `DATE/LEFT/MID/RIGHT`, tách cột bằng `SPLIT` (kèm lưu ý giữ số 0 đầu và bọc `TRIM`), chuẩn hóa chuỗi bằng `TRIM/PROPER/UPPER/LOWER`, chuyển chuỗi tiền tệ sang số bằng `SUBSTITUTE/VALUE` và gắn cờ kiểm tra `Valid_Flag` bằng hàm `IF` cơ bản), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Biti's Hunter.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 04):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1ASTsuHxFWI-o-SwB-NAGzo4juloMpaCp)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`bitis_hunter_raw_transactions.csv`** *(420 dòng × 8 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1-SazDFzkXUGrYoU3C_ZBlB-2-goiJNYyv1-JVs3B1l0/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1uV_RYapGPMci4tonVvN3aI7Ff03T1inu/view)
  - **`bitis_hunter_sku_catalog.csv`** *(4 dòng × 8 cột — Biti's Hunter — Danh mục SKU chuẩn)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1lKdFX2A4bpI-xeNix73D_RQ_KIrMIXuPGrB51pjdlZE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1nEFfNnJozz13iQHJGGuzg819b3D29bX4/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1Uk7gS53JrGbxB9MC7nPX_1X7FEUqJjAg/view)

#### Bảng trích xuất mẫu `bitis_hunter_raw_transactions.csv` (5/420 dòng đầu — hiển thị 8/8 cột tiêu biểu):
<div class="overflow-x-auto">

| Transaction_ID | Order_Date_Raw | Product_Code_Combo | Customer_Name_Raw | Store_Region | Quantity | Unit_Price_Raw | Discount_Raw |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| BH25-3001 | 02-08-2025 | HSM0061-Xanh-41 | DƯƠNG THANH   NAM | Miền Nam | 1 | 1.350.000 VNĐ | 0 VND |
| BH25-3002 | 12/02/2025 | HSM0055-Den-41 | Hồ   THANH  Bình | Miền Trung | 1 | 1.290.000 VNĐ | 0 đ |
| BH25-3003 | 01-12-2025 | HSM0055-Xam-39 | lý   gia  GIANG | Miền Bắc | 2 | 1.290.000 đ | 100.000 VNĐ |
| BH25-3004 | 12/02/2025 | HSW0089-Trang-39 | BÙI TUẤN   TUẤN | Miền Nam | 1 | 999.000 VNĐ | 100.000đ |
| BH25-3005 | 24/01/2025 | HSW0089-Hong-37 | PHẠM THU   AN | Miền Bắc | 1 | 999000 | 50.000 đ |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`bitis_hunter_raw_transactions.csv`:** **420 dòng × 8 cột** giao dịch Quý 1/2025 (`0` trùng lặp, `0` dòng số lượng âm).
  - **Quy ước định dạng ngày trong cột `Order_Date_Raw`:** trộn 3 định dạng gồm `YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang **`MM-DD-YYYY`** (ví dụ `02-08-2025` là ngày 08/02/2025; `02-21-2025` là ngày 21/02/2025).
  - Tổng số lượng bán ra: **570 đôi**.
  - Tổng chiết khấu sau chuẩn hóa (`Discount_Clean`): **20.500.000 VNĐ**.
  - Tổng doanh thu thuần (`Quantity * Unit_Price_Clean - Discount_Clean`): **683.347.000 VNĐ**.
- **`bitis_hunter_sku_catalog.csv`:** Bảng tham chiếu chuẩn gồm **4 dòng × 8 cột** — Biti's Hunter — Danh mục SKU chuẩn.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo và khảo sát định dạng lỗi nâng cao:** Mở tệp `bitis_hunter_raw_transactions.csv`, giữ nguyên 420 dòng gốc tại tab `01_Raw_Data`, nhân bản sang tab `02_Clean_Data` và nhận diện các cột cần chuẩn hóa ngày 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY`, `MM-DD-YYYY`), tách chuỗi hoặc làm sạch đơn vị tiền tệ kết hợp đối chiếu bảng chuẩn `bitis_hunter_sku_catalog.csv`.
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Thiết kế hoàn chỉnh pipeline làm sạch nâng cao trên tab `02_Clean_Data` biến 8 cột thô thành bảng chuẩn hóa đầy đủ (`Order_Date_Clean`, `Model_Code`, `Color`, `Size`, `Customer_Name_Clean`, `Unit_Price_Clean`, `Discount_Clean`, `Net_Revenue_VND`, `Valid_Flag`) không còn lỗi `#VALUE!`.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Đối chiếu 100% Control Totals, tổng hợp số liệu qua Status Bar theo 3 lát cắt (`Order_Month`, `Store_Region`, `Size/Color`) và xây dựng bộ quy ước chuẩn hóa dữ liệu giao dịch cho hệ thống bán lẻ Biti's.
4. **Kiểm định toàn vẹn sau chuẩn hóa:** Kiểm tra không còn lỗi `#VALUE!`, khoảng trắng thừa hay ngày nằm ngoài phạm vi Quý 1/2025 (01/2025 – 03/2025), đồng thời hoàn thiện đề xuất cải thiện cho Biti's Hunter.

*Lưu ý quan trọng: Ở Session 04, sinh viên tập trung vào nhóm hàm chuẩn hóa ngày, tách chuỗi, chuyển đổi số và hàm `IF` cơ bản; phần đối chiếu tổng hợp sử dụng Filter kết hợp Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (420 dòng gốc) và tab `02_Clean_Data` chứa pipeline công thức chuẩn hóa đầu-cuối (ngày 3 định dạng, `SPLIT/TRIM/PROPER/SUBSTITUTE/VALUE`, `IF/AND/ISNUMBER`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho Biti's Hunter:** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu Quý 1/2025 (01/2025 – 03/2025), nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `bitis_hunter_raw_transactions.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 420 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 420 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `bitis_hunter_raw_transactions.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế hoàn chỉnh pipeline làm sạch nâng cao đầu-cuối 3 tab bằng 100% công thức động sạch lỗi (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế trọn gói pipeline chuẩn hóa đầu-cuối trên bộ 3 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Audit_Log`) chuyển đổi toàn bộ cột thô sang bảng chuẩn (ngày 3 định dạng, `SPLIT/TRIM/PROPER/SUBSTITUTE/VALUE`, `IF/AND/ISNUMBER`), đạt 0 lỗi `#VALUE!` và đối soát khớp 100% Control Totals theo 3 lát cắt qua `Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Hoàn thiện đủ pipeline 3 tab sạch lỗi `#VALUE!` và khớp Control Totals nhưng cách bố trí cột phụ trợ hoặc ghi chú quy tắc chuyển đổi còn chưa thật gọn.
  - *Khá (2.25 – < 2.8 điểm):* Hoàn thành hầu hết các bước chuẩn hóa nhưng còn thiếu 1 bước kiểm định hoặc chưa đối soát đủ 3 lát cắt theo yêu cầu.
  - *Trung bình (1.75 – < 2.25 điểm):* Pipeline còn thiếu bước khử trùng/chuẩn hóa ngày hoặc phải chỉnh tay một số dòng để khớp tổng.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không xây dựng được pipeline công thức động hoặc kết quả sai lệch Control Totals.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho Biti's Hunter (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của Biti's Hunter giai đoạn Quý 1/2025 (01/2025 – 03/2025) trên toàn bộ các lát cắt (Tháng (`Order_Month`), Vùng bán hàng (`Store_Region`), Dòng sản phẩm (`Model_Code`), Màu sắc (`Color`) và Kích cỡ (`Size`)) đối chiếu đầy đủ `bitis_hunter_sku_catalog.csv`, xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của Biti's Hunter nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `bitis_hunter_raw_transactions.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

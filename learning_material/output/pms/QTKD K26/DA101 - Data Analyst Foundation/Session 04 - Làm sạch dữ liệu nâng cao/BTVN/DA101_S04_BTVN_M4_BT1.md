# Bài tập về nhà: Thực hành chuẩn hóa ngày tháng đa định dạng, tách mã SKU và làm sạch chuỗi tiền tệ tại Biti's Hunter

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S04_BTVN_M4_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Xử lý chuẩn hóa ngày tháng đa định dạng, tách ghép chuỗi và làm sạch văn bản – số liệu bằng hàm xử lý chuỗi cơ bản trên Google Sheets)
- **Session:** Session 04 - Làm sạch dữ liệu nâng cao
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Biti's Hunter** (thương hiệu giày thể thao nội địa dẫn đầu thị trường) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **Quý 1/2025 (01/2025 – 03/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `bitis_hunter_raw_transactions.csv` quy mô **420 dòng × 8 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Order_Month`), Vùng bán hàng (`Store_Region`), Dòng sản phẩm (`Model_Code`), Màu sắc (`Color`) và Kích cỡ (`Size`). Đồng thời, bạn có danh mục SKU chuẩn 4 dòng giày (`bitis_hunter_sku_catalog.csv`, 4 dòng × 8 cột) ghi rõ `Model_Code`, tên sản phẩm, phân khúc và giá niêm yết chuẩn để làm căn cứ đối chiếu. Tệp giao dịch Quý 1/2025 (`420` dòng) của Biti's Hunter chưa thể tính toán trực tiếp do 4 rào cản kỹ thuật: cột `Order_Date_Raw` trộn lẫn 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang `MM-DD-YYYY`, ví dụ `02-08-2025` là ngày 08/02/2025); cột `Product_Code_Combo` gộp 3 thông tin `Model-Màu-Size` (vd `HSM0061-Xanh-41`); cột `Customer_Name_Raw` thừa khoảng trắng và lộn xộn chữ hoa/thường; hai cột `Unit_Price_Raw` và `Discount_Raw` dính đơn vị tiền tệ (`VNĐ`, `VND`, `đ`, dấu chấm). Nhằm phục vụ cuộc họp điều hành định kỳ (M4), trưởng bộ phận cần một bảng phân tích có chọn lọc, ưu tiên rõ các phân khúc rủi ro cao cùng nhận định ngắn gọn dựa trên bằng chứng số liệu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Cao cấp (Senior Data Analyst)** tại **Biti's Hunter**, bạn được giao xử lý trọn bộ dữ liệu `bitis_hunter_raw_transactions.csv` (420 bản ghi) trong phạm vi kiến thức *Làm sạch dữ liệu nâng cao*. Ở mức độ **M4**, yêu cầu đặt ra là xử lý tình huống dữ liệu có xung đột/bất thường và đề xuất phương án cải thiện khả thi dưới ràng buộc nguồn lực bằng đúng nhóm công cụ của buổi học (nhận diện và chuẩn hóa 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) bằng `DATE/LEFT/MID/RIGHT`, tách cột bằng `SPLIT` (kèm lưu ý giữ số 0 đầu và bọc `TRIM`), chuẩn hóa chuỗi bằng `TRIM/PROPER/UPPER/LOWER`, chuyển chuỗi tiền tệ sang số bằng `SUBSTITUTE/VALUE` và gắn cờ kiểm tra `Valid_Flag` bằng hàm `IF` cơ bản), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Biti's Hunter.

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
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Xử lý triệt để các rủi ro kỹ thuật khi dùng `SPLIT` (như mất số 0 đầu nếu có mã thuần số, khoảng trắng thừa) và lỗi chuyển đổi chuỗi tiền tệ lẫn cả dấu chấm lẫn dấu phẩy, kiểm tra bằng cột `ISNUMBER`.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Phân tích mối liên hệ giữa mức chiết khấu (`Discount_Clean`) và doanh thu thuần theo từng Vùng (`Store_Region`) và Màu/Size, đề xuất 02 giải pháp điều chỉnh cơ cấu tồn kho size giày cho Quý 2/2025.
4. **Kiểm định toàn vẹn sau chuẩn hóa:** Kiểm tra không còn lỗi `#VALUE!`, khoảng trắng thừa hay ngày nằm ngoài phạm vi Quý 1/2025 (01/2025 – 03/2025), đồng thời hoàn thiện đề xuất cải thiện cho Biti's Hunter.

*Lưu ý quan trọng: Ở Session 04, sinh viên tập trung vào nhóm hàm chuẩn hóa ngày, tách chuỗi, chuyển đổi số và hàm `IF` cơ bản; phần đối chiếu tổng hợp sử dụng Filter kết hợp Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (420 dòng gốc) và tab `02_Clean_Data` chứa toàn bộ cột công thức chuẩn hóa kèm kiểm định toàn vẹn `IF/ISNUMBER` chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 giải pháp cải thiện cho Biti's Hunter:** Nêu rõ 02 phương án khả thi gắn trực tiếp với điểm nghẽn phát hiện từ dữ liệu Quý 1/2025 (01/2025 – 03/2025), chỉ rõ đối tượng áp dụng và tiêu chí đo lường.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `bitis_hunter_raw_transactions.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 420 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 420 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `bitis_hunter_raw_transactions.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kiểm định toàn vẹn công thức bằng `IF`/`ISNUMBER` và xử lý triệt để lỗi `#VALUE!`/khoảng trắng/số 0 đầu (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết lập hoàn chỉnh lớp kiểm định tính toàn vẹn bằng `IF` và `ISNUMBER` cho cột ngày, cột số/tiền tệ sau chuyển đổi, kiểm soát dứt điểm khoảng trắng thừa, số 0 đầu và bảo đảm 0 lỗi `#VALUE!` trên toàn bộ bản ghi sau khử trùng của `bitis_hunter_raw_transactions.csv`.
  - *Giỏi (2.8 – < 3.15 điểm):* Kiểm tra đúng bằng `ISNUMBER` và đạt 0 lỗi `#VALUE!` trên các cột chính nhưng chưa kiểm soát chặt khoảng trắng thừa ở 1 cột phụ sau `SPLIT`.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được `ISNUMBER` cho 1 cột nhưng chưa kiểm tra đồng thời tính hợp lệ của ngày tháng và số liệu tiền tệ/số lượng.
  - *Trung bình (1.75 – < 2.25 điểm):* Bỏ qua bước kiểm định bằng `ISNUMBER`, vẫn còn sót các ô chuỗi Text lẫn trong cột số hoặc lỗi `#VALUE!`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không thực hiện kiểm định toàn vẹn công thức sau chuẩn hóa.
- **Tiêu chí 3 — Khoanh vùng điểm nghẽn rủi ro và đề xuất 02 giải pháp cải thiện khả thi cho Biti's Hunter (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Khoanh vùng chính xác các phân khúc/nhóm rủi ro trọng điểm từ `bitis_hunter_raw_transactions.csv` so với ngưỡng chuẩn `bitis_hunter_sku_catalog.csv` và đề xuất **02 giải pháp cải thiện khả thi** gắn trực tiếp với bằng chứng dữ liệu, tôn trọng ràng buộc nguồn lực và kèm tiêu chí đo lường rõ ràng.
  - *Giỏi (2.4 – < 2.7 điểm):* Xác định đúng nhóm rủi ro và đề xuất đủ 02 giải pháp hợp lý cho Biti's Hunter nhưng tiêu chí đo lường hiệu quả hoặc ràng buộc triển khai còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Khoanh vùng được vấn đề nhưng giải pháp còn chung chung, mới gắn được 01 giải pháp sát trực tiếp với con số phân tích.
  - *Trung bình (1.5 – < 1.95 điểm):* Đề xuất giải pháp mang tính lý thuyết, chưa liên kết chặt với nhóm rủi ro vừa phát hiện từ `bitis_hunter_raw_transactions.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Không khoanh vùng được điểm nghẽn hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M4, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

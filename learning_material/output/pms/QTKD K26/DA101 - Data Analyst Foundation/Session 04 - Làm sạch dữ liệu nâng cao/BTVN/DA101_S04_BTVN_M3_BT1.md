# Bài tập về nhà: Thực hành chuẩn hóa ngày tháng đa định dạng, tách mã SKU và làm sạch chuỗi tiền tệ tại Biti's Hunter

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S04_BTVN_M3_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Xử lý chuẩn hóa ngày tháng đa định dạng, tách ghép chuỗi và làm sạch văn bản – số liệu bằng hàm xử lý chuỗi cơ bản trên Google Sheets)
- **Session:** Session 04 - Làm sạch dữ liệu nâng cao
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Biti's Hunter** (thương hiệu giày thể thao nội địa dẫn đầu thị trường) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **Quý 1/2025 (01/2025 – 03/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `bitis_hunter_raw_transactions.csv` quy mô **420 dòng × 8 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Order_Month`), Vùng bán hàng (`Store_Region`), Dòng sản phẩm (`Model_Code`), Màu sắc (`Color`) và Kích cỡ (`Size`). Đồng thời, bạn có danh mục SKU chuẩn 4 dòng giày (`bitis_hunter_sku_catalog.csv`, 4 dòng × 8 cột) ghi rõ `Model_Code`, tên sản phẩm, phân khúc và giá niêm yết chuẩn để làm căn cứ đối chiếu. Tệp giao dịch Quý 1/2025 (`420` dòng) của Biti's Hunter chưa thể tính toán trực tiếp do 4 rào cản kỹ thuật: cột `Order_Date_Raw` trộn lẫn 3 định dạng (`YYYY-MM-DD`, `DD/MM/YYYY` và dạng gạch ngang `MM-DD-YYYY`, ví dụ `02-08-2025` là ngày 08/02/2025); cột `Product_Code_Combo` gộp 3 thông tin `Model-Màu-Size` (vd `HSM0061-Xanh-41`); cột `Customer_Name_Raw` thừa khoảng trắng và lộn xộn chữ hoa/thường; hai cột `Unit_Price_Raw` và `Discount_Raw` dính đơn vị tiền tệ (`VNĐ`, `VND`, `đ`, dấu chấm). Tại vòng phân tích chuyên sâu (M3), nhóm nghiệp vụ cần bóc tách cơ cấu dữ liệu theo nhiều chiều Tháng (`Order_Month`), Vùng bán hàng (`Store_Region`), Dòng sản phẩm (`Model_Code`), Màu sắc (`Color`) và Kích cỡ (`Size`) để giải thích rõ điểm chênh lệch và nguyên nhân tác động đến hiệu quả kinh doanh.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu Kinh doanh (Business Data Analyst)** tại **Biti's Hunter**, bạn được giao xử lý trọn bộ dữ liệu `bitis_hunter_raw_transactions.csv` (420 bản ghi) trong phạm vi kiến thức *Làm sạch dữ liệu nâng cao*. Ở mức độ **M3**, yêu cầu đặt ra là đối chiếu đa chiều không có gợi ý từng bước để chẩn đoán nguyên nhân sai lệch hoặc chênh lệch hiệu suất bằng đúng nhóm công cụ của buổi học (nhận diện và chuẩn hóa 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, gạch ngang `MM-DD-YYYY`) bằng `DATE/LEFT/MID/RIGHT`, tách cột bằng `SPLIT` (kèm lưu ý giữ số 0 đầu và bọc `TRIM`), chuẩn hóa chuỗi bằng `TRIM/PROPER/UPPER/LOWER`, chuyển chuỗi tiền tệ sang số bằng `SUBSTITUTE/VALUE` và gắn cờ kiểm tra `Valid_Flag` bằng hàm `IF` cơ bản), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Biti's Hunter.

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
2. **Áp dụng nhóm hàm làm sạch nâng cao và gắn cờ hợp lệ:** Bổ sung cột `Valid_Flag` bằng hàm `IF` kiểm tra tính hợp lệ của ngày (thuộc Q1/2025), số lượng (`Quantity > 0`) và đơn giá khớp `bitis_hunter_sku_catalog.csv`.
3. **Đối soát Control Totals và phân tích theo chiều dữ liệu thực có:** Dùng Filter + Status Bar đối chiếu doanh thu theo Tháng × Vùng (`Store_Region`) và theo Kích cỡ (`Size`) / Màu sắc (`Color`), phân tích dòng giày và kích cỡ chủ lực của Biti's Hunter trong Quý 1/2025.

*Lưu ý quan trọng: Ở Session 04, sinh viên tập trung vào nhóm hàm chuẩn hóa ngày, tách chuỗi, chuyển đổi số và hàm `IF` cơ bản; phần đối chiếu tổng hợp sử dụng Filter kết hợp Status Bar.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 450 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` (420 dòng gốc) và tab `02_Clean_Data` chứa các cột công thức chuẩn hóa và cờ kiểm tra `Valid_Flag` (`IF/AND`) chạy sạch không lỗi `#VALUE!`, kèm tab `03_Audit_Log` nếu có xử lý trùng lặp/lỗi.
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 450 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Chẩn đoán nguyên nhân cho Biti's Hunter:** Chỉ rõ nguyên nhân cốt lõi gây ra sự chênh lệch/sai lệch trong giai đoạn Quý 1/2025 (01/2025 – 03/2025) bằng chứng cứ số liệu từ `bitis_hunter_raw_transactions.csv`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `bitis_hunter_raw_transactions.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 420 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 420 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `bitis_hunter_raw_transactions.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Phối hợp cờ `IF`/`AND`, bộ lọc đa điều kiện và phân tích đối chiếu trên các trường vừa tách (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Xây dựng chính xác cột kiểm tra logic `Valid_Flag` bằng `IF`/`AND` (kèm `03_Audit_Log` đầy đủ nếu tệp có trùng/lỗi) và phối hợp `Filter` đa điều kiện trên các cột vừa tách/chuẩn hóa để đối chiếu chính xác số liệu theo các lát cắt đa chiều.
  - *Giỏi (2.8 – < 3.15 điểm):* Lập đúng cột `Valid_Flag` và đối chiếu đúng các chiều chính nhưng còn thiếu 1 lát cắt phụ hoặc ghi chú lỗi trên `03_Audit_Log` chưa thật đầy đủ.
  - *Khá (2.25 – < 2.8 điểm):* Cờ `Valid_Flag` mới kiểm tra được 1 điều kiện đơn lẻ (chưa kết hợp `AND`) hoặc lọc đối chiếu còn sót vài dòng bất hợp lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Không tách bạch rõ các dòng hợp lệ với dòng hủy/hoàn trả/trễ hạn khi đối chiếu số liệu.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Viết sai logic hàm `IF`/`AND` hoặc dùng hàm vượt phạm vi buổi học.
- **Tiêu chí 3 — Phân tích nguyên nhân chênh lệch đa chiều có bằng chứng dữ liệu cho Biti's Hunter (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Phân tích sắc nét theo nhiều chiều dữ liệu thực có (Tháng (`Order_Month`), Vùng bán hàng (`Store_Region`), Dòng sản phẩm (`Model_Code`), Màu sắc (`Color`) và Kích cỡ (`Size`)), tách bạch rõ số liệu mô tả với chẩn đoán nguyên nhân cốt lõi của sự chênh lệch/sai lệch tại Biti's Hunter trong giai đoạn Quý 1/2025 (01/2025 – 03/2025), mọi lập luận đều có con số dẫn chứng trực tiếp từ `bitis_hunter_raw_transactions.csv` và `bitis_hunter_sku_catalog.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, chỉ ra được nguyên nhân chính có số liệu từ `bitis_hunter_raw_transactions.csv` nhưng chưa làm rõ hết mối tương tác giữa các chiều dữ liệu.
  - *Khá (1.95 – < 2.4 điểm):* Nêu đúng điểm chênh lệch nổi bật của Biti's Hunter nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Lập luận cảm tính, suy diễn nguyên nhân không có số liệu kiểm chứng từ `bitis_hunter_raw_transactions.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Phân tích mâu thuẫn với dữ liệu thực tế hoặc bỏ trống phần chẩn đoán nguyên nhân.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 450 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M3, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

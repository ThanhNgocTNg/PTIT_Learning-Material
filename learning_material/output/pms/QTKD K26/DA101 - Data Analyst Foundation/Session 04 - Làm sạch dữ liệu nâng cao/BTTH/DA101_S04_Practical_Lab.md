# Bài thực hành Session 04: Làm sạch Dữ liệu Nâng cao — Chuẩn hóa Giao dịch Biti's Hunter

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 04 — Làm sạch dữ liệu nâng cao (Buổi Lý thuyết)
- **Chuẩn đầu ra liên kết:** `CLO2`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức:** Cá nhân
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S04_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Xử lý và thống nhất dữ liệu ngày tháng đa định dạng về đúng kiểu `Date` chuẩn trên Google Sheets, trích xuất `Day`, `Month`, `Year` bằng hàm (`DATE`, `DAY`, `MONTH`, `YEAR`).
- Tách cột dữ liệu đa trị bị gộp thành các cột đơn trị phục vụ phân tích bằng `SPLIT`, `LEFT`, `MID`, `RIGHT`.
- Chuẩn hóa chuỗi văn bản lỗi định dạng và chuyển đổi cột tiền tệ dạng văn bản sang kiểu số tính toán được bằng `TRIM`, `PROPER`, `SUBSTITUTE`, `VALUE`, sau đó cố định bảng sạch bằng `Paste Values Only`.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Xử lý Dữ liệu Bán lẻ (Retail Data Specialist)** tại bộ phận Kinh doanh của **Biti's Hunter**.

### Tình huống kinh doanh
Hệ thống bán hàng tại các đại lý vùng của Biti's Hunter vừa xuất về 420 giao dịch mẫu trong Quý 1/2025. Khi đưa vào Google Sheets để tính tổng doanh thu theo tháng, cỡ giày và màu sắc, toàn bộ phép tính đều trả về `0` hoặc lỗi do cột giá bán chứa ký tự `"đ"`, `"VND"`, cột ngày tháng trộn lẫn 3 chuẩn định dạng khác nhau, còn mã SKU, màu sắc và size giày bị gộp chung trong một ô duy nhất. Bạn có 60 phút để chuẩn hóa hoàn chỉnh bộ dữ liệu bằng công thức Google Sheets.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 04):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1ASTsuHxFWI-o-SwB-NAGzo4juloMpaCp)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`bitis_hunter_raw_transactions.csv`** *(420 dòng × 8 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1-SazDFzkXUGrYoU3C_ZBlB-2-goiJNYyv1-JVs3B1l0/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1uV_RYapGPMci4tonVvN3aI7Ff03T1inu/view)
  - **`bitis_hunter_sku_catalog.csv`** *(4 dòng × 8 cột — Bảng danh mục 4 mã SKU chuẩn `HSM0055`, `HSM0061`, `HSM0072`, `HSW0089` dùng đối soát sau khi tách `Product_Code_Combo`)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1lKdFX2A4bpI-xeNix73D_RQ_KIrMIXuPGrB51pjdlZE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1nEFfNnJozz13iQHJGGuzg819b3D29bX4/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1Uk7gS53JrGbxB9MC7nPX_1X7FEUqJjAg/view)

#### Quy tắc nhận diện 3 định dạng ngày trong `Order_Date_Raw` (Bắt buộc đối chiếu trước khi viết hàm):
- **Chuẩn ISO (`YYYY-MM-DD`):** Bắt đầu bằng 4 chữ số năm `2025` (ví dụ: `2025-01-15` = ngày 15/01/2025).
- **Chuẩn Việt Nam (`DD/MM/YYYY`):** Sử dụng dấu gạch chéo `/` (ví dụ: `12/02/2025` = ngày 12 tháng 02 năm 2025).
- **Chuẩn Mỹ (`MM-DD-YYYY`):** Sử dụng dấu gạch ngang `-` và không bắt đầu bằng `2025` (ví dụ: `02-08-2025` = ngày 08 tháng 02 năm 2025; `01-12-2025` = ngày 12 tháng 01 năm 2025).

#### Bảng trích xuất mẫu `bitis_hunter_raw_transactions.csv` (5/420 dòng đầu × 8 cột):
<div class="overflow-x-auto">

| Transaction_ID | Order_Date_Raw | Product_Code_Combo | Customer_Name_Raw | Store_Region | Quantity | Unit_Price_Raw | Discount_Raw |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| BH25-3001 | 02-08-2025 | HSM0061-Xanh-41 | DƯƠNG THANH NAM | Miền Nam | 1 | 1.350.000 VNĐ | 0 VND |
| BH25-3002 | 12/02/2025 | HSM0055-Den-41 | Hồ THANH Bình | Miền Trung | 1 | 1.290.000 VNĐ | 0 đ |
| BH25-3003 | 01-12-2025 | HSM0055-Xam-39 | lý gia GIANG | Miền Bắc | 2 | 1.290.000 đ | 100.000 VNĐ |
| BH25-3004 | 12/02/2025 | HSW0089-Trang-39 | BÙI TUẤN TUẤN | Miền Nam | 1 | 999.000 VNĐ | 100.000đ |
| BH25-3005 | 24/01/2025 | HSW0089-Hong-37 | PHẠM THU AN | Miền Bắc | 1 | 999000 | 50.000 đ |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`bitis_hunter_raw_transactions.csv`:** **420 giao dịch** Quý 1/2025 (0 trùng lặp, 0 lỗi số lượng).
  - Tổng số đôi bán ra (`SUM Quantity`): **570** đôi.
  - Tổng chiết khấu (`SUM Discount_VND`): **20,500,000 VNĐ**.
  - Tổng doanh thu thuần (`SUM Net_Revenue_VND`): **683,347,000 VNĐ**.
- **`bitis_hunter_sku_catalog.csv`:** Bảng danh mục SKU chuẩn gồm **4 dòng** (`SKU-01` đến `SKU-04`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 60 phút)

### Nhiệm vụ 1: Nhập nguyên bản dữ liệu thô và cấu hình vùng (10 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S04_[HoTen]_[MaSV]`.
2. Nhập `bitis_hunter_raw_transactions.csv` vào tab `01_Raw_Data` với tùy chọn bắt buộc: **`Convert text to numbers, dates, and formulas = No`** để ngăn Google Sheets tự hiểu sai ngày tháng.
3. Kiểm tra và ghi nhận thiết lập `File → Settings → Locale` vào Phiếu trình bày, sau đó nhân bản sang tab `02_Transform_Work` để viết công thức.

### Nhiệm vụ 2: Chuẩn hóa ngày tháng 3 định dạng và tách cột sản phẩm (20 phút — Vận dụng nâng cao — 30%)
Trên tab `02_Transform_Work`, tạo các cột chuẩn hóa bằng công thức (chỉ dùng các hàm `TRIM`, `LEFT`, `MID`, `RIGHT`, `DATE`, `DAY`, `MONTH`, `YEAR`, `SPLIT` đã học — không dùng công thức lồng phức tạp):
1. **Xử lý `Order_Date_Raw` (cột `B`) theo quy trình 3 bước lọc Filter tách riêng từng định dạng:**
   - *Bước chuẩn bị:* Tạo cột phụ `Date_Trim` (`=TRIM(B2)`) để xóa khoảng trắng thừa, sau đó bật **Filter** trên toàn bảng.
   - *Định dạng 1 — Chuẩn Việt Nam (`DD/MM/YYYY`):* Lọc cột `Date_Trim` theo điều kiện **Text contains `/`** và dán công thức `=DATE(RIGHT(I2,4), MID(I2,4,2), LEFT(I2,2))` vào cột `Order_Date_Clean` cho các dòng đang hiển thị *(giả sử `I` là cột `Date_Trim`)*.
   - *Định dạng 2 — Chuẩn ISO (`YYYY-MM-DD`):* Lọc cột `Date_Trim` theo điều kiện **Text starts with `2025-`** và dán công thức `=DATE(LEFT(I2,4), MID(I2,6,2), RIGHT(I2,2))`.
   - *Định dạng 3 — Chuẩn Mỹ (`MM-DD-YYYY`):* Lọc các ô còn trống trên cột `Order_Date_Clean` (các dòng chứa `-` và không bắt đầu bằng `2025`) và dán công thức `=DATE(RIGHT(I2,4), LEFT(I2,2), MID(I2,4,2))`.
   - Tắt bộ lọc, định dạng hiển thị cột `Order_Date_Clean` là `yyyy-mm-dd`.
2. Tạo 3 cột trích xuất bằng hàm `=DAY(...)`, `=MONTH(...)`, `=YEAR(...)` và kiểm chứng 100% giá trị `Month` nằm trong Quý 1 (`1`, `2`, `3`) năm `2025`.
3. **Tách `Product_Code_Combo` (`SKU-Mau-Size`):** Dùng `=SPLIT(C2, "-")` (hoặc `LEFT`/`MID`/`RIGHT`) tách thành 3 cột riêng biệt: `SKU_Code`, `Color`, `Shoe_Size` và đối chiếu `SKU_Code` với `bitis_hunter_sku_catalog.csv`.

### Nhiệm vụ 3: Chuẩn hóa họ tên, chuyển đổi tiền tệ sang số và cố định bảng sạch (15 phút — Phân tích — 30%)
1. **Chuẩn hóa `Customer_Name_Raw`:** Tạo cột `Customer_Name_Clean` bằng `=PROPER(TRIM(D2))`.
2. **Chuyển đổi `Unit_Price_Raw` (`G2`) và `Discount_Raw` (`H2`) sang kiểu số nguyên:** Dùng chuỗi lồng hàm `VALUE` + `SUBSTITUTE` + `TRIM` để loại bỏ `"VNĐ"`, `"VND"`, `"đ"`, dấu chấm `.`, dấu phẩy `,` và khoảng trắng thừa, tạo 2 cột số `Unit_Price_VND` và `Discount_VND`.
3. Tính `Net_Revenue_VND = Quantity * Unit_Price_VND - Discount_VND`.
4. Tạo tab `03_Clean_Data` chỉ chứa các cột đã sạch, thực hiện **Copy → Paste Values Only (`Ctrl + Shift + V`)**, định dạng số nguyên VNĐ và xác nhận khớp Control Totals (`570` đôi, `20,500,000 VNĐ` chiết khấu, `683,347,000 VNĐ` doanh thu thuần).

### Nhiệm vụ 4: Kiểm chứng số liệu Quý 1 bằng Filter & Status Bar và đề xuất quy chuẩn (15 phút — Sáng tạo — 20%)
> *Lưu ý phạm vi kiến thức:* Bộ hàm điều kiện `SUMIF`/`COUNTIF` sẽ được học chính thức ở Session 06. Tại Session 04, sinh viên bật **Filter** trên tab `03_Clean_Data` kết hợp quan sát **Status Bar (`SUM`/`COUNT`)** để kiểm chứng nhanh:
1. Lọc theo từng tháng (`Month = 1, 2, 3`): xác định tháng có doanh thu thuần và tổng mức chiết khấu cao nhất trong Quý 1/2025.
2. Lọc theo `Store_Region` và `Shoe_Size`: xác định khu vực và cỡ giày đóng góp sản lượng đôi bán ra lớn nhất.
3. Đề xuất **01 bộ quy ước chuẩn xuất tệp CSV** cho đại lý Biti's Hunter (chuẩn ngày `YYYY-MM-DD`, tách riêng 3 cột SKU/Màu/Size, số nguyên không kèm đơn vị tiền tệ).

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S04_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: Nguyên bản 420 dòng thô (`Convert = No`).
   - Tab `02_Transform_Work`: Lưu đầy đủ công thức xử lý ngày, tách chuỗi, chuẩn hóa tên và ép kiểu số.
   - Tab `03_Clean_Data`: Bảng sạch gọn gàng đã `Paste Values Only` và bật `Filter`.
2. **Phiếu trình bày bài làm:** Điền đầy đủ công thức đã dùng và kết quả vào `BTTH/DA101_S04_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Thiết lập nhập dữ liệu thô và Locale chuẩn xác (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Nhập `01_Raw_Data` với `Convert = No`, cấu hình Locale rõ ràng, tổ chức mạch lạc 3 tab làm việc.
  - *Khá (1.4 – 1.7):* Tổ chức đủ tab nhưng quên tắt `Convert` dẫn đến một vài ngày bị hiểu sai ngay ở bản thô.
  - *Trung bình (1.0 – 1.3):* Thao tác lẫn lộn công thức ngay trên bản gốc.
  - *Chưa đạt (< 1.0):* Không giữ nguyên dữ liệu thô.
- **Tiêu chí 2 — Công thức chuẩn hóa ngày tháng và tách chuỗi sản phẩm (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Chuyển đổi chính xác 100% 420 dòng ngày tháng hỗn hợp về đúng `Date` trong Quý 1/2025 (`Month` chỉ gồm `1, 2, 3`); tách đủ 3 cột `SKU_Code`, `Color`, `Shoe_Size` không lỗi công thức.
  - *Khá (2.1 – 2.6):* Tách chuỗi đúng 100% nhưng còn 1 định dạng ngày bị đảo nhầm ngày và tháng.
  - *Trung bình (1.5 – 2.0):* Chỉ xử lý được 1–2 định dạng ngày hoặc tách thủ công thay vì dùng hàm.
  - *Chưa đạt (< 1.5):* Công thức báo `#VALUE!` hàng loạt ở cột ngày hoặc không tách được cột sản phẩm.
- **Tiêu chí 3 — Chuẩn hóa văn bản, chuyển đổi tiền tệ và Paste Values (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Dùng đúng `PROPER(TRIM(...))` cho họ tên; chuyển đổi 100% `Unit_Price_Raw` và `Discount_Raw` sang số sạch; tính đúng `Net_Revenue_VND` khớp Control Totals (`683,347,000 VNĐ`) và `Paste Values Only` sang `03_Clean_Data`.
  - *Khá (2.1 – 2.6):* Xử lý đúng công thức nhưng quên `Paste Values Only` hoặc còn thừa 1 ký tự rác ở định dạng `VND`.
  - *Trung bình (1.5 – 2.0):* Phải dùng Find & Replace thủ công thay vì công thức chuẩn hóa động.
  - *Chưa đạt (< 1.5):* Cột giá/giảm giá vẫn ở dạng văn bản khiến phép cộng trả về 0 hoặc lỗi.
- **Tiêu chí 4 — Kiểm chứng số liệu Quý 1 và đề xuất chuẩn xuất dữ liệu (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Trả lời chính xác 2 câu hỏi kiểm chứng bằng Filter + Status Bar; đề xuất quy chuẩn định dạng ISO (`YYYY-MM-DD`, tách trường đơn trị, số nguyên) rõ ràng, thực tế.
  - *Khá (1.4 – 1.7):* Kết quả kiểm chứng đúng nhưng đề xuất chuẩn dữ liệu còn sơ sài.
  - *Trung bình (1.0 – 1.3):* Chỉ trả lời được 1/2 câu hỏi kiểm chứng.
  - *Chưa đạt (< 1.0):* Thiếu kiểm chứng số liệu và đề xuất.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Trước khi nộp, kiểm tra bằng hàm `=ISNUMBER(...)` trên các cột ngày chuẩn, đơn giá sạch và giảm giá sạch để đảm bảo 100% ô trả về `TRUE`.
- Nộp đường dẫn Google Sheets (chế độ `Viewer`) kèm Phiếu trình bày bài làm lên LMS.

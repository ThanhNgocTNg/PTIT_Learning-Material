# Bài thực hành Session 05: Dự án Thực hành Thu thập và Làm sạch Dữ liệu Toàn diện — Biti's Hunter Quý 1/2025

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 05 — Thực hành thu thập và làm sạch dữ liệu (Buổi Thực hành chuyên sâu)
- **Chuẩn đầu ra liên kết:** `CLO2`
- **Thời lượng thực hành tại lớp:** 90 phút (Buổi thực hành chuyên sâu / đánh giá tổng hợp theo kế hoạch học phần)
- **Hình thức:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S05_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành dự án thực hành 90 phút này, sinh viên có khả năng:
- Thiết kế và vận hành trọn vẹn một **quy trình làm sạch dữ liệu đầu-cuối (End-to-End Data Cleaning Pipeline)** kết hợp kỹ thuật cơ bản (Session 02–03) và nâng cao (Session 04) trên bộ dữ liệu xuất thô 540 dòng.
- Phối hợp nhịp nhàng loại bỏ trùng lặp, làm sạch khoảng trắng ẩn, chuẩn hóa ngày tháng đa định dạng, tách đồng thời hai cột dữ liệu ghép (`Customer_Full_Info` và `SKU_Spec_Combo`) và chuyển đổi tiền tệ văn bản sang số.
- Sử dụng hàm `IF` cơ bản gắn cờ kiểm soát (`Valid_Flag`), cố định bảng sạch bằng `Paste Values Only` và xây dựng **Bảng Đối chiếu Kiểm toán Chất lượng** đạt chuẩn bàn giao.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Phân tích Dữ liệu Kinh doanh (Commercial Data Analyst)** phụ trách tổng hợp báo cáo Quý 1/2025 cho nhãn hàng **Biti's Hunter**.

### Tình huống kinh doanh
Phòng Kinh doanh Biti's Hunter vừa gom dữ liệu bán hàng Quý 1/2025 từ 3 nguồn (`Cửa hàng`, `Shopee Mall`, `Website`) thành một tệp xuất thô duy nhất gồm 540 dòng. Tuy nhiên, tệp dữ liệu chứa đồng thời nhiều nhóm lỗi: mã đơn bị xuất lặp, ngày bán lẫn 3 định dạng có khoảng trắng thừa, họ tên khách bị ghép chung với tỉnh/thành bằng dấu `|`, mã sản phẩm ghép 4 thành phần bằng dấu `-`, đơn giá và giảm giá ở dạng văn bản tiền tệ hỗn hợp, cùng các dòng số lượng âm hoặc để trống. Bạn có 90 phút để xây dựng quy trình làm sạch bài bản và bàn giao bảng dữ liệu sẵn sàng cho báo cáo Quý 1.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1sW4zxfsb-B3-DEg6Ei2Q-afsXLOzF1sj)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`bitis_hunter_q1_dirty_export.csv`** *(540 dòng × 9 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1GW2Cai1rFfo_pY2iGCHleBc8YiCQ-TW1SFjIOiBpNu8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1yqiz1vJuB5qmA__-rQAAYMNjxFbLMs4Z/view)
  - **`bitis_hunter_channel_sla_ref.csv`** *(7 dòng × 8 cột — Bảng chuẩn ánh xạ biến thể kênh bán `Raw_Channel_Alias` → `Standard_Channel` và thông số SLA/phí sàn)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1IMo91kcIJejS4pRrY8uxTLyp2tSnsUUCviXHtI1EMS0/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ustTOu0znnlf6rrycm05g6iL1rSZ9QHe/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1q6MFK1t-Sunxc0MQF0jfgMeUH5JLq5fE/view)

#### Bảng trích xuất mẫu `bitis_hunter_q1_dirty_export.csv` (5/540 dòng đầu × 9 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date_Raw | Channel_Raw | Customer_Full_Info | SKU_Spec_Combo | Quantity | Unit_Price_Raw | Promo_Discount_Raw | Order_Status_Raw |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| BHQ1-4087 | 21/01/2025 | Website | LÝ thu huyền \| HP | HSW25-Street-Trang-43 | 3 | 999.000 VNĐ | 50.000 đ | hoàn thành |
| BHQ1-4086 | 01-13-2025 | cua hang | Trịnh BẢO Tuấn \| DN | HSM25-HunterX-Xam-43 | 2 | 1390000 | 50000 | Hoàn thành |
| BHQ1-4325 | 2025-03-27 | Shopee | Hoàng THỊ Long \| HP | HSM25-HunterX-Den-38 | 1 | 1,390,000 VND | 0đ | Đã hủy |
| BHQ1-4375 | 02-26-2025 | web | Võ PHƯƠNG Chi \| HN | HSW25-Street-Trang-42 | 1 | 999.000 VNĐ | 50,000 VND | Hoàn thành |
| BHQ1-4398 | 2025-03-04 | Store | HỒ đức nam \| HP | HSM25-HunterX-Xam-43 | 1 | 1390000 | 100,000 VND | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`bitis_hunter_q1_dirty_export.csv`:** **540 dòng thô** → sau khi loại **20 dòng trùng `Order_ID`** còn **520 đơn duy nhất**.
- **Phân bổ trạng thái & lỗi sau khử trùng (520 đơn):**
  - Trạng thái: `Hoàn thành` (**431** đơn), `Đã hủy` (**89** đơn).
  - Lỗi số lượng: **12 dòng `Quantity` lỗi** (âm, bằng 0 hoặc để trống) cần gắn cờ `Valid_Flag`.
- **Tập đơn Hoàn thành hợp lệ (`Valid & Completed`):** **421 đơn** — Tổng sản lượng: **648 đôi giày** — Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **790,277,000 VNĐ**.
- **`bitis_hunter_channel_sla_ref.csv`:** Bảng tham chiếu chuẩn gồm **7 dòng** (`CH-01` đến `CH-07`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 90 phút)

### Nhiệm vụ 1: Khởi tạo Pipeline 4 tab và kiểm toán lỗi ban đầu (15 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S05_[HoTen]_[MaSV]` với 4 tab theo quy chuẩn: `01_Raw_Data`, `02_Staging_Formulas`, `03_Clean_Data`, `04_Audit_Summary`.
2. Nhập `bitis_hunter_q1_dirty_export.csv` vào `01_Raw_Data` với `Convert text to numbers, dates, and formulas = No`, đóng băng dòng 1.
3. Trên tab `04_Audit_Summary`, thống kê hiện trạng bản thô trước xử lý (dùng `Filter` + `Status Bar` hoặc hàm đếm cơ bản): tổng số dòng (**540**), số dòng trùng `Order_ID` (**20**), số dòng `Quantity` rỗng hoặc `<= 0` (**12**), danh sách các biến thể lỗi ở `Channel_Raw` và `Order_Status_Raw`.

### Nhiệm vụ 2: Loại trùng, chuẩn hóa ngày 3 định dạng và tách đa cột (30 phút — Vận dụng nâng cao — 30%)
Sao chép dữ liệu sang tab `02_Staging_Formulas` và thực hiện tuần tự:
1. **Xóa trùng lặp:** Dùng `Remove duplicates` theo cột `Order_ID` (xác nhận còn đúng **520 đơn duy nhất**).
2. **Làm sạch ngày tháng (`Order_Date_Raw`):** Áp dụng quy tắc nhận diện (dấu `/` là `DD/MM/YYYY`, bắt đầu `2025` là `YYYY-MM-DD`, dấu `-` còn lại là `MM-DD-YYYY`) theo quy trình 3 bước lọc Filter từ Session 04 (không cần công thức lồng phức tạp):
   - Tạo cột phụ `Date_Trim` (`=TRIM(B2)`), bật **Filter** và lần lượt lọc:
     + **Text contains `/`** (chuẩn Việt Nam `DD/MM/YYYY`): dán `=DATE(RIGHT(J2,4), MID(J2,4,2), LEFT(J2,2))` vào `Order_Date_Clean` *(giả sử `J` là cột `Date_Trim`)*.
     + **Text starts with `2025-`** (chuẩn ISO `YYYY-MM-DD`): dán `=DATE(LEFT(J2,4), MID(J2,6,2), RIGHT(J2,2))`.
     + **Các ô còn trống ở `Order_Date_Clean`** (chuẩn Mỹ `MM-DD-YYYY`): dán `=DATE(RIGHT(J2,4), LEFT(J2,2), MID(J2,4,2))`.
   - Tắt bộ lọc, định dạng `yyyy-mm-dd` và tạo thêm cột `Month = MONTH(...)` xác nhận toàn bộ 520 đơn nằm trong tháng `1`, `2`, `3` năm `2025`.
3. **Tách và chuẩn hóa `Customer_Full_Info`:** Dùng `=SPLIT(D2, "|")` tách thành 2 cột; áp dụng `=PROPER(TRIM(...))` cho `Customer_Name` và chuẩn hóa mã tỉnh (`HN` → `Hà Nội`, `HCM` → `TP.HCM`, `DN` → `Đà Nẵng`, `HP` → `Hải Phòng`) thành cột `City`.
4. **Tách `SKU_Spec_Combo`:** Dùng `=SPLIT(E2, "-")` tách thành 4 cột: `Model_Code`, `Collection` (`Street`, `HunterX`, `Core`), `Color`, `Shoe_Size`.

### Nhiệm vụ 3: Chuẩn hóa danh mục, ép kiểu tiền tệ, gắn `Valid_Flag` và cố định bảng sạch (25 phút — Phân tích — 30%)
1. **Chuẩn hóa danh mục:** Đối chiếu `bitis_hunter_channel_sla_ref.csv` để đồng nhất `Channel_Raw` về 3 kênh chuẩn (`Cửa hàng Biti's`, `Shopee Mall`, `Website Biti's` hoặc `Cửa hàng`, `Shopee Mall`, `Website`) và `Order_Status_Raw` về 2 nhãn chuẩn (`Hoàn thành`, `Đã hủy`).
2. **Chuyển đổi tiền tệ:** Dùng lồng hàm `VALUE` + `SUBSTITUTE` + `TRIM` chuyển đổi `Unit_Price_Raw` và `Promo_Discount_Raw` sang kiểu số nguyên VNĐ (`Unit_Price_VND`, `Promo_Discount_VND`).
3. **Gắn cờ `Valid_Flag` & tính `Net_Revenue_VND`:**
   - Gắn `Valid_Flag` chỉ dùng các hàm `IF`, `AND`, `ISNUMBER` đã học ở Session 04 với tham chiếu ô thực tế *(giả sử `F2` là `Quantity` và `$S2` là cột `Order_Status` đã chuẩn hóa)*:  
     `=IF(AND(ISNUMBER(F2), F2>0), IF($S2="Hoàn thành", "Hợp lệ", "Đã hủy"), "Lỗi số lượng")`
   - Tính `Net_Revenue_VND` *(giả sử `$T2` là `Valid_Flag`, `Q2` là `Unit_Price_VND`, `R2` là `Promo_Discount_VND`)*:  
     `=IF($T2="Hợp lệ", F2*Q2-R2, 0)`
4. **Xuất bảng sạch (`03_Clean_Data`):** Copy toàn bộ các cột chuẩn sang tab `03_Clean_Data` bằng **Paste Values Only (`Ctrl + Shift + V`)**, định dạng tiền tệ VNĐ và cài đặt `Data Validation` cho `Channel`, `City`, `Order_Status`.

### Nhiệm vụ 4: Lập báo cáo kiểm toán chất lượng và tổng hợp nhanh Quý 1 (20 phút — Sáng tạo — 20%)
Trên tab `04_Audit_Summary`:
1. Hoàn thiện **Bảng Kiểm toán Trước – Sau Làm sạch** đối chiếu khớp Control Totals (`540` dòng thô → `520` đơn duy nhất → `421` đơn Hoàn thành hợp lệ, `648` đôi, `790,277,000 VNĐ`).
2. Lọc trên tab `03_Clean_Data` với `Valid_Flag = "Hợp lệ"` kết hợp đọc `Status Bar` (hoặc dán khung mẫu `SUMIFS`/`COUNTIFS`, lưu ý hàm điều kiện học chính thức ở Session 06) để lập 2 bảng tóm tắt nhanh:
   - Doanh thu thuần và số đơn hợp lệ theo **Tháng (1, 2, 3)**.
   - Doanh thu thuần và số đôi giày bán ra theo **Bộ sưu tập (`Collection`: Street, HunterX, Core)**.
3. Viết nhận định ngắn (4–5 dòng) chỉ ra tháng cao điểm/thấp điểm Quý 1 và sự khác biệt giữa bộ sưu tập dẫn đầu về **sản lượng** so với bộ sưu tập có **giá trị đơn cao**.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S05_[HoTen]_[MaSV]`):** Đủ 4 tab (`01_Raw_Data`, `02_Staging_Formulas`, `03_Clean_Data`, `04_Audit_Summary`) vận hành trơn tru, không lỗi công thức.
2. **Phiếu trình bày bài làm:** Điền đầy đủ kết quả vào `BTTH/DA101_S05_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Thiết kế Pipeline 4 tab và kiểm toán lỗi ban đầu (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Tổ chức đủ 4 tab chuẩn mực, giữ nguyên bản thô (`Convert = No`), kiểm đếm đầy đủ và chính xác 100% các nhóm lỗi trước xử lý.
  - *Khá (1.4 – 1.7):* Đủ 4 tab nhưng thiếu 1 chỉ tiêu kiểm toán hoặc chưa ghi rõ phạm vi lỗi.
  - *Trung bình (1.0 – 1.3):* Trộn lẫn bảng thô và bảng công thức trung gian.
  - *Chưa đạt (< 1.0):* Không có quy trình tách bước và kiểm toán ban đầu.
- **Tiêu chí 2 — Xử lý ngày tháng, tách đa cột và chuẩn hóa văn bản/danh mục (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Xóa trùng đúng còn **520 mã đơn** duy nhất; 100% ngày tháng chuẩn Quý 1/2025; tách sạch 2 cột `Customer_Full_Info` và 4 cột `SKU_Spec_Combo`; chuẩn hóa 100% `Channel`, `City`, `Order_Status`.
  - *Khá (2.1 – 2.6):* Đạt 85–95% độ sạch, còn sót vài ô khoảng trắng thừa hoặc 1–2 biến thể tỉnh/kênh.
  - *Trung bình (1.5 – 2.0):* Tách thiếu cột hoặc còn lỗi định dạng ngày trên nhiều dòng.
  - *Chưa đạt (< 1.5):* Không tách được dữ liệu ghép hoặc vẫn còn dòng trùng lặp.
- **Tiêu chí 3 — Chuyển đổi tiền tệ, gắn `Valid_Flag` và cố định bảng sạch (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* 100% giá và giảm giá chuyển thành số chuẩn bằng công thức; xử lý minh bạch 12 dòng `Quantity` lỗi bằng `Valid_Flag`; `03_Clean_Data` đã `Paste Values Only` gọn đẹp kèm Data Validation, khớp Control Total **421 đơn — 790,277,000 VNĐ**.
  - *Khá (2.1 – 2.6):* Chuyển đổi tiền tệ đúng nhưng quên `Paste Values Only` hoặc chưa loại đơn `Đã hủy` khi tính `Net_Revenue_VND`.
  - *Trung bình (1.5 – 2.0):* Tính doanh thu còn lẫn đơn hủy hoặc lỗi `#VALUE!` tại các dòng số lượng trống.
  - *Chưa đạt (< 1.5):* Không tính được `Net_Revenue_VND` do dữ liệu tiền tệ vẫn là chuỗi văn bản.
- **Tiêu chí 4 — Bảng kiểm toán Trước/Sau và nhận định Quý 1 (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đối chiếu Trước/Sau khớp 100%, lập đủ 2 bảng tổng hợp theo Tháng và Bộ sưu tập chính xác; nhận định nêu đúng diễn biến mùa vụ Quý 1 và khác biệt sản lượng/giá trị giữa các bộ sưu tập.
  - *Khá (1.4 – 1.7):* Bảng tổng hợp đúng nhưng nhận định còn sơ lược.
  - *Trung bình (1.0 – 1.3):* Chỉ tính được 1 trong 2 bảng tổng hợp.
  - *Chưa đạt (< 1.0):* Thiếu báo cáo tổng hợp và nhận định.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Kiểm tra kiểu số của cột ngày, giá bán, giảm giá và doanh thu bằng `ISNUMBER` trước khi bàn giao.
- Toàn bộ công thức giữ nguyên ở `02_Staging_Formulas` để giảng viên kiểm tra kỹ thuật; tab `03_Clean_Data` chỉ chứa giá trị sạch cố định (`Paste Values Only`).

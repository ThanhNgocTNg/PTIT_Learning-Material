# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 08

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 08 - Kiểm tra giữa môn
### Chuẩn đầu ra: CLO1, CLO2, CLO3 (Tổng hợp quy trình kiểm toán, làm sạch dữ liệu và tính toán chỉ số kinh doanh nửa đầu học phần)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`longchau_midterm_raw_sales.csv`** | FPT Long Châu | **525 dòng × 12 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`longchau_pharmacy_directory.csv`** | FPT Long Châu (Danh mục 36 Nhà thuốc) | **36 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`guardian_beauty_midterm_raw.csv`** | Guardian Việt Nam | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`concung_mothercare_midterm_raw.csv`** | Con Cưng | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### Quy ước nhận diện định dạng ngày tháng hỗn hợp (BẮT BUỘC)
- Chuỗi có **4 chữ số năm ở đầu** cùng dấu gạch ngang (`YYYY-MM-DD`, ví dụ `2025-03-15`): định dạng chuẩn ISO (`Năm-Tháng-Ngày`).
- Chuỗi dùng **dấu gạch chéo `/`** (`DD/MM/YYYY`, ví dụ `15/03/2025`): định dạng Việt Nam (`Ngày/Tháng/Năm`).
- Chuỗi dùng **dấu gạch ngang `-`** với **4 chữ số năm ở cuối** (`MM-DD-YYYY`, ví dụ `02-08-2025` là ngày **08 tháng 02 năm 2025**): định dạng chuẩn Mỹ (`Tháng-Ngày-Năm`).

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`longchau_midterm_raw_sales.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Order_ID` | `LCQ1-5380` | Mã định danh duy nhất của đơn hàng |
| 2 | `Order_Date_Raw` | `21/03/2025` | Ngày đơn hàng dạng thô (hỗn hợp DD/MM/YYYY, YYYY-MM-DD, MM-DD-YYYY) |
| 3 | `Region_Raw` | `HN` | Khu vực / Tỉnh thành dạng thô (có mã viết tắt) |
| 4 | `Pharmacy_Code` | `NT-HN-08` | Mã cơ sở nhà thuốc FPT Long Châu |
| 5 | `Channel_Raw` | `App Long Châu` | Kênh bán hàng dạng thô (chứa biến thể hoa/thường, viết tắt) |
| 6 | `SKU_Group_Combo` | `LC04-ThietBiYTe-Cai` | Chuỗi gộp Mã nhóm - Ngành thuốc - Đơn vị tính |
| 7 | `Customer_Name_Raw` | `  lê   quốc  GIANG ` | Họ tên khách hàng dạng thô (dư khoảng trắng, sai viết hoa) |
| 8 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 9 | `Unit_Price_Raw` | `620,000 VND` | Đơn giá dạng chuỗi có ký tự tiền tệ (cần chuẩn hóa số) |
| 10 | `COGS_Per_Unit_VND` | `445000` | Giá vốn trên mỗi đơn vị sản phẩm (VNĐ) |
| 11 | `Marketing_Cost_VND` | `40000` | Chi phí Marketing phân bổ (VNĐ) |
| 12 | `Order_Status_Raw` | `Hoàn thành` | Trạng thái đơn hàng dạng thô (cần chuẩn hóa hoa/thường) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`longchau_pharmacy_directory.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Pharmacy_Code` | `NT-DN-01` | Mã cơ sở nhà thuốc FPT Long Châu |
| 2 | `Pharmacy_Name` | `Long Châu Đà Nẵng Cơ sở 01` | Trường thông tin nghiệp vụ chuẩn của FPT Long Châu (Danh mục 36 Nhà thuốc) |
| 3 | `Standard_City` | `Đà Nẵng` | Trường thông tin nghiệp vụ chuẩn của FPT Long Châu (Danh mục 36 Nhà thuốc) |
| 4 | `Store_Format` | `Nhà thuốc Tiêu chuẩn` | Mô hình cửa hàng (WinMart Siêu thị, WinMart+...) |
| 5 | `Quarterly_Target_Rev_VND` | `120000000` | Trường thông tin nghiệp vụ chuẩn của FPT Long Châu (Danh mục 36 Nhà thuốc) |
| 6 | `Target_Gross_Margin_Pct` | `26.0` | Trường thông tin nghiệp vụ chuẩn của FPT Long Châu (Danh mục 36 Nhà thuốc) |
| 7 | `Max_Cancel_Rate_Pct` | `3.5` | Trường thông tin nghiệp vụ chuẩn của FPT Long Châu (Danh mục 36 Nhà thuốc) |
| 8 | `Directory_Note` | `Danh mục nhà thuốc chuẩn đối soát Q1/2025` | Trường thông tin nghiệp vụ chuẩn của FPT Long Châu (Danh mục 36 Nhà thuốc) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`guardian_beauty_midterm_raw.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `GUAR08-1139` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-07-11` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q3-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Website Chính thức` | Kênh bán hàng |
| 6 | `Product_Combo` | `SP03-MoiRaMat-SizeL` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `PHAN  văn   bình  ` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `293` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `4` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `520.000đ` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `2080000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `1144000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `257000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `3.6` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Đặt mua lặp lại qua chương trình ưu đãi` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`concung_mothercare_midterm_raw.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `CONC08-1065` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-05-26` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q2-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `web` | Kênh bán hàng |
| 6 | `Product_Combo` | `SP01-ChuLuc-TieuChuan` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | ` Lê   PHƯƠNG  Yến ` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `115` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1360000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `789000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `103000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.0` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Cần kiểm tra đồng bộ mã khuyến mãi` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`longchau_midterm_raw_sales.csv` (FPT Long Châu):**
  - Quy mô thô (`raw_rows`): **525 dòng × 12 cột** | Trùng lặp tuyệt đối (`exact_dups`): **25** | Số dòng duy nhất (`unique_rows`): **500**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **15 dòng** (trước khử trùng: 18 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **407** | Doanh thu thuần hợp lệ: **307,230,000 VNĐ** | Lợi nhuận gộp: **100,962,000 VNĐ** | Lợi nhuận ròng/đóng góp: **92,861,000 VNĐ**.
- **`longchau_pharmacy_directory.csv` (FPT Long Châu (Danh mục 36 Nhà thuốc)):**
  - Quy mô thô (`raw_rows`): **36 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **36**.
- **`guardian_beauty_midterm_raw.csv` (Guardian Việt Nam):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **384**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **6 dòng** (trước khử trùng: 8 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **304** | Doanh thu thuần hợp lệ: **265,330,000 VNĐ** | Lợi nhuận gộp: **111,833,000 VNĐ**.
- **`concung_mothercare_midterm_raw.csv` (Con Cưng):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **364**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **6 dòng** (trước khử trùng: 8 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **284** | Doanh thu thuần hợp lệ: **266,530,000 VNĐ** | Lợi nhuận gộp: **112,692,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

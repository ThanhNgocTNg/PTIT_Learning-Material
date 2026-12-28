# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 02

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 02 - Tổ chức và làm sạch dữ liệu
### Chuẩn đầu ra: CLO2 (Áp dụng công cụ Google Sheets chuẩn hóa, kiểm toán và làm sạch dữ liệu thô cơ bản)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`coolmate_raw_orders_basic.csv`** | Coolmate | **450 dòng × 9 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`coolmate_product_price_list.csv`** | Coolmate (Bảng giá niêm yết 5 dòng sản phẩm) | **5 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`phuclong_pos_raw_logs.csv`** | Phúc Long Coffee & Tea | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`pharmacity_inventory_raw_check.csv`** | Pharmacity | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`coolmate_raw_orders_basic.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Order_ID` | `CM25-1263` | Mã định danh duy nhất của đơn hàng |
| 2 | `Order_Date` | `2025-03-15` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Customer_Name` | `Nguyễn Bảo Đạt` | Họ và tên khách hàng |
| 4 | `City` | `Da Nang` | Thành phố giao hàng |
| 5 | `Channel` | `TikTok Shop` | Kênh bán hàng |
| 6 | `Product_Category` | `Combo 3 Quần lót nam` | Nhóm / Ngành hàng sản phẩm |
| 7 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 8 | `Unit_Price_VND` | `299000` | Đơn giá niêm yết (VNĐ) |
| 9 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`coolmate_product_price_list.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `SKU_Prefix` | `CM-AT` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Bảng giá niêm yết 5 dòng sản phẩm) |
| 2 | `Product_Category` | `Áo thun thể thao` | Nhóm / Ngành hàng sản phẩm |
| 3 | `Standard_Unit_Price_VND` | `199000` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Bảng giá niêm yết 5 dòng sản phẩm) |
| 4 | `Standard_COGS_VND` | `89500` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Bảng giá niêm yết 5 dòng sản phẩm) |
| 5 | `Target_Gross_Margin_Pct` | `55.0` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Bảng giá niêm yết 5 dòng sản phẩm) |
| 6 | `Min_Valid_Qty` | `1` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Bảng giá niêm yết 5 dòng sản phẩm) |
| 7 | `Max_Normal_Qty` | `10` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Bảng giá niêm yết 5 dòng sản phẩm) |
| 8 | `Category_Note` | `Dòng chủ lực bán chạy nhất (chuẩn 199.000 VNĐ)` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Bảng giá niêm yết 5 dòng sản phẩm) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`phuclong_pos_raw_logs.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `PHCL02-1061` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-11-07` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q4-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Đà Nẵng` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `GrabFood` | Kênh bán hàng |
| 6 | `Product_Category` | `Hộp Trà Oolong Quà tặng` | Nhóm / Ngành hàng sản phẩm |
| 7 | `Customer_Name` | `Hồ Anh Yến` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `80` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `3` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `135000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `10000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `395000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `182000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `47000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `3.9` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Ít đường, thêm trân châu` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`pharmacity_inventory_raw_check.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `PHAR02-1191` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-09-09` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q3-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Nhà thuốc trực tiếp` | Kênh bán hàng |
| 6 | `Product_Category` | `Thực phẩm chức năng` | Nhóm / Ngành hàng sản phẩm |
| 7 | `Customer_Name` | `Đỗ Phương Hùng` | Họ và tên khách hàng |
| 8 | `Stock_On_Hand_Units` | `126` | Số lượng tồn kho hiện hữu tại nhà thuốc |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `340000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `680000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `394000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `46000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `3.8` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Pharmacist_Note` | `Khách thành viên P-Xu` | Ghi chú tư vấn của dược sĩ |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`coolmate_raw_orders_basic.csv` (Coolmate):**
  - Quy mô thô (`raw_rows`): **450 dòng × 9 cột** | Trùng lặp tuyệt đối (`exact_dups`): **15** | Số dòng duy nhất (`unique_rows`): **435**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **4 dòng** (trước khử trùng: 4 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **301** | Doanh thu thuần hợp lệ: **176,492,000 VNĐ**.
  - Lưu ý kiểm toán sau khử trùng (435 dòng): **5 ô trống City** (bản thô có 7), **3 ô trống Order_Status**, **5 dòng sai đơn giá** (đối chiếu `coolmate_product_price_list.csv`), **2 dòng ngoại lai Quantity >= 50**. Nếu tính GMV mọi đơn có số lượng hợp lệ (gồm cả Đang giao/Đã hủy): **429 đơn — 246,721,000 VNĐ**.
- **`coolmate_product_price_list.csv` (Coolmate (Bảng giá niêm yết 5 dòng sản phẩm)):**
  - Quy mô thô (`raw_rows`): **5 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **5**.
- **`phuclong_pos_raw_logs.csv` (Phúc Long Coffee & Tea):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **384**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **5 dòng** (trước khử trùng: 5 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **305** | Doanh thu thuần hợp lệ: **74,639,000 VNĐ** | Lợi nhuận gộp: **45,934,000 VNĐ**.
- **`pharmacity_inventory_raw_check.csv` (Pharmacity):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **364**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **5 dòng** (trước khử trùng: 5 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **301** | Doanh thu thuần hợp lệ: **192,705,500 VNĐ** | Lợi nhuận gộp: **78,218,500 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

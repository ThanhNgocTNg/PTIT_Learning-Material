# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 01

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 01 - Tổng quan về phân tích dữ liệu
### Chuẩn đầu ra: CLO1 (Hiểu bản chất dữ liệu kinh doanh, phân biệt Data - Information - Insight và quy trình phân tích 4 bước)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`highlands_store_orders_sample.csv`** | Highlands Coffee | **480 dòng × 11 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`highlands_store_master.csv`** | Highlands Coffee (Bảng chuẩn 6 cửa hàng) | **6 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`coolmate_d2c_orders_survey.csv`** | Coolmate | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`winmart_fresh_batch_logs.csv`** | WinMart+ | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`highlands_store_orders_sample.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Order_ID` | `HL25-0001` | Mã định danh duy nhất của đơn hàng |
| 2 | `Order_Date` | `2025-03-01` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Store_Branch` | `HN - Phạm Ngọc Thạch` | Tên chi nhánh cửa hàng |
| 4 | `Shift` | `Ca Sáng (07:00-11:30)` | Ca làm việc trong ngày (Sáng / Trưa / Tối) |
| 5 | `Product_Category` | `Freeze` | Nhóm / Ngành hàng sản phẩm |
| 6 | `Product_Name` | `Cookies & Cream (M)` | Tên sản phẩm cụ thể |
| 7 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 8 | `Unit_Price_VND` | `65000` | Đơn giá niêm yết (VNĐ) |
| 9 | `Revenue_VND` | `65000` | Doanh thu ghi nhận (VNĐ) |
| 10 | `Payment_Method` | `Chuyển khoản QR` | Phương thức thanh toán |
| 11 | `Customer_Type` | `Khách văn phòng` | Phân khúc khách hàng |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`highlands_store_master.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Store_Code` | `HL-HN-01` | Mã cửa hàng / siêu thị |
| 2 | `Store_Branch` | `HN - Phạm Ngọc Thạch` | Tên chi nhánh cửa hàng |
| 3 | `District` | `Đống Đa` | Trường thông tin nghiệp vụ chuẩn của Highlands Coffee (Bảng chuẩn 6 cửa hàng) |
| 4 | `Store_Format` | `Flagship Phố lớn` | Mô hình cửa hàng (WinMart Siêu thị, WinMart+...) |
| 5 | `Seating_Capacity` | `95` | Trường thông tin nghiệp vụ chuẩn của Highlands Coffee (Bảng chuẩn 6 cửa hàng) |
| 6 | `Monthly_Target_Revenue_VND` | `7500000` | Trường thông tin nghiệp vụ chuẩn của Highlands Coffee (Bảng chuẩn 6 cửa hàng) |
| 7 | `Open_Year` | `2018` | Trường thông tin nghiệp vụ chuẩn của Highlands Coffee (Bảng chuẩn 6 cửa hàng) |
| 8 | `Area_Manager_Zone` | `Hà Nội Trung tâm` | Trường thông tin nghiệp vụ chuẩn của Highlands Coffee (Bảng chuẩn 6 cửa hàng) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`coolmate_d2c_orders_survey.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `COOL01-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-21` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `TP.HCM` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Shopee Mall` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Phan Thu Hưng` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `137` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1360000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `789000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `130000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.2` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Yêu cầu tư vấn đổi kích cỡ/quy cách` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`winmart_fresh_batch_logs.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Batch_ID` | `WMB01-1001` | Mã lô nhập hàng thực phẩm tươi sống |
| 2 | `Receive_Date` | `2025-10-21` | Ngày nhập lô hàng vào cửa hàng |
| 3 | `Quarter` | `Q4-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Store_Code` | `WM-CẦ-12` | Mã cửa hàng / siêu thị |
| 6 | `Store_Format` | `WinMart+ Khu dân cư` | Mô hình cửa hàng (WinMart Siêu thị, WinMart+...) |
| 7 | `Fresh_Category` | `Thực phẩm chế biến sẵn` | Nhóm hàng thực phẩm tươi sống |
| 8 | `SKU_Name` | `Cơm hộp & Salad tươi WinMart` | Tên SKU hàng hóa |
| 9 | `Received_Qty_Kg` | `48.3` | Khối lượng nhập kho (kg) |
| 10 | `Sold_Qty_Kg` | `46.6` | Khối lượng bán thực tế (kg) |
| 11 | `Spoilage_Qty_Kg` | `1.7` | Khối lượng hao hụt / hủy hỏng (kg) |
| 12 | `Unit_Price_VND` | `55000` | Đơn giá niêm yết (VNĐ) |
| 13 | `Net_Revenue_VND` | `2563000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 14 | `COGS_VND` | `1727000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 15 | `Shelf_Life_Days` | `1` | Thời hạn sử dụng chuẩn của lô hàng (ngày) |
| 16 | `Batch_Status` | `Hoàn thành` | Trạng thái xử lý lô hàng tươi |
| 17 | `Quality_Note` | `Bán hết trước khung giờ giảm giá 19h` | Ghi chú kiểm soát chất lượng lô hàng |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`highlands_store_orders_sample.csv` (Highlands Coffee):**
  - Quy mô thô (`raw_rows`): **480 dòng × 11 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **480**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **480** | Doanh thu thuần hợp lệ: **40,009,000 VNĐ**.
  - Tổng sản lượng (`SUM Quantity`): **803 ly/bánh** tại đúng **6 cửa hàng** (HN - Cầu Giấy, HN - Hồ Gươm, HN - Mỹ Đình, HN - Nguyễn Chí Thanh, HN - Phạm Ngọc Thạch, HN - Times City).
- **`highlands_store_master.csv` (Highlands Coffee (Bảng chuẩn 6 cửa hàng)):**
  - Quy mô thô (`raw_rows`): **6 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **6**.
- **`coolmate_d2c_orders_survey.csv` (Coolmate):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **400**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **332** | Doanh thu thuần hợp lệ: **285,360,000 VNĐ** | Lợi nhuận gộp: **120,401,000 VNĐ**.
- **`winmart_fresh_batch_logs.csv` (WinMart+):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **380**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **320** | Doanh thu thuần hợp lệ: **1,684,756,000 VNĐ** | Lợi nhuận gộp: **367,009,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

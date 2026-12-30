# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 07

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh
### Chuẩn đầu ra: CLO3 (Thực hành tính toán, phân tích bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro biên lợi nhuận)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`mwg_q2_orders_marketing_finance.csv`** | Thế Giới Di Động (MWG - Q2/2025) | **540 dòng × 15 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`mwg_store_cluster_targets.csv`** | Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán) | **15 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`bachhoaxanh_fresh_dry_operations.csv`** | Bách Hóa Xanh (Vận hành Tươi/Khô) | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`winmart_store_format_financials.csv`** | WinCommerce (Tài chính WinMart / WinMart+) | **380 dòng × 16 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`mwg_q2_orders_marketing_finance.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `MWGQ2-0001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Month` | `2025-04` | Tháng phát sinh dữ liệu (YYYY-MM) |
| 3 | `Region` | `Miền Bắc` | Khu vực / Miền địa lý |
| 4 | `Store_Cluster` | `Hà Nội - Cụm 1` | Cụm điểm bán / khu vực quản lý |
| 5 | `Sales_Channel` | `Cửa hàng trực tiếp` | Kênh bán hàng |
| 6 | `Product_Category` | `Điện thoại` | Nhóm / Ngành hàng sản phẩm |
| 7 | `Visits_Traffic` | `2146` | Tổng lượt truy cập / ghé thăm |
| 8 | `Orders_Completed` | `135` | Số đơn hàng hoàn thành |
| 9 | `Orders_Cancelled` | `2` | Số đơn hàng bị hủy |
| 10 | `New_Customers` | `49` | Số khách hàng mới |
| 11 | `Gross_Revenue_VND` | `1602707000` | Doanh thu gộp trước chiết khấu (VNĐ) |
| 12 | `Discount_VND` | `39785000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 13 | `COGS_VND` | `1360717000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `38453000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Operating_Cost_VND` | `80879000` | Chi phí vận hành phân bổ (VNĐ) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`mwg_store_cluster_targets.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Target_ID` | `MWG-CL-01` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán) |
| 2 | `Region` | `Miền Bắc` | Khu vực / Miền địa lý |
| 3 | `Store_Cluster` | `Hà Nội - Cụm 1` | Cụm điểm bán / khu vực quản lý |
| 4 | `Primary_Channel` | `Cửa hàng trực tiếp` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán) |
| 5 | `Monthly_Target_Net_Rev_VND` | `12500000000` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán) |
| 6 | `Target_Net_Margin_Pct` | `8.5` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán) |
| 7 | `Max_Cancel_Rate_Pct` | `3.5` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán) |
| 8 | `Max_Mkt_To_Rev_Pct` | `6.0` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`bachhoaxanh_fresh_dry_operations.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `BHX07-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Report_Date` | `2025-08-25` | Ngày ghi nhận báo cáo vận hành |
| 3 | `Quarter` | `Q3-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `TP.HCM` | Khu vực / Miền địa lý |
| 5 | `Store_Code` | `BHX-261` | Mã cửa hàng / siêu thị |
| 6 | `Store_Type` | `BHX Mini Khu dân cư` | Loại hình cửa hàng Bách Hóa Xanh |
| 7 | `Department` | `Hàng Khô & FMCG` | Bộ phận ngành hàng (Hàng Tươi sống / Hàng Khô & FMCG) |
| 8 | `Product_Group` | `Đồ uống & Sữa` | Nhóm sản phẩm gia dụng |
| 9 | `Footfall_Customers` | `1308` | Lượt khách vào siêu thị |
| 10 | `Transactions_Count` | `1026` | Số giao dịch thanh toán |
| 11 | `Avg_Basket_VND` | `149000` | Giá trị giỏ hàng trung bình (VNĐ) |
| 12 | `Net_Revenue_VND` | `152874000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `123828000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Shrinkage_Spoilage_VND` | `759000` | Giá trị hao hụt / hủy hàng tươi sống (VNĐ) |
| 15 | `Operating_Cost_VND` | `18119000` | Chi phí vận hành phân bổ (VNĐ) |
| 16 | `Store_Status` | `Hoạt động ổn định` | Trạng thái vận hành / tài chính cửa hàng |
| 17 | `Operation_Note` | `Giảm giá 30% hàng tươi sau 19:30` | Ghi chú vận hành cửa hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`winmart_store_format_financials.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `WINC07-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Month` | `2025-06` | Tháng phát sinh dữ liệu (YYYY-MM) |
| 3 | `Quarter` | `Q2-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Hải Phòng` | Khu vực / Miền địa lý |
| 5 | `Store_Code` | `WMC-1024` | Mã cửa hàng / siêu thị |
| 6 | `Store_Format` | `WinMart+ Khu dân cư` | Mô hình cửa hàng (WinMart Siêu thị, WinMart+...) |
| 7 | `Category_Mix` | `Đồ uống & Sữa` | Nhóm ngành hàng tại cửa hàng |
| 8 | `Footfall_Visits` | `2689` | Lượt khách ghé thăm cửa hàng |
| 9 | `Bills_Count` | `1919` | Số hóa đơn bán hàng |
| 10 | `Avg_Bill_VND` | `143000` | Giá trị hóa đơn trung bình (VNĐ) |
| 11 | `Net_Revenue_VND` | `274417000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 12 | `COGS_VND` | `219534000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 13 | `Rent_Utility_VND` | `19666000` | Chi phí thuê mặt bằng & điện nước (VNĐ) |
| 14 | `Staff_Operating_VND` | `32630000` | Chi phí nhân sự & vận hành cửa hàng (VNĐ) |
| 15 | `Store_Status` | `Cần rà soát chi phí` | Trạng thái vận hành / tài chính cửa hàng |
| 16 | `Financial_Note` | `Cần rà soát định biên nhân sự ca thấp điểm` | Ghi chú tài chính điểm bán |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`mwg_q2_orders_marketing_finance.csv` (Thế Giới Di Động (MWG - Q2/2025)):**
  - Quy mô thô (`raw_rows`): **540 dòng × 15 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **540**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **78,679** | Doanh thu thuần hợp lệ: **391,481,859,000 VNĐ** | Lợi nhuận gộp: **47,007,510,000 VNĐ** | Lợi nhuận ròng/đóng góp: **5,005,415,000 VNĐ**.
  - Phân bổ cân bằng theo tháng: **{'2025-04': 180, '2025-05': 180, '2025-06': 180}** | Số bản ghi phát sinh lợi nhuận ròng âm (`Net_Profit_VND < 0`): **157 dòng** (tập trung ở phân khúc `Sàn TMĐT × Laptop` và `Sàn TMĐT × Điện thoại`).
- **`mwg_store_cluster_targets.csv` (Thế Giới Di Động (Chỉ tiêu 15 Cụm điểm bán)):**
  - Quy mô thô (`raw_rows`): **15 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **15**.
- **`bachhoaxanh_fresh_dry_operations.csv` (Bách Hóa Xanh (Vận hành Tươi/Khô)):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **400**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **400** | Doanh thu thuần hợp lệ: **39,292,919,000 VNĐ** | Lợi nhuận gộp: **9,056,535,000 VNĐ**.
- **`winmart_store_format_financials.csv` (WinCommerce (Tài chính WinMart / WinMart+)):**
  - Quy mô thô (`raw_rows`): **380 dòng × 16 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **380**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **380** | Doanh thu thuần hợp lệ: **177,443,649,000 VNĐ** | Lợi nhuận gộp: **42,529,942,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

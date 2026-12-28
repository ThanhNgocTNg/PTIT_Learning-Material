# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 09

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 09 - Bảng tổng hợp (Pivot table)
### Chuẩn đầu ra: CLO3, CLO4 (Thiết kế Pivot Table đa chiều tổng hợp doanh thu, cơ cấu và biên lợi nhuận)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`vinamilk_regional_sales_2025.csv`** | Vinamilk | **600 dòng × 10 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`vinamilk_distributor_targets_2025.csv`** | Vinamilk (Chỉ tiêu 12 Tỉnh/Thành) | **12 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`th_truemilk_channel_quarterly.csv`** | TH True Milk | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`masan_fmcg_regional_distribution.csv`** | Masan Consumer | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`vinamilk_regional_sales_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `VNM25-0011` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Quarter` | `Q3-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 3 | `Region` | `Miền Nam` | Khu vực / Miền địa lý |
| 4 | `Province` | `Cần Thơ` | Tỉnh / Thành phố |
| 5 | `Channel` | `GT (Truyền thống)` | Kênh bán hàng |
| 6 | `Product_Line` | `Sữa bột trẻ em` | Dòng sản phẩm |
| 7 | `Units_Sold_Cartons` | `765` | Sản lượng bán ra (thùng) |
| 8 | `Revenue_Million_VND` | `906.45` | Doanh thu (triệu VNĐ) |
| 9 | `Gross_Profit_Million_VND` | `426.44` | Lợi nhuận gộp (triệu VNĐ) |
| 10 | `Order_Status` | `Đã hủy/Điều chỉnh` | Trạng thái xử lý đơn hàng |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`vinamilk_distributor_targets_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Distributor_Code` | `NPP-01` | Trường thông tin nghiệp vụ chuẩn của Vinamilk (Chỉ tiêu 12 Tỉnh/Thành) |
| 2 | `Province` | `Bình Dương` | Tỉnh / Thành phố |
| 3 | `Region` | `Miền Nam` | Khu vực / Miền địa lý |
| 4 | `Market_Tier` | `Thị trường Trọng điểm` | Trường thông tin nghiệp vụ chuẩn của Vinamilk (Chỉ tiêu 12 Tỉnh/Thành) |
| 5 | `Annual_Target_Rev_Million_VND` | `42000.0` | Trường thông tin nghiệp vụ chuẩn của Vinamilk (Chỉ tiêu 12 Tỉnh/Thành) |
| 6 | `Target_Gross_Margin_Pct` | `38.5` | Trường thông tin nghiệp vụ chuẩn của Vinamilk (Chỉ tiêu 12 Tỉnh/Thành) |
| 7 | `Max_Adjust_Rate_Pct` | `4.0` | Trường thông tin nghiệp vụ chuẩn của Vinamilk (Chỉ tiêu 12 Tỉnh/Thành) |
| 8 | `Target_Note` | `Chỉ tiêu phân phối năm 2025 theo tỉnh/thành` | Trường thông tin nghiệp vụ chuẩn của Vinamilk (Chỉ tiêu 12 Tỉnh/Thành) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`th_truemilk_channel_quarterly.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `THTR09-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-11` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `TP.HCM` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Cửa hàng Flagship` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Bùi Khánh Long` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `79` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1360000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `789000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `106000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.8` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Cần kiểm tra đồng bộ mã khuyến mãi` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`masan_fmcg_regional_distribution.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `MASA09-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-11` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Đà Nẵng` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Website Chính thức` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Dương Khánh Hưng` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `100` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1360000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `789000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `82000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.1` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Khách hài lòng tốc độ phục vụ` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`vinamilk_regional_sales_2025.csv` (Vinamilk):**
  - Quy mô thô (`raw_rows`): **600 dòng × 10 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **600**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **570** | Doanh thu thuần hợp lệ: **405,740.45 triệu VNĐ** | Lợi nhuận gộp: **163,862.04 triệu VNĐ**.
- **`vinamilk_distributor_targets_2025.csv` (Vinamilk (Chỉ tiêu 12 Tỉnh/Thành)):**
  - Quy mô thô (`raw_rows`): **12 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **12**.
- **`th_truemilk_channel_quarterly.csv` (TH True Milk):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **400**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **328** | Doanh thu thuần hợp lệ: **307,340,000 VNĐ** | Lợi nhuận gộp: **130,223,000 VNĐ**.
- **`masan_fmcg_regional_distribution.csv` (Masan Consumer):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **380**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **316** | Doanh thu thuần hợp lệ: **287,390,000 VNĐ** | Lợi nhuận gộp: **120,769,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

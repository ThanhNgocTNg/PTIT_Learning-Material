# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 06

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 06 - Các chỉ số phân tích trong kinh doanh
### Chuẩn đầu ra: CLO3 (Thiết lập và tính toán chuẩn xác hệ thống chỉ số Bán hàng, Tài chính và Marketing trên Google Sheets)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`mwg_monthly_business_metrics.csv`** | Thế Giới Di Động (MWG) | **432 dòng × 11 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`mwg_category_kpi_benchmarks.csv`** | Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền) | **12 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`fptshop_regional_channel_kpis.csv`** | FPT Shop | **400 dòng × 18 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`cellphones_digital_campaign_metrics.csv`** | CellphoneS (Chiến dịch Digital) | **380 dòng × 16 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`mwg_monthly_business_metrics.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Month` | `2025-01` | Tháng phát sinh dữ liệu (YYYY-MM) |
| 2 | `Region` | `Miền Bắc` | Khu vực / Miền địa lý |
| 3 | `Store_Cluster` | `Miền Bắc - Cụm 1` | Cụm điểm bán / khu vực quản lý |
| 4 | `Category` | `Điện thoại` | Ngành hàng kinh doanh |
| 5 | `Website_Traffic` | `40785` | Lượt truy cập Website |
| 6 | `Total_Orders` | `1112` | Tổng số đơn hàng |
| 7 | `New_Customers` | `451` | Số khách hàng mới |
| 8 | `Revenue_VND` | `12635336000` | Doanh thu ghi nhận (VNĐ) |
| 9 | `COGS_VND` | `10803212000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 10 | `Marketing_Spend_VND` | `481310000` | Chi phí Marketing / Quảng cáo (VNĐ) |
| 11 | `Operating_Cost_VND` | `771733000` | Chi phí vận hành phân bổ (VNĐ) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`mwg_category_kpi_benchmarks.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Benchmark_ID` | `BM-S06-01` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền) |
| 2 | `Region` | `Miền Bắc` | Khu vực / Miền địa lý |
| 3 | `Category` | `Điện thoại` | Ngành hàng kinh doanh |
| 4 | `Target_Gross_Margin_Pct` | `14.5` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền) |
| 5 | `Target_Net_Margin_Pct` | `6.5` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền) |
| 6 | `Target_CVR_Pct` | `2.8` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền) |
| 7 | `Max_CAC_VND` | `320000` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền) |
| 8 | `Benchmark_Note` | `Chuẩn KPI mục tiêu 6 tháng đầu năm 2025` | Trường thông tin nghiệp vụ chuẩn của Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`fptshop_regional_channel_kpis.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `FPTS06-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-06-15` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q2-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Hotline Doanh nghiệp` | Kênh bán hàng |
| 6 | `Product_Category` | `Laptop` | Nhóm / Ngành hàng sản phẩm |
| 7 | `Product_Model` | `ASUS Vivobook 15 OLED` | Tên dòng máy / sản phẩm điện tử |
| 8 | `Customer_Name` | `Bùi Hải Mai` | Họ và tên khách hàng |
| 9 | `Traffic_Visits` | `156` | Lượt truy cập trang sản phẩm / cửa hàng |
| 10 | `Clicks` | `88` | Số lượt nhấp chuột quảng cáo |
| 11 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 12 | `Unit_Price_VND` | `17490000` | Đơn giá niêm yết (VNĐ) |
| 13 | `Discount_VND` | `1050000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 14 | `Net_Revenue_VND` | `16440000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 15 | `COGS_VND` | `15040000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 16 | `Marketing_Spend_VND` | `610000` | Chi phí Marketing / Quảng cáo (VNĐ) |
| 17 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 18 | `Customer_Note` | `Đăng ký trả góp 0% qua thẻ tín dụng` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`cellphones_digital_campaign_metrics.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Campaign_ID` | `CELL06-1001` | Mã bản ghi chiến dịch quảng cáo số |
| 2 | `Campaign_Date` | `2025-01-24` | Ngày chạy chiến dịch quảng cáo |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Ad_Platform` | `YouTube Review Seeding` | Nền tảng chạy quảng cáo số |
| 6 | `Product_Category` | `Âm thanh & Phụ kiện` | Nhóm / Ngành hàng sản phẩm |
| 7 | `Impressions` | `119108` | Số lượt hiển thị quảng cáo |
| 8 | `Clicks` | `3823` | Số lượt nhấp chuột quảng cáo |
| 9 | `Traffic_Visits` | `3501` | Lượt truy cập trang sản phẩm / cửa hàng |
| 10 | `Orders_Completed` | `56` | Số đơn hàng hoàn thành |
| 11 | `Avg_Unit_Price_VND` | `2950000` | Đơn giá trung bình (VNĐ) |
| 12 | `Ad_Spend_VND` | `7540000` | Chi phí quảng cáo số (VNĐ) |
| 13 | `Net_Revenue_VND` | `165200000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 14 | `COGS_VND` | `102420000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 15 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 16 | `Campaign_Note` | `Tối ưu từ khóa tìm kiếm trả góp` | Ghi chú tối ưu chiến dịch |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`mwg_monthly_business_metrics.csv` (Thế Giới Di Động (MWG)):**
  - Quy mô thô (`raw_rows`): **432 dòng × 11 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **432**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **518,852** | Doanh thu thuần hợp lệ: **2,497,598,094,000 VNĐ** | Lợi nhuận gộp: **442,721,481,000 VNĐ** | Lợi nhuận ròng/đóng góp: **180,736,788,000 VNĐ**.
  - Khóa duy nhất (`Month × Region × Store_Cluster × Category`): **432/432 dòng duy nhất** (6 tháng × 3 miền × 6 cụm điểm bán × 4 ngành hàng). `Gross_Profit = Revenue_VND - COGS_VND`; `Net_Profit = Gross_Profit - Marketing_Spend_VND - Operating_Cost_VND`.
- **`mwg_category_kpi_benchmarks.csv` (Thế Giới Di Động (Chuẩn KPI Ngành hàng × Miền)):**
  - Quy mô thô (`raw_rows`): **12 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **12**.
- **`fptshop_regional_channel_kpis.csv` (FPT Shop):**
  - Quy mô thô (`raw_rows`): **400 dòng × 18 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **400**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **327** | Doanh thu thuần hợp lệ: **7,328,300,000 VNĐ** | Lợi nhuận gộp: **870,850,000 VNĐ**.
- **`cellphones_digital_campaign_metrics.csv` (CellphoneS (Chiến dịch Digital)):**
  - Quy mô thô (`raw_rows`): **380 dòng × 16 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **380**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **326** | Doanh thu thuần hợp lệ: **163,798,700,000 VNĐ** | Lợi nhuận gộp: **27,544,530,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

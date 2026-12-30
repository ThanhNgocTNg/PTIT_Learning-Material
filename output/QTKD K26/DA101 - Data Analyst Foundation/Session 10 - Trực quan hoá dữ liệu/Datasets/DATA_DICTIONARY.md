# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 10

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 10 - Trực quan hoá dữ liệu
### Chuẩn đầu ra: CLO4 (Lựa chọn và thiết kế biểu đồ kinh doanh chuẩn xác, truyền tải thông điệp trực quan)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`sunhouse_shopee_campaign_2025.csv`** | Sunhouse Mall (Shopee) | **480 dòng × 8 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`sunhouse_campaign_roas_targets.csv`** | Sunhouse Mall (Chuẩn ROAS Chiến dịch) | **8 dòng × 7 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`locknlock_multichannel_quarters.csv`** | Lock&Lock Việt Nam | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`kangaroo_seasonal_appliance_sales.csv`** | Tập đoàn Kangaroo | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`sunhouse_shopee_campaign_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Month` | `2025-01` | Tháng phát sinh dữ liệu (YYYY-MM) |
| 2 | `Product_Group` | `Nồi chiên không dầu` | Nhóm sản phẩm gia dụng |
| 3 | `Campaign_Type` | `Ngày đôi & Flash Sale` | Loại hình chiến dịch Shopee |
| 4 | `Sessions` | `29496` | Số phiên truy cập gian hàng |
| 5 | `Orders` | `277` | Số đơn hàng phát sinh |
| 6 | `Revenue_Million_VND` | `407.8` | Doanh thu (triệu VNĐ) |
| 7 | `Ad_Spend_Million_VND` | `89.4` | Chi phí quảng cáo (triệu VNĐ) |
| 8 | `Net_Profit_Million_VND` | `42.6` | Lợi nhuận ròng (triệu VNĐ) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`sunhouse_campaign_roas_targets.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Target_ID` | `SH-BM-01` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Chuẩn ROAS Chiến dịch) |
| 2 | `Product_Group` | `Bếp từ & Hồng ngoại` | Nhóm sản phẩm gia dụng |
| 3 | `Campaign_Type` | `Livestream Shopee Live` | Loại hình chiến dịch Shopee |
| 4 | `Target_ROAS` | `7.5` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Chuẩn ROAS Chiến dịch) |
| 5 | `Target_Net_Margin_Pct` | `18.0` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Chuẩn ROAS Chiến dịch) |
| 6 | `Max_Ad_To_Rev_Pct` | `16.0` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Chuẩn ROAS Chiến dịch) |
| 7 | `Policy_Note` | `Mục tiêu ROAS & Biên ròng chiến dịch Shopee 2025` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Chuẩn ROAS Chiến dịch) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`locknlock_multichannel_quarters.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `LOCK10-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-21` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Hà Nội` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `TikTok Shop` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Đặng Hải Hưng` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `84` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1360000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `789000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `116000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.4` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Cần kiểm tra đồng bộ mã khuyến mãi` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`kangaroo_seasonal_appliance_sales.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `TPON10-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-02` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `TikTok Shop` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Đặng Bảo Tùng` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `164` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `3` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `50000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1990000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `1183000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `221000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.3` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Cần kiểm tra đồng bộ mã khuyến mãi` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`sunhouse_shopee_campaign_2025.csv` (Sunhouse Mall (Shopee)):**
  - Quy mô thô (`raw_rows`): **480 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **480**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **134,322** | Doanh thu thuần hợp lệ: **160,648.50 triệu VNĐ** | Lợi nhuận ròng/đóng góp: **25,602.80 triệu VNĐ**.
  - Đối soát riêng 10 tháng đầu năm (`2025-01` đến `2025-10`): **103,423 đơn** | Doanh thu: **123,890.90 triệu VNĐ** | Chi phí QC: **18,551.40 triệu VNĐ** | Lợi nhuận ròng: **19,831.70 triệu VNĐ**.
- **`sunhouse_campaign_roas_targets.csv` (Sunhouse Mall (Chuẩn ROAS Chiến dịch)):**
  - Quy mô thô (`raw_rows`): **8 dòng × 7 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **8**.
- **`locknlock_multichannel_quarters.csv` (Lock&Lock Việt Nam):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **400**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **325** | Doanh thu thuần hợp lệ: **271,720,000 VNĐ** | Lợi nhuận gộp: **115,147,000 VNĐ**.
- **`kangaroo_seasonal_appliance_sales.csv` (Tập đoàn Kangaroo):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **380**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **307** | Doanh thu thuần hợp lệ: **274,870,000 VNĐ** | Lợi nhuận gộp: **115,598,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

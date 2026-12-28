# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 11

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 11 - Thực hành trực quan hoá dữ liệu
### Chuẩn đầu ra: CLO4 (Xây dựng Dashboard quản trị 1 màn hình với KPI Scorecards và hệ thống biểu đồ trực quan)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`sunhouse_shopee_full_year_2025.csv`** | Sunhouse Mall (Shopee - Cả năm 2025) | **576 dòng × 12 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`sunhouse_sku_rating_reviews.csv`** | Sunhouse Mall (Đánh giá & ROAS tham chiếu) | **12 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`philips_home_omnichannel_monthly.csv`** | Philips Gia Dụng Việt Nam | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`tefal_dealer_scorecard_2025.csv`** | Tefal Việt Nam | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`sunhouse_shopee_full_year_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Month` | `2025-01` | Tháng phát sinh dữ liệu (YYYY-MM) |
| 2 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 3 | `Product_Group` | `Nồi chiên không dầu` | Nhóm sản phẩm gia dụng |
| 4 | `Traffic_Source` | `Shopee Ads` | Nguồn lưu lượng truy cập |
| 5 | `Impressions` | `160684` | Số lượt hiển thị quảng cáo |
| 6 | `Clicks` | `10005` | Số lượt nhấp chuột quảng cáo |
| 7 | `Orders` | `276` | Số đơn hàng phát sinh |
| 8 | `Revenue_Million_VND` | `403.0` | Doanh thu (triệu VNĐ) |
| 9 | `COGS_Million_VND` | `245.8` | Giá vốn hàng bán (triệu VNĐ) |
| 10 | `Ad_Spend_Million_VND` | `58.4` | Chi phí quảng cáo (triệu VNĐ) |
| 11 | `Platform_Fee_Million_VND` | `34.3` | Phí sàn thương mại điện tử (triệu VNĐ) |
| 12 | `Net_Profit_Million_VND` | `64.5` | Lợi nhuận ròng (triệu VNĐ) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`sunhouse_sku_rating_reviews.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Review_ID` | `SH-REV-01` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Đánh giá & ROAS tham chiếu) |
| 2 | `Product_Group` | `Bếp từ & Hồng ngoại` | Nhóm sản phẩm gia dụng |
| 3 | `Traffic_Source` | `Organic & Voucher` | Nguồn lưu lượng truy cập |
| 4 | `Avg_Rating_5` | `4.64` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Đánh giá & ROAS tham chiếu) |
| 5 | `Total_Reviews_2025` | `2085` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Đánh giá & ROAS tham chiếu) |
| 6 | `Return_Rate_Pct` | `2.1` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Đánh giá & ROAS tham chiếu) |
| 7 | `Target_ROAS` | `12.0` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Đánh giá & ROAS tham chiếu) |
| 8 | `Review_Note` | `Chỉ số đánh giá & chuẩn ROAS tham chiếu 2025` | Trường thông tin nghiệp vụ chuẩn của Sunhouse Mall (Đánh giá & ROAS tham chiếu) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`philips_home_omnichannel_monthly.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `PHIL11-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-24` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Cửa hàng Flagship` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Nguyễn Hải Thảo` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `75` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1360000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `789000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `89000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.8` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Cần kiểm tra đồng bộ mã khuyến mãi` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`tefal_dealer_scorecard_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `TEFA11-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-01` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Website Chính thức` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Dương Mai Yến` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `129` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `50000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1310000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `789000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `135000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.2` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Khách hài lòng tốc độ phục vụ` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`sunhouse_shopee_full_year_2025.csv` (Sunhouse Mall (Shopee - Cả năm 2025)):**
  - Quy mô thô (`raw_rows`): **576 dòng × 12 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **576**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **79,279** | Doanh thu thuần hợp lệ: **112,658.70 triệu VNĐ** | Lợi nhuận ròng/đóng góp: **21,761.20 triệu VNĐ**.
- **`sunhouse_sku_rating_reviews.csv` (Sunhouse Mall (Đánh giá & ROAS tham chiếu)):**
  - Quy mô thô (`raw_rows`): **12 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **12**.
- **`philips_home_omnichannel_monthly.csv` (Philips Gia Dụng Việt Nam):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **400**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **326** | Doanh thu thuần hợp lệ: **262,780,000 VNĐ** | Lợi nhuận gộp: **110,154,000 VNĐ**.
- **`tefal_dealer_scorecard_2025.csv` (Tefal Việt Nam):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **380**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **322** | Doanh thu thuần hợp lệ: **289,470,000 VNĐ** | Lợi nhuận gộp: **122,020,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

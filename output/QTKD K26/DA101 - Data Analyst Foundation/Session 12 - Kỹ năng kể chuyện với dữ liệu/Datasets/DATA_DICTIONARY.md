# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 12

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 12 - Kỹ năng kể chuyện với dữ liệu
### Chuẩn đầu ra: CLO5 (Chuyển hóa kết quả phân tích thành câu chuyện dữ liệu thuyết phục theo cấu trúc Bối cảnh - Phát hiện - Insight - Đề xuất)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`tch_loyalty_retention_2025.csv`** | The Coffee House | **540 dòng × 13 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`tch_store_cluster_benchmarks.csv`** | The Coffee House (Chuẩn 10 Cụm cửa hàng) | **10 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`phuclong_tea_launch_hourly.csv`** | Phúc Long Coffee & Tea | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`katinat_delivery_app_retention.csv`** | Katinat Saigon Kafe | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`tch_loyalty_retention_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Month` | `2025-01` | Tháng phát sinh dữ liệu (YYYY-MM) |
| 2 | `City` | `TP.HCM` | Thành phố giao hàng |
| 3 | `Store_Cluster` | `Quận 1 - Văn phòng` | Cụm điểm bán / khu vực quản lý |
| 4 | `Peak_Time_Slot` | `Sáng (07:30-09:30)` | Khung giờ cao điểm phục vụ |
| 5 | `Member_Tier` | `Thành viên Mới` | Hạng thành viên thân thiết |
| 6 | `Active_Members` | `1419` | Số hội viên hoạt động trong tháng |
| 7 | `Repeat_Orders` | `1463` | Số đơn hàng mua lặp lại |
| 8 | `Avg_Order_Value_VND` | `58000` | Giá trị đơn hàng trung bình AOV (VNĐ) |
| 9 | `Revenue_Million_VND` | `84.9` | Doanh thu (triệu VNĐ) |
| 10 | `Retention_Rate_Pct` | `70.1` | Tỷ lệ giữ chân hội viên (%) |
| 11 | `Churn_Rate_Pct` | `29.9` | Tỷ lệ rời bỏ hội viên (%) |
| 12 | `Avg_Wait_Time_Min` | `6.4` | Thời gian chờ trung bình tại quầy (phút) |
| 13 | `CSAT_Score_5` | `4.4` | Điểm hài lòng khách hàng CSAT (thang 5) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`tch_store_cluster_benchmarks.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Benchmark_ID` | `TCH-BM-01` | Trường thông tin nghiệp vụ chuẩn của The Coffee House (Chuẩn 10 Cụm cửa hàng) |
| 2 | `City` | `TP.HCM` | Thành phố giao hàng |
| 3 | `Store_Cluster` | `Bình Thạnh - Đại học` | Cụm điểm bán / khu vực quản lý |
| 4 | `Max_Wait_Time_Min` | `4.0` | Trường thông tin nghiệp vụ chuẩn của The Coffee House (Chuẩn 10 Cụm cửa hàng) |
| 5 | `Target_CSAT_5` | `4.4` | Trường thông tin nghiệp vụ chuẩn của The Coffee House (Chuẩn 10 Cụm cửa hàng) |
| 6 | `Target_Retention_Pct` | `82.0` | Trường thông tin nghiệp vụ chuẩn của The Coffee House (Chuẩn 10 Cụm cửa hàng) |
| 7 | `Max_Churn_Pct` | `18.0` | Trường thông tin nghiệp vụ chuẩn của The Coffee House (Chuẩn 10 Cụm cửa hàng) |
| 8 | `Benchmark_Note` | `Chuẩn SLA vận hành & giữ chân hội viên TCH 2025` | Trường thông tin nghiệp vụ chuẩn của The Coffee House (Chuẩn 10 Cụm cửa hàng) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`phuclong_tea_launch_hourly.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `PHCL12-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-25` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `TikTok Shop` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Võ Tuấn Tùng` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `98` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `20000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1340000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `789000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `114000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.6` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Phản hồi giao chậm giờ cao điểm` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`katinat_delivery_app_retention.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `KATI12-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-26` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Shopee Mall` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Chủ lực Cao cấp` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Hoàng Thị Quân` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `74` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `680000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `50000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `630000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `394000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `65000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.6` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Đã hủy` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Khách hài lòng tốc độ phục vụ` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`tch_loyalty_retention_2025.csv` (The Coffee House):**
  - Quy mô thô (`raw_rows`): **540 dòng × 13 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **540**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **900,431** | Doanh thu thuần hợp lệ: **69,947.80 triệu VNĐ**.
  - Thời gian chờ trung bình: **4.9 phút** | Tỷ lệ rời bỏ TB: **17.1%** | CSAT TB: **4.73/5.0**.
- **`tch_store_cluster_benchmarks.csv` (The Coffee House (Chuẩn 10 Cụm cửa hàng)):**
  - Quy mô thô (`raw_rows`): **10 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **10**.
- **`phuclong_tea_launch_hourly.csv` (Phúc Long Coffee & Tea):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **400**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **328** | Doanh thu thuần hợp lệ: **315,840,000 VNĐ** | Lợi nhuận gộp: **132,549,000 VNĐ**.
- **`katinat_delivery_app_retention.csv` (Katinat Saigon Kafe):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **380**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **302** | Doanh thu thuần hợp lệ: **266,490,000 VNĐ** | Lợi nhuận gộp: **112,770,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 14

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 14 - Thuyết trình
### Chuẩn đầu ra: CLO1 - CLO5 (Hoàn thiện dự án phân tích tổng hợp cuối môn và thuyết trình trước Ban Giám đốc)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`pnj_final_capstone_raw_2025.csv`** | PNJ (Vàng bạc Đá quý Phú Nhuận) | **750 dòng × 12 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`pnj_collection_store_master.csv`** | PNJ (Danh mục Bộ sưu tập & Biên mục tiêu) | **7 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`doji_gold_gift_portfolio_2025.csv`** | Tập đoàn Vàng bạc Đá quý DOJI | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`baotinminhchau_generational_sales.csv`** | Bảo Tín Minh Châu | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### Quy ước nhận diện định dạng ngày tháng hỗn hợp (BẮT BUỘC)
- Chuỗi có **4 chữ số năm ở đầu** cùng dấu gạch ngang (`YYYY-MM-DD`, ví dụ `2025-03-15`): định dạng chuẩn ISO (`Năm-Tháng-Ngày`).
- Chuỗi dùng **dấu gạch chéo `/`** (`DD/MM/YYYY`, ví dụ `15/03/2025`): định dạng Việt Nam (`Ngày/Tháng/Năm`).
- Chuỗi dùng **dấu gạch ngang `-`** với **4 chữ số năm ở cuối** (`MM-DD-YYYY`, ví dụ `02-08-2025` là ngày **08 tháng 02 năm 2025**): định dạng chuẩn Mỹ (`Tháng-Ngày-Năm`).

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`pnj_final_capstone_raw_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Order_ID` | `PNJ25-7209` | Mã định danh duy nhất của đơn hàng |
| 2 | `Order_Date_Raw` | `03-19-2025` | Ngày đơn hàng dạng thô (hỗn hợp DD/MM/YYYY, YYYY-MM-DD, MM-DD-YYYY) |
| 3 | `Region_Raw` | `Miền Tây` | Khu vực / Tỉnh thành dạng thô (có mã viết tắt) |
| 4 | `Channel_Raw` | `cua hang pnj` | Kênh bán hàng dạng thô (chứa biến thể hoa/thường, viết tắt) |
| 5 | `Collection_SKU_Combo` | `BacSilver-BS03` | Chuỗi gộp Bộ sưu tập - Mã SKU (cần tách cột) |
| 6 | `Customer_Segment` | `Gen Z & Millennial` | Phân khúc khách hàng mục tiêu |
| 7 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 8 | `Unit_Price_Raw` | ` 1.850.000 VNĐ ` | Đơn giá dạng chuỗi có ký tự tiền tệ (cần chuẩn hóa số) |
| 9 | `Discount_VND` | `40000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 10 | `COGS_VND` | `960000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 11 | `Marketing_Cost_VND` | `90000` | Chi phí Marketing phân bổ (VNĐ) |
| 12 | `Order_Status_Raw` | `hoàn thành` | Trạng thái đơn hàng dạng thô (cần chuẩn hóa hoa/thường) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`pnj_collection_store_master.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Master_ID` | `PNJ-COL-01` | Trường thông tin nghiệp vụ chuẩn của PNJ (Danh mục Bộ sưu tập & Biên mục tiêu) |
| 2 | `Collection_SKU_Combo` | `BacSilver-BS03` | Chuỗi gộp Bộ sưu tập - Mã SKU (cần tách cột) |
| 3 | `Collection_Code` | `BacSilver` | Trường thông tin nghiệp vụ chuẩn của PNJ (Danh mục Bộ sưu tập & Biên mục tiêu) |
| 4 | `Collection_Name` | `Trang sức Bạc PNJSilver` | Trường thông tin nghiệp vụ chuẩn của PNJ (Danh mục Bộ sưu tập & Biên mục tiêu) |
| 5 | `Primary_Segment` | `Gen Z & Millennial` | Trường thông tin nghiệp vụ chuẩn của PNJ (Danh mục Bộ sưu tập & Biên mục tiêu) |
| 6 | `Target_Gross_Margin_Pct` | `42.0` | Trường thông tin nghiệp vụ chuẩn của PNJ (Danh mục Bộ sưu tập & Biên mục tiêu) |
| 7 | `Target_Contribution_Margin_Pct` | `24.0` | Trường thông tin nghiệp vụ chuẩn của PNJ (Danh mục Bộ sưu tập & Biên mục tiêu) |
| 8 | `Max_Discount_Rate_Pct` | `8.0` | Trường thông tin nghiệp vụ chuẩn của PNJ (Danh mục Bộ sưu tập & Biên mục tiêu) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`doji_gold_gift_portfolio_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `TPON14-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-01-10` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Đà Nẵng` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `TikTok Shop` | Kênh bán hàng |
| 6 | `Product_Combo` | `DJ-NhanKimCuong-18K` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `ĐẶNG  thị   lan  ` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `59` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `36500000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `1460000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `71540000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `49640000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `3510000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.8` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Quà tặng doanh nghiệp khắc logo` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`baotinminhchau_generational_sales.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `BOTN14-1001` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `25/01/2025` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Website Chính thức` | Kênh bán hàng |
| 6 | `Product_Combo` | `BTMC-TrangSucCuoi-18K` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `  đỗ   ngọc  TUẤN ` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `107` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `3` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `28900000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `86700000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `61560000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `2320000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.5` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Khách hàng thân thiết mua dịp Thần Tài` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`pnj_final_capstone_raw_2025.csv` (PNJ (Vàng bạc Đá quý Phú Nhuận)):**
  - Quy mô thô (`raw_rows`): **750 dòng × 12 cột** | Trùng lặp tuyệt đối (`exact_dups`): **30** | Số dòng duy nhất (`unique_rows`): **720**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **16 dòng** (trước khử trùng: 17 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **613** | Doanh thu thuần hợp lệ: **14,452,730,000 VNĐ** | Lợi nhuận gộp: **5,142,960,000 VNĐ** | Lợi nhuận ròng/đóng góp: **4,287,310,000 VNĐ**.
- **`pnj_collection_store_master.csv` (PNJ (Danh mục Bộ sưu tập & Biên mục tiêu)):**
  - Quy mô thô (`raw_rows`): **7 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **7**.
- **`doji_gold_gift_portfolio_2025.csv` (Tập đoàn Vàng bạc Đá quý DOJI):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **400**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **319** | Doanh thu thuần hợp lệ: **11,245,810,000 VNĐ** | Lợi nhuận gộp: **3,133,200,000 VNĐ**.
- **`baotinminhchau_generational_sales.csv` (Bảo Tín Minh Châu):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **380**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **321** | Doanh thu thuần hợp lệ: **12,547,910,000 VNĐ** | Lợi nhuận gộp: **2,736,510,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

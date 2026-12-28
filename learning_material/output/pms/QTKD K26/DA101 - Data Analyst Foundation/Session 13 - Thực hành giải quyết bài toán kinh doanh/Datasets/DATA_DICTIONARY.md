# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 13

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 13 - Thực hành giải quyết bài toán kinh doanh
### Chuẩn đầu ra: CLO1 - CLO5 (Thực hành giải quyết bài toán kinh doanh End-to-End từ dữ liệu thô đến khuyến nghị)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`cellphones_omnichannel_raw_2025.csv`** | CellphoneS | **624 dòng × 12 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`cellphones_warranty_margin_policy.csv`** | CellphoneS (Chính sách Biên & Bảo hành) | **7 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`hoanghamobile_tradein_program.csv`** | Hoàng Hà Mobile (Thu cũ đổi mới) | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`didongviet_store_location_roi.csv`** | Di Động Việt (ROI Mặt bằng cửa hàng) | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### Quy ước nhận diện định dạng ngày tháng hỗn hợp (BẮT BUỘC)
- Chuỗi có **4 chữ số năm ở đầu** cùng dấu gạch ngang (`YYYY-MM-DD`, ví dụ `2025-03-15`): định dạng chuẩn ISO (`Năm-Tháng-Ngày`).
- Chuỗi dùng **dấu gạch chéo `/`** (`DD/MM/YYYY`, ví dụ `15/03/2025`): định dạng Việt Nam (`Ngày/Tháng/Năm`).
- Chuỗi dùng **dấu gạch ngang `-`** với **4 chữ số năm ở cuối** (`MM-DD-YYYY`, ví dụ `02-08-2025` là ngày **08 tháng 02 năm 2025**): định dạng chuẩn Mỹ (`Tháng-Ngày-Năm`).

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`cellphones_omnichannel_raw_2025.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Order_ID` | `CPS25-6466` | Mã định danh duy nhất của đơn hàng |
| 2 | `Order_Date_Raw` | `2025-03-27` | Ngày đơn hàng dạng thô (hỗn hợp DD/MM/YYYY, YYYY-MM-DD, MM-DD-YYYY) |
| 3 | `Region_Raw` | `HN` | Khu vực / Tỉnh thành dạng thô (có mã viết tắt) |
| 4 | `Channel_Raw` | `Sàn TMĐT` | Kênh bán hàng dạng thô (chứa biến thể hoa/thường, viết tắt) |
| 5 | `Category_SKU_Combo` | `Smartphone-IP16` | Chuỗi gộp Ngành hàng - Mã SKU (cần tách cột) |
| 6 | `Customer_Segment` | `Khách cá nhân` | Phân khúc khách hàng mục tiêu |
| 7 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 8 | `Unit_Price_Raw` | `22,500,000 VND` | Đơn giá dạng chuỗi có ký tự tiền tệ (cần chuẩn hóa số) |
| 9 | `COGS_VND` | `18112000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 10 | `Marketing_Cost_VND` | `1583000` | Chi phí Marketing phân bổ (VNĐ) |
| 11 | `Warranty_Attach` | `Yes` | Trạng thái mua kèm gói bảo hành mở rộng (Yes/No) |
| 12 | `Order_Status_Raw` | `Hoàn thành` | Trạng thái đơn hàng dạng thô (cần chuẩn hóa hoa/thường) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`cellphones_warranty_margin_policy.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Policy_ID` | `CPS-POL-01` | Trường thông tin nghiệp vụ chuẩn của CellphoneS (Chính sách Biên & Bảo hành) |
| 2 | `Category_SKU_Combo` | `Laptop-ASUSVIVO` | Chuỗi gộp Ngành hàng - Mã SKU (cần tách cột) |
| 3 | `Category` | `Laptop` | Ngành hàng kinh doanh |
| 4 | `Target_Gross_Margin_Pct` | `12.5` | Trường thông tin nghiệp vụ chuẩn của CellphoneS (Chính sách Biên & Bảo hành) |
| 5 | `Target_Warranty_Attach_Pct` | `30.0` | Trường thông tin nghiệp vụ chuẩn của CellphoneS (Chính sách Biên & Bảo hành) |
| 6 | `Avg_Warranty_Margin_VND` | `950000` | Trường thông tin nghiệp vụ chuẩn của CellphoneS (Chính sách Biên & Bảo hành) |
| 7 | `Max_Mkt_To_Rev_Pct` | `4.0` | Trường thông tin nghiệp vụ chuẩn của CellphoneS (Chính sách Biên & Bảo hành) |
| 8 | `Policy_Note` | `Chính sách biên lợi nhuận & tỷ lệ mua kèm bảo hành VIP 2025` | Trường thông tin nghiệp vụ chuẩn của CellphoneS (Chính sách Biên & Bảo hành) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`hoanghamobile_tradein_program.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `HONG13-1375` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-03-10` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Hải Phòng` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `web` | Kênh bán hàng |
| 6 | `Product_Combo` | `SM-iPhone16-TradeIn` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | ` Đinh   THU  Hưng ` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `65` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `24990000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `49980000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `42980000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `1860000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.7` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Định giá thu cũ loại 1 không trầy xước` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`didongviet_store_location_roi.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `DING13-1023` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | ` 2025-11-08 ` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q4-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Cần Thơ` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Shopee Mall` | Kênh bán hàng |
| 6 | `Product_Combo` | `DDV-Smartphone-MidRange` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | ` Phạm   ĐỨC  Giang ` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `73` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `11500000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `11500000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `9660000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `480000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.5` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Cửa hàng mặt tiền trục đường chính` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`cellphones_omnichannel_raw_2025.csv` (CellphoneS):**
  - Quy mô thô (`raw_rows`): **624 dòng × 12 cột** | Trùng lặp tuyệt đối (`exact_dups`): **24** | Số dòng duy nhất (`unique_rows`): **600**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **12 dòng** (trước khử trùng: 12 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **516** | Doanh thu thuần hợp lệ: **12,143,280,000 VNĐ** | Lợi nhuận gộp: **2,209,614,000 VNĐ** | Lợi nhuận ròng/đóng góp: **1,554,086,000 VNĐ**.
- **`cellphones_warranty_margin_policy.csv` (CellphoneS (Chính sách Biên & Bảo hành)):**
  - Quy mô thô (`raw_rows`): **7 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **7**.
- **`hoanghamobile_tradein_program.csv` (Hoàng Hà Mobile (Thu cũ đổi mới)):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **384**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **6 dòng** (trước khử trùng: 8 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **301** | Doanh thu thuần hợp lệ: **11,381,180,000 VNĐ** | Lợi nhuận gộp: **1,450,310,000 VNĐ**.
- **`didongviet_store_location_roi.csv` (Di Động Việt (ROI Mặt bằng cửa hàng)):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **364**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **6 dòng** (trước khử trùng: 8 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **279** | Doanh thu thuần hợp lệ: **8,344,830,000 VNĐ** | Lợi nhuận gộp: **1,140,190,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

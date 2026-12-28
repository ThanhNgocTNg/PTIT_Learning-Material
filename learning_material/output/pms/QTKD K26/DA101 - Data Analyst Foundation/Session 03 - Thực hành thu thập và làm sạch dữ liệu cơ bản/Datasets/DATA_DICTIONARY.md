# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 03

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản
### Chuẩn đầu ra: CLO2 (Thực hành quy trình thu thập, kiểm toán và làm sạch dữ liệu đa kênh cơ bản)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`coolmate_multichannel_orders_dirty.csv`** | Coolmate | **520 dòng × 12 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`coolmate_province_channel_dict.csv`** | Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) | **16 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`canifa_omnichannel_dirty_sales.csv`** | Canifa | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`yody_loyalty_members_dirty.csv`** | Yody (Hội viên & Đơn hàng thành viên) | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`coolmate_multichannel_orders_dirty.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Order_ID` | `CMQ1-2046` | Mã định danh duy nhất của đơn hàng |
| 2 | `Order_Date` | `2025-03-15` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Customer_ID` | `KH3322` | Mã khách hàng |
| 4 | `Customer_Name` | `Vũ Quốc Tùng` | Họ và tên khách hàng |
| 5 | `Province` | `HCM` | Tỉnh / Thành phố |
| 6 | `Sales_Channel` | `Shopee Mall` | Kênh bán hàng |
| 7 | `Product_Line` | `Áo thun thể thao` | Dòng sản phẩm |
| 8 | `Quantity` | `3` | Số lượng sản phẩm trong đơn hàng |
| 9 | `Unit_Price_VND` | `199000` | Đơn giá niêm yết (VNĐ) |
| 10 | `Shipping_Fee_VND` | `32000` | Phí giao hàng / cước vận chuyển (VNĐ) |
| 11 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 12 | `Return_Reason` | `` | Lý do hoàn trả / hủy đơn |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`coolmate_province_channel_dict.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Dict_Code` | `PRV-01` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) |
| 2 | `Field_Type` | `Province` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) |
| 3 | `Raw_Value` | `HCM` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) |
| 4 | `Standard_Value` | `TP.HCM` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) |
| 5 | `Region_Group` | `Miền Nam` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) |
| 6 | `Standard_Shipping_Fee_VND` | `20000` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) |
| 7 | `Active_Flag` | `Yes` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) |
| 8 | `Mapping_Note` | `Mã viết tắt cần chuẩn hóa về TP.HCM` | Trường thông tin nghiệp vụ chuẩn của Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`canifa_omnichannel_dirty_sales.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `CANI03-1246` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `2025-06-06` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q2-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Hà Nội` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Shopee Mall` | Kênh bán hàng |
| 6 | `Product_Combo` | `Dòng Phổ thông Bán chạy` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `Vũ Phương Huyền` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `176` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `3` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `350000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `1050000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `672000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `50000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.8` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Khách hài lòng tốc độ phục vụ` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`yody_loyalty_members_dirty.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Member_Order_ID` | `YODY03-1268` | Mã đơn hàng thành viên tích điểm |
| 2 | `Member_ID` | `MEM-15229` | Mã thẻ hội viên khách hàng |
| 3 | `Order_Date` | `2025-07-24` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 4 | `Quarter` | `Q3-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 5 | `Province` | `Đà Nẵng` | Tỉnh / Thành phố |
| 6 | `Member_Tier` | `Hạng Bạc` | Hạng thành viên thân thiết |
| 7 | `Sales_Channel` | `Website Yody.vn` | Kênh bán hàng |
| 8 | `Product_Line` | `Áo Khoác Gió 3C Plus` | Dòng sản phẩm |
| 9 | `Customer_Name` | `Phan Anh Tuấn` | Họ và tên khách hàng |
| 10 | `Points_Earned` | `149` | Điểm tích lũy hội viên phát sinh |
| 11 | `Quantity` | `3` | Số lượng sản phẩm trong đơn hàng |
| 12 | `Unit_Price_VND` | `499000` | Đơn giá niêm yết (VNĐ) |
| 13 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 14 | `Net_Revenue_VND` | `1497000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 15 | `COGS_VND` | `748000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 16 | `Order_Status` | `Đã hủy` | Trạng thái xử lý đơn hàng |
| 17 | `Loyalty_Note` | `Tích điểm thành viên thành công` | Ghi chú chương trình khách hàng thân thiết |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`coolmate_multichannel_orders_dirty.csv` (Coolmate):**
  - Quy mô thô (`raw_rows`): **520 dòng × 12 cột** | Trùng lặp tuyệt đối (`exact_dups`): **20** | Số dòng duy nhất (`unique_rows`): **500**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **6 dòng** (trước khử trùng: 8 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **376** | Doanh thu thuần hợp lệ: **207,472,000 VNĐ**.
  - Kiểm toán sau khử trùng (500 dòng): **8 ô rỗng**, **2 dòng Quantity >= 100**, **5 dòng phí ship âm**, **6 dòng mâu thuẫn trạng thái (`Hoàn thành` nhưng có `Return_Reason`)**.
- **`coolmate_province_channel_dict.csv` (Coolmate (Từ điển chuẩn hóa Tỉnh & Kênh)):**
  - Quy mô thô (`raw_rows`): **16 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **16**.
- **`canifa_omnichannel_dirty_sales.csv` (Canifa):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **384**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **6 dòng** (trước khử trùng: 8 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **311** | Doanh thu thuần hợp lệ: **294,350,000 VNĐ** | Lợi nhuận gộp: **124,241,000 VNĐ**.
- **`yody_loyalty_members_dirty.csv` (Yody (Hội viên & Đơn hàng thành viên)):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **364**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **5 dòng** (trước khử trùng: 6 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **293** | Doanh thu thuần hợp lệ: **279,760,400 VNĐ** | Lợi nhuận gộp: **142,053,400 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

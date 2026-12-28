# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 05

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 05 - Thực hành thu thập và làm sạch dữ liệu
### Chuẩn đầu ra: CLO2 (Tổng hợp kỹ năng làm sạch dữ liệu nâng cao đa định dạng và đối soát chất lượng dữ liệu)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`bitis_hunter_q1_dirty_export.csv`** | Biti's Hunter | **540 dòng × 9 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`bitis_hunter_channel_sla_ref.csv`** | Biti's Hunter (Chuẩn SLA & Kênh bán hàng) | **7 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`shopee_fashion_reconciliation_raw.csv`** | Shopee Việt Nam (Thời trang) | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`tiki_express_shipment_raw.csv`** | TikiNow Logistics (Vận đơn giao vận) | **380 dòng × 15 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### Quy ước nhận diện định dạng ngày tháng hỗn hợp (BẮT BUỘC)
- Chuỗi có **4 chữ số năm ở đầu** cùng dấu gạch ngang (`YYYY-MM-DD`, ví dụ `2025-03-15`): định dạng chuẩn ISO (`Năm-Tháng-Ngày`).
- Chuỗi dùng **dấu gạch chéo `/`** (`DD/MM/YYYY`, ví dụ `15/03/2025`): định dạng Việt Nam (`Ngày/Tháng/Năm`).
- Chuỗi dùng **dấu gạch ngang `-`** với **4 chữ số năm ở cuối** (`MM-DD-YYYY`, ví dụ `02-08-2025` là ngày **08 tháng 02 năm 2025**): định dạng chuẩn Mỹ (`Tháng-Ngày-Năm`).

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`bitis_hunter_q1_dirty_export.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Order_ID` | `BHQ1-4087` | Mã định danh duy nhất của đơn hàng |
| 2 | `Order_Date_Raw` | `21/01/2025` | Ngày đơn hàng dạng thô (hỗn hợp DD/MM/YYYY, YYYY-MM-DD, MM-DD-YYYY) |
| 3 | `Channel_Raw` | `Website` | Kênh bán hàng dạng thô (chứa biến thể hoa/thường, viết tắt) |
| 4 | `Customer_Full_Info` | `LÝ  thu   huyền   \| HP` | Chuỗi gộp Họ tên | Mã tỉnh (cần tách theo dấu |) |
| 5 | `SKU_Spec_Combo` | `HSW25-Street-Trang-43` | Chuỗi gộp thông số SKU (cần tách cột) |
| 6 | `Quantity` | `3` | Số lượng sản phẩm trong đơn hàng |
| 7 | `Unit_Price_Raw` | ` 999.000 VNĐ ` | Đơn giá dạng chuỗi có ký tự tiền tệ (cần chuẩn hóa số) |
| 8 | `Promo_Discount_Raw` | `50.000 đ` | Giá trị giảm giá khuyến mãi dạng thô |
| 9 | `Order_Status_Raw` | `hoàn thành` | Trạng thái đơn hàng dạng thô (cần chuẩn hóa hoa/thường) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`bitis_hunter_channel_sla_ref.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Channel_Code` | `CH-01` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Chuẩn SLA & Kênh bán hàng) |
| 2 | `Raw_Channel_Alias` | `Website` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Chuẩn SLA & Kênh bán hàng) |
| 3 | `Standard_Channel` | `Website Biti's` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Chuẩn SLA & Kênh bán hàng) |
| 4 | `Order_Confirm_SLA_Hours` | `4` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Chuẩn SLA & Kênh bán hàng) |
| 5 | `Delivery_SLA_Days` | `3` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Chuẩn SLA & Kênh bán hàng) |
| 6 | `Max_Cancel_Rate_Pct` | `5.0` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Chuẩn SLA & Kênh bán hàng) |
| 7 | `Platform_Fee_Pct` | `1.5` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Chuẩn SLA & Kênh bán hàng) |
| 8 | `SLA_Note` | `Kênh D2C chính thức` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Chuẩn SLA & Kênh bán hàng) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`shopee_fashion_reconciliation_raw.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Record_ID` | `SHOP05-1308` | Mã định danh duy nhất của bản ghi dữ liệu |
| 2 | `Order_Date` | `08-08-2025` | Ngày phát sinh đơn hàng (chuẩn YYYY-MM-DD) |
| 3 | `Quarter` | `Q3-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Region` | `Hải Phòng` | Khu vực / Miền địa lý |
| 5 | `Sales_Channel` | `Cửa hàng Flagship` | Kênh bán hàng |
| 6 | `Product_Combo` | `SP04-PhuKienCombo-TieuChuan` | Tên nhóm sản phẩm / Combo |
| 7 | `Customer_Name` | `  đinh   khánh  CHÂU ` | Họ và tên khách hàng |
| 8 | `Traffic_Visits` | `61` | Lượt truy cập trang sản phẩm / cửa hàng |
| 9 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `190.000 đ` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `0` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `190000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `91000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `8000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Customer_Rating_5` | `4.8` | Điểm đánh giá khách hàng (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Customer_Note` | `Phản hồi giao chậm giờ cao điểm` | Ghi chú nghiệp vụ / phản hồi khách hàng |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`tiki_express_shipment_raw.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Waybill_ID` | `TKWB05-1051` | Mã vận đơn giao vận TikiNow |
| 2 | `Pickup_Date_Raw` | `03/12/2025` | Ngày lấy hàng dạng thô (hỗn hợp 3 định dạng ngày) |
| 3 | `Delivery_Date_Raw` | `2025-12-03` | Ngày giao hàng dạng thô (hỗn hợp 3 định dạng ngày) |
| 4 | `Quarter` | `Q4-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 5 | `Origin_Hub` | `Kho Tiki Liên Chiểu - DN` | Kho trung chuyển xuất phát |
| 6 | `Destination_Province` | `Hà Nội` | Tỉnh / Thành phố nhận hàng |
| 7 | `Service_Tier` | `TikiNOW 2H` | Gói dịch vụ giao vận (TikiNOW 2H / TikiPRO / Tiêu chuẩn) |
| 8 | `Recipient_Name_Raw` | `  Trần   Thanh  TÙNG ` | Họ tên người nhận dạng thô (cần TRIM + PROPER) |
| 9 | `Parcel_Qty` | `4` | Số kiện hàng trong vận đơn |
| 10 | `Package_Weight_Kg` | `6.28` | Khối lượng kiện hàng (kg) |
| 11 | `SLA_Target_Hours` | `2` | Cam kết thời gian giao hàng SLA (giờ) |
| 12 | `Actual_Delivery_Hours` | `2.2` | Thời gian giao hàng thực tế (giờ) |
| 13 | `Shipping_Fee_VND` | `135000` | Phí giao hàng / cước vận chuyển (VNĐ) |
| 14 | `Delivery_Status` | `Giao thành công` | Trạng thái giao vận vận đơn |
| 15 | `Delivery_Note` | `Đối soát cước vận chuyển cuối ngày` | Ghi chú giao nhận vận đơn |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`bitis_hunter_q1_dirty_export.csv` (Biti's Hunter):**
  - Quy mô thô (`raw_rows`): **540 dòng × 9 cột** | Trùng lặp tuyệt đối (`exact_dups`): **20** | Số dòng duy nhất (`unique_rows`): **520**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **12 dòng** (trước khử trùng: 12 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **421** | Doanh thu thuần hợp lệ: **790,277,000 VNĐ**.
- **`bitis_hunter_channel_sla_ref.csv` (Biti's Hunter (Chuẩn SLA & Kênh bán hàng)):**
  - Quy mô thô (`raw_rows`): **7 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **7**.
- **`shopee_fashion_reconciliation_raw.csv` (Shopee Việt Nam (Thời trang)):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **384**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **6 dòng** (trước khử trùng: 8 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **305** | Doanh thu thuần hợp lệ: **278,270,000 VNĐ** | Lợi nhuận gộp: **118,057,000 VNĐ**.
- **`tiki_express_shipment_raw.csv` (TikiNow Logistics (Vận đơn giao vận)):**
  - Quy mô thô (`raw_rows`): **380 dòng × 15 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **364**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **5 dòng** (trước khử trùng: 6 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số vận đơn `Giao thành công` hợp lệ: **278 vận đơn** | Tổng cước vận chuyển (`Shipping_Fee_VND`): **17,068,000 VNĐ** | Tỷ lệ giao đúng SLA: **52.52%**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

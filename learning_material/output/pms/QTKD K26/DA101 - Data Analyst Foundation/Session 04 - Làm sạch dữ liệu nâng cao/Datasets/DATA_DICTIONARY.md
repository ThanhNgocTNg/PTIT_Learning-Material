# Từ điển Dữ liệu & Đặc tả Đối soát (DATA DICTIONARY) — Session 04

## Học phần: DA101 - Data Analyst Foundation
### Buổi học: Session 04 - Làm sạch dữ liệu nâng cao
### Chuẩn đầu ra: CLO2 (Sử dụng hàm xử lý chuỗi, ngày tháng và chuyển đổi kiểu dữ liệu để làm sạch dữ liệu nâng cao)

---

### 1. Danh mục bộ dữ liệu trong thư mục `Datasets/`

<div class="overflow-x-auto">

| Tên tệp dữ liệu | Doanh nghiệp bối cảnh | Quy mô | Đối tượng bài tập sử dụng |
| :--- | :--- | :---: | :--- |
| **`bitis_hunter_raw_transactions.csv`** | Biti's Hunter | **420 dòng × 8 cột** | Bài thực hành tại lớp (`BTTH`) & Nhóm BTVN `BT1` (`M1..M5`) |
| **`bitis_hunter_sku_catalog.csv`** | Biti's Hunter (Danh mục SKU chuẩn) | **4 dòng × 8 cột** | Bảng tham chiếu chuẩn (`Master / Reference`) cho `BTTH` & `BT1` |
| **`juno_warehouse_dispatch_raw.csv`** | Juno (Xuất kho vận hành) | **400 dòng × 17 cột** | Nhóm bài tập về nhà `BT2` (`M1_BT2` đến `M5_BT2`) |
| **`routine_campaign_invoices_raw.csv`** | Routine (Hóa đơn chiến dịch) | **380 dòng × 17 cột** | Nhóm bài tập về nhà `BT3` (`M1_BT3` đến `M5_BT3`) |

</div>

---

### Quy ước nhận diện định dạng ngày tháng hỗn hợp (BẮT BUỘC)
- Chuỗi có **4 chữ số năm ở đầu** cùng dấu gạch ngang (`YYYY-MM-DD`, ví dụ `2025-03-15`): định dạng chuẩn ISO (`Năm-Tháng-Ngày`).
- Chuỗi dùng **dấu gạch chéo `/`** (`DD/MM/YYYY`, ví dụ `15/03/2025`): định dạng Việt Nam (`Ngày/Tháng/Năm`).
- Chuỗi dùng **dấu gạch ngang `-`** với **4 chữ số năm ở cuối** (`MM-DD-YYYY`, ví dụ `02-08-2025` là ngày **08 tháng 02 năm 2025**): định dạng chuẩn Mỹ (`Tháng-Ngày-Năm`).

---

### 2. Đặc tả cấu trúc trường dữ liệu chính (`bitis_hunter_raw_transactions.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Transaction_ID` | `BH25-3001` | Mã giao dịch bán hàng |
| 2 | `Order_Date_Raw` | `02-08-2025` | Ngày đơn hàng dạng thô (hỗn hợp DD/MM/YYYY, YYYY-MM-DD, MM-DD-YYYY) |
| 3 | `Product_Code_Combo` | `HSM0061-Xanh-41` | Chuỗi gộp Mã mẫu - Màu - Kích cỡ (cần tách cột) |
| 4 | `Customer_Name_Raw` | `  DƯƠNG THANH   NAM ` | Họ tên khách hàng dạng thô (dư khoảng trắng, sai viết hoa) |
| 5 | `Store_Region` | `Miền Nam` | Vùng miền của cửa hàng |
| 6 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 7 | `Unit_Price_Raw` | ` 1.350.000 VNĐ ` | Đơn giá dạng chuỗi có ký tự tiền tệ (cần chuẩn hóa số) |
| 8 | `Discount_Raw` | `0 VND` | Chiết khấu dạng chuỗi thô (cần làm sạch số) |

</div>

---

### 3. Đặc tả cấu trúc bảng tham chiếu chuẩn (`bitis_hunter_sku_catalog.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Catalog_ID` | `SKU-01` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Danh mục SKU chuẩn) |
| 2 | `Model_Code` | `HSM0055` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Danh mục SKU chuẩn) |
| 3 | `Product_Name` | `Hunter Core Lite` | Tên sản phẩm cụ thể |
| 4 | `Target_Segment` | `Nam/Unisex` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Danh mục SKU chuẩn) |
| 5 | `List_Price_VND` | `999000` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Danh mục SKU chuẩn) |
| 6 | `Standard_COGS_VND` | `520000` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Danh mục SKU chuẩn) |
| 7 | `Target_Gross_Margin_Pct` | `47.9` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Danh mục SKU chuẩn) |
| 8 | `Catalog_Note` | `Mã chuẩn dùng đối soát sau tách Product_Code_Combo` | Trường thông tin nghiệp vụ chuẩn của Biti's Hunter (Danh mục SKU chuẩn) |

</div>

---

### 4. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT2 (`juno_warehouse_dispatch_raw.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Dispatch_ID` | `JUNO04-1273` | Mã phiếu xuất kho |
| 2 | `Dispatch_Date_Raw` | `02-21-2025` | Ngày xuất kho dạng thô (hỗn hợp 3 định dạng ngày) |
| 3 | `Quarter` | `Q1-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Warehouse_Hub` | `Kho Miền Bắc - HN` | Kho tổng xuất hàng |
| 5 | `Destination_Channel` | `TikTok Shop` | Kênh phân phối tiếp nhận hàng xuất kho |
| 6 | `SKU_Spec_Combo` | `JN02-GiayBupBe-Kem-36` | Chuỗi gộp thông số SKU (cần tách cột) |
| 7 | `Recipient_Name_Raw` | `  Võ   Thị  TRANG ` | Họ tên người nhận dạng thô (cần TRIM + PROPER) |
| 8 | `Cartons_Count` | `2` | Số thùng hàng xuất kho |
| 9 | `Quantity` | `2` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `395000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `30000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `760000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `371000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Logistics_Cost_VND` | `22000` | Chi phí vận chuyển xuất kho (VNĐ) |
| 15 | `Dispatch_SLA_Score` | `4.4` | Điểm tuân thủ SLA xuất kho (thang 5) |
| 16 | `Order_Status` | `Hoàn trả` | Trạng thái xử lý đơn hàng |
| 17 | `Dispatch_Note` | `Giao hàng liên tỉnh qua đối tác` | Ghi chú vận hành xuất kho |

</div>

---

### 5. Đặc tả cấu trúc bộ dữ liệu BTVN nhóm BT3 (`routine_campaign_invoices_raw.csv`)

<div class="overflow-x-auto">

| STT | Tên trường (Column) | Giá trị mẫu | Mô tả ý nghĩa nghiệp vụ |
| :---: | :--- | :--- | :--- |
| 1 | `Invoice_ID` | `ROUT04-1061` | Mã hóa đơn chiến dịch |
| 2 | `Invoice_Date_Raw` | `2025-08-18` | Ngày xuất hóa đơn dạng thô (hỗn hợp 3 định dạng ngày) |
| 3 | `Quarter` | `Q3-2025` | Quý tài chính năm 2025 (Q1-2025..Q4-2025) |
| 4 | `Store_Region` | `TP.HCM` | Vùng miền của cửa hàng |
| 5 | `Campaign_Name` | `Tri ân Hội viên Routine` | Tên chiến dịch khuyến mãi |
| 6 | `SKU_Combo` | `RT02-QuanTaySlim-Den-31` | Chuỗi gộp mã SKU chiến dịch |
| 7 | `Customer_Name_Raw` | ` hồ   THU  Hùng ` | Họ tên khách hàng dạng thô (dư khoảng trắng, sai viết hoa) |
| 8 | `Promo_Code` | `MEMBER50K` | Mã khuyến mãi áp dụng |
| 9 | `Quantity` | `1` | Số lượng sản phẩm trong đơn hàng |
| 10 | `Unit_Price_VND` | `599000` | Đơn giá niêm yết (VNĐ) |
| 11 | `Discount_VND` | `50000` | Giá trị chiết khấu / giảm giá (VNĐ) |
| 12 | `Net_Revenue_VND` | `549000` | Doanh thu thuần sau chiết khấu (VNĐ) |
| 13 | `COGS_VND` | `288000` | Tổng giá vốn hàng bán của dòng bản ghi (VNĐ) |
| 14 | `Marketing_Cost_VND` | `74000` | Chi phí Marketing phân bổ (VNĐ) |
| 15 | `Invoice_Rating_5` | `4.0` | Điểm hài lòng giao dịch (thang 5) |
| 16 | `Order_Status` | `Hoàn thành` | Trạng thái xử lý đơn hàng |
| 17 | `Invoice_Note` | `Khách mua combo công sở` | Ghi chú đối soát hóa đơn |

</div>

---

### 6. Bộ chỉ số đối soát dữ liệu chuẩn (Control Totals — Tự động kiểm định 100%)

- **`bitis_hunter_raw_transactions.csv` (Biti's Hunter):**
  - Quy mô thô (`raw_rows`): **420 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **420**.
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **420** | Doanh thu thuần hợp lệ: **683,347,000 VNĐ**.
  - Tổng sản lượng: **570 đôi** | Tổng chiết khấu: **20,500,000 VNĐ**.
- **`bitis_hunter_sku_catalog.csv` (Biti's Hunter (Danh mục SKU chuẩn)):**
  - Quy mô thô (`raw_rows`): **4 dòng × 8 cột** | Trùng lặp tuyệt đối (`exact_dups`): **0** | Số dòng duy nhất (`unique_rows`): **4**.
- **`juno_warehouse_dispatch_raw.csv` (Juno (Xuất kho vận hành)):**
  - Quy mô thô (`raw_rows`): **400 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **384**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **5 dòng** (trước khử trùng: 5 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **300** | Doanh thu thuần hợp lệ: **341,675,000 VNĐ** | Lợi nhuận gộp: **178,282,000 VNĐ**.
- **`routine_campaign_invoices_raw.csv` (Routine (Hóa đơn chiến dịch)):**
  - Quy mô thô (`raw_rows`): **380 dòng × 17 cột** | Trùng lặp tuyệt đối (`exact_dups`): **16** | Số dòng duy nhất (`unique_rows`): **364**.
  - Bản ghi lỗi số lượng (`Qty <= 0` hoặc rỗng, sau khử trùng): **5 dòng** (trước khử trùng: 5 dòng; mọi dòng `Qty <= 0` đều có doanh thu = `0`).
  - Số đơn/bản ghi hoàn thành hợp lệ (`valid_completed_orders`): **285** | Doanh thu thuần hợp lệ: **250,360,500 VNĐ** | Lợi nhuận gộp: **126,603,500 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập. Tất cả các tệp CSV được mã hóa chuẩn UTF-8-SIG (BOM) và đồng bộ 100% với bảng đối soát `da101_control_totals.json`.*

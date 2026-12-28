# TỪ ĐIỂN DỮ LIỆU & ĐẶC TẢ EDA (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 04: Thực hành xây dựng EDA & Statistical Analysis Agent
### Doanh nghiệp nghiên cứu: Chuỗi Trà & Cà phê Phúc Long (Phúc Long Coffee & Tea) & Highlands Coffee

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`phuclong_pos_orders.csv`** | 460 dòng | CSV (UTF-8) | Dữ liệu giao dịch POS chi tiết theo giờ, kênh mua, định dạng điểm bán, số lượng ly và chiết khấu. |
| **`phuclong_customer_ratings.csv`** | 460 dòng | CSV (UTF-8) | Dữ liệu đánh giá mức độ hài lòng khách hàng (`Customer_Rating`), thời gian chờ pha chế (`Prep_Wait_Minutes`) và nhãn phản hồi nối 1-1 theo `Order_Code`. |
| **`phuclong_menu_items.csv`** | 35 dòng | CSV (UTF-8) | Danh mục món thực đơn Phúc Long, giá vốn chuẩn (`Base_Cost`), giá bán niêm yết (`Selling_Price`) và biên lợi nhuận (`Margin_Pct`). |
| **`highlands_store_daily_metrics.csv`** | 155 dòng | CSV (UTF-8) | Dữ liệu hiệu suất bán hàng hàng ngày tại 5 chi nhánh Highlands Coffee khảo sát chéo. |
| **`highlands_product_mix.csv`** | 30 dòng | CSV (UTF-8) | Danh mục cấu trúc sản phẩm và tỷ suất lợi nhuận tham chiếu chuỗi Highlands Coffee. |

---

### 2. Cấu trúc các trường thông tin trọng tâm (Schema)

#### 2.1. Tệp `phuclong_pos_orders.csv` (460 dòng × 12 cột)
- `Order_Code` (String - PK): Mã đơn hàng duy nhất (`PL_ORD_10001` đến `PL_ORD_10460`).
- `Store_Code` (String): Mã cửa hàng Phúc Long (`PL_STR_01` đến `PL_STR_15`).
- `Store_Format` (String): Định dạng cửa hàng (`Flagship_Mall`, `Street_Front`, `Kiosk_Express`).
- `Order_Channel` (String): Kênh đặt hàng (`Dine_In`, `Take_Away`, `GrabFood`, `ShopeeFood`).
- `Order_Date` (Date): Ngày phát sinh giao dịch (`YYYY-MM-DD`).
- `Hour_Of_Day` (Integer): Khung giờ phát sinh đơn hàng trong ngày (`8` đến `21`).
- `SKU` (String - FK): Mã món đồ uống/bánh ngọt (tham chiếu `phuclong_menu_items.csv`).
- `Quantity` (Integer): Số lượng sản phẩm/ly trong đơn hàng.
- `Unit_Price` (Integer): Đơn giá bán niêm yết (VNĐ).
- `Discount_Amount` (Integer): Số tiền giảm giá khuyến mãi trực tiếp trên đơn (VNĐ).
- `Net_Amount` (Integer): Doanh thu thuần thực thu sau chiết khấu (`Quantity * Unit_Price - Discount_Amount`, VNĐ).
- `Payment_Type` (String): Phương thức thanh toán (`Cash`, `Momo`, `Card`, `VNPay`).

#### 2.2. Tệp `phuclong_customer_ratings.csv` (460 dòng × 6 cột)
- `Rating_ID` (String - PK): Mã phiếu đánh giá dịch vụ (`PL_RAT_10001` đến `PL_RAT_10460`).
- `Order_Code` (String - FK): Mã đơn hàng tương ứng (kết nối 1-1 với `phuclong_pos_orders.csv`).
- `Customer_Rating` (Float): Điểm hài lòng của khách hàng sau trải nghiệm (thang điểm từ `1.0` đến `5.0`, bước `0.5`).
- `Prep_Wait_Minutes` (Integer): Thời gian chờ hoàn tất pha chế và bàn giao đơn hàng (phút).
- `Feedback_Tag` (String): Nhãn phân loại phản hồi thực tế của khách hàng.
- `Survey_Source` (String): Kênh thu thập đánh giá (`QR_Receipt_Survey`, `PhucLong_Member_App`, `GrabFood_App_Review`, `ShopeeFood_App_Review`).

#### 2.3. Tệp `phuclong_menu_items.csv` (35 dòng × 6 cột)
- `SKU` (String - PK), `Item_Name` (String), `Category` (String), `Base_Cost` (Integer - VNĐ), `Selling_Price` (Integer - VNĐ), `Margin_Pct` (Float - %).

---

### 3. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `phuclong_pos_orders.csv` (460 đơn):**
  - Tổng doanh thu thuần (`SUM(Net_Amount)`): **31,823,000 VNĐ**
  - Tổng sản lượng món bán (`SUM(Quantity)`): **683 sản phẩm**
  - Tỷ lệ đơn giao hàng qua ứng dụng (`GrabFood` / `ShopeeFood`): **47.4%**
  - Món Best-seller đóng góp doanh thu lớn nhất: Trà Sữa Phúc Long (`SKU_PL_01`) và Trà Đào Cam Sả (`SKU_PL_02`).
- **Tệp `phuclong_customer_ratings.csv` (460 phiếu đánh giá):**
  - Điểm hài lòng trung bình toàn chuỗi (`MEAN(Customer_Rating)`): **4.40 / 5.0 điểm**
  - Thời gian chờ trung bình (`MEAN(Prep_Wait_Minutes)`): **12.47 phút**
  - Tỷ lệ đơn hàng đạt đánh giá tích cực (`Customer_Rating >= 4.0`): **89.3%**

# Từ điển dữ liệu – GS25 Việt Nam (12 cửa hàng thí điểm – giả định)

Ngành: **Bán lẻ – chuỗi cửa hàng tiện lợi/minimart**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `stores` | 12 | 8 | Cửa hàng |
| `suppliers` | 60 | 5 | Nhà cung cấp |
| `products` | 1,500 | 9 | Danh mục hàng hóa (SKU) |
| `promotions` | 92 | 8 | Chương trình khuyến mại |
| `members` | 30,000 | 7 | Khách hàng thành viên |
| `receipts` | 643,437 | 7 | Hóa đơn bán lẻ (POS) |
| `receipt_items` | 1,488,861 | 6 | Chi tiết hàng trong hóa đơn |
| `stock_weekly_top_sku` | 229,970 | 5 | Tồn đầu tuần & số ngày hết hàng của ~130 SKU chủ lực tại từng CH |
| `purchase_orders` | 8,860 | 6 | Đơn đặt hàng NCC (giao về kho trung tâm) |
| `purchase_order_lines` | 143,016 | 5 | Chi tiết PO |
| `inventory_count_monthly` | 4,872 | 5 | Kết quả kiểm kê cuối tháng theo ngành hàng (giá vốn) |
| `waste_log` | 44,581 | 6 | Nhật ký hủy hàng tại cửa hàng |

## `stores`

Cửa hàng

- Khóa chính: `store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `store_id` | chuỗi | Mã CH | 0.0 | CH01 |
| `store_name` | chuỗi | Tên | 0.0 | GS25 Lê Văn Sỹ |
| `district` | chuỗi | Quận/huyện | 0.0 | Quận 3 |
| `store_type` | chuỗi | Loại vị trí | 0.0 | Khu dân cư |
| `open_date` | ngày | Ngày mở | 0.0 | 2019-04-01 |
| `city` | chuỗi | Tỉnh/thành | 0.0 | TP. Hồ Chí Minh |
| `area_m2` | số nguyên | Diện tích | 0.0 | 144 |
| `open_24h` | số nguyên | 1 = mở 24/7 | 0.0 | 0 |

## `suppliers`

Nhà cung cấp

- Khóa chính: `supplier_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `supplier_id` | chuỗi | Mã NCC | 0.0 | NCC001 |
| `supplier_name` | chuỗi | Tên | 0.0 | Công ty TNHH Vfresh Hàng tiêu dùng |
| `main_category` | chuỗi | Ngành hàng | 0.0 | Đồ uống |
| `contract_lead_time_days` | số nguyên | Thời gian giao theo hợp đồng (ngày) | 0.0 | 7 |
| `delivery_frequency` | chuỗi | Tần suất giao | 0.0 | 2 lần/tuần |

## `products`

Danh mục hàng hóa (SKU)

- Khóa chính: `sku`
- Khóa ngoại: `supplier_id` → `suppliers.supplier_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `sku` | chuỗi | Mã hàng | 0.0 | SKU00001 |
| `category` | chuỗi | Ngành hàng | 0.0 | Đồ uống |
| `product_name` | chuỗi | Tên | 0.0 | Đồ Bon Bon Gold 1000g |
| `supplier_id` | chuỗi | NCC | 0.0 | NCC002 |
| `retail_price` | số thực | Giá bán lẻ 2025 | 0.0 | 16000 |
| `unit_cost` | số thực | Giá vốn 2025 | 1.9 | 11900 |
| `shelf_life_days` | số nguyên | Hạn dùng (ngày) | 0.0 | 270 |
| `is_private_label` | số nguyên | 1 = nhãn riêng | 0.0 | 0 |
| `barcode` | chuỗi | Mã vạch | 0.0 | 8930320759843 |

## `promotions`

Chương trình khuyến mại

- Khóa chính: `promo_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `promo_id` | chuỗi | Mã KM | 0.0 | KM0001 |
| `promo_name` | chuỗi | Tên | 0.0 | Combo Mì, cháo & đồ ăn liền T1/2023 |
| `promo_type` | chuỗi | Hình thức | 0.0 | Combo |
| `discount_pct` | số thực | % giảm (Mua 1 tặng 1 = 50%) | 0.0 | 15 |
| `category` | chuỗi | Ngành hàng | 0.0 | Mì, cháo & đồ ăn liền |
| `sku_list` | chuỗi | Danh sách SKU áp dụng, phân tách | | 0.0 | SKU00593/SKU00606/SKU00540/SKU00589/SKU0… |
| `start_date` | ngày | Bắt đầu | 0.0 | 2023-01-08 |
| `end_date` | ngày | Kết thúc | 0.0 | 2023-01-22 |

## `members`

Khách hàng thành viên

- Khóa chính: `member_id`
- Khóa ngoại: `home_store_id` → `stores.store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `member_id` | chuỗi | Mã | 0.0 | TV000001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Nguyễn Hữu Nghĩa |
| `gender` | chuỗi | Giới tính | 0.0 | Nam |
| `phone` | chuỗi | SĐT | 0.0 | 0903103475 |
| `join_date` | ngày | Ngày tham gia | 0.0 | 2023-03-27 |
| `home_store_id` | chuỗi | CH đăng ký | 0.0 | CH08 |
| `tier` | chuỗi | Hạng | 0.0 | Xanh |

## `receipts`

Hóa đơn bán lẻ (POS)

- Khóa chính: `receipt_id`
- Khóa ngoại: `store_id` → `stores.store_id`, `member_id` → `members.member_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `receipt_id` | chuỗi | Mã HĐ | 0.0 | HD00459534 |
| `store_id` | chuỗi | CH | 0.0 | CH10 |
| `receipt_datetime` | ngày giờ | Thời điểm | 0.0 | 2025-03-31 20:50:37 |
| `member_id` | chuỗi | Thành viên | 82.6 | TV004851 |
| `payment_method` | chuỗi | Thanh toán | 0.0 | Thẻ |
| `total_amount` | số thực | Tổng tiền sau KM | 0.0 | 17600 |
| `discount_amount` | số thực | Tiền giảm do KM | 0.0 | 0 |

## `receipt_items`

Chi tiết hàng trong hóa đơn

- Khóa chính: `receipt_id, sku`
- Khóa ngoại: `receipt_id` → `receipts.receipt_id`, `sku` → `products.sku`, `promo_id` → `promotions.promo_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `receipt_id` | chuỗi | HĐ | 0.0 | HD00000001 |
| `sku` | chuỗi | Mã hàng | 0.0 | SKU00573 |
| `quantity` | số nguyên | SL | 0.0 | 1 |
| `unit_price` | số thực | Giá niêm yết tại thời điểm bán | 0.0 | 25700 |
| `promo_id` | chuỗi | KM áp dụng | 93.0 |  |
| `line_amount` | số thực | Thành tiền sau KM | 0.0 | 25700 |

## `stock_weekly_top_sku`

Tồn đầu tuần & số ngày hết hàng của ~130 SKU chủ lực tại từng CH

- Khóa chính: `week_start, store_id, sku`
- Khóa ngoại: `sku` → `products.sku`, `store_id` → `stores.store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `week_start` | ngày | Thứ Hai | 0.0 | 2023-01-02 |
| `store_id` | chuỗi | CH | 0.0 | CH01 |
| `sku` | chuỗi | Mã hàng | 0.0 | SKU00035 |
| `opening_on_hand` | số nguyên | Tồn đầu tuần | 0.0 | 8 |
| `stockout_days` | số nguyên | Số ngày trong tuần hết hàng trên kệ | 0.0 | 1 |

## `purchase_orders`

Đơn đặt hàng NCC (giao về kho trung tâm)

- Khóa chính: `po_id`
- Khóa ngoại: `supplier_id` → `suppliers.supplier_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `po_id` | chuỗi | Mã PO | 0.0 | PO000001 |
| `supplier_id` | chuỗi | NCC | 0.0 | NCC001 |
| `order_date` | ngày | Ngày đặt | 0.0 | 2023-01-01 |
| `expected_date` | ngày | Ngày giao dự kiến | 0.0 | 2023-01-08 |
| `received_date` | ngày | Ngày nhận thực tế | 0.4 | 2023-01-08 |
| `status` | chuỗi | Trạng thái | 0.0 | Đã nhận |

## `purchase_order_lines`

Chi tiết PO

- Khóa chính: `po_id, sku`
- Khóa ngoại: `po_id` → `purchase_orders.po_id`, `sku` → `products.sku`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `po_id` | chuỗi | PO | 0.0 | PO000001 |
| `sku` | chuỗi | Mã hàng | 0.0 | SKU00016 |
| `qty_ordered` | số nguyên | SL đặt | 0.0 | 6 |
| `qty_received` | số nguyên | SL nhận | 0.0 | 6 |
| `unit_cost` | số thực | Giá nhập | 0.0 | 16100 |

## `inventory_count_monthly`

Kết quả kiểm kê cuối tháng theo ngành hàng (giá vốn)

- Khóa chính: `store_id, month, category`
- Khóa ngoại: `store_id` → `stores.store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `store_id` | chuỗi | CH | 0.0 | CH01 |
| `month` | chuỗi | Tháng | 0.0 | 2023-01 |
| `category` | chuỗi | Ngành hàng | 0.0 | Bia & đồ uống có cồn |
| `book_inventory_value_vnd` | số thực | Tồn sổ sách | 0.0 | 76271000 |
| `counted_inventory_value_vnd` | số thực | Tồn thực tế kiểm đếm | 0.9 | 75803000 |

## `waste_log`

Nhật ký hủy hàng tại cửa hàng

- Khóa chính: `—`
- Khóa ngoại: `sku` → `products.sku`, `store_id` → `stores.store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `store_id` | chuỗi | CH | 0.0 | CH01 |
| `sku` | chuỗi | Mã hàng | 0.0 | SKU00636 |
| `quantity` | số nguyên | SL hủy | 0.0 | 6 |
| `reason` | chuỗi | Lý do | 0.0 | Hư hỏng/dập |
| `cost_value_vnd` | số thực | Giá trị (giá vốn) | 0.0 | 229800 |

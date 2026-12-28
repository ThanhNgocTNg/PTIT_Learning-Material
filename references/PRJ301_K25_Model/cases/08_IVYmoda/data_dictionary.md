# Từ điển dữ liệu – IVY moda (10 cửa hàng thí điểm – giả định)

Ngành: **Thời trang – thương hiệu nữ bán đa kênh**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `locations` | 14 | 5 | Điểm bán: cửa hàng và kênh online |
| `collections` | 11 | 6 | Bộ sưu tập |
| `styles` | 505 | 7 | Mẫu thiết kế |
| `skus` | 6,206 | 5 | SKU = mẫu × màu × size, kèm số lượng sản xuất ban đầu |
| `customers` | 140,000 | 9 | Khách hàng thành viên |
| `orders` | 219,352 | 10 | Đơn hàng mọi kênh (customer_id trống = khách vãng lai tại cửa hàng) |
| `order_lines` | 325,552 | 7 | Chi tiết đơn |
| `returns` | 24,695 | 7 | Đổi/trả hàng |
| `inventory_monthly` | 72,474 | 3 | Tồn kho cuối tháng theo SKU (toàn hệ thống) |
| `store_traffic_daily` | 10,741 | 3 | Số khách vào cửa hàng (cảm biến đếm người) |
| `livestream_sessions` | 427 | 8 | Phiên livestream bán hàng trên TikTok Shop |

## `locations`

Điểm bán: cửa hàng và kênh online

- Khóa chính: `location_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `location_id` | chuỗi | Mã điểm bán | 0.0 | CH01 |
| `location_name` | chuỗi | Tên | 0.0 | IVY moda Nguyễn Trãi |
| `channel_type` | chuỗi | Loại kênh | 0.0 | Cửa hàng |
| `city` | chuỗi | Tỉnh/thành | 0.0 | TP. Hồ Chí Minh |
| `open_date` | ngày | Ngày mở | 0.0 | 2018-04-01 |

## `collections`

Bộ sưu tập

- Khóa chính: `collection_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `collection_id` | chuỗi | Mã BST | 0.0 | BST22TD |
| `collection_name` | chuỗi | Tên | 0.0 | Thu Đông 2022 |
| `launch_date` | ngày | Ngày ra mắt | 0.0 | 2022-09-01 |
| `season` | chuỗi | Mùa | 0.0 | Thu Đông |
| `full_price_weeks` | số nguyên | Số tuần bán nguyên giá theo kế hoạch | 0.0 | 10 |
| `planned_sell_through_pct` | số thực | % bán hết kế hoạch | 0.0 | 75 |

## `styles`

Mẫu thiết kế

- Khóa chính: `style_id`
- Khóa ngoại: `collection_id` → `collections.collection_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `style_id` | chuỗi | Mã mẫu | 0.0 | MS0001 |
| `style_name` | chuỗi | Tên mẫu | 0.0 | Quần jean Dáng suông Vy |
| `collection_id` | chuỗi | BST | 0.0 | BST22TD |
| `category` | chuỗi | Loại sản phẩm | 0.0 | Quần jean |
| `list_price` | số thực | Giá niêm yết | 0.0 | 569000 |
| `unit_cost` | số thực | Giá vốn sản xuất | 0.0 | 235000 |
| `gender` | chuỗi | Giới tính | 0.0 | Nữ |

## `skus`

SKU = mẫu × màu × size, kèm số lượng sản xuất ban đầu

- Khóa chính: `sku`
- Khóa ngoại: `style_id` → `styles.style_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `sku` | chuỗi | Mã SKU | 0.0 | MS0001-04-S |
| `style_id` | chuỗi | Mẫu | 0.0 | MS0001 |
| `color` | chuỗi | Màu | 0.0 | Xám |
| `size` | chuỗi | Size | 0.0 | S |
| `initial_buy_qty` | số nguyên | SL sản xuất ban đầu (không tái sản xuất) | 0.0 | 12 |

## `customers`

Khách hàng thành viên

- Khóa chính: `customer_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `customer_id` | chuỗi | Mã KH | 0.0 | KH000001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Phan Tường Hiền |
| `gender` | chuỗi | Giới tính | 0.0 | Nữ |
| `birth_date` | ngày | Ngày sinh | 15.0 | 1996-03-07 |
| `phone` | chuỗi | SĐT | 0.0 | 0375442081 |
| `email` | chuỗi | Email | 24.9 | hien.pt8402@yahoo.com |
| `province` | chuỗi | Tỉnh/thành | 0.0 | Bà Rịa - Vũng Tàu |
| `signup_date` | ngày | Ngày đăng ký | 0.0 | 2023-05-23 |
| `member_tier` | chuỗi | Hạng thành viên | 0.0 | Thành viên |

## `orders`

Đơn hàng mọi kênh (customer_id trống = khách vãng lai tại cửa hàng)

- Khóa chính: `order_id`
- Khóa ngoại: `customer_id` → `customers.customer_id`, `location_id` → `locations.location_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `order_id` | chuỗi | Mã đơn | 0.0 | DH0120169 |
| `customer_id` | chuỗi | KH | 31.4 | KH073598 |
| `location_id` | chuỗi | Điểm bán | 0.0 | TTS |
| `order_datetime` | ngày giờ | Thời điểm | 0.0 | 2024-11-03 18:28:25 |
| `payment_method` | chuỗi | Thanh toán | 0.0 | COD |
| `gross_amount` | số thực | Tổng giá niêm yết | 0.0 | 1518000 |
| `discount_amount` | số thực | Giảm giá/markdown | 0.0 | 380000 |
| `shipping_fee` | số thực | Phí ship khách trả | 0.0 | 0 |
| `net_amount` | số thực | Khách trả | 0.0 | 1138000 |
| `order_status` | chuỗi | Trạng thái | 0.0 | Hoàn thành |

## `order_lines`

Chi tiết đơn

- Khóa chính: `order_id, sku`
- Khóa ngoại: `order_id` → `orders.order_id`, `sku` → `skus.sku`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `order_id` | chuỗi | Đơn | 0.0 | DH0000001 |
| `sku` | chuỗi | SKU | 0.0 | MS0080-05-L |
| `quantity` | số nguyên | SL | 0.0 | 1 |
| `list_price` | số thực | Giá niêm yết | 0.0 | 1099000 |
| `markdown_pct` | số thực | % giảm giá | 0.0 | 0 |
| `unit_price` | số thực | Giá bán thực tế | 0.0 | 1099000 |
| `line_amount` | số thực | Thành tiền | 0.0 | 1099000 |

## `returns`

Đổi/trả hàng

- Khóa chính: `return_id`
- Khóa ngoại: `order_id` → `orders.order_id`, `sku` → `skus.sku`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `return_id` | chuỗi | Mã | 0.0 | TH000001 |
| `order_id` | chuỗi | Đơn | 0.0 | DH0000005 |
| `sku` | chuỗi | SKU | 0.0 | MS0062-01-XL |
| `return_date` | ngày | Ngày | 0.0 | 2023-01-11 |
| `reason` | chuỗi | Lý do | 0.0 | Chất liệu không như mô tả |
| `refund_amount` | số thực | Giá trị | 0.0 | 349000 |
| `resolution` | chuỗi | Cách xử lý | 0.0 | Đổi size |

## `inventory_monthly`

Tồn kho cuối tháng theo SKU (toàn hệ thống)

- Khóa chính: `month, sku`
- Khóa ngoại: `sku` → `skus.sku`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `month` | chuỗi | Tháng | 0.0 | 2023-01 |
| `sku` | chuỗi | SKU | 0.0 | MS0001-04-S |
| `on_hand_qty` | số nguyên | SL tồn | 0.0 | 5 |

## `store_traffic_daily`

Số khách vào cửa hàng (cảm biến đếm người)

- Khóa chính: `date, location_id`
- Khóa ngoại: `location_id` → `locations.location_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `location_id` | chuỗi | Cửa hàng | 0.0 | CH01 |
| `footfall` | số nguyên | Lượt khách vào | 1.0 | 91 |

## `livestream_sessions`

Phiên livestream bán hàng trên TikTok Shop

- Khóa chính: `session_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `session_id` | chuỗi | Mã phiên | 0.0 | LS0001 |
| `date` | ngày | Ngày | 0.0 | 2023-03-18 |
| `host` | chuỗi | Người dẫn | 0.0 | Nhân viên IVY moda |
| `duration_min` | số nguyên | Thời lượng (phút) | 0.0 | 201 |
| `peak_viewers` | số nguyên | Người xem cao nhất | 0.0 | 1233 |
| `orders_attributed` | số nguyên | Đơn ghi nhận từ phiên | 0.0 | 8 |
| `gmv_attributed_vnd` | số thực | GMV ghi nhận | 0.0 | 4140000 |
| `host_fee_vnd` | số thực | Chi phí host (cố định + hoa hồng) | 0.0 | 331000 |

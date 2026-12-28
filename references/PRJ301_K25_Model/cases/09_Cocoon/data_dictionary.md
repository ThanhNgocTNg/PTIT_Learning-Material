# Từ điển dữ liệu – Cocoon Việt Nam (danh mục thí điểm – giả định)

Ngành: **Mỹ phẩm – thương hiệu D2C (website, sàn TMĐT, flagship, đại lý)**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `products` | 46 | 7 | Danh mục sản phẩm |
| `production_batches` | 818 | 6 | Lô sản xuất |
| `customers` | 207,418 | 11 | Khách hàng (dữ liệu giả lập) |
| `orders` | 273,041 | 11 | Đơn hàng bán lẻ (B2C) |
| `order_items` | 523,344 | 6 | Chi tiết đơn |
| `kol_campaigns` | 358 | 9 | Chiến dịch hợp tác KOL/KOC |
| `ad_spend_daily` | 4,384 | 6 | Chi phí quảng cáo theo ngày |
| `reviews` | 81,244 | 7 | Đánh giá sản phẩm |
| `returns` | 9,441 | 6 | Trả hàng |
| `cs_tickets` | 24,500 | 9 | Yêu cầu chăm sóc khách hàng |
| `inventory_writeoffs` | 57 | 4 | Hủy hàng tồn kho |
| `distributors` | 40 | 5 | Đại lý/nhà phân phối (kênh B2B) |
| `b2b_invoices` | 1,971 | 6 | Hóa đơn bán cho đại lý & tình trạng thanh toán |

## `products`

Danh mục sản phẩm

- Khóa chính: `sku`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `sku` | chuỗi | Mã SP | 0.0 | ML001 |
| `product_line` | chuỗi | Dòng sản phẩm | 0.0 | Làm sạch |
| `product_name` | chuỗi | Tên | 0.0 | Sữa rửa mặt bí đao 150ml |
| `retail_price` | số thực | Giá bán lẻ 2025 | 0.0 | 170000 |
| `unit_cost` | số thực | Giá vốn | 0.0 | 46000 |
| `usage_days_estimate` | số nguyên | Số ngày dùng hết (ước tính R&D) | 0.0 | 46 |
| `launch_date` | ngày | Ngày ra mắt | 0.0 | 2022-09-27 |

## `production_batches`

Lô sản xuất

- Khóa chính: `batch_id`
- Khóa ngoại: `sku` → `products.sku`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `batch_id` | chuỗi | Mã lô | 0.0 | LO00001 |
| `sku` | chuỗi | SP | 0.0 | ML001 |
| `mfg_date` | ngày | Ngày sản xuất | 0.0 | 2022-11-08 |
| `expiry_date` | ngày | Hạn dùng | 0.0 | 2024-11-07 |
| `qty_produced` | số nguyên | SL sản xuất | 0.0 | 31100 |
| `formula_version` | chuỗi | Phiên bản công thức | 0.0 | v1 |

## `customers`

Khách hàng (dữ liệu giả lập)

- Khóa chính: `customer_id`
- Khóa ngoại: `kol_campaign_id` → `kol_campaigns.campaign_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `customer_id` | chuỗi | Mã KH | 0.0 | KH000001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Nguyễn Trung Khang |
| `gender` | chuỗi | Giới tính | 0.0 | Nam |
| `birth_year` | số nguyên | Năm sinh | 0.0 | 2005 |
| `phone` | chuỗi | SĐT | 0.0 | +84946757081 |
| `email` | chuỗi | Email | 20.0 | khang.nt5021@icloud.com |
| `province` | chuỗi | Tỉnh/thành | 0.0 | Khánh Hòa |
| `skin_type` | chuỗi | Loại da (từ quiz trên web) | 34.9 | Da hỗn hợp |
| `signup_date` | ngày | Ngày tạo tài khoản | 0.0 | 2021-04-27 |
| `acquisition_source` | chuỗi | Nguồn khách | 0.0 | Quảng cáo TikTok |
| `kol_campaign_id` | chuỗi | Chiến dịch KOL đem về (nếu có) | 83.2 |  |

## `orders`

Đơn hàng bán lẻ (B2C)

- Khóa chính: `order_id`
- Khóa ngoại: `customer_id` → `customers.customer_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `order_id` | chuỗi | Mã đơn | 0.0 | DH0246617 |
| `customer_id` | chuỗi | KH | 0.0 | KH005582 |
| `channel` | chuỗi | Kênh | 0.0 | Lazada |
| `order_datetime` | ngày giờ | Thời điểm | 0.0 | 2025-10-27 13:51:23 |
| `discount_code` | chuỗi | Mã giảm giá | 70.0 | COCOON016 |
| `subtotal` | số thực | Tiền hàng theo giá niêm yết | 0.0 | 541000 |
| `discount_amount` | số thực | Giảm giá | 0.0 | 0 |
| `shipping_fee` | số thực | Phí ship | 0.0 | 0 |
| `net_amount` | số thực | Khách trả | 0.0 | 541000 |
| `platform_fee_pct` | số thực | % phí sàn | 0.0 | 13.0 |
| `order_status` | chuỗi | Trạng thái | 0.0 | Hoàn thành |

## `order_items`

Chi tiết đơn

- Khóa chính: `order_id, sku`
- Khóa ngoại: `order_id` → `orders.order_id`, `sku` → `products.sku`, `batch_id` → `production_batches.batch_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `order_id` | chuỗi | Đơn | 0.0 | DH0000001 |
| `sku` | chuỗi | SP | 0.0 | ML015 |
| `quantity` | số nguyên | SL | 0.0 | 1 |
| `unit_price` | số thực | Giá niêm yết lúc bán | 0.0 | 151000 |
| `line_amount` | số thực | Thành tiền sau giảm | 0.0 | 135900 |
| `batch_id` | chuỗi | Lô xuất kho | 0.0 | LO00251 |

## `kol_campaigns`

Chiến dịch hợp tác KOL/KOC

- Khóa chính: `campaign_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `campaign_id` | chuỗi | Mã | 0.0 | KOL001 |
| `kol_name` | chuỗi | Tên kênh | 0.0 | Skin Review 1 |
| `kol_tier` | chuỗi | Hạng KOL | 0.0 | Mega (>1 triệu follower) |
| `platform` | chuỗi | Nền tảng | 0.0 | TikTok |
| `followers` | số nguyên | Lượt theo dõi | 0.0 | 3994129 |
| `start_date` | ngày | Bắt đầu | 0.0 | 2023-09-17 |
| `end_date` | ngày | Kết thúc | 0.0 | 2023-10-01 |
| `fee_vnd` | số thực | Chi phí booking | 0.0 | 188300000 |
| `discount_code` | chuỗi | Mã giảm giá riêng của KOL | 0.0 | COCOON001 |

## `ad_spend_daily`

Chi phí quảng cáo theo ngày

- Khóa chính: `date, channel`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `channel` | chuỗi | Kênh | 0.0 | Facebook Ads |
| `spend_vnd` | số thực | Chi phí | 0.0 | 5264000 |
| `impressions` | số nguyên | Hiển thị | 0.0 | 87892 |
| `clicks` | số nguyên | Nhấp | 0.0 | 2004 |
| `platform_reported_orders` | số nguyên | Số đơn nền tảng QC tự báo cáo | 0.0 | 42 |

## `reviews`

Đánh giá sản phẩm

- Khóa chính: `review_id`
- Khóa ngoại: `order_id` → `orders.order_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `review_id` | chuỗi | Mã | 0.0 | DG000001 |
| `order_id` | chuỗi | Đơn | 0.0 | DH0000001 |
| `sku` | chuỗi | SP | 0.0 | ML010 |
| `channel` | chuỗi | Kênh | 0.0 | Shopee |
| `rating` | số nguyên | 1–5 sao | 0.0 | 5 |
| `review_text` | chuỗi | Nội dung | 0.0 | Da mịn hơn sau 2 tuần |
| `review_date` | ngày | Ngày | 0.0 | 2023-01-17 |

## `returns`

Trả hàng

- Khóa chính: `return_id`
- Khóa ngoại: `order_id` → `orders.order_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `return_id` | chuỗi | Mã | 0.0 | TH000001 |
| `order_id` | chuỗi | Đơn | 0.0 | DH0000003 |
| `sku` | chuỗi | SP | 0.0 | ML023 |
| `return_date` | ngày | Ngày | 0.0 | 2023-01-09 |
| `reason` | chuỗi | Lý do | 0.0 | Hàng lỗi/vỡ |
| `refund_amount` | số thực | Hoàn tiền | 0.0 | 227000 |

## `cs_tickets`

Yêu cầu chăm sóc khách hàng

- Khóa chính: `ticket_id`
- Khóa ngoại: `order_id` → `orders.order_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `ticket_id` | chuỗi | Mã | 0.0 | CS021308 |
| `customer_id` | chuỗi | KH | 0.0 | KH155975 |
| `order_id` | chuỗi | Đơn liên quan | 0.0 | DH0000286 |
| `created_datetime` | ngày giờ | Thời điểm | 0.0 | 2023-01-02 07:44:50 |
| `channel` | chuỗi | Kênh | 0.0 | Chat Facebook/Zalo |
| `category` | chuỗi | Chủ đề | 0.0 | Tình trạng giao hàng |
| `first_response_min` | số nguyên | Thời gian phản hồi đầu (phút) | 0.0 | 9 |
| `resolution_hours` | số thực | Thời gian xử lý (giờ) | 0.0 | 1.7 |
| `csat_1_5` | số thực | Điểm hài lòng 1–5 (nếu khách chấm) | 64.7 | 3 |

## `inventory_writeoffs`

Hủy hàng tồn kho

- Khóa chính: `—`
- Khóa ngoại: `batch_id` → `production_batches.batch_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `batch_id` | chuỗi | Lô | 0.0 | LO00013 |
| `writeoff_date` | ngày | Ngày hủy | 0.0 | 2025-03-26 |
| `quantity` | số nguyên | SL | 0.0 | 311 |
| `reason` | chuỗi | Lý do | 0.0 | Hư hỏng khi vận chuyển |

## `distributors`

Đại lý/nhà phân phối (kênh B2B)

- Khóa chính: `distributor_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `distributor_id` | chuỗi | Mã | 0.0 | DL001 |
| `distributor_name` | chuỗi | Tên | 0.0 | NPP Minh Châu 1 |
| `province` | chuỗi | Tỉnh/thành | 0.0 | TP. Hồ Chí Minh |
| `credit_term_days` | số nguyên | Số ngày công nợ | 0.0 | 30 |
| `credit_limit_vnd` | số thực | Hạn mức công nợ | 0.0 | 500000000 |

## `b2b_invoices`

Hóa đơn bán cho đại lý & tình trạng thanh toán

- Khóa chính: `invoice_id`
- Khóa ngoại: `distributor_id` → `distributors.distributor_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `invoice_id` | chuỗi | Số HĐ | 0.0 | HDB00001 |
| `distributor_id` | chuỗi | Đại lý | 0.0 | DL033 |
| `invoice_date` | ngày | Ngày HĐ | 0.0 | 2023-01-01 |
| `due_date` | ngày | Hạn thanh toán | 0.0 | 2023-02-15 |
| `amount_vnd` | số thực | Giá trị | 0.0 | 51348000 |
| `paid_date` | ngày | Ngày thanh toán (trống = chưa trả) | 7.6 | 2023-02-21 |

# Từ điển dữ liệu – Shopee Việt Nam (mảng bán lẻ trực tiếp – giả định)

Ngành: **Thương mại điện tử (bán lẻ đa ngành hàng trực tuyến)**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `customers` | 183,172 | 10 | Hồ sơ khách hàng đăng ký tài khoản trên website/app |
| `products` | 2,400 | 10 | Danh mục sản phẩm đang/đã kinh doanh |
| `suppliers` | 60 | 7 | Nhà cung cấp hàng hóa |
| `orders` | 302,084 | 12 | Đơn hàng (mỗi dòng 1 đơn) |
| `order_items` | 526,209 | 6 | Chi tiết dòng hàng trong đơn |
| `shipments` | 290,339 | 10 | Vận đơn giao hàng (đơn bị hủy trước khi giao không có vận đơn) |
| `returns` | 19,231 | 8 | Yêu cầu trả hàng/hoàn tiền |
| `reviews` | 74,724 | 7 | Đánh giá sản phẩm sau khi nhận hàng |
| `vouchers` | 29 | 8 | Danh mục mã giảm giá/chiến dịch khuyến mại |
| `web_traffic_daily` | 3,288 | 7 | Lưu lượng truy cập & phễu chuyển đổi theo ngày, theo nền tảng (Google Analytics) |
| `marketing_spend_daily` | 4,384 | 5 | Chi phí quảng cáo theo ngày theo kênh |

## `customers`

Hồ sơ khách hàng đăng ký tài khoản trên website/app

- Khóa chính: `customer_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `customer_id` | chuỗi | Mã khách hàng | 0.0 | KH000001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Huỳnh Nhật Cường |
| `gender` | chuỗi | Giới tính | 0.0 | Nam |
| `birth_date` | ngày | Ngày sinh (khách tự khai) | 0.0 | 1997-05-16 |
| `phone` | chuỗi | Số điện thoại | 0.0 | 0835908803 |
| `email` | chuỗi | Email | 13.8 | cuong.hn8138@yahoo.com |
| `province` | chuỗi | Tỉnh/thành phố (khách tự nhập) | 2.5 | Thừa Thiên Huế |
| `region` | chuỗi | Miền | 0.0 | Miền Trung |
| `signup_date` | ngày | Ngày đăng ký tài khoản | 0.0 | 2022-04-01 |
| `acquisition_channel` | chuỗi | Kênh thu hút khách (UTM ghi nhận lúc đăng ký) | 0.0 | Facebook Ads |

## `products`

Danh mục sản phẩm đang/đã kinh doanh

- Khóa chính: `product_id`
- Khóa ngoại: `supplier_id` → `suppliers.supplier_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `product_id` | chuỗi | Mã sản phẩm | 0.0 | SP00001 |
| `product_name` | chuỗi | Tên sản phẩm | 0.0 | Bàn phím cơ UrbanX V15 |
| `category` | chuỗi | Ngành hàng | 0.0 | Điện tử & Phụ kiện |
| `subcategory` | chuỗi | Nhóm hàng | 0.0 | Bàn phím cơ |
| `brand` | chuỗi | Thương hiệu | 0.0 | UrbanX |
| `supplier_id` | chuỗi | Nhà cung cấp | 0.0 | NCC033 |
| `list_price` | số thực | Giá niêm yết hiện tại (VNĐ) | 0.0 | 1002900 |
| `unit_cost` | số thực | Giá vốn hiện tại (VNĐ) | 2.5 | 755900 |
| `launch_date` | ngày | Ngày lên kệ | 0.0 | 2023-04-10 |
| `is_active` | số nguyên | 1 = đang bán, 0 = ngừng bán | 0.0 | 1 |

## `suppliers`

Nhà cung cấp hàng hóa

- Khóa chính: `supplier_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `supplier_id` | chuỗi | Mã NCC | 0.0 | NCC001 |
| `supplier_name` | chuỗi | Tên NCC | 0.0 | Công ty TNHH Sonix Việt Nam |
| `main_category` | chuỗi | Ngành hàng chính | 0.0 | Điện tử & Phụ kiện |
| `province` | chuỗi | Tỉnh/thành | 0.0 | Hà Nội |
| `supplier_type` | chuỗi | Loại NCC | 0.0 | Nhà sản xuất |
| `contract_start` | ngày | Ngày bắt đầu hợp tác | 0.0 | 2021-05-28 |
| `payment_terms_days` | số nguyên | Số ngày công nợ | 0.0 | 30 |

## `orders`

Đơn hàng (mỗi dòng 1 đơn)

- Khóa chính: `order_id`
- Khóa ngoại: `customer_id` → `customers.customer_id`, `voucher_code` → `vouchers.voucher_code`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `order_id` | chuỗi | Mã đơn | 0.0 | DH0167150 |
| `customer_id` | chuỗi | Mã khách | 0.0 | KH074438 |
| `order_datetime` | ngày giờ | Thời điểm đặt đơn | 0.0 | 2024-12-06 02:39:53 |
| `platform` | chuỗi | Nền tảng đặt hàng | 0.0 | App Android |
| `payment_method` | chuỗi | Phương thức thanh toán | 0.0 | COD |
| `voucher_code` | chuỗi | Mã giảm giá áp dụng | 72.3 | SALE090924 |
| `subtotal` | số thực | Tổng tiền hàng (VNĐ) | 0.0 | 449400 |
| `discount_amount` | số thực | Giảm giá từ voucher (VNĐ) | 0.0 | 0 |
| `shipping_fee` | số thực | Phí vận chuyển khách trả (VNĐ) | 0.0 | 0 |
| `total_amount` | số thực | Khách phải trả = subtotal − discount + shipping_fee | 0.3 | 449400 |
| `order_status` | chuỗi | Trạng thái cuối cùng của đơn | 0.0 | Hoàn thành |
| `shipping_province` | chuỗi | Tỉnh/thành giao hàng | 0.0 | TP. Hồ Chí Minh |

## `order_items`

Chi tiết dòng hàng trong đơn

- Khóa chính: `order_id, line_no`
- Khóa ngoại: `order_id` → `orders.order_id`, `product_id` → `products.product_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `order_id` | chuỗi | Mã đơn | 0.0 | DH0000001 |
| `line_no` | số nguyên | Số thứ tự dòng | 0.0 | 1 |
| `product_id` | chuỗi | Mã SP | 0.0 | SP00243 |
| `quantity` | số nguyên | Số lượng | 0.0 | 1 |
| `unit_price` | số thực | Đơn giá bán thực tế tại thời điểm mua | 0.0 | 98600 |
| `line_total` | số thực | Thành tiền dòng | 0.0 | 98600 |

## `shipments`

Vận đơn giao hàng (đơn bị hủy trước khi giao không có vận đơn)

- Khóa chính: `shipment_id`
- Khóa ngoại: `order_id` → `orders.order_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `shipment_id` | chuỗi | Mã vận đơn | 0.0 | VD0000001 |
| `order_id` | chuỗi | Mã đơn | 0.0 | DH0000001 |
| `carrier` | chuỗi | Hãng vận chuyển | 0.0 | GiaoLiền |
| `warehouse` | chuỗi | Kho xuất hàng | 0.0 | Kho Hà Nội |
| `shipped_date` | ngày | Ngày bàn giao cho hãng VC | 0.0 | 2023-01-01 |
| `promised_date` | ngày | Ngày hẹn giao theo SLA | 0.0 | 2023-01-03 |
| `delivered_date` | ngày | Ngày giao thành công | 4.6 | 2023-01-04 |
| `delivery_attempts` | số nguyên | Số lần giao | 0.0 | 1 |
| `delivery_status` | chuỗi | Kết quả giao | 0.0 | Đã giao |
| `shipping_cost` | số thực | Chi phí công ty trả cho hãng VC (VNĐ) | 0.0 | 16300 |

## `returns`

Yêu cầu trả hàng/hoàn tiền

- Khóa chính: `return_id`
- Khóa ngoại: `order_id` → `orders.order_id`, `product_id` → `products.product_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `return_id` | chuỗi | Mã yêu cầu | 0.0 | TH000001 |
| `order_id` | chuỗi | Mã đơn | 0.0 | DH0000001 |
| `product_id` | chuỗi | Mã SP | 0.0 | SP00243 |
| `return_date` | ngày | Ngày yêu cầu | 0.0 | 2023-01-16 |
| `reason` | chuỗi | Lý do khách chọn | 0.0 | Lỗi kỹ thuật/không hoạt động |
| `quantity` | số nguyên | SL trả | 0.0 | 1 |
| `refund_amount` | số thực | Số tiền hoàn | 0.0 | 98600 |
| `return_status` | chuỗi | Kết quả xử lý | 0.0 | Đã hoàn tiền |

## `reviews`

Đánh giá sản phẩm sau khi nhận hàng

- Khóa chính: `review_id`
- Khóa ngoại: `order_id` → `orders.order_id`, `product_id` → `products.product_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `review_id` | chuỗi | Mã đánh giá | 0.0 | DG000001 |
| `order_id` | chuỗi | Mã đơn | 0.0 | DH0000004 |
| `product_id` | chuỗi | Mã SP | 0.0 | SP02370 |
| `customer_id` | chuỗi | Mã khách | 0.0 | KH054240 |
| `rating` | số nguyên | Số sao 1–5 | 0.0 | 4 |
| `review_text` | chuỗi | Nội dung đánh giá (có thể trống) | 0.0 | Giao hàng nhanh |
| `review_date` | ngày | Ngày đánh giá | 0.0 | 2023-01-07 |

## `vouchers`

Danh mục mã giảm giá/chiến dịch khuyến mại

- Khóa chính: `voucher_code`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `voucher_code` | chuỗi | Mã voucher | 0.0 | CHAOBAN30K |
| `campaign_name` | chuỗi | Tên chiến dịch | 0.0 | Chào thành viên mới |
| `discount_type` | chuỗi | Loại giảm | 0.0 | Số tiền |
| `discount_value` | số thực | Giá trị giảm (VNĐ hoặc %) | 0.0 | 30000 |
| `min_order_value` | số thực | Giá trị đơn tối thiểu | 0.0 | 150000 |
| `start_date` | ngày | Bắt đầu | 0.0 | 2023-01-01 |
| `end_date` | ngày | Kết thúc | 0.0 | 2025-12-31 |
| `budget_vnd` | số thực | Ngân sách dự kiến | 0.0 | 600000000 |

## `web_traffic_daily`

Lưu lượng truy cập & phễu chuyển đổi theo ngày, theo nền tảng (Google Analytics)

- Khóa chính: `date, platform`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `platform` | chuỗi | Nền tảng | 0.0 | Web |
| `sessions` | số nguyên | Số phiên truy cập | 0.6 | 3350 |
| `product_views` | số nguyên | Lượt xem sản phẩm | 0.0 | 11219 |
| `add_to_cart` | số nguyên | Lượt thêm vào giỏ | 0.0 | 310 |
| `checkout_started` | số nguyên | Lượt bắt đầu thanh toán | 0.0 | 124 |
| `avg_session_seconds` | số nguyên | Thời lượng phiên TB (giây) | 0.0 | 199 |

## `marketing_spend_daily`

Chi phí quảng cáo theo ngày theo kênh

- Khóa chính: `date, channel`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `channel` | chuỗi | Kênh | 0.0 | Facebook Ads |
| `spend_vnd` | số thực | Chi phí (VNĐ) | 0.0 | 4634000 |
| `impressions` | số nguyên | Lượt hiển thị | 0.0 | 2252977 |
| `clicks` | số nguyên | Lượt nhấp | 0.0 | 43647 |

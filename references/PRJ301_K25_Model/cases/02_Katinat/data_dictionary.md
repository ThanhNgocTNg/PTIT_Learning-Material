# Từ điển dữ liệu – KATINAT (cụm cửa hàng thí điểm – giả định)

Ngành: **F&B – chuỗi cà phê, trà**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `stores` | 16 | 10 | Danh sách cửa hàng |
| `menu_items` | 39 | 8 | Thực đơn |
| `employees` | 1,116 | 9 | Nhân viên (gồm cả người đã nghỉ việc) |
| `members` | 44,660 | 8 | Khách hàng thành viên (chương trình tích điểm) |
| `receipts` | 571,616 | 15 | Hóa đơn bán hàng (POS + đơn từ app giao hàng) |
| `receipt_items` | 992,776 | 6 | Chi tiết món trong hóa đơn |
| `shift_staffing` | 45,549 | 7 | Nhân sự theo ca mỗi ngày (hệ thống chấm công) |
| `inventory_weekly` | 17,400 | 6 | Nhập – dùng – hao hủy nguyên liệu theo tuần (giá trị VNĐ) |
| `customer_feedback` | 17,097 | 7 | Đánh giá của khách (Google Maps, app, Zalo, app giao hàng) |

## `stores`

Danh sách cửa hàng

- Khóa chính: `store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `store_id` | chuỗi | Mã cửa hàng | 0.0 | CH01 |
| `store_name` | chuỗi | Tên | 0.0 | KATINAT Nguyễn Huệ |
| `city` | chuỗi | Thành phố | 0.0 | TP. Hồ Chí Minh |
| `district` | chuỗi | Quận/huyện | 0.0 | Quận 1 |
| `store_type` | chuỗi | Loại vị trí | 0.0 | Mặt phố trung tâm |
| `open_date` | ngày | Ngày khai trương | 0.0 | 2019-05-10 |
| `seats` | số nguyên | Số chỗ ngồi | 0.0 | 80 |
| `area_m2` | số nguyên | Diện tích m² | 0.0 | 220 |
| `monthly_rent_mil_vnd` | số thực | Tiền thuê mặt bằng/tháng (triệu VNĐ) | 0.0 | 180 |
| `manager_id` | chuỗi | Cửa hàng trưởng | 0.0 | NV0001 |

## `menu_items`

Thực đơn

- Khóa chính: `item_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `item_id` | chuỗi | Mã món | 0.0 | MN001 |
| `item_name` | chuỗi | Tên món | 0.0 | Cà phê đen đá |
| `category` | chuỗi | Nhóm món | 0.0 | Cà phê |
| `price_dine_in` | số thực | Giá bán tại quán size M (giá 2025, VNĐ) | 0.0 | 29000 |
| `unit_cogs` | số thực | Giá vốn nguyên liệu/đơn vị | 0.0 | 6400 |
| `launch_date` | ngày | Ngày ra mắt | 0.0 | 2019-01-01 |
| `price_delivery_app` | số thực | Giá bán trên app giao hàng | 0.0 | 33000 |
| `discontinued_date` | ngày | Ngày ngừng bán | 94.9 | 2025-06-30 |

## `employees`

Nhân viên (gồm cả người đã nghỉ việc)

- Khóa chính: `employee_id`
- Khóa ngoại: `store_id` → `stores.store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `employee_id` | chuỗi | Mã NV | 0.0 | NV0001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Trần Phương Quyên |
| `gender` | chuỗi | Giới tính | 0.0 | Nữ |
| `store_id` | chuỗi | Cửa hàng | 0.0 | CH01 |
| `position` | chuỗi | Vị trí | 0.0 | Cửa hàng trưởng |
| `hire_date` | ngày | Ngày vào làm | 0.0 | 2019-04-16 |
| `termination_date` | ngày | Ngày nghỉ việc (trống = đang làm) | 47.8 | 2020-01-11 |
| `hourly_wage_vnd` | số thực | Lương giờ | 0.0 | 54000 |
| `employment_type` | chuỗi | Hình thức | 0.0 | Toàn thời gian |

## `members`

Khách hàng thành viên (chương trình tích điểm)

- Khóa chính: `member_id`
- Khóa ngoại: `home_store_id` → `stores.store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `member_id` | chuỗi | Mã thành viên | 0.0 | TV000001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Phan Quốc Dũng |
| `gender` | chuỗi | Giới tính | 0.0 | Nam |
| `phone` | chuỗi | SĐT | 0.0 | 0373503711 |
| `birth_year` | số nguyên | Năm sinh | 19.6 | 1996 |
| `join_date` | ngày | Ngày tham gia | 0.0 | 2025-12-31 |
| `home_store_id` | chuỗi | Cửa hàng đăng ký | 0.0 | CH14 |
| `join_source` | chuỗi | Nguồn đăng ký | 0.0 | App Mộc |

## `receipts`

Hóa đơn bán hàng (POS + đơn từ app giao hàng)

- Khóa chính: `receipt_id`
- Khóa ngoại: `store_id` → `stores.store_id`, `member_id` → `members.member_id`, `cashier_id` → `employees.employee_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `receipt_id` | chuỗi | Mã hóa đơn | 0.0 | HD00243555 |
| `store_id` | chuỗi | Cửa hàng | 0.0 | CH05 |
| `receipt_datetime` | ngày giờ | Thời điểm | 0.0 | 2024-06-10 14:41:39 |
| `channel` | chuỗi | Kênh bán | 0.0 | Tại quán |
| `member_id` | chuỗi | Thành viên (nếu có) | 74.9 | TV012705 |
| `cashier_id` | chuỗi | NV thu ngân | 1.0 | NV0345 |
| `payment_method` | chuỗi | Thanh toán | 0.0 | Thẻ |
| `items_count` | số nguyên | Số dòng món | 0.0 | 1 |
| `gross_amount` | số thực | Tiền hàng trước giảm giá | 0.0 | 50000 |
| `discount_code` | chuỗi | Mã khuyến mại | 81.8 | APP_FREESHIP_COFUND |
| `discount_amount` | số thực | Giảm giá | 0.0 | 0 |
| `net_amount` | số thực | Doanh thu sau giảm giá | 0.0 | 50000 |
| `platform_commission` | số thực | Hoa hồng trả cho app giao hàng | 0.0 | 0 |
| `prep_time_min` | số thực | Thời gian pha chế (phút) | 0.0 | 7.7 |
| `status` | chuỗi | Trạng thái hóa đơn | 0.0 | Hoàn thành |

## `receipt_items`

Chi tiết món trong hóa đơn

- Khóa chính: `receipt_id, item_id, size`
- Khóa ngoại: `receipt_id` → `receipts.receipt_id`, `item_id` → `menu_items.item_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `receipt_id` | chuỗi | Mã hóa đơn | 0.0 | HD00000001 |
| `item_id` | chuỗi | Mã món | 0.0 | MN011 |
| `size` | chuỗi | Size | 0.0 | L |
| `quantity` | số nguyên | Số lượng | 0.0 | 1 |
| `unit_price` | số thực | Đơn giá thực tế | 0.0 | 57000 |
| `line_amount` | số thực | Thành tiền | 0.0 | 57000 |

## `shift_staffing`

Nhân sự theo ca mỗi ngày (hệ thống chấm công)

- Khóa chính: `date, store_id, shift`
- Khóa ngoại: `store_id` → `stores.store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `store_id` | chuỗi | Cửa hàng | 0.0 | CH01 |
| `shift` | chuỗi | Ca | 0.0 | Ca sáng (6h-12h) |
| `staff_scheduled` | số nguyên | Số NV xếp lịch | 0.0 | 7 |
| `staff_present` | số nguyên | Số NV có mặt | 1.0 | 7 |
| `shift_hours` | số thực | Số giờ ca | 0.0 | 6.0 |
| `labor_hours` | số thực | Tổng giờ công | 0.0 | 42.0 |

## `inventory_weekly`

Nhập – dùng – hao hủy nguyên liệu theo tuần (giá trị VNĐ)

- Khóa chính: `week_start, store_id, ingredient_group`
- Khóa ngoại: `store_id` → `stores.store_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `week_start` | ngày | Thứ Hai đầu tuần | 0.0 | 2023-01-02 |
| `store_id` | chuỗi | Cửa hàng | 0.0 | CH01 |
| `ingredient_group` | chuỗi | Nhóm nguyên liệu | 0.0 | Sữa tươi & kem |
| `purchased_value_vnd` | số thực | Giá trị nhập | 0.0 | 3570000 |
| `used_value_vnd` | số thực | Giá trị sử dụng (theo định mức) | 0.0 | 3310000 |
| `waste_value_vnd` | số thực | Giá trị hủy/hao hụt | 0.0 | 260000 |

## `customer_feedback`

Đánh giá của khách (Google Maps, app, Zalo, app giao hàng)

- Khóa chính: `feedback_id`
- Khóa ngoại: `receipt_id` → `receipts.receipt_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `feedback_id` | chuỗi | Mã | 0.0 | PH011796 |
| `receipt_id` | chuỗi | Hóa đơn liên quan | 0.0 | HD00000017 |
| `store_id` | chuỗi | Cửa hàng | 0.0 | CH03 |
| `feedback_date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `source` | chuỗi | Nguồn | 0.0 | Google Maps |
| `rating` | số nguyên | 1–5 sao | 0.0 | 4 |
| `comment` | chuỗi | Nội dung | 0.0 | Sẽ quay lại. Đóng gói cẩn thận |

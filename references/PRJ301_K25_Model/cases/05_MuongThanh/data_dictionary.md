# Từ điển dữ liệu – Mường Thanh Hospitality (5 cơ sở thí điểm – giả định)

Ngành: **Khách sạn & khu nghỉ dưỡng**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `hotels` | 5 | 6 | Danh sách khách sạn/resort |
| `room_types` | 20 | 6 | Hạng phòng của từng khách sạn |
| `guests` | 229,752 | 8 | Hồ sơ khách lưu trú (dữ liệu giả lập) |
| `bookings` | 281,026 | 18 | Đặt phòng (gồm cả đặt bị hủy, no-show) |
| `room_inventory_daily` | 21,920 | 4 | Quỹ phòng theo ngày theo hạng phòng |
| `ancillary_charges` | 534,150 | 5 | Doanh thu dịch vụ ngoài phòng (F&B, spa, tour...) |
| `guest_reviews` | 68,113 | 10 | Đánh giá của khách (thang 10) |
| `competitor_rates_daily` | 5,480 | 4 | Giá & công suất bình quân của nhóm KS đối thủ cùng khu vực (mua từ dịch vụ rate-shopping) |

## `hotels`

Danh sách khách sạn/resort

- Khóa chính: `hotel_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `hotel_id` | chuỗi | Mã KS | 0.0 | H01 |
| `hotel_name` | chuỗi | Tên | 0.0 | Mường Thanh Đà Nẵng |
| `province` | chuỗi | Tỉnh/thành | 0.0 | Đà Nẵng |
| `star_rating` | số nguyên | Hạng sao | 0.0 | 4 |
| `open_date` | ngày | Ngày hoạt động | 0.0 | 2016-06-01 |
| `total_rooms` | số nguyên | Tổng số phòng | 0.0 | 220 |

## `room_types`

Hạng phòng của từng khách sạn

- Khóa chính: `room_type_id`
- Khóa ngoại: `hotel_id` → `hotels.hotel_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `room_type_id` | chuỗi | Mã hạng phòng | 0.0 | H01-1 |
| `hotel_id` | chuỗi | KS | 0.0 | H01 |
| `room_type` | chuỗi | Tên hạng phòng | 0.0 | Superior |
| `room_count` | số nguyên | Số phòng | 0.0 | 88 |
| `rack_rate_vnd` | số thực | Giá công bố 2025/đêm | 0.0 | 1400000 |
| `max_occupancy` | số nguyên | Số khách tối đa | 0.0 | 2 |

## `guests`

Hồ sơ khách lưu trú (dữ liệu giả lập)

- Khóa chính: `guest_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `guest_id` | chuỗi | Mã khách | 0.0 | KH000001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Nguyễn Thanh Lâm |
| `gender` | chuỗi | Giới tính | 0.0 | Nam |
| `nationality` | chuỗi | Quốc tịch | 0.0 | Việt Nam |
| `birth_year` | số nguyên | Năm sinh | 0.0 | 1997 |
| `email` | chuỗi | Email | 20.0 | dat.lv2102@outlook.com |
| `phone` | chuỗi | SĐT | 13.5 | 0709304400 |
| `loyalty_member` | chuỗi | Thành viên chương trình khách thân thiết | 0.0 | Không |

## `bookings`

Đặt phòng (gồm cả đặt bị hủy, no-show)

- Khóa chính: `booking_id`
- Khóa ngoại: `guest_id` → `guests.guest_id`, `hotel_id` → `hotels.hotel_id`, `room_type_id` → `room_types.room_type_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `booking_id` | chuỗi | Mã đặt phòng | 0.0 | BK0037152 |
| `guest_id` | chuỗi | Khách | 0.0 | KH066038 |
| `hotel_id` | chuỗi | KS | 0.0 | H05 |
| `room_type_id` | chuỗi | Hạng phòng | 0.0 | H05-1 |
| `channel` | chuỗi | Kênh đặt | 0.0 | Agoda |
| `market_segment` | chuỗi | Phân khúc | 0.0 | Khách lẻ OTA |
| `booking_datetime` | ngày giờ | Thời điểm đặt | 0.0 | 2023-05-08 09:42:16 |
| `checkin_date` | ngày | Ngày nhận phòng | 0.0 | 2023-05-15 |
| `checkout_date` | ngày | Ngày trả phòng | 0.0 | 2023-05-18 |
| `nights` | số nguyên | Số đêm | 0.0 | 3 |
| `adults` | số nguyên | Người lớn | 0.0 | 2 |
| `children` | số nguyên | Trẻ em | 0.0 | 0 |
| `rate_plan` | chuỗi | Gói giá | 0.0 | Linh hoạt – hủy miễn phí |
| `adr_vnd` | số thực | Giá phòng bình quân/đêm (trước hoa hồng) | 0.0 | 762000 |
| `room_revenue_vnd` | số thực | Doanh thu phòng ghi nhận | 0.0 | 2286000 |
| `commission_pct` | số thực | % hoa hồng trả cho kênh | 0.0 | 17 |
| `booking_status` | chuỗi | Trạng thái | 0.0 | Đã trả phòng |
| `cancellation_datetime` | ngày giờ | Thời điểm hủy | 83.4 | 2024-09-27 21:35:47 |

## `room_inventory_daily`

Quỹ phòng theo ngày theo hạng phòng

- Khóa chính: `date, room_type_id`
- Khóa ngoại: `room_type_id` → `room_types.room_type_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `room_type_id` | chuỗi | Hạng phòng | 0.0 | H01-1 |
| `rooms_total` | số nguyên | Tổng phòng | 0.0 | 88 |
| `rooms_out_of_order` | số nguyên | Phòng khóa (sửa chữa/bảo trì) | 0.0 | 0 |

## `ancillary_charges`

Doanh thu dịch vụ ngoài phòng (F&B, spa, tour...)

- Khóa chính: `charge_id`
- Khóa ngoại: `booking_id` → `bookings.booking_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `charge_id` | chuỗi | Mã | 0.0 | DV0000001 |
| `booking_id` | chuỗi | Đặt phòng | 0.0 | BK0002693 |
| `outlet` | chuỗi | Bộ phận | 0.0 | Đưa đón sân bay |
| `charge_date` | ngày | Ngày phát sinh | 0.0 | 2023-01-01 |
| `amount_vnd` | số thực | Số tiền | 0.0 | 723000 |

## `guest_reviews`

Đánh giá của khách (thang 10)

- Khóa chính: `review_id`
- Khóa ngoại: `booking_id` → `bookings.booking_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `review_id` | chuỗi | Mã | 0.0 | RV000670 |
| `booking_id` | chuỗi | Đặt phòng | 0.0 | BK0002900 |
| `source` | chuỗi | Nguồn | 0.0 | Expedia |
| `review_date` | ngày | Ngày | 0.0 | 2023-01-02 |
| `overall_score` | số thực | Điểm tổng | 0.0 | 9.3 |
| `cleanliness` | số thực | Sạch sẽ | 0.0 | 9.5 |
| `service` | số thực | Dịch vụ | 0.0 | 9.2 |
| `location` | số thực | Vị trí | 0.0 | 9.0 |
| `value_for_money` | số thực | Đáng giá tiền | 0.0 | 9.5 |
| `review_text` | chuỗi | Nội dung | 0.0 | Spa rất thư giãn. Vị trí thuận tiện |

## `competitor_rates_daily`

Giá & công suất bình quân của nhóm KS đối thủ cùng khu vực (mua từ dịch vụ rate-shopping)

- Khóa chính: `date, hotel_id`
- Khóa ngoại: `hotel_id` → `hotels.hotel_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `date` | ngày | Ngày | 0.0 | 2023-01-01 |
| `hotel_id` | chuỗi | Khách sạn trong phạm vi dự án | 0.0 | H01 |
| `compset_avg_rate_vnd` | số thực | Giá bình quân đối thủ (hạng Deluxe) | 2.0 | 1481000 |
| `compset_occupancy_pct` | số thực | Công suất ước tính của đối thủ (%) | 0.0 | 46.8 |

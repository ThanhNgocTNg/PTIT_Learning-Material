# Sơ đồ quan hệ dữ liệu (ERD) – Mường Thanh Hospitality (5 cơ sở thí điểm – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    hotels ||--o{ room_types : "hotel_id"
    guests ||--o{ bookings : "guest_id"
    hotels ||--o{ bookings : "hotel_id"
    room_types ||--o{ bookings : "room_type_id"
    room_types ||--o{ room_inventory_daily : "room_type_id"
    bookings ||--o{ ancillary_charges : "booking_id"
    bookings ||--o{ guest_reviews : "booking_id"
    hotels ||--o{ competitor_rates_daily : "hotel_id"
    hotels {
        string hotel_id PK
        string hotel_name
        string province
        int star_rating
        date open_date
        int total_rooms
    }
    room_types {
        string room_type_id PK
        string hotel_id FK
        string room_type
        int room_count
        float rack_rate_vnd
        int max_occupancy
    }
    guests {
        string guest_id PK
        string full_name
        string gender
        string nationality
        int birth_year
        string email
        string phone
        string loyalty_member
    }
    bookings {
        string booking_id PK
        string guest_id FK
        string hotel_id FK
        string room_type_id FK
        string channel
        string market_segment
        datetime booking_datetime
        date checkin_date
        date checkout_date
        int nights
        int adults
        int children
        string rate_plan
        float adr_vnd
        float room_revenue_vnd
        float commission_pct
        string booking_status
        datetime cancellation_datetime
    }
    room_inventory_daily {
        date date PK
        string room_type_id PK
        int rooms_total
        int rooms_out_of_order
    }
    ancillary_charges {
        string charge_id PK
        string booking_id FK
        string outlet
        date charge_date
        float amount_vnd
    }
    guest_reviews {
        string review_id PK
        string booking_id FK
        string source
        date review_date
        float overall_score
        float cleanliness
        float service
        float location
        float value_for_money
        string review_text
    }
    competitor_rates_daily {
        date date PK
        string hotel_id PK
        float compset_avg_rate_vnd
        float compset_occupancy_pct
    }
```

## Diễn giải quan hệ

- `room_types.hotel_id` → `hotels.hotel_id`: một bản ghi `hotels` gắn với nhiều bản ghi `room_types`.
- `bookings.guest_id` → `guests.guest_id`: một bản ghi `guests` gắn với nhiều bản ghi `bookings`.
- `bookings.hotel_id` → `hotels.hotel_id`: một bản ghi `hotels` gắn với nhiều bản ghi `bookings`.
- `bookings.room_type_id` → `room_types.room_type_id`: một bản ghi `room_types` gắn với nhiều bản ghi `bookings`.
- `room_inventory_daily.room_type_id` → `room_types.room_type_id`: một bản ghi `room_types` gắn với nhiều bản ghi `room_inventory_daily`.
- `ancillary_charges.booking_id` → `bookings.booking_id`: một bản ghi `bookings` gắn với nhiều bản ghi `ancillary_charges`.
- `guest_reviews.booking_id` → `bookings.booking_id`: một bản ghi `bookings` gắn với nhiều bản ghi `guest_reviews`.
- `competitor_rates_daily.hotel_id` → `hotels.hotel_id`: một bản ghi `hotels` gắn với nhiều bản ghi `competitor_rates_daily`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Fact: `bookings` (room-nights, ADR, doanh thu), `room_inventory_daily` (để tính Occupancy, RevPAR), `ancillary_charges`, `guest_reviews`, `competitor_rates_daily`. Dimension: `hotels`, `room_types`, `guests`, Dim_Date. Lưu ý: để tính công suất theo đêm cần "trải" mỗi booking thành từng đêm lưu trú (bảng cầu nối booking-night).

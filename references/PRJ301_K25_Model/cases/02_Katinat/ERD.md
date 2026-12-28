# Sơ đồ quan hệ dữ liệu (ERD) – KATINAT (cụm cửa hàng thí điểm – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    stores ||--o{ employees : "store_id"
    stores ||--o{ members : "home_store_id"
    stores ||--o{ receipts : "store_id"
    members ||--o{ receipts : "member_id"
    employees ||--o{ receipts : "cashier_id"
    receipts ||--o{ receipt_items : "receipt_id"
    menu_items ||--o{ receipt_items : "item_id"
    stores ||--o{ shift_staffing : "store_id"
    stores ||--o{ inventory_weekly : "store_id"
    receipts ||--o{ customer_feedback : "receipt_id"
    stores {
        string store_id PK
        string store_name
        string city
        string district
        string store_type
        date open_date
        int seats
        int area_m2
        float monthly_rent_mil_vnd
        string manager_id
    }
    menu_items {
        string item_id PK
        string item_name
        string category
        float price_dine_in
        float unit_cogs
        date launch_date
        float price_delivery_app
        date discontinued_date
    }
    employees {
        string employee_id PK
        string full_name
        string gender
        string store_id FK
        string position
        date hire_date
        date termination_date
        float hourly_wage_vnd
        string employment_type
    }
    members {
        string member_id PK
        string full_name
        string gender
        string phone
        int birth_year
        date join_date
        string home_store_id FK
        string join_source
    }
    receipts {
        string receipt_id PK
        string store_id FK
        datetime receipt_datetime
        string channel
        string member_id FK
        string cashier_id FK
        string payment_method
        int items_count
        float gross_amount
        string discount_code
        float discount_amount
        float net_amount
        float platform_commission
        float prep_time_min
        string status
    }
    receipt_items {
        string receipt_id PK
        string item_id PK
        string size PK
        int quantity
        float unit_price
        float line_amount
    }
    shift_staffing {
        date date PK
        string store_id PK
        string shift PK
        int staff_scheduled
        int staff_present
        float shift_hours
        float labor_hours
    }
    inventory_weekly {
        date week_start PK
        string store_id PK
        string ingredient_group PK
        float purchased_value_vnd
        float used_value_vnd
        float waste_value_vnd
    }
    customer_feedback {
        string feedback_id PK
        string receipt_id FK
        string store_id
        date feedback_date
        string source
        int rating
        string comment
    }
```

## Diễn giải quan hệ

- `employees.store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `employees`.
- `members.home_store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `members`.
- `receipts.store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `receipts`.
- `receipts.member_id` → `members.member_id`: một bản ghi `members` gắn với nhiều bản ghi `receipts`.
- `receipts.cashier_id` → `employees.employee_id`: một bản ghi `employees` gắn với nhiều bản ghi `receipts`.
- `receipt_items.receipt_id` → `receipts.receipt_id`: một bản ghi `receipts` gắn với nhiều bản ghi `receipt_items`.
- `receipt_items.item_id` → `menu_items.item_id`: một bản ghi `menu_items` gắn với nhiều bản ghi `receipt_items`.
- `shift_staffing.store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `shift_staffing`.
- `inventory_weekly.store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `inventory_weekly`.
- `customer_feedback.receipt_id` → `receipts.receipt_id`: một bản ghi `receipts` gắn với nhiều bản ghi `customer_feedback`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Fact: `receipt_items` (doanh thu theo món), `receipts` (doanh thu, kênh, thời gian pha chế), `shift_staffing`, `inventory_weekly`, `customer_feedback`. Dimension: `stores`, `menu_items`, `employees`, `members`, Dim_Date, Dim_Hour (khung giờ).

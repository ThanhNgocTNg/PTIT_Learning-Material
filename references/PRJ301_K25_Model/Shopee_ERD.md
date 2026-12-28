# Sơ đồ quan hệ dữ liệu (ERD) – Shopee Việt Nam (mảng bán lẻ trực tiếp – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    customers ||--o{ orders : "customer_id"
    orders ||--o{ order_items : "order_id"
    products ||--o{ order_items : "product_id"
    suppliers ||--o{ products : "supplier_id"
    orders ||--o{ shipments : "order_id"
    orders ||--o{ returns : "order_id"
    products ||--o{ returns : "product_id"
    orders ||--o{ reviews : "order_id"
    products ||--o{ reviews : "product_id"
    vouchers ||--o{ orders : "voucher_code"
    customers {
        string customer_id PK
        string full_name
        string gender
        date birth_date
        string phone
        string email
        string province
        string region
        date signup_date
        string acquisition_channel
    }
    products {
        string product_id PK
        string product_name
        string category
        string subcategory
        string brand
        string supplier_id FK
        float list_price
        float unit_cost
        date launch_date
        int is_active
    }
    suppliers {
        string supplier_id PK
        string supplier_name
        string main_category
        string province
        string supplier_type
        date contract_start
        int payment_terms_days
    }
    orders {
        string order_id PK
        string customer_id FK
        datetime order_datetime
        string platform
        string payment_method
        string voucher_code FK
        float subtotal
        float discount_amount
        float shipping_fee
        float total_amount
        string order_status
        string shipping_province
    }
    order_items {
        string order_id PK
        int line_no PK
        string product_id FK
        int quantity
        float unit_price
        float line_total
    }
    shipments {
        string shipment_id PK
        string order_id FK
        string carrier
        string warehouse
        date shipped_date
        date promised_date
        date delivered_date
        int delivery_attempts
        string delivery_status
        float shipping_cost
    }
    returns {
        string return_id PK
        string order_id FK
        string product_id FK
        date return_date
        string reason
        int quantity
        float refund_amount
        string return_status
    }
    reviews {
        string review_id PK
        string order_id FK
        string product_id FK
        string customer_id
        int rating
        string review_text
        date review_date
    }
    vouchers {
        string voucher_code PK
        string campaign_name
        string discount_type
        float discount_value
        float min_order_value
        date start_date
        date end_date
        float budget_vnd
    }
    web_traffic_daily {
        date date PK
        string platform PK
        int sessions
        int product_views
        int add_to_cart
        int checkout_started
        int avg_session_seconds
    }
    marketing_spend_daily {
        date date PK
        string channel PK
        float spend_vnd
        int impressions
        int clicks
    }
```

## Diễn giải quan hệ

- `orders.customer_id` → `customers.customer_id`: một bản ghi `customers` gắn với nhiều bản ghi `orders`.
- `order_items.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `order_items`.
- `order_items.product_id` → `products.product_id`: một bản ghi `products` gắn với nhiều bản ghi `order_items`.
- `products.supplier_id` → `suppliers.supplier_id`: một bản ghi `suppliers` gắn với nhiều bản ghi `products`.
- `shipments.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `shipments`.
- `returns.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `returns`.
- `returns.product_id` → `products.product_id`: một bản ghi `products` gắn với nhiều bản ghi `returns`.
- `reviews.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `reviews`.
- `reviews.product_id` → `products.product_id`: một bản ghi `products` gắn với nhiều bản ghi `reviews`.
- `orders.voucher_code` → `vouchers.voucher_code`: một bản ghi `vouchers` gắn với nhiều bản ghi `orders`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Bảng sự kiện (fact): `order_items` (doanh thu, số lượng), `orders`, `shipments`, `returns`, `reviews`, `web_traffic_daily`, `marketing_spend_daily`. Bảng chiều (dimension): `customers`, `products`, `suppliers`, `vouchers`, cộng thêm một bảng **Dim_Date** tự tạo (ngày, tuần, tháng, quý, năm, ngày lễ/Tết, ngày đôi).

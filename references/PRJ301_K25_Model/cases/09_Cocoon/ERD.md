# Sơ đồ quan hệ dữ liệu (ERD) – Cocoon Việt Nam (danh mục thí điểm – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    products ||--o{ production_batches : "sku"
    kol_campaigns ||--o{ customers : "kol_campaign_id"
    customers ||--o{ orders : "customer_id"
    orders ||--o{ order_items : "order_id"
    products ||--o{ order_items : "sku"
    production_batches ||--o{ order_items : "batch_id"
    orders ||--o{ reviews : "order_id"
    orders ||--o{ returns : "order_id"
    orders ||--o{ cs_tickets : "order_id"
    production_batches ||--o{ inventory_writeoffs : "batch_id"
    distributors ||--o{ b2b_invoices : "distributor_id"
    products {
        string sku PK
        string product_line
        string product_name
        float retail_price
        float unit_cost
        int usage_days_estimate
        date launch_date
    }
    production_batches {
        string batch_id PK
        string sku FK
        date mfg_date
        date expiry_date
        int qty_produced
        string formula_version
    }
    customers {
        string customer_id PK
        string full_name
        string gender
        int birth_year
        string phone
        string email
        string province
        string skin_type
        date signup_date
        string acquisition_source
        string kol_campaign_id FK
    }
    orders {
        string order_id PK
        string customer_id FK
        string channel
        datetime order_datetime
        string discount_code
        float subtotal
        float discount_amount
        float shipping_fee
        float net_amount
        float platform_fee_pct
        string order_status
    }
    order_items {
        string order_id PK
        string sku PK
        int quantity
        float unit_price
        float line_amount
        string batch_id FK
    }
    kol_campaigns {
        string campaign_id PK
        string kol_name
        string kol_tier
        string platform
        int followers
        date start_date
        date end_date
        float fee_vnd
        string discount_code
    }
    ad_spend_daily {
        date date PK
        string channel PK
        float spend_vnd
        int impressions
        int clicks
        int platform_reported_orders
    }
    reviews {
        string review_id PK
        string order_id FK
        string sku
        string channel
        int rating
        string review_text
        date review_date
    }
    returns {
        string return_id PK
        string order_id FK
        string sku
        date return_date
        string reason
        float refund_amount
    }
    cs_tickets {
        string ticket_id PK
        string customer_id
        string order_id FK
        datetime created_datetime
        string channel
        string category
        int first_response_min
        float resolution_hours
        float csat_1_5
    }
    inventory_writeoffs {
        string batch_id FK
        date writeoff_date
        int quantity
        string reason
    }
    distributors {
        string distributor_id PK
        string distributor_name
        string province
        int credit_term_days
        float credit_limit_vnd
    }
    b2b_invoices {
        string invoice_id PK
        string distributor_id FK
        date invoice_date
        date due_date
        float amount_vnd
        date paid_date
    }
```

## Diễn giải quan hệ

- `production_batches.sku` → `products.sku`: một bản ghi `products` gắn với nhiều bản ghi `production_batches`.
- `customers.kol_campaign_id` → `kol_campaigns.campaign_id`: một bản ghi `kol_campaigns` gắn với nhiều bản ghi `customers`.
- `orders.customer_id` → `customers.customer_id`: một bản ghi `customers` gắn với nhiều bản ghi `orders`.
- `order_items.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `order_items`.
- `order_items.sku` → `products.sku`: một bản ghi `products` gắn với nhiều bản ghi `order_items`.
- `order_items.batch_id` → `production_batches.batch_id`: một bản ghi `production_batches` gắn với nhiều bản ghi `order_items`.
- `reviews.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `reviews`.
- `returns.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `returns`.
- `cs_tickets.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `cs_tickets`.
- `inventory_writeoffs.batch_id` → `production_batches.batch_id`: một bản ghi `production_batches` gắn với nhiều bản ghi `inventory_writeoffs`.
- `b2b_invoices.distributor_id` → `distributors.distributor_id`: một bản ghi `distributors` gắn với nhiều bản ghi `b2b_invoices`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Fact: `order_items`, `orders`, `reviews`, `returns`, `cs_tickets`, `ad_spend_daily`, `b2b_invoices`, `inventory_writeoffs`. Dimension: `products`, `production_batches`, `customers`, `kol_campaigns`, `distributors`, Dim_Date. Mã giảm giá `discount_code` trên đơn dùng để quy đổi doanh thu về từng chiến dịch KOL.

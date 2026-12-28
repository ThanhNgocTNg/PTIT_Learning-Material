# Sơ đồ quan hệ dữ liệu (ERD) – IVY moda (10 cửa hàng thí điểm – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    collections ||--o{ styles : "collection_id"
    styles ||--o{ skus : "style_id"
    customers ||--o{ orders : "customer_id"
    locations ||--o{ orders : "location_id"
    orders ||--o{ order_lines : "order_id"
    skus ||--o{ order_lines : "sku"
    orders ||--o{ returns : "order_id"
    skus ||--o{ returns : "sku"
    skus ||--o{ inventory_monthly : "sku"
    locations ||--o{ store_traffic_daily : "location_id"
    locations {
        string location_id PK
        string location_name
        string channel_type
        string city
        date open_date
    }
    collections {
        string collection_id PK
        string collection_name
        date launch_date
        string season
        int full_price_weeks
        float planned_sell_through_pct
    }
    styles {
        string style_id PK
        string style_name
        string collection_id FK
        string category
        float list_price
        float unit_cost
        string gender
    }
    skus {
        string sku PK
        string style_id FK
        string color
        string size
        int initial_buy_qty
    }
    customers {
        string customer_id PK
        string full_name
        string gender
        date birth_date
        string phone
        string email
        string province
        date signup_date
        string member_tier
    }
    orders {
        string order_id PK
        string customer_id FK
        string location_id FK
        datetime order_datetime
        string payment_method
        float gross_amount
        float discount_amount
        float shipping_fee
        float net_amount
        string order_status
    }
    order_lines {
        string order_id PK
        string sku PK
        int quantity
        float list_price
        float markdown_pct
        float unit_price
        float line_amount
    }
    returns {
        string return_id PK
        string order_id FK
        string sku FK
        date return_date
        string reason
        float refund_amount
        string resolution
    }
    inventory_monthly {
        string month PK
        string sku PK
        int on_hand_qty
    }
    store_traffic_daily {
        date date PK
        string location_id PK
        int footfall
    }
    livestream_sessions {
        string session_id PK
        date date
        string host
        int duration_min
        int peak_viewers
        int orders_attributed
        float gmv_attributed_vnd
        float host_fee_vnd
    }
```

## Diễn giải quan hệ

- `styles.collection_id` → `collections.collection_id`: một bản ghi `collections` gắn với nhiều bản ghi `styles`.
- `skus.style_id` → `styles.style_id`: một bản ghi `styles` gắn với nhiều bản ghi `skus`.
- `orders.customer_id` → `customers.customer_id`: một bản ghi `customers` gắn với nhiều bản ghi `orders`.
- `orders.location_id` → `locations.location_id`: một bản ghi `locations` gắn với nhiều bản ghi `orders`.
- `order_lines.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `order_lines`.
- `order_lines.sku` → `skus.sku`: một bản ghi `skus` gắn với nhiều bản ghi `order_lines`.
- `returns.order_id` → `orders.order_id`: một bản ghi `orders` gắn với nhiều bản ghi `returns`.
- `returns.sku` → `skus.sku`: một bản ghi `skus` gắn với nhiều bản ghi `returns`.
- `inventory_monthly.sku` → `skus.sku`: một bản ghi `skus` gắn với nhiều bản ghi `inventory_monthly`.
- `store_traffic_daily.location_id` → `locations.location_id`: một bản ghi `locations` gắn với nhiều bản ghi `store_traffic_daily`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Fact: `order_lines` (doanh thu, markdown), `orders`, `returns`, `inventory_monthly` (sell-through), `store_traffic_daily` (tỉ lệ chuyển đổi), `livestream_sessions`. Dimension: `skus` → `styles` → `collections` (phân cấp sản phẩm), `customers`, `locations`, Dim_Date.

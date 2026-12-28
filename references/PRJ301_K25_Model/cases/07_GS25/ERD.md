# Sơ đồ quan hệ dữ liệu (ERD) – GS25 Việt Nam (12 cửa hàng thí điểm – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    suppliers ||--o{ products : "supplier_id"
    stores ||--o{ members : "home_store_id"
    stores ||--o{ receipts : "store_id"
    members ||--o{ receipts : "member_id"
    receipts ||--o{ receipt_items : "receipt_id"
    products ||--o{ receipt_items : "sku"
    promotions ||--o{ receipt_items : "promo_id"
    products ||--o{ stock_weekly_top_sku : "sku"
    stores ||--o{ stock_weekly_top_sku : "store_id"
    suppliers ||--o{ purchase_orders : "supplier_id"
    purchase_orders ||--o{ purchase_order_lines : "po_id"
    products ||--o{ purchase_order_lines : "sku"
    stores ||--o{ inventory_count_monthly : "store_id"
    products ||--o{ waste_log : "sku"
    stores ||--o{ waste_log : "store_id"
    stores {
        string store_id PK
        string store_name
        string district
        string store_type
        date open_date
        string city
        int area_m2
        int open_24h
    }
    suppliers {
        string supplier_id PK
        string supplier_name
        string main_category
        int contract_lead_time_days
        string delivery_frequency
    }
    products {
        string sku PK
        string category
        string product_name
        string supplier_id FK
        float retail_price
        float unit_cost
        int shelf_life_days
        int is_private_label
        string barcode
    }
    promotions {
        string promo_id PK
        string promo_name
        string promo_type
        float discount_pct
        string category
        string sku_list
        date start_date
        date end_date
    }
    members {
        string member_id PK
        string full_name
        string gender
        string phone
        date join_date
        string home_store_id FK
        string tier
    }
    receipts {
        string receipt_id PK
        string store_id FK
        datetime receipt_datetime
        string member_id FK
        string payment_method
        float total_amount
        float discount_amount
    }
    receipt_items {
        string receipt_id PK
        string sku PK
        int quantity
        float unit_price
        string promo_id FK
        float line_amount
    }
    stock_weekly_top_sku {
        date week_start PK
        string store_id PK
        string sku PK
        int opening_on_hand
        int stockout_days
    }
    purchase_orders {
        string po_id PK
        string supplier_id FK
        date order_date
        date expected_date
        date received_date
        string status
    }
    purchase_order_lines {
        string po_id PK
        string sku PK
        int qty_ordered
        int qty_received
        float unit_cost
    }
    inventory_count_monthly {
        string store_id PK
        string month PK
        string category PK
        float book_inventory_value_vnd
        float counted_inventory_value_vnd
    }
    waste_log {
        date date
        string store_id FK
        string sku FK
        int quantity
        string reason
        float cost_value_vnd
    }
```

## Diễn giải quan hệ

- `products.supplier_id` → `suppliers.supplier_id`: một bản ghi `suppliers` gắn với nhiều bản ghi `products`.
- `members.home_store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `members`.
- `receipts.store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `receipts`.
- `receipts.member_id` → `members.member_id`: một bản ghi `members` gắn với nhiều bản ghi `receipts`.
- `receipt_items.receipt_id` → `receipts.receipt_id`: một bản ghi `receipts` gắn với nhiều bản ghi `receipt_items`.
- `receipt_items.sku` → `products.sku`: một bản ghi `products` gắn với nhiều bản ghi `receipt_items`.
- `receipt_items.promo_id` → `promotions.promo_id`: một bản ghi `promotions` gắn với nhiều bản ghi `receipt_items`.
- `stock_weekly_top_sku.sku` → `products.sku`: một bản ghi `products` gắn với nhiều bản ghi `stock_weekly_top_sku`.
- `stock_weekly_top_sku.store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `stock_weekly_top_sku`.
- `purchase_orders.supplier_id` → `suppliers.supplier_id`: một bản ghi `suppliers` gắn với nhiều bản ghi `purchase_orders`.
- `purchase_order_lines.po_id` → `purchase_orders.po_id`: một bản ghi `purchase_orders` gắn với nhiều bản ghi `purchase_order_lines`.
- `purchase_order_lines.sku` → `products.sku`: một bản ghi `products` gắn với nhiều bản ghi `purchase_order_lines`.
- `inventory_count_monthly.store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `inventory_count_monthly`.
- `waste_log.sku` → `products.sku`: một bản ghi `products` gắn với nhiều bản ghi `waste_log`.
- `waste_log.store_id` → `stores.store_id`: một bản ghi `stores` gắn với nhiều bản ghi `waste_log`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Fact: `receipt_items` (doanh thu, lợi nhuận gộp theo SKU), `receipts`, `stock_weekly_top_sku`, `purchase_order_lines`, `inventory_count_monthly` (hao hụt), `waste_log`. Dimension: `products`, `suppliers`, `stores`, `members`, `promotions`, Dim_Date, Dim_Hour.

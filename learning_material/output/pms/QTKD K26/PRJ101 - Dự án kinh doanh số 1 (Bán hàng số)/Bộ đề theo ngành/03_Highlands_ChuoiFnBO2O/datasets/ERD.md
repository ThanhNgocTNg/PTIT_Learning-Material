# Sơ đồ Quan hệ Dữ liệu (ERD) — Highlands Coffee (`PRJ101`)

> **Lưu ý học thuật:** Bộ dữ liệu giả định giai đoạn `01/2024 – 12/2025` gồm **8 bảng quan hệ (73.577 dòng)** được thiết kế riêng cho học phần `PRJ101 - Dự án kinh doanh số 1 (Bán hàng số)`. Quy mô từng bảng dưới 25.000 dòng để đội tư vấn có thể mở và xử lý trực tiếp trên **Excel. Google Sheets hoặc Lark Sheet/Base** (theo chuẩn môn `DA101`).

```mermaid
erDiagram
    marketing_campaigns ||--o{ customers : "first_campaign_id"
    marketing_campaigns ||--o{ leads_and_consultations : "campaign_id"
    customers ||--o{ leads_and_consultations : "customer_id"
    sales_team_or_stores ||--o{ leads_and_consultations : "rep_or_unit_id"
    customers ||--o{ orders : "customer_id"
    leads_and_consultations ||--o| orders : "consultation_id"
    sales_team_or_stores ||--o{ orders : "rep_or_unit_id"
    orders ||--||{ order_items : "order_id"
    products_catalog ||--o{ order_items : "product_id"
    orders ||--o{ aftersales_reviews : "order_id"
    customers ||--o{ aftersales_reviews : "customer_id"

    products_catalog {
        string product_id PK
        string product_name
        string category
        int list_price_vnd
        int unit_cost_vnd
    }
    marketing_campaigns {
        string campaign_id PK
        string source_channel
        string funnel_stage
        string promo_code
        int spend_vnd
    }
    sales_team_or_stores {
        string rep_or_unit_id PK
        string city
        string shift_group
        string sales_approach_note
    }
    customers {
        string customer_id PK
        string first_campaign_id FK
        string province
        string customer_segment
        date signup_date
    }
    leads_and_consultations {
        string consultation_id PK
        string customer_id FK
        string rep_or_unit_id FK
        string campaign_id FK
        int first_reply_minutes
        string objection_or_topic
        string consultation_outcome
    }
    orders {
        string order_id PK
        string customer_id FK
        string consultation_id FK
        string rep_or_unit_id FK
        string sales_channel
        date order_date
        int gross_amount_vnd
        int net_revenue_vnd
        string order_status
    }
    order_items {
        string order_item_id PK
        string order_id FK
        string product_id FK
        int quantity
        int line_subtotal_vnd
    }
    aftersales_reviews {
        string feedback_id PK
        string order_id FK
        string customer_id FK
        int star_rating
        string aftersales_action
        string customer_verbatim_comment
    }
```

## Hướng dẫn Liên kết Bảng & Tránh Nhân đôi Số liệu trên Excel / Google Sheets (`DA101`)

1. **Phân biệt cấp độ Đơn hàng (`orders`) và Dòng chi tiết sản phẩm (`order_items`):**
   - Một đơn hàng (`order_id`) có thể gồm 1–3 dòng sản phẩm trong `order_items`.
   - Khi tính **tổng phí vận chuyển/phí sàn (`channel_and_ship_fee_vnd`)** hoặc **tổng giảm giá hóa đơn (`discount_amount_vnd`)**. hãy tính trực tiếp trên bảng `orders` sạch. Nếu dùng `XLOOKUP / VLOOKUP` kéo ngược thông tin từ `orders` xuống `order_items`. tuyệt đối không `SUM` trực tiếp cột cấp đơn trên bảng dòng chi tiết để tránh nhân đôi số liệu!
2. **Làm sạch trước khi nối khóa (`JOIN / XLOOKUP`):**
   - Dữ liệu trích xuất nguyên trạng chưa làm sạch: cần loại bỏ dòng trùng lặp ở `orders`. xử lý khoảng trắng thừa (`TRIM`). chuẩn hóa chữ hoa/thường và kiểm tra các mã khóa ngoại mồ côi trước khi dựng `Pivot Table` và `Dashboard` ở Buổi 6.

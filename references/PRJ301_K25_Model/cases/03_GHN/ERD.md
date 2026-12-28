# Sơ đồ quan hệ dữ liệu (ERD) – Giao Hàng Nhanh – GHN (khu vực thí điểm – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    hubs ||--o{ drivers : "hub_id"
    merchants ||--o{ shipments : "merchant_id"
    hubs ||--o{ shipments : "dest_hub_id"
    shipments ||--o{ delivery_attempts : "shipment_id"
    drivers ||--o{ delivery_attempts : "driver_id"
    drivers ||--o{ cod_remittance : "driver_id"
    shipments ||--o{ complaints : "shipment_id"
    merchants ||--o{ complaints : "merchant_id"
    hubs ||--o{ hub_monthly_costs : "hub_id"
    hubs {
        string hub_id PK
        string hub_name
        string province
        string hub_type
        date open_date
        string region
        int capacity_per_day
    }
    drivers {
        string driver_id PK
        string full_name
        string hub_id FK
        string vehicle_type
        string contract_type
        date hire_date
        date termination_date
        string phone
    }
    merchants {
        string merchant_id PK
        string merchant_name
        string industry
        string province
        string tier
        date contract_date
        string price_plan
        string sales_owner
    }
    shipments {
        string shipment_id PK
        string merchant_id FK
        datetime created_datetime
        string pickup_province
        string dest_province
        string dest_hub_id FK
        string dest_area_type
        string zone
        string service_type
        float declared_weight_g
        float actual_weight_g
        float cod_amount
        float shipping_fee
        float insurance_fee
        float return_fee
        date promised_date
        string final_status
        datetime delivered_datetime
    }
    delivery_attempts {
        string attempt_id PK
        string shipment_id FK
        int attempt_no
        datetime attempt_datetime
        string driver_id FK
        string result
    }
    cod_remittance {
        string driver_id PK
        date collected_date PK
        int cod_orders
        float cod_collected_vnd
        date remitted_date
        float remitted_amount_vnd
    }
    complaints {
        string ticket_id PK
        string shipment_id FK
        string merchant_id FK
        date created_date
        string complaint_type
        string channel
        float resolution_days
        float compensation_vnd
        string status
    }
    hub_monthly_costs {
        string hub_id PK
        string month PK
        int active_drivers
        int delivery_attempts
        float driver_salary_vnd
        float overtime_hours
        float overtime_cost_vnd
        float fuel_cost_vnd
        float rent_utilities_vnd
    }
```

## Diễn giải quan hệ

- `drivers.hub_id` → `hubs.hub_id`: một bản ghi `hubs` gắn với nhiều bản ghi `drivers`.
- `shipments.merchant_id` → `merchants.merchant_id`: một bản ghi `merchants` gắn với nhiều bản ghi `shipments`.
- `shipments.dest_hub_id` → `hubs.hub_id`: một bản ghi `hubs` gắn với nhiều bản ghi `shipments`.
- `delivery_attempts.shipment_id` → `shipments.shipment_id`: một bản ghi `shipments` gắn với nhiều bản ghi `delivery_attempts`.
- `delivery_attempts.driver_id` → `drivers.driver_id`: một bản ghi `drivers` gắn với nhiều bản ghi `delivery_attempts`.
- `cod_remittance.driver_id` → `drivers.driver_id`: một bản ghi `drivers` gắn với nhiều bản ghi `cod_remittance`.
- `complaints.shipment_id` → `shipments.shipment_id`: một bản ghi `shipments` gắn với nhiều bản ghi `complaints`.
- `complaints.merchant_id` → `merchants.merchant_id`: một bản ghi `merchants` gắn với nhiều bản ghi `complaints`.
- `hub_monthly_costs.hub_id` → `hubs.hub_id`: một bản ghi `hubs` gắn với nhiều bản ghi `hub_monthly_costs`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Fact: `shipments` (sản lượng, doanh thu cước, SLA), `delivery_attempts` (năng suất tài xế, tỉ lệ giao lần đầu), `cod_remittance`, `complaints`, `hub_monthly_costs`. Dimension: `merchants`, `hubs`, `drivers`, Dim_Date.

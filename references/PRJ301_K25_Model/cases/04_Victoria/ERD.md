# Sơ đồ quan hệ dữ liệu (ERD) – Victoria Healthcare (5 phòng khám thí điểm – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    branches ||--o{ doctors : "branch_id"
    patients ||--o{ appointments : "patient_id"
    branches ||--o{ appointments : "branch_id"
    doctors ||--o{ appointments : "doctor_id"
    appointments ||--o{ visit_services : "appointment_id"
    service_catalog ||--o{ visit_services : "service_code"
    appointments ||--o{ insurance_claims : "appointment_id"
    appointments ||--o{ patient_surveys : "appointment_id"
    branches {
        string branch_id PK
        string branch_name
        string city
        date open_date
        int rooms
    }
    doctors {
        string doctor_id PK
        string full_name
        string branch_id FK
        string specialty
        string title
        int years_experience
        date hire_date
        string employment_type
    }
    patients {
        string patient_id PK
        string full_name
        string gender
        date birth_date
        string phone
        string province
        date registered_date
        string acquisition_source
        string private_insurance
    }
    appointments {
        string appointment_id PK
        string patient_id FK
        string branch_id FK
        string specialty
        string doctor_id FK
        string booking_channel
        datetime booked_datetime
        datetime appointment_datetime
        int reminder_sent
        string status
        datetime checkin_time
        datetime consult_start_time
        datetime consult_end_time
        string diagnosis_group
        int is_follow_up
    }
    service_catalog {
        string service_code PK
        string service_name
        string service_type
        float list_price_2025
        string specialties
        float unit_cost
    }
    visit_services {
        string appointment_id PK
        string service_code PK
        int quantity
        float unit_price
        float amount
        string payer
    }
    insurance_claims {
        string claim_id PK
        string appointment_id FK
        string insurer
        float claim_amount
        date submitted_date
        string claim_status
        string reject_reason
        float paid_amount
        date paid_date
    }
    patient_surveys {
        string survey_id PK
        string appointment_id FK
        date survey_date
        int nps_score
        string comment
    }
```

## Diễn giải quan hệ

- `doctors.branch_id` → `branches.branch_id`: một bản ghi `branches` gắn với nhiều bản ghi `doctors`.
- `appointments.patient_id` → `patients.patient_id`: một bản ghi `patients` gắn với nhiều bản ghi `appointments`.
- `appointments.branch_id` → `branches.branch_id`: một bản ghi `branches` gắn với nhiều bản ghi `appointments`.
- `appointments.doctor_id` → `doctors.doctor_id`: một bản ghi `doctors` gắn với nhiều bản ghi `appointments`.
- `visit_services.appointment_id` → `appointments.appointment_id`: một bản ghi `appointments` gắn với nhiều bản ghi `visit_services`.
- `visit_services.service_code` → `service_catalog.service_code`: một bản ghi `service_catalog` gắn với nhiều bản ghi `visit_services`.
- `insurance_claims.appointment_id` → `appointments.appointment_id`: một bản ghi `appointments` gắn với nhiều bản ghi `insurance_claims`.
- `patient_surveys.appointment_id` → `appointments.appointment_id`: một bản ghi `appointments` gắn với nhiều bản ghi `patient_surveys`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Fact: `appointments` (lượt khám, no-show, thời gian chờ), `visit_services` (doanh thu), `insurance_claims`, `patient_surveys`. Dimension: `patients`, `doctors`, `branches`, `service_catalog`, Dim_Date, Dim_Time (khung giờ).

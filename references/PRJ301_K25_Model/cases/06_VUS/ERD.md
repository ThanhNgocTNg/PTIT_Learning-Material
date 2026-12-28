# Sơ đồ quan hệ dữ liệu (ERD) – VUS (10 cơ sở thí điểm – giả định)

Sơ đồ viết bằng Mermaid. Xem trực tiếp trên VS Code (extension *Markdown Preview Mermaid Support*), GitHub, hoặc dán khối code vào https://mermaid.live để xuất ảnh PNG/SVG.

```mermaid
erDiagram
    centers ||--o{ teachers : "center_id"
    centers ||--o{ classes : "center_id"
    courses ||--o{ classes : "course_id"
    teachers ||--o{ classes : "teacher_id"
    centers ||--o{ students : "home_center_id"
    centers ||--o{ leads : "center_id"
    students ||--o{ leads : "converted_student_id"
    students ||--o{ enrollments : "student_id"
    classes ||--o{ enrollments : "class_id"
    enrollments ||--o{ payments : "enrollment_id"
    enrollments ||--o{ attendance : "enrollment_id"
    enrollments ||--o{ assessments : "enrollment_id"
    enrollments ||--o{ course_surveys : "enrollment_id"
    centers ||--o{ marketing_spend_monthly : "center_id"
    centers {
        string center_id PK
        string center_name
        string city
        date open_date
        int classrooms
    }
    courses {
        string course_id PK
        string program
        string level_name
        int level_order
        int total_sessions
        int sessions_per_week
        int minutes_per_session
        float tuition_vnd
        string target_age
    }
    teachers {
        string teacher_id PK
        string full_name
        string center_id FK
        string teacher_type
        date hire_date
        date termination_date
        string certification
        float hourly_rate_vnd
    }
    classes {
        string class_id PK
        string center_id FK
        string course_id FK
        date start_date
        date end_date
        string schedule
        int max_capacity
        string teacher_id FK
    }
    students {
        string student_id PK
        string full_name
        string gender
        date birth_date
        string school_or_work
        string contact_name
        string contact_phone
        string home_center_id FK
        date first_enroll_date
    }
    leads {
        string lead_id PK
        datetime created_datetime
        string source
        string center_id FK
        string program_interest
        string contact_phone
        string consultant_id
        datetime first_contact_datetime
        string stage
        string lost_reason
        string converted_student_id FK
    }
    marketing_spend_monthly {
        string month PK
        string channel PK
        string center_id PK
        float spend_vnd
    }
    enrollments {
        string enrollment_id PK
        string student_id FK
        string class_id FK
        date enroll_date
        int is_renewal
        float list_tuition_vnd
        float discount_pct
        string discount_reason
        float amount_due_vnd
        string payment_plan
        string status
        date dropout_date
    }
    payments {
        string payment_id PK
        string enrollment_id FK
        int installment_no
        date due_date
        float amount_vnd
        date paid_date
        string method
    }
    attendance {
        string enrollment_id PK
        int session_no PK
        date session_date
        string status
    }
    assessments {
        string enrollment_id PK
        string test_type PK
        date test_date
        float score
        string score_scale
    }
    course_surveys {
        string enrollment_id PK
        date survey_date
        int teacher_rating
        int facility_rating
        string would_recommend
        string comment
    }
```

## Diễn giải quan hệ

- `teachers.center_id` → `centers.center_id`: một bản ghi `centers` gắn với nhiều bản ghi `teachers`.
- `classes.center_id` → `centers.center_id`: một bản ghi `centers` gắn với nhiều bản ghi `classes`.
- `classes.course_id` → `courses.course_id`: một bản ghi `courses` gắn với nhiều bản ghi `classes`.
- `classes.teacher_id` → `teachers.teacher_id`: một bản ghi `teachers` gắn với nhiều bản ghi `classes`.
- `students.home_center_id` → `centers.center_id`: một bản ghi `centers` gắn với nhiều bản ghi `students`.
- `leads.center_id` → `centers.center_id`: một bản ghi `centers` gắn với nhiều bản ghi `leads`.
- `leads.converted_student_id` → `students.student_id`: một bản ghi `students` gắn với nhiều bản ghi `leads`.
- `enrollments.student_id` → `students.student_id`: một bản ghi `students` gắn với nhiều bản ghi `enrollments`.
- `enrollments.class_id` → `classes.class_id`: một bản ghi `classes` gắn với nhiều bản ghi `enrollments`.
- `payments.enrollment_id` → `enrollments.enrollment_id`: một bản ghi `enrollments` gắn với nhiều bản ghi `payments`.
- `attendance.enrollment_id` → `enrollments.enrollment_id`: một bản ghi `enrollments` gắn với nhiều bản ghi `attendance`.
- `assessments.enrollment_id` → `enrollments.enrollment_id`: một bản ghi `enrollments` gắn với nhiều bản ghi `assessments`.
- `course_surveys.enrollment_id` → `enrollments.enrollment_id`: một bản ghi `enrollments` gắn với nhiều bản ghi `course_surveys`.
- `marketing_spend_monthly.center_id` → `centers.center_id`: một bản ghi `centers` gắn với nhiều bản ghi `marketing_spend_monthly`.

## Gợi ý mô hình hóa cho BI (lược đồ hình sao)

Fact: `leads` (phễu tuyển sinh), `enrollments` (doanh thu, tái tục, bỏ học), `payments` (công nợ), `attendance`, `assessments`, `marketing_spend_monthly`. Dimension: `students`, `classes`, `courses`, `teachers`, `centers`, Dim_Date.

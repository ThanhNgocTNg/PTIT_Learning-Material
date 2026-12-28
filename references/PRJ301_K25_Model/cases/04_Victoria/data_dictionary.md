# Từ điển dữ liệu – Victoria Healthcare (5 phòng khám thí điểm – giả định)

Ngành: **Y tế tư nhân – chuỗi phòng khám đa khoa**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `branches` | 5 | 5 | Chi nhánh phòng khám |
| `doctors` | 63 | 8 | Bác sĩ |
| `patients` | 153,000 | 9 | Hồ sơ bệnh nhân (dữ liệu giả lập, không phải người thật) |
| `appointments` | 235,749 | 15 | Lịch hẹn & lượt khám |
| `service_catalog` | 29 | 6 | Danh mục dịch vụ |
| `visit_services` | 590,465 | 6 | Dịch vụ phát sinh trong lượt khám (dòng hóa đơn) |
| `insurance_claims` | 53,993 | 9 | Hồ sơ đòi bồi thường bảo hiểm tư nhân |
| `patient_surveys` | 35,663 | 5 | Khảo sát mức độ hài lòng (NPS) sau khám |

## `branches`

Chi nhánh phòng khám

- Khóa chính: `branch_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `branch_id` | chuỗi | Mã chi nhánh | 0.0 | CN01 |
| `branch_name` | chuỗi | Tên | 0.0 | Victoria Quận 3 |
| `city` | chuỗi | Thành phố | 0.0 | TP. Hồ Chí Minh |
| `open_date` | ngày | Ngày hoạt động | 0.0 | 2018-03-01 |
| `rooms` | số nguyên | Số phòng khám | 0.0 | 14 |

## `doctors`

Bác sĩ

- Khóa chính: `doctor_id`
- Khóa ngoại: `branch_id` → `branches.branch_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `doctor_id` | chuỗi | Mã BS | 0.0 | BS001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Huỳnh Tường Hằng |
| `branch_id` | chuỗi | Chi nhánh | 0.0 | CN01 |
| `specialty` | chuỗi | Chuyên khoa | 0.0 | Nội tổng quát |
| `title` | chuỗi | Học hàm/học vị | 0.0 | ThS.BS |
| `years_experience` | số nguyên | Số năm kinh nghiệm | 0.0 | 5 |
| `hire_date` | ngày | Ngày vào làm | 0.0 | 2018-06-30 |
| `employment_type` | chuỗi | Hình thức | 0.0 | Cơ hữu |

## `patients`

Hồ sơ bệnh nhân (dữ liệu giả lập, không phải người thật)

- Khóa chính: `patient_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `patient_id` | chuỗi | Mã BN | 0.0 | BN000001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Nguyễn Bảo Trang |
| `gender` | chuỗi | Giới tính | 0.0 | Nữ |
| `birth_date` | ngày | Ngày sinh | 0.0 | 1973-05-08 |
| `phone` | chuỗi | SĐT | 0.0 | 0981387683 |
| `province` | chuỗi | Tỉnh/thành cư trú | 0.0 | Hà Nội |
| `registered_date` | ngày | Ngày tạo hồ sơ | 0.0 | 2022-03-15 |
| `acquisition_source` | chuỗi | Nguồn biết đến phòng khám | 0.0 | Facebook/Zalo |
| `private_insurance` | chuỗi | Có bảo hiểm sức khỏe tư nhân? | 0.0 | Không |

## `appointments`

Lịch hẹn & lượt khám

- Khóa chính: `appointment_id`
- Khóa ngoại: `patient_id` → `patients.patient_id`, `branch_id` → `branches.branch_id`, `doctor_id` → `doctors.doctor_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `appointment_id` | chuỗi | Mã lịch hẹn | 0.0 | LH0200812 |
| `patient_id` | chuỗi | Bệnh nhân | 0.0 | BN056934 |
| `branch_id` | chuỗi | Chi nhánh | 0.0 | CN04 |
| `specialty` | chuỗi | Chuyên khoa | 0.0 | Nhi |
| `doctor_id` | chuỗi | Bác sĩ | 0.0 | BS043 |
| `booking_channel` | chuỗi | Kênh đặt lịch | 0.0 | Hotline |
| `booked_datetime` | ngày giờ | Thời điểm đặt lịch | 0.0 | 2025-09-02 03:28:18 |
| `appointment_datetime` | ngày giờ | Giờ hẹn | 0.0 | 2025-09-04 16:15:00 |
| `reminder_sent` | số nguyên | 1 = đã nhắc lịch (gọi/tin nhắn) trước 1 ngày | 0.0 | 1 |
| `status` | chuỗi | Trạng thái | 0.0 | Đã khám |
| `checkin_time` | ngày giờ | Giờ check-in tại quầy | 16.9 | 2025-09-04 16:20:00 |
| `consult_start_time` | ngày giờ | Giờ bắt đầu khám | 16.1 | 2025-09-04 16:24:00 |
| `consult_end_time` | ngày giờ | Giờ kết thúc khám | 16.1 | 2025-09-04 16:31:00 |
| `diagnosis_group` | chuỗi | Nhóm chẩn đoán chính | 16.1 | Cúm |
| `is_follow_up` | số nguyên | 1 = tái khám cùng chuyên khoa | 0.0 | 0 |

## `service_catalog`

Danh mục dịch vụ

- Khóa chính: `service_code`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `service_code` | chuỗi | Mã DV | 0.0 | KHAM |
| `service_name` | chuỗi | Tên | 0.0 | Phí khám chuyên khoa |
| `service_type` | chuỗi | Loại | 0.0 | Khám |
| `list_price_2025` | số thực | Giá niêm yết 2025 | 3.4 | 120000 |
| `specialties` | chuỗi | Chuyên khoa thường chỉ định (* = tất cả) | 0.0 | * |
| `unit_cost` | số thực | Chi phí trực tiếp/lần | 3.4 | 42000 |

## `visit_services`

Dịch vụ phát sinh trong lượt khám (dòng hóa đơn)

- Khóa chính: `appointment_id, service_code`
- Khóa ngoại: `appointment_id` → `appointments.appointment_id`, `service_code` → `service_catalog.service_code`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `appointment_id` | chuỗi | Lượt khám | 0.0 | LH0000002 |
| `service_code` | chuỗi | Mã DV | 0.0 | KHAM |
| `quantity` | số nguyên | Số lần | 0.0 | 1 |
| `unit_price` | số thực | Đơn giá thực tế | 0.0 | 130000 |
| `amount` | số thực | Thành tiền | 0.0 | 130000 |
| `payer` | chuỗi | Bên chi trả | 0.0 | Bệnh nhân tự trả |

## `insurance_claims`

Hồ sơ đòi bồi thường bảo hiểm tư nhân

- Khóa chính: `claim_id`
- Khóa ngoại: `appointment_id` → `appointments.appointment_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `claim_id` | chuỗi | Mã hồ sơ | 0.0 | BH000001 |
| `appointment_id` | chuỗi | Lượt khám | 0.0 | LH0000013 |
| `insurer` | chuỗi | Công ty bảo hiểm | 0.0 | PVI |
| `claim_amount` | số thực | Số tiền đề nghị | 0.0 | 545000 |
| `submitted_date` | ngày | Ngày nộp hồ sơ | 0.0 | 2023-01-04 |
| `claim_status` | chuỗi | Trạng thái | 0.0 | Đã thanh toán |
| `reject_reason` | chuỗi | Lý do từ chối | 86.4 | Thiếu chứng từ gốc |
| `paid_amount` | số thực | Số tiền được trả | 0.0 | 477000 |
| `paid_date` | ngày | Ngày nhận tiền | 18.6 | 2023-01-31 |

## `patient_surveys`

Khảo sát mức độ hài lòng (NPS) sau khám

- Khóa chính: `survey_id`
- Khóa ngoại: `appointment_id` → `appointments.appointment_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `survey_id` | chuỗi | Mã khảo sát | 0.0 | KS000001 |
| `appointment_id` | chuỗi | Lượt khám | 0.0 | LH0000007 |
| `survey_date` | ngày | Ngày | 0.0 | 2023-01-02 |
| `nps_score` | số nguyên | Điểm 0–10: khả năng giới thiệu cho người thân | 0.0 | 8 |
| `comment` | chuỗi | Ý kiến | 0.0 | Đặt lịch qua Zalo tiện lợi |

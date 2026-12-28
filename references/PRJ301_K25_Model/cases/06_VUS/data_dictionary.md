# Từ điển dữ liệu – VUS (10 cơ sở thí điểm – giả định)

Ngành: **Giáo dục – chuỗi trung tâm Anh ngữ**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `centers` | 10 | 5 | Trung tâm |
| `courses` | 16 | 9 | Khóa học/cấp độ |
| `teachers` | 221 | 8 | Giáo viên (gồm người đã nghỉ) |
| `classes` | 4,434 | 8 | Lớp học đã mở |
| `students` | 38,109 | 9 | Học viên (dữ liệu giả lập) |
| `leads` | 320,110 | 11 | Khách hàng tiềm năng trong CRM |
| `marketing_spend_monthly` | 1,440 | 4 | Chi phí marketing theo tháng, kênh, trung tâm |
| `enrollments` | 52,710 | 12 | Ghi danh (1 học viên – 1 lớp) |
| `payments` | 92,697 | 7 | Lịch thu & thực thu học phí |
| `attendance` | 1,577,817 | 4 | Điểm danh từng buổi học |
| `assessments` | 137,818 | 5 | Điểm kiểm tra đầu vào, giữa khóa, cuối khóa |
| `course_surveys` | 23,010 | 6 | Khảo sát phụ huynh/học viên giữa khóa |

## `centers`

Trung tâm

- Khóa chính: `center_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `center_id` | chuỗi | Mã trung tâm | 0.0 | TT01 |
| `center_name` | chuỗi | Tên | 0.0 | VUS Phú Nhuận |
| `city` | chuỗi | Tỉnh/thành | 0.0 | TP. Hồ Chí Minh |
| `open_date` | ngày | Ngày mở | 0.0 | 2018-06-01 |
| `classrooms` | số nguyên | Số phòng học | 0.0 | 14 |

## `courses`

Khóa học/cấp độ

- Khóa chính: `course_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `course_id` | chuỗi | Mã khóa | 0.0 | KH01 |
| `program` | chuỗi | Chương trình | 0.0 | Tiếng Anh Thiếu nhi |
| `level_name` | chuỗi | Cấp độ | 0.0 | Starters 1 |
| `level_order` | số nguyên | Thứ tự cấp độ | 0.0 | 1 |
| `total_sessions` | số nguyên | Tổng số buổi | 0.0 | 36 |
| `sessions_per_week` | số nguyên | Buổi/tuần | 0.0 | 2 |
| `minutes_per_session` | số nguyên | Phút/buổi | 0.0 | 90 |
| `tuition_vnd` | số thực | Học phí niêm yết 2025 | 0.0 | 7200000 |
| `target_age` | chuỗi | Độ tuổi | 0.0 | 6–11 |

## `teachers`

Giáo viên (gồm người đã nghỉ)

- Khóa chính: `teacher_id`
- Khóa ngoại: `center_id` → `centers.center_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `teacher_id` | chuỗi | Mã GV | 0.0 | GV001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Grace Lee |
| `center_id` | chuỗi | Trung tâm | 0.0 | TT01 |
| `teacher_type` | chuỗi | Loại GV | 0.0 | Giáo viên bản ngữ |
| `hire_date` | ngày | Ngày vào | 0.0 | 2018-07-14 |
| `termination_date` | ngày | Ngày nghỉ | 32.6 | 2019-02-06 |
| `certification` | chuỗi | Chứng chỉ | 0.0 | TESOL |
| `hourly_rate_vnd` | số thực | Thù lao/giờ | 0.0 | 650000 |

## `classes`

Lớp học đã mở

- Khóa chính: `class_id`
- Khóa ngoại: `center_id` → `centers.center_id`, `course_id` → `courses.course_id`, `teacher_id` → `teachers.teacher_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `class_id` | chuỗi | Mã lớp | 0.0 | L00001 |
| `center_id` | chuỗi | Trung tâm | 0.0 | TT01 |
| `course_id` | chuỗi | Khóa | 0.0 | KH02 |
| `start_date` | ngày | Khai giảng | 0.0 | 2022-05-30 |
| `end_date` | ngày | Kết thúc dự kiến | 0.0 | 2022-09-30 |
| `schedule` | chuỗi | Lịch học | 0.0 | T3-T5 17:45 |
| `max_capacity` | số nguyên | Sĩ số tối đa | 0.0 | 15 |
| `teacher_id` | chuỗi | GV chính | 0.0 | GV024 |

## `students`

Học viên (dữ liệu giả lập)

- Khóa chính: `student_id`
- Khóa ngoại: `home_center_id` → `centers.center_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `student_id` | chuỗi | Mã HV | 0.0 | HV000001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Hoàng Tuấn Khang |
| `gender` | chuỗi | Giới tính | 0.0 | Nam |
| `birth_date` | ngày | Ngày sinh | 0.0 | 2016-03-24 |
| `school_or_work` | chuỗi | Trường/nơi làm việc | 9.9 | THCS Lê Quý Đôn |
| `contact_name` | chuỗi | Người liên hệ (phụ huynh nếu HV dưới 18) | 0.0 | Hoàng Đức Hải |
| `contact_phone` | chuỗi | SĐT liên hệ | 0.0 | 0378117896 |
| `home_center_id` | chuỗi | Trung tâm | 0.0 | TT01 |
| `first_enroll_date` | ngày | Ngày học đầu tiên | 0.0 | 2022-05-30 |

## `leads`

Khách hàng tiềm năng trong CRM

- Khóa chính: `lead_id`
- Khóa ngoại: `center_id` → `centers.center_id`, `converted_student_id` → `students.student_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `lead_id` | chuỗi | Mã lead | 0.0 | LD0000001 |
| `created_datetime` | ngày giờ | Thời điểm tạo | 0.0 | 2023-01-01 07:14:41 |
| `source` | chuỗi | Nguồn | 0.0 | Sự kiện tại trường học |
| `center_id` | chuỗi | Trung tâm quan tâm | 0.0 | TT06 |
| `program_interest` | chuỗi | Chương trình quan tâm | 0.0 | Tiếng Anh Thiếu nhi |
| `contact_phone` | chuỗi | SĐT | 0.0 | 0772788500 |
| `consultant_id` | chuỗi | Tư vấn viên phụ trách | 0.0 | TV062 |
| `first_contact_datetime` | ngày giờ | Lần liên hệ đầu tiên | 11.0 | 2023-01-01 07:52:24 |
| `stage` | chuỗi | Giai đoạn hiện tại | 0.0 | Đã liên hệ |
| `lost_reason` | chuỗi | Lý do không đăng ký | 9.2 | Xa nhà |
| `converted_student_id` | chuỗi | Mã HV nếu đã đăng ký | 91.1 | HV009425 |

## `marketing_spend_monthly`

Chi phí marketing theo tháng, kênh, trung tâm

- Khóa chính: `month, channel, center_id`
- Khóa ngoại: `center_id` → `centers.center_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `month` | chuỗi | Tháng | 0.0 | 2023-01 |
| `channel` | chuỗi | Kênh | 0.0 | Facebook Ads |
| `center_id` | chuỗi | Trung tâm | 0.0 | TT01 |
| `spend_vnd` | số thực | Chi phí | 0.0 | 23955000 |

## `enrollments`

Ghi danh (1 học viên – 1 lớp)

- Khóa chính: `enrollment_id`
- Khóa ngoại: `student_id` → `students.student_id`, `class_id` → `classes.class_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `enrollment_id` | chuỗi | Mã ghi danh | 0.0 | DK004230 |
| `student_id` | chuỗi | HV | 0.0 | HV004230 |
| `class_id` | chuỗi | Lớp | 0.0 | L00353 |
| `enroll_date` | ngày | Ngày đăng ký | 0.0 | 2022-07-21 |
| `is_renewal` | số nguyên | 1 = học viên cũ học tiếp cấp độ sau | 0.0 | 0 |
| `list_tuition_vnd` | số thực | Học phí niêm yết | 0.0 | 6100000 |
| `discount_pct` | số thực | % giảm | 0.0 | 0 |
| `discount_reason` | chuỗi | Lý do giảm | 0.0 | Không |
| `amount_due_vnd` | số thực | Phải thu | 0.0 | 6100000 |
| `payment_plan` | chuỗi | Hình thức thanh toán | 0.0 | Trả một lần |
| `status` | chuỗi | Trạng thái | 0.0 | Hoàn thành |
| `dropout_date` | ngày | Ngày nghỉ học (nếu bỏ) | 82.9 | 2024-10-31 |

## `payments`

Lịch thu & thực thu học phí

- Khóa chính: `payment_id`
- Khóa ngoại: `enrollment_id` → `enrollments.enrollment_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `payment_id` | chuỗi | Mã | 0.0 | TT0000001 |
| `enrollment_id` | chuỗi | Ghi danh | 0.0 | DK000047 |
| `installment_no` | số nguyên | Kỳ | 0.0 | 1 |
| `due_date` | ngày | Hạn thanh toán | 0.0 | 2022-05-10 |
| `amount_vnd` | số thực | Số tiền | 0.0 | 5439000 |
| `paid_date` | ngày | Ngày thanh toán (trống = chưa trả) | 1.0 | 2022-05-10 |
| `method` | chuỗi | Phương thức | 1.0 | Chuyển khoản |

## `attendance`

Điểm danh từng buổi học

- Khóa chính: `enrollment_id, session_no`
- Khóa ngoại: `enrollment_id` → `enrollments.enrollment_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `enrollment_id` | chuỗi | Ghi danh | 0.0 | DK000001 |
| `session_no` | số nguyên | Buổi số | 0.0 | 1 |
| `session_date` | ngày | Ngày học | 0.0 | 2022-05-30 |
| `status` | chuỗi | Tình trạng | 0.0 | Đi muộn |

## `assessments`

Điểm kiểm tra đầu vào, giữa khóa, cuối khóa

- Khóa chính: `enrollment_id, test_type`
- Khóa ngoại: `enrollment_id` → `enrollments.enrollment_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `enrollment_id` | chuỗi | Ghi danh | 0.0 | DK000001 |
| `test_type` | chuỗi | Loại bài | 0.0 | Đầu vào |
| `test_date` | ngày | Ngày | 0.0 | 2022-05-13 |
| `score` | số thực | Điểm | 0.0 | 73.0 |
| `score_scale` | chuỗi | Thang điểm | 0.0 | Thang 100 |

## `course_surveys`

Khảo sát phụ huynh/học viên giữa khóa

- Khóa chính: `enrollment_id`
- Khóa ngoại: `enrollment_id` → `enrollments.enrollment_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `enrollment_id` | chuỗi | Ghi danh | 0.0 | DK000001 |
| `survey_date` | ngày | Ngày | 0.0 | 2022-07-30 |
| `teacher_rating` | số nguyên | Đánh giá GV 1–5 | 0.0 | 5 |
| `facility_rating` | số nguyên | Cơ sở vật chất 1–5 | 0.0 | 4 |
| `would_recommend` | chuỗi | Sẵn sàng giới thiệu | 0.0 | Có |
| `comment` | chuỗi | Ý kiến | 0.0 | Trợ giảng hỗ trợ tốt. Tiến bộ rõ rệt về … |

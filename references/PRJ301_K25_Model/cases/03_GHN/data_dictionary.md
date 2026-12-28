# Từ điển dữ liệu – Giao Hàng Nhanh – GHN (khu vực thí điểm – giả định)

Ngành: **Logistics – giao hàng chặng cuối (last-mile) cho shop online**  ·  Giai đoạn dữ liệu: 2023-01-01 → 2025-12-31  ·  Định dạng: CSV, mã hóa UTF-8 (có BOM), phân tách bằng dấu phẩy

> Dữ liệu được trích xuất **nguyên trạng** từ nhiều hệ thống của doanh nghiệp và **chưa được làm sạch**. Một số cột có thể có giá trị thiếu, sai định dạng, viết không thống nhất, trùng lặp hoặc bất thường. Cột "% trống" và "Ví dụ" được tính tự động từ dữ liệu.

## Danh sách bảng

| Bảng | Số dòng | Số cột | Mô tả |
|---|---:|---:|---|
| `hubs` | 31 | 7 | Trung tâm phân loại & bưu cục |
| `drivers` | 844 | 8 | Tài xế/bưu tá giao hàng (gồm cả người đã nghỉ) |
| `merchants` | 2,600 | 8 | Khách hàng doanh nghiệp/shop gửi hàng |
| `shipments` | 373,103 | 18 | Vận đơn (mỗi dòng 1 kiện hàng) |
| `delivery_attempts` | 460,157 | 6 | Mỗi lần tài xế đi giao (1 vận đơn có thể giao tối đa 3 lần) |
| `cod_remittance` | 192,238 | 6 | Đối soát tiền thu hộ (COD) theo tài xế theo ngày |
| `complaints` | 9,859 | 9 | Khiếu nại của shop/người nhận |
| `hub_monthly_costs` | 1,116 | 9 | Chi phí vận hành bưu cục theo tháng (từ kế toán) |

## `hubs`

Trung tâm phân loại & bưu cục

- Khóa chính: `hub_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `hub_id` | chuỗi | Mã bưu cục | 0.0 | HCM01 |
| `hub_name` | chuỗi | Tên | 0.0 | Trung tâm phân loại Tân Phú |
| `province` | chuỗi | Tỉnh/thành | 0.0 | TP. Hồ Chí Minh |
| `hub_type` | chuỗi | Loại | 0.0 | Trung tâm phân loại |
| `open_date` | ngày | Ngày hoạt động | 0.0 | 2019-01-01 |
| `region` | chuỗi | Miền | 0.0 | Miền Nam |
| `capacity_per_day` | số nguyên | Công suất thiết kế (đơn/ngày) | 0.0 | 40000 |

## `drivers`

Tài xế/bưu tá giao hàng (gồm cả người đã nghỉ)

- Khóa chính: `driver_id`
- Khóa ngoại: `hub_id` → `hubs.hub_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `driver_id` | chuỗi | Mã tài xế | 0.0 | TX0001 |
| `full_name` | chuỗi | Họ tên | 0.0 | Huỳnh Ngọc Thảo |
| `hub_id` | chuỗi | Bưu cục trực thuộc | 0.0 | HCM02 |
| `vehicle_type` | chuỗi | Phương tiện | 0.0 | Xe máy |
| `contract_type` | chuỗi | Loại hợp đồng | 0.0 | Cộng tác viên |
| `hire_date` | ngày | Ngày vào | 0.0 | 2021-03-24 |
| `termination_date` | ngày | Ngày nghỉ | 28.9 | 2021-12-23 |
| `phone` | chuỗi | SĐT | 0.0 | 0765275964 |

## `merchants`

Khách hàng doanh nghiệp/shop gửi hàng

- Khóa chính: `merchant_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `merchant_id` | chuỗi | Mã khách hàng | 0.0 | KH00001 |
| `merchant_name` | chuỗi | Tên shop/công ty | 0.0 | Nhà Hoa Kids |
| `industry` | chuỗi | Ngành hàng | 0.0 | Gia dụng |
| `province` | chuỗi | Tỉnh/thành lấy hàng | 0.0 | TP. Hồ Chí Minh |
| `tier` | chuỗi | Phân hạng khách | 0.0 | Key Account |
| `contract_date` | ngày | Ngày ký hợp đồng | 0.0 | 2020-08-01 |
| `price_plan` | chuỗi | Bảng giá áp dụng | 0.0 | Bảng giá KA (chiết khấu 15%) |
| `sales_owner` | chuỗi | Nhân viên kinh doanh phụ trách | 0.0 | Phạm Minh Tuấn |

## `shipments`

Vận đơn (mỗi dòng 1 kiện hàng)

- Khóa chính: `shipment_id`
- Khóa ngoại: `merchant_id` → `merchants.merchant_id`, `dest_hub_id` → `hubs.hub_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `shipment_id` | chuỗi | Mã vận đơn | 0.0 | TC00120552 |
| `merchant_id` | chuỗi | Shop gửi | 0.0 | KH01011 |
| `created_datetime` | ngày giờ | Thời điểm tạo đơn | 0.0 | 2024-03-04 12:20:43 |
| `pickup_province` | chuỗi | Tỉnh lấy hàng | 0.0 | TP. Hồ Chí Minh |
| `dest_province` | chuỗi | Tỉnh nhận | 0.0 | TP. Hồ Chí Minh |
| `dest_hub_id` | chuỗi | Bưu cục phát | 0.0 | HCM03 |
| `dest_area_type` | chuỗi | Khu vực nhận | 2.0 | Nội thành |
| `zone` | chuỗi | Vùng cước | 0.0 | Nội tỉnh |
| `service_type` | chuỗi | Gói dịch vụ | 0.0 | Tiết kiệm |
| `declared_weight_g` | số thực | Khối lượng shop khai báo (gram) | 0.0 | 2710 |
| `actual_weight_g` | số thực | Khối lượng cân lại tại TT phân loại (gram, trống = không cân) | 30.0 | 2760 |
| `cod_amount` | số thực | Tiền thu hộ (VNĐ) | 0.0 | 170000 |
| `shipping_fee` | số thực | Cước vận chuyển tính cho shop (VNĐ) | 0.0 | 23100 |
| `insurance_fee` | số thực | Phí bảo hiểm | 0.0 | 0 |
| `return_fee` | số thực | Phí hoàn hàng | 0.0 | 0 |
| `promised_date` | ngày | Ngày cam kết giao | 0.0 | 2024-03-07 |
| `final_status` | chuỗi | Trạng thái cuối | 0.0 | Giao thành công |
| `delivered_datetime` | ngày giờ | Thời điểm giao thành công | 3.2 | 2024-03-07 10:09:27 |

## `delivery_attempts`

Mỗi lần tài xế đi giao (1 vận đơn có thể giao tối đa 3 lần)

- Khóa chính: `attempt_id`
- Khóa ngoại: `shipment_id` → `shipments.shipment_id`, `driver_id` → `drivers.driver_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `attempt_id` | chuỗi | Mã lượt giao | 0.0 | LG00000001 |
| `shipment_id` | chuỗi | Vận đơn | 0.0 | TC00000116 |
| `attempt_no` | số nguyên | Lần giao thứ | 0.0 | 1 |
| `attempt_datetime` | ngày giờ | Thời điểm | 0.0 | 2023-01-01 08:58:47 |
| `driver_id` | chuỗi | Tài xế | 0.4 | TX0304 |
| `result` | chuỗi | Kết quả | 0.0 | Giao thành công |

## `cod_remittance`

Đối soát tiền thu hộ (COD) theo tài xế theo ngày

- Khóa chính: `driver_id, collected_date`
- Khóa ngoại: `driver_id` → `drivers.driver_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `driver_id` | chuỗi | Tài xế | 0.0 | TX0001 |
| `collected_date` | ngày | Ngày thu | 0.0 | 2023-04-03 |
| `cod_orders` | số nguyên | Số đơn COD đã giao | 0.0 | 1 |
| `cod_collected_vnd` | số thực | Tiền COD theo hệ thống | 0.0 | 155000 |
| `remitted_date` | ngày | Ngày nộp về bưu cục | 0.0 | 2023-04-03 |
| `remitted_amount_vnd` | số thực | Số tiền đã nộp | 0.0 | 155000 |

## `complaints`

Khiếu nại của shop/người nhận

- Khóa chính: `ticket_id`
- Khóa ngoại: `shipment_id` → `shipments.shipment_id`, `merchant_id` → `merchants.merchant_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `ticket_id` | chuỗi | Mã ticket | 0.0 | KN000013 |
| `shipment_id` | chuỗi | Vận đơn | 0.0 | TC00000429 |
| `merchant_id` | chuỗi | Shop | 0.0 | KH00002 |
| `created_date` | ngày | Ngày tạo | 0.0 | 2023-01-04 |
| `complaint_type` | chuỗi | Loại khiếu nại | 0.0 | Hàng hư hỏng/móp méo |
| `channel` | chuỗi | Kênh tiếp nhận | 0.0 | Zalo OA |
| `resolution_days` | số thực | Số ngày xử lý | 0.0 | 0.5 |
| `compensation_vnd` | số thực | Tiền bồi thường | 0.0 | 70000 |
| `status` | chuỗi | Trạng thái | 0.0 | Đã đóng |

## `hub_monthly_costs`

Chi phí vận hành bưu cục theo tháng (từ kế toán)

- Khóa chính: `hub_id, month`
- Khóa ngoại: `hub_id` → `hubs.hub_id`

| Cột | Kiểu | Mô tả | % trống | Ví dụ |
|---|---|---|---:|---|
| `hub_id` | chuỗi | Bưu cục | 0.0 | HCM01 |
| `month` | chuỗi | Tháng (YYYY-MM) | 0.0 | 2023-01 |
| `active_drivers` | số nguyên | Số tài xế đang làm | 0.0 | 0 |
| `delivery_attempts` | số nguyên | Số lượt giao | 0.0 | 0 |
| `driver_salary_vnd` | số thực | Lương tài xế | 0.0 | 0 |
| `overtime_hours` | số thực | Giờ tăng ca | 0.0 | 0 |
| `overtime_cost_vnd` | số thực | Chi phí tăng ca | 0.0 | 0 |
| `fuel_cost_vnd` | số thực | Nhiên liệu | 1.1 | 0 |
| `rent_utilities_vnd` | số thực | Mặt bằng & tiện ích | 0.0 | 450000000 |

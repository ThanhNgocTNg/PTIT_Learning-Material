# Từ điển Dữ liệu (Data Dictionary) — PREP (`PRJ101`)

- **Phạm vi giả định:** Phễu tiếp thị & tư vấn tuyển sinh trực tuyến cho 3 dòng sản phẩm lộ trình: Luyện thi IELTS, TOEIC và Tiếng Anh Giao tiếp (từ quảng cáo/bài test đầu vào miễn phí -> Đội Tư vấn tuyển sinh EC gọi/chat -> Đăng ký gói học -> Tái tục nâng band)
- **Giai đoạn dữ liệu:** `01/01/2024 – 31/12/2025` (24 tháng)
- **Định dạng tệp:** `CSV`, mã hóa `UTF-8 (có BOM)` — mở trực tiếp tiếng Việt có dấu trên Excel, Google Sheets và Lark Sheet.
- **Tổng quy mô:** **8 bảng — `73.571` dòng** *(dữ liệu trích xuất thô chưa làm sạch. có chứa các lỗi chất lượng dữ liệu thực tế để đội tư vấn kiểm toán ở Buổi 4)*.

## 1. Tổng quan 8 Bảng Dữ liệu

| STT | Tên tệp CSV | Số dòng gốc | Số cột | Vai trò trong Phễu Marketing – Bán hàng – Hậu mãi |
| :---: | :--- | ---: | :---: | :--- |
| 1 | `products_catalog.csv` | 48 | 7 | Danh mục sản phẩm / gói giải pháp, giá niêm yết và giá vốn |
| 2 | `marketing_campaigns.csv` | 30 | 9 | Chiến dịch Digital Marketing, kênh nguồn, ngân sách, lượt hiển thị & nhấp chuột |
| 3 | `sales_team_or_stores.csv` | 24 | 7 | Danh sách điểm bán / chuyên viên tư vấn bán hàng, ca trực và ghi chú phương pháp |
| 4 | `customers.csv` | 11.410 | 10 | Hồ sơ khách hàng, phân khúc, tỉnh/thành, kênh thu hút đầu tiên và thông tin liên hệ |
| 5 | `leads_and_consultations.csv` | 13.500 | 10 | Nhật ký Lead & phiên tư vấn bán hàng (thời gian phản hồi, lý do từ chối, kết quả chốt) |
| 6 | `orders.csv` | 16.670 | 14 | Bảng giao dịch đơn hàng / hợp đồng tổng hợp đa kênh (Header) |
| 7 | `order_items.csv` | 26.776 | 8 | Bảng chi tiết từng dòng sản phẩm, kích cỡ/tùy chọn và mã lô trong đơn hàng (Line Items) |
| 8 | `aftersales_reviews.csv` | 5.113 | 8 | Dữ liệu đánh giá sao, yêu cầu đổi trả/hoàn phí sau bán và bình luận tiếng Việt tự nhiên |

## 2. Mô tả Chi tiết Từng Bảng & Tỷ lệ Trống Thực tế

### Bảng `products_catalog.csv` (48 dòng × 7 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `product_id` | 0.0% | `PRP_CRS_001` | Khóa định danh / Liên kết bảng |
| `product_name` | 0.0% | `Lộ Trình IELTS Từ Mất Gốc Lên 6.5+ Toàn Diện ...` | Thuộc tính phân tích phễu / văn bản |
| `category` | 0.0% | `Lộ trình IELTS dài hạn` | Thuộc tính phân tích phễu / văn bản |
| `spec_or_segment_note` | 0.0% | `36 tuần` | Thuộc tính phân tích phễu / văn bản |
| `list_price_vnd` | 0.0% | `8900000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `unit_cost_vnd` | 4.2% | `2450000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `active_from` | 0.0% | `2024-01-01` | Thuộc tính phân tích phễu / văn bản |

### Bảng `marketing_campaigns.csv` (30 dòng × 9 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `campaign_id` | 0.0% | `CMP_06_01` | Khóa định danh / Liên kết bảng |
| `campaign_name` | 0.0% | `Làm Bài Test Đầu vào Miễn phí trên Web - Đợt 1` | Thuộc tính phân tích phễu / văn bản |
| `source_channel` | 0.0% | `Làm Bài Test Đầu vào Miễn phí trên Web` | Thuộc tính phân tích phễu / văn bản |
| `funnel_stage` | 0.0% | `MOFU - Cân nhắc` | Thuộc tính phân tích phễu / văn bản |
| `promo_code` | 0.0% | `PROMO_06_01` | Thuộc tính phân tích phễu / văn bản |
| `start_month` | 0.0% | `2024-01` | Thuộc tính phân tích phễu / văn bản |
| `spend_vnd` | 0.0% | `90000000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `impressions` | 0.0% | `983372` | Thuộc tính phân tích phễu / văn bản |
| `clicks` | 0.0% | `18911` | Thuộc tính phân tích phễu / văn bản |

### Bảng `sales_team_or_stores.csv` (24 dòng × 7 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `rep_or_unit_id` | 0.0% | `UNIT_06_01` | Khóa định danh / Liên kết bảng |
| `unit_or_rep_name` | 0.0% | `Đội/Điểm bán PREP #01 (Đỗ Thị An)` | Thuộc tính phân tích phễu / văn bản |
| `city` | 0.0% | `TP. Hồ Chí Minh` | Thuộc tính phân tích phễu / văn bản |
| `region` | 0.0% | `Miền Nam` | Thuộc tính phân tích phễu / văn bản |
| `shift_group` | 0.0% | `Ca hành chính (08h-18h)` | Thuộc tính phân tích phễu / văn bản |
| `tenure_months` | 0.0% | `25` | Thuộc tính phân tích phễu / văn bản |
| `sales_approach_note` | 0.0% | `Kịch bản SPIN & Upsell chuẩn` | Thuộc tính phân tích phễu / văn bản |

### Bảng `customers.csv` (11.410 dòng × 10 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `customer_id` | 0.0% | `CUS_06_00001` | Khóa định danh / Liên kết bảng |
| `full_name` | 0.0% | `Trần Thị Ngân` | Thông tin PII — bắt buộc khử định danh trước khi đưa lên AI |
| `phone` | 0.0% | `0971.786.597` | Thông tin PII — bắt buộc khử định danh trước khi đưa lên AI |
| `email` | 11.5% | `khachhang1@example.vn` | Thông tin PII — bắt buộc khử định danh trước khi đưa lên AI |
| `province` | 2.0% | `Hà Nội` | Thuộc tính phân tích phễu / văn bản |
| `customer_segment` | 0.0% | `Gia đình trẻ` | Thuộc tính phân tích phễu / văn bản |
| `first_campaign_id` | 0.0% | `CMP_06_15` | Khóa định danh / Liên kết bảng |
| `acquisition_source` | 0.0% | `Học viên cũ giới thiệu` | Thuộc tính phân tích phễu / văn bản |
| `signup_date` | 0.0% | `01/06/2024` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `birth_year` | 0.0% | `1995` | Thuộc tính phân tích phễu / văn bản |

### Bảng `leads_and_consultations.csv` (13.500 dòng × 10 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `consultation_id` | 0.0% | `LEAD_06_00001` | Khóa định danh / Liên kết bảng |
| `customer_id` | 0.0% | `CUS_06_00014` | Khóa định danh / Liên kết bảng |
| `rep_or_unit_id` | 0.0% | `UNIT_06_08` | Khóa định danh / Liên kết bảng |
| `campaign_id` | 0.0% | `CMP_06_24` | Khóa định danh / Liên kết bảng |
| `contact_date` | 0.0% | `2025-03-06` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `contact_hour` | 0.0% | `14` | Thuộc tính phân tích phễu / văn bản |
| `device_or_touchpoint` | 0.0% | `Zalo/Inbox Chat` | Thuộc tính phân tích phễu / văn bản |
| `first_reply_minutes` | 0.0% | `4` | Thuộc tính phân tích phễu / văn bản |
| `objection_or_topic` | 0.0% | `Băn khoăn bài nói và bài viết học online được...` | Thuộc tính phân tích phễu / văn bản |
| `consultation_outcome` | 0.0% | `Chưa chốt - Rơi phễu` | Thuộc tính phân tích phễu / văn bản |

### Bảng `orders.csv` (16.670 dòng × 14 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `order_id` | 0.0% | `ORD_06_00001` | Khóa định danh / Liên kết bảng |
| `customer_id` | 0.0% | `CUS_06_00040` | Khóa định danh / Liên kết bảng |
| `consultation_id` | 84.2% | `LEAD_06_00003` | Khóa định danh / Liên kết bảng |
| `rep_or_unit_id` | 0.0% | `UNIT_06_22` | Khóa định danh / Liên kết bảng |
| `sales_channel` | 0.0% | `Tái tục Nâng cấp từ Tài khoản Học viên cũ` | Thuộc tính phân tích phễu / văn bản |
| `platform` | 0.0% | `Desktop Web` | Thuộc tính phân tích phễu / văn bản |
| `order_date` | 0.0% | `2025-11-07` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `completed_date` | 5.2% | `2025-11-08` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `voucher_code` | 73.5% | `PROMO_06_02` | Thuộc tính phân tích phễu / văn bản |
| `gross_amount_vnd` | 0.0% | `15800000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `discount_amount_vnd` | 0.0% | `0` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `channel_and_ship_fee_vnd` | 0.0% | `316000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `net_revenue_vnd` | 0.3% | `15800000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `order_status` | 0.0% | `Hoàn tất` | Thuộc tính phân tích phễu / văn bản |

### Bảng `order_items.csv` (26.776 dòng × 8 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `order_item_id` | 0.0% | `ITEM_06_000001` | Khóa định danh / Liên kết bảng |
| `order_id` | 0.0% | `ORD_06_00001` | Khóa định danh / Liên kết bảng |
| `product_id` | 0.0% | `PRP_CRS_033` | Khóa định danh / Liên kết bảng |
| `size_or_option` | 0.0% | `Tiêu chuẩn` | Thuộc tính phân tích phễu / văn bản |
| `batch_or_version` | 0.0% | `BATCH_2025_V2` | Thuộc tính phân tích phễu / văn bản |
| `quantity` | 0.0% | `1` | Thuộc tính phân tích phễu / văn bản |
| `unit_price_vnd` | 0.0% | `8900000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `line_subtotal_vnd` | 0.0% | `8900000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |

### Bảng `aftersales_reviews.csv` (5.113 dòng × 8 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `feedback_id` | 0.0% | `FB_06_00001` | Khóa định danh / Liên kết bảng |
| `order_id` | 0.0% | `ORD_06_00002` | Khóa định danh / Liên kết bảng |
| `customer_id` | 0.0% | `CUS_06_00079` | Khóa định danh / Liên kết bảng |
| `feedback_date` | 0.0% | `2025-04-20` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `star_rating` | 0.0% | `2` | Thuộc tính phân tích phễu / văn bản |
| `aftersales_action` | 0.0% | `Yêu cầu đổi trả / Hoàn phí` | Thuộc tính phân tích phễu / văn bản |
| `return_or_support_cost_vnd` | 0.0% | `45000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `customer_verbatim_comment` | 0.0% | `Làm bài kiểm tra đầu vào trên điện thoại đến ...` | Thuộc tính phân tích phễu / văn bản |

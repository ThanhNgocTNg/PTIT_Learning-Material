# Từ điển Dữ liệu (Data Dictionary) — PNJ (`PRJ101`)

- **Phạm vi giả định:** Mảng Trang sức Vàng thời trang 18K/14K, Trang sức Kim cương & Quà tặng dịp kỷ niệm tại 10 trung tâm kim hoàn thí điểm kết hợp kênh Tư vấn Đặt lịch hẹn Online (Website, Facebook/Zalo, E-commerce)
- **Giai đoạn dữ liệu:** `01/01/2024 – 31/12/2025` (24 tháng)
- **Định dạng tệp:** `CSV`, mã hóa `UTF-8 (có BOM)` — mở trực tiếp tiếng Việt có dấu trên Excel, Google Sheets và Lark Sheet.
- **Tổng quy mô:** **8 bảng — `73.449` dòng** *(dữ liệu trích xuất thô chưa làm sạch. có chứa các lỗi chất lượng dữ liệu thực tế để đội tư vấn kiểm toán ở Buổi 4)*.

## 1. Tổng quan 8 Bảng Dữ liệu

| STT | Tên tệp CSV | Số dòng gốc | Số cột | Vai trò trong Phễu Marketing – Bán hàng – Hậu mãi |
| :---: | :--- | ---: | :---: | :--- |
| 1 | `products_catalog.csv` | 48 | 7 | Danh mục sản phẩm / gói giải pháp, giá niêm yết và giá vốn |
| 2 | `marketing_campaigns.csv` | 30 | 9 | Chiến dịch Digital Marketing, kênh nguồn, ngân sách, lượt hiển thị & nhấp chuột |
| 3 | `sales_team_or_stores.csv` | 24 | 7 | Danh sách điểm bán / chuyên viên tư vấn bán hàng, ca trực và ghi chú phương pháp |
| 4 | `customers.csv` | 11.410 | 10 | Hồ sơ khách hàng, phân khúc, tỉnh/thành, kênh thu hút đầu tiên và thông tin liên hệ |
| 5 | `leads_and_consultations.csv` | 13.500 | 10 | Nhật ký Lead & phiên tư vấn bán hàng (thời gian phản hồi, lý do từ chối, kết quả chốt) |
| 6 | `orders.csv` | 16.670 | 14 | Bảng giao dịch đơn hàng / hợp đồng tổng hợp đa kênh (Header) |
| 7 | `order_items.csv` | 26.510 | 8 | Bảng chi tiết từng dòng sản phẩm, kích cỡ/tùy chọn và mã lô trong đơn hàng (Line Items) |
| 8 | `aftersales_reviews.csv` | 5.257 | 8 | Dữ liệu đánh giá sao, yêu cầu đổi trả/hoàn phí sau bán và bình luận tiếng Việt tự nhiên |

## 2. Mô tả Chi tiết Từng Bảng & Tỷ lệ Trống Thực tế

### Bảng `products_catalog.csv` (48 dòng × 7 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `product_id` | 0.0% | `PNJ_SKU_001` | Khóa định danh / Liên kết bảng |
| `product_name` | 0.0% | `Nhẫn Cầu Hôn Kim Cương GIA 4.5ly Vàng Trắng 1...` | Thuộc tính phân tích phễu / văn bản |
| `category` | 0.0% | `Trang sức Kim cương` | Thuộc tính phân tích phễu / văn bản |
| `spec_or_segment_note` | 0.0% | `Dịp Cầu hôn` | Thuộc tính phân tích phễu / văn bản |
| `list_price_vnd` | 0.0% | `28500000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `unit_cost_vnd` | 4.2% | `19400000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `active_from` | 0.0% | `2024-01-01` | Thuộc tính phân tích phễu / văn bản |

### Bảng `marketing_campaigns.csv` (30 dòng × 9 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `campaign_id` | 0.0% | `CMP_05_01` | Khóa định danh / Liên kết bảng |
| `campaign_name` | 0.0% | `Chiến dịch Đặt hẹn Mùa cưới / Lễ kỷ niệm - Đợt 1` | Thuộc tính phân tích phễu / văn bản |
| `source_channel` | 0.0% | `Chiến dịch Đặt hẹn Mùa cưới / Lễ kỷ niệm` | Thuộc tính phân tích phễu / văn bản |
| `funnel_stage` | 0.0% | `MOFU - Cân nhắc` | Thuộc tính phân tích phễu / văn bản |
| `promo_code` | 0.0% | `PROMO_05_01` | Thuộc tính phân tích phễu / văn bản |
| `start_month` | 0.0% | `2024-01` | Thuộc tính phân tích phễu / văn bản |
| `spend_vnd` | 0.0% | `92000000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `impressions` | 0.0% | `950105` | Thuộc tính phân tích phễu / văn bản |
| `clicks` | 0.0% | `20215` | Thuộc tính phân tích phễu / văn bản |

### Bảng `sales_team_or_stores.csv` (24 dòng × 7 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `rep_or_unit_id` | 0.0% | `UNIT_05_01` | Khóa định danh / Liên kết bảng |
| `unit_or_rep_name` | 0.0% | `Đội/Điểm bán PNJ #01 (Nguyễn Hải Dũng)` | Thuộc tính phân tích phễu / văn bản |
| `city` | 0.0% | `TP. Hồ Chí Minh` | Thuộc tính phân tích phễu / văn bản |
| `region` | 0.0% | `Miền Nam` | Thuộc tính phân tích phễu / văn bản |
| `shift_group` | 0.0% | `Ca hành chính (08h-18h)` | Thuộc tính phân tích phễu / văn bản |
| `tenure_months` | 0.0% | `14` | Thuộc tính phân tích phễu / văn bản |
| `sales_approach_note` | 0.0% | `Kịch bản SPIN & Upsell chuẩn` | Thuộc tính phân tích phễu / văn bản |

### Bảng `customers.csv` (11.410 dòng × 10 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `customer_id` | 0.0% | `CUS_05_00001` | Khóa định danh / Liên kết bảng |
| `full_name` | 0.0% | `Lê Tuấn Tú` | Thông tin PII — bắt buộc khử định danh trước khi đưa lên AI |
| `phone` | 0.0% | `0949205008` | Thông tin PII — bắt buộc khử định danh trước khi đưa lên AI |
| `email` | 11.6% | `khachhang1@example.vn` | Thông tin PII — bắt buộc khử định danh trước khi đưa lên AI |
| `province` | 2.1% | `Hải Phòng` | Thuộc tính phân tích phễu / văn bản |
| `customer_segment` | 0.0% | `Khách hàng VIP` | Thuộc tính phân tích phễu / văn bản |
| `first_campaign_id` | 0.0% | `CMP_05_08` | Khóa định danh / Liên kết bảng |
| `acquisition_source` | 0.0% | `Quảng cáo Facebook Đại trà quanh năm` | Thuộc tính phân tích phễu / văn bản |
| `signup_date` | 0.0% | `2025-06-27` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `birth_year` | 0.0% | `1986` | Thuộc tính phân tích phễu / văn bản |

### Bảng `leads_and_consultations.csv` (13.500 dòng × 10 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `consultation_id` | 0.0% | `LEAD_05_00001` | Khóa định danh / Liên kết bảng |
| `customer_id` | 0.0% | `CUS_05_00014` | Khóa định danh / Liên kết bảng |
| `rep_or_unit_id` | 0.0% | `UNIT_05_08` | Khóa định danh / Liên kết bảng |
| `campaign_id` | 0.0% | `CMP_05_10` | Khóa định danh / Liên kết bảng |
| `contact_date` | 0.0% | `2025-08-07` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `contact_hour` | 0.0% | `9` | Thuộc tính phân tích phễu / văn bản |
| `device_or_touchpoint` | 0.0% | `Hotline/Showroom` | Thuộc tính phân tích phễu / văn bản |
| `first_reply_minutes` | 0.0% | `6` | Thuộc tính phân tích phễu / văn bản |
| `objection_or_topic` | 0.0% | `Khách đồng ý chốt sau khi được giải đáp rõ lợ...` | Thuộc tính phân tích phễu / văn bản |
| `consultation_outcome` | 0.0% | `Chốt đơn thành công` | Thuộc tính phân tích phễu / văn bản |

### Bảng `orders.csv` (16.670 dòng × 14 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `order_id` | 0.0% | `ORD_05_00001` | Khóa định danh / Liên kết bảng |
| `customer_id` | 0.0% | `CUS_05_00014` | Khóa định danh / Liên kết bảng |
| `consultation_id` | 84.6% | `LEAD_05_00001` | Khóa định danh / Liên kết bảng |
| `rep_or_unit_id` | 0.0% | `UNIT_05_08` | Khóa định danh / Liên kết bảng |
| `sales_channel` | 0.0% | `Tư vấn Chat Zalo/Facebook VIP` | Thuộc tính phân tích phễu / văn bản |
| `platform` | 0.0% | `Tại quầy O2O` | Thuộc tính phân tích phễu / văn bản |
| `order_date` | 0.0% | `2025-08-07` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `completed_date` | 5.0% | `2025-08-08` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `voucher_code` | 73.9% | `PROMO_05_02` | Thuộc tính phân tích phễu / văn bản |
| `gross_amount_vnd` | 0.0% | `15390000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `discount_amount_vnd` | 0.0% | `0` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `channel_and_ship_fee_vnd` | 0.0% | `307800` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `net_revenue_vnd` | 0.3% | `15390000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `order_status` | 0.0% | `Hoàn tất` | Thuộc tính phân tích phễu / văn bản |

### Bảng `order_items.csv` (26.510 dòng × 8 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `order_item_id` | 0.0% | `ITEM_05_000001` | Khóa định danh / Liên kết bảng |
| `order_id` | 0.0% | `ORD_05_00001` | Khóa định danh / Liên kết bảng |
| `product_id` | 0.0% | `PNJ_SKU_014` | Khóa định danh / Liên kết bảng |
| `size_or_option` | 0.0% | `Ni 10` | Thuộc tính phân tích phễu / văn bản |
| `batch_or_version` | 0.0% | `BATCH_2025_V2` | Thuộc tính phân tích phễu / văn bản |
| `quantity` | 0.0% | `1` | Thuộc tính phân tích phễu / văn bản |
| `unit_price_vnd` | 0.0% | `890000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `line_subtotal_vnd` | 0.0% | `890000` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |

### Bảng `aftersales_reviews.csv` (5.257 dòng × 8 cột)

| Cột dữ liệu | Tỷ lệ trống | Giá trị mẫu thực tế | Gợi ý kiểm tra nghiệp vụ |
| :--- | :---: | :--- | :--- |
| `feedback_id` | 0.0% | `FB_05_00001` | Khóa định danh / Liên kết bảng |
| `order_id` | 0.0% | `ORD_05_00003` | Khóa định danh / Liên kết bảng |
| `customer_id` | 0.0% | `CUS_05_00248` | Khóa định danh / Liên kết bảng |
| `feedback_date` | 0.0% | `2025-07-24` | Cột thời gian — kiểm tra định dạng dd/mm/yyyy xen ISO |
| `star_rating` | 0.0% | `2` | Thuộc tính phân tích phễu / văn bản |
| `aftersales_action` | 0.0% | `Phàn nàn dịch vụ` | Thuộc tính phân tích phễu / văn bản |
| `return_or_support_cost_vnd` | 0.0% | `0` | Cột tiền tệ (VNĐ) — kiểm tra giá trị 0/khuyết |
| `customer_verbatim_comment` | 0.0% | `Bạn nhân viên mới ở quầy giải thích quy định ...` | Thuộc tính phân tích phễu / văn bản |

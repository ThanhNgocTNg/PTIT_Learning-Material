# TỪ ĐIỂN DỮ LIỆU & LƯỢC ĐỒ TÍCH HỢP ĐA NGUỒN (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 07: Advanced Data Integration & Agentic Workflow
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`ghtk_shipment_orders_batch.csv`** | 350 dòng | CSV (UTF-8) | Bảng vận đơn gốc (1 dòng/vận đơn `waybill_id`), chứa `merchant_id`, trọng lượng, cước vận chuyển `shipping_fee_vnd` và tiền thu hộ `cod_amount_vnd`. |
| **`ghtk_tracking_scan_logs.csv`** | 1,050 dòng | CSV (UTF-8) | Bảng nhật ký quét mã bưu phẩm qua các kho trung chuyển (trung bình 3 sự kiện quét/`waybill_id`), phục vụ thực hành chống bẫy nhân dòng (Fan-out Trap). |
| **`ghtk_cod_reconciliation_batch.csv`** | 334 dòng | CSV (UTF-8) | Bảng đối soát tiền thu hộ COD (thiếu 16/350 vận đơn = 4.57% vượt ngưỡng 3% để kiểm thử Cầu chì Ngắt mạch Circuit Breaker). |
| **`ghtk_b2b_merchants.csv`** | 40 dòng | CSV (UTF-8) | Danh mục đối tác khách hàng doanh nghiệp B2B của GHTK (`merchant_id`). |
| **`ghtk_multi_source_schema_sample.csv`** | 380 dòng | CSV (UTF-8) | Dữ liệu đồng bộ vận đơn từ các hệ thống ERP đối tác, gồm `declared_cod_vnd`, `shipping_fee_vnd` và trạng thái đồng bộ `sync_status`. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `ghtk_shipment_orders_batch.csv` (350 vận đơn):**
  - Tổng cước vận chuyển chuẩn (`SUM(shipping_fee_vnd)`): **13,447,000 VNĐ** *(Nếu nối trực tiếp không khử trùng lặp với `ghtk_tracking_scan_logs.csv` 1,050 dòng sẽ bị nhân gấp 3 lần thành 40,341,000 VNĐ!)*
  - Tổng tiền thu hộ COD kỳ vọng (`SUM(cod_amount_vnd)`): **110,840,000 VNĐ**
  - Tỷ lệ vận đơn khuyết thông tin đối soát trong `ghtk_cod_reconciliation_batch.csv`: **16 / 350 đơn (4.57% > ngưỡng 3.0%)**
- **Tệp `ghtk_multi_source_schema_sample.csv` (380 dòng):**
  - Tổng giá trị COD khai báo (`SUM(declared_cod_vnd)`): **217,010,000 VNĐ**
  - Tổng phí vận chuyển (`SUM(shipping_fee_vnd)`): **15,566,000 VNĐ**
  - Tỷ lệ đồng bộ thành công (`sync_status == 'SYNC_OK'`): **82.37%**

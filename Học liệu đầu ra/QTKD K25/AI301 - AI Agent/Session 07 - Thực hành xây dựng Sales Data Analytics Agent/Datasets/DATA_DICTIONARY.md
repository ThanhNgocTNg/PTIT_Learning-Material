# TỪ ĐIỂN DỮ LIỆU & HƯỚNG DẪN THỰC HÀNH (DATA DICTIONARY)
## Học phần: AI301 - Session 07 | 180 Phút (Sales Data Analytics Agent)

### 1. Tổng quan
- **Tệp dữ liệu:** `winmart_hcm_sales_sample.csv` (2,000 giao dịch POS bán lẻ thực tế) và `winmart_hcm_stores.csv` (thông tin 15 siêu thị tại TP.HCM).
- **Mục tiêu:** Sinh viên xây dựng Agent tự động thực thi chuỗi quy trình:
 1. `data_cleaning`: Lọc giao dịch đổi trả âm, xử lý giá trị null.
 2. `kpi_calculator`: Tính doanh thu thuần, biên lợi nhuận gộp theo từng ngành hàng và quận huyện.
 3. `visualizer`: Vẽ biểu đồ Pareto top 20% mặt hàng mang lại 80% lợi nhuận.
 4. `report_generator`: Đóng gói báo cáo phân tích quản trị gửi Ban Giám đốc WinCommerce.

### 2. Các chỉ số hiệu suất bắt buộc (KPI Metrics)
- Doanh thu thuần (Net Sales) = $\sum \text{revenue\_vnd}$
- Tỷ suất lợi nhuận gộp (Gross Margin %) = $\frac{\sum \text{gross\_profit\_vnd}}{\sum \text{revenue\_vnd}} \times 100\%$
- Doanh thu trên mỗi mét vuông sàn (Sales per $m^2$) = $\frac{\text{Doanh thu siêu thị}}{\text{store\_size\_m2}}$

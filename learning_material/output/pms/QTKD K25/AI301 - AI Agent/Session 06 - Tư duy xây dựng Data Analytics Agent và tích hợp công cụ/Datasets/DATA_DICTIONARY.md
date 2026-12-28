# TỪ ĐIỂN DỮ LIỆU & HƯỚNG DẪN THỰC HÀNH (DATA DICTIONARY)
## Học phần: AI301 - Session 06 | Data Analytics Agent & Tool Use

### 1. Tổng quan
- **Tệp dữ liệu:** `winmart_weekly_sales.csv` (800 dòng dữ liệu vận hành chuỗi siêu thị trong 40 tuần).
- **Mục đích:** Kiểm nghiệm năng lực phân tích dữ liệu và tính toán tự động của Agent để phát hiện lỗi dữ liệu, xử lý giá trị null, cách ly ngoại lai và xuất báo cáo KPI chuẩn hóa.

### 2. Các bẫy dữ liệu kiểm thử (Deliberate Anomalies)
- Dòng chứa lưu lượng khách âm (`foot_traffic < 0`) do lỗi cảm biến hồng ngoại.
- Dòng thiếu doanh số bán hàng (`gross_sales_vnd` bị rỗng / null).
- Sai lệch định dạng mã siêu thị viết thường (`wm-hn-001` thay vì `WM-HN-001`).
- Agent phải tự viết hàm kiểm định (Assertion) trước khi thực hiện tính toán tài chính.

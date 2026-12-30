# TỪ ĐIỂN DỮ LIỆU ĐỒ ÁN TỔNG HỢP HỆ SINH THÁI POINT-OF-LIFE (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 15: Thực hành tổng hợp (Capstone Project)
### Doanh nghiệp nghiên cứu: Tập đoàn Masan (WinCommerce, Masan Consumer, Masan MEATLife, Phúc Long)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`masan_consumer_ecosystem.csv`** | 350 dòng | CSV (UTF-8) | Giao dịch giỏ hàng tích hợp hệ sinh thái Masan theo vùng (`region`), ngày (`order_date`), phân nhóm Hội viên WIN (`is_win_member = 1` vs khách thường `0`), tỷ lệ hiện diện sản phẩm Masan Consumer (`has_masan_consumer_item`) và tần suất mua lặp lại (`repeat_orders_quarter`). |
| **`masan_cross_selling_matrix.csv`** | 20 dòng | CSV (UTF-8) | Ma trận bán chéo giữa các thương hiệu chủ lực (Omachi, MEATDeli, Chinsu, Ponnie, Vĩnh Hảo, Phúc Long) gồm `basket_penetration_pct`, `repeat_purchase_rate_pct` và `gross_margin_contribution_pct`. |
| **`masan_synergy_metrics.csv`** | 40 dòng | CSV (UTF-8) | Chỉ số đo lường hiệu ứng hiệp lực doanh thu và tiết kiệm chi phí dùng chung trên 5 vùng miền. |
| **`masan_capstone_stress_test_sales.csv`** | 480 dòng | CSV (UTF-8) | Dữ liệu kiểm thử áp lực đa đơn vị kinh doanh (`business_unit`, `store_or_hub_id`, `gross_revenue_vnd`, `cogs_vnd`, `logistics_cost_vnd`) kèm 14 bản ghi bẫy dữ liệu (`error_flag != 0`: `1` = doanh thu âm, `2` = thiếu mã điểm bán/kho, `3` = chi phí kho vận đột biến; `0` = hợp lệ) để kiểm định cơ chế cách ly tự động. |
| **`masan_capstone_inventory_finance.csv`** | 20 dòng | CSV (UTF-8) | Chỉ số vốn lưu động, vòng quay tồn kho, dòng tiền hoạt động và biên lợi nhuận gộp mục tiêu theo từng khối kinh doanh. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `masan_consumer_ecosystem.csv` (350 giỏ hàng):**
  - Tổng doanh thu thanh toán (`SUM(total_checkout_vnd)`): **56,299,860 VNĐ**
  - Giá trị giỏ hàng trung bình (AOV) của Hội viên WIN (`is_win_member == 1`, 220 đơn): **185,000 VNĐ/đơn** vs Khách vãng lai (`is_win_member == 0`, 130 đơn): **120,000 VNĐ/đơn** *(cao hơn **+54.2%**)*
  - Tỷ lệ giỏ hàng có chứa sản phẩm Masan Consumer (`MEAN(has_masan_consumer_item)`): **74.9%**
- **Tệp `masan_capstone_stress_test_sales.csv` (480 bản ghi):**
  - Số bản ghi hợp lệ (`error_flag == 0`): **466 / 480 dòng** *(14 bản ghi bẫy lỗi `error_flag != 0` cần tách vào nhật ký cách ly)*
  - Tổng doanh thu gộp tập sạch (`SUM(gross_revenue_vnd)` của 466 dòng hợp lệ `error_flag == 0`): **198,387,356,248 VNĐ**

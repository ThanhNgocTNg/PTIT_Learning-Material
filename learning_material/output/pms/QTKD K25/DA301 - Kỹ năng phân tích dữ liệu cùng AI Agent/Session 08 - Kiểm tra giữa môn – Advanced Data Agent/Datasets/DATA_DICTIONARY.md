# TỪ ĐIỂN DỮ LIỆU & QUY TẮC KIỂM ĐỊNH DƯỢC PHẨM (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 08: Kiểm tra giữa môn – Advanced Data Agent
### Doanh nghiệp nghiên cứu: Chuỗi Nhà thuốc FPT Long Châu (FPT Retail)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/
| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`longchau_prescriptions_sales.csv`** | 420 dòng | CSV (UTF-8) | Giao dịch nhà thuốc Long Châu chứa các bẫy chất lượng dữ liệu thực tế (trùng mã đơn, thiếu tuổi/mã dược sĩ, số lượng âm, đơn thuốc kê đơn thiếu mã toa bác sĩ) phục vụ kiểm định Data Quality, EDA và đánh giá KPI dược sĩ. |
| **`longchau_pharmacy_master.csv`** | 35 dòng | CSV (UTF-8) | Danh mục chuẩn 35 nhà thuốc Long Châu gồm phân hạng `Tier`, địa bàn `Province` và chỉ tiêu tháng `Monthly_Target_VND`. |
| **`fpt_retail_midterm_raw_orders.csv`** | 65 dòng | CSV (UTF-8) | Dữ liệu đơn hàng bán lẻ đa chuỗi bổ trợ. |
| **`fpt_retail_store_inventory.csv`** | 70 dòng | CSV (UTF-8) | Dữ liệu vòng quay tồn kho và cảnh báo cận hạn sử dụng tại điểm bán. |

---

### 2. Bộ chỉ số đối soát chuẩn (Control Totals)
- **Tệp `longchau_prescriptions_sales.csv` (420 bản ghi thô):**
  - Tổng số bản ghi đầu vào: **420 dòng**
  - Tổng số bản ghi vi phạm quy tắc chất lượng cần đưa vào vùng cách ly (`longchau_quarantine.csv`): **25 dòng** *(gồm 6 dòng trùng `Prescription_ID`, 8 dòng khuyết `Customer_Age`/`Pharmacist_ID`, 6 dòng `Quantity <= 0`, và các đơn thuốc kê đơn thiếu `Doctor_Prescription_No`)*
  - Tổng số bản ghi sạch hợp lệ (`longchau_clean_sales.csv`): **395 dòng**
  - Tổng doanh thu thực thu trên tập sạch (`SUM(Total_Amount)` của tập sạch): **206,148,000 VNĐ**
  - Giá trị đơn thuốc trung bình tập sạch (`MEAN(Total_Amount)`): **521,894 VNĐ**

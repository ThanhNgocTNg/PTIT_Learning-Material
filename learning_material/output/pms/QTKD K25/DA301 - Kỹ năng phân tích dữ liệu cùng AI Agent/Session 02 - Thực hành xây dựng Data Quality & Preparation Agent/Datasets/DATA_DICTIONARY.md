# TỪ ĐIỂN DỮ LIỆU & QUY TẮC NGHIỆP VỤ (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 02: Thực hành xây dựng Data Quality & Preparation Agent
### Doanh nghiệp nghiên cứu: Hệ thống Bán lẻ Công nghệ FPT Shop (FPT Retail) & MWG

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`fpt_shop_raw_sales.csv`** | 365 dòng | CSV (UTF-8) | Dữ liệu bán hàng thô chứa các lỗi thực tế (Missing values, Duplicate rows, Format inconsistency, Negative return, Orphan FKs). Dùng để kiểm thử Agent Data Quality. |
| **`fpt_shop_store_master.csv`** | 30 dòng | CSV (UTF-8) | Danh mục chuẩn 30 cửa hàng FPT Shop toàn quốc làm bảng đối chiếu khóa ngoại. |
| **`mwg_raw_sales_multi_source.csv`** | 320 dòng | CSV (UTF-8) | Dữ liệu giao dịch đa kênh đa nguồn (POS, Web, App) của MWG phục vụ chuẩn hóa tích hợp. |
| **`mwg_store_master.csv`** | 40 dòng | CSV (UTF-8) | Danh mục chi nhánh MWG chuẩn hóa từ Session 01. |

---

### 2. Ý nghĩa và cấu trúc các trường thông tin (Schema)

#### 2.1. Cấu trúc tệp `fpt_shop_raw_sales.csv`
| Tên trường | Kiểu dữ liệu | Ý nghĩa nghiệp vụ | Miền giá trị / Quy tắc kiểm tra |
| :--- | :--- | :--- | :--- |
| `Order_ID` | String | Mã đơn hàng duy nhất | Chuẩn: Bắt đầu `ORD_`, cấm trùng lặp |
| `Order_Date` | String/Date | Ngày ghi nhận đơn hàng | Chuẩn hóa về định dạng duy nhất `YYYY-MM-DD` |
| `Store_ID` | String | Mã chi nhánh bán hàng | Bắt buộc tồn tại trong `fpt_shop_store_master.csv` |
| `Customer_ID` | String | Mã định danh khách hàng | Chuỗi `CUST_xxxx`, cấm rỗng/null |
| `Product_Category` | String | Nhóm ngành hàng | 5 nhóm: Điện thoại, Laptop, Tablet, Phụ kiện, Gia dụng |
| `Product_Name` | String | Tên thương mại sản phẩm | Cần làm sạch khoảng trắng đầu/cuối (trim whitespace) |
| `Sales_Channel` | String | Kênh bán hàng | `POS_Store`, `Online_Web`, `Telesales`, `Shopee_Mall` |
| `Quantity` | Integer | Số lượng bán | Số nguyên dương $> 0$ (các dòng $\le 0$ phải cách ly) |
| `Unit_Price_VND` | Integer | Đơn giá niêm yết (VNĐ) | Số nguyên dương |
| `Discount_Pct` | Integer | Tỷ lệ chiết khấu (%) | Từ 0% đến 50% (giá trị $> 50\%$ cảnh báo ngoại lai) |
| `Net_Amount_VND` | Integer | Doanh thu thuần (VNĐ) | `= Quantity * Unit_Price * (1 - Discount/100)` |

---

### 3. Quy tắc thẩm định chất lượng dữ liệu & Bộ kiểm chứng (Control Totals)

1. **Tổng số bản ghi ban đầu:** 365 dòng (gồm 360 dòng phát sinh + 5 dòng nhân bản lặp lại).
2. **Danh mục bất thường cần Agent phát hiện và cách ly (Quarantine Filter):**
   - **Bản ghi trùng lặp (Duplicate rows):** 5 bản ghi lặp hoàn toàn.
   - **Bản ghi khuyết thiếu mã khách hàng (`Customer_ID` is null):** 7 bản ghi.
   - **Bản ghi lỗi định dạng ngày (`DD/MM/YYYY` hoặc `MM-DD-YYYY`):** 6 bản ghi.
   - **Bản ghi có khoảng trắng thừa (`Product_Name`):** 5 bản ghi.
   - **Bản ghi có số lượng âm (`Quantity <= 0`):** 3 bản ghi (trả hàng).
   - **Bản ghi vi phạm khóa ngoại (`Store_ID` không tồn tại trong Master):** 3 bản ghi (`FPT_990`, `FPT_991`, `FPT_993`).
   - **Bản ghi chiết khấu ngoại lai (`Discount_Pct > 50%`):** 2 bản ghi.
3. **Control Totals sau làm sạch (Clean Dataset):**
   - Tổng số bản ghi đạt chuẩn đưa vào phân tích: **340 bản ghi**.
   - Tổng số bản ghi chuyển vào phân vùng cách ly (Quarantine): **25 bản ghi**.

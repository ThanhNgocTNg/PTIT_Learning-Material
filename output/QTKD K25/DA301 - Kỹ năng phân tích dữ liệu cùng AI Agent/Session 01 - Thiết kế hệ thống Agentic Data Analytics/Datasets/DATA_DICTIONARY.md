# TỪ ĐIỂN DỮ LIỆU & QUY TẮC NGHIỆP VỤ (DATA DICTIONARY)
## Học phần: DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
### Session 01: Thiết kế hệ thống Agentic Data Analytics
### Doanh nghiệp nghiên cứu: Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG)

---

### 1. Danh mục các tệp dữ liệu trong thư mục datasets/

| Tên tệp dữ liệu | Số bản ghi | Định dạng | Mục đích sử dụng |
| :--- | :---: | :---: | :--- |
| **`mwg_manual_reporting_workflow.csv`** | 40 dòng | CSV (UTF-8) | Dữ liệu tổng hợp hiệu suất 40 chi nhánh mẫu phục vụ phân tích quy trình báo cáo, tính tỷ lệ hoàn thành kế hoạch, phân tích tỷ lệ đứt hàng và thiết kế kiến trúc điều phối Agent. Dùng cho bài tập BTVN (BT2 & BT3). |
| **`mwg_retail_transactions.csv`** | 150 dòng | CSV (UTF-8) | Dữ liệu nhật ký giao dịch bán lẻ chi tiết theo đơn hàng trong tuần phục vụ phân tích biên lợi nhuận gộp, doanh thu thuần và giá vốn (COGS) theo ngành hàng/chi nhánh. Dùng cho Bài thực hành tại lớp (Practical Lab) và BTVN Milestone (BT1). |
| **`mwg_store_master.csv`** | 40 dòng | CSV (UTF-8) | Danh mục chuẩn 40 cửa hàng Thế Giới Di Động (mã chi nhánh, tên, vùng miền, tỉnh thành, mô hình kinh doanh, diện tích, năm mở). Dùng liên kết khóa ngoại với các bảng giao dịch và báo cáo. |

---

### 2. Ý nghĩa và cấu trúc các trường thông tin (Schema)

#### 2.1. Cấu trúc tệp `mwg_manual_reporting_workflow.csv` (Hiệu suất vận hành chi nhánh)
| Tên trường dữ liệu | Kiểu dữ liệu | Ý nghĩa nghiệp vụ | Miền giá trị / Quy tắc | Ví dụ mẫu |
| :--- | :--- | :--- | :--- | :--- |
| `store_id` | String | Mã định danh duy nhất của cửa hàng (Primary Key) | Bắt đầu bằng `ST_`, độ dài 6 ký tự | `ST_001` |
| `store_name` | String | Tên gọi thương mại của chi nhánh | Bắt đầu bằng `MWG Chi nhanh` | `MWG Chi nhanh 1` |
| `region` | String | Vùng miền quản lý | `Mien Bac`, `Mien Trung`, `Mien Nam`, `Tay Nguyen`, `Mien Tay` | `Mien Trung` |
| `category` | String | Ngành hàng phân tích chính tại chi nhánh | `Dien thoai`, `Laptop`, `Phu kien`, `Dien gia dung`, `Dong ho` | `Laptop` |
| `target_revenue_mil` | Float | Chỉ tiêu doanh thu kế hoạch trong kỳ (triệu VNĐ) | Số dương, từ 500.0 đến 1,200.0 | `535.0` |
| `actual_revenue_mil` | Float | Doanh thu thực tế đạt được trong kỳ (triệu VNĐ) | Số dương | `476.0` |
| `units_sold` | Integer | Tổng số lượng sản phẩm bán ra tại chi nhánh | Số nguyên dương $\ge 0$ | `95` |
| `stockout_rate_pct` | Float | Tỷ lệ phần trăm thời gian/mặt hàng bị đứt hàng (%) | Số thực từ 0.0% đến 25.0% | `3.7` |

#### 2.2. Cấu trúc tệp `mwg_retail_transactions.csv` (Giao dịch bán lẻ chi tiết)
| Tên trường dữ liệu | Kiểu dữ liệu | Ý nghĩa nghiệp vụ | Miền giá trị / Quy tắc | Ví dụ mẫu |
| :--- | :--- | :--- | :--- | :--- |
| `transaction_id` | String | Mã định danh duy nhất của giao dịch (Primary Key) | Bắt đầu bằng `TX_`, 7 ký tự | `TX_1001` |
| `store_id` | String | Mã cửa hàng phát sinh giao dịch (Foreign Key) | Khớp với `mwg_store_master.store_id` | `ST_001` |
| `transaction_date` | Date | Ngày ghi nhận giao dịch bán hàng | Định dạng chuẩn `YYYY-MM-DD` | `2024-10-14` |
| `category` | String | Ngành hàng của sản phẩm | `Dien thoai`, `Laptop`, `Phu kien`, `Dien gia dung`, `Dong ho` | `Laptop` |
| `channel` | String | Kênh bán hàng | `POS_Store`, `Online_Web`, `App_Mobile` | `POS_Store` |
| `units_sold` | Integer | Số lượng sản phẩm mua trong giao dịch | Số nguyên từ 1 đến 5 | `1` |
| `gross_revenue_vnd` | Integer | Doanh thu gộp trước chiết khấu (VNĐ) | Số nguyên dương | `22,400,000` |
| `discount_vnd` | Integer | Tiền giảm giá hoặc khuyến mãi áp dụng (VNĐ) | $\ge 0$ | `2,688,000` |
| `net_revenue_vnd` | Integer | Doanh thu thuần (`gross_revenue_vnd - discount_vnd`) | Số nguyên dương | `19,712,000` |
| `cogs_vnd` | Integer | Giá vốn hàng bán (Cost of Goods Sold - VNĐ) | Số nguyên dương $< net\_revenue$ | `17,622,000` |
| `gross_profit_vnd` | Integer | Lợi nhuận gộp (`net_revenue_vnd - cogs_vnd`) | Số nguyên | `2,090,000` |
| `gross_margin_pct` | Float | Tỷ suất biên lợi nhuận gộp (`gross_profit / net_revenue * 100`) | Phần trăm (làm tròn 2 chữ số thập phân) | `10.60` |

#### 2.3. Cấu trúc tệp `mwg_store_master.csv` (Danh mục chi nhánh cửa hàng)
| Tên trường dữ liệu | Kiểu dữ liệu | Ý nghĩa nghiệp vụ | Miền giá trị / Quy tắc | Ví dụ mẫu |
| :--- | :--- | :--- | :--- | :--- |
| `store_id` | String | Mã chi nhánh (Primary Key) | `ST_001` đến `ST_040` | `ST_001` |
| `store_name` | String | Tên cửa hàng | Chuỗi ký tự chuẩn hóa | `MWG Chi nhanh 1` |
| `region` | String | Vùng miền địa lý | Khớp 5 vùng chuẩn của MWG | `Mien Trung` |
| `province` | String | Tỉnh / Thành phố trực thuộc | Các tỉnh thành có điểm bán MWG | `Da Nang` |
| `store_format` | String | Mô hình bán lẻ của cửa hàng | `The Gioi Di Dong`, `Dien May Xanh`, `TopZone`, `Superstore` | `The Gioi Di Dong` |
| `store_size_m2` | Integer | Diện tích mặt sàn kinh doanh ($m^2$) | `150`, `250`, `350`, `500` | `150` |
| `open_year` | Integer | Năm khai trương điểm bán | Từ 2018 đến 2023 | `2019` |

---

### 3. Mối quan hệ liên kết giữa các bảng dữ liệu (Entity-Relationship)

```mermaid
erDiagram
    STORE_MASTER ||--o{ RETAIL_TRANSACTIONS : "1 cửa hàng có nhiều giao dịch"
    STORE_MASTER ||--|| MANUAL_WORKFLOW : "1 cửa hàng có 1 bản ghi hiệu suất kỳ"

    STORE_MASTER {
        string store_id PK
        string store_name
        string region
        string province
        string store_format
        int store_size_m2
        int open_year
    }

    RETAIL_TRANSACTIONS {
        string transaction_id PK
        string store_id FK
        date transaction_date
        string category
        string channel
        int units_sold
        int gross_revenue_vnd
        int discount_vnd
        int net_revenue_vnd
        int cogs_vnd
        int gross_profit_vnd
        float gross_margin_pct
    }

    MANUAL_WORKFLOW {
        string store_id PK
        string store_name
        string region
        string category
        float target_revenue_mil
        float actual_revenue_mil
        int units_sold
        float stockout_rate_pct
    }
```

---

### 4. Quy tắc kiểm tra tính hợp lý & Chỉ số đối soát cốt lõi (Control Totals)

1. **Nguyên tắc đối soát số học (Deterministic Arithmetic Guardrails):**
   - 100% các phép tính tổng, trung bình, tỷ lệ phần trăm phải thực hiện qua công cụ phân tích tự động trong Python Sandbox của Google Antigravity, tuyệt đối không để mô hình ngôn ngữ tự suy diễn nhẩm.
2. **Bảng tổng đối soát (Control Totals) đối chiếu chuẩn xác:**
   - **Tệp `mwg_manual_reporting_workflow.csv` (40 cửa hàng):**
     - Tổng Doanh thu kế hoạch (`SUM(target_revenue_mil)`): **34,300.0 triệu VNĐ**
     - Tổng Doanh thu thực tế (`SUM(actual_revenue_mil)`): **33,252.0 triệu VNĐ**
     - Mức chênh lệch doanh thu toàn chuỗi (`Gap_mil = Actual - Target`): **-1,048.0 triệu VNĐ** (Hụt kế hoạch 3.06%)
     - Tổng sản lượng bán ra (`SUM(units_sold)`): **6,636 sản phẩm**
     - Tỷ lệ đứt hàng bình quân (`AVG(stockout_rate_pct)`): **7.12%**
     - *Phân bổ theo Vùng miền:*
       + Miền Bắc (8 cửa hàng): Target = 7,100.0 mil | Actual = 6,969.0 mil | Hoàn thành = 98.15%
       + Miền Trung (8 cửa hàng): Target = 6,780.0 mil | Actual = 6,431.0 mil | Hoàn thành = 94.85%
       + Miền Nam (8 cửa hàng): Target = 7,060.0 mil | Actual = 6,777.0 mil | Hoàn thành = 95.99%
       + Tây Nguyên (8 cửa hàng): Target = 6,540.0 mil | Actual = 6,404.0 mil | Hoàn thành = 97.92%
       + Miền Tây (8 cửa hàng): Target = 6,820.0 mil | Actual = 6,671.0 mil | Hoàn thành = 97.82%
   - **Tệp `mwg_retail_transactions.csv` (150 giao dịch):**
     - Tổng Doanh thu thuần (`SUM(net_revenue_vnd)`): **2,194,790,000 VNĐ**
     - Tổng Giá vốn hàng bán (`SUM(cogs_vnd)`): **1,896,070,000 VNĐ**
     - Tổng Lợi nhuận gộp (`SUM(gross_profit_vnd)`): **298,720,000 VNĐ**
     - Tỷ suất biên lợi nhuận gộp toàn chuỗi: **13.61%**
     - *Cảnh báo đỏ (Red Alert):* Cụm chi nhánh `ST_001`, `ST_006`, `ST_011`, `ST_016` có biên lợi nhuận gộp $< 12.0\%$ (dưới ngưỡng tối thiểu 18.0%).
3. **Quy tắc cách ly bản ghi bất thường (Quarantine Rule):**
   - Khi phát hiện bản ghi có dấu hiệu bất thường về giá trị (ví dụ: `stockout_rate_pct > 10%` hoặc biên lợi nhuận $< 10\%$), Agent đưa vào danh sách theo dõi đặc biệt để phân tích nguyên nhân gốc rễ, tuyệt đối không tự ý xóa bỏ.

*Ghi chú: Toàn bộ dữ liệu được chuẩn hóa phục vụ mục đích đào tạo và thực hành chuyên sâu kỹ năng phân tích dữ liệu cùng AI Agent.*

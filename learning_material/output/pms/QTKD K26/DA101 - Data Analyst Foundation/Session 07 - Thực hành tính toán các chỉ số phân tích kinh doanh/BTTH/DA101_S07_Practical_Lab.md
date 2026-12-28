# Bài thực hành Session 07: Thực hành Tính toán Các Chỉ số Phân tích Kinh doanh — Đánh giá Hiệu quả Đa kênh Thế Giới Di Động Quý 2/2025

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 07 — Thực hành tính toán các chỉ số phân tích kinh doanh (Buổi Thực hành chuyên sâu)
- **Chuẩn đầu ra liên kết:** `CLO3`
- **Thời lượng thực hành tại lớp:** 90 phút (Buổi thực hành chuyên sâu / đánh giá tổng hợp theo kế hoạch học phần)
- **Hình thức:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S07_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành chuyên sâu 90 phút này, sinh viên có khả năng:
- Xây dựng trọn bộ **Hệ thống Bảng KPI Kinh doanh Đa chiều (Multi-dimensional KPI Matrix)** trên dữ liệu 540 bản ghi cân bằng theo tháng bằng `SUMIFS`, `COUNTIFS`, `AVERAGEIFS` và `IFERROR`.
- Tính toán đầy đủ chuỗi chỉ số tài chính – tiếp thị – vận hành: `Net Revenue`, `Discount Rate`, `Cancel Rate`, `CVR`, `CPA`, `Marketing / Revenue`, `Gross Margin`, `Net Margin` và tăng trưởng theo tháng (`T6 vs T4 %`) đúng nguyên lý **Tổng tử số chia Tổng mẫu số**.
- Phát hiện và chứng minh bằng số liệu **nghịch lý tăng trưởng doanh thu nhưng suy giảm biên lợi nhuận** trên `Sàn TMĐT` cùng các điểm phát sinh lỗ (`Net_Profit_VND < 0`), từ đó xây dựng kịch bản tái phân bổ ngân sách Quý 3.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Phân tích Tài chính – Kinh doanh (FP&A / Commercial Analyst)** tại **Thế Giới Di Động (MWG)**.

### Tình huống kinh doanh
Trong Quý 2/2025 (Tháng 4 – Tháng 6), MWG đẩy mạnh bán hàng đa kênh trên `Cửa hàng trực tiếp`, `Website MWG` và `Sàn TMĐT`. Đội ngũ thương mại điện tử báo cáo doanh số trên `Sàn TMĐT` tăng trưởng ấn tượng qua từng tháng, tuy nhiên Giám đốc Tài chính cảnh báo tổng lợi nhuận ròng đang bị bào mòn do mức chiết khấu và chi phí quảng cáo tăng cao. Bạn được giao bộ dữ liệu vận hành Quý 2 (540 dòng, cân bằng **180 dòng/tháng**) để dựng hệ thống bảng KPI toàn diện, truy tìm các cặp kênh – ngành hàng phát sinh lỗ và đề xuất điều chỉnh chiến lược cho Quý 3.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 07):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1NvbO44aeIVZpGzObjOID6aITvMEAcKZy)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`mwg_q2_orders_marketing_finance.csv`** *(540 dòng × 15 cột — cân bằng 180 dòng mỗi tháng `2025-04`, `2025-05`, `2025-06`)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Z1gc2nZQg9WnkslRyK78Z7w01nf8oQFW9ByfoHbbh2o/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1vU1Y8qBVQInG8Oj1jl2V1EWyjTWLmREK/view)
  - **`mwg_store_cluster_targets.csv`** *(15 dòng × 8 cột — Bảng chỉ tiêu 15 cụm điểm bán chuẩn `MWG-CL-01`..`MWG-CL-15` gồm `Monthly_Target_Net_Rev_VND`, `Target_Net_Margin_Pct`, `Max_Cancel_Rate_Pct`, `Max_Mkt_To_Rev_Pct` dùng đối chiếu đánh giá vượt/không đạt ngưỡng)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1PIQXS6V1S0FNTQHczjvze20ZbEtu2epfXTGTYMOW8NE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1o_tSyrCOa9PjoGzDb10Dhi0JknM-Za4H/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1ESfPKscQ7_Cz3fCwERpMtxkD6nlu7X9b/view)

#### Bảng trích xuất mẫu `mwg_q2_orders_marketing_finance.csv` (5/540 dòng đầu × 15 cột):
<div class="overflow-x-auto">

| Record_ID | Month | Region | Store_Cluster | Sales_Channel | Product_Category | Visits_Traffic | Orders_Completed | Orders_Cancelled | New_Customers | Gross_Revenue_VND | Discount_VND | COGS_VND | Marketing_Cost_VND | Operating_Cost_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| MWGQ2-0001 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Cửa hàng trực tiếp | Điện thoại | 2146 | 135 | 2 | 49 | 1602707000 | 39785000 | 1360717000 | 38453000 | 80879000 |
| MWGQ2-0002 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Cửa hàng trực tiếp | Laptop | 1176 | 63 | 1 | 22 | 1073832000 | 30999000 | 944908000 | 21126000 | 56934000 |
| MWGQ2-0003 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Cửa hàng trực tiếp | Phụ kiện | 7157 | 332 | 5 | 111 | 253291000 | 6462000 | 145326000 | 5663000 | 12897000 |
| MWGQ2-0004 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Cửa hàng trực tiếp | Đồng hồ thông minh | 1964 | 98 | 2 | 36 | 415114000 | 11076000 | 318312000 | 8129000 | 21515000 |
| MWGQ2-0005 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Website MWG | Điện thoại | 3235 | 97 | 5 | 41 | 1121602000 | 45519000 | 962410000 | 57015000 | 53555000 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`mwg_q2_orders_marketing_finance.csv`:** **540 dòng sạch** (cân bằng **180 dòng/tháng** cho `2025-04`, `2025-05`, `2025-06`).
  - Tổng lượt truy cập (`SUM Visits_Traffic`): **2,210,316**.
  - Tổng đơn hoàn thành (`SUM Orders_Completed`): **78,679** | Tổng đơn hủy (`SUM Orders_Cancelled`): **4,573** | Tổng khách mới (`SUM New_Customers`): **33,018**.
  - Tổng doanh thu thuần (`SUM Net_Revenue_VND`): **391,481,859,000 VNĐ**.
  - Tổng lợi nhuận gộp (`SUM Gross_Profit_VND`): **47,007,510,000 VNĐ**.
  - Tổng lợi nhuận ròng (`SUM Net_Profit_VND`): **5,005,415,000 VNĐ**.
  - Số bản ghi phát sinh lỗ (`Net_Profit_VND < 0`): **157 bản ghi** (tập trung chủ yếu ở cặp `Sàn TMĐT × Laptop` và `Sàn TMĐT × Điện thoại`).
- **`mwg_store_cluster_targets.csv`:** Bảng chỉ tiêu tham chiếu chuẩn gồm **15 dòng** (`MWG-CL-01` đến `MWG-CL-15`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 90 phút)

### Nhiệm vụ 1: Thiết lập bảng dữ liệu tính toán mở rộng (15 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S07_[HoTen]_[MaSV]` gồm 3 tab: `01_Raw_Data`, `02_Calculated_Data`, `03_KPI_Dashboard_Tables`.
2. Nhập `mwg_q2_orders_marketing_finance.csv` vào `01_Raw_Data` và nhân bản sang `02_Calculated_Data`.
3. Trên `02_Calculated_Data`, bổ sung đủ **8 cột chỉ số mở rộng** (bọc `IFERROR(..., 0)` cho mọi phép chia):
   - `Net_Revenue_VND = Gross_Revenue_VND - Discount_VND`
   - `Gross_Profit_VND = Net_Revenue_VND - COGS_VND`
   - `Net_Profit_VND = Gross_Profit_VND - Marketing_Cost_VND - Operating_Cost_VND`
   - `Cancel_Rate_Pct = IFERROR(Orders_Cancelled / (Orders_Completed + Orders_Cancelled), 0)`
   - `Net_Margin_Pct = IFERROR(Net_Profit_VND / Net_Revenue_VND, 0)`
   - `CVR_Pct = IFERROR(Orders_Completed / Visits_Traffic, 0)`
   - `CPA_VND = IFERROR(Marketing_Cost_VND / Orders_Completed, 0)`
   - `Mkt_To_Rev_Pct = IFERROR(Marketing_Cost_VND / Net_Revenue_VND, 0)`

### Nhiệm vụ 2: Xây dựng 3 Bảng KPI tổng hợp đa điều kiện bằng `SUMIFS` & `COUNTIFS` (30 phút — Vận dụng nâng cao — 30%)
Trên tab `03_KPI_Dashboard_Tables`, thiết kế 3 bảng chuẩn xác (100% công thức động tham chiếu `02_Calculated_Data`, khóa `$`, tính tỷ lệ bằng **Tổng tử số / Tổng mẫu số**, tuyệt đối không dùng `AVERAGEIFS` cho chỉ số tỷ lệ):
1. **Bảng 1 — So sánh Hiệu quả 3 Kênh bán hàng (`Sales_Channel`):** Tổng Doanh thu gộp, Tổng Chiết khấu, Tỷ lệ chiết khấu (`SUM Discount / SUM Gross`), Doanh thu thuần, Lợi nhuận ròng, `Net Margin %`, `Cancel Rate %`, `CVR %` (`SUM Orders_Completed / SUM Visits_Traffic`), `CPA` (`SUM Marketing_Cost / SUM Orders_Completed`) và `Marketing / Revenue %` (`SUM Marketing_Cost / SUM Net_Revenue`).
2. **Bảng 2 — Ma trận Kênh × Tháng (`Sales_Channel` × `2025-04`, `2025-05`, `2025-06`):** Theo dõi song song **Doanh thu thuần** (kèm tăng trưởng `T6 vs T4 %`) và **Biên lợi nhuận ròng (%)** của từng kênh qua 3 tháng Quý 2.
3. **Bảng 3 — Kiểm đếm cảnh báo lỗ theo Kênh × Ngành hàng:** Dùng `COUNTIFS` đếm số bản ghi có `Net_Profit_VND < 0` (tổng khớp **157 bản ghi**) theo từng cặp `Sales_Channel × Product_Category` và dùng `SUMIFS` tính tổng Lợi nhuận ròng tương ứng; tô màu đỏ cảnh báo các ô âm bằng `Conditional Formatting`.

### Nhiệm vụ 3: Truy tìm nguyên nhân gốc rễ của nghịch lý tăng trưởng (25 phút — Phân tích — 30%)
Dựa trên số liệu từ 3 bảng KPI vừa lập (và đối chiếu ngưỡng mục tiêu tại `mwg_store_cluster_targets.csv`):
1. Chứng minh nghịch lý tăng trưởng doanh thu nhưng suy giảm biên lợi nhuận ròng trên `Sàn TMĐT` từ Tháng 4 sang Tháng 6, trích dẫn cụ thể biến động của **Tỷ lệ chiết khấu**, **Chi phí Marketing/Doanh thu (`Mkt_To_Rev_Pct`)**, **`CPA`** và **Tỷ lệ hủy đơn**.
2. Chỉ ra chính xác các cặp **Kênh × Ngành hàng** phát sinh lỗ (trong tổng số **157 bản ghi** `Net_Profit_VND < 0`, đặc biệt `Sàn TMĐT × Laptop` và `Sàn TMĐT × Điện thoại`) và lý giải nguyên nhân từ cấu trúc giá vốn – chiết khấu – quảng cáo.
3. Đánh giá vai trò giữ nhịp lợi nhuận của kênh `Cửa hàng trực tiếp` và ngành hàng `Phụ kiện` trong bức tranh Quý 2.

### Nhiệm vụ 4: Lập kịch bản tái phân bổ ngân sách Quý 3 trong giới hạn nguồn lực (20 phút — Sáng tạo — 20%)
Với ràng buộc **tổng ngân sách Marketing Quý 3 giữ nguyên bằng tổng chi phí Marketing Quý 2**:
1. Đề xuất **03 hành động điều chỉnh cụ thể** cho Ban Giám đốc MWG (thiết lập trần chiết khấu theo ngành hàng trên `Sàn TMĐT`, đẩy mạnh bán chéo `Phụ kiện`, và kiểm soát tỷ lệ hủy đơn).
2. **So sánh 02 kịch bản kinh doanh cho sẵn số liệu giả định** (không bắt buộc dựng mô hình động):
   - *Kịch bản A — Kiểm soát chiết khấu:* Giảm Tỷ lệ chiết khấu trên `Sàn TMĐT` tháng 6 xuống `2 điểm %` (tương đương tiết kiệm khoảng `2% × Doanh thu gộp Sàn TMĐT T6`), chấp nhận sản lượng đơn `Sàn TMĐT` giảm `3%`, giữ nguyên tổng ngân sách Marketing.
   - *Kịch bản B — Tái cấu trúc danh mục bán chéo:* Giữ nguyên khung chiết khấu hiện hành nhưng chuyển `15%` ngân sách Marketing từ nhóm `Sàn TMĐT × Laptop` sang đẩy mạnh bán chéo `Phụ kiện` (kỳ vọng tăng doanh thu `Phụ kiện` thêm `12%` với biên lợi nhuận gộp trung bình của ngành hàng `Phụ kiện` trong Quý 2).
   - Sinh viên tính nhanh tác động lợi nhuận dự kiến của 2 kịch bản vào Phiếu trình bày và lập luận lựa chọn phương án tối ưu cho Quý 3.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S07_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: Nguyên trạng 540 dòng gốc.
   - Tab `02_Calculated_Data`: Đủ 8 cột chỉ số mở rộng bọc `IFERROR`.
   - Tab `03_KPI_Dashboard_Tables`: Đủ 3 bảng KPI đa điều kiện + Bảng so sánh 02 kịch bản Quý 3 + Conditional Formatting cảnh báo điểm âm.
2. **Phiếu trình bày bài làm:** Hoàn chỉnh `BTTH/DA101_S07_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Tính toán 8 cột chỉ số cấp dòng chuẩn xác (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Tính chính xác 100% cả 8 cột mở rộng (gồm `CVR_Pct`, `CPA_VND`, `Mkt_To_Rev_Pct`) trên đủ 540 dòng, bọc `IFERROR`, định dạng trực quan, khớp Control Totals.
  - *Khá (1.4 – 1.7):* Đúng toàn bộ công thức nhưng định dạng số chưa đồng nhất hoặc thiếu `IFERROR`.
  - *Trung bình (1.0 – 1.3):* Nhầm công thức `Cancel_Rate` (chia cho `Orders_Completed` thay vì tổng đơn) hoặc nhầm `Net_Revenue` với `Gross_Revenue`.
  - *Chưa đạt (< 1.0):* Sai nhiều công thức tài chính cốt lõi.
- **Tiêu chí 2 — Hệ thống 3 Bảng KPI `SUMIFS`/`COUNTIFS` đa điều kiện (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Đủ 3 bảng dùng công thức động khóa `$`, áp dụng đúng nguyên tắc Tổng tử số / Tổng mẫu số cho mọi tỷ lệ (`Discount Rate`, `Cancel Rate`, `CVR`, `CPA`, `Mkt_To_Rev_Pct`, `Net Margin`), đếm khớp **157 bản ghi lỗ** và có tô màu cảnh báo.
  - *Khá (2.1 – 2.6):* Đủ 3 bảng nhưng còn 1 lỗi khóa địa chỉ hoặc dùng `AVERAGEIFS` cho chỉ số tỷ lệ.
  - *Trung bình (1.5 – 2.0):* Chỉ hoàn thiện được 2/3 bảng hoặc thiếu ma trận theo tháng.
  - *Chưa đạt (< 1.5):* Công thức `SUMIFS`/`COUNTIFS` sai cấu trúc hoặc nhập tay số liệu.
- **Tiêu chí 3 — Phân tích nghịch lý tăng trưởng và điểm rò rỉ lợi nhuận (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Chứng minh sắc bén diễn biến đối nghịch giữa doanh thu và biên lợi nhuận trên `Sàn TMĐT` kèm đủ số liệu `Discount`, `Mkt_To_Rev_Pct`, `CPA`, `Cancel Rate`; chỉ đúng cặp `Sàn TMĐT × Laptop/Điện thoại` gây lỗ.
  - *Khá (2.1 – 2.6):* Nêu đúng kênh gặp vấn đề nhưng phân tích cấu phần chi phí chưa đầy đủ.
  - *Trung bình (1.5 – 2.0):* Chỉ mô tả chung kênh nào doanh thu cao/thấp, chưa phát hiện điểm nghẽn biên lợi nhuận.
  - *Chưa đạt (< 1.5):* Nhận định mâu thuẫn với số liệu bảng tính.
- **Tiêu chí 4 — Đề xuất hành động Quý 3 và so sánh 02 kịch bản kinh doanh (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* 3 đề xuất thực tiễn bám sát ràng buộc ngân sách; so sánh rõ ràng 02 kịch bản A và B bằng số liệu ước tính từ bảng KPI và lập luận thuyết phục lựa chọn tối ưu.
  - *Khá (1.4 – 1.7):* Đề xuất tốt và có so sánh 2 kịch bản nhưng căn cứ định lượng hoặc đánh giá đánh đổi còn sơ lược.
  - *Trung bình (1.0 – 1.3):* Có đề xuất nhưng thiếu phần so sánh 2 kịch bản.
  - *Chưa đạt (< 1.0):* Thiếu đề xuất và không so sánh kịch bản.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Đối chiếu kiểm chéo: Tổng `Net_Revenue_VND` ở Bảng 1, Bảng 2 và Bảng 3 phải khớp 100% với **391,481,859,000 VNĐ**; tổng `Net_Profit_VND` khớp **5,005,415,000 VNĐ**; tổng số dòng lỗ ở Bảng 3 khớp **157 bản ghi**.
- Nộp đường dẫn Google Sheets (chế độ `Viewer`) và Phiếu trình bày bài làm trước khi kết thúc 90 phút thực hành.

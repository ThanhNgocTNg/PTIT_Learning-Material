# Bài tập về nhà: Thực hành tính toán KPI đa chiều và chẩn đoán phân khúc lỗ ròng Quý 2 tại Thế Giới Di Động (MWG)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S07_BTVN_M2_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thực hành tổng hợp đa chiều, tính toán bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro hiệu quả trên dữ liệu thực tế)
- **Session:** Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Thế Giới Di Động (MWG)** (tập đoàn bán lẻ điện tử – di động đa kênh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **Quý 2/2025 (04/2025 – 06/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `mwg_q2_orders_marketing_finance.csv` quy mô **540 dòng × 15 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`), Kênh bán (`Sales_Channel`) và Ngành hàng (`Product_Category`). Đồng thời, bạn có bảng chỉ tiêu 15 Cụm điểm bán (`mwg_store_cluster_targets.csv`, 15 dòng × 8 cột) quy định `Monthly_Target_Net_Rev_VND`, `Target_Net_Margin_Pct`, `Max_Cancel_Rate_Pct` và `Max_Mkt_To_Rev_Pct` để làm căn cứ đối chiếu. Báo cáo vận hành Quý 2/2025 của MWG (`540` dòng, phân bổ đều `180` dòng mỗi tháng `2025-04`, `2025-05`, `2025-06`) ghi nhận lợi nhuận ròng tổng dương (`5.005.415.000 VNĐ` trên `391.481.859.000 VNĐ` doanh thu thuần), nhưng ẩn chứa tới `157` dòng bị lỗ ròng (`Net_Profit < 0`). Ban Giám đốc cần bóc tách chính xác phân khúc, kênh và cụm điểm bán nào đang kéo tụt biên lợi nhuận. Ở giai đoạn rà soát nâng cao (M2), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `mwg_q2_orders_marketing_finance.csv` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.

## 3. Tình huống
Đóng vai **Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)** tại **Thế Giới Di Động (MWG)**, bạn được giao xử lý trọn bộ dữ liệu `mwg_q2_orders_marketing_finance.csv` (540 bản ghi) trong phạm vi kiến thức *Thực hành tính toán các chỉ số phân tích kinh doanh*. Ở mức độ **M2**, yêu cầu đặt ra là mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu `$`, đối chiếu KPI thực tế với ngưỡng mục tiêu và nhận diện phân khúc rủi ro (biên lợi nhuận âm, hao hụt cao, dưới điểm hòa vốn)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Thế Giới Di Động (MWG).

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 07):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1NvbO44aeIVZpGzObjOID6aITvMEAcKZy)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`mwg_q2_orders_marketing_finance.csv`** *(540 dòng × 15 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Z1gc2nZQg9WnkslRyK78Z7w01nf8oQFW9ByfoHbbh2o/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1vU1Y8qBVQInG8Oj1jl2V1EWyjTWLmREK/view)
  - **`mwg_store_cluster_targets.csv`** *(15 dòng × 8 cột — Thế Giới Di Động — Chỉ tiêu 15 Cụm điểm bán)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1PIQXS6V1S0FNTQHczjvze20ZbEtu2epfXTGTYMOW8NE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1o_tSyrCOa9PjoGzDb10Dhi0JknM-Za4H/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1ESfPKscQ7_Cz3fCwERpMtxkD6nlu7X9b/view)

#### Bảng trích xuất mẫu `mwg_q2_orders_marketing_finance.csv` (5/540 dòng đầu — hiển thị 11/15 cột tiêu biểu):
<div class="overflow-x-auto">

| Record_ID | Month | Region | Store_Cluster | Sales_Channel | Product_Category | Orders_Completed | Orders_Cancelled | Gross_Revenue_VND | Discount_VND | COGS_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MWGQ2-0001 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Cửa hàng trực tiếp | Điện thoại | 135 | 2 | 1602707000 | 39785000 | 1360717000 |
| MWGQ2-0002 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Cửa hàng trực tiếp | Laptop | 63 | 1 | 1073832000 | 30999000 | 944908000 |
| MWGQ2-0003 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Cửa hàng trực tiếp | Phụ kiện | 332 | 5 | 253291000 | 6462000 | 145326000 |
| MWGQ2-0004 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Cửa hàng trực tiếp | Đồng hồ thông minh | 98 | 2 | 415114000 | 11076000 | 318312000 |
| MWGQ2-0005 | 2025-04 | Miền Bắc | Hà Nội - Cụm 1 | Website MWG | Điện thoại | 97 | 5 | 1121602000 | 45519000 | 962410000 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`mwg_q2_orders_marketing_finance.csv`:** **540 dòng × 15 cột** dữ liệu sạch Quý 2/2025 (phân bổ đều `180` dòng/tháng cho `2025-04`, `2025-05`, `2025-06`).
  - Tổng đơn hoàn thành (`SUM Orders_Completed`): **78.679** | Tổng đơn hủy (`SUM Orders_Cancelled`): **4.573**.
  - Tổng doanh thu thuần (`Net_Revenue = Gross_Revenue_VND - Discount_VND`, tự tính): **391.481.859.000 VNĐ**.
  - Tổng lợi nhuận gộp (`Gross_Profit = Net_Revenue - COGS_VND`, tự tính): **47.007.510.000 VNĐ**.
  - Tổng lợi nhuận ròng (`Net_Profit = Gross_Profit - Marketing_Cost_VND - Operating_Cost_VND`, tự tính): **5.005.415.000 VNĐ**.
  - Số bản ghi lỗ ròng (`Net_Profit < 0`): **157 / 540 dòng**.
- **`mwg_store_cluster_targets.csv`:** Bảng tham chiếu chuẩn gồm **15 dòng × 8 cột** — Thế Giới Di Động — Chỉ tiêu 15 Cụm điểm bán.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Chuẩn bị dữ liệu và tính cột chỉ số nền:** Mở tệp `mwg_q2_orders_marketing_finance.csv`, bảo toàn 540 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` để lập các cột công thức động nền tảng và đối soát khớp 100% Control Totals kết hợp đối chiếu bảng chuẩn `mwg_store_cluster_targets.csv`.
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Lập bảng tổng hợp theo Ngành hàng (`Product_Category`) và Miền (`Region`) dùng `SUMIFS`, `COUNTIFS` (đếm số dòng lỗ ròng theo từng nhóm) và tính đủ bộ chỉ số: Tỷ lệ chiết khấu (`Discount / Gross_Revenue`), Biên LN ròng, CVR (`Orders_Completed / Traffic_Visits`) và CPA (`Marketing_Cost_VND / Orders_Completed`).
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Chỉ ra 02 phân khúc (Kênh hoặc Ngành hàng) tập trung nhiều dòng lỗ ròng nhất trong tổng số 157 dòng lỗ của Quý 2/2025.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **250 – 400 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (540 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng tổng hợp 2 chiều dùng hàm điều kiện đa tiêu chí (`SUMIFS` kèm `AVERAGEIFS`/`COUNTIFS` theo yêu cầu M2), khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (250 – 400 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 nhận định định lượng cho Thế Giới Di Động (MWG):** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `mwg_q2_orders_marketing_finance.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 540 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 540 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `mwg_q2_orders_marketing_finance.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật mở rộng bảng KPI 2 chiều bằng hàm điều kiện đa tiêu chí đúng nguyên lý Tổng tử số / Tổng mẫu số (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết lập chính xác 100% bảng tổng hợp 2 chiều bằng `SUMIFS` và `COUNTIFS` (đếm số dòng lỗ ròng theo từng nhóm) theo `Product_Category` và `Region`, tính đủ Tỷ lệ chiết khấu, Biên LN ròng, CVR và CPA; mọi tỷ lệ phần trăm và chỉ số bình quân tính đúng nguyên lý Tổng tử số / Tổng mẫu số, sạch lỗi công thức.
  - *Giỏi (2.8 – < 3.15 điểm):* Kết quả bảng 2 chiều khớp Control Totals nhưng còn thiếu tối ưu khóa `$` ở 1 vùng kéo công thức hoặc thiếu `IFERROR` ở 1 phép chia phụ.
  - *Khá (2.25 – < 2.8 điểm):* Dựng được bảng 2 chiều bằng công thức nhưng còn sai 1 điều kiện trong `SUMIFS`/`COUNTIFS` hoặc tính sai mẫu số của 1 chỉ số tỷ lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ dựng được bảng 1 chiều rời rạc, chưa kết hợp đúng hàm đa điều kiện hoặc còn gõ tay kết quả ở vài ô.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không sử dụng hàm điều kiện đa tiêu chí hoặc bảng KPI sai lệch nghiêm trọng.
- **Tiêu chí 3 — So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho Thế Giới Di Động (MWG) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* So sánh chính xác theo 2 chiều dữ liệu thực có (Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`), Kênh bán (`Sales_Channel`) và Ngành hàng (`Product_Category`)) kết hợp đối chiếu chuẩn `mwg_store_cluster_targets.csv` và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `mwg_q2_orders_marketing_finance.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* So sánh đúng xu hướng giữa các nhóm của Thế Giới Di Động (MWG) và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.
  - *Khá (1.95 – < 2.4 điểm):* Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* So sánh sai lệch với số liệu thực tế trong `mwg_q2_orders_marketing_finance.csv` hoặc không rút ra được nhận định nào.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 250 – 400 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M2, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

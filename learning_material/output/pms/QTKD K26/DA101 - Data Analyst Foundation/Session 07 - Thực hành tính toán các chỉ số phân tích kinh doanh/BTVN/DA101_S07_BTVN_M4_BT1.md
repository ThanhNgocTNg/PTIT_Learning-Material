# Bài tập về nhà: Thực hành tính toán KPI đa chiều và chẩn đoán phân khúc lỗ ròng Quý 2 tại Thế Giới Di Động (MWG)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S07_BTVN_M4_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thực hành tổng hợp đa chiều, tính toán bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro hiệu quả trên dữ liệu thực tế)
- **Session:** Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Thế Giới Di Động (MWG)** (tập đoàn bán lẻ điện tử – di động đa kênh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **Quý 2/2025 (04/2025 – 06/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `mwg_q2_orders_marketing_finance.csv` quy mô **540 dòng × 15 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`), Kênh bán (`Sales_Channel`) và Ngành hàng (`Product_Category`). Đồng thời, bạn có bảng chỉ tiêu 15 Cụm điểm bán (`mwg_store_cluster_targets.csv`, 15 dòng × 8 cột) quy định `Monthly_Target_Net_Rev_VND`, `Target_Net_Margin_Pct`, `Max_Cancel_Rate_Pct` và `Max_Mkt_To_Rev_Pct` để làm căn cứ đối chiếu. Báo cáo vận hành Quý 2/2025 của MWG (`540` dòng, phân bổ đều `180` dòng mỗi tháng `2025-04`, `2025-05`, `2025-06`) ghi nhận lợi nhuận ròng tổng dương (`5.005.415.000 VNĐ` trên `391.481.859.000 VNĐ` doanh thu thuần), nhưng ẩn chứa tới `157` dòng bị lỗ ròng (`Net_Profit < 0`). Ban Giám đốc cần bóc tách chính xác phân khúc, kênh và cụm điểm bán nào đang kéo tụt biên lợi nhuận. Nhằm phục vụ cuộc họp điều hành định kỳ (M4), trưởng bộ phận cần một bảng phân tích có chọn lọc, ưu tiên rõ các phân khúc rủi ro cao cùng nhận định ngắn gọn dựa trên bằng chứng số liệu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Cao cấp (Senior Data Analyst)** tại **Thế Giới Di Động (MWG)**, bạn được giao xử lý trọn bộ dữ liệu `mwg_q2_orders_marketing_finance.csv` (540 bản ghi) trong phạm vi kiến thức *Thực hành tính toán các chỉ số phân tích kinh doanh*. Ở mức độ **M4**, yêu cầu đặt ra là xử lý tình huống dữ liệu có xung đột/bất thường và đề xuất phương án cải thiện khả thi dưới ràng buộc nguồn lực bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu `$`, đối chiếu KPI thực tế với ngưỡng mục tiêu và nhận diện phân khúc rủi ro (biên lợi nhuận âm, hao hụt cao, dưới điểm hòa vốn)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Thế Giới Di Động (MWG).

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Dùng `SUMIFS` và `COUNTIFS` bóc tách ma trận 2 chiều `Sales_Channel × Product_Category`, xác định chính xác các ô có Biên LN ròng âm hoặc tỷ lệ chi phí Marketing/Doanh thu vượt ngưỡng chuẩn.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Đề xuất 02 giải pháp cơ cấu lại chiết khấu, kiểm soát tỷ lệ hủy đơn hoặc điều chỉnh ngân sách Marketing cho các phân khúc rủi ro trong Quý 3/2025.
4. **Hoàn thiện khuyến nghị quản trị định lượng:** Kiểm tra lại toàn bộ khóa tham chiếu `$`, hàm bẫy lỗi `IFERROR` và nguyên lý Tổng tử số / Tổng mẫu số trên tab `03_KPI_Report`, sau đó chốt phương án tối ưu kèm mục tiêu KPI cho Thế Giới Di Động (MWG).

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (540 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` (kèm `AVERAGEIFS`/QoQ nếu yêu cầu), khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 giải pháp cải thiện cho Thế Giới Di Động (MWG):** Nêu rõ 02 phương án khả thi gắn trực tiếp với điểm nghẽn phát hiện từ dữ liệu Quý 2/2025 (04/2025 – 06/2025), chỉ rõ đối tượng áp dụng và tiêu chí đo lường.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `mwg_q2_orders_marketing_finance.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 540 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 540 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `mwg_q2_orders_marketing_finance.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` và kiểm soát ngưỡng KPI động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Vận dụng chính xác 100% `SUMIFS` và `COUNTIFS` bóc tách ma trận 2 chiều `Sales_Channel × Product_Category`, khoanh vùng chính xác các ô có Biên LN ròng âm hoặc chi phí Marketing/Doanh thu vượt ngưỡng; mọi công thức khóa `$` và bọc `IFERROR` chạy sạch không lỗi, khoanh vùng chính xác từng phân khúc vượt ngưỡng rủi ro hoặc suy giảm hiệu quả.
  - *Giỏi (2.8 – < 3.15 điểm):* Khoanh vùng đúng các phân khúc rủi ro chính bằng công thức động nhưng còn thiếu 1 chỉ số phụ trợ hoặc chưa tối ưu khóa `$`.
  - *Khá (2.25 – < 2.8 điểm):* Đếm/tổng hợp được nhóm rủi ro cơ bản nhưng còn sai điều kiện lọc ở 1 phân khúc hoặc chưa tính đúng tỷ lệ theo tổng tử số / tổng mẫu số.
  - *Trung bình (1.75 – < 2.25 điểm):* Khoanh vùng phân khúc rủi ro chủ yếu bằng cách nhìn bảng thủ công thay vì chứng minh bằng công thức `SUMIFS`/`COUNTIFS`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không khoanh vùng được phân khúc rủi ro bằng công thức động hoặc kết quả sai lệch số liệu gốc.
- **Tiêu chí 3 — Khoanh vùng điểm nghẽn rủi ro và đề xuất 02 giải pháp cải thiện khả thi cho Thế Giới Di Động (MWG) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Khoanh vùng chính xác các phân khúc/nhóm rủi ro trọng điểm từ `mwg_q2_orders_marketing_finance.csv` so với ngưỡng chuẩn `mwg_store_cluster_targets.csv` và đề xuất **02 giải pháp cải thiện khả thi** gắn trực tiếp với bằng chứng dữ liệu, tôn trọng ràng buộc nguồn lực và kèm tiêu chí đo lường rõ ràng.
  - *Giỏi (2.4 – < 2.7 điểm):* Xác định đúng nhóm rủi ro và đề xuất đủ 02 giải pháp hợp lý cho Thế Giới Di Động (MWG) nhưng tiêu chí đo lường hiệu quả hoặc ràng buộc triển khai còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Khoanh vùng được vấn đề nhưng giải pháp còn chung chung, mới gắn được 01 giải pháp sát trực tiếp với con số phân tích.
  - *Trung bình (1.5 – < 1.95 điểm):* Đề xuất giải pháp mang tính lý thuyết, chưa liên kết chặt với nhóm rủi ro vừa phát hiện từ `mwg_q2_orders_marketing_finance.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Không khoanh vùng được điểm nghẽn hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M4, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

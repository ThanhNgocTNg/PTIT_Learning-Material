# Bài tập về nhà: Thực hành tính toán bộ chỉ số Bán hàng, Tài chính và Marketing bằng hàm điều kiện tại Thế Giới Di Động (MWG)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S06_BTVN_M2_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)
- **Session:** Session 06 - Các chỉ số phân tích trong kinh doanh
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Thế Giới Di Động (MWG)** (tập đoàn bán lẻ thiết bị di động và điện máy quy mô toàn quốc) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **6 tháng đầu năm 2025 (01/2025 – 06/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `mwg_monthly_business_metrics.csv` quy mô **432 dòng × 11 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`) và Ngành hàng (`Category`). Đồng thời, bạn có bảng chuẩn KPI theo Ngành hàng × Miền (`mwg_category_kpi_benchmarks.csv`, 12 dòng × 8 cột) quy định `Target_Gross_Margin_Pct`, `Target_Net_Margin_Pct` và `Target_CVR_Pct` để làm căn cứ đối chiếu. Ban Điều hành MWG cần đánh giá hiệu quả 6 tháng đầu năm 2025 trên `432` bản ghi (`6 tháng × 3 miền × 4 ngành hàng × 6 cụm điểm bán Store_Cluster`, đủ 432 khóa tổ hợp duy nhất). Dữ liệu mới có các cột đầu vào (`Revenue_VND`, `COGS_VND`, `Marketing_Spend_VND`, `Operating_Cost_VND`, `Website_Traffic`, `Total_Orders`, `New_Customers`), chưa có các cột lợi nhuận và hệ thống KPI tổng hợp theo nguyên lý Tổng tử số / Tổng mẫu số. Ở giai đoạn rà soát nâng cao (M2), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `mwg_monthly_business_metrics.csv` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.

## 3. Tình huống
Đóng vai **Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)** tại **Thế Giới Di Động (MWG)**, bạn được giao xử lý trọn bộ dữ liệu `mwg_monthly_business_metrics.csv` (432 bản ghi) trong phạm vi kiến thức *Các chỉ số phân tích trong kinh doanh*. Ở mức độ **M2**, yêu cầu đặt ra là mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Thế Giới Di Động (MWG).

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 06):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1myevUnELPqb0ggjNKXedxns2lFt2oZEt)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`mwg_monthly_business_metrics.csv`** *(432 dòng × 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/15oPjS9kc1ZGBbjTLPUWiYDte7Lb5NYjPlKBoKnK4OGE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1PbFUPsqQHsCEJir-PnCTQWfbNo1SZoED/view)
  - **`mwg_category_kpi_benchmarks.csv`** *(12 dòng × 8 cột — Thế Giới Di Động — Chuẩn KPI Ngành hàng × Miền)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/17EXwRehV82LOuGJcVav3cqk28IUkiVgyON2dVMxImzg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1KZX1CPKxom92kGglwt2QHO1SQxFNgal7/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19gIc0ZZQm4g9dDwp1dtxhURnCteRIlhK/view)

#### Bảng trích xuất mẫu `mwg_monthly_business_metrics.csv` (5/432 dòng đầu — hiển thị 10/11 cột tiêu biểu):
<div class="overflow-x-auto">

| Month | Region | Store_Cluster | Category | Website_Traffic | Total_Orders | New_Customers | Revenue_VND | COGS_VND | Marketing_Spend_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 1 | Điện thoại | 40785 | 1112 | 451 | 12635336000 | 10803212000 | 481310000 |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 2 | Điện thoại | 39306 | 970 | 387 | 11479887000 | 9815303000 | 456822000 |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 3 | Điện thoại | 39370 | 1060 | 447 | 11990488000 | 10251867000 | 433930000 |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 4 | Điện thoại | 41880 | 1058 | 442 | 12403373000 | 10604884000 | 451794000 |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 5 | Điện thoại | 39517 | 979 | 381 | 11216066000 | 9589736000 | 438264000 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`mwg_monthly_business_metrics.csv`:** **432 dòng × 11 cột** dữ liệu sạch 6 tháng đầu năm 2025 (`2025-01` đến `2025-06`), gồm `6 tháng × 3 miền × 4 ngành hàng × 6 cụm điểm bán (Store_Cluster)` = **432 khóa tổ hợp duy nhất** (`0` trùng lặp).
  - Tổng số đơn hàng (`SUM Total_Orders`): **518.852** đơn.
  - Tổng doanh thu (`SUM Revenue_VND`): **2.497.598.094.000 VNĐ**.
  - Tổng lợi nhuận gộp (`Gross_Profit = Revenue_VND - COGS_VND`, tự tính): **442.721.481.000 VNĐ**.
  - Tổng lợi nhuận ròng (`Net_Profit = Gross_Profit - Marketing_Spend_VND - Operating_Cost_VND`, tự tính): **180.736.788.000 VNĐ**.
- **`mwg_category_kpi_benchmarks.csv`:** Bảng tham chiếu chuẩn gồm **12 dòng × 8 cột** — Thế Giới Di Động — Chuẩn KPI Ngành hàng × Miền.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Chuẩn bị dữ liệu và tính cột chỉ số nền:** Mở tệp `mwg_monthly_business_metrics.csv`, bảo toàn 432 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` để lập các cột công thức động nền tảng và đối soát khớp 100% Control Totals kết hợp đối chiếu bảng chuẩn `mwg_category_kpi_benchmarks.csv`.
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Mở rộng bảng tổng hợp trên tab `03_KPI_Summary` bằng `SUMIFS` và `AVERAGEIFS` theo 2 chiều Miền (`Region`) × Ngành hàng (`Category`), tính đủ bộ chỉ số: Doanh thu, Biên LN gộp, Biên LN ròng, CVR (`Total_Orders / Website_Traffic`) và CPA (`Marketing_Spend / Total_Orders`).
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Đối chiếu kết quả từng tổ hợp Miền × Ngành hàng với ngưỡng chuẩn trong `mwg_category_kpi_benchmarks.csv` (`Target_Gross_Margin_Pct`, `Target_Net_Margin_Pct`, `Target_CVR_Pct`) để chỉ ra 02 tổ hợp đạt chuẩn tốt nhất và 02 tổ hợp chưa đạt.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **250 – 400 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (432 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng tổng hợp 2 chiều dùng hàm điều kiện đa tiêu chí (`SUMIFS` kèm `AVERAGEIFS`/`COUNTIFS` theo yêu cầu M2), khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (250 – 400 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 nhận định định lượng cho Thế Giới Di Động (MWG):** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `mwg_monthly_business_metrics.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 432 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 432 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `mwg_monthly_business_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật mở rộng bảng KPI 2 chiều bằng hàm điều kiện đa tiêu chí đúng nguyên lý Tổng tử số / Tổng mẫu số (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết lập chính xác 100% bảng tổng hợp 2 chiều bằng `SUMIFS` và `AVERAGEIFS`, khóa `$`, bọc `IFERROR` theo 2 chiều `Region × Category` tính đủ Doanh thu, Biên LN gộp/ròng, CVR và CPA đối chiếu với `mwg_category_kpi_benchmarks.csv`; mọi tỷ lệ phần trăm và chỉ số bình quân tính đúng nguyên lý Tổng tử số / Tổng mẫu số, sạch lỗi công thức.
  - *Giỏi (2.8 – < 3.15 điểm):* Kết quả bảng 2 chiều khớp Control Totals nhưng còn thiếu tối ưu khóa `$` ở 1 vùng kéo công thức hoặc thiếu `IFERROR` ở 1 phép chia phụ.
  - *Khá (2.25 – < 2.8 điểm):* Dựng được bảng 2 chiều bằng công thức nhưng còn sai 1 điều kiện trong `SUMIFS`/`COUNTIFS` hoặc tính sai mẫu số của 1 chỉ số tỷ lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ dựng được bảng 1 chiều rời rạc, chưa kết hợp đúng hàm đa điều kiện hoặc còn gõ tay kết quả ở vài ô.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không sử dụng hàm điều kiện đa tiêu chí hoặc bảng KPI sai lệch nghiêm trọng.
- **Tiêu chí 3 — So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho Thế Giới Di Động (MWG) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* So sánh chính xác theo 2 chiều dữ liệu thực có (Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`) và Ngành hàng (`Category`)) kết hợp đối chiếu chuẩn `mwg_category_kpi_benchmarks.csv` và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `mwg_monthly_business_metrics.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* So sánh đúng xu hướng giữa các nhóm của Thế Giới Di Động (MWG) và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.
  - *Khá (1.95 – < 2.4 điểm):* Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* So sánh sai lệch với số liệu thực tế trong `mwg_monthly_business_metrics.csv` hoặc không rút ra được nhận định nào.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 250 – 400 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M2, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

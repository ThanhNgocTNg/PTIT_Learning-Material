# Bài tập về nhà: Thực hành tính toán bộ chỉ số Bán hàng, Tài chính và Marketing bằng hàm điều kiện tại Thế Giới Di Động (MWG)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S06_BTVN_M5_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)
- **Session:** Session 06 - Các chỉ số phân tích trong kinh doanh
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Thế Giới Di Động (MWG)** (tập đoàn bán lẻ thiết bị di động và điện máy quy mô toàn quốc) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **6 tháng đầu năm 2025 (01/2025 – 06/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `mwg_monthly_business_metrics.csv` quy mô **432 dòng × 11 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`) và Ngành hàng (`Category`). Đồng thời, bạn có bảng chuẩn KPI theo Ngành hàng × Miền (`mwg_category_kpi_benchmarks.csv`, 12 dòng × 8 cột) quy định `Target_Gross_Margin_Pct`, `Target_Net_Margin_Pct` và `Target_CVR_Pct` để làm căn cứ đối chiếu. Ban Điều hành MWG cần đánh giá hiệu quả 6 tháng đầu năm 2025 trên `432` bản ghi (`6 tháng × 3 miền × 4 ngành hàng × 6 cụm điểm bán Store_Cluster`, đủ 432 khóa tổ hợp duy nhất). Dữ liệu mới có các cột đầu vào (`Revenue_VND`, `COGS_VND`, `Marketing_Spend_VND`, `Operating_Cost_VND`, `Website_Traffic`, `Total_Orders`, `New_Customers`), chưa có các cột lợi nhuận và hệ thống KPI tổng hợp theo nguyên lý Tổng tử số / Tổng mẫu số. Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **Thế Giới Di Động (MWG)**, bạn được giao xử lý trọn bộ dữ liệu `mwg_monthly_business_metrics.csv` (432 bản ghi) trong phạm vi kiến thức *Các chỉ số phân tích trong kinh doanh*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Thế Giới Di Động (MWG).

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Thiết kế hoàn chỉnh bảng tổng hợp KPI quản trị 3 chiều (`Month`, `Region × Category`, `Store_Cluster`) bằng 100% công thức động (`SUMIF/SUMIFS/COUNTIFS/AVERAGEIFS/IFERROR/$`), tuyệt đối không dùng trung bình cộng của các tỷ lệ phần trăm.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Đánh giá toàn diện hiệu quả Bán hàng – Tài chính – Marketing (`CVR`, `CPA`) 6 tháng đầu năm của MWG so với bảng chuẩn KPI và trình bày 03 khuyến nghị hành động ưu tiên.
4. **Hoàn thiện khuyến nghị quản trị định lượng:** Kiểm tra lại toàn bộ khóa tham chiếu `$`, hàm bẫy lỗi `IFERROR` và nguyên lý Tổng tử số / Tổng mẫu số trên tab `03_KPI_Report`, sau đó chốt phương án tối ưu kèm mục tiêu KPI cho Thế Giới Di Động (MWG).

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (432 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (hệ thống 3 bảng tổng hợp KPI liên hoàn bằng 100% công thức `SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS`, khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho Thế Giới Di Động (MWG):** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu 6 tháng đầu năm 2025 (01/2025 – 06/2025), nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `mwg_monthly_business_metrics.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 432 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 432 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `mwg_monthly_business_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế hệ thống báo cáo KPI quản trị 3 chiều liên hoàn bằng 100% công thức động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế hoàn chỉnh tab `03_KPI_Report` gồm đủ 3 bảng tổng hợp liên hoàn theo đúng các lát cắt yêu cầu bằng 100% công thức động (`SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS`, khóa `$`, bọc `IFERROR`), tính mọi tỷ lệ KPI (chỉ gồm bộ chỉ số đã học như Biên LN, AOV, CVR, CPA, tỷ lệ hủy/hao hụt) đúng nguyên lý Tổng tử số / Tổng mẫu số, 0 lỗi công thức và 0 giá trị nhập tay.
  - *Giỏi (2.8 – < 3.15 điểm):* Hoàn thiện đủ 3 bảng tổng hợp khớp 100% Control Totals bằng công thức động nhưng bố cục trình bày hoặc định dạng đơn vị ở 1 bảng phụ chưa thật đồng nhất.
  - *Khá (2.25 – < 2.8 điểm):* Dựng được 2/3 bảng tổng hợp chuẩn công thức động, bảng còn lại còn thiếu chỉ số hoặc chưa bọc `IFERROR`/khóa `$` đầy đủ.
  - *Trung bình (1.75 – < 2.25 điểm):* Hệ thống bảng báo cáo rời rạc, còn trộn lẫn số liệu nhập tay tĩnh hoặc sai nguyên lý tính tỷ lệ ở 1 bảng.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện hệ thống 3 bảng KPI động hoặc gõ tay kết quả.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho Thế Giới Di Động (MWG) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của Thế Giới Di Động (MWG) giai đoạn 6 tháng đầu năm 2025 (01/2025 – 06/2025) trên toàn bộ các lát cắt (Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`) và Ngành hàng (`Category`)) đối chiếu đầy đủ `mwg_category_kpi_benchmarks.csv`, xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của Thế Giới Di Động (MWG) nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `mwg_monthly_business_metrics.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

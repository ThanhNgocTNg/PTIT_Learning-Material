# Bài tập về nhà: Thực hành tính toán bộ chỉ số Bán hàng, Tài chính và Marketing bằng hàm điều kiện tại Thế Giới Di Động (MWG)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S06_BTVN_M1_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)
- **Session:** Session 06 - Các chỉ số phân tích trong kinh doanh
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Thế Giới Di Động (MWG)** (tập đoàn bán lẻ thiết bị di động và điện máy quy mô toàn quốc) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **6 tháng đầu năm 2025 (01/2025 – 06/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `mwg_monthly_business_metrics.csv` quy mô **432 dòng × 11 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`) và Ngành hàng (`Category`). Đồng thời, bạn có bảng chuẩn KPI theo Ngành hàng × Miền (`mwg_category_kpi_benchmarks.csv`, 12 dòng × 8 cột) quy định `Target_Gross_Margin_Pct`, `Target_Net_Margin_Pct` và `Target_CVR_Pct` để làm căn cứ đối chiếu. Ban Điều hành MWG cần đánh giá hiệu quả 6 tháng đầu năm 2025 trên `432` bản ghi (`6 tháng × 3 miền × 4 ngành hàng × 6 cụm điểm bán Store_Cluster`, đủ 432 khóa tổ hợp duy nhất). Dữ liệu mới có các cột đầu vào (`Revenue_VND`, `COGS_VND`, `Marketing_Spend_VND`, `Operating_Cost_VND`, `Website_Traffic`, `Total_Orders`, `New_Customers`), chưa có các cột lợi nhuận và hệ thống KPI tổng hợp theo nguyên lý Tổng tử số / Tổng mẫu số. Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng (M1), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.

## 3. Tình huống
Đóng vai **Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)** tại **Thế Giới Di Động (MWG)**, bạn được giao xử lý trọn bộ dữ liệu `mwg_monthly_business_metrics.csv` (432 bản ghi) trong phạm vi kiến thức *Các chỉ số phân tích trong kinh doanh*. Ở mức độ **M1**, yêu cầu đặt ra là thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Thế Giới Di Động (MWG).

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Sao lưu `01_Raw_Data`, trên tab `02_Working` tạo 2 cột tính toán động `Gross_Profit = Revenue_VND - COGS_VND` và `Net_Profit = Gross_Profit - Marketing_Spend_VND - Operating_Cost_VND`, đối soát khớp 100% Control Totals (`518.852` đơn / Doanh thu `2.497.598.094.000 VNĐ` / LN gộp `442.721.481.000 VNĐ` / LN ròng `180.736.788.000 VNĐ`).
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Lập bảng tổng hợp theo Miền (`Region`) dùng `SUMIF`, khóa `$` và bọc `IFERROR` để tính Doanh thu, Lợi nhuận gộp, Biên LN gộp (`SUM Gross_Profit / SUM Revenue`), AOV và CVR theo đúng nguyên lý Tổng tử số / Tổng mẫu số.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **200 – 300 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (432 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng tổng hợp 1 chiều cơ bản dùng hàm điều kiện theo đúng đề bài M1, khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (200 – 300 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Diễn giải kết quả cơ bản cho Thế Giới Di Động (MWG):** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn 6 tháng đầu năm 2025 (01/2025 – 06/2025) đúng yêu cầu Mục 5.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `mwg_monthly_business_metrics.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 432 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 432 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `mwg_monthly_business_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật cột công thức nền và bảng tổng hợp KPI 1 chiều cơ bản đúng nguyên lý Tổng tử số / Tổng mẫu số (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Vận dụng chính xác 100% `SUMIF`, khóa `$`, bọc `IFERROR` để tính Doanh thu, Lợi nhuận gộp/ròng, Biên LN gộp, AOV và CVR theo Miền (`Region`); mọi tỷ lệ KPI đều tính đúng nguyên lý Tổng tử số / Tổng mẫu số, không phát sinh lỗi `#DIV/0!`, `#VALUE!`, `#REF!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Tính đúng kết quả KPI tổng khớp Control Totals nhưng còn thiếu khóa `$` hoặc quên bọc `IFERROR` ở 1–2 ô công thức phụ.
  - *Khá (2.25 – < 2.8 điểm):* Lập được bảng tổng hợp chính bằng công thức nhưng có sai sót ở 1 điều kiện lọc hoặc tính trung bình cộng các tỷ lệ thay vì chia tổng tử số cho tổng mẫu số.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức nửa nhập tay số liệu tĩnh, hoặc để sót lỗi công thức trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Gõ tay toàn bộ kết quả KPI mà không có công thức Google Sheets chứng minh.
- **Tiêu chí 3 — Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho Thế Giới Di Động (MWG) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Trình bày chính xác các con số đối soát khớp Control Totals của `mwg_monthly_business_metrics.csv` trong giai đoạn 6 tháng đầu năm 2025 (01/2025 – 06/2025), diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.
  - *Giỏi (2.4 – < 2.7 điểm):* Đối soát đúng số liệu tổng của Thế Giới Di Động (MWG) và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.
  - *Khá (1.95 – < 2.4 điểm):* Nêu lại được số liệu tổng từ `mwg_monthly_business_metrics.csv` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.
  - *Trung bình (1.5 – < 1.95 điểm):* Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `mwg_monthly_business_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `mwg_monthly_business_metrics.csv` hoặc bỏ trống phần diễn giải kết quả.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 200 – 300 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M1, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

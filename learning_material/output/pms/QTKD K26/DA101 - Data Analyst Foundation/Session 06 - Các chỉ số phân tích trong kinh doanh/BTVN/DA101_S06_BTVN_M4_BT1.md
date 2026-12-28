# Bài tập về nhà: Thực hành tính toán bộ chỉ số Bán hàng, Tài chính và Marketing bằng hàm điều kiện tại Thế Giới Di Động (MWG)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S06_BTVN_M4_BT1`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)
- **Session:** Session 06 - Các chỉ số phân tích trong kinh doanh
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Thế Giới Di Động (MWG)** (tập đoàn bán lẻ thiết bị di động và điện máy quy mô toàn quốc) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **6 tháng đầu năm 2025 (01/2025 – 06/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `mwg_monthly_business_metrics.csv` quy mô **432 dòng × 11 cột**, phản ánh hoạt động thực tế theo các chiều Tháng (`Month`), Miền (`Region`), Cụm điểm bán (`Store_Cluster`) và Ngành hàng (`Category`). Đồng thời, bạn có bảng chuẩn KPI theo Ngành hàng × Miền (`mwg_category_kpi_benchmarks.csv`, 12 dòng × 8 cột) quy định `Target_Gross_Margin_Pct`, `Target_Net_Margin_Pct` và `Target_CVR_Pct` để làm căn cứ đối chiếu. Ban Điều hành MWG cần đánh giá hiệu quả 6 tháng đầu năm 2025 trên `432` bản ghi (`6 tháng × 3 miền × 4 ngành hàng × 6 cụm điểm bán Store_Cluster`, đủ 432 khóa tổ hợp duy nhất). Dữ liệu mới có các cột đầu vào (`Revenue_VND`, `COGS_VND`, `Marketing_Spend_VND`, `Operating_Cost_VND`, `Website_Traffic`, `Total_Orders`, `New_Customers`), chưa có các cột lợi nhuận và hệ thống KPI tổng hợp theo nguyên lý Tổng tử số / Tổng mẫu số. Nhằm phục vụ cuộc họp điều hành định kỳ (M4), trưởng bộ phận cần một bảng phân tích có chọn lọc, ưu tiên rõ các phân khúc rủi ro cao cùng nhận định ngắn gọn dựa trên bằng chứng số liệu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Cao cấp (Senior Data Analyst)** tại **Thế Giới Di Động (MWG)**, bạn được giao xử lý trọn bộ dữ liệu `mwg_monthly_business_metrics.csv` (432 bản ghi) trong phạm vi kiến thức *Các chỉ số phân tích trong kinh doanh*. Ở mức độ **M4**, yêu cầu đặt ra là xử lý tình huống dữ liệu có xung đột/bất thường và đề xuất phương án cải thiện khả thi dưới ràng buộc nguồn lực bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Thế Giới Di Động (MWG).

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Sử dụng `COUNTIFS` và `SUMIFS` để khoanh vùng các Cụm điểm bán (`Store_Cluster`) hoặc Ngành hàng có CVR dưới chuẩn `Target_CVR_Pct`, CPA tăng cao hoặc Biên LN ròng thấp hơn `Target_Net_Margin_Pct` trong `mwg_category_kpi_benchmarks.csv`.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Đề xuất 02 giải pháp tái phân bổ ngân sách Marketing hoặc tối ưu cơ cấu ngành hàng cho 6 tháng cuối năm 2025 kèm chỉ số KPI đo lường cụ thể.
4. **Hoàn thiện khuyến nghị quản trị định lượng:** Kiểm tra lại toàn bộ khóa tham chiếu `$`, hàm bẫy lỗi `IFERROR` và nguyên lý Tổng tử số / Tổng mẫu số trên tab `03_KPI_Report`, sau đó chốt phương án tối ưu kèm mục tiêu KPI cho Thế Giới Di Động (MWG).

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (432 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` (kèm `AVERAGEIFS`/QoQ nếu yêu cầu), khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 giải pháp cải thiện cho Thế Giới Di Động (MWG):** Nêu rõ 02 phương án khả thi gắn trực tiếp với điểm nghẽn phát hiện từ dữ liệu 6 tháng đầu năm 2025 (01/2025 – 06/2025), chỉ rõ đối tượng áp dụng và tiêu chí đo lường.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `mwg_monthly_business_metrics.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 432 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 432 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `mwg_monthly_business_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` và kiểm soát ngưỡng KPI động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Vận dụng chính xác 100% `COUNTIFS` và `SUMIFS` khoanh vùng `Store_Cluster`/`Category` có CVR dưới chuẩn `Target_CVR_Pct`, CPA tăng cao hoặc Biên LN ròng dưới `Target_Net_Margin_Pct`; mọi công thức khóa `$` và bọc `IFERROR` chạy sạch không lỗi, khoanh vùng chính xác từng phân khúc vượt ngưỡng rủi ro hoặc suy giảm hiệu quả.
  - *Giỏi (2.8 – < 3.15 điểm):* Khoanh vùng đúng các phân khúc rủi ro chính bằng công thức động nhưng còn thiếu 1 chỉ số phụ trợ hoặc chưa tối ưu khóa `$`.
  - *Khá (2.25 – < 2.8 điểm):* Đếm/tổng hợp được nhóm rủi ro cơ bản nhưng còn sai điều kiện lọc ở 1 phân khúc hoặc chưa tính đúng tỷ lệ theo tổng tử số / tổng mẫu số.
  - *Trung bình (1.75 – < 2.25 điểm):* Khoanh vùng phân khúc rủi ro chủ yếu bằng cách nhìn bảng thủ công thay vì chứng minh bằng công thức `SUMIFS`/`COUNTIFS`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không khoanh vùng được phân khúc rủi ro bằng công thức động hoặc kết quả sai lệch số liệu gốc.
- **Tiêu chí 3 — Khoanh vùng điểm nghẽn rủi ro và đề xuất 02 giải pháp cải thiện khả thi cho Thế Giới Di Động (MWG) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Khoanh vùng chính xác các phân khúc/nhóm rủi ro trọng điểm từ `mwg_monthly_business_metrics.csv` so với ngưỡng chuẩn `mwg_category_kpi_benchmarks.csv` và đề xuất **02 giải pháp cải thiện khả thi** gắn trực tiếp với bằng chứng dữ liệu, tôn trọng ràng buộc nguồn lực và kèm tiêu chí đo lường rõ ràng.
  - *Giỏi (2.4 – < 2.7 điểm):* Xác định đúng nhóm rủi ro và đề xuất đủ 02 giải pháp hợp lý cho Thế Giới Di Động (MWG) nhưng tiêu chí đo lường hiệu quả hoặc ràng buộc triển khai còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Khoanh vùng được vấn đề nhưng giải pháp còn chung chung, mới gắn được 01 giải pháp sát trực tiếp với con số phân tích.
  - *Trung bình (1.5 – < 1.95 điểm):* Đề xuất giải pháp mang tính lý thuyết, chưa liên kết chặt với nhóm rủi ro vừa phát hiện từ `mwg_monthly_business_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Không khoanh vùng được điểm nghẽn hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M4, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

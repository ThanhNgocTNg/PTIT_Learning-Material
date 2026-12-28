# Bài thực hành Session 06: Tính toán Các Chỉ số Phân tích Kinh doanh tại Thế Giới Di Động (MWG)

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 06 — Các chỉ số phân tích trong kinh doanh (Buổi Lý thuyết)
- **Chuẩn đầu ra liên kết:** `CLO3`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức:** Cá nhân
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S06_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Tính toán chính xác 3 nhóm chỉ số cốt lõi: **Bán hàng (`Revenue`, `Orders`, `AOV`, `MoM Growth`)**, **Tài chính (`Gross Profit`, `Net Profit`, `Gross Margin`, `Net Margin`)** và **Marketing (`CVR`, `CPA`)** trên Google Sheets.
- Vận dụng thành thạo bộ hàm tổng hợp điều kiện (`SUMIF`, `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `IFERROR`) kết hợp kỹ thuật khóa địa chỉ tuyệt đối (`$`).
- Áp dụng đúng nguyên lý tính tỷ lệ tổng hợp (**Tổng tử số chia Tổng mẫu số**, tuyệt đối không lấy trung bình cộng các tỷ lệ phần trăm cấp dòng).

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Phân tích Hiệu quả Kinh doanh (Business Performance Analyst)** tại **Thế Giới Di Động (MWG)**.

### Tình huống kinh doanh
Kết thúc 6 tháng đầu năm 2025, Ban Giám đốc Khối Bán lẻ cần rà soát nhanh hiệu quả kinh doanh trên 4 ngành hàng (`Điện thoại`, `Laptop`, `Phụ kiện`, `Đồng hồ thông minh`) tại 3 khu vực (`Miền Bắc`, `Miền Trung`, `Miền Nam`). Câu hỏi đặt ra là: *Ngành hàng tạo doanh thu lớn nhất có thực sự mang lại tỷ suất sinh lời cao nhất không, và tốc độ tăng trưởng theo tháng (`MoM Growth`) đang dịch chuyển ra sao?* Bạn có 60 phút để thiết lập bảng tính KPI động trả lời trực tiếp cho Ban Giám đốc.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 06):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1myevUnELPqb0ggjNKXedxns2lFt2oZEt)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`mwg_monthly_business_metrics.csv`** *(432 dòng × 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/15oPjS9kc1ZGBbjTLPUWiYDte7Lb5NYjPlKBoKnK4OGE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1PbFUPsqQHsCEJir-PnCTQWfbNo1SZoED/view)
  - **`mwg_category_kpi_benchmarks.csv`** *(12 dòng × 8 cột — Bảng chuẩn KPI mục tiêu 6 tháng đầu năm 2025 theo 3 Miền × 4 Ngành hàng gồm `Target_Gross_Margin_Pct`, `Target_Net_Margin_Pct`, `Target_CVR_Pct` và các ngưỡng tham chiếu quản trị)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/17EXwRehV82LOuGJcVav3cqk28IUkiVgyON2dVMxImzg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1KZX1CPKxom92kGglwt2QHO1SQxFNgal7/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19gIc0ZZQm4g9dDwp1dtxhURnCteRIlhK/view)

#### Bảng trích xuất mẫu `mwg_monthly_business_metrics.csv` (5/432 dòng đầu × 11 cột):
<div class="overflow-x-auto">

| Month | Region | Store_Cluster | Category | Website_Traffic | Total_Orders | New_Customers | Revenue_VND | COGS_VND | Marketing_Spend_VND | Operating_Cost_VND |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 1 | Điện thoại | 40785 | 1112 | 451 | 12635336000 | 10803212000 | 481310000 | 771733000 |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 2 | Điện thoại | 39306 | 970 | 387 | 11479887000 | 9815303000 | 456822000 | 688786000 |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 3 | Điện thoại | 39370 | 1060 | 447 | 11990488000 | 10251867000 | 433930000 | 721436000 |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 4 | Điện thoại | 41880 | 1058 | 442 | 12403373000 | 10604884000 | 451794000 | 803417000 |
| 2025-01 | Miền Bắc | Miền Bắc - Cụm 5 | Điện thoại | 39517 | 979 | 381 | 11216066000 | 9589736000 | 438264000 | 715880000 |

</div>

#### Định nghĩa chuẩn các chỉ số tài chính & Marketing áp dụng trong bài:
- **Lợi nhuận gộp (`Gross Profit`):** `Revenue_VND - COGS_VND` (lợi nhuận còn lại sau khi trừ giá vốn hàng bán).
- **Lợi nhuận ròng (`Net Profit`):** `Gross_Profit_VND - Marketing_Spend_VND - Operating_Cost_VND` (lợi nhuận cuối cùng sau khi trừ toàn bộ chi phí tiếp thị và vận hành).
- **Biên lợi nhuận gộp (`Gross Margin %`):** `Tổng Gross_Profit_VND / Tổng Revenue_VND`.
- **Biên lợi nhuận ròng (`Net Margin %`):** `Tổng Net_Profit_VND / Tổng Revenue_VND`.
- **Giá trị đơn hàng trung bình (`AOV`):** `Tổng Revenue_VND / Tổng Total_Orders`.
- **Tỷ lệ chuyển đổi (`CVR %`):** `Tổng Total_Orders / Tổng Website_Traffic`.
- **Chi phí trên mỗi đơn hàng (`CPA` — Cost Per Acquisition):** `Tổng Marketing_Spend_VND / Tổng Total_Orders`.

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`mwg_monthly_business_metrics.csv`:** 432 dòng dữ liệu sạch (6 tháng × 3 khu vực × 4 ngành hàng × 6 cụm điểm bán MWG).
  - Tổng số đơn hàng (`SUM Total_Orders`): **518,852** đơn.
  - Tổng doanh thu (`SUM Revenue_VND`): **2,497,598,094,000 VNĐ**.
  - Tổng lợi nhuận gộp (`SUM Gross_Profit_VND`): **442,721,481,000 VNĐ**.
  - Tổng lợi nhuận ròng (`SUM Net_Profit_VND`): **180,736,788,000 VNĐ**.
- **`mwg_category_kpi_benchmarks.csv`:** Bảng chuẩn KPI mục tiêu gồm **12 dòng** (`BM-S06-01` đến `BM-S06-12`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 60 phút)

### Nhiệm vụ 1: Tính các cột chỉ số cấp dòng với công thức chống lỗi `IFERROR` (10 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S06_[HoTen]_[MaSV]`, nhập `mwg_monthly_business_metrics.csv` vào tab `01_Raw_Data` (bật `Convert = Yes`) và nhân bản sang tab `02_KPI_Calculation`.
2. Trên tab `02_KPI_Calculation`, bổ sung 6 cột tính toán bằng công thức (bọc `IFERROR(..., 0)` cho toàn bộ phép chia):
   - `Gross_Profit_VND` (`=H2-I2`)
   - `Net_Profit_VND` (`=H2-I2-J2-K2`)
   - `AOV_VND` (`=IFERROR(H2/F2, 0)`)
   - `Net_Margin_Pct` (`=IFERROR(Net_Profit_VND/H2, 0)`, định dạng `%`)
   - `CVR_Pct` (`=IFERROR(F2/E2, 0)`, định dạng `%`)
   - `CPA_VND` (`=IFERROR(J2/F2, 0)`)

### Nhiệm vụ 2: Lập Bảng tổng hợp KPI bằng `SUMIF`/`SUMIFS` có khóa `$` (20 phút — Vận dụng nâng cao — 30%)
Tạo tab `03_KPI_Summary` và xây dựng 2 bảng tổng hợp hoàn toàn bằng công thức động (`SUMIF`, `SUMIFS`, `AVERAGEIFS`, khóa tuyệt đối `$`):
1. **Bảng 1 — Hiệu quả theo 4 Ngành hàng (`Category`):** Tính Tổng Doanh thu, % Tỷ trọng Doanh thu, Tổng Lợi nhuận gộp, `Gross Margin %`, Tổng Lợi nhuận ròng, `Net Margin %`, `AOV` và `CPA` (tính từ Tổng tử số / Tổng mẫu số). Đối chiếu với ngưỡng chuẩn trong `mwg_category_kpi_benchmarks.csv`.
2. **Bảng 2 — Ma trận Doanh thu & CVR theo Khu vực (`Region`) × Ngành hàng (`Category`):** Dùng `SUMIFS` đối chiếu Doanh thu và tính `CVR` tổng hợp (`=IFERROR(SUMIFS(Orders)/SUMIFS(Traffic), 0)`).

### Nhiệm vụ 3: Tính tăng trưởng theo tháng (`MoM Growth`) và phân tích đối chiếu (15 phút — Phân tích — 30%)
Trên tab `03_KPI_Summary`, lập **Bảng 3 — Diễn biến Doanh thu & Lợi nhuận 6 tháng (`2025-01` đến `2025-06`)**:
1. Dùng `SUMIF` tính Tổng Doanh thu và Tổng Lợi nhuận ròng từng tháng; tính **`MoM Growth %`** từ tháng 2 đến tháng 6 (`=(DT_Thang_Nay - DT_Thang_Truoc) / DT_Thang_Truoc`).
2. Trả lời 2 câu hỏi phân tích ngắn:
   - Ngành hàng nào chiếm tỷ trọng doanh thu cao nhất nhưng biên lợi nhuận mỏng nhất, và ngành hàng nào có biên lợi nhuận tốt nhất cùng `CPA` thấp nhất?
   - Khu vực nào có `CVR` thấp hơn mặt bằng chung so với ngưỡng `Target_CVR_Pct`?

### Nhiệm vụ 4: Đề xuất tối ưu cơ cấu danh mục và chuyển đổi (15 phút — Sáng tạo — 20%)
Dựa trên hệ thống KPI vừa tính toán:
1. Đề xuất **02 giải pháp cải thiện lợi nhuận ròng** cho MWG trong nửa cuối năm 2025 (tập trung bán chéo từ nhóm ngành kéo lưu lượng sang nhóm biên lợi nhuận cao, hoặc tối ưu `CVR` tại khu vực yếu nhất).
2. Chỉ rõ **chỉ số mục tiêu (`Target Metric`)** định lượng để đo lường từng giải pháp sau 3 tháng triển khai.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S06_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: Nguyên trạng 432 dòng dữ liệu gốc.
   - Tab `02_KPI_Calculation`: Đủ 6 cột chỉ số cấp dòng bọc `IFERROR`.
   - Tab `03_KPI_Summary`: Đủ 3 bảng tổng hợp KPI dùng 100% công thức động (`SUMIF`/`SUMIFS` có `$`), khớp tuyệt đối Control Totals.
2. **Phiếu trình bày bài làm:** Điền bảng kết quả và nhận định vào `BTTH/DA101_S06_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Tính toán 6 cột chỉ số cấp dòng và chống lỗi (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đúng công thức 100% cả 6 cột trên toàn bộ 432 dòng, bọc `IFERROR` và định dạng tiền tệ/phần trăm chuẩn mực.
  - *Khá (1.4 – 1.7):* Đúng công thức nhưng thiếu `IFERROR` hoặc định dạng đơn vị chưa thống nhất.
  - *Trung bình (1.0 – 1.3):* Nhầm lẫn giữa `Gross Profit` và `Net Profit` hoặc sai công thức `CVR`/`CPA`.
  - *Chưa đạt (< 1.0):* Nhiều lỗi `#DIV/0!`, `#VALUE!` hoặc thiếu quá nửa số cột yêu cầu.
- **Tiêu chí 2 — Bảng tổng hợp `SUMIF`/`SUMIFS` đúng nguyên lý tỷ lệ (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Dùng chính xác `SUMIF`/`SUMIFS` khóa `$`; tính `Gross Margin`, `Net Margin`, `AOV`, `CVR`, `CPA` tổng hợp bằng **Tổng tử số / Tổng mẫu số** (không mắc lỗi lấy `AVERAGE` của cột `%`).
  - *Khá (2.1 – 2.6):* Đúng công thức tổng tiền nhưng mắc lỗi lấy trung bình cộng cho 1 chỉ số tỷ lệ.
  - *Trung bình (1.5 – 2.0):* Chỉ hoàn thành 1 trong 2 bảng hoặc nhập tay điều kiện.
  - *Chưa đạt (< 1.5):* Công thức `SUMIFS` sai thứ tự đối số hoặc báo lỗi toàn bảng.
- **Tiêu chí 3 — Tính `MoM Growth` và phân tích đối chiếu đa chiều (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Tính đúng `MoM Growth` 5 tháng liên tiếp; đối soát khớp Control Totals (`2,497,598,094,000 VNĐ` doanh thu, `180,736,788,000 VNĐ` lợi nhuận ròng); nhận diện sắc nét cấu trúc doanh thu – biên lợi nhuận giữa `Điện thoại` và `Phụ kiện`.
  - *Khá (2.1 – 2.6):* Đúng công thức MoM nhưng phân tích chưa chỉ rõ mối liên hệ giữa `CPA`, `Margin` và cơ cấu ngành hàng.
  - *Trung bình (1.5 – 2.0):* Sai mẫu số trong công thức MoM hoặc nhận định rời rạc.
  - *Chưa đạt (< 1.5):* Thiếu bảng diễn biến theo tháng và phần phân tích.
- **Tiêu chí 4 — Đề xuất giải pháp và chỉ số đo lường (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* 2 giải pháp bám chặt số liệu MWG, có chỉ số đo lường định lượng (`Target Metric`) cụ thể, khả thi.
  - *Khá (1.4 – 1.7):* Giải pháp hợp lý nhưng thiếu chỉ số đo lường định lượng.
  - *Trung bình (1.0 – 1.3):* Đề xuất chung chung, tách rời kết quả phân tích.
  - *Chưa đạt (< 1.0):* Không có đề xuất hành động.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Kiểm tra tổng cộng doanh thu của Bảng 1 (theo Ngành hàng), Bảng 2 (theo Khu vực) và Bảng 3 (theo Tháng) phải **khớp nhau tuyệt đối** với tổng doanh thu ở `01_Raw_Data` (**2,497,598,094,000 VNĐ**).
- Mở quyền xem (`Viewer`) tệp Google Sheets trước khi nộp link trong Phiếu trình bày bài làm.

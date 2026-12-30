# Bài thực hành Session 09: Xây dựng Bảng tổng hợp Đa chiều (Pivot Table) — Phân tích Doanh số Khu vực Vinamilk

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 09 — Bảng tổng hợp (Pivot table) (Buổi Lý thuyết)
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức:** Cá nhân
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S09_Phieu_Trinh_Bay_Bai_Lam.md`)
- **Chuẩn đầu ra liên kết:** `CLO3` (Tổng hợp và tính toán chỉ số đa chiều bằng Pivot Table), `CLO5` (Phân tích bài toán kinh doanh và đề xuất định hướng).

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Khởi tạo và cấu hình thành thạo **Pivot Table** trên Google Sheets qua 4 khu vực cốt lõi: `Rows`, `Columns`, `Values`, `Filters`.
- Áp dụng **Filter** trong Pivot Table để loại bỏ chính xác 30 bản ghi `Đã hủy/Điều chỉnh` trước khi tổng hợp doanh thu và lợi nhuận.
- Thực hiện sắp xếp xếp hạng (`Sort by Descending`), hiển thị cơ cấu tỷ trọng (`Show as → % of grand total`), tính biên lợi nhuận gộp từ tổng giá trị và phân tích diễn biến theo 4 quý.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Phân tích Bán hàng Toàn quốc (National Sales Analyst)** tại **Công ty Cổ phần Sữa Việt Nam (Vinamilk)**.

### Tình huống kinh doanh
Trước cuộc họp tổng kết năm 2025, Giám đốc Kinh doanh Toàn quốc cần ngay các góc nhìn tổng hợp từ 600 bản ghi doanh số theo Quý, Khu vực, Tỉnh/Thành, Kênh phân phối (`GT (Truyền thống)`, `MT (Siêu thị)`, `E-commerce`) và 4 Dòng sản phẩm (`Sữa tươi`, `Sữa chua`, `Sữa bột trẻ em`, `Sữa hạt & Dinh dưỡng`). Thay vì viết hàng chục công thức `SUMIFS` phức tạp, bạn có 60 phút để dựng hệ thống **Pivot Table** linh hoạt giúp Ban lãnh đạo nhìn rõ cấu trúc thị trường và động lực tăng trưởng của từng kênh.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 09):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1zv2gPsm4S6XAc4_cVn2mDA20CYf8gSOp)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`vinamilk_regional_sales_2025.csv`** *(600 dòng × 10 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/11B-B3_YtbrKm-vXgPcsdAQsSf5TJZql9zLOdIZ6GCAA/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/14Kp3Co1yFwT5Wos6v7FY_d6dpIdeiFa3/view)
  - **`vinamilk_distributor_targets_2025.csv`** *(12 dòng × 8 cột — Bảng chỉ tiêu 12 Tỉnh/Thành chuẩn gồm `Distributor_Code`, `Province`, `Region`, `Market_Tier`, `Annual_Target_Rev_Million_VND`, `Target_Gross_Margin_Pct`, `Max_Adjust_Rate_Pct`, `Target_Note` — dùng đối chiếu trực tiếp mức biên lợi nhuận gộp mục tiêu `38.5%` và chỉ tiêu doanh thu năm `Annual_Target_Rev_Million_VND` của các tỉnh dẫn đầu)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Umh0Hd0gI81Pgbu6tCHijGpX2Cz3QPt__Fk0fqLhQl8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1NPXIPx9ciNMfEATH_rfitN_M9Gws-2fo/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1YfB9_YLB8Vx5pk5W9JALeniIzjBUZUoZ/view)

#### Bảng trích xuất mẫu `vinamilk_regional_sales_2025.csv` (5/600 dòng đầu × 10 cột):
<div class="overflow-x-auto">

| Record_ID | Quarter | Region | Province | Channel | Product_Line | Units_Sold_Cartons | Revenue_Million_VND | Gross_Profit_Million_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| VNM25-0011 | Q3-2025 | Miền Nam | Cần Thơ | GT (Truyền thống) | Sữa bột trẻ em | 765 | 906.45 | 426.44 | Đã hủy/Điều chỉnh |
| VNM25-0210 | Q2-2025 | Miền Trung | Nghệ An | GT (Truyền thống) | Sữa hạt & Dinh dưỡng | 1179 | 629.65 | 263.40 | Hoàn thành |
| VNM25-0494 | Q2-2025 | Miền Bắc | Hà Nội | E-commerce | Sữa tươi | 1542 | 605.28 | 183.78 | Hoàn thành |
| VNM25-0010 | Q2-2025 | Miền Nam | Cần Thơ | MT (Siêu thị) | Sữa tươi | 716 | 267.37 | 82.76 | Đã hủy/Điều chỉnh |
| VNM25-0410 | Q2-2025 | Miền Bắc | Hà Nội | MT (Siêu thị) | Sữa chua | 1017 | 336.54 | 120.65 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`vinamilk_regional_sales_2025.csv`:** **600 bản ghi** năm 2025 gồm đúng **570 bản ghi `Hoàn thành`** và **30 bản ghi `Đã hủy/Điều chỉnh`** (bắt buộc loại bỏ qua `Filters` trong mọi Pivot Table).
  - Tổng doanh thu đơn Hoàn thành (`SUM Revenue_Million_VND`): **405,740.45 Triệu VNĐ**.
  - Tổng lợi nhuận gộp đơn Hoàn thành (`SUM Gross_Profit_Million_VND`): **163,862.04 Triệu VNĐ** (`Gross Margin` toàn hệ thống = `163,862.04 / 405,740.45` = **40.39%**).
- **`vinamilk_distributor_targets_2025.csv`:** Bảng chỉ tiêu chuẩn gồm **12 dòng** (`NPP-01` đến `NPP-12`), biên lợi nhuận gộp mục tiêu `38.5%`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 60 phút)

### Nhiệm vụ 1: Khởi tạo Pivot Table 1 phân cấp Khu vực/Tỉnh × Kênh có bộ lọc chuẩn (10 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S09_[HoTen]_[MaSV]`, nhập `vinamilk_regional_sales_2025.csv` vào tab `01_Raw_Data` (bật `Convert = Yes`).
2. Tạo **Pivot Table 1** trên tab mới `02_Pivot_Region_Channel` với cấu hình chuẩn:
   - `Rows`: `Region` (cấp 1) và `Province` (cấp 2). Thiết lập thứ tự rõ ràng theo 2 cấp: **sắp xếp các khu vực (`Region`) theo tổng doanh thu giảm dần; trong từng khu vực, sắp xếp các tỉnh/thành (`Province`) theo tổng doanh thu giảm dần**.
   - `Columns`: `Channel` (`GT (Truyền thống)`, `MT (Siêu thị)`, `E-commerce`).
   - `Values`: `SUM of Revenue_Million_VND`.
   - `Filters`: `Order_Status` → **chỉ chọn `Hoàn thành`** (đối chiếu `Grand Total` khớp **405,740.45 Triệu VNĐ**).

### Nhiệm vụ 2: Dựng Pivot Table 2A (Cơ cấu & Biên gộp sản phẩm) và 2B (Kênh × 4 Quý) (15 phút — Vận dụng nâng cao — 30%)
Trên tab mới `03_Pivot_Product_Quarter` (cả 2 bảng đều gắn `Filters: Order_Status = Hoàn thành`):
1. **Pivot Table 2A — Cơ cấu Dòng sản phẩm:**
   - `Rows`: `Product_Line` (`Sort by: SUM of Revenue_Million_VND`, `Descending`).
   - `Values`: (1) `SUM of Revenue_Million_VND` (Default), (2) `SUM of Revenue_Million_VND` (`Show as → % of grand total`), (3) `SUM of Gross_Profit_Million_VND`.
   - Thêm cột tính `Gross Margin (%)` ngay bên cạnh bảng bằng tham chiếu ô thực tế trên Google Sheets: ví dụ `=IFERROR(D5/B5, 0)` *(trong đó `D5` là ô `SUM of Gross_Profit_Million_VND`, `B5` là ô `SUM of Revenue_Million_VND` của dòng sản phẩm tương ứng — tuyệt đối tính từ Tổng lợi nhuận gộp chia Tổng doanh thu, không lấy trung bình cộng tỷ lệ cấp dòng)*.
2. **Pivot Table 2B — Xu hướng Kênh phân phối qua 4 Quý:**
   - `Rows`: `Channel` | `Columns`: `Quarter` (`Q1-2025` đến `Q4-2025`) | `Values`: `SUM of Revenue_Million_VND`.
   - Thêm 1 cột công thức bên cạnh tính `% Tăng trưởng Q4 vs Q1` bọc `IFERROR` để xử lý an toàn trường hợp doanh thu kỳ gốc bằng `0`: ví dụ `=IFERROR((E15-B15)/B15, 0)` *(trong đó `E15` là doanh thu `Q4-2025`, `B15` là doanh thu `Q1-2025`)*.

### Nhiệm vụ 3: Đọc hiểu dữ liệu đa chiều và lý giải yếu tố ưu tiên (15 phút — Phân tích — 30%)
Dựa trực tiếp vào số liệu trên `02_Pivot_Region_Channel` và `03_Pivot_Product_Quarter` (đối chiếu thêm `Target_Gross_Margin_Pct = 38.5%` và `Annual_Target_Rev_Million_VND` tại `vinamilk_distributor_targets_2025.csv`), trả lời 3 câu hỏi nghiệp vụ vào Phiếu trình bày:
1. Khu vực nào và 2 tỉnh/thành phố nào đóng góp doanh thu lớn nhất toàn quốc (đối chiếu nhanh với `Annual_Target_Rev_Million_VND` trong bảng chỉ tiêu)? Kênh phân phối nào chiếm tỷ trọng doanh thu chủ lực?
2. Kênh phân phối nào có **tốc độ tăng trưởng doanh thu Q4 vs Q1 cao nhất (%)**? Giải thích ngắn gọn ý nghĩa của sự dịch chuyển kênh này đối với cấu trúc doanh số năm 2026.
3. So sánh sự khác biệt giữa dòng sản phẩm có **doanh thu lớn nhất** và dòng sản phẩm có **biên lợi nhuận gộp (`Gross Margin %`) cao nhất** (so sánh với chuẩn mục tiêu `38.5%`), đồng thời chỉ ra **01 yếu tố ưu tiên** cần Ban Giám đốc theo dõi sát để cân bằng tăng trưởng doanh thu và biên lợi nhuận.

### Nhiệm vụ 4: Đề xuất định hướng phân bổ kênh 2026 & Thiết kế bản cấu hình Pivot mở rộng (20 phút — Sáng tạo — 20%)
Với **ràng buộc thực tế**: tổng ngân sách khuyến mãi/marketing năm 2026 **không tăng quá `10%`** so với năm 2025 và **không mở thêm nhà phân phối mới** trong 6 tháng đầu năm:
1. Đề xuất **02 định hướng chiến lược kênh và danh mục sản phẩm** cho Vinamilk năm 2026. Mỗi định hướng bắt buộc nêu đủ 3 cấu phần: *Căn cứ số liệu từ Pivot → Mục tiêu KPI kỳ vọng (có con số/tỷ lệ) → Điều kiện triển khai khả thi trong ràng buộc*.
2. **Mô tả bản thiết kế cấu hình 01 Pivot Table thứ 3** vào Phiếu trình bày *(đây là sản phẩm thiết kế kiểm chứng, không bắt buộc dựng bảng thực tế trên Google Sheets)*: nêu rõ trường đặt vào `Rows`, `Columns`, `Values`, `Filters` và câu hỏi quản trị cụ thể mà bảng này trả lời.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S09_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: Nguyên trạng 600 dòng.
   - Tab `02_Pivot_Region_Channel`: Pivot Table 1 đúng cấu hình, đã lọc `Hoàn thành` và sắp xếp giảm dần.
   - Tab `03_Pivot_Product_Quarter`: Đủ Pivot Table 2A (kèm tỷ trọng và `Gross Margin %`) và Pivot Table 2B (kèm tăng trưởng Q4 vs Q1), đã lọc `Hoàn thành`.
2. **Phiếu trình bày bài làm:** Hoàn chỉnh `BTTH/DA101_S09_Phieu_Trinh_Bay_Bai_Lam.md` kèm đường dẫn Google Sheets (`Viewer`).

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Khởi tạo Pivot Table 1 phân cấp đúng cấu hình và Filter chuẩn (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đúng phân cấp `Region → Province` theo `Channel`, có bộ lọc `Order_Status = Hoàn thành`, sắp xếp giảm dần theo doanh thu và `Grand Total` khớp **405,740.45 Triệu VNĐ**.
  - *Khá (1.4 – 1.7):* Đúng bố cục bảng nhưng quên sắp xếp giảm dần hoặc thiếu cấp `Province`.
  - *Trung bình (1.0 – 1.3):* Quên áp dụng `Filter` khiến cộng nhầm 30 dòng `Đã hủy/Điều chỉnh`.
  - *Chưa đạt (< 1.0):* Tạo bảng thủ công thay vì dùng Pivot Table.
- **Tiêu chí 2 — Thiết lập Pivot Table 2A & 2B với tỷ trọng `%`, Biên gộp và Xu hướng Quý (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Cấu hình chuẩn `Show as % of grand total`, tính đúng `Gross Margin (%)` bằng Tổng lợi nhuận gộp / Tổng doanh thu (khớp tổng **163,862.04 Triệu VNĐ**) và dựng đủ bảng Kênh × 4 Quý kèm `% Q4 vs Q1`.
  - *Khá (2.1 – 2.6):* Đủ 2 bảng nhưng thiếu cột `Gross Margin %` hoặc quên lọc `Order_Status` ở 1 trong 2 bảng.
  - *Trung bình (1.5 – 2.0):* Chỉ hoàn thiện 1 bảng Pivot hoặc mắc lỗi lấy trung bình cộng tỷ lệ.
  - *Chưa đạt (< 1.5):* Pivot Table cấu hình sai trường dẫn đến bảng không đọc được.
- **Tiêu chí 3 — Phân tích đa chiều và lập luận dựa trên bằng chứng từ Pivot Table (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Trả lời chính xác 100% cả 3 câu hỏi với số liệu khớp Pivot Table và bảng chỉ tiêu; lý giải sắc nét ý nghĩa dịch chuyển kênh, đối chiếu dòng dẫn đầu doanh thu với dòng dẫn đầu biên lợi nhuận gộp và nêu rõ yếu tố ưu tiên cần theo dõi.
  - *Khá (2.1 – 2.6):* Đúng số liệu chính nhưng phần giải thích nguyên nhân hoặc liên hệ yếu tố ưu tiên còn sơ lược.
  - *Trung bình (1.5 – 2.0):* Chủ yếu đọc lại con số Grand Total, thiếu lập luận đối chiếu đa chiều.
  - *Chưa đạt (< 1.5):* Số liệu trích dẫn sai lệch do chưa lọc dữ liệu.
- **Tiêu chí 4 — Đề xuất chiến lược 2026 khả thi và bản thiết kế Pivot Table mở rộng (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* 2 định hướng chiến lược bám sát số liệu Vinamilk, có mục tiêu KPI kỳ vọng và tuân thủ ràng buộc ngân sách/NPP; bản thiết kế Pivot Table thứ 3 đủ 4 vùng (`Rows`, `Columns`, `Values`, `Filters`) gắn chặt mục tiêu kiểm chứng.
  - *Khá (1.4 – 1.7):* Đề xuất hợp lý nhưng thiếu KPI kỳ vọng hoặc chưa thể hiện rõ tính khả thi trong ràng buộc.
  - *Trung bình (1.0 – 1.3):* Thiếu một trong hai ý yêu cầu hoặc thiết kế Pivot thứ 3 chưa đủ 4 vùng.
  - *Chưa đạt (< 1.0):* Không có đề xuất.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Đối soát `Grand Total`: Tổng doanh thu của Pivot Table 1, 2A và 2B bắt buộc bằng nhau tuyệt đối (**405,740.45 Triệu VNĐ**); tổng lợi nhuận gộp ở 2A khớp **163,862.04 Triệu VNĐ**.
- Mở quyền xem (`Viewer`) Google Sheets và nộp kèm Phiếu trình bày bài làm lên LMS.

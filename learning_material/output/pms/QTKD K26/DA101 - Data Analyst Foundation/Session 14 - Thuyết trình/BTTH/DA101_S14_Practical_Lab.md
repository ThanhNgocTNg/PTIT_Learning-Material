# Dự án Thực hành Cuối môn & Thuyết trình (Session 14): Phân tích Chiến lược Tăng trưởng Đa kênh Năm 2025 — PNJ (Vàng bạc Đá quý Phú Nhuận)

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 14 — Thực hành cuối môn & Thuyết trình (Đánh giá Tổng kết Học phần)
- **Thời lượng thực hành & thuyết trình tại lớp:** 90 phút (Buổi thực hành chuyên sâu / đánh giá tổng hợp theo kế hoạch học phần — gồm 70 phút hoàn thiện phân tích & 20 phút thuyết trình/Q&A đại diện tại lớp)
- **Hình thức:** Nhóm 3 – 4 sinh viên (hoặc Cá nhân theo quy định lớp)
- **Phạm vi đánh giá:** Tổng hợp toàn bộ 5 Chuẩn đầu ra học phần (**CLO1 – CLO5**)

---

## 1. Mục tiêu Dự án Cuối môn
Dự án thực hành cuối môn & thuyết trình đánh giá toàn diện năng lực của một **Junior Data Analyst** sau khi hoàn thành học phần DA101:
- Tự chủ triển khai trọn vẹn quy trình phân tích dữ liệu trên Google Sheets từ tệp giao dịch thô **750 dòng** đến bảng dữ liệu sạch (`02_Clean_Data`), hệ thống 4 Pivot Table (`03_Analysis_Pivot`) và Dashboard 1 màn hình hoàn chỉnh (`04_Dashboard_Report`).
- Vận dụng đồng bộ toàn bộ kỹ thuật học phần: làm sạch cơ bản & nâng cao, tính toán hệ thống KPI Sales – Finance – Marketing theo đúng nguyên tắc **Tổng tử số / Tổng mẫu số**, tổng hợp đa chiều bằng Pivot Table và trực quan hóa chuẩn mực bằng Chart Editor.
- Trình bày **Câu chuyện Dữ liệu 4 phần (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`)** và **Thuyết trình bảo vệ 03 đề xuất chiến lược năm 2026** sắc sảo, quản trị tốt thời lượng (5–7 phút/nhóm) và phản biện trực tiếp bằng dữ liệu.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu Cuối môn

### Vai trò của bạn
Bạn là **Đội ngũ Tư vấn Phân tích Dữ liệu Chiến lược (Strategic Data Analytics Team)** báo cáo tại phiên họp Kế hoạch Kinh doanh 2026 của **Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)**.

### Tình huống kinh doanh
Năm 2025, PNJ đẩy mạnh chiến lược đa kênh (`Cửa hàng PNJ`, `Website PNJ.com.vn`, `Sàn TMĐT Mall`) song song với 4 bộ sưu tập (`KimCuong`, `Vang18K`, `BacSilver`, `QuaTang`) trên 4 vùng thị trường (`TP.HCM`, `Hà Nội & Miền Bắc`, `Miền Trung`, `Miền Tây`). Trước khi chốt ngân sách 2026, Hội đồng Quản trị đặt ra 4 câu hỏi chiến lược cần trả lời hoàn toàn bằng dữ liệu:
1. **Nhịp mùa vụ cả năm 2025** diễn biến ra sao — những tháng đỉnh nào quyết định doanh thu cả năm và giai đoạn thấp điểm (Tháng 5–7) có biến động chi phí ra sao?
2. **Cơ cấu danh mục sản phẩm:** Bộ sưu tập nào đóng góp lớn nhất cho **lợi nhuận gộp**, và bộ sưu tập nào đạt doanh thu / số đơn cao nhất trong **phân khúc khách hàng trẻ (`Customer_Segment = "Gen Z & Millennial"`)**?
3. **Hiệu quả 3 kênh bán hàng:** Biên lợi nhuận đóng góp của kênh `Sàn TMĐT Mall` trong giai đoạn **Tháng 5–7** biến động thế nào so với các tháng còn lại (xét theo `Discount Rate`, `Marketing / Revenue`, `Contribution Profit` và `Contribution Margin`)?
4. **Dư địa vùng thị trường:** Hai khu vực `Miền Tây` và `Miền Trung` đang có khoảng trống kênh bán hàng số (O2O: `Website` + `Sàn TMĐT Mall`) nào có thể khai thác trong năm 2026?

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 14):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1hDdWJUu_nXGY448SiZ1uDEthcgT2g3WU)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`pnj_final_capstone_raw_2025.csv`** *(750 dòng × 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1kiTosR75EvcSQgkVPHKQRhzLIO0wpHjQrUt371LTpBw/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1HMXiQEVnQEYAqQbhrvCZp2V-scs_sw1L/view)
  - **`pnj_collection_store_master.csv`** *(7 dòng × 8 cột — Bảng danh mục 7 mã `Collection_SKU_Combo` gồm `Master_ID`, `Collection_SKU_Combo`, `Collection_Code`, `Collection_Name`, `Primary_Segment`, `Target_Gross_Margin_Pct`, `Target_Contribution_Margin_Pct`, `Max_Discount_Rate_Pct` — đối chiếu trực tiếp theo mã `Collection_SKU_Combo` hoặc `Collection` sau khi tách để so sánh biên thực tế và trần chiết khấu với mục tiêu)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1UOfpCiwl3nBalM6dLlErKar4yAxTfBHFjDitTGgiEr0/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1EHTti5Pio5nEHs0lwhVHMQbB1jBkbrU9/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1a1K4hprBLIWcmPRzVdzHN9_ylP5-LgiU/view)

#### Bảng trích xuất mẫu `pnj_final_capstone_raw_2025.csv` (5/750 dòng đầu × 12 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date_Raw | Region_Raw | Channel_Raw | Collection_SKU_Combo | Customer_Segment | Quantity | Unit_Price_Raw | Discount_VND | COGS_VND | Marketing_Cost_VND | Order_Status_Raw |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| PNJ25-7209 | 03-19-2025 | Miền Tây | cua hang pnj | BacSilver-BS03 | Gen Z & Millennial | 1 | 1.850.000 VNĐ | 40000 | 960000 | 90000 | hoàn thành |
| PNJ25-7221 | 18/11/2025 | TP.HCM | TMĐT | BacSilver-BS03 | Gen Z & Millennial | 1 | 1,850,000 VND | 90000 | 960000 | 120000 | Hoàn thành |
| PNJ25-7270 | 2025-03-03 | TP.HCM | Cửa hàng PNJ | Vang18K-VG01 | Khách Gia đình & Cưới | 2 | 14.200.000 VNĐ | 890000 | 20450000 | 1490000 | Hoàn thành |
| PNJ25-7261 | 11-11-2025 | HCM | Cửa hàng PNJ | KimCuong-KC02 | Khách VIP & Đầu tư | 2 | 48.000.000 VNĐ | 3460000 | 53760000 | 4040000 | Hoàn thành |
| PNJ25-7200 | 2025-12-26 | TP.HCM | Sàn TMĐT Mall | QuaTang-QT04 | Khách Gia đình & Cưới | 2 | 5.800.000đ | 250000 | 7420000 | 530000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`pnj_final_capstone_raw_2025.csv`:** **750 dòng thô** → sau khi loại **30 dòng trùng `Order_ID`** còn **720 đơn duy nhất**.
- **Phân bổ trạng thái & lỗi sau khử trùng (720 đơn):** `Hoàn thành` (**627**), `Đã hủy` (**93**); **16 dòng `Quantity` lỗi** (âm, bằng 0 hoặc ô rỗng).
- **Tập đơn Hoàn thành hợp lệ (`Valid & Completed`):** **613 đơn**.
  - Tổng doanh thu thuần hợp lệ (`SUM Net_Revenue_VND`): **14,452,730,000 VNĐ**.
  - Tổng lợi nhuận gộp (`SUM Gross_Profit_VND`): **5,142,960,000 VNĐ**.
  - Tổng lợi nhuận đóng góp sau Marketing (`SUM Contribution_Profit_VND`): **4,287,310,000 VNĐ**.
- **`pnj_collection_store_master.csv`:** Bảng danh mục chuẩn gồm **7 dòng** (`PNJ-COL-01` đến `PNJ-COL-07`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành & thuyết trình (Tổng thời lượng: 90 phút)

> **Cơ sở phân bổ thời lượng 90 phút bài đánh giá tổng kết:** **70 phút thực hành nhóm** (`Nhiệm vụ 1: 15'`, `Nhiệm vụ 2: 20'`, `Nhiệm vụ 3: 20'`, `Nhiệm vụ 4A — Hoàn thiện Data Story & Đề xuất: 15'`) + **20 phút thuyết trình & phản biện trực tiếp** (`Nhiệm vụ 4B`: 2–3 nhóm đại diện trình bày `5–7 phút/nhóm + 3 phút Q&A`; các nhóm còn lại nộp bài hoàn chỉnh lên LMS và phản biện chéo/trình bày theo phân ca của giảng viên).

### Nhiệm vụ 1: Kiểm toán & Làm sạch toàn diện bộ dữ liệu 750 dòng (15 phút — Vận dụng cơ bản — CLO2 — 2.0 điểm)
1. Tạo tệp Google Sheets `DA101_Final_PNJ_[TenNhom/HoTen]` với đủ 4 tab: `01_Raw_Data`, `02_Clean_Data`, `03_Analysis_Pivot`, `04_Dashboard_Report`.
2. Nhập `pnj_final_capstone_raw_2025.csv` vào `01_Raw_Data` (`Convert = No`) và lập bảng kiểm soát đối chiếu số bản ghi qua từng bước (`750` thô → `30` trùng → `720` duy nhất → `16` lỗi `Quantity` & `93` hủy → `613` đơn Hoàn thành hợp lệ).
3. Làm sạch và cố định (`Paste Values Only`) trên `02_Clean_Data`:
   - **Quy tắc loại trùng:** Xóa đúng **30 dòng trùng `Order_ID`** bằng `Remove duplicates` theo cột `Order_ID` theo nguyên tắc **giữ lại bản ghi đầu tiên hợp lệ** (còn đúng **720 đơn duy nhất**).
   - **Quy tắc chuẩn hóa 3 định dạng ngày:** Dấu `/` = chuẩn Việt Nam `DD/MM/YYYY`; bắt đầu `2025-` = chuẩn ISO `YYYY-MM-DD`; dấu `-` không bắt đầu `2025` = chuẩn Mỹ `MM-DD-YYYY`. Áp dụng 3 bước lọc Filter + `LEFT/MID/RIGHT + DATE` về `yyyy-mm-dd`, trích xuất `Month` (`1`–`12`) và `Quarter` (`Q1`–`Q4`).
   - Chuẩn hóa đồng nhất `Region` (`TP.HCM`, `Hà Nội & Miền Bắc`, `Miền Trung`, `Miền Tây`), `Channel` (`Cửa hàng PNJ`, `Website PNJ.com.vn`, `Sàn TMĐT Mall`) và `Order_Status` (`Hoàn thành`, `Đã hủy`).
   - **Quy tắc ánh xạ `Collection_SKU_Combo`:** Dùng `=SPLIT(..., "-")` tách phần trước dấu `-` thành `Collection` (`KimCuong`, `Vang18K`, `BacSilver`, `QuaTang`) và phần sau thành `SKU_Group`, đối chiếu trực tiếp với 7 mã trong `pnj_collection_store_master.csv` *(nếu phát sinh mã không khớp danh mục chuẩn thì gắn cờ kiểm tra, không tự ý sửa đổi)*. Ép kiểu `Unit_Price_Raw` sang số nguyên `Unit_Price_VND`.
   - Quy tắc gắn `Valid_Flag` (dùng `IF`, `AND`, `ISNUMBER`): `"Hợp lệ"` khi `Order_Status = "Hoàn thành"` và `Quantity > 0` (**613 đơn**); `"Lỗi số lượng"` khi `Quantity <= 0` hoặc rỗng (**16 dòng**); `"Đã hủy"` cho các đơn còn lại.

### Nhiệm vụ 2: Tính toán hệ thống KPI & Dựng 4 bảng Pivot Table cấu hình chuẩn (20 phút — Vận dụng nâng cao — CLO3 — 2.5 điểm)
1. Trên `02_Clean_Data`, tính 4 cột tài chính cho tập đơn `Valid_Flag = "Hợp lệ"` (đơn lỗi/hủy trả về `0`):
   - `Gross_Revenue_VND = IF(Valid_Flag="Hợp lệ", Quantity * Unit_Price_VND, 0)`
   - `Net_Revenue_VND = IF(Valid_Flag="Hợp lệ", Gross_Revenue_VND - Discount_VND, 0)`
   - `Gross_Profit_VND = IF(Valid_Flag="Hợp lệ", Net_Revenue_VND - COGS_VND, 0)`
   - `Contribution_Profit_VND = IF(Valid_Flag="Hợp lệ", Gross_Profit_VND - Marketing_Cost_VND, 0)`
   *(Đối soát Control Totals: `14,452,730,000` DT thuần; `5,142,960,000` LN gộp; `4,287,310,000` LN đóng góp).*
2. Trên `03_Analysis_Pivot`, dựng **04 bảng Pivot Table** (cả 4 lọc `Filters: Valid_Flag = "Hợp lệ"`), áp dụng đúng công thức tỷ lệ **Tổng tử số / Tổng mẫu số** (tuyệt đối không lấy `AVERAGE` cấp đơn):
   - **Pivot 1 (Nhịp mùa vụ 12 Tháng):** `Rows: Month` (`1`–`12`), `Values: COUNTA Order_ID, SUM Net_Revenue_VND, SUM Contribution_Profit_VND`.
   - **Pivot 2 (4 Bộ sưu tập & Phân khúc trẻ):** `Rows: Collection` (Sort Descending theo DT), `Values: COUNTA Order_ID, SUM Net_Revenue_VND, SUM Gross_Profit_VND`; bổ sung cột `Revenue Share (%)`, `Gross Profit Share (%)`, `Gross Margin (%) = IFERROR(SUM Gross_Profit / SUM Net_Revenue, 0)` và `AOV = IFERROR(SUM Net_Revenue / Số đơn, 0)`. Kèm bảng phụ lọc `Customer_Segment = "Gen Z & Millennial"` để xác định bộ sưu tập dẫn đầu nhóm khách hàng trẻ.
   - **Pivot 3 (Hiệu quả 3 Kênh & So sánh Tháng 5–7 kênh Mall):** `Rows: Channel`, `Values: SUM Gross_Revenue_VND, SUM Discount_VND, SUM Net_Revenue_VND, SUM Marketing_Cost_VND, SUM Contribution_Profit_VND`. **Lưu ý mẫu số khác nhau (tránh tính nhầm):**
     + `Discount Rate (%) = IFERROR(SUM Discount_VND / SUM Gross_Revenue_VND, 0)` *(chia cho **Doanh thu gộp**)*
     + `Marketing / Revenue (%) = IFERROR(SUM Marketing_Cost_VND / SUM Net_Revenue_VND, 0)` *(chia cho **Doanh thu thuần**)*
     + `Contribution Margin (%) = IFERROR(SUM Contribution_Profit_VND / SUM Net_Revenue_VND, 0)` *(chia cho **Doanh thu thuần**)*
     Bổ sung bảng đối chiếu riêng kênh `Sàn TMĐT Mall` giữa **Tháng 5–7** và **các tháng còn lại** (lượng hóa mức chênh lệch, chỉ kết luận trong phạm vi bằng chứng dữ liệu).
   - **Pivot 4 (Ma trận Vùng × Kênh & Tỷ trọng Online):** `Rows: Region`, `Columns: Channel`, `Values: SUM Net_Revenue_VND`; bổ sung cột `Online Share (%) = IFERROR((Website + Sàn TMĐT Mall) / Tổng DT vùng, 0)`.

### Nhiệm vụ 3: Hoàn thiện Executive Dashboard 1 màn hình và Kết luận 4 câu hỏi HĐQT (20 phút — Phân tích — CLO4 — 2.5 điểm)
Thiết kế bảng điều khiển chuẩn trình chiếu trên `04_Dashboard_Report` (tắt `Gridlines`, màu nhấn thương hiệu nhất quán):
1. **Tầng trên — 4 Thẻ KPI Scorecard (công thức động, ghi rõ đơn vị & làm tròn):**
   - *KPI 1:* **Tổng Doanh thu thuần 2025** (`14.45 Tỷ VNĐ`, làm tròn 2 chữ số thập phân).
   - *KPI 2:* **Lợi nhuận đóng góp & Biên đóng góp** (`4.29 Tỷ VNĐ` | `Contribution Margin %`).
   - *KPI 3:* **Tổng Đơn hợp lệ & AOV** (`613 đơn` | `AOV` theo Triệu VNĐ).
   - *KPI 4:* **Tỷ lệ Đơn kênh Online (`Online Order Share %`)** (`(Đơn Website + Đơn Mall) / 613`).
2. **Tầng giữa — 04 Biểu đồ chuẩn mực (100% có Action Title, đơn vị tính rõ ràng trên các trục):**
   - *Biểu đồ 1 (Line Chart):* Nhịp mùa vụ `Net_Revenue_VND` 12 tháng.
   - *Biểu đồ 2 (Combo Chart 2 trục hoặc 2 Column tách):* So sánh 4 Bộ sưu tập về `Net_Revenue` (Tỷ VNĐ, trục trái bắt đầu từ `0`) và `Gross Margin (%)` (trục phải, `%`) — *ưu tiên Combo 2 trục có nhãn đơn vị đầy đủ, hoặc tách 2 Column Chart đặt cạnh nhau nếu muốn tránh hoàn toàn chênh lệch đơn vị*.
   - *Biểu đồ 3 (Clustered Bar Chart kèm cột đối chiếu Mall Tháng 5–7):* So sánh `Discount Rate (%)`, `Marketing / Revenue (%)` và `Contribution Margin (%)` của 3 kênh cả năm, **đặt thêm 1 nhóm cột bổ sung (hoặc biểu đồ phụ/chú thích số liệu)** tách riêng `Sàn TMĐT Mall (Tháng 5–7)` so với `Các tháng còn lại` để thể hiện rõ điểm rơi.
   - *Biểu đồ 4 (100% Stacked Bar Chart):* Cơ cấu tỷ trọng kênh tại 4 vùng thị trường làm nổi bật dư địa O2O tại `Miền Tây` và `Miền Trung`.
3. **Tầng dưới — Phân tích trả lời trực tiếp 4 câu hỏi HĐQT:** Khung tóm tắt kết luận trả lời đủ **4 câu hỏi chiến lược** (Mùa vụ 12 tháng, Bộ sưu tập & phân khúc Gen Z, Biến động biên lợi nhuận Mall Tháng 5–7, Dư địa O2O Miền Tây & Miền Trung) dựa trên số liệu thực tế từ 4 Pivot & 4 biểu đồ.

### Nhiệm vụ 4: Hoàn thiện Data Story, 03 Đề xuất Chiến lược 2026 & Thuyết trình Phản biện (35 phút: 15' chuẩn bị + 20' thuyết trình/Q&A — Sáng tạo — CLO5 — 3.0 điểm)
1. **Phần 4A — Hoàn thiện Câu chuyện Dữ liệu & Đề xuất (15 phút):** Hoàn thiện **Câu chuyện Dữ liệu 4 phần (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`)** và **03 đề xuất chiến lược 2026** (mỗi đề xuất ghi rõ: Vấn đề, Bằng chứng dữ liệu, Mục tiêu, Hành động, Phạm vi áp dụng, Bộ phận phụ trách, Thời hạn và KPI định lượng) trong Phiếu trình bày.
2. **Phần 4B — Thuyết trình & Phản biện trực tiếp tại lớp (20 phút chung cho phiên báo cáo: `5–7 phút/nhóm + 3 phút Q&A`):** Các nhóm đại diện trình chiếu trực tiếp trên màn hình `04_Dashboard_Report` và truy xuất nhanh số liệu trên `03_Analysis_Pivot`/`02_Clean_Data` khi trả lời phản biện của giảng viên và lớp.

---

## 4. Yêu cầu sản phẩm bàn giao Cuối môn
1. **Tệp Google Sheets (`DA101_Final_PNJ_[TenNhom/HoTen]`):** Đủ 4 tab (`01_Raw_Data`, `02_Clean_Data`, `03_Analysis_Pivot`, `04_Dashboard_Report`), mở quyền `Viewer`, không lỗi công thức.
2. **Phiếu trình bày bài làm Cuối môn:** Hoàn thành trọn vẹn `BTTH/DA101_S14_Phieu_Trinh_Bay_Bai_Lam.md` (gồm phân công nhóm, kiểm toán làm sạch, 4 Pivot, 4 KPI, 4 Biểu đồ, Storytelling 4 phần và 3 đề xuất chiến lược 2026).

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric Đánh giá Cuối môn & Thuyết trình — Thang 10 điểm)
Tổng điểm: **10.0 điểm** (khớp 100% cơ cấu điểm trên Phiếu trình bày: **2.0 + 2.5 + 2.5 + 3.0**):

- **Tiêu chí 1 — Kiểm toán & Làm sạch dữ liệu trên `02_Clean_Data` (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Xóa đúng **30 dòng trùng** (còn **720 đơn duy nhất**), chuẩn hóa 100% 3 định dạng ngày, 4 vùng, 3 kênh, tách đúng `Collection_SKU_Combo`, ép kiểu số giá bán, gắn `Valid_Flag` chuẩn cho **16 dòng lỗi số lượng** và đơn hủy (khớp **613 đơn hợp lệ**), đã `Paste Values Only` gọn đẹp.
  - *Khá (1.4 – 1.7):* Đạt 85–95% yêu cầu sạch, còn sót nhỏ ở 1 cột danh mục hoặc quên `Paste Values Only`.
  - *Trung bình (1.0 – 1.3):* Còn sót lỗi trùng lặp hoặc sai định dạng ngày trên một phần dữ liệu.
  - *Chưa đạt (< 1.0):* Dữ liệu chưa sạch làm sai lệch kết quả tài chính phía sau.
- **Tiêu chí 2 — Tính toán KPI & Hệ thống 4 bảng Pivot Table trên `03_Analysis_Pivot` (2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5):* Tính chính xác 100% 4 cột tài chính khớp Control Totals (`14,452,730,000` DT thuần; `5,142,960,000` LN gộp; `4,287,310,000` LN đóng góp); dựng đủ 4 Pivot lọc `Valid_Flag = "Hợp lệ"`, tính đúng mọi tỷ lệ từ tổng giá trị, có bảng phụ phân khúc `Gen Z & Millennial` và đối chiếu Tháng 5–7 kênh Mall.
  - *Khá (1.75 – 2.2):* Đủ 4 bảng nhưng thiếu đối chiếu Tháng 5–7 hoặc có 1 lỗi nhỏ khi tính tỷ lệ tổng hợp.
  - *Trung bình (1.25 – 1.7):* Chỉ hoàn thiện 2–3 bảng Pivot hoặc dùng `AVERAGE` cho tỷ lệ.
  - *Chưa đạt (< 1.25):* Thiếu hệ thống Pivot Table hoặc sai công thức tài chính.
- **Tiêu chí 3 — Thiết kế Dashboard 1 màn hình & Trực quan hóa trên `04_Dashboard_Report` (2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5):* Dashboard 1 màn hình thẩm mỹ cao (4 KPI Scorecards nối công thức động đúng đơn vị; 4 biểu đồ chọn đúng loại, xử lý tốt thang đo, có Action Title sắc bén; tắt `Gridlines`, có khung Storytelling tóm tắt).
  - *Khá (1.75 – 2.2):* Đủ 4 biểu đồ và Scorecards nhưng căn chỉnh bố cục chưa cân đối hoặc 1–2 tiêu đề chưa mang tính hành động.
  - *Trung bình (1.25 – 1.7):* Biểu đồ còn định dạng mặc định, thiếu Scorecard động.
  - *Chưa đạt (< 1.25):* Không có Dashboard hoàn chỉnh.
- **Tiêu chí 4 — Kể chuyện Dữ liệu 4 phần, 03 Đề xuất Chiến lược 2026 & Thuyết trình Phản biện (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Đủ 4 phần (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`) trả lời thuyết phục **4/4 câu hỏi HĐQT** bằng số liệu khớp 100%; đủ 3 đề xuất 2026 đầy đủ cấu phần có KPI định lượng; thuyết trình đúng `5–7 phút` và truy xuất kiểm chứng nhanh, chính xác trong Q&A.
  - *Khá (2.1 – 2.6):* Trả lời trọng tâm **3/4 câu hỏi HĐQT** có bằng chứng số liệu; đủ 3 đề xuất nhưng 1 đề xuất thiếu KPI cụ thể; phản biện Q&A tốt nhưng đôi lúc còn chậm khi mở số liệu chi tiết.
  - *Trung bình (1.5 – 2.0):* Chỉ trả lời được **1–2/4 câu hỏi HĐQT**, thiên về đọc lại số liệu trên biểu đồ, đề xuất chung chung hoặc vượt quá thời gian quy định.
  - *Chưa đạt (< 1.5):* Không thuyết trình, không trả lời được câu hỏi HĐQT hoặc không chứng minh được số liệu trong Q&A.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài Cuối môn
- Mọi thành viên nhóm bắt buộc nắm vững quy trình công thức trên tệp Google Sheets (giảng viên có thể chỉ định ngẫu nhiên bất kỳ thành viên nào giải trình thao tác làm sạch hoặc Pivot Table trong Q&A).
- Kiểm tra quyền truy cập `Viewer` cho tệp Google Sheets và nộp trọn bộ liên kết kèm Phiếu trình bày bài làm Cuối môn lên LMS đúng thời hạn.

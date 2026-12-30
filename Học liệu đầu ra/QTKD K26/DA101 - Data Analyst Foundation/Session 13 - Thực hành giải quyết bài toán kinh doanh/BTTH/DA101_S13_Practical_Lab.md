# Bài thực hành Session 13: Thực hành Giải quyết Bài toán Kinh doanh Đầu-Cuối — Tối ưu Biên lợi nhuận Đa kênh tại CellphoneS

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 13 — Thực hành giải quyết bài toán kinh doanh (Buổi Thực hành chuyên sâu End-to-End)
- **Chuẩn đầu ra liên kết:** `CLO2`, `CLO3`, `CLO4`, `CLO5`
- **Thời lượng thực hành tại lớp:** 90 phút (Buổi thực hành chuyên sâu / đánh giá tổng hợp theo kế hoạch học phần)
- **Hình thức:** Nhóm 2 – 3 sinh viên (hoặc Cá nhân theo phân công giảng viên)
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S13_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành dự án thực hành đầu-cuối 90 phút này, sinh viên có khả năng:
- Vận hành trọn vẹn **quy trình phân tích dữ liệu khép kín** trên một bài toán kinh doanh thực tế: Làm sạch dữ liệu thô → Tính toán chỉ số & Tổng hợp bằng Pivot Table → Trực quan hóa Dashboard 1 màn hình → Kể chuyện dữ liệu 4 phần.
- Phát hiện mối liên hệ chiến lược giữa **cơ cấu ngành hàng**, **tỷ lệ mua kèm bảo hành mở rộng (`Warranty_Attach`)**, **chi phí Marketing** và **biên lợi nhuận đóng góp** theo kênh bán hàng.
- Rèn luyện kỷ luật đối soát Control Totals và phối hợp nhóm chuẩn bị cho Dự án Cuối môn & Thuyết trình ở Session 14.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Nhóm Chuyên viên Phân tích Kinh doanh (Business Analytics Team)** tại **Hệ thống bán lẻ công nghệ CellphoneS**.

### Tình huống kinh doanh
Tổng kết 6 tháng đầu năm 2025 (`2025-01` đến `2025-06`), Ban Điều hành CellphoneS ghi nhận kênh `Website & Online` tăng trưởng doanh thu mạnh từ Quý 1 sang Quý 2 nhờ các chiến dịch Flash Sale `Smartphone`. Tuy nhiên, tổng lợi nhuận đóng góp sau chi phí Marketing của kênh Online lại không tăng tương xứng và biên lợi nhuận tụt xa so với `Cửa hàng trực tiếp`. Bạn được giao tệp dữ liệu 624 dòng xuất thô để thực hiện trọn vẹn quy trình 4 nhiệm vụ trong **90 phút**, giải mã nguyên nhân chênh lệch biên lợi nhuận và đề xuất giải pháp cho Quý 3/2025.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 13):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1KJMusgEDrPsFobqgaaAXYpMU6houJ-_o)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`cellphones_omnichannel_raw_2025.csv`** *(624 dòng × 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1oiNScRgWrX8g-VQtZSyzq4JP-ehhqxoVVohcwiS2bwo/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1JNbRoJ2LJVoqxXsmiLEYVjsKdqh2QKwU/view)
  - **`cellphones_warranty_margin_policy.csv`** *(7 dòng × 8 cột — Bảng chính sách chuẩn theo `Category_SKU_Combo` gồm `Target_Gross_Margin_Pct`, `Target_Warranty_Attach_Pct`, `Avg_Warranty_Margin_VND`, `Max_Mkt_To_Rev_Pct` — đối chiếu trực tiếp theo mã `Category_SKU_Combo` hoặc theo ngành hàng để so sánh hiệu quả thực tế với ngưỡng mục tiêu)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1JlvR2o38ccl8HAyrPsJxnpd1m5I7HIMooFEqNTlV0EU/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1byVYAMupVwgyaO6lalh5wFGSkXHh5U-G/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1RNbW-2iFRTGfrvkb_kwqLXstBNPL0Awm/view)

#### Bảng trích xuất mẫu `cellphones_omnichannel_raw_2025.csv` (5/624 dòng đầu × 12 cột):
<div class="overflow-x-auto">

| Order_ID | Order_Date_Raw | Region_Raw | Channel_Raw | Category_SKU_Combo | Customer_Segment | Quantity | Unit_Price_Raw | COGS_VND | Marketing_Cost_VND | Warranty_Attach | Order_Status_Raw |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| CPS25-6466 | 2025-03-27 | HN | Sàn TMĐT | Smartphone-IP16 | Khách cá nhân | 1 | 22,500,000 VND | 18112000 | 1583000 | Yes | Hoàn thành |
| CPS25-6559 | 01-01-2025 | TP.HCM | Shopee | Tablet-IPAD | Sinh viên - Văn phòng | 2 | 13.500.000 VNĐ | 21870000 | 1659000 | No | Hoàn thành |
| CPS25-6415 | 09/04/2025 | HN | Online | Smartphone-IP16 | Khách cá nhân | 1 | 22500000 | 19125000 | 2129000 | No | Hoàn thành |
| CPS25-6433 | 04-09-2025 | TP.HCM | Online | Smartphone-S25 | Khách cá nhân | 1 | 19800000 | 16632000 | 1773000 | No | Đã hủy |
| CPS25-6284 | 2025-02-09 | Đà Nẵng | Cửa hàng trực tiếp | Smartphone-IP16 | Khách cá nhân | 1 | 22,500,000 VND | 19125000 | 792000 | No | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`cellphones_omnichannel_raw_2025.csv`:** **624 dòng thô** → sau khi loại **24 dòng trùng `Order_ID`** còn **600 đơn duy nhất**.
- **Phân bổ trạng thái & lỗi sau khử trùng (600 đơn):** `Hoàn thành` (**527**), `Đã hủy` (**73**); **12 dòng `Quantity` lỗi** (`-1`, `-2`, `0`, rỗng).
- **Tập đơn Hoàn thành hợp lệ (`Valid & Completed`):** **516 đơn**.
  - Tổng doanh thu hợp lệ (`SUM Revenue_VND`): **12,143,280,000 VNĐ**.
  - Tổng lợi nhuận gộp (`SUM Gross_Profit_VND`): **2,209,614,000 VNĐ**.
  - Tổng lợi nhuận đóng góp sau Marketing (`SUM Contribution_Profit_VND`): **1,554,086,000 VNĐ**.
- **`cellphones_warranty_margin_policy.csv`:** Bảng chính sách chuẩn gồm **7 dòng** (`CPS-POL-01` đến `CPS-POL-07`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 90 phút)

### Nhiệm vụ 1: Kiểm toán và Làm sạch dữ liệu đầu vào (20 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S13_[TenNhom/HoTen]` với 4 tab chuẩn: `01_Raw_Data`, `02_Clean_Data`, `03_Analysis_Pivot`, `04_Dashboard_Story`.
2. Nhập `cellphones_omnichannel_raw_2025.csv` vào `01_Raw_Data` (`Convert = No`) và lập bảng kiểm toán số lượng bản ghi trước/sau xử lý trong Phiếu trình bày.
3. Làm sạch và cố định (`Paste Values Only`) trên `02_Clean_Data`:
   - **Quy tắc loại trùng:** Xóa đúng **24 dòng trùng `Order_ID`** bằng `Remove duplicates` theo cột `Order_ID` theo nguyên tắc **giữ lại bản ghi đầu tiên hợp lệ** (xác nhận còn đúng **600 đơn duy nhất**).
   - **Quy tắc chuẩn hóa ngày 3 định dạng:** Dấu `/` = chuẩn Việt Nam `DD/MM/YYYY`; bắt đầu `2025-` = chuẩn ISO `YYYY-MM-DD`; dấu `-` không bắt đầu bằng `2025` = chuẩn Mỹ `MM-DD-YYYY`. Áp dụng 3 bước lọc Filter + `LEFT/MID/RIGHT + DATE` về `yyyy-mm-dd`, trích xuất `Month` (`1`–`6`) và `Quarter` (`Q1`, `Q2`).
   - Chuẩn hóa đồng nhất `Region` (`TP.HCM`, `Hà Nội`, `Đà Nẵng`), `Channel` (`Cửa hàng trực tiếp`, `Website & Online`, `Sàn TMĐT`) và `Order_Status` (`Hoàn thành`, `Đã hủy`).
   - Tách `Category_SKU_Combo` thành `Category` (`Smartphone`, `Laptop`, `Tablet`, `PhuKien`) và `Model_Code`; ép kiểu `Unit_Price_Raw` về số nguyên `Unit_Price_VND`.
   - Gắn cờ `Valid_Flag` (chỉ dùng `IF`, `AND`, `ISNUMBER`): `"Hợp lệ"` nếu `Order_Status = "Hoàn thành"` và `Quantity > 0` (**516 đơn**), phân tách rõ **12 dòng `Quantity` lỗi** và các đơn `Đã hủy`.

### Nhiệm vụ 2: Tính toán chỉ số tài chính và Dựng 3 bảng Pivot Table cấu hình chuẩn (20 phút — Vận dụng nâng cao — 30%)
1. Trên `02_Clean_Data`, tính 3 cột tài chính (chỉ ghi nhận cho đơn `Valid_Flag = "Hợp lệ"`, đơn lỗi/hủy trả về `0`):
   - `Revenue_VND = IF(Valid_Flag="Hợp lệ", Quantity * Unit_Price_VND, 0)`
   - `Gross_Profit_VND = IF(Valid_Flag="Hợp lệ", Revenue_VND - COGS_VND, 0)` *(Lưu ý: `COGS_VND` đã là tổng giá vốn dòng đơn hàng, không nhân thêm `Quantity`)*
   - `Contribution_Profit_VND = IF(Valid_Flag="Hợp lệ", Gross_Profit_VND - Marketing_Cost_VND, 0)`
   *(Đối soát tổng khớp Control Totals: `12,143,280,000 VNĐ` doanh thu; `2,209,614,000 VNĐ` lợi nhuận gộp; `1,554,086,000 VNĐ` lợi nhuận đóng góp).*
2. Trên `03_Analysis_Pivot`, dựng **03 bảng Pivot Table** (cả 3 đều gắn `Filters: Valid_Flag = "Hợp lệ"`) và tính các chỉ số tỷ lệ từ **Tổng tử số / Tổng mẫu số ở đúng cấp độ tổng hợp** (tuyệt đối không lấy `AVERAGE` cấp đơn):
   - **Pivot 1 (Kênh × Quý):** `Rows: Channel`, `Columns: Quarter` (`Q1`, `Q2`), `Values: SUM Revenue_VND, SUM Contribution_Profit_VND, SUM Marketing_Cost_VND`. Bổ sung cột tính `Contribution Margin (%) = IFERROR(SUM Contribution / SUM Revenue, 0)` và `Marketing / Revenue (%) = IFERROR(SUM Marketing / SUM Revenue, 0)` cho từng kênh × quý.
   - **Pivot 2 (Kênh × Bảo hành `Warranty_Attach`):** `Rows: Channel` *(có thể thêm chiều phụ `Category` nếu cần đối chiếu sâu)*, `Columns: Warranty_Attach` (`Yes`, `No`), `Values: COUNTA Order_ID, SUM Revenue_VND, SUM Gross_Profit_VND`. Tính `Tỷ lệ Warranty_Attach (%) = Đơn Yes / Tổng đơn kênh` và so sánh `Gross Margin (%)` giữa nhóm `Yes` và `No` (đối chiếu khoảng ngưỡng `Target_Warranty_Attach_Pct` của các nhóm sản phẩm chủ lực tại `cellphones_warranty_margin_policy.csv`).
   - **Pivot 3 (4 Ngành hàng `Category`):** `Rows: Category` (Sort Descending theo Doanh thu), `Values: SUM Revenue_VND, SUM Gross_Profit_VND`. Bổ sung `% Tỷ trọng DT` và `Gross Margin (%) = IFERROR(SUM Gross_Profit / SUM Revenue, 0)`.

### Nhiệm vụ 3: Trực quan hóa Dashboard 1 màn hình và Phân tích nghịch lý kênh Online (25 phút — Phân tích — 30%)
Thiết kế Dashboard 1 màn hình trên `04_Dashboard_Story` (tắt `Gridlines`, bảng màu thống nhất):
1. **4 Thẻ KPI Scorecard (công thức động từ `03_Analysis_Pivot`):** Tổng Doanh thu hợp lệ (`12.14 tỷ VNĐ`), Tổng Lợi nhuận đóng góp & Biên đóng góp (`1.55 tỷ VNĐ` | `%`), Tổng Đơn hợp lệ (`516` đơn) & `AOV`, Tỷ lệ `Warranty_Attach = Yes` toàn hệ thống (`%`).
2. **03 Biểu đồ cốt lõi có Action Title & đơn vị tính rõ ràng trên cả hai trục:**
   - **Biểu đồ 1 — Combo Chart có trục phụ (Dual-axis):** Cột `SUM Revenue_VND` Q1→Q2 (trục trái, Tỷ VNĐ, bắt đầu từ `0`) kết hợp Đường `Contribution Margin (%)` (trục phải, `%`) của 3 kênh *(không dùng chung 1 trục cho 2 chỉ số khác đơn vị)*.
   - **Biểu đồ 2 — 100% Stacked Bar Chart:** So sánh tỷ lệ đơn `Warranty_Attach = Yes` vs `No` giữa 3 kênh (dựng từ bảng tỷ trọng `%` của Pivot 2).
   - **Biểu đồ 3 — Combo Chart 2 trục (hoặc 2 Horizontal Bar Chart tách cạnh nhau):** So sánh `Tỷ trọng Doanh thu (%)` với `Gross Margin (%)` của 4 ngành hàng (ghi rõ đơn vị/ý nghĩa 2 trục; Action Title phải nêu rõ mối quan hệ giữa quy mô doanh thu và biên lợi nhuận).
3. **Phân tích câu hỏi xuyên suốt (ngay dưới lưới biểu đồ & trong Phiếu trình bày):** Trả lời trực tiếp câu hỏi *"Vì sao doanh thu `Website & Online` tăng mạnh từ Q1 sang Q2 nhưng lợi nhuận đóng góp không tăng tương xứng?"* bằng cách kết nối 3 bằng chứng định lượng: biến động `Marketing / Revenue (%)`, cơ cấu ngành hàng (`Smartphone` vs `PhuKien`) và chênh lệch tỷ lệ `Warranty_Attach`.

### Nhiệm vụ 4: Hoàn thiện Câu chuyện Dữ liệu 4 phần và Đề xuất Quý 3 (25 phút — Sáng tạo — 20%)
Trình bày trên khung dưới cùng của `04_Dashboard_Story` và đầy đủ trong Phiếu trình bày bài làm:
1. Viết trọn vẹn **Câu chuyện Dữ liệu 4 phần** theo đúng khung thống nhất: **`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`**, lý giải bằng số liệu chênh lệch biên lợi nhuận đóng góp giữa các kênh (cơ cấu ngành hàng, chi phí Marketing Q2 và tỷ lệ mua kèm `Warranty_Attach`).
2. Đề xuất **03 sáng kiến thương mại cho Quý 3/2025** kèm bộ phận thực thi, thời hạn và **KPI định lượng** rõ ràng.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S13_[TenNhom/HoTen]`):** Đủ 4 tab chuẩn (`01_Raw_Data`, `02_Clean_Data`, `03_Analysis_Pivot`, `04_Dashboard_Story`), không lỗi công thức.
2. **Phiếu trình bày bài làm:** Điền đủ bảng kiểm toán làm sạch, số liệu 3 Pivot, 4 KPI, 3 biểu đồ và bài Data Storytelling 4 phần trong `BTTH/DA101_S13_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Làm sạch dữ liệu đầu vào chính xác và minh bạch (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Xóa đúng **24 dòng trùng** (còn **600 đơn duy nhất**), chuẩn hóa 100% ngày tháng, khu vực, kênh, tách đúng `Category_SKU_Combo`, ép kiểu số giá bán và gắn `Valid_Flag` chuẩn cho **12 dòng lỗi số lượng** và đơn hủy (khớp **516 đơn hợp lệ**).
  - *Khá (1.4 – 1.7):* Làm sạch đúng 90% nhưng còn sót 1–2 nhãn danh mục hoặc quên `Paste Values Only`.
  - *Trung bình (1.0 – 1.3):* Còn sót lỗi trùng lặp hoặc tính nhầm `COGS_VND` nhân thêm `Quantity`.
  - *Chưa đạt (< 1.0):* Dữ liệu không sạch dẫn đến toàn bộ Pivot phía sau sai lệch.
- **Tiêu chí 2 — Tính toán chỉ số và hệ thống 3 bảng Pivot Table (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Đủ 3 bảng Pivot đúng cấu hình và lọc `Valid_Flag = "Hợp lệ"`, khớp Control Totals (`12,143,280,000` DT; `2,209,614,000` LN gộp; `1,554,086,000` LN đóng góp); tính đúng mọi tỷ lệ từ tổng giá trị.
  - *Khá (2.1 – 2.6):* Đủ 3 bảng nhưng thiếu chỉ số `Marketing / Revenue` hoặc quên lọc 1 bảng.
  - *Trung bình (1.5 – 2.0):* Chỉ hoàn thành 1–2 bảng Pivot hoặc lấy `AVERAGE` cho tỷ lệ.
  - *Chưa đạt (< 1.5):* Không dựng được Pivot Table đối chiếu đa chiều.
- **Tiêu chí 3 — Trực quan hóa Dashboard 3 biểu đồ & Phân tích nghịch lý kênh Online (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Bố cục 1 màn hình cân đối, 4 KPI Scorecards công thức động, đủ 3 biểu đồ chuẩn loại (Combo 2 trục rõ đơn vị cho Biểu đồ 1 & 3), Action Title sắc nét; trả lời trực tiếp và thuyết phục câu hỏi *"vì sao doanh thu Online tăng nhưng lợi nhuận đóng góp không tăng tương xứng"* bằng đủ 3 bằng chứng Marketing, cơ cấu ngành hàng và `Warranty_Attach`.
  - *Khá (2.1 – 2.6):* Đủ 3 biểu đồ nhưng Action Title chưa nêu mối quan hệ số liệu hoặc phần phân tích nghịch lý kênh Online còn thiếu 1 trong 3 bằng chứng.
  - *Trung bình (1.5 – 2.0):* Thiếu Scorecard hoặc vẽ sai loại biểu đồ cho 1 mục tiêu.
  - *Chưa đạt (< 1.5):* Biểu đồ sơ sài, không kết nối với câu chuyện kinh doanh.
- **Tiêu chí 4 — Chất lượng Câu chuyện Dữ liệu 4 phần và Đề xuất Quý 3 (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đủ 4 phần (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`) chặt chẽ, giải mã đầy đủ bằng chứng dữ liệu; 3 đề xuất thực tế có KPI đo lường.
  - *Khá (1.4 – 1.7):* Phát hiện đúng điểm nghẽn nhưng đề xuất còn chung chung hoặc thiếu KPI định lượng.
  - *Trung bình (1.0 – 1.3):* Chỉ tóm tắt số liệu mô tả, chưa liên kết với hành động kinh doanh.
  - *Chưa đạt (< 1.0):* Thiếu phần Storytelling và đề xuất.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Trong thời gian nghiệm thu cuối giờ, 2 nhóm đại diện chia sẻ nhanh màn hình `04_Dashboard_Story` (3 phút/nhóm) để nhận phản biện chéo trước khi bước sang buổi Thuyết trình Cuối môn (Session 14).
- Nộp đường dẫn Google Sheets (chế độ `Viewer`) cùng Phiếu trình bày bài làm lên LMS.

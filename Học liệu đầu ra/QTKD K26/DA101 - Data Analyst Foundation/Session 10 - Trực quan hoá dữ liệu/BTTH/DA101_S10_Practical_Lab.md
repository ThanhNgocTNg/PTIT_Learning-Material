# Bài thực hành Session 10: Trực quan hóa Dữ liệu — Thiết kế Biểu đồ Hiệu quả Chiến dịch Sunhouse Mall trên Shopee

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 10 — Trực quan hoá dữ liệu (Buổi Lý thuyết)
- **Chuẩn đầu ra liên kết:** `CLO4`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức:** Cá nhân
- **Công cụ:** Google Sheets (Chart Editor) và Phiếu trình bày bài làm (`DA101_S10_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Lựa chọn chính xác loại biểu đồ (**Line**, **Column/Bar**, **Pie/Donut**) tương ứng với từng mục tiêu phân tích (Xu hướng theo thời gian, So sánh danh mục, Cơ cấu tỷ trọng) và xử lý hợp lý sự chênh lệch quy mô trục giá trị.
- Thao tác thành thạo trên **Chart Editor** của Google Sheets (chọn vùng dữ liệu sạch không dính dòng `Grand Total`, cấu hình trục tung bắt đầu từ `0`, gắn nhãn dữ liệu `Data labels`, dùng màu nhấn có chủ đích).
- Viết **Tiêu đề hành động (Action Title)** trực tiếp truyền tải phát hiện kinh doanh ngay trên tiêu đề biểu đồ kèm đơn vị tính rõ ràng.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Phân tích Thương mại Điện tử (E-commerce Data Analyst)** phụ trách gian hàng chính hãng **Sunhouse Mall trên Shopee Việt Nam**.

### Tình huống kinh doanh
Trước khi bước vào cao điểm siêu sale 11.11 và 12.12, Giám đốc Kênh Online yêu cầu bạn tổng hợp dữ liệu **10 tháng đầu năm 2025 (`2025-01` đến `2025-10`)** trong **60 phút** thành bộ biểu đồ trực quan để nhìn rõ trong 3 phút: (1) Xu hướng doanh thu 10 tháng có đỉnh ở những tháng nào, (2) Cơ cấu đóng góp của 4 nhóm gia dụng ra sao, và (3) Giữa `Ngày đôi & Flash Sale` với `Livestream Shopee Live`, chiến dịch nào đạt hiệu quả chuyển đổi (`CVR`), chi phí trên mỗi đơn (`CPA`) và biên lợi nhuận ròng (`Net Margin %`) tốt hơn so với ngưỡng mục tiêu.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 10):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1zRPjnDhgclr3IHw0SQk40O7LT-bwWIOV)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`sunhouse_shopee_campaign_2025.csv`** *(480 dòng × 8 cột — dữ liệu cả năm 12 tháng; **lưu ý phạm vi phân tích của bài là lọc đúng 10 tháng từ `2025-01` đến `2025-10`**)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1FVVgLETccsVHi4rgGYaaCxHP6vtdvoCsQBtu9NLNVRg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1F7c52ESDLn7q9yIz6viotO3nMBbhwjAH/view)
  - **`sunhouse_campaign_roas_targets.csv`** *(8 dòng × 7 cột — Bảng chuẩn mục tiêu theo `Product_Group × Campaign_Type`; trong bài tập này dùng cột `Target_Net_Margin_Pct` tổng hợp cùng cấp độ `Campaign_Type`: `Livestream Shopee Live` = `18.0%`, `Ngày đôi & Flash Sale` = `14.0%` để đối chiếu đánh giá ở Bảng C)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1pHnigm4ItAvOPHx1TuXp_7XlAbU_TKLIyryKj1mM0Cs/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1JsKku7f7DJZYFn-sEv3jgzmqW1X4ahHG/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1vu_SQ3QKpLLYQ6vZnvLFbyeqZ0vtiVk6/view)

#### Bảng trích xuất mẫu `sunhouse_shopee_campaign_2025.csv` (5/480 dòng đầu × 8 cột):
<div class="overflow-x-auto">

| Month | Product_Group | Campaign_Type | Sessions | Orders | Revenue_Million_VND | Ad_Spend_Million_VND | Net_Profit_Million_VND |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 2025-01 | Nồi chiên không dầu | Ngày đôi & Flash Sale | 29496 | 277 | 407.8 | 89.4 | 42.6 |
| 2025-01 | Nồi chiên không dầu | Livestream Shopee Live | 32434 | 715 | 1041.6 | 130.5 | 189.3 |
| 2025-01 | Nồi chiên không dầu | Ngày đôi & Flash Sale | 22922 | 272 | 396.2 | 89.1 | 40.8 |
| 2025-01 | Nồi chiên không dầu | Livestream Shopee Live | 13814 | 211 | 302.2 | 35.2 | 60.0 |
| 2025-01 | Nồi chiên không dầu | Ngày đôi & Flash Sale | 34497 | 524 | 752.9 | 151.5 | 96.6 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Kiểm tra dữ liệu gốc cả năm (12 tháng, 480 dòng):** Tổng đơn hàng = **134,322** | Doanh thu = **160,648.50 Triệu VNĐ** | Chi phí QC = **24,156.00 Triệu VNĐ** | Lợi nhuận ròng = **25,602.80 Triệu VNĐ**.
- **Đối soát phạm vi phân tích 10 tháng (`2025-01` đến `2025-10`, 400 dòng — dùng lập Bảng A, B, C):**
  - Tổng số đơn hàng 10 tháng: **103,423** đơn.
  - Tổng doanh thu 10 tháng: **123,890.90 Triệu VNĐ**.
  - Tổng chi phí quảng cáo 10 tháng: **18,551.40 Triệu VNĐ**.
  - Tổng lợi nhuận ròng 10 tháng: **19,831.70 Triệu VNĐ**.
- **`sunhouse_campaign_roas_targets.csv`:** Bảng chuẩn mục tiêu gồm **8 dòng** (`SH-BM-01` đến `SH-BM-08`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 60 phút)

### Nhiệm vụ 1: Chuẩn bị 3 bảng dữ liệu tổng hợp sạch giai đoạn 10 tháng (15 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S10_[HoTen]_[MaSV]`, nhập `sunhouse_shopee_campaign_2025.csv` vào tab `01_Raw_Data`.
2. Tạo tab `02_Summary_Tables` và dựng 3 bảng tổng hợp **chỉ lấy giai đoạn `2025-01` đến `2025-10`** (bằng Pivot Table lọc bỏ `2025-11`, `2025-12` hoặc công thức `SUMIFS`), đối soát tổng khớp **123,890.90 Triệu VNĐ**:
   - **Bảng A (Theo Tháng):** `Month` (`2025-01`..`2025-10`), `SUM Revenue_Million_VND`, `SUM Net_Profit_Million_VND`.
   - **Bảng B (Theo 4 Nhóm sản phẩm):** `Product_Group`, `SUM Revenue_Million_VND` (sắp xếp giảm dần) và `% Tỷ trọng Doanh thu = DT nhóm / Tổng DT 10 tháng`.
   - **Bảng C (Theo 2 Loại chiến dịch):** `Campaign_Type`, `SUM Sessions`, `SUM Orders`, `SUM Revenue_Million_VND`, `SUM Ad_Spend_Million_VND`, `SUM Net_Profit_Million_VND`, kèm 3 chỉ số hiệu quả đã học ở Session 06 tính từ **tổng giá trị** (tuyệt đối không lấy trung bình cộng từng dòng):
     + `CVR (%) = IFERROR(SUM Orders / SUM Sessions, 0)`
     + `CPA (Triệu VNĐ/đơn hoặc quy đổi VNĐ/đơn) = IFERROR(SUM Ad_Spend / SUM Orders, 0)`
     + `Net Margin (%) = IFERROR(SUM Net_Profit / SUM Revenue, 0)` *(đối chiếu cùng cấp độ `Campaign_Type` với chuẩn `Target_Net_Margin_Pct`: `18.0%` cho Livestream và `14.0%` cho Flash Sale trong bảng mục tiêu)*.

### Nhiệm vụ 2: Thiết kế đúng 03 biểu đồ chuẩn mực và tối ưu thẩm mỹ bằng Chart Editor (15 phút — Vận dụng nâng cao — 30%)
Tạo tab `03_Charts_Gallery` và vẽ **đúng 03 biểu đồ** tương ứng 3 bảng trên `02_Summary_Tables` (chú ý **không quét nhầm dòng `Grand Total`**, bảo đảm trục tung của mọi Column/Bar Chart **bắt đầu từ `0`**, dùng màu nhấn có chủ đích và giảm bớt `Gridlines`/`Legend` thừa):
1. **Biểu đồ 1 — Line Chart (Xu hướng):** Biểu diễn `SUM Revenue_Million_VND` qua 10 tháng (`2025-01` đến `2025-10`), bật điểm đánh dấu (`Point shape`) và chỉ gắn nhãn dữ liệu cho các tháng đỉnh/đáy nổi bật để tránh rối biểu đồ.
2. **Biểu đồ 2 — Horizontal Bar Chart (hoặc Donut Chart):** Thể hiện cơ cấu và thứ hạng đóng góp của 4 nhóm hàng gia dụng (hiển thị giá trị và `%` rõ ràng).
3. **Biểu đồ 3 — Combo Chart có trục phụ (Dual-axis — xử lý khác đơn vị):** So sánh 2 loại chiến dịch với cột **`SUM Net_Profit_Million_VND` (Triệu VNĐ)** trên **trục tung bên trái** (bắt đầu từ `0`) và đường **`Net Margin (%)`** trên **trục tung bên phải**, ghi rõ tên và đơn vị trên cả hai trục tung để tránh hiểu nhầm.

### Nhiệm vụ 3: Phân tích trực quan, rút ra Insight và viết Tiêu đề hành động (15 phút — Phân tích — 30%)
Tạo tab `04_Insights_Recommendations` (đồng thời ghi vào Phiếu trình bày) để diễn giải dữ liệu từ 3 biểu đồ:
1. **Phân tích xu hướng & bất thường (từ Biểu đồ 1 & 2):** Chỉ ra các tháng đỉnh doanh thu, mức chênh lệch giữa tháng cao nhất với thấp nhất và mức độ tập trung doanh thu của 2 nhóm hàng dẫn đầu.
2. **So sánh hiệu quả 2 loại chiến dịch (từ Biểu đồ 3 & Bảng C):** Đối chiếu trực tiếp `CVR (%)`, `CPA`, `Net Profit` và `Net Margin (%)` thực tế so với ngưỡng mục tiêu (`18.0%` vs `14.0%`), giải thích vì sao một chiến dịch tạo biên lợi nhuận vượt trội hơn chiến dịch còn lại.
3. **Viết Tiêu đề hành động (Action Title) cho cả 3 biểu đồ** theo cấu trúc *[Phát hiện chính + Con số minh chứng]* và cập nhật trực tiếp lên 3 biểu đồ ở `03_Charts_Gallery` kèm `Subtitle` ghi đơn vị (`Triệu VNĐ`, `01–10/2025`). *(Ví dụ Action Title chuẩn: `"Livestream Shopee Live vượt chuẩn Net Margin 18,0%, bỏ xa Flash Sale trong 10 tháng đầu 2025"` — tránh tiêu đề mô tả chung chung như `"Biểu đồ so sánh 2 chiến dịch"`).*

### Nhiệm vụ 4: Lập luận chọn biểu đồ và đề xuất phân bổ ngân sách 11.11 – 12.12 (15 phút — Sáng tạo — 20%)
Ghi trên tab `04_Insights_Recommendations` và Phiếu trình bày với **ràng buộc thực tế**: tổng ngân sách quảng cáo dự kiến cho 2 tháng cao điểm `11.11 – 12.12` **tối đa `4,500 Triệu VNĐ`** và mục tiêu `Net Margin` toàn gian hàng đạt tối thiểu **`16.0%`**:
1. Giải thích ngắn gọn lý do chọn từng loại biểu đồ ở Nhiệm vụ 2 và nêu **01 ví dụ loại biểu đồ không phù hợp** cho Bảng A hoặc Bảng B kèm lý do.
2. Đề xuất **02 phương án điều chỉnh ngân sách chiến dịch** cho `11.11` và `12.12` (ghi rõ: chiến dịch điều chỉnh, tỷ lệ phân bổ trong trần `4,500 Triệu VNĐ`, căn cứ từ `CVR`, `CPA` & `Net Margin %` 10 tháng, và KPI định lượng theo dõi).

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S10_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: 480 dòng gốc.
   - Tab `02_Summary_Tables`: Đủ 3 bảng tổng hợp 10 tháng (Bảng A, B, C) khớp Control Totals.
   - Tab `03_Charts_Gallery`: Đúng 03 biểu đồ đã tối ưu thẩm mỹ và có Action Title.
   - Tab `04_Insights_Recommendations`: Lưu đầy đủ nhận định phân tích, lập luận chọn biểu đồ và 02 đề xuất ngân sách `11.11 – 12.12`.
2. **Phiếu trình bày bài làm:** Hoàn chỉnh `BTTH/DA101_S10_Phieu_Trinh_Bay_Bai_Lam.md` kèm đường dẫn Google Sheets (`Viewer`).

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Xây dựng 3 bảng tổng hợp 10 tháng chính xác (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Lọc đúng phạm vi `01–10/2025` khớp Control Totals (`123,890.90` triệu DT, `19,831.70` triệu LN ròng), tính đúng `CVR %`, `CPA` và `Net Margin %` từ tổng giá trị và đối chiếu đúng cấp độ `Campaign_Type`.
  - *Khá (1.4 – 1.7):* Đủ 3 bảng nhưng thiếu sắp xếp giảm dần ở Bảng B hoặc quên lọc bỏ tháng 11–12 ở 1 bảng.
  - *Trung bình (1.0 – 1.3):* Chỉ hoàn thiện 2 bảng nguồn hoặc mắc lỗi lấy `AVERAGE` cho `CVR`/`Net Margin`.
  - *Chưa đạt (< 1.0):* Bảng nguồn sai số liệu hoặc vẽ trực tiếp trên 480 dòng chưa tổng hợp.
- **Tiêu chí 2 — Thiết kế đúng 03 biểu đồ chuẩn mực và tối ưu thẩm mỹ Chart Editor (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Chọn đúng loại biểu đồ cho cả 3 mục tiêu, dựng đúng Combo Chart 2 trục rõ đơn vị ở Biểu đồ 3, không quét nhầm `Grand Total`, trục tung Column/Bar bắt đầu từ `0`, phối màu có điểm nhấn và giảm nhiễu lưới thừa.
  - *Khá (2.1 – 2.6):* Đúng loại biểu đồ nhưng Biểu đồ 3 thiếu ghi chú đơn vị trục phụ hoặc gắn nhãn quá dày gây rối mắt.
  - *Trung bình (1.5 – 2.0):* Chọn sai loại biểu đồ cho 1 mục tiêu (ví dụ dùng Pie Chart cho xu hướng 10 tháng) hoặc giữ nguyên giao diện mặc định.
  - *Chưa đạt (< 1.5):* Thiếu biểu đồ hoặc biểu đồ lỗi hiển thị, chồng chéo chữ.
- **Tiêu chí 3 — Phân tích trực quan, rút Insight và viết Tiêu đề hành động (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Diễn giải sắc nét xu hướng 10 tháng, cơ cấu nhóm hàng và nguyên nhân chênh lệch `CVR`/`CPA`/`Net Margin %` giữa 2 chiến dịch; cả 3 biểu đồ có Action Title chuẩn cấu trúc *Phát hiện + Số liệu* kèm `Subtitle` đơn vị.
  - *Khá (2.1 – 2.6):* Phân tích đúng ý chính nhưng 1–2 Action Title vẫn ở dạng mô tả chung chung hoặc thiếu dẫn chứng số liệu.
  - *Trung bình (1.5 – 2.0):* Chỉ mô tả lại bề mặt biểu đồ, chưa so sánh với ngưỡng mục tiêu `18.0%`/`14.0%`.
  - *Chưa đạt (< 1.5):* Không có phần phân tích Insight và không đặt Action Title.
- **Tiêu chí 4 — Lập luận chọn biểu đồ và đề xuất ngân sách 11.11 – 12.12 khả thi (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Giải thích đúng lý do chọn/tránh loại biểu đồ; 2 đề xuất phân bổ ngân sách tuân thủ trần `4,500 Triệu VNĐ` và mục tiêu `Net Margin >= 16.0%`, có căn cứ từ `CVR`/`CPA`/`Net Margin %` và KPI theo dõi cụ thể.
  - *Khá (1.4 – 1.7):* Lập luận tốt nhưng đề xuất còn thiếu ràng buộc ngân sách hoặc chỉ tiêu định lượng theo dõi.
  - *Trung bình (1.0 – 1.3):* Giải thích sơ lược, thiếu lập luận phản biện biểu đồ sai.
  - *Chưa đạt (< 1.0):* Không có phần diễn giải và đề xuất.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Kiểm tra trên chế độ xem 100% trình duyệt để bảo đảm không có nhãn trục hay tiêu đề biểu đồ bị cắt chữ (`...`), đồng thời kiểm tra đủ 4 tab `01_Raw_Data`, `02_Summary_Tables`, `03_Charts_Gallery`, `04_Insights_Recommendations`.
- Mở quyền xem (`Viewer`) Google Sheets và nộp kèm Phiếu trình bày bài làm lên LMS.

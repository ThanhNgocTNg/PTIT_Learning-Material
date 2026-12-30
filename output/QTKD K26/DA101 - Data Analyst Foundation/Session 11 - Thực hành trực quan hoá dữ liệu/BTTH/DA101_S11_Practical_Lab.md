# Bài thực hành Session 11: Thực hành Trực quan hóa Dữ liệu — Xây dựng Báo cáo Dashboard Toàn năm 2025 cho Sunhouse Mall

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 11 — Thực hành trực quan hoá dữ liệu (Buổi Thực hành chuyên sâu)
- **Chuẩn đầu ra liên kết:** `CLO4`
- **Thời lượng thực hành tại lớp:** 90 phút (Buổi thực hành chuyên sâu / đánh giá tổng hợp theo kế hoạch học phần)
- **Hình thức:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ:** Google Sheets (Pivot Table + Chart Editor + Scorecard Layout) và Phiếu trình bày bài làm (`DA101_S11_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành chuyên sâu 90 phút này, sinh viên có khả năng:
- Kết nối liền mạch **Pivot Table** với **Chart Editor** để xây dựng hoàn chỉnh **04 biểu đồ phân tích chuyên sâu** (`Combo Chart`, `Clustered Column/Line Chart`, `Horizontal Bar Chart`, `100% Stacked Bar Chart`) trên dữ liệu trọn năm 2025.
- Thiết kế hoàn chỉnh một **Trang Báo cáo Trực quan 1 màn hình (Executive Dashboard)** có bố cục 3 tầng trên tab `03_Dashboard_Report`: Tầng KPI Scorecards nối công thức động, Tầng Lưới 4 biểu đồ và Tầng Tóm tắt nhận định.
- Đọc hiểu bức tranh tổng thể 576 dòng dữ liệu về sự đánh đổi giữa Doanh thu Quý 4 và Biên lợi nhuận ròng giữa 3 nguồn lưu lượng (`Shopee Ads`, `Shopee Live`, `Organic & Voucher`).

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Báo cáo & Trực quan hóa Dữ liệu (BI & Data Visualization Analyst)** của **Sunhouse Mall trên Shopee Việt Nam**.

### Tình huống kinh doanh
Kết thúc trọn năm tài chính 2025, Giám đốc Kênh Thương mại Điện tử yêu cầu bạn hoàn thiện một **Bảng Báo cáo Tổng kết Năm 2025 gói gọn trong 1 màn hình Google Sheets** (`03_Dashboard_Report`) để trình chiếu trực tiếp tại cuộc họp đầu năm 2026. Báo cáo cần trả lời trực quan 4 câu hỏi lớn: (1) Mùa vụ doanh thu và biên lợi nhuận 12 tháng biến động ra sao, (2) Trong 3 nguồn lưu lượng (`Shopee Ads`, `Shopee Live`, `Organic & Voucher`), nguồn nào sinh lời bền vững nhất, (3) Xếp hạng đóng góp của 4 nhóm hàng gia dụng, và (4) Cơ cấu chi phí (`COGS`, `Ad_Spend`, `Platform_Fee`) tác động thế nào đến lợi nhuận ròng giữ lại.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 11):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1LG_ruiMAeJSUCntXtjg5ycft8t4Vxp4F)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`sunhouse_shopee_full_year_2025.csv`** *(576 dòng × 12 cột — 12 tháng × 4 nhóm hàng × 3 nguồn traffic × 4 tuần/tháng)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1MSQnqeFIDAshFTW5lj2o_pWoZZJ8S6nLjnvYxZ5D7No/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1BC3FX30c1lbq7RX0spX7rbGe4GNsN5FK/view)
  - **`sunhouse_sku_rating_reviews.csv`** *(12 dòng × 8 cột — Bảng tham chiếu đánh giá & `Target_ROAS` theo 4 Nhóm hàng × 3 Nguồn traffic: `Organic & Voucher` mục tiêu ROAS `12.0`, `Shopee Live` `8.0`, `Shopee Ads` `5.5` — dùng đối chiếu đánh giá hiệu quả ROAS ở P2 và Task 4)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1i_K3PlNy6C4T7z9kEEWqGTVSS24cHOOrlIR4NKTW838/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1cbjWU8QGoFgirizAL1iIBFHiOLUgyfYP/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1yuZojVk-zXGs2a5WhewW6Yv0HoIL4xlz/view)

#### Bảng trích xuất mẫu `sunhouse_shopee_full_year_2025.csv` (5/576 dòng đầu × 12 cột):
<div class="overflow-x-auto">

| Month | Quarter | Product_Group | Traffic_Source | Impressions | Clicks | Orders | Revenue_Million_VND | COGS_Million_VND | Ad_Spend_Million_VND | Platform_Fee_Million_VND | Net_Profit_Million_VND |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 2025-01 | Q1-2025 | Nồi chiên không dầu | Shopee Ads | 160684 | 10005 | 276 | 403.0 | 245.8 | 58.4 | 34.3 | 64.5 |
| 2025-01 | Q1-2025 | Nồi chiên không dầu | Shopee Ads | 163076 | 11018 | 235 | 343.1 | 209.3 | 49.7 | 29.2 | 54.9 |
| 2025-01 | Q1-2025 | Nồi chiên không dầu | Shopee Ads | 76292 | 4471 | 96 | 140.2 | 85.5 | 20.3 | 11.9 | 22.5 |
| 2025-01 | Q1-2025 | Nồi chiên không dầu | Shopee Ads | 147689 | 7963 | 165 | 240.9 | 146.9 | 34.9 | 20.5 | 38.6 |
| 2025-01 | Q1-2025 | Nồi chiên không dầu | Shopee Live | 112830 | 5849 | 122 | 178.1 | 108.6 | 15.1 | 15.1 | 39.3 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`sunhouse_shopee_full_year_2025.csv`:** **576 dòng sạch** cả năm 2025.
  - Tổng số đơn hàng (`SUM Orders`): **79,279** đơn.
  - Tổng doanh thu (`SUM Revenue_Million_VND`): **112,658.70 Triệu VNĐ**.
  - Tổng lợi nhuận ròng (`SUM Net_Profit_Million_VND`): **21,761.20 Triệu VNĐ**.
- **`sunhouse_sku_rating_reviews.csv`:** Bảng tham chiếu chuẩn gồm **12 dòng** (`SH-REV-01` đến `SH-REV-12`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 90 phút)

### Nhiệm vụ 1: Dựng hệ thống 4 bảng tổng hợp nguồn trên `02_Pivot_Engine` (15 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S11_[HoTen]_[MaSV]` gồm đúng 3 tab thống nhất: `01_Raw_Data`, `02_Pivot_Engine`, `03_Dashboard_Report`.
2. Nhập `sunhouse_shopee_full_year_2025.csv` vào `01_Raw_Data` và đối soát 3 Control Totals (`79,279` đơn; `112,658.70` triệu DT; `21,761.20` triệu LN ròng).
3. Trên tab `02_Pivot_Engine`, tạo 4 bảng Pivot Table kèm các cột tính tỷ lệ từ **Tổng tử số / Tổng mẫu số** (tuyệt đối không lấy `AVERAGE` của tỷ lệ từng dòng):
   - **Bảng P1 (12 Tháng):** `Rows: Month`; `Values: SUM Revenue, SUM Net_Profit`; thêm cột ngoài `Net_Margin_Pct = IFERROR(SUM Net_Profit / SUM Revenue, 0)`.
   - **Bảng P2 (4 Quý × 3 Nguồn traffic):** Pivot chính `Rows: Quarter`, `Columns: Traffic_Source`, `Values: SUM Revenue`; tạo thêm **bảng phụ P2B** tổng hợp riêng `SUM Revenue`, `SUM Ad_Spend`, `SUM Net_Profit` theo từng `Traffic_Source` cả năm trước khi tính `Net_Margin_Pct = IFERROR(SUM Net_Profit / SUM Revenue, 0)` và `ROAS = IFERROR(SUM Revenue / SUM Ad_Spend, 0)` (đối chiếu `Target_ROAS` trong `sunhouse_sku_rating_reviews.csv`; *lưu ý diễn giải: nguồn `Organic & Voucher` chủ yếu phát sinh chi phí đồng tài trợ voucher chứ không chạy đấu thầu quảng cáo thuần như `Shopee Ads`, nên chỉ số ROAS cao vượt trội cần được hiểu là hiệu suất trên chi phí trợ giá/kích cầu, không so sánh cơ học với `Shopee Ads`*).
   - **Bảng P3 (4 Nhóm hàng):** `Rows: Product_Group` (sắp xếp giảm dần theo doanh thu); `Values: SUM Revenue, SUM Orders`; thêm cột `AOV = IFERROR(SUM Revenue * 1,000,000 / SUM Orders, 0)` (VNĐ) và `% Tỷ trọng DT = DT nhóm / Tổng DT năm`.
   - **Bảng P4 (Cơ cấu chi phí & lợi nhuận theo Nguồn):** `Rows: Traffic_Source`; `Values: SUM COGS, SUM Ad_Spend, SUM Platform_Fee, SUM Net_Profit`; tạo thêm **4 cột tỷ trọng `%` trên Doanh thu** (`COGS/Rev`, `Ad_Spend/Rev`, `Platform_Fee/Rev`, `Net_Profit/Rev`). **Quy tắc đối soát bắt buộc:** kiểm tra `SUM COGS + SUM Ad_Spend + SUM Platform_Fee + SUM Net_Profit = SUM Revenue` (tổng 4 cột tỷ trọng bằng `100.0%`, sai lệch làm tròn không quá `±0.1%`) để làm nguồn vẽ Biểu đồ 4.

### Nhiệm vụ 2: Thiết kế 4 biểu đồ chuyên sâu từ `02_Pivot_Engine` (25 phút — Vận dụng nâng cao — 30%)
Vẽ đủ **04 biểu đồ** (không quét nhầm `Grand Total`, tập trung chọn đúng loại biểu đồ, cấu hình trục và nhãn rõ ràng) rồi di chuyển sang tab `03_Dashboard_Report`:
1. **Biểu đồ 1 — Combo Chart (2 trục tung):** Nguồn từ P1 — Cột `SUM Revenue` (trục trái, Triệu VNĐ, bắt đầu từ `0`) kết hợp Đường `Net_Margin_Pct` (trục phải, `%`) qua 12 tháng.
2. **Biểu đồ 2 — Clustered Column Chart (hoặc Line Chart):** Nguồn từ P2 — So sánh doanh thu 4 quý (`Q1–Q4`) giữa 3 nguồn lưu lượng (`Shopee Ads`, `Shopee Live`, `Organic & Voucher`).
3. **Biểu đồ 3 — Horizontal Bar Chart:** Nguồn từ P3 — Xếp hạng doanh thu 4 nhóm hàng gia dụng giảm dần từ trên xuống, gắn nhãn giá trị + `%` tỷ trọng.
4. **Biểu đồ 4 — 100% Stacked Bar Chart:** Nguồn từ 4 cột tỷ trọng `%` của P4 — So sánh cơ cấu 100% doanh thu (`COGS %`, `Ad_Spend %`, `Platform_Fee %`, `Net_Profit %`) giữa 3 nguồn lưu lượng.

### Nhiệm vụ 3: Hoàn thiện Executive Dashboard 1 màn hình và Phân tích trực quan trên `03_Dashboard_Report` (25 phút — Phân tích — 30%)
Tổ chức tab `03_Dashboard_Report` theo bố cục 3 tầng gọn gàng trong **vùng hiển thị 1 màn hình khuyến nghị (`A1:P38` ở mức zoom `90%–100%`)**, tắt `Gridlines`, thống nhất bảng màu thương hiệu, ưu tiên khả năng đọc hiểu (ẩn chú giải/đường lưới thừa nếu khung chật):
1. **Tầng 1 (Dòng 1–6) — Tiêu đề báo cáo & 4 Thẻ KPI Scorecard (nối 100% công thức động từ `02_Pivot_Engine`, ghi rõ đơn vị & làm tròn):**
   - *Thẻ 1:* **Tổng Doanh thu 2025** (`Triệu VNĐ`, 1 chữ số thập phân — khớp `112,658.7`).
   - *Thẻ 2:* **Lợi nhuận ròng & Biên ròng** (`21,761.2 Triệu VNĐ` | `Net Margin %`, 1 chữ số thập phân).
   - *Thẻ 3:* **Tổng Đơn hàng & AOV** (`79,279 đơn` | `AOV` làm tròn nghìn VNĐ).
   - *Thẻ 4:* **ROAS Tổng hợp Toàn gian hàng** (`=SUM Revenue / SUM Ad_Spend`, làm tròn 2 chữ số thập phân — *ghi chú ngắn dưới thẻ: tính gộp toàn gian hàng gồm cả Organic & Voucher*).
2. **Tầng 2 (Dòng 8–31) — Lưới 4 biểu đồ 2×2 kích thước đều nhau:** 100% biểu đồ có **Action Title**, đơn vị tính, Data Labels sạch sẽ, không chồng chữ.
3. **Tầng 3 (Dòng 33–38) — Khung Phân tích `Executive Key Takeaways` (3 gạch đầu dòng phân tích thực chất):**
   - *Phân tích 1:* Chỉ ra sự đánh đổi giữa tăng trưởng doanh thu Quý 4 và biên lợi nhuận ròng (`Net Margin %`) từ Biểu đồ 1.
   - *Phân tích 2:* Đánh giá hiệu quả sinh lời giữa `Shopee Ads`, `Shopee Live` và `Organic & Voucher` kèm lý giải nguyên nhân từ cấu trúc chi phí ở Biểu đồ 4.
   - *Phân tích 3:* Xác định nhóm hàng gia dụng chủ lực tạo doanh thu từ Biểu đồ 3 và rủi ro phụ thuộc (nếu có).

### Nhiệm vụ 4: Tổng hợp phát hiện chiến lược và đề xuất hành động năm 2026 (25 phút — Sáng tạo — 20%)
Dựa trực tiếp vào Dashboard 1 màn hình vừa xây dựng (ghi vào Phiếu trình bày):
1. Trình bày sâu **02 phát hiện quan trọng nhất** kết nối bằng chứng từ ít nhất 02 biểu đồ khác nhau (có số liệu so sánh cụ thể giữa các quý/nguồn traffic/cơ cấu chi phí).
2. Đề xuất **03 khuyến nghị vận hành cho năm 2026**, mỗi khuyến nghị nêu đủ 4 yếu tố: **Vấn đề nhận diện – Hành động cụ thể – Căn cứ số liệu từ Dashboard – KPI định lượng theo dõi năm 2026** *(có đơn vị và mốc mục tiêu rõ ràng; ví dụ: "Tăng tỷ trọng doanh thu Shopee Live từ X% lên Y% trong Quý 2/2026, giúp Net Margin toàn gian hàng tăng tối thiểu +1,5 điểm %")*.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S11_[HoTen]_[MaSV]`):** Đủ 3 tab thống nhất (`01_Raw_Data`, `02_Pivot_Engine`, `03_Dashboard_Report`), kiểm tra công thức KPI động và hiển thị trọn 1 màn hình.
2. **Phiếu trình bày bài làm:** Hoàn chỉnh `BTTH/DA101_S11_Phieu_Trinh_Bay_Bai_Lam.md` kèm đường dẫn Google Sheets (`Viewer`).

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Hệ thống 4 bảng tổng hợp `02_Pivot_Engine` (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đủ P1–P4 (kèm P2B và 4 cột tỷ trọng `%` ở P4), khớp Control Totals (`79,279` đơn; `112,658.70` triệu DT; `21,761.20` triệu LN ròng), tính đúng `AOV`, `ROAS`, `Net Margin %` từ tổng giá trị.
  - *Khá (1.4 – 1.7):* Đủ 4 bảng nhưng còn 1 lỗi nhỏ về sắp xếp hoặc thiếu 1 cột chỉ số phụ.
  - *Trung bình (1.0 – 1.3):* Chỉ dựng được 2–3 bảng hoặc mắc lỗi lấy `AVERAGE` cho tỷ lệ.
  - *Chưa đạt (< 1.0):* Sai số liệu tổng hợp.
- **Tiêu chí 2 — Chất lượng 4 biểu đồ chuyên sâu (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Dựng chuẩn xác cả 4 biểu đồ (Combo Chart 2 trục hoạt động đúng, 100% Stacked Bar dựng từ cột tỷ trọng `%`, Horizontal Bar xếp hạng rõ), không dính `Grand Total`, 100% có Action Title và Data Labels sạch.
  - *Khá (2.1 – 2.6):* Đủ 4 biểu đồ nhưng Combo Chart thiếu trục phụ hoặc 1–2 tiêu đề chưa phải Action Title.
  - *Trung bình (1.5 – 2.0):* Chỉ hoàn thiện 2–3 biểu đồ hoặc vẽ 100% Stacked Bar từ số tuyệt đối gây lệch cơ cấu.
  - *Chưa đạt (< 1.5):* Biểu đồ lỗi hiển thị, chồng chữ, thiếu nhãn.
- **Tiêu chí 3 — Thiết kế Executive Dashboard 1 màn hình & Phân tích Key Takeaways (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Bố cục 3 tầng cân đối trong 1 màn hình (`A1:P38`); cả 4 thẻ KPI Scorecard nối công thức động, có ghi chú ROAS tổng hợp, tắt `Gridlines`, bảng màu thống nhất; 3 dòng `Executive Key Takeaways` phân tích thực chất sự đánh đổi doanh thu – biên lợi nhuận và nguyên nhân chênh lệch cơ cấu chi phí giữa các nguồn.
  - *Khá (2.1 – 2.6):* Đủ 3 tầng và KPI động nhưng phần Key Takeaways còn thiên về mô tả bề mặt hoặc căn chỉnh biểu đồ hơi lệch.
  - *Trung bình (1.5 – 2.0):* Đặt biểu đồ rời rạc, thiếu KPI Scorecards hoặc nhập cứng số liệu trên thẻ KPI.
  - *Chưa đạt (< 1.5):* Không có trang Dashboard hợp nhất.
- **Tiêu chí 4 — Phân tích trực quan đa biểu đồ và 03 khuyến nghị 2026 khả thi (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đủ 2 phát hiện sâu sắc kết nối ít nhất 2 biểu đồ khác nhau; 3 khuyến nghị năm 2026 đầy đủ Vấn đề – Hành động – Căn cứ dữ liệu – KPI định lượng có đơn vị/mốc mục tiêu, khả thi và theo dõi được.
  - *Khá (1.4 – 1.7):* Phân tích đúng nhưng khuyến nghị còn thiếu mốc mục tiêu định lượng hoặc chưa rõ khả năng theo dõi.
  - *Trung bình (1.0 – 1.3):* Nhận định sơ lược, chưa liên kết số liệu Dashboard.
  - *Chưa đạt (< 1.0):* Thiếu phân tích và khuyến nghị.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Thu phóng trình duyệt về mức `90% – 100%` trên tab `03_Dashboard_Report` để xác nhận Dashboard hiển thị trọn vẹn trong 1 màn hình và không có công thức KPI nào nhập cứng.
- Nộp link Google Sheets (chế độ `Viewer`) cùng Phiếu trình bày bài làm lên LMS trước khi kết thúc 90 phút thực hành.

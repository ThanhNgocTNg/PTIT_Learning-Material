# DA301_S05: Bài tập thực hành trên lớp - Thiết kế Cây Chỉ số KPI và Phương pháp Luận Chẩn đoán Kinh doanh tại Vinamilk

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 05 - Advanced Business Analytics & Diagnostic Reasoning
- **Thời lượng:** 45 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Công ty Cổ phần Sữa Việt Nam (Vinamilk)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Vinamilk là doanh nghiệp sữa hàng đầu Việt Nam quản lý danh mục hơn 250 sản phẩm phân phối qua 250.000 điểm bán lẻ và hệ thống siêu thị toàn quốc. Trong kỳ kinh doanh quý 3, doanh thu toàn công ty ghi nhận mức tăng nhẹ nhưng biên lợi nhuận gộp lại sụt giảm 1.8 điểm phần trăm so với cùng kỳ năm trước. Ban điều hành yêu cầu bộ phận DA phải phân rã nguyên nhân biến động bằng mô hình Cây chỉ số (KPI Driver Tree) và phương pháp phân tách Price-Volume-Mix (PVM), tách bạch rõ ràng tác động của biến động giá nguyên vật liệu, sản lượng tiêu thụ và sự dịch chuyển cơ cấu tiêu dùng.

---

## 3. Mục tiêu thực hành & Quy định Nộp bài
### 3.1. Năng lực Nghiệp vụ Phân tích Dữ liệu (DA Core Competencies):
- Nắm vững và thực thi thuần thục các quy trình kỹ thuật dữ liệu: Data Profiling, Cleaning, EDA, PVM Decomposition, Pipeline Engineering, Forecasting và Executive Reporting.
- Rèn luyện tư duy phản biện số học: Luôn kiểm chứng đối soát kết quả, phân biệt rõ tương quan thống kê và quan hệ nhân quả, không đưa ra kết luận thiếu căn cứ định lượng.
- Kỹ năng đúc kết Insight và đề xuất giải pháp kinh doanh có tính hành động cao (Actionable Insights) giải quyết trực tiếp nỗi đau của doanh nghiệp.

### 3.2. Năng lực Điều phối Hệ thống AI Agent trên Google Antigravity:
- Thiết lập cấu hình Agent Blueprint, định nghĩa chính xác Goals, Inputs, Constraints và Tools.
- Làm chủ chu trình lập kế hoạch, suy luận và thực thi từng bước kết hợp kích hoạt công cụ tính toán số học độc lập trong môi trường cô lập (Sandbox).
- Vận hành hiệu quả vai trò Chuyên viên kiểm soát chất lượng thẩm định kết quả (Human-in-the-loop Validator) đảm bảo an toàn và tính tin cậy của hệ thống.

### 3.3. Quy Định Bắt Buộc: Nộp Đủ 02 Sản Phẩm Lên LMS:
Sinh viên bắt buộc phải nộp **đầy đủ 02 sản phẩm** sau vào ô nộp bài thực hành trên hệ thống LMS:
1. **Sản phẩm 1: Phiếu trình bày bài làm thực hành (DA Task Breakdown Worksheet):** Hoàn thành chi tiết theo Mẫu biểu quy định tại Mục 7 bên dưới (bao gồm bảng kế hoạch break task, các bước thực thi 4 nhiệm vụ, bằng chứng số học, lệnh điều phối Prompt, nhận định kinh doanh và giải pháp hành động).
2. **Sản phẩm 2: Toàn bộ kết quả phân tích trả từ AI Agent:** Tệp dữ liệu đầu ra đã được làm sạch / xử lý (tệp `.csv`), ảnh chụp màn hình nhật ký tiến trình thực thi (Execution Trace) hoặc báo cáo Markdown / tệp kịch bản tính toán trong môi trường cô lập (Sandbox) do Agent sinh ra trên Google Antigravity.

---

## 4. Dữ liệu đầu vào (Input Datasets)
Bộ dữ liệu thực hành đã được chuẩn hóa đồng bộ trên Google Drive và Google Sheets để sinh viên tải về thực thi trực tiếp trong Python Sandbox:
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1-bPd9C0ngc6a2k4HKMEq0pYZkfHgvYqR)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`vinamilk_sales_pvm_q3.csv`** *(270 dòng, 20 cột)*: Dữ liệu kinh doanh Quý 3/2024 chi tiết theo 3 tháng (`2024-07`..`2024-09`), 5 vùng miền, 3 kênh phân phối (`Dai ly truyen thong (GT)`, `Sieu thi hien dai (MT)`, `Cua hang Giac Mo Sua Viet`) và 6 dòng sản phẩm thuộc 4 ngành hàng (`Sua tuoi`, `Sua chua`, `Sua bot`, `Sua dac`), gồm sản lượng, giá bán bình quân, doanh thu PVM, tổng giá vốn (`COGS`) và lợi nhuận gộp kế hoạch vs thực tế — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1fXFDEk8fPjfQuwSdl-PAcVUNDyyzLKGojzgbT8c3QBk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1BjtrEJiwlMM8RX8jS9s2SAt1C77Cga9v/view)
  - **`vinamilk_cogs_packaging_q3.csv`** *(270 dòng, 19 cột)*: Bảng bóc tách chi tiết cấu phần Tầng 4 Giá vốn hàng bán (`COGS`) nối 1-1 qua khóa `record_id` gồm: Chi phí nguyên liệu sữa thô (`raw_milk_cost`), **Chi phí bao bì đóng gói (`packaging_cost` theo từng loại hộp giấy Tetra Pak / lon thiếc / hũ nhựa / chai HDPE, kèm tỷ lệ lạm phát đơn giá bao bì `unit_packaging_inflation_pct`)** và Chi phí nhân công trực tiếp (`direct_labor_cost`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1r4GfbdA-IPnTYee3TTbYLV5wKHHZkzgfzaXd8qBljlI/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1G5qsalaunFbwa33vZ6e0WTDDs0TMmOZT/view)
- **Tệp dữ liệu đối sánh bổ trợ:**
  - **`vinamilk_monthly_kpi_summary.csv`** *(120 dòng, 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1BuBrOBWavJFO0UQL4rgvB5Gad_D7bLK6ECg0S0LmsIc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/19fXXrZk1z-gAHHlMUsbDhpViOV0Zw71w/view)
  - **`vinamilk_market_benchmarks.csv`** *(30 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1kue653xJQlV8lQeeaOVwwmkS521VK34_uuBV7pfu2qo/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1BKo8BddE7DtRdbA1qE9OPx066iXj3bSa/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1KTgQakOu0V4d5nT9b3ucvYXopMQzGInZ/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S05_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/1ah5I60e6QyQBc70Y0hJHc-pBqdsIeUnj/view)

#### Bảng 4.1: Trích xuất mẫu `vinamilk_sales_pvm_q3.csv` (5/270 dòng đầu)
| record_id | month_period | region | channel | product_category | product_name | budget_volume_units | actual_volume_units |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PVM_0001 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi tiet trung 100% (Thung 48 hop 180ml) | 10,850 | 11,651 |
| PVM_0002 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi Organic cao cap (Thung 12 hop 1L) | 4,565 | 4,185 |
| PVM_0003 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua an Vinamilk Co Duong (Thung 48 hu 100g) | 8,831 | 9,344 |
| PVM_0004 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua uong men song Probi (Thung 50 chai) | 5,375 | 4,993 |
| PVM_0005 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua bot | Sua bot Dielac Alpha Gold (Lon 850g) | 4,470 | 4,132 |

#### Bảng 4.2: Trích xuất mẫu `vinamilk_cogs_packaging_q3.csv` (5/270 dòng đầu)
| cost_record_id | record_id | month_period | region | channel | product_category | product_name | packaging_type | budget_unit_packaging_vnd |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| COGS_0001 | PVM_0001 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi tiet trung 100% (Thung 48 hop 180ml) | Hop giay Tetra Pak 6 lop | 52,000 |
| COGS_0002 | PVM_0002 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi Organic cao cap (Thung 12 hop 1L) | Hop giay Tetra Pak Sinh hoc | 66,000 |
| COGS_0003 | PVM_0003 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua an Vinamilk Co Duong (Thung 48 hu 100g) | Hu nhua PP & Mang nhom | 38,000 |
| COGS_0004 | PVM_0004 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua uong men song Probi (Thung 50 chai) | Chai nhua HDPE khang khuan | 50,000 |
| COGS_0005 | PVM_0005 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua bot | Sua bot Dielac Alpha Gold (Lon 850g) | Lon thiec cao cap nap nhua | 58,000 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `vinamilk_sales_pvm_q3.csv` (270 dòng):**
  - Tổng Doanh thu kế hoạch (`SUM(budget_revenue_bil)`): **489.10 tỷ VNĐ** | Thực tế (`SUM(actual_revenue_bil)`): **507.90 tỷ VNĐ** *(tăng nhẹ **+3.84%**)*
  - Phân rã chênh lệch doanh thu (`+18.79 tỷ VNĐ`): Hiệu ứng Sản lượng = **+21.67 tỷ VNĐ**; Hiệu ứng Cơ cấu Mix = **+2.87 tỷ VNĐ**; Hiệu ứng Giá bán = **-5.75 tỷ VNĐ**.
  - Biên lợi nhuận gộp toàn công ty: Kế hoạch **43.68%** → Thực tế **41.88%** *(sụt giảm đúng **-1.80 điểm phần trăm**)*
- **Tệp `vinamilk_cogs_packaging_q3.csv` (270 dòng — kết nối 1-1 qua `record_id`):**
  - Tổng Giá vốn hàng bán (`COGS`): Kế hoạch **275.45 tỷ VNĐ** → Thực tế **295.18 tỷ VNĐ**
  - Chi phí nguyên liệu sữa thô: **180.74 tỷ VNĐ** → **183.96 tỷ VNĐ**
  - **Chi phí bao bì đóng gói:** **66.16 tỷ VNĐ** → **80.63 tỷ VNĐ** *(đơn giá bao bì bình quân tăng **+15.18%**, tổng chi phí bao bì tăng **+21.87%**)*
  - Chi phí nhân công trực tiếp: **28.55 tỷ VNĐ** → **30.60 tỷ VNĐ**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Xây dựng Cây Phân rã Chỉ số KPI Doanh nghiệp (KPI Driver Tree)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế Cây chỉ số phân cấp từ mục tiêu tài chính cấp cao xuống các biến số vận hành cơ sở của Vinamilk: - Tầng 1: Lợi nhuận gộp (Gross Profit) = Doanh thu thuần (Net Revenue) - Giá vốn hàng bán (COGS). - Tầng 2: Doanh thu thuần = $\sum (\text{Sản lượng từng ngành hàng} \times \text{Giá bán bình quân đơn vị})$. - Tầng 3: Phân rã Sản lượng theo 3 kênh phân phối: Kênh đại lý truyền thống (GT), Kênh siêu thị hiện đại (MT) và Kênh cửa hàng Giấc Mơ Sữa Việt. - Tầng 4: Phân rã COGS thành Chi phí nguyên liệu sữa thô, Chi phí bao bì đóng gói và Chi phí nhân công trực tiếp.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent vẽ sơ đồ Cây chỉ số KPI Driver Tree bằng cú pháp Mermaid, thể hiện rõ mối quan hệ toán học giữa các nút chỉ số và chiều phân tích phân rã.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Sơ đồ Cây chỉ số KPI Driver Tree chi tiết mô tả cấu trúc tài chính của Vinamilk.**

---

### Nhiệm vụ 2: Thiết lập Phương pháp Luận Phân rã Biến động Price - Volume - Mix (PVM Framework)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Xác lập công thức tính toán độc lập cho 3 cấu phần biến động doanh thu: - Hiệu ứng Giá (Price Effect): Đo lường biến động do điều chỉnh giá bán niêm yết và chiết khấu thương mại. - Hiệu ứng Sản lượng (Volume Effect): Đo lường biến động do tổng khối lượng sữa tiêu thụ tăng hoặc giảm. - Hiệu ứng Cơ cấu (Mix Effect): Đo lường biến động do tỷ trọng bán hàng chuyển dịch giữa các sản phẩm có biên lợi nhuận cao (Sữa chua Probi, Sữa tươi Organic) và sản phẩm biên lợi nhuận thấp (Sữa đặc đóng lon).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent viết đặc tả toán học của mô hình PVM, định nghĩa rõ các ký hiệu và thực thi tính toán định lượng trực tiếp trên tệp `vinamilk_sales_pvm_q3.csv` trong Python Sandbox.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tài liệu đặc tả phương pháp luận phân rã PVM chuẩn mực áp dụng cho ngành sữa.**

---

### Nhiệm vụ 3: Thiết kế Quy trình Kiểm định Giả thuyết Chẩn đoán (Hypothesis Testing Protocol)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế quy trình 4 bước kiểm chứng giả thuyết kinh doanh cho Chuyên viên DA: Bước 1: Hình thành giả thuyết ban đầu (VD: 'Biên lợi nhuận giảm do chi phí bao bì tăng 15%'); Bước 2: Xác định tập dữ liệu chứng minh cần truy vấn (kết nối `vinamilk_sales_pvm_q3.csv` với `vinamilk_cogs_packaging_q3.csv` theo khóa `record_id` để đối chiếu `unit_packaging_inflation_pct`, `budget_packaging_cost_bil`, `actual_packaging_cost_bil`, `actual_raw_milk_cost_bil` và hiệu ứng dịch chuyển Mix); Bước 3: Thực hiện phép tính kiểm chứng số học độc lập trong Sandbox; Bước 4: Đánh giá độ tin cậy và phân định giữa tương quan ngẫu nhiên và nguyên nhân trực tiếp.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent tạo bảng ma trận kiểm định giả thuyết (Hypothesis Verification Matrix) gồm: Tên giả thuyết, Dữ liệu cần có, Công thức kiểm tra, Kết quả và Kết luận.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Ma trận quy trình kiểm định giả thuyết chẩn đoán kinh doanh tại Vinamilk.**

---

### Nhiệm vụ 4: Tổng hợp Báo cáo Phương pháp Luận Chẩn đoán & Quản trị Rủi ro
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Tổng hợp toàn bộ khung lý thuyết và phương pháp luận thành tệp Báo cáo Phương pháp Luận Chẩn đoán Doanh thu Vinamilk. Đưa ra các nguyên tắc cảnh báo khi sử dụng AI trong phân tích chẩn đoán: Không để AI đưa ra kết luận thiếu căn cứ định lượng.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp báo cáo `vinamilk_diagnostic_methodology_report.md` định dạng Markdown có cấu trúc chuyên nghiệp.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Phương pháp Luận Chẩn đoán `vinamilk_diagnostic_methodology_report.md` hoàn chỉnh.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S05_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S05_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 05: Thiết kế Cây Chỉ số KPI và Phương pháp Luận Chẩn đoán Kinh doanh tại Vinamilk
**Doanh nghiệp ứng dụng:** Công ty Cổ phần Sữa Việt Nam (Vinamilk)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Vinamilk]
- **Tập dữ liệu đầu vào sử dụng:** `vinamilk_sales_pvm_q3.csv`, `vinamilk_cogs_packaging_q3.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Xây dựng Cây Phân rã Chỉ số KPI Doanh nghiệp (KPI Driver Tree) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Sơ đồ Cây chỉ số KPI Driver Tree chi tiết mô tả cấu trúc tài chính của Vinamilk. |
| **Task 2** | Thiết lập Phương pháp Luận Phân rã Biến động Price - Volume - Mix (PVM Framework) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tài liệu đặc tả phương pháp luận phân rã PVM chuẩn mực áp dụng cho ngành sữa. |
| **Task 3** | Thiết kế Quy trình Kiểm định Giả thuyết Chẩn đoán (Hypothesis Testing Protocol) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Ma trận quy trình kiểm định giả thuyết chẩn đoán kinh doanh tại Vinamilk. |
| **Task 4** | Tổng hợp Báo cáo Phương pháp Luận Chẩn đoán & Quản trị Rủi ro | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Phương pháp Luận Chẩn đoán `vinamilk_diagnostic_methodology_report.md` hoàn chỉnh. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Xây dựng Cây Phân rã Chỉ số KPI Doanh nghiệp (KPI Driver Tree)
1. **Mục tiêu & Kỹ thuật Phân tích Dữ liệu (DA Techniques):**
   - Các trường dữ liệu khảo sát / đối soát: `[...]`
   - Chỉ số / Công thức toán học & thống kê áp dụng: `[...]`
   - Kết quả số học đo đạc cụ thể (Số bản ghi, tỷ lệ %, giá trị đo được): `[...]`
2. **Quy trình Điều phối AI Agent trên Google Antigravity:**
   - Câu lệnh Prompt điều phối Agent:
     ```text
     [Dán câu lệnh Prompt chi tiết sinh viên đã sử dụng để giao việc cho Agent]
     ```
   - Kỹ năng / Tool Agent đã kích hoạt: `[...]`
   - Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát): [Nhận xét tính chuẩn xác của mã lệnh hoặc kết quả do Agent thực thi trong Sandbox]
3. **Nhận định Kinh doanh & Rủi ro Phát hiện (Business Insights):**
   - Vấn đề thực tế phát hiện qua số liệu: `[...]`
   - Tác động đến hoạt động vận hành / doanh thu của Vinamilk: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Sơ đồ Cây chỉ số KPI Driver Tree chi tiết mô tả cấu trúc tài chính của Vinamilk.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Thiết lập Phương pháp Luận Phân rã Biến động Price - Volume - Mix (PVM Framework)
1. **Mục tiêu & Kỹ thuật Phân tích Dữ liệu (DA Techniques):**
   - Các trường dữ liệu khảo sát / đối soát: `[...]`
   - Chỉ số / Công thức toán học & thống kê áp dụng: `[...]`
   - Kết quả số học đo đạc cụ thể (Số bản ghi, tỷ lệ %, giá trị đo được): `[...]`
2. **Quy trình Điều phối AI Agent trên Google Antigravity:**
   - Câu lệnh Prompt điều phối Agent:
     ```text
     [Dán câu lệnh Prompt chi tiết sinh viên đã sử dụng để giao việc cho Agent]
     ```
   - Kỹ năng / Tool Agent đã kích hoạt: `[...]`
   - Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát): [Nhận xét tính chuẩn xác của mã lệnh hoặc kết quả do Agent thực thi trong Sandbox]
3. **Nhận định Kinh doanh & Rủi ro Phát hiện (Business Insights):**
   - Vấn đề thực tế phát hiện qua số liệu: `[...]`
   - Tác động đến hoạt động vận hành / doanh thu của Vinamilk: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tài liệu đặc tả phương pháp luận phân rã PVM chuẩn mực áp dụng cho ngành sữa.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Thiết kế Quy trình Kiểm định Giả thuyết Chẩn đoán (Hypothesis Testing Protocol)
1. **Mục tiêu & Kỹ thuật Phân tích Dữ liệu (DA Techniques):**
   - Các trường dữ liệu khảo sát / đối soát: `[...]`
   - Chỉ số / Công thức toán học & thống kê áp dụng: `[...]`
   - Kết quả số học đo đạc cụ thể (Số bản ghi, tỷ lệ %, giá trị đo được): `[...]`
2. **Quy trình Điều phối AI Agent trên Google Antigravity:**
   - Câu lệnh Prompt điều phối Agent:
     ```text
     [Dán câu lệnh Prompt chi tiết sinh viên đã sử dụng để giao việc cho Agent]
     ```
   - Kỹ năng / Tool Agent đã kích hoạt: `[...]`
   - Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát): [Nhận xét tính chuẩn xác của mã lệnh hoặc kết quả do Agent thực thi trong Sandbox]
3. **Nhận định Kinh doanh & Rủi ro Phát hiện (Business Insights):**
   - Vấn đề thực tế phát hiện qua số liệu: `[...]`
   - Tác động đến hoạt động vận hành / doanh thu của Vinamilk: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Ma trận quy trình kiểm định giả thuyết chẩn đoán kinh doanh tại Vinamilk.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Tổng hợp Báo cáo Phương pháp Luận Chẩn đoán & Quản trị Rủi ro
1. **Mục tiêu & Kỹ thuật Phân tích Dữ liệu (DA Techniques):**
   - Các trường dữ liệu khảo sát / đối soát: `[...]`
   - Chỉ số / Công thức toán học & thống kê áp dụng: `[...]`
   - Kết quả số học đo đạc cụ thể (Số bản ghi, tỷ lệ %, giá trị đo được): `[...]`
2. **Quy trình Điều phối AI Agent trên Google Antigravity:**
   - Câu lệnh Prompt điều phối Agent:
     ```text
     [Dán câu lệnh Prompt chi tiết sinh viên đã sử dụng để giao việc cho Agent]
     ```
   - Kỹ năng / Tool Agent đã kích hoạt: `[...]`
   - Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát): [Nhận xét tính chuẩn xác của mã lệnh hoặc kết quả do Agent thực thi trong Sandbox]
3. **Nhận định Kinh doanh & Rủi ro Phát hiện (Business Insights):**
   - Vấn đề thực tế phát hiện qua số liệu: `[...]`
   - Tác động đến hoạt động vận hành / doanh thu của Vinamilk: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Phương pháp Luận Chẩn đoán `vinamilk_diagnostic_methodology_report.md` hoàn chỉnh.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

### PHẦN 4: ĐỐI SOÁT TOÀN VẸN & KIỂM CHỨNG SỐ HỌC (DATA SANITY CHECK)
*Sinh viên kiểm chứng và đánh dấu xác nhận trước khi nộp bài:*
- [ ] 1. Tổng số dòng dữ liệu đầu ra được giải trình đầy đủ (Dữ liệu gốc = Dữ liệu sạch + Dữ liệu cách ly).
- [ ] 2. Toàn bộ các chỉ số thống kê (Mean, Median, Sum, Variance...) đã được kiểm tra bằng Python Sandbox, không có sai số ảo giác từ AI.
- [ ] 3. Không có bất kỳ giá trị NaN, Null hoặc định dạng sai lệch nào xuất hiện trong tệp dữ liệu sạch bàn giao.
- [ ] 4. Báo cáo tuân thủ nguyên tắc Minto Pyramid (thông điệp trọng tâm đặt trước, số liệu minh chứng đặt sau).

---

### PHẦN 5: DANH MỤC 02 SẢN PHẨM BÀN GIAO (DELIVERABLES SUBMISSION)
Sinh viên nộp đầy đủ **02 sản phẩm bắt buộc** theo quy định vào hệ thống LMS:
1. **Sản phẩm 1: Phiếu trình bày bài làm thực hành (Worksheet Breakdown):**
   - Tên tệp nộp: `DA301_S05_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Vinamilk, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


---

## 8. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1 - Mức độ hoàn thiện Phiếu trình bày bài làm và Break task (3.5 điểm):
  - Điền đầy đủ, bài bản cả 4 nhiệm vụ trong phiếu trình bày bài làm theo đúng mẫu quy định (1.5 điểm).
  - Ghi nhận chi tiết các bước phân tích, công thức tính toán và câu lệnh Prompt điều phối Agent rõ ràng (1.0 điểm).
  - Thực hiện kiểm chứng đối soát số học (Sanity Check) đầy đủ, giải trình số liệu mạch lạc (1.0 điểm).
- Tiêu chí 2 - Độ chính xác và chất lượng kết quả trả về từ AI Agent (3.5 điểm):
  - Tệp dữ liệu đầu ra được xử lý sạch sẽ, đúng cấu trúc, không còn lỗi dữ liệu hoặc ngoại lai chưa xử lý (1.5 điểm).
  - Kết quả tính toán số học, bảng chỉ số thống kê và phân rã chính xác 100%, có bằng chứng Sandbox độc lập (2.0 điểm).
- Tiêu chí 3 - Chiều sâu của Nhận định Kinh doanh và Giải pháp Đề xuất (2.0 điểm):
  - Nhận định chỉ ra đúng bản chất vấn đề từ dữ liệu thực chứng, không suy diễn cảm tính (1.0 điểm).
  - Đề xuất giải pháp hành động cụ thể, khả thi và bám sát bối cảnh thực tế của doanh nghiệp (1.0 điểm).
- Tiêu chí 4 - Tính Kỷ luật, Toàn vẹn Dữ liệu và Quy cách Nộp bài (1.0 điểm):
  - Nộp đầy đủ 02 sản phẩm bàn giao theo đúng quy cách đặt tên tệp và thời hạn quy định (0.5 điểm).
  - Tuân thủ nguyên tắc an toàn dữ liệu, cam kết liêm chính học thuật (0.5 điểm).

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

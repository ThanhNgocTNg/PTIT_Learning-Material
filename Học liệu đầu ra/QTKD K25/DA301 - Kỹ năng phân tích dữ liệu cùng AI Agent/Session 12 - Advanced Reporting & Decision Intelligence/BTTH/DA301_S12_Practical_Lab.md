# DA301_S12: Bài tập thực hành trên lớp - Thiết kế Kiến trúc Báo cáo Quản trị Đa cấp độ và Data Storytelling tại PNJ

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 12 - Advanced Reporting & Decision Intelligence
- **Thời lượng:** 45 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
PNJ là thương hiệu bán lẻ trang sức cao cấp số 1 Việt Nam với mạng lưới hơn 400 trung tâm kim hoàn. Hệ thống báo cáo hiện tại đang bị phàn nàn vì quá cồng kềnh, ngập tràn bảng số liệu chi tiết nhưng thiếu vắng các thông điệp quản trị chiến lược. Ban Tổng Giám đốc mất quá nhiều thời gian để tìm kiếm câu trả lời cốt lõi trong các tệp bảng tính hàng chục trang. Chuyên viên DA cần thiết kế kiến trúc hệ thống báo cáo quản trị 3 cấp độ (Operational, Tactical, Strategic) áp dụng nguyên tắc Kim tự tháp Minto (Answer First) và cơ chế thẩm định số liệu Human-in-the-loop Gate.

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
- **Thư mục Dataset Google Drive (Session 12):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/17oR-vCMRrMRGaHEq6XSVWNr930jCuqyd)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`pnj_store_sales.csv`** *(420 dòng, 19 cột)*: Giao dịch bán lẻ đa chi nhánh PNJ gồm doanh thu thuần (`net_revenue_vnd`), giá vốn (`cogs_vnd`), lợi nhuận gộp (`gross_profit_vnd`), chi phí vận hành (`operating_cost_vnd`), tồn kho tủ kính (`showcase_inventory_qty`) và nhân viên tư vấn (`sales_staff_id`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1DgKIgD9zPAunD4bOqCbm6X5HANyp0-BEF3LSxm7KtVo/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/119OoRDfJB2J2EBNGwg8KPj4bm47sofu8/view)
  - **`pnj_executive_kpi_snapshot.csv`** *(60 dòng, 11 cột)*: Bảng tổng hợp KPI điều hành theo vùng, kênh bán, dòng sản phẩm gồm doanh thu kế hoạch vs thực tế, lợi nhuận gộp (`gross_profit_bil`) và khách VIP (`vip_customer_count`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1mL0gewRfhSFihaSDjGxayCSGgh_N2TE5Nf4NrHO5qTg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1lvgEeA_aOdZiw15zUpGDmSX180Y1zzSK/view)
  - **`pnj_product_margins.csv`** *(20 dòng, 5 cột)*: Danh mục biên lợi nhuận gộp mục tiêu và giá trị hóa đơn trung bình theo dòng trang sức PNJ — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1jn7pG0IocdbQ1ffCWA8MD7DF7mTLI1esOmADBSmLnzM/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/14fPsZV7SSpf9y-LE9-tfwydkdBngwcec/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1BrzIkbENZy3KXHkOhKd09y7aJciyMZpb/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S12_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/1UGTZQrIO7Usmbuk_fgWW5BBPp4D_18fL/view)

#### Bảng 4.1: Trích xuất mẫu `pnj_store_sales.csv` (5/420 dòng đầu)
| transaction_id | store_id | channel | transaction_date | product_line | product_name | metal_weight_chi | labor_fee_vnd |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PNJ_TX_10001 | PNJ_STR_021 | B2B_Wholesale | 2024-10-24 | PL_GOLD_24K | Vang Mieng & Nhan Tron Tron 24K | 0.61 | 0 |
| PNJ_TX_10002 | PNJ_STR_003 | Mall_Store | 2024-10-07 | PL_SILVER | Trang Suc Bac PNJSilver | 0 | 1,500,000 |
| PNJ_TX_10003 | PNJ_STR_017 | Online_Ecom | 2024-10-08 | PL_SILVER | Trang Suc Bac PNJSilver | 0 | 250,000 |
| PNJ_TX_10004 | PNJ_STR_019 | Street_Store | 2024-10-11 | PL_JEWEL_14K | Trang Suc Vang 14K Thoi Trang | 4.14 | 250,000 |
| PNJ_TX_10005 | PNJ_STR_005 | Flagship_Store | 2024-10-26 | PL_JEWEL_18K | Trang Suc Vang 18K Y & Kim Cuong | 4.81 | 800,000 |

#### Bảng 4.2: Trích xuất mẫu `pnj_executive_kpi_snapshot.csv` (5/60 dòng đầu)
| region_code | sales_channel | product_line | month_period | revenue_budget_bil | revenue_actual_bil | revenue_variance_bil | gross_profit_bil |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mien Bac | Retail_Stores | Vang Tai Chinh | 2024-10 | 35.99 | 38.65 | 2.66 | 1.4339 |
| Mien Bac | Retail_Stores | Trang Suc Vang | 2024-10 | 22.12 | 21.34 | -0.78 | 6.1118 |
| Mien Bac | Retail_Stores | Da Quy & Kim Cuong | 2024-10 | 26.57 | 28.04 | 1.47 | 6.1295 |
| Mien Bac | Retail_Stores | PNJSilver | 2024-10 | 59.78 | 59.38 | -0.4 | 13.6396 |
| Mien Bac | TT_ThuongMai | Vang Tai Chinh | 2024-10 | 44.04 | 44.08 | 0.04 | 1.1461 |

#### Bảng 4.3: Trích xuất mẫu `pnj_product_margins.csv` (5/20 dòng đầu)
| Product_Line_Code | Product_Line_Name | Category_Group | Target_Gross_Margin_Pct | Avg_Ticket_VND |
| :--- | :--- | :--- | :--- | :--- |
| PL_GOLD_24K | Vang Mieng & Nhan Tron Tron 24K | Vang Tai Chinh | 1.8 | 8,200,000 |
| PL_JEWEL_18K | Trang Suc Vang 18K Y & Kim Cuong | Trang Suc Cao Cap | 28.5 | 18,500,000 |
| PL_JEWEL_14K | Trang Suc Vang 14K Thoi Trang | Trang Suc Pho Thong | 34 | 9,200,000 |
| PL_DIAMOND | Kim Cuong Roi & Da Quy GIA | Da Quy & Kim Cuong | 22 | 45,000,000 |
| PL_SILVER | Trang Suc Bac PNJSilver | Trang Suc Bac | 45 | 850,000 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `pnj_executive_kpi_snapshot.csv` (60 dòng):**
  - Tổng Doanh thu kế hoạch (`SUM(revenue_budget_bil)`): **2,451.88 tỷ VNĐ**
  - Tổng Doanh thu thực tế (`SUM(revenue_actual_bil)`): **2,446.70 tỷ VNĐ**
  - Tổng Lợi nhuận gộp thực tế (`SUM(gross_profit_bil)`): **461.88 tỷ VNĐ**
  - Tổng lượng khách hàng VIP (`SUM(vip_customer_count)`): **88,376 khách hàng**
- **Tệp `pnj_store_sales.csv` (420 giao dịch):**
  - Tổng Doanh thu thuần (`SUM(net_revenue_vnd)`): **5,990,141,295 VNĐ**
  - Tổng Lợi nhuận gộp (`SUM(gross_profit_vnd)`): **1,456,098,306 VNĐ**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Thiết kế Phân tầng Báo cáo Quản trị 3 Cấp độ (3-Tier Reporting Architecture)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế cấu trúc phân tầng thông tin đáp ứng đúng nhu cầu của từng đối tượng người xem: - Tầng 1 - Báo cáo Vận hành (Operational Dashboard - Dành cho Cửa hàng trưởng): Cập nhật theo ngày, theo ca làm việc;   chỉ số trọng tâm: Doanh số thực tế hôm nay, Tồn kho tủ kính, Năng suất tư vấn viên, Tỷ lệ chốt đơn (Conversion Rate). - Tầng 2 - Báo cáo Chiến thuật (Tactical Dashboard - Dành cho Giám đốc Khối / Vùng): Cập nhật theo tuần/tháng;   chỉ số trọng tâm: So sánh Target vs Actual giữa các chi nhánh, Cơ cấu dòng sản phẩm, Hiệu quả chiến dịch Marketing. - Tầng 3 - Báo cáo Chiến lược (Strategic Scorecard - Dành cho Ban Tổng Giám đốc / HĐQT): Cập nhật theo quý;   chỉ số trọng tâm: Doanh thu thuần, Biên lợi nhuận ròng, Lợi nhuận trên vốn đầu tư (ROIC), Tăng trưởng doanh thu cửa hàng hiện hữu (SSSG).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent vẽ sơ đồ phân tầng báo cáo 3 cấp độ bằng cú pháp Mermaid và lập bảng ma trận phân quyền truy cập thông tin.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Sơ đồ Kiến trúc Phân tầng Báo cáo Quản trị 3 cấp độ tại PNJ.**

---

### Nhiệm vụ 2: Ứng dụng Kỹ thuật Kể chuyện Dữ liệu theo Kim tự tháp Minto (Answer First)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Xác lập nguyên tắc biên soạn báo cáo quản trị theo mô hình Minto Pyramid: - Nguyên tắc 'Thông điệp đi trước, Chi tiết theo sau' (BLUF - Bottom Line Up Front):   Đặt thông điệp hành động và kết luận quan trọng nhất lên đầu trang báo cáo (Executive Summary Box). - Cấu trúc lập luận theo quy tắc MECE (Mutually Exclusive, Collectively Exhaustive):   Phân nhóm các luận điểm thành 3 trụ cột không trùng lặp: Trụ cột Tăng trưởng Doanh số, Trụ cột Tối ưu Cơ cấu Sản phẩm, và Trụ cột Năng suất Vận hành. - Chuyển hóa từ Quan sát số liệu (Observation) sang Nhận định có giá trị (Actionable Insight).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent soạn thảo mẫu khung báo cáo điều hành 1 trang (One-page Executive Summary Template) áp dụng cấu trúc Kim tự tháp Minto.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Khung cấu trúc Báo cáo Điều hành áp dụng nguyên tắc Kim tự tháp Minto.**

---

### Nhiệm vụ 3: Thiết lập Quy trình Cổng Kiểm soát Con người (Human-in-the-loop Gate)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế quy trình chốt phê duyệt báo cáo tự động của Agent: - AI Agent chỉ đóng vai trò Trợ lý phân tích: Tự động tổng hợp số liệu, vẽ biểu đồ và viết bản nháp báo cáo. - Chuyên viên DA đóng vai trò Trọng tài thẩm định (Human Gatekeeper):   + Bước 1: Kiểm tra tính toàn vẹn và đối soát số học (Reconciliation Check).   + Bước 2: Rà soát tính hợp lý của các nhận định kinh doanh do AI đề xuất.   + Bước 3: Ký duyệt số (Digital Sign-off) để hệ thống tự động phát hành báo cáo. - Tuyệt đối không cho phép AI tự động gửi báo cáo trực tiếp đến Ban Giám đốc khi chưa có phê duyệt của con người.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent mô hình hóa quy trình Human-in-the-loop Gate bằng sơ đồ trạng thái (State Diagram) gồm các bước: Draft -> Verification -> Human Approval -> Published.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Quy trình kiểm soát chất lượng và phê duyệt báo cáo Human-in-the-loop Gate tại PNJ.**

---

### Nhiệm vụ 4: Xuất bản Tài liệu Thiết kế Hệ thống Báo cáo Quản trị Thông minh PNJ
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Tổng hợp thành Tài liệu Đặc tả Hệ thống Báo cáo Quản trị Thông minh (Decision Intelligence Reporting Specification). Bổ sung bộ tiêu chuẩn thiết kế Dashboard trực quan (Visual Design Guidelines): Tỷ lệ Data-Ink Ratio, Bảng màu nhận diện thương hiệu PNJ (Vàng gold và Xanh navy).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp tài liệu `pnj_reporting_intelligence_specification.md` định dạng Markdown.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Tài liệu Đặc tả Báo cáo Quản trị `pnj_reporting_intelligence_specification.md` hoàn chỉnh.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S12_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S12_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 12: Thiết kế Kiến trúc Báo cáo Quản trị Đa cấp độ và Data Storytelling tại PNJ
**Doanh nghiệp ứng dụng:** Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại PNJ]
- **Tập dữ liệu đầu vào sử dụng:** `pnj_store_sales.csv`, `pnj_executive_kpi_snapshot.csv`, `pnj_product_margins.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Thiết kế Phân tầng Báo cáo Quản trị 3 Cấp độ (3-Tier Reporting Architecture) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Sơ đồ Kiến trúc Phân tầng Báo cáo Quản trị 3 cấp độ tại PNJ. |
| **Task 2** | Ứng dụng Kỹ thuật Kể chuyện Dữ liệu theo Kim tự tháp Minto (Answer First) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Khung cấu trúc Báo cáo Điều hành áp dụng nguyên tắc Kim tự tháp Minto. |
| **Task 3** | Thiết lập Quy trình Cổng Kiểm soát Con người (Human-in-the-loop Gate) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Quy trình kiểm soát chất lượng và phê duyệt báo cáo Human-in-the-loop Gate tại PNJ. |
| **Task 4** | Xuất bản Tài liệu Thiết kế Hệ thống Báo cáo Quản trị Thông minh PNJ | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Tài liệu Đặc tả Báo cáo Quản trị `pnj_reporting_intelligence_specification.md` hoàn chỉnh. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Thiết kế Phân tầng Báo cáo Quản trị 3 Cấp độ (3-Tier Reporting Architecture)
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
   - Tác động đến hoạt động vận hành / doanh thu của PNJ: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Sơ đồ Kiến trúc Phân tầng Báo cáo Quản trị 3 cấp độ tại PNJ.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Ứng dụng Kỹ thuật Kể chuyện Dữ liệu theo Kim tự tháp Minto (Answer First)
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
   - Tác động đến hoạt động vận hành / doanh thu của PNJ: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Khung cấu trúc Báo cáo Điều hành áp dụng nguyên tắc Kim tự tháp Minto.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Thiết lập Quy trình Cổng Kiểm soát Con người (Human-in-the-loop Gate)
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
   - Tác động đến hoạt động vận hành / doanh thu của PNJ: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Quy trình kiểm soát chất lượng và phê duyệt báo cáo Human-in-the-loop Gate tại PNJ.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Xuất bản Tài liệu Thiết kế Hệ thống Báo cáo Quản trị Thông minh PNJ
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
   - Tác động đến hoạt động vận hành / doanh thu của PNJ: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Tài liệu Đặc tả Báo cáo Quản trị `pnj_reporting_intelligence_specification.md` hoàn chỉnh.**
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
   - Tên tệp nộp: `DA301_S12_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của PNJ, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

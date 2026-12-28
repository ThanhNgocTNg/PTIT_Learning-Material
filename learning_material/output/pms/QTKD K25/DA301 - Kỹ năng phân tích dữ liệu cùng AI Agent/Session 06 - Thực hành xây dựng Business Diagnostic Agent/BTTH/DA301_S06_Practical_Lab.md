# DA301_S06: Bài tập thực hành trên lớp - Xây dựng Business Diagnostic Agent Phân tích Biến động Doanh thu PVM và Đứt gãy Hàng hóa tại TH True Milk

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 06 - Thực hành xây dựng Business Diagnostic Agent
- **Thời lượng:** 180 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Tập đoàn TH (TH True Milk)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Tập đoàn TH sở hữu thương hiệu sữa tươi sạch TH True Milk với chuỗi trang trại công nghệ cao và hệ thống phân phối đa kênh trải rộng khắp 63 tỉnh thành. Kết thúc quý vừa qua, báo cáo nhanh của Giám đốc Tài chính ghi nhận doanh thu thực tế toàn tập đoàn đạt 91.5 tỷ VNĐ, sụt giảm 8.5 tỷ VNĐ (-8.5%) so với mục tiêu kế hoạch 100 tỷ VNĐ. Tuy nhiên, các bộ phận đang tranh luận gay gắt về nguyên nhân: Phòng Bán hàng cho rằng do giá bán bị ép giảm trước sự cạnh tranh gay gắt của đối thủ; Phòng Marketing nhận định sản lượng tiêu thụ vẫn tốt nhưng người tiêu dùng chuyển sang mua dòng sữa chua giá rẻ; trong khi Khối Chuỗi cung ứng lại báo cáo nhiều siêu thị và đại lý bị đứt hàng cục bộ (Out-of-Stock) không có sữa tươi thanh trùng để bán. Trong buổi thực hành này, sinh viên đóng vai trò Chuyên viên Phân tích Chẩn đoán Kinh doanh (Business Diagnostic Analyst), trực tiếp cấu hình và vận hành AI Agent thực hiện phân rã số học 3 chiều Price - Volume - Mix (PVM), khoan sâu theo vùng miền / kênh phân phối và định lượng doanh số bị mất do đứt gãy tồn kho.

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
- **Thư mục Dataset Google Drive (Session 06):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1L-6rKakA6_MvSLDeKOcDPV1mslyGI4Wu)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`thtruemilk_regional_sales.csv`** *(360 dòng, 23 cột)*: Kết quả kinh doanh theo 4 vùng (`Mien Bac`, `Mien Trung`, `Mien Nam`, `Tay Nguyen`), 3 kênh (`General Trade (GT)`, `Modern Trade (MT)`, `TH True Mart`) và 4 dòng sản phẩm chính, gồm đầy đủ sản lượng, đơn giá, doanh thu kế hoạch (`Prior_*`) vs thực tế (`Current_*`), tỷ lệ đứt hàng (`OOS_Rate_Pct`) và biến động lợi nhuận gộp (`GP_Variance`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1z7P80N9ki7es8M3DMGleBuU85Z2K-acYvEwCJvLt7-o/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1v3NV4BC13GQ0bJwRXkqFD5RT2Z8G96OF/view)
  - **`thtruemilk_product_master.csv`** *(25 dòng, 10 cột)*: Danh mục sản phẩm chuẩn của TH True Milk gồm giá vốn (`Std_Cost`), giá niêm yết (`Base_Price`), biên lợi nhuận mục tiêu (`Margin`, `Target_Margin_Pct`) và tỷ lệ đứt hàng chuẩn (`OOS_Rate`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1URcOiNQPti_wtGd0WEuya8YRker4NioGn5n_p1mNoQE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1FVTAalqc4_PHjMZPpzA-hReFO_mE6IKX/view)
- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**
  - **`vinamilk_regional_channel_sales.csv`** *(60 dòng, 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1uZ5whisnz4TEqyMwqESmT7O4ZqDNeY-6Y65wy6n76a0/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1GM2pjQqPJ_B5LU7LcpUpPjS_hfs4sO3T/view)
  - **`vinamilk_supply_promo_factors.csv`** *(30 dòng, 5 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1cOihrE1JOoA1-_DXzEkiEhZ38GmhSHFvK6iHH1PAzEs/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1Xs4zB6-5ZkJkbwB7YThpog7PefgMwD3t/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1z3UfdxQT7CkFN9g1YuWZY0bB9CXjF_bC/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S06_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/1QbnnDij4njB5t3PN-t_Ibkzsv5e6y3S7/view)

#### Bảng 4.1: Trích xuất mẫu `thtruemilk_regional_sales.csv` (5/360 dòng đầu)
| Record_ID | Region | Sales_Channel | Product_SKU | Product_Name | Category | Prior_Volume | Current_Volume |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TH_REC_0001 | Mien Bac | General Trade (GT) | TH_SKU_01 | Sua tuoi tiet trung TH 180ml | Sua tuoi tiet trung | 576 | 530 |
| TH_REC_0002 | Mien Bac | General Trade (GT) | TH_SKU_02 | Sua tuoi thanh trung TH 1L | Sua tuoi thanh trung | 839 | 802 |
| TH_REC_0003 | Mien Bac | General Trade (GT) | TH_SKU_03 | Sua chua an TH TopKid | Sua chua an | 517 | 474 |
| TH_REC_0004 | Mien Bac | General Trade (GT) | TH_SKU_04 | Sua hat cao cap TH Macca Oc Cho | Sua hat cao cap | 953 | 904 |
| TH_REC_0005 | Mien Bac | General Trade (GT) | TH_SKU_05 | Sua tuoi tiet trung It Duong 110ml | Sua tuoi tiet trung | 448 | 438 |

#### Bảng 4.2: Trích xuất mẫu `thtruemilk_product_master.csv` (5/25 dòng đầu)
| SKU | Product_Name | Category | Std_Cost | Base_Price | Actual_Avg_Price | Margin | Target_Margin_Pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TH_SKU_01 | Sua tuoi tiet trung TH 180ml | Sua tuoi tiet trung | 225,000 | 340,000 | 334,000 | 33.82 | 35.32 |
| TH_SKU_02 | Sua tuoi thanh trung TH 1L | Sua tuoi thanh trung | 265,000 | 420,000 | 410,000 | 36.9 | 38.4 |
| TH_SKU_03 | Sua chua an TH TopKid | Sua chua an | 175,000 | 285,000 | 277,000 | 38.6 | 40.1 |
| TH_SKU_04 | Sua hat cao cap TH Macca Oc Cho | Sua hat cao cap | 310,000 | 520,000 | 514,000 | 40.38 | 41.88 |
| TH_SKU_05 | Sua tuoi tiet trung It Duong 110ml | Sua tuoi tiet trung | 165,000 | 250,000 | 250,000 | 34 | 35.5 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `thtruemilk_regional_sales.csv` (360 dòng):**
  - Tổng Doanh thu kế hoạch / kỳ gốc (`SUM(Prior_Revenue)`): **100,000.00 triệu VNĐ**
  - Tổng Doanh thu thực tế (`SUM(Current_Revenue)`): **91,500.00 triệu VNĐ**
  - Tổng Chênh lệch doanh thu (`SUM(Revenue_Variance)`): **-8,500.00 triệu VNĐ**
  - Tổng Sản lượng thực tế (`SUM(Current_Volume)`): **255,741 thùng**
  - Tỷ lệ đứt hàng bình quân toàn mạng lưới (`MEAN(OOS_Rate_Pct)`): **6.83%**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Phân rã Biến động Doanh thu Số học theo Mô hình Price - Volume - Mix (PVM)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát dữ liệu thực tế và kế hoạch trong `thtruemilk_regional_sales.csv`. Sinh viên tính toán biến động doanh thu tổng thể: $\Delta \text{Revenue} = \text{Revenue}_{Actual} - \text{Revenue}_{Budget} = -8.5\text{ tỷ VNĐ}$. Sau đó, thực hiện phân rã số học chính xác 100% thành 3 cấu phần độc lập cho từng dòng sản phẩm (Sữa tươi tiệt trùng, Sữa tươi thanh trùng, Sữa chua ăn, Sữa hạt cao cấp): (1) Hiệu ứng Giá (Price Effect): $\text{PE} = (P_{Actual} - P_{Budget}) \times Q_{Actual}$. (2) Hiệu ứng Sản lượng (Volume Effect): $\text{VE} = (Q_{Actual} - Q_{Budget}) \times P_{Budget}$. (3) Hiệu ứng Cơ cấu (Mix Effect): Đo lường sự chuyển dịch tỷ trọng giữa các sản phẩm có giá trị cao và thấp. Kiểm tra tính nhất quán toán học: Tổng của Price Effect + Volume Effect + Mix Effect phải khớp chính xác tuyệt đối với $\Delta \text{Revenue}$.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Business Diagnostic Skill trên Google Antigravity. Ra lệnh cho Agent chạy mã Python trong Sandbox để tính toán bảng phân rã PVM cho từng dòng sản phẩm. Yêu cầu Agent đối soát tổng 3 hiệu ứng với con số -8.5 tỷ VNĐ và xuất bảng ma trận đóng góp PVM chi tiết.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng phân rã biến động doanh thu PVM chi tiết theo 4 dòng sản phẩm của TH True Milk.**

---

### Nhiệm vụ 2: Phân tích Khoan sâu Đa chiều theo Vùng miền và Kênh Phân phối (Drill-down)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thực hiện thao tác khoan sâu (Drill-down) dữ liệu để xác định tâm chấn sụt giảm doanh số: - Khoan sâu theo Vùng địa lý: So sánh mức độ hoàn thành chỉ tiêu (% Target Achieved) giữa Vùng Bắc, Vùng Trung, Vùng Nam và Vùng Tây Nguyên.   Xác định vùng nào có mức giảm tuyệt đối lớn nhất và vùng nào có tỷ lệ giảm % sâu nhất. - Khoan sâu theo Kênh phân phối: Bóc tách hiệu suất giữa Kênh truyền thống GT, Kênh siêu thị MT và Kênh chuỗi cửa hàng TH True Mart.   Đánh giá xem kênh MT sụt giảm do bị đối thủ chiếm quầy kệ hay do khách hàng chuyển dịch sang mua sắm trực tuyến.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent lập bảng tổng hợp chéo 2 chiều (Pivot Matrix) giữa Vùng miền và Kênh phân phối. Lọc ra danh sách 3 điểm giao thoa (Intersection Nodes) có mức thâm hụt ngân sách nặng nề nhất cần ưu tiên xử lý.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Ma trận phân tích khoan sâu đa chiều Vùng miền x Kênh phân phối tại TH True Milk.**

---

### Nhiệm vụ 3: Phân tích Chẩn đoán Đứt gãy Hàng hóa & Định lượng Doanh số Bị mất (OOS Lost Sales)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Kết hợp dữ liệu bán hàng với tỷ lệ đứt hàng thực tế `OOS_Rate_Pct` trong `thtruemilk_regional_sales.csv` và chuẩn tham chiếu `OOS_Rate` từ `thtruemilk_product_master.csv`: - Nhận diện các dòng sản phẩm có tỷ lệ OOS cao bất thường (> 8% thời gian quầy kệ trống hàng). - Áp dụng công thức định lượng doanh số tiềm năng bị mất:   $\text{Lost Sales} = \text{Revenue}_{Actual} \times \frac{\text{OOS\_Rate}}{1 - \text{OOS\_Rate}}$. - So sánh doanh số bị mất do OOS với mức thâm hụt của Hiệu ứng Sản lượng (Volume Effect):   Chứng minh bằng số liệu thực tế rằng sản lượng sụt giảm chủ yếu do nhà máy không kịp cung ứng sữa tươi thanh trùng đến các siêu thị phía Nam,   chứ không phải do khách hàng từ bỏ thương hiệu TH True Milk.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent tính toán tổng giá trị Lost Sales do OOS cho từng vùng miền và từng dòng sản phẩm trong Sandbox. Vẽ biểu đồ Waterfall thể hiện các cấu phần làm suy giảm doanh thu từ Kế hoạch đến Thực tế.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng định lượng doanh số bị mất do đứt hàng OOS và Biểu đồ thác nước (Waterfall Chart) biến động doanh thu.**

---

### Nhiệm vụ 4: Lập Báo cáo Chẩn đoán Nguyên nhân Cốt lõi & Đề xuất Kế hoạch Hành động
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Tổng hợp toàn bộ các bằng chứng số liệu thành Báo cáo Chẩn đoán Kinh doanh Toàn diện (Business Diagnostic Report) gửi Tổng Giám đốc TH True Milk: - Tóm tắt quản trị (Executive Summary): Nêu rõ doanh thu giảm 8.5 tỷ VNĐ gồm 3 nguyên nhân: OOS gây mất 4.2 tỷ VNĐ, Hiệu ứng Cơ cấu dịch chuyển mất 2.8 tỷ VNĐ, và Giảm giá khuyến mãi mất 1.5 tỷ VNĐ. - Khuyến nghị hành động 30-60-90 ngày:   + 30 ngày: Điều chuyển nguồn cung sữa tươi thanh trùng từ trang trại Nghệ An vào kho Bình Dương để giải quyết đứt hàng kênh MT phía Nam.   + 60 ngày: Thiết kế lại chính sách giá và chiết khấu cho dòng sữa hạt cao cấp.   + 90 ngày: Tích hợp hệ thống cảnh báo tồn kho tự động giữa các siêu thị MT và nhà máy chế biến.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp Báo cáo Chẩn đoán Kinh doanh hoàn chỉnh định dạng Markdown (`thtruemilk_business_diagnostic_report.md`). Báo cáo phải trình bày rõ ràng, mạch lạc, số liệu chuẩn xác 100% và phân nhiệm cụ thể cho các phòng ban.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Chẩn đoán Kinh doanh Hoàn chỉnh `thtruemilk_business_diagnostic_report.md` đạt chuẩn chuyên gia DA.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S06_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S06_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 06: Xây dựng Business Diagnostic Agent Phân tích Biến động Doanh thu PVM và Đứt gãy Hàng hóa tại TH True Milk
**Doanh nghiệp ứng dụng:** Tập đoàn TH (TH True Milk)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại TH True Milk]
- **Tập dữ liệu đầu vào sử dụng:** `thtruemilk_regional_sales.csv`, `thtruemilk_product_master.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Phân rã Biến động Doanh thu Số học theo Mô hình Price - Volume - Mix (PVM) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng phân rã biến động doanh thu PVM chi tiết theo 4 dòng sản phẩm của TH True Milk. |
| **Task 2** | Phân tích Khoan sâu Đa chiều theo Vùng miền và Kênh Phân phối (Drill-down) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Ma trận phân tích khoan sâu đa chiều Vùng miền x Kênh phân phối tại TH True Milk. |
| **Task 3** | Phân tích Chẩn đoán Đứt gãy Hàng hóa & Định lượng Doanh số Bị mất (OOS Lost Sales) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng định lượng doanh số bị mất do đứt hàng OOS và Biểu đồ thác nước (Waterfall Chart) biến động doanh thu. |
| **Task 4** | Lập Báo cáo Chẩn đoán Nguyên nhân Cốt lõi & Đề xuất Kế hoạch Hành động | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Chẩn đoán Kinh doanh Hoàn chỉnh `thtruemilk_business_diagnostic_report.md` đạt chuẩn chuyên gia DA. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Phân rã Biến động Doanh thu Số học theo Mô hình Price - Volume - Mix (PVM)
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
   - Tác động đến hoạt động vận hành / doanh thu của TH True Milk: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng phân rã biến động doanh thu PVM chi tiết theo 4 dòng sản phẩm của TH True Milk.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Phân tích Khoan sâu Đa chiều theo Vùng miền và Kênh Phân phối (Drill-down)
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
   - Tác động đến hoạt động vận hành / doanh thu của TH True Milk: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Ma trận phân tích khoan sâu đa chiều Vùng miền x Kênh phân phối tại TH True Milk.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Phân tích Chẩn đoán Đứt gãy Hàng hóa & Định lượng Doanh số Bị mất (OOS Lost Sales)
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
   - Tác động đến hoạt động vận hành / doanh thu của TH True Milk: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng định lượng doanh số bị mất do đứt hàng OOS và Biểu đồ thác nước (Waterfall Chart) biến động doanh thu.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Lập Báo cáo Chẩn đoán Nguyên nhân Cốt lõi & Đề xuất Kế hoạch Hành động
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
   - Tác động đến hoạt động vận hành / doanh thu của TH True Milk: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Chẩn đoán Kinh doanh Hoàn chỉnh `thtruemilk_business_diagnostic_report.md` đạt chuẩn chuyên gia DA.**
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
   - Tên tệp nộp: `DA301_S06_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của TH True Milk, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

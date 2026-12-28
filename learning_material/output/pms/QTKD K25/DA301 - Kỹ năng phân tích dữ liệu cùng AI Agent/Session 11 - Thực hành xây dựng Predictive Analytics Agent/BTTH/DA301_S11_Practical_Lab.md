# DA301_S11: Bài tập thực hành trên lớp - Xây dựng Predictive Analytics Agent Dự báo Nhu cầu Thực phẩm Tươi sống và Tối ưu Tồn kho tại Co.opmart

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 11 - Thực hành xây dựng Predictive Analytics Agent
- **Thời lượng:** 180 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Hệ thống Siêu thị Co.opmart (Liên hiệp Hợp tác xã Thương mại TP.HCM - Saigon Co.op)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Hệ thống Siêu thị Co.opmart (Saigon Co.op) là mạng lưới bán lẻ thuần Việt lớn nhất với hơn 130 siêu thị và hàng trăm cửa hàng Co.op Food. Trong hoạt động kinh doanh bán lẻ, nhóm hàng Thực phẩm Tươi sống (Fresh Food: Thịt bò mát, Cá hồi phi-lê, Rau củ quả chuẩn VietGAP) đóng vai trò 'nam châm' hút khách đến siêu thị nhưng cũng là nhóm hàng có rủi ro quản trị tồn kho cao nhất: Hạn sử dụng cực ngắn (24h - 48h). Nếu bộ phận thu mua đặt hàng quá nhiều, lượng hàng thừa cuối ngày phải giảm giá thanh lý 50-70% hoặc hủy bỏ gây tổn thất hàng trăm triệu đồng (Spoilage Loss); ngược lại nếu đặt hàng quá ít, quầy kệ bị trống hàng từ đầu giờ chiều (Stockout), làm mất doanh số và khiến khách hàng chuyển sang siêu thị đối thủ. Trong buổi thực hành này, sinh viên đóng vai trò Chuyên viên Phân tích Dự báo Chuỗi Cung ứng (Supply Chain Forecasting Analyst), trực tiếp cấu hình AI Agent thực hiện làm mịn dữ liệu chuỗi thời gian, xây dựng và so sánh các mô hình dự báo Baseline (SMA, WMA, Hồi quy), đánh giá sai số MAE/RMSE/MAPE trên tập Holdout, và áp dụng bài toán Newsvendor để xác định lượng hàng tồn kho an toàn tối ưu.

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
- **Thư mục Dataset Google Drive (Session 11):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1cKMhDk07XSwMdt2amkoLUWZjSNw36df9)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`coopmart_fresh_daily_sales.csv`** *(1,092 dòng, 16 cột)*: Chuỗi thời gian tiêu thụ thực phẩm tươi sống xuyên suốt **52 tuần** (`Week_Number` 1..52, 364 ngày × 3 nhóm hàng trọng điểm: `Thịt Tươi`, `Thủy Hải Sản`, `Rau Củ`) gồm sản lượng đặt, nhu cầu thực tế, lượng bán, lượng hủy (`Wastage_Kg`), lượng thiếu hụt (`Lost_Sales_Kg`), giá bán, nhiệt độ và ngày lễ — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1YUoXFDv3Hkuo9G46SlPd0252n04hZvf8QPeert-pzUs/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1WmwFJ5TPd91wsO2z0jhHYGabD1JW8SKd/view)
  - **`coopmart_fresh_inventory.csv`** *(25 dòng, 12 cột)*: Bảng thông số chi phí và vận hành gồm giá vốn (`Cost_Price`), giá bán (`Selling_Price`), giá trị thanh lý cuối ngày (`Salvage_Value`), chi phí lưu kho, phạt thiếu hàng và `Lead_Time_Days` phục vụ mô hình Newsvendor — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1uPUIUhTXW31zJ8uEpdugX2e2WW7G2nz56Ic3xR_zsO4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1x_Wb_ZGIO8-6z-YshZeNWGlfa4DfQ2w2/view)
- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**
  - **`wincommerce_weekly_demand_history.csv`** *(60 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1eIoV7NL6eA9LZJwu9PwIs1-cQo_clqZVVeKnSvag9CE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1PhYLOYeBAun6-MK6Xz58nNnpTUYsiwwF/view)
  - **`wincommerce_promo_cost_parameters.csv`** *(20 dòng, 5 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1jgxjVFIyKocSjEc2KzbSZH9wVs_kJP3RCFI9kweKZd4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1Q3kHuj4oRPSJ7tGDHCqMhuj7Scgobt2x/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1JZJ1HnKWxmUfFUPnxtQ6wBLZY08ssvgH/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S11_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/1VDP-qkedB8WTBFpm-ulIMme3wQfgikz4/view)

#### Bảng 4.1: Trích xuất mẫu `coopmart_fresh_daily_sales.csv` (5/1,092 dòng đầu)
| Date | Week_Number | Store_Name | Item_SKU | Item_Name | Category | Unit_Price_VND | Temperature_C |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2024-01-01 | 1 | Co.opmart Cong Quynh | SKU_FRESH_01 | Thit heo ba roi Vissan | Thịt Tươi | 155,000 | 27.1 |
| 2024-01-01 | 1 | Co.opmart Cong Quynh | SKU_FRESH_03 | Ca hoi Nauy tuoi nguyen con | Thủy Hải Sản | 390,000 | 27.1 |
| 2024-01-01 | 1 | Co.opmart Cong Quynh | SKU_FRESH_05 | Rau cai ngot Co.op Organic | Rau Củ | 28,000 | 27.1 |
| 2024-01-02 | 1 | Co.opmart Phan Van Tri | SKU_FRESH_01 | Thit heo ba roi Vissan | Thịt Tươi | 155,000 | 29.1 |
| 2024-01-02 | 1 | Co.opmart Phan Van Tri | SKU_FRESH_03 | Ca hoi Nauy tuoi nguyen con | Thủy Hải Sản | 390,000 | 29.1 |

#### Bảng 4.2: Trích xuất mẫu `coopmart_fresh_inventory.csv` (5/25 dòng đầu)
| Item_SKU | Item_Name | Category | Shelf_Life_Days | Cost_Price | Selling_Price | Salvage_Value | Cost_Price_Kg |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SKU_FRESH_01 | Thit heo ba roi Vissan | Thịt Tươi | 3 | 115,000 | 155,000 | 40,250 | 115,000 |
| SKU_FRESH_02 | Thit bo uc phi le | Thịt Tươi | 4 | 185,000 | 260,000 | 64,750 | 185,000 |
| SKU_FRESH_03 | Ca hoi Nauy tuoi nguyen con | Thủy Hải Sản | 2 | 280,000 | 390,000 | 98,000 | 280,000 |
| SKU_FRESH_04 | Tom su tuoi song | Thủy Hải Sản | 2 | 210,000 | 295,000 | 73,500 | 210,000 |
| SKU_FRESH_05 | Rau cai ngot Co.op Organic | Rau Củ | 2 | 18,000 | 28,000 | 6,300 | 18,000 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `coopmart_fresh_daily_sales.csv` (1,092 dòng — đủ 52 tuần `Week_Number` từ 1 đến 52):**
  - Tổng lượng đặt hàng (`SUM(Order_Stock_Kg)`): **121,685.0 kg**
  - Tổng nhu cầu thực tế (`SUM(Actual_Demand_Kg)`): **125,577.6 kg**
  - Tổng sản lượng bán thực tế (`SUM(Sold_Kg)`): **116,866.1 kg**
  - Tổng lượng hàng hủy quá hạn (`SUM(Wastage_Kg)`): **4,818.9 kg**
  - Tổng sản lượng mất bán do hết hàng (`SUM(Lost_Sales_Kg)`): **8,711.5 kg**
  - Tổng lợi nhuận ròng thực tế (`SUM(Net_Daily_Profit)`): **4,878,212,835 VNĐ**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Xử lý Chuỗi Thời gian & Xây dựng các Mô hình Dự báo Baseline (SMA & WMA)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát dữ liệu chuỗi thời gian trong `coopmart_fresh_daily_sales.csv`. Sinh viên thực hiện xử lý dữ liệu và xây dựng các mô hình dự báo đường cơ sở: - Tổng hợp sản lượng tiêu thụ theo chu kỳ tuần (`Weekly_Demand_kg`). - Xây dựng Mô hình Trung bình trượt đơn giản: Tính SMA 3 tuần và SMA 6 tuần. - Xây dựng Mô hình Trung bình trượt có trọng số (WMA 3 tuần) với bộ trọng số ưu tiên: Tuần $t-1$ (0.5), Tuần $t-2$ (0.3), Tuần $t-3$ (0.2). - Phân tích nghiệp vụ: Giải thích tại sao mô hình WMA thích hợp hơn SMA đối với ngành hàng thực phẩm tươi sống biến động nhanh theo mùa vụ.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Predictive Analytics Skill trên Google Antigravity. Ra lệnh cho Agent chạy mã Python trong Sandbox để tính toán các chuỗi giá trị dự báo SMA và WMA. Yêu cầu Agent vẽ biểu đồ so sánh đường sản lượng thực tế với đường dự báo của 2 mô hình.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng số liệu dự báo Baseline SMA vs WMA và biểu đồ trực quan hóa chuỗi thời gian tiêu thụ thực phẩm Co.opmart.**

---

### Nhiệm vụ 2: Đánh giá Sai số Khách quan trên Tập Dữ liệu Kiểm thử (Holdout Evaluation)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thực hiện quy trình kiểm định mô hình dự báo nghiêm ngặt: - Phân chia chuỗi thời gian 52 tuần thành 2 tập độc lập: Tập Huấn luyện (Train Set: 40 tuần đầu) và Tập Kiểm thử (Holdout Test Set: 12 tuần cuối). - Áp dụng mô hình dự báo trên Tập Kiểm thử và tính toán chính xác 3 chỉ số sai số:   (1) $\text{MAE} = \frac{1}{n} \sum |Actual - Forecast|$ (kg)   (2) $\text{RMSE} = \sqrt{\frac{1}{n} \sum (Actual - Forecast)^2}$ (kg)   (3) $\text{MAPE} = \frac{1}{n} \sum \left|\frac{Actual - Forecast}{Actual}\right| \times 100\%$ (%) - So sánh khách quan: Mô hình nào đạt MAPE thấp nhất và đáp ứng tiêu chuẩn của Co.opmart (MAPE $\le 12\%$)? - Lựa chọn mô hình chiến thắng để sử dụng làm động cơ dự báo chính thức.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent tính toán ma trận sai số MAE, RMSE, MAPE cho cả 2 mô hình trong Sandbox. Yêu cầu Agent in ra bảng xếp hạng mô hình và giải thích nguyên nhân tại sao một mô hình vượt trội hơn mô hình kia.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng tổng hợp chỉ số sai số MAE, RMSE, MAPE trên tập Holdout và kết luận lựa chọn mô hình dự báo tối ưu.**

---

### Nhiệm vụ 3: Mô phỏng Kịch bản What-if & Tối ưu Tồn kho An toàn bằng Mô hình Newsvendor
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Kết hợp dữ liệu chi phí từ `coopmart_fresh_inventory.csv` để giải bài toán tối ưu hóa quyết định đặt hàng: - Thu thập thông số: Chi phí tồn ứ thừa hàng ($C_o$ - Chi phí mua vào trừ giá trị thanh lý) và Chi phí thiếu hụt hàng ($C_u$ - Lợi nhuận bị mất khi khách hỏi mua không có). - Tính Tỷ lệ Phục vụ Tối ưu (Critical Fractile): $SL^* = \frac{C_u}{C_u + C_o}$. - Dựa trên phân phối sai số dự báo (độ lệch chuẩn $\sigma$), tính Lượng Hàng Tồn kho An toàn (Safety Stock): $\text{SS} = Z_{SL^*} \times \sigma$. - Thiết lập bảng mô phỏng What-if với 3 kịch bản: Kịch bản Ngày thường (Nhu cầu chuẩn), Kịch bản Khuyến mãi cuối tuần (+20%), Kịch bản Thời tiết xấu (-15%). - Đưa ra lượng đặt hàng tối ưu (Optimal Order Quantity = Forecast + Safety Stock) cho từng nhóm hàng tươi sống.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent lập trình công thức Newsvendor trong Sandbox Python, tính toán chính xác mức Critical Fractile và Lượng đặt hàng khuyến nghị cho Co.opmart. Xuất bản bảng mô phỏng chi phí tổn thất dự kiến giữa cách làm theo trực giác cũ và cách làm dựa trên mô hình định lượng mới.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng tính toán tối ưu hóa tồn kho Newsvendor và Bảng mô phỏng quyết định đặt hàng theo 3 kịch bản What-if.**

---

### Nhiệm vụ 4: Xuất bản Báo cáo Dự báo Nhu cầu & Quyết định Đặt hàng Thực phẩm Tươi sống
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Tổng hợp toàn bộ các kết quả phân tích thành Báo cáo Dự báo Nhu cầu & Hỗ trợ Quyết định (Predictive Analytics & Inventory Decision Brief) gửi Giám đốc Thu mua Co.opmart: - Trình bày lịch đặt hàng chi tiết 4 tuần tới cho 3 nhóm hàng thực phẩm tươi sống trọng điểm. - Chứng minh bằng số liệu: Giải pháp dự báo định lượng giúp Co.opmart giảm 28% lượng hàng hủy cuối ngày trong khi vẫn đảm bảo tỷ lệ sẵn có trên quầy kệ (Service Level) đạt 95%. - Đề xuất quy trình điều chỉnh đơn hàng tự động linh hoạt theo dự báo thời tiết hàng ngày.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent tổng hợp kết quả thành tệp Báo cáo hoàn chỉnh định dạng Markdown (`coopmart_predictive_inventory_report.md`). Báo cáo phải chứa đầy đủ biểu đồ chuỗi thời gian, bảng sai số kiểm thử, khuyến nghị số lượng đặt hàng cụ thể và ước tính giá trị kinh tế mang lại.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Dự báo Nhu cầu & Tối ưu Tồn kho `coopmart_predictive_inventory_report.md` đạt chuẩn chuyên gia phân tích.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S11_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S11_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 11: Xây dựng Predictive Analytics Agent Dự báo Nhu cầu Thực phẩm Tươi sống và Tối ưu Tồn kho tại Co.opmart
**Doanh nghiệp ứng dụng:** Hệ thống Siêu thị Co.opmart (Liên hiệp Hợp tác xã Thương mại TP.HCM - Saigon Co.op)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Co.opmart]
- **Tập dữ liệu đầu vào sử dụng:** `coopmart_fresh_daily_sales.csv`, `coopmart_fresh_inventory.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Xử lý Chuỗi Thời gian & Xây dựng các Mô hình Dự báo Baseline (SMA & WMA) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng số liệu dự báo Baseline SMA vs WMA và biểu đồ trực quan hóa chuỗi thời gian tiêu thụ thực phẩm Co.opmart. |
| **Task 2** | Đánh giá Sai số Khách quan trên Tập Dữ liệu Kiểm thử (Holdout Evaluation) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng tổng hợp chỉ số sai số MAE, RMSE, MAPE trên tập Holdout và kết luận lựa chọn mô hình dự báo tối ưu. |
| **Task 3** | Mô phỏng Kịch bản What-if & Tối ưu Tồn kho An toàn bằng Mô hình Newsvendor | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng tính toán tối ưu hóa tồn kho Newsvendor và Bảng mô phỏng quyết định đặt hàng theo 3 kịch bản What-if. |
| **Task 4** | Xuất bản Báo cáo Dự báo Nhu cầu & Quyết định Đặt hàng Thực phẩm Tươi sống | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Dự báo Nhu cầu & Tối ưu Tồn kho `coopmart_predictive_inventory_report.md` đạt chuẩn chuyên gia phân tích. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Xử lý Chuỗi Thời gian & Xây dựng các Mô hình Dự báo Baseline (SMA & WMA)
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
   - Tác động đến hoạt động vận hành / doanh thu của Co.opmart: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng số liệu dự báo Baseline SMA vs WMA và biểu đồ trực quan hóa chuỗi thời gian tiêu thụ thực phẩm Co.opmart.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Đánh giá Sai số Khách quan trên Tập Dữ liệu Kiểm thử (Holdout Evaluation)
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
   - Tác động đến hoạt động vận hành / doanh thu của Co.opmart: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng tổng hợp chỉ số sai số MAE, RMSE, MAPE trên tập Holdout và kết luận lựa chọn mô hình dự báo tối ưu.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Mô phỏng Kịch bản What-if & Tối ưu Tồn kho An toàn bằng Mô hình Newsvendor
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
   - Tác động đến hoạt động vận hành / doanh thu của Co.opmart: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng tính toán tối ưu hóa tồn kho Newsvendor và Bảng mô phỏng quyết định đặt hàng theo 3 kịch bản What-if.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Xuất bản Báo cáo Dự báo Nhu cầu & Quyết định Đặt hàng Thực phẩm Tươi sống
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
   - Tác động đến hoạt động vận hành / doanh thu của Co.opmart: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Dự báo Nhu cầu & Tối ưu Tồn kho `coopmart_predictive_inventory_report.md` đạt chuẩn chuyên gia phân tích.**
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
   - Tên tệp nộp: `DA301_S11_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Co.opmart, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

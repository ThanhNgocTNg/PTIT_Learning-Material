# DA301_S10: Bài tập thực hành trên lớp - Thiết kế Quy trình Phân tích Dự báo và Khung Ra Quyết định Tối ưu Tồn kho tại WinCommerce

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 10 - Tư duy xây dựng Predictive & Decision Support Agent
- **Thời lượng:** 45 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (WinCommerce)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
WinCommerce quản lý mạng lưới hơn 3.500 siêu thị WinMart và cửa hàng tiện ích WinMart+ trên toàn quốc. Chuẩn bị cho đợt cao điểm mua sắm Tết Nguyên Đán, bộ phận Quản trị Chuỗi cung ứng cần dự báo chính xác nhu cầu tiêu thụ hàng hóa thiết yếu. Dự báo quá cao dẫn đến ứ đọng vốn và chi phí lưu kho tăng vọt; dự báo quá thấp dẫn đến cháy hàng tại quầy kệ, mất doanh thu và làm giảm trải nghiệm mua sắm của khách. Chuyên viên DA cần thiết kế quy trình phân tích dự báo (Predictive Analytics Workflow), lựa chọn phương pháp dự báo phù hợp và thiết lập khung mô phỏng kịch bản What-if.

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
- **Thư mục Dataset Google Drive (Session 10):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1aS3LIiNnk6pIiuXLvnAUuJdAcuq6amg4)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`wincommerce_pos_daily_demand.csv`** *(365 dòng, 11 cột)*: Chuỗi thời gian nhu cầu tiêu thụ hàng ngày xuyên suốt 365 ngày tại WinCommerce (gồm `daily_units_sold`, `inventory_units`, `unit_price_vnd`, `promotion_active`, `is_weekend`, cao điểm giáp Tết `is_tet_peak` và 5 ngày khuyết thiếu cần nội suy) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1sFPwdjxRWUWGjCoHBJuEVZSosEztC-ZsehKlv84uBlY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1vF2oOuxQJPUpQmPuWUsU5B73sJt3GL-s/view)
  - **`wincommerce_seasonal_sales_series.csv`** *(416 dòng, 11 cột)*: Chuỗi doanh số 52 tuần × 4 ngành hàng × 2 cụm cửa hàng gồm `week_id`, `actual_sales_volume`, `is_holiday_week`, `promotional_discount_pct` và `seasonal_index` — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1qi7HpO7w80dRR4twsGpJZB7NbmruR_O9XbQYeuvT0Vw/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1s_HkD4dqLay1U4qQnOwfHKXANyzismX2/view)
- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**
  - **`wincommerce_store_cluster.csv`** *(40 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Vb7-8mWWVw-tw8ZtbOs4bR_vdvgGIJ5Yw7daMk37yeU/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1O8hfzZN-FYZUcHylIl66i8Y0ClVCew4j/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1C4CQ0UvpCPx8VUlOU4-6zBv2laiHDvic/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S10_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/194XAVsCpioh62rBGQhkOv67WLXrf-KP_/view)

#### Bảng 4.1: Trích xuất mẫu `wincommerce_pos_daily_demand.csv` (5/365 dòng đầu)
| date | store_id | store_cluster | daily_units_sold | unit_price_vnd | daily_revenue_vnd | inventory_units | promotion_active |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2024-01-01 | WMT_HN_01 | Urban_Supermarket | 403 | 42,000 | 16,926,000 | 481 | 0 |
| 2024-01-02 | WMP_HCM_02 | Residential_MiniMart | 272 | 42,000 | 11,424,000 | 385 | 0 |
| 2024-01-03 | WMT_DN_03 | Suburban_Store | 240 | 42,000 | 10,080,000 | 315 | 0 |
| 2024-01-04 | WMT_HN_01 | Urban_Supermarket | 395 | 42,000 | 16,590,000 | 474 | 0 |
| 2024-01-05 | WMP_HCM_02 | Residential_MiniMart | 293 | 42,000 | 12,306,000 | 453 | 0 |

#### Bảng 4.2: Trích xuất mẫu `wincommerce_seasonal_sales_series.csv` (5/416 dòng đầu)
| week_id | week_seq | start_date | category_name | store_cluster | actual_sales_volume | price_index | is_holiday_week |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| W2024_01 | 1 | 2023-10-01 | Thuc pham tuoi song | Urban_High_Density | 5,350 | 99.3 | 0 |
| W2024_01 | 1 | 2023-10-01 | Thuc pham tuoi song | Suburban_Residential | 3,885 | 99.6 | 0 |
| W2024_01 | 1 | 2023-10-01 | Thuc pham che bien | Urban_High_Density | 4,556 | 100 | 0 |
| W2024_01 | 1 | 2023-10-01 | Thuc pham che bien | Suburban_Residential | 3,468 | 101.5 | 0 |
| W2024_01 | 1 | 2023-10-01 | Hoa my pham & Cham soc nha | Urban_High_Density | 2,583 | 100.3 | 0 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `wincommerce_seasonal_sales_series.csv` (416 dòng / 52 tuần):**
  - Tổng sản lượng tiêu thụ toàn chuỗi (`SUM(actual_sales_volume)`): **1,524,294 đơn vị**
  - Sản lượng trung bình tuần lễ/Tết (`is_holiday_week == 1`): **3,781.8 đơn vị/dòng** vs tuần thường (`is_holiday_week == 0`): **3,645.9 đơn vị/dòng**
- **Tệp `wincommerce_pos_daily_demand.csv` (365 ngày):**
  - Số dòng hợp lệ: **360 ngày** *(5 ngày khuyết `daily_units_sold` cần nội suy làm sạch)*
  - Tổng sản lượng bán của 360 ngày hợp lệ: **126,800 đơn vị**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Thiết kế Quy trình Dự báo Phân tích (Predictive Analytics Framework)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Xây dựng quy trình 5 bước dự báo nhu cầu hàng hóa bán lẻ: Bước 1 - Khảo sát chuỗi thời gian: Kiểm tra tính liên tục của dữ liệu và bù đắp các ngày khuyết thiếu; Bước 2 - Phân tích cấu phần chuỗi thời gian: Tách rời thành Xu hướng dài hạn (Trend), Chu kỳ mùa vụ (Seasonality) và Biến động ngẫu nhiên (Noise); Bước 3 - Lựa chọn mô hình Baseline: Áp dụng Moving Average, Exponential Smoothing hoặc Hồi quy; Bước 4 - Đo lường sai số: Tính toán MAE, RMSE, MAPE trên tập kiểm thử; Bước 5 - Chuyển đổi dự báo thành Quyết định Đặt hàng (Purchase Order Decisions).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent vẽ sơ đồ quy trình dự báo bằng cú pháp Mermaid và lập bảng mô tả chi tiết đầu vào/đầu ra của từng bước.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Sơ đồ Quy trình Dự báo Nhu cầu Bán lẻ WinCommerce kèm bảng đặc tả kỹ thuật.**

---

### Nhiệm vụ 2: Xác định Chỉ số Mùa vụ & Mô hình Dự báo Baseline
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết lập phương pháp luận tính toán Chỉ số Mùa vụ (Seasonal Index): - So sánh doanh số các ngày cuối tuần (Thứ 7, Chủ Nhật) với ngày thường trong tuần. - Đo lường hệ số tăng trưởng doanh số của các tuần giáp Tết so với các tuần tiêu chuẩn trong năm. - Thiết lập công thức dự báo trung bình trượt có trọng số (WMA) ưu tiên các dữ liệu gần nhất.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Agent thực thi tính toán hệ số mùa vụ trên dữ liệu mẫu và đưa ra công thức dự báo tối ưu.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng hệ số mùa vụ theo tuần và công thức mô hình dự báo Baseline áp dụng tại WinCommerce.**

---

### Nhiệm vụ 3: Thiết lập Chuẩn Mực Đo lường Sai số Dự báo (Error Metrics Standards)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết lập bộ tiêu chí đánh giá độ chính xác của mô hình dự báo: - MAE (Mean Absolute Error): Đo lường độ lệch tuyệt đối bình quân bằng đơn vị sản phẩm. - RMSE (Root Mean Squared Error): Đo lường độ nhạy với các sai số lớn (phạt nặng các lần dự báo chệch xa). - MAPE (Mean Absolute Percentage Error): Đo lường sai số tương đối %, giúp ban điều hành so sánh được giữa các ngành hàng khác nhau. Quy định ngưỡng chấp nhận được của WinCommerce: Ngành hàng tiêu dùng thiết yếu bắt buộc có $\text{MAPE} \le 10\%$.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent viết hàm tính toán 3 chỉ số sai số trên trong Sandbox và lập bảng so sánh ưu nhược điểm của từng chỉ số.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Khung chuẩn mực đo lường sai số dự báo nhu cầu tại WinCommerce.**

---

### Nhiệm vụ 4: Thiết kế Khung Mô phỏng Kịch bản Ra Quyết định What-if
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế khung hỗ trợ ra quyết định kinh doanh dựa trên 3 kịch bản: - Kịch bản Cơ sở (Base Case): Nhu cầu tăng trưởng tự nhiên 8%. - Kịch bản Tích cực (Bull Case): Nhu cầu tăng đột biến 20% khi sức mua phục hồi mạnh. - Kịch bản Thận trọng (Bear Case): Nhu cầu chỉ tăng 2% do thắt chặt chi tiêu. Tính toán mức tồn kho an toàn (Safety Stock) tương ứng cho từng kịch bản.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent xuất bản tệp Tài liệu Thiết kế Khung Dự báo & Hỗ trợ Quyết định (`wincommerce_predictive_framework.md`).

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Tài liệu Thiết kế Khung Dự báo `wincommerce_predictive_framework.md` hoàn chỉnh.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S10_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S10_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 10: Thiết kế Quy trình Phân tích Dự báo và Khung Ra Quyết định Tối ưu Tồn kho tại WinCommerce
**Doanh nghiệp ứng dụng:** Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (WinCommerce)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại WinCommerce]
- **Tập dữ liệu đầu vào sử dụng:** `wincommerce_pos_daily_demand.csv`, `wincommerce_seasonal_sales_series.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Thiết kế Quy trình Dự báo Phân tích (Predictive Analytics Framework) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Sơ đồ Quy trình Dự báo Nhu cầu Bán lẻ WinCommerce kèm bảng đặc tả kỹ thuật. |
| **Task 2** | Xác định Chỉ số Mùa vụ & Mô hình Dự báo Baseline | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng hệ số mùa vụ theo tuần và công thức mô hình dự báo Baseline áp dụng tại WinCommerce. |
| **Task 3** | Thiết lập Chuẩn Mực Đo lường Sai số Dự báo (Error Metrics Standards) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Khung chuẩn mực đo lường sai số dự báo nhu cầu tại WinCommerce. |
| **Task 4** | Thiết kế Khung Mô phỏng Kịch bản Ra Quyết định What-if | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Tài liệu Thiết kế Khung Dự báo `wincommerce_predictive_framework.md` hoàn chỉnh. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Thiết kế Quy trình Dự báo Phân tích (Predictive Analytics Framework)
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
   - Tác động đến hoạt động vận hành / doanh thu của WinCommerce: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Sơ đồ Quy trình Dự báo Nhu cầu Bán lẻ WinCommerce kèm bảng đặc tả kỹ thuật.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Xác định Chỉ số Mùa vụ & Mô hình Dự báo Baseline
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
   - Tác động đến hoạt động vận hành / doanh thu của WinCommerce: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng hệ số mùa vụ theo tuần và công thức mô hình dự báo Baseline áp dụng tại WinCommerce.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Thiết lập Chuẩn Mực Đo lường Sai số Dự báo (Error Metrics Standards)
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
   - Tác động đến hoạt động vận hành / doanh thu của WinCommerce: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Khung chuẩn mực đo lường sai số dự báo nhu cầu tại WinCommerce.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Thiết kế Khung Mô phỏng Kịch bản Ra Quyết định What-if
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
   - Tác động đến hoạt động vận hành / doanh thu của WinCommerce: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Tài liệu Thiết kế Khung Dự báo `wincommerce_predictive_framework.md` hoàn chỉnh.**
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
   - Tên tệp nộp: `DA301_S10_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của WinCommerce, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

# DA301_S08: Bài tập thực hành trên lớp - Kiểm tra Thực hành Giữa môn – Xây dựng Advanced Data Analytics Agent tại FPT Long Châu

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 08 - Kiểm tra giữa môn – Advanced Data Agent
- **Thời lượng:** 180 phút thực hành thi phòng máy
- **Doanh nghiệp ứng dụng:** Chuỗi Nhà thuốc FPT Long Châu (FPT Long Châu)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Chuỗi Nhà thuốc FPT Long Châu thuộc FPT Retail là mạng lưới bán lẻ dược phẩm lớn nhất Việt Nam với hơn 1.600 nhà thuốc trên toàn quốc. Bài kiểm tra thực hành giữa môn đánh giá toàn diện năng lực của sinh viên trong vai trò Chuyên viên Phân tích Dữ liệu Dược phẩm (Healthcare Data Analyst): Tiếp nhận bộ dữ liệu giao dịch bán lẻ thuốc và thực phẩm chức năng chưa qua xử lý, cấu hình AI Agent thực hiện chuỗi tác vụ liên hoàn gồm Kiểm định & Làm sạch chất lượng dữ liệu, Khám phá phân phối thống kê EDA, Phân rã chỉ số KPI hiệu suất bán hàng theo dược sĩ và chẩn đoán biến động doanh thu chi nhánh.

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
- **Thư mục Dataset Google Drive (Session 08):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1EjAEwLsu1KFEo-3yky0Nhn1HVfpTZJNY)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`longchau_prescriptions_sales.csv`** *(420 dòng, 18 cột)*: Giao dịch nhà thuốc Long Châu theo khung giờ (`Shift_Time`), đơn kê đơn/không kê đơn, đơn giá, số lượng, doanh thu, tuổi khách hàng, dược sĩ phụ trách và các bẫy chất lượng dữ liệu cần kiểm định — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1t9lXZDohRR8Kl_OwbtYNGBxguSxgUO904RH2nDNTIpg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/15I2jUWqDEyJiKI6y8coLL2sY2MHakhAi/view)
  - **`longchau_pharmacy_master.csv`** *(35 dòng, 11 cột)*: Danh mục chuẩn nhà thuốc FPT Long Châu gồm mã cửa hàng, tỉnh thành, phân hạng (`Tier`), thâm niên hoạt động (`Operating_Months`) và chỉ tiêu doanh thu tháng (`Monthly_Target_VND`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1JOgoVCOYQvorz3gF4EQxmEA2IXgjeawBLBCopy0Ytio/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1R46O6EAUm4XIc8gJFi-ZD82inHvVO54U/view)
- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**
  - **`fpt_retail_midterm_raw_orders.csv`** *(65 dòng, 9 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1sYTzAHav4hhTez4aqksQnBc1zVCSSuaiwNrwEn-Wiw4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1COKHezwiKgOUjBCahQ12Eb6ngpn7hgts/view)
  - **`fpt_retail_store_inventory.csv`** *(70 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1nCGgXWSsXqVd4OEQmSo0_auMZs1xPNDDC2KwIphdkXQ/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1KHuPe6zjcj0hP-iPqAhMtmAW0MnKV4x4/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1MDKjTZpz-a2E_XhBHrKT-mIpx2rmURZG/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S08_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/162pXs4_kCJ_1TY28OFVNJDRvvBnSbpUW/view)

#### Bảng 4.1: Trích xuất mẫu `longchau_prescriptions_sales.csv` (5/420 dòng đầu)
| Prescription_ID | Store_ID | Order_Date | Shift_Time | Province | Medicine_Category | Is_Prescription_Required | Doctor_Prescription_No |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| LC_RX_10001 | LC_STR_032 | 2024-10-14 | Ca sang (07h-11h) | Thua Thien Hue | Thiet bi y te gia dinh | 0 | NON_RX |
| LC_RX_10002 | LC_STR_033 | 2024-10-30 | Ca sang (07h-11h) | Ha Noi | Duoc my pham cham soc da | 0 | NON_RX |
| LC_RX_10003 | LC_STR_009 | 2024-10-21 | Ca sang (07h-11h) | Ha Noi | Thiet bi y te gia dinh | 0 | NON_RX |
| LC_RX_10004 | LC_STR_013 | 2024-10-19 | Ca toi (18h-22h) | Can Tho | Thiet bi y te gia dinh | 0 | NON_RX |
| LC_RX_10005 | LC_STR_027 | 2024-10-02 | Ca toi (18h-22h) | Da Nang | Thuc pham chuc nang & Vitamin | 0 | NON_RX |

#### Bảng 4.2: Trích xuất mẫu `longchau_pharmacy_master.csv` (5/35 dòng đầu)
| Store_ID | Store_Name | Store_Address | Province | Pharmacy_Tier | Pharmacist_In_Charge | GPP_Certificate_No | Open_Year |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| LC_STR_001 | Nha thuoc FPT Long Chau Ha Noi 1 | So 12 Duong Tran Phu, Ha Noi | Ha Noi | Tier_1_Hospital_Gate | Duoc si CK1 B | GPP_2024_101 | 2,020 |
| LC_STR_002 | Nha thuoc FPT Long Chau TP Ho Chi Minh 2 | So 24 Duong Tran Phu, TP Ho Chi Minh | TP Ho Chi Minh | Tier_1_Hospital_Gate | Duoc si CK1 C | GPP_2024_102 | 2,021 |
| LC_STR_003 | Nha thuoc FPT Long Chau Da Nang 3 | So 36 Duong Tran Phu, Da Nang | Da Nang | Tier_1_Hospital_Gate | Duoc si CK1 D | GPP_2024_103 | 2,022 |
| LC_STR_004 | Nha thuoc FPT Long Chau Hai Phong 4 | So 48 Duong Tran Phu, Hai Phong | Hai Phong | Tier_1_Hospital_Gate | Duoc si CK1 E | GPP_2024_104 | 2,023 |
| LC_STR_005 | Nha thuoc FPT Long Chau Can Tho 5 | So 60 Duong Tran Phu, Can Tho | Can Tho | Tier_1_Hospital_Gate | Duoc si CK1 F | GPP_2024_105 | 2,019 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `longchau_prescriptions_sales.csv` (420 bản ghi thô):**
  - Tổng số bản ghi đầu vào: **420 dòng**
  - Tổng số bản ghi vi phạm quy tắc chất lượng cần đưa vào vùng cách ly (`longchau_quarantine.csv`): **25 dòng** *(gồm 6 dòng trùng `Prescription_ID`, 8 dòng khuyết `Customer_Age`/`Pharmacist_ID`, 6 dòng `Quantity <= 0`, và các đơn thuốc kê đơn thiếu `Doctor_Prescription_No`)*
  - Tổng số bản ghi sạch hợp lệ (`longchau_clean_sales.csv`): **395 dòng**
  - Tổng doanh thu thực thu trên tập sạch (`SUM(Total_Amount)` của tập sạch): **206,148,000 VNĐ**
  - Giá trị đơn thuốc trung bình tập sạch (`MEAN(Total_Amount)`): **521,894 VNĐ**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Phần 1: Kiểm định Chất lượng Dữ liệu & Xử lý Chuẩn hóa Đơn thuốc (Data Preparation)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát tệp `longchau_prescriptions_sales.csv`: - Phát hiện các bản ghi trùng lặp mã đơn và thiếu thông tin độ tuổi khách hàng hoặc mã dược sĩ. - Nhận diện các đơn thuốc có số lượng bán âm (đơn đổi trả) hoặc đơn giá sai lệch so với giá trần quy định. - Chuẩn hóa danh mục ngành hàng về 4 nhóm chuẩn: `'Thuốc kê đơn'`, `'Thuốc không kê đơn'`, `'Thực phẩm chức năng'`, `'Dược mỹ phẩm'`. - Tách các giao dịch nghi vấn vào bảng `longchau_quarantine.csv` và xuất bản tệp dữ liệu sạch `longchau_clean_sales.csv`.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Agent thực thi quy trình làm sạch và cách ly bản ghi lỗi trong Sandbox. Yêu cầu Agent đối soát số lượng dòng trước và sau khi làm sạch, tính tỷ lệ dữ liệu hợp lệ đạt chuẩn.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp dữ liệu sạch `longchau_clean_sales.csv` và Bảng thống kê kết quả làm sạch dữ liệu.**

---

### Nhiệm vụ 2: Phần 2: Thống kê Mô tả EDA & Khám phá Cơ cấu Doanh thu Dược phẩm (EDA)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Phân tích thống kê trên tệp dữ liệu sạch: - Tính Mean, Median, Std Dev, Min, Max và các phân vị P25, P50, P75 của giá trị đơn thuốc (AOV). - So sánh AOV giữa nhóm khách hàng mua thuốc kê đơn (có tư vấn dược sĩ) và nhóm mua thuốc không kê đơn. - Phân tích phân phối doanh thu theo khung giờ hoạt động của nhà thuốc (Ca sáng 7h-11h, Ca chiều 14h-17h, Ca tối 18h-22h)   để nhận diện khung giờ khách hàng có nhu cầu tư vấn y tế cao nhất.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent tính toán các chỉ số thống kê trong Sandbox và vẽ biểu đồ phân phối doanh thu theo ngành hàng.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng chỉ số thống kê mô tả EDA và biểu đồ cơ cấu doanh thu chuỗi nhà thuốc Long Châu.**

---

### Nhiệm vụ 3: Phần 3: Phân tích Chỉ số KPI & Đo lường Hiệu suất Dược sĩ (KPI & Performance Analysis)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Tính toán hệ thống chỉ số đo lường hiệu suất kinh doanh: - Doanh thu trung bình trên mỗi Dược sĩ (Revenue per Pharmacist): Xếp hạng top 3 dược sĩ có doanh thu cao nhất và tỷ lệ tư vấn thành công sản phẩm chăm sóc sức khỏe. - Tỷ lệ hoàn thành kế hoạch doanh thu (% Target Achieved) của từng nhà thuốc: Phân nhóm các nhà thuốc đạt chuẩn (> 100%), tiệm cận (90-100%) và báo động (< 90%). - Bóc tách mức độ chênh lệch giữa các nhà thuốc mở mới (thâm niên < 6 tháng) và nhà thuốc lâu năm.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent lập bảng xếp hạng chi nhánh và nhân sự, tính toán chính xác mức chênh lệch doanh thu so với chỉ tiêu kế hoạch.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng phân tích hiệu suất nhân viên dược sĩ và tỷ lệ hoàn thành kế hoạch của các nhà thuốc.**

---

### Nhiệm vụ 4: Phần 4: Đúc kết Insight Quản trị & Hoàn thiện Báo cáo Thi Giữa môn
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Viết Báo cáo Tổng hợp Thi Giữa môn hoàn chỉnh gửi Hội đồng Khảo thí: - Tóm lược 3 phát hiện kinh doanh cốt lõi (Key Findings) dựa trên số liệu thực chứng của 3 phần thi trên. - Đề xuất 2 giải pháp quản trị tồn kho và tối ưu lịch trực dược sĩ cho chuỗi nhà thuốc FPT Long Châu. - Trình bày báo cáo mạch lạc, bảng biểu chuẩn mực, đối soát số liệu chính xác 100% không có sai sót logic.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp Báo cáo Thi Giữa môn hoàn chỉnh định dạng Markdown (`longchau_midterm_exam_report.md`).

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Thi Giữa môn Hoàn chỉnh `longchau_midterm_exam_report.md` đạt điểm xuất sắc.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S08_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S08_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 08: Kiểm tra Thực hành Giữa môn – Xây dựng Advanced Data Analytics Agent tại FPT Long Châu
**Doanh nghiệp ứng dụng:** Chuỗi Nhà thuốc FPT Long Châu (FPT Long Châu)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại FPT Long Châu]
- **Tập dữ liệu đầu vào sử dụng:** `longchau_prescriptions_sales.csv`, `longchau_pharmacy_master.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Phần 1: Kiểm định Chất lượng Dữ liệu & Xử lý Chuẩn hóa Đơn thuốc (Data Preparation) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp dữ liệu sạch `longchau_clean_sales.csv` và Bảng thống kê kết quả làm sạch dữ liệu. |
| **Task 2** | Phần 2: Thống kê Mô tả EDA & Khám phá Cơ cấu Doanh thu Dược phẩm (EDA) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng chỉ số thống kê mô tả EDA và biểu đồ cơ cấu doanh thu chuỗi nhà thuốc Long Châu. |
| **Task 3** | Phần 3: Phân tích Chỉ số KPI & Đo lường Hiệu suất Dược sĩ (KPI & Performance Analysis) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng phân tích hiệu suất nhân viên dược sĩ và tỷ lệ hoàn thành kế hoạch của các nhà thuốc. |
| **Task 4** | Phần 4: Đúc kết Insight Quản trị & Hoàn thiện Báo cáo Thi Giữa môn | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Thi Giữa môn Hoàn chỉnh `longchau_midterm_exam_report.md` đạt điểm xuất sắc. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Phần 1: Kiểm định Chất lượng Dữ liệu & Xử lý Chuẩn hóa Đơn thuốc (Data Preparation)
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
   - Tác động đến hoạt động vận hành / doanh thu của FPT Long Châu: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp dữ liệu sạch `longchau_clean_sales.csv` và Bảng thống kê kết quả làm sạch dữ liệu.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Phần 2: Thống kê Mô tả EDA & Khám phá Cơ cấu Doanh thu Dược phẩm (EDA)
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
   - Tác động đến hoạt động vận hành / doanh thu của FPT Long Châu: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng chỉ số thống kê mô tả EDA và biểu đồ cơ cấu doanh thu chuỗi nhà thuốc Long Châu.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Phần 3: Phân tích Chỉ số KPI & Đo lường Hiệu suất Dược sĩ (KPI & Performance Analysis)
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
   - Tác động đến hoạt động vận hành / doanh thu của FPT Long Châu: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng phân tích hiệu suất nhân viên dược sĩ và tỷ lệ hoàn thành kế hoạch của các nhà thuốc.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Phần 4: Đúc kết Insight Quản trị & Hoàn thiện Báo cáo Thi Giữa môn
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
   - Tác động đến hoạt động vận hành / doanh thu của FPT Long Châu: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Thi Giữa môn Hoàn chỉnh `longchau_midterm_exam_report.md` đạt điểm xuất sắc.**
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
   - Tên tệp nộp: `DA301_S08_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của FPT Long Châu, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

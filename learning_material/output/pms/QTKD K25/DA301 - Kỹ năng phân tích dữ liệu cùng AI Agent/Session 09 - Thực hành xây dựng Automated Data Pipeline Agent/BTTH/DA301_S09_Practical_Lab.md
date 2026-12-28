# DA301_S09: Bài tập thực hành trên lớp - Xây dựng Automated Data Pipeline Agent Tự động Tích hợp và Xử lý Vận đơn Logistics tại J&T Express

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 09 - Thực hành xây dựng Automated Data Pipeline Agent
- **Thời lượng:** 180 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Công ty TNHH Một thành viên Chuyển phát nhanh Thuận Phong (J&T Express Việt Nam)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
J&T Express Việt Nam là đơn vị chuyển phát nhanh công nghệ hàng đầu phủ sóng 100% mạng lưới 63 tỉnh thành, tiếp nhận trung bình hơn 2 triệu bưu kiện mỗi ngày từ các đối tác thương mại điện tử lớn (TikTok Shop, Shopee, Lazada). Hoạt động phân tích vận hành phụ thuộc vào 3 nguồn dữ liệu phát sinh hàng ngày: (1) Tệp dữ liệu vận đơn bưu phẩm (`jtexpress_waybills_day1.csv`) ghi nhận mã vận đơn, khối lượng bưu gửi, loại dịch vụ và tiền thu hộ COD; (2) Tệp dữ liệu mạng lưới bưu cục trung chuyển (`jtexpress_hubs_master.csv`) ghi nhận vị trí địa lý, công suất xử lý bưu cục gốc và bưu cục đích; (3) Tệp biểu cước vận chuyển chuẩn (`jtexpress_tariffs.csv`) quy định đơn giá cước phí theo nấc trọng lượng và khoảng cách vùng miền. Hiện nay việc tổng hợp các tệp này diễn ra thủ công bằng cách xuất Excel rồi dùng hàm VLOOKUP, dẫn đến lỗi treo máy tính, nhầm lẫn cước phí và phát sinh rủi ro nhân đôi doanh số khi nạp lại dữ liệu cũ. Trong buổi thực hành này, sinh viên đóng vai trò Kỹ sư Phân tích Dữ liệu Logistics (Logistics Data Analyst), trực tiếp cấu hình AI Agent xây dựng pipeline tự động hóa: Hợp nhất bảng dữ liệu tránh bẫy Fan-out Trap, thiết lập cơ chế chạy lại an toàn (Idempotency), và cấu hình Circuit Breaker ngắt luồng khi tỷ lệ lỗi vượt ngưỡng.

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
- **Thư mục Dataset Google Drive (Session 09):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/129zH3RjEmVG9pcsls7yCHNO8TBFUqYQw)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`jtexpress_waybills_day1.csv`** *(450 dòng, 17 cột)*: Dữ liệu vận đơn giao nhận ngày gồm `Waybill_Number`, `Origin_Hub`, `Destination_Hub`, `Service_Type`, `Weight_Kg`, `COD_Amount`, `Shipping_Fee`, `Transit_Time_Hours`, `SLA_Hours` và các bản ghi lỗi trọng lượng/khóa ngoại để kiểm thử Circuit Breaker (`> 4%`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1rVN-C1BiCz45yzCd4G9lIB8IpD3fR8dkGb6tH_VRYeE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1CtSYM45Sy9Xv0TpUK3C6X0zb6cMp_UZm/view)
  - **`jtexpress_hubs_master.csv`** *(20 dòng, 6 cột)*: Danh mục kho trung chuyển & bưu cục J&T Express gồm `Hub_ID`, `Hub_Name`, `Province`, `Region`, `Hub_Type` và công suất thiết kế (`Capacity_Parcels_Day`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/18oPUNZeOulhHvJ5O4vzDronWe0mTdAJwoNCg_H51UsM/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1GTKQK-0J2juNzKb-f7Y0cbgK8e7iVqmG/view)
  - **`jtexpress_tariffs.csv`** *(15 dòng, 10 cột)*: Bảng biểu cước chuẩn quy định `Zone_Type`, `Base_Weight_Kg`, `Base_Price`, `Next_500g_Price` và cam kết `SLA_Hours` — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1-iXLXwJrnalXO0gpR89YO59XpGG6CcVJW9A2esxEHSg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1_52uzDq2X0TGa800tRyRnZGlOCU8iACg/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1wGdlYy93K-O3cvhtxFgLfXLrlYtuMMy6/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S09_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/1USNbUEG-bQEGml4WgT0cTz8ZElW3tWhH/view)

#### Bảng 4.1: Trích xuất mẫu `jtexpress_waybills_day1.csv` (5/450 dòng đầu)
| Waybill_Number | Origin_Hub | Destination_Hub | Service_Type | Weight_Kg | COD_Amount | COD_Amount_VND | Shipping_Fee |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| JT_WB_30001 | HUB_HCM_02 | HUB_HP_01 | TF_TIET_KIEM | 0 | 150,000 | 150,000 | 38,000 |
| JT_WB_30002 | HUB_CT_01 | HUB_SUB_15 | TF_SPECIAL_13 | -1.2 | 650,000 | 650,000 | 93,000 |
| JT_WB_30003 | HUB_SUB_14 | HUB_DL_01 | TF_SPECIAL_13 | 0 | 150,000 | 150,000 | 38,000 |
| JT_WB_30004 | HUB_SUB_12 | HUB_SUB_13 | TF_SPECIAL_09 | 0 | 650,000 | 650,000 | 93,000 |
| JT_WB_30005 | HUB_HCM_02 | HUB_HN_01 | TF_SPECIAL_10 | -1.2 | 0 | 0 | 58,000 |

#### Bảng 4.2: Trích xuất mẫu `jtexpress_hubs_master.csv` (5/20 dòng đầu)
| Hub_ID | Hub_Name | Province | Region | Capacity_Parcels_Day | Hub_Type |
| :--- | :--- | :--- | :--- | :--- | :--- |
| HUB_HN_01 | Mega Hub Ha Noi Me Linh | Ha Noi | Mien Bac | 250,000 | Mega_Sorting_Center |
| HUB_HN_02 | Transit Hub Ha Noi Gia Lam | Ha Noi | Mien Bac | 120,000 | Mega_Sorting_Center |
| HUB_HP_01 | Hub Hai Phong An Duong | Hai Phong | Mien Bac | 80,000 | Mega_Sorting_Center |
| HUB_DN_01 | Mega Hub Da Nang Hoa Cam | Da Nang | Mien Trung | 160,000 | Mega_Sorting_Center |
| HUB_HUE_01 | Hub Thua Thien Hue Huong Thuy | Thua Thien Hue | Mien Trung | 60,000 | Mega_Sorting_Center |

#### Bảng 4.3: Trích xuất mẫu `jtexpress_tariffs.csv` (5/15 dòng đầu)
| Service_Code | Service_Name | Min_Weight_Kg | Base_Weight_Kg | Base_Price_VND | Next_500g_Price_VND | Base_Price | Next_500g_Price |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TF_NOI_TINH | Noi Tinh Tieu Chuan | 0 | 2 | 16,500 | 3,000 | 16,500 | 3,000 |
| TF_NOI_VUNG | Lien Tinh Noi Vung | 0 | 2 | 26,000 | 4,500 | 26,000 | 4,500 |
| TF_LIEN_VUNG | Lien Vung Chuyen Phat Nhanh | 0 | 2 | 34,000 | 7,000 | 34,000 | 7,000 |
| TF_HOA_TOC | Hoa Toc Duong Hang Khong | 0 | 1 | 45,000 | 12,000 | 45,000 | 12,000 |
| TF_TIET_KIEM | Duong Bo Tiet Kiem | 0 | 5 | 38,000 | 3,500 | 38,000 | 3,500 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `jtexpress_waybills_day1.csv` (450 vận đơn):**
  - Tổng số vận đơn đầu vào: **450 dòng**
  - Số vận đơn vi phạm nghiêm trọng (`Weight_Kg <= 0` hoặc `Destination_Hub` không tồn tại trong `jtexpress_hubs_master.csv`): **24 / 450 đơn (5.33% > ngưỡng 4.0% → Kích hoạt Circuit Breaker)**
  - Tổng cước phí báo giá trên tập hợp lệ (`426` đơn hợp lệ khóa & trọng lượng): **25,991,500 VNĐ**
  - Tỷ lệ đạt chuẩn thời gian cam kết (`SLA_Compliance == 'ON_TIME'`): **67.33%**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Ánh xạ Khóa Ngoại & Ghép nối Bảng Dữ liệu Đa nguồn Phòng chống Fan-out Trap
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát cấu trúc của cả 3 tệp dữ liệu: `jtexpress_waybills_day1.csv`, `jtexpress_hubs_master.csv`, và `jtexpress_tariffs.csv`. Sinh viên tiến hành ghép nối dữ liệu theo chuẩn quan hệ: - Ghép bảng vận đơn với bảng kho trung chuyển theo `Origin_Hub` để lấy tên tỉnh gửi, và theo `Destination_Hub` để lấy tên tỉnh nhận. - Ghép với bảng biểu cước để đối soát cước phí thực tế so với cước phí chuẩn quy định. - Thực hiện kiểm soát Grain nghiêm ngặt: Đảm bảo số lượng dòng sau khi JOIN đúng bằng chính xác số lượng vận đơn gốc (450 bản ghi).   Tuyệt đối không để xảy ra hiện tượng bẫy nhân dòng (Fan-out Trap) làm nhân đôi số liệu cước phí.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Data Pipeline Skill trên Google Antigravity. Ra lệnh cho Agent xây dựng tập lệnh Python thực hiện phép nối (Merge/Join) trong Sandbox. Yêu cầu Agent in ra số lượng dòng trước và sau khi ghép nối, kiểm tra không có dòng nào bị nhân đôi và không có trường hợp khóa ngoại bị mồ côi (Orphan Foreign Keys).

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Đoạn mã ghép nối dữ liệu hoàn chỉnh và bảng dữ liệu hợp nhất đa nguồn ban đầu.**

---

### Nhiệm vụ 2: Xây dựng Cơ chế Chạy lại An toàn (Idempotent Pipeline với Khóa Đơn vị)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết lập cơ chế chạy lại an toàn (Idempotency) cho luồng dữ liệu logistics: - Cơ chế Idempotency đảm bảo: Cho dù pipeline có được chạy 1 lần hay chạy lại 10 lần với cùng một tệp dữ liệu đầu vào,   kết quả lưu trong cơ sở dữ liệu phân tích vẫn giữ nguyên duy nhất, không bị trùng lặp hay tích lũy sai lệch. - Áp dụng logic UPSERT (Update nếu đã tồn tại, Insert nếu là bản ghi mới) dựa trên khóa chính duy nhất `Waybill_Number`. - Thử nghiệm giả lập tình huống sự cố: Nạp lại tệp `jtexpress_waybills_day1.csv` lần thứ 2 vào pipeline;   chứng minh bằng số liệu rằng tổng số bản ghi và tổng doanh thu cước phí trong Master Dataset không thay đổi.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent lập trình hàm nạp dữ liệu có cơ chế kiểm tra khóa trùng lặp (Deduplication Logic) trong Sandbox. Yêu cầu Agent chạy thử nghiệm 2 lượt liên tiếp và xuất bản nhật ký chứng minh tính Idempotent của luồng xử lý.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Mã nguồn hàm xử lý Idempotent Pipeline và Báo cáo kiểm thử chạy lại an toàn.**

---

### Nhiệm vụ 3: Thiết lập Cầu chì Ngắt mạch (Circuit Breaker) & Bảng Nhật ký Thực thi (Run Log)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Cấu hình cơ chế tự động bảo vệ dữ liệu khi phát hiện sự cố chất lượng: - Đặt ngưỡng kiểm tra an toàn: Nếu tỷ lệ đơn hàng bị lỗi thiếu trọng lượng (`Weight_Kg` $\le 0$) hoặc sai mã bưu cục nhận vượt quá 4% tổng số vận đơn,   Agent bắt buộc phải kích hoạt Cầu chì Ngắt mạch (Circuit Breaker): Dừng ngay tiến trình nạp, gửi thông báo cảnh báo và cách ly tệp dữ liệu lỗi. - Xây dựng bảng nhật ký thực thi `jtexpress_pipeline_execution_log.csv` ghi nhận đầy đủ: Mã lần chạy (`Run_ID`), Thời điểm bắt đầu/kết thúc,   Số bản ghi tiếp nhận, Số bản ghi hợp nhất thành công, Số bản ghi lỗi, và Trạng thái luồng (`SUCCESS` hoặc `HALTED_BY_CIRCUIT_BREAKER`).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent xây dựng tập lệnh kiểm soát điều kiện ngưỡng lỗi trong Sandbox. Xuất bản tệp nhật ký `datasets/jtexpress_pipeline_execution_log.csv` ghi nhận kết quả thực thi thực tế.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp nhật ký vận hành `jtexpress_pipeline_execution_log.csv` và Tài liệu cấu hình ngưỡng Circuit Breaker.**

---

### Nhiệm vụ 4: Đóng gói Analytical Master Dataset & Báo cáo Hiệu năng Pipeline Logistics
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Hoàn thiện sản phẩm bàn giao cuối cùng: - Xuất bản tệp dữ liệu phân tích hợp nhất chuẩn hóa hoàn chỉnh `jtexpress_master_orders_cleaned.csv` sẵn sàng nạp vào Dashboard giám sát. - Soạn thảo Báo cáo Đánh giá Hiệu năng Pipeline (Pipeline Performance Report) gửi Giám đốc Vận hành J&T Express:   Nêu rõ thời gian thực thi (Execution Time), tỷ lệ tự động hóa, giải pháp phòng ngừa rủi ro sai lệch cước COD,   và kế hoạch tự động hóa lịch chạy định kỳ (Scheduled Cronjob) mỗi đêm.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp dữ liệu `jtexpress_master_orders_cleaned.csv` và lập Báo cáo Hiệu năng Pipeline định dạng Markdown (`jtexpress_pipeline_report.md`). Báo cáo phải có biểu đồ thời gian xử lý, bảng đối soát dữ liệu và phân tích lợi ích kinh tế khi tự động hóa.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp dữ liệu Master `jtexpress_master_orders_cleaned.csv` và Báo cáo Hiệu năng Pipeline `jtexpress_pipeline_report.md`.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S09_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S09_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 09: Xây dựng Automated Data Pipeline Agent Tự động Tích hợp và Xử lý Vận đơn Logistics tại J&T Express
**Doanh nghiệp ứng dụng:** Công ty TNHH Một thành viên Chuyển phát nhanh Thuận Phong (J&T Express Việt Nam)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại J&T Express]
- **Tập dữ liệu đầu vào sử dụng:** `jtexpress_waybills_day1.csv`, `jtexpress_hubs_master.csv`, `jtexpress_tariffs.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Ánh xạ Khóa Ngoại & Ghép nối Bảng Dữ liệu Đa nguồn Phòng chống Fan-out Trap | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Đoạn mã ghép nối dữ liệu hoàn chỉnh và bảng dữ liệu hợp nhất đa nguồn ban đầu. |
| **Task 2** | Xây dựng Cơ chế Chạy lại An toàn (Idempotent Pipeline với Khóa Đơn vị) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Mã nguồn hàm xử lý Idempotent Pipeline và Báo cáo kiểm thử chạy lại an toàn. |
| **Task 3** | Thiết lập Cầu chì Ngắt mạch (Circuit Breaker) & Bảng Nhật ký Thực thi (Run Log) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp nhật ký vận hành `jtexpress_pipeline_execution_log.csv` và Tài liệu cấu hình ngưỡng Circuit Breaker. |
| **Task 4** | Đóng gói Analytical Master Dataset & Báo cáo Hiệu năng Pipeline Logistics | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp dữ liệu Master `jtexpress_master_orders_cleaned.csv` và Báo cáo Hiệu năng Pipeline `jtexpress_pipeline_report.md`. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Ánh xạ Khóa Ngoại & Ghép nối Bảng Dữ liệu Đa nguồn Phòng chống Fan-out Trap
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
   - Tác động đến hoạt động vận hành / doanh thu của J&T Express: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Đoạn mã ghép nối dữ liệu hoàn chỉnh và bảng dữ liệu hợp nhất đa nguồn ban đầu.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Xây dựng Cơ chế Chạy lại An toàn (Idempotent Pipeline với Khóa Đơn vị)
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
   - Tác động đến hoạt động vận hành / doanh thu của J&T Express: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Mã nguồn hàm xử lý Idempotent Pipeline và Báo cáo kiểm thử chạy lại an toàn.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Thiết lập Cầu chì Ngắt mạch (Circuit Breaker) & Bảng Nhật ký Thực thi (Run Log)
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
   - Tác động đến hoạt động vận hành / doanh thu của J&T Express: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp nhật ký vận hành `jtexpress_pipeline_execution_log.csv` và Tài liệu cấu hình ngưỡng Circuit Breaker.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Đóng gói Analytical Master Dataset & Báo cáo Hiệu năng Pipeline Logistics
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
   - Tác động đến hoạt động vận hành / doanh thu của J&T Express: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp dữ liệu Master `jtexpress_master_orders_cleaned.csv` và Báo cáo Hiệu năng Pipeline `jtexpress_pipeline_report.md`.**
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
   - Tên tệp nộp: `DA301_S09_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của J&T Express, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

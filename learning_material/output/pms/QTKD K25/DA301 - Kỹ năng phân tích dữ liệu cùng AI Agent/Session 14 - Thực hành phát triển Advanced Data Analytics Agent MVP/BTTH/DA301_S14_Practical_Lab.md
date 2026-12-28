# DA301_S14: Bài tập thực hành trên lớp - Phát triển Advanced Data Analytics Agent MVP Tối ưu Hiệu suất Giao vận Chặng cuối tại Viettel Post

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 14 - Thực hành phát triển Advanced Data Analytics Agent MVP
- **Thời lượng:** 180 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Tổng Công ty Cổ phần Bưu chính Viettel (Viettel Post)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Tổng Công ty Cổ phần Bưu chính Viettel (Viettel Post) thuộc Tập đoàn Công nghiệp - Viễn thông Quân đội là doanh nghiệp logistics công nghệ với mạng lưới hàng nghìn bưu cục và đội ngũ hàng chục nghìn bưu tá trên toàn quốc. Trong chuỗi logistics thương mại điện tử, khâu giao vận chặng cuối (Last-mile Delivery) chiếm tới hơn 50% tổng chi phí vận hành và là yếu tố quyết định sự hài lòng của khách hàng. Hiện nay, Viettel Post đang đối mặt với bài toán tối ưu hóa vận hành tại các trung tâm khai thác: Một số bưu cục thường xuyên bị quá tải cục bộ vào các ngày Siêu Sale, dẫn đến tình trạng tồn đọng bưu phẩm (Dwell Time tăng cao) và tỷ lệ giao hàng trễ hẹn vượt ngưỡng cam kết. Trong buổi thực hành này, sinh viên đóng vai trò Kỹ sư Phát triển Agent Dữ liệu (Analytics Agent Developer), trực tiếp thiết kế, đóng gói và kiểm thử sản phẩm MVP (Minimum Viable Product) Data Analytics Agent toàn trình: Từ tiếp nhận dữ liệu giao vận, làm sạch, chẩn đoán điểm nghẽn bưu cục, đến xuất bản cảnh báo vận hành tự động.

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
- **Thư mục Dataset Google Drive (Session 14):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1pn5PoN55isJWFrXJ-dcGGbMQfsRzjKq8)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`viettelpost_network_volume.csv`** *(600 dòng, 24 cột)*: Dữ liệu vận hành **60 ngày** của các bưu cục & tuyến trục Viettel Post gồm `hub_id`, số lượng bưu tá (`active_couriers_count`), sản lượng nhận (`parcel_count`), phát thành công (`parcels_delivered`), tỷ lệ trễ hẹn (`late_delivery_pct`), công suất sử dụng (`capacity_utilization_pct`) và kịch bản ngày thường / Siêu Sale (`run_scenario`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1hJxywuC_LeZH46YOmzafpTovhvh79xUeMcCL6a46gPE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1KYl1UCZhuTxc31BexdiRMlByhG-l1CDv/view)
  - **`viettelpost_transit_hubs.csv`** *(20 dòng, 9 cột)*: Danh mục 20 kho trung chuyển & bưu cục trọng điểm gồm tỉnh thành, diện tích kho (`warehouse_area_m2`), công suất thiết kế/ngày (`daily_parcel_capacity`), quân số bưu tá và định mức chi phí đơn vị (`unit_cost_per_parcel_vnd`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1oLZVVU9aOCEOr_ZWhlb0A3p8cmUHIpBoX3i_XVO9_FQ/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1rkL5ihhbAJRUcDDFFqes141uuz8FlwcA/view)
  - **`viettelpost_route_costs.csv`** *(45 dòng, 7 cột)*: Định mức chi phí vận tải cơ sở, phí cầu đường và chuẩn cam kết SLA của 45 tuyến kết nối — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1qRmMboWNS-aEMswHEHlJ7stDVfv3GCYsNSjvrnRJWTA/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ZrPE7hSB3Y4wb4r56Rax85RpOBQU8YsC/view)
- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**
  - **`vtp_enterprise_analytics_mvp_data.csv`** *(380 dòng, 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1ypmp7SW4xJiKu128Cx7dQ0RaiXXoKgiJxeEEoMIKFlk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/12dopiBnvvZgfsjvQzlCba6C0td1ngTps/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1gUOO4xzkyg6CaexEjRh20KNEqueZ7PUm/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S14_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/1FBCkdgCRB2HAr7SacBVBdBVzJqzZAnC6/view)

#### Bảng 4.1: Trích xuất mẫu `viettelpost_network_volume.csv` (5/600 dòng đầu)
| trip_id | hub_id | route_id | route_name | trip_date | active_couriers_count | parcel_count | parcels_delivered |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| VTP_TRP_0001 | VTP_HUB_01 | RT_HN_HCM | Ha Noi - TP Ho Chi Minh | 2024-09-01 | 95 | 12,061 | 11,272 |
| VTP_TRP_0002 | VTP_HUB_02 | RT_HN_DN | Ha Noi - Da Nang | 2024-09-01 | 38 | 3,556 | 3,402 |
| VTP_TRP_0003 | VTP_HUB_03 | RT_HCM_DN | TP Ho Chi Minh - Da Nang | 2024-09-01 | 32 | 2,163 | 2,011 |
| VTP_TRP_0004 | VTP_HUB_04 | RT_HN_HP | Ha Noi - Hai Phong | 2024-09-01 | 48 | 5,831 | 5,547 |
| VTP_TRP_0005 | VTP_HUB_05 | RT_HCM_CT | TP Ho Chi Minh - Can Tho | 2024-09-01 | 30 | 1,925 | 1,777 |

#### Bảng 4.2: Trích xuất mẫu `viettelpost_transit_hubs.csv` (5/20 dòng đầu)
| hub_id | hub_name | province | region | hub_type | warehouse_area_m2 | daily_parcel_capacity | active_couriers_count |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| VTP_HUB_01 | Kho Trung Chuyen Quang Minh | Ha Noi | North | Mega_Hub | 12,000 | 18,000 | 95 |
| VTP_HUB_02 | Buu Cuc Trung Tam Cau Giay | Ha Noi | North | Delivery_Hub | 1,800 | 4,200 | 38 |
| VTP_HUB_03 | Buu Cuc Hoang Mai | Ha Noi | North | Delivery_Hub | 1,600 | 3,800 | 32 |
| VTP_HUB_04 | Kho Trung Chuyen Hai Phong | Hai Phong | North | Regional_Hub | 4,500 | 7,500 | 48 |
| VTP_HUB_05 | Buu Cuc Bac Ninh | Bac Ninh | North | Delivery_Hub | 1,500 | 3,600 | 30 |

#### Bảng 4.3: Trích xuất mẫu `viettelpost_route_costs.csv` (5/45 dòng đầu)
| Route_ID | Route_Name | Route_Type | Distance_Km | Standard_SLA_Hours | Toll_Fee_VND | Base_Transport_Cost_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| RT_HN_HCM | Ha Noi - TP Ho Chi Minh | Truc Bac Nam | 1,720 | 36 | 1,850,000 | 3,200,000 |
| RT_HN_DN | Ha Noi - Da Nang | Truc Bac Trung | 760 | 18 | 950,000 | 1,950,000 |
| RT_HCM_DN | TP Ho Chi Minh - Da Nang | Truc Nam Trung | 960 | 22 | 1,150,000 | 2,200,000 |
| RT_HN_HP | Ha Noi - Hai Phong | Lien Tinh Phia Bac | 120 | 3.5 | 280,000 | 650,000 |
| RT_HCM_CT | TP Ho Chi Minh - Can Tho | Tuyen Mien Tay | 165 | 4 | 320,000 | 750,000 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `viettelpost_network_volume.csv` (600 dòng — 60 ngày × 10 bưu cục/tuyến):**
  - Tổng sản lượng bưu kiện tiếp nhận (`SUM(parcel_count)`): **3,764,022 bưu kiện**
  - Tổng sản lượng giao thành công (`SUM(parcels_delivered)`): **3,576,406 bưu kiện**
  - Tỷ lệ giao đúng hẹn toàn mạng lưới (`SUM(on_time_parcels) / SUM(parcels_delivered)`): **96.64%**
  - Tổng chi phí vận chuyển chuyến (`SUM(total_trip_cost_vnd)`): **1,315,002,100 VNĐ**
- **Tệp `vtp_enterprise_analytics_mvp_data.csv` (380 vận đơn):**
  - Tổng doanh thu cước (`SUM(revenue_vnd)`): **32,867,523 VNĐ**
  - Tổng chi phí vận hành (`SUM(operating_cost_vnd)`): **25,346,500 VNĐ**
  - Tỷ lệ vận đơn đúng hạn (`MEAN(on_time_flag)`): **86.84%**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Đóng khung Yêu cầu Kỹ thuật & Thiết kế Kiến trúc Hệ thống MVP Agent
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát bài toán nghiệp vụ logistics của Viettel Post: - Xác định mục tiêu của hệ thống MVP: Tự động hóa quy trình phân tích hiệu suất giao vận chặng cuối, phát hiện sớm các bưu cục có tỷ lệ trễ hẹn $> 5\%$   và đưa ra cảnh báo điều phối nguồn lực bưu tá kịp thời. - Thiết kế kiến trúc module hóa của hệ thống MVP gồm 4 thành phần liên hoàn:   + Module 1: Data Ingestion & Validation (Tiếp nhận và kiểm định dữ liệu sản lượng bưu phẩm).   + Module 2: Delivery Performance Metrics Engine (Tính toán các chỉ số vận hành SLA).   + Module 3: Bottleneck Detection & Root-cause Diagnostic (Phát hiện điểm nghẽn quá tải bưu cục).   + Module 4: Operational Alert & Actionable Dispatch (Xuất bản bảng cảnh báo điều phối).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Agent Blueprint trên Google Antigravity. Ra lệnh cho Agent vẽ sơ đồ kiến trúc module hóa của MVP bằng Mermaid và lập tài liệu mô tả giao diện dữ liệu (Interface Contracts) giữa các module.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tài liệu Thiết kế Kiến trúc Hệ thống MVP Agent (MVP Architecture Specification) cho Viettel Post.**

---

### Nhiệm vụ 2: Tích hợp Dữ liệu & Xây dựng Động cơ Tính toán Chỉ số Vận hành (Metrics Engine)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Lập trình module tính toán các chỉ số vận hành logistics cốt lõi: - Tỷ lệ giao hàng đúng hẹn (On-time Delivery Rate % = Số đơn đúng hẹn / Tổng số đơn phát). - Thời gian trung chuyển bình quân (Average Transit Time). - Năng suất giao hàng bình quân của bưu tá (Parcels per Courier per Day). - Tỷ lệ sử dụng công suất bưu cục (Capacity Utilization Rate % = Sản lượng nhận / Công suất thiết kế tối đa). Xây dựng các hàm tính toán độc lập trong Sandbox Python đảm bảo tính chính xác và tốc độ xử lý nhanh.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xây dựng tập lệnh nguồn Python cho Metrics Engine trong Sandbox, nạp dữ liệu từ `viettelpost_network_volume.csv` và xuất bảng chỉ số tổng hợp cho toàn bộ mạng lưới bưu cục.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Mã nguồn module Metrics Engine và Bảng tổng hợp chỉ số hiệu suất vận hành logistics Viettel Post.**

---

### Nhiệm vụ 3: Xây dựng Kỹ năng Chẩn đoán Điểm nghẽn Quá tải (Bottleneck Diagnostic Skill)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Xây dựng thuật toán chẩn đoán điểm nghẽn vận hành: - Thiết lập điều kiện nhận diện Điểm nghẽn (Bottleneck Hub):   Bưu cục có Capacity Utilization $> 90\%$ VÀ Tỷ lệ trễ hẹn $> 5\%$ kéo dài trên 3 ngày liên tiếp. - Phân tích nguyên nhân cốt lõi gây nghẽn:   + Trường hợp A: Do thiếu nhân lực bưu tá (Năng suất bưu tá đã đạt trần $> 80$ đơn/ngày).   + Trường hợp B: Do mặt bằng kho bãi chật hẹp (Hàng tồn đọng không có chỗ phân loại).   + Trường hợp C: Do phương tiện trung chuyển tuyến kết nối bị trễ. - Tự động đề xuất giải pháp điều phối: Điều chuyển tạm thời 5-10 bưu tá từ các bưu cục lân cận có công suất $< 60\%$ sang chi viện.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent lập trình Diagnostic Skill trong Sandbox, quét toàn bộ danh sách bưu cục và xuất ra danh mục các bưu cục báo động đỏ kèm giải pháp điều phối.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Mã nguồn module Chẩn đoán Điểm nghẽn và Bảng danh mục cảnh báo bưu cục quá tải.**

---

### Nhiệm vụ 4: Kiểm thử MVP Toàn trình với Bộ Dữ liệu Vàng (Golden Test) & Đóng gói Bàn giao
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Tiến hành kiểm thử toàn diện sản phẩm MVP: - Thiết lập 3 ca kiểm thử (Test Cases) chuẩn:   + Ca 1: Dữ liệu vận hành ngày thường (Normal Run) -> Xác nhận hệ thống chạy mượt mà không báo lỗi giả.   + Ca 2: Dữ liệu ngày Siêu Sale đột biến (Stress Test) -> Xác nhận Agent phát hiện chính xác các bưu cục nghẽn.   + Ca 3: Dữ liệu có lỗi format và thiếu thông tin (Fault-tolerance Test) -> Xác nhận hệ thống không bị crash và ghi log lỗi đầy đủ. - Đóng gói sản phẩm MVP gồm: Bộ mã nguồn Skills, Tệp hướng dẫn vận hành (README.md) và Báo cáo Nghiệm thu MVP (`viettelpost_mvp_completion_report.md`).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent thực thi toàn bộ 3 ca kiểm thử trong Sandbox, ghi nhận kết quả Pass/Fail và xuất bản Báo cáo Nghiệm thu MVP hoàn chỉnh.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Nghiệm thu Sản phẩm MVP `viettelpost_mvp_completion_report.md` và Bộ hồ sơ kỹ thuật hoàn chỉnh.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S14_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S14_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 14: Phát triển Advanced Data Analytics Agent MVP Tối ưu Hiệu suất Giao vận Chặng cuối tại Viettel Post
**Doanh nghiệp ứng dụng:** Tổng Công ty Cổ phần Bưu chính Viettel (Viettel Post)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Viettel Post]
- **Tập dữ liệu đầu vào sử dụng:** `viettelpost_network_volume.csv`, `viettelpost_transit_hubs.csv`, `viettelpost_route_costs.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Đóng khung Yêu cầu Kỹ thuật & Thiết kế Kiến trúc Hệ thống MVP Agent | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tài liệu Thiết kế Kiến trúc Hệ thống MVP Agent (MVP Architecture Specification) cho Viettel Post. |
| **Task 2** | Tích hợp Dữ liệu & Xây dựng Động cơ Tính toán Chỉ số Vận hành (Metrics Engine) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Mã nguồn module Metrics Engine và Bảng tổng hợp chỉ số hiệu suất vận hành logistics Viettel Post. |
| **Task 3** | Xây dựng Kỹ năng Chẩn đoán Điểm nghẽn Quá tải (Bottleneck Diagnostic Skill) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Mã nguồn module Chẩn đoán Điểm nghẽn và Bảng danh mục cảnh báo bưu cục quá tải. |
| **Task 4** | Kiểm thử MVP Toàn trình với Bộ Dữ liệu Vàng (Golden Test) & Đóng gói Bàn giao | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Nghiệm thu Sản phẩm MVP `viettelpost_mvp_completion_report.md` và Bộ hồ sơ kỹ thuật hoàn chỉnh. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Đóng khung Yêu cầu Kỹ thuật & Thiết kế Kiến trúc Hệ thống MVP Agent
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
   - Tác động đến hoạt động vận hành / doanh thu của Viettel Post: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tài liệu Thiết kế Kiến trúc Hệ thống MVP Agent (MVP Architecture Specification) cho Viettel Post.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Tích hợp Dữ liệu & Xây dựng Động cơ Tính toán Chỉ số Vận hành (Metrics Engine)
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
   - Tác động đến hoạt động vận hành / doanh thu của Viettel Post: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Mã nguồn module Metrics Engine và Bảng tổng hợp chỉ số hiệu suất vận hành logistics Viettel Post.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Xây dựng Kỹ năng Chẩn đoán Điểm nghẽn Quá tải (Bottleneck Diagnostic Skill)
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
   - Tác động đến hoạt động vận hành / doanh thu của Viettel Post: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Mã nguồn module Chẩn đoán Điểm nghẽn và Bảng danh mục cảnh báo bưu cục quá tải.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Kiểm thử MVP Toàn trình với Bộ Dữ liệu Vàng (Golden Test) & Đóng gói Bàn giao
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
   - Tác động đến hoạt động vận hành / doanh thu của Viettel Post: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Nghiệm thu Sản phẩm MVP `viettelpost_mvp_completion_report.md` và Bộ hồ sơ kỹ thuật hoàn chỉnh.**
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
   - Tên tệp nộp: `DA301_S14_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Viettel Post, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

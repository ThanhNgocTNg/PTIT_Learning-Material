# DA301_S07: Bài tập thực hành trên lớp - Thiết kế Lược đồ Tích hợp Dữ liệu Đa nguồn và Quy trình Pipeline Tự động tại GHTK

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 07 - Advanced Data Integration & Agentic Workflow
- **Thời lượng:** 45 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Giao Hàng Tiết Kiệm (GHTK) xử lý hàng triệu gói bưu kiện thương mại điện tử mỗi ngày. Dữ liệu vận hành phát sinh từ nhiều hệ thống độc lập: Ứng dụng di động của bưu tá (App Shipper), Hệ thống quét mã vạch băng chuyền tại kho trung chuyển (Hub Sortation), và Hệ thống kế toán đối soát tiền thu hộ (COD Reconciliation). Chuyên viên DA cần thiết kế lược đồ tích hợp dữ liệu đa nguồn (Data Ingestion Architecture), xử lý khác biệt cấu trúc và phòng chống lỗi nhân bản dữ liệu (Fan-out Trap) trước khi xây dựng pipeline tự động.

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
- **Thư mục Dataset Google Drive (Session 07):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1D-vPQhJ-ue2mC1vuzepBtcVOQQehKnbT)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`ghtk_shipment_orders_batch.csv`** *(350 dòng, 9 cột)*: Bảng thông tin vận đơn gốc (1 dòng/`waybill_id`) gồm `merchant_id`, trọng lượng, cước vận chuyển (`shipping_fee_vnd`) và tiền thu hộ (`cod_amount_vnd`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1ztFrckdOui5ERXI0sXiKxeqrknG2K31NoaC7CM_DQcY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/10XCIPQATK0phjuBUjmZjdOoOej1W744K/view)
  - **`ghtk_tracking_scan_logs.csv`** *(1,050 dòng, 6 cột)*: Bảng nhật ký quét mã bưu phẩm qua các kho trung chuyển (trung bình 3 sự kiện/`waybill_id`), dùng để thực hành kiểm soát Grain và chống bẫy nhân dòng (Fan-out Trap) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1FQO1_SQ4ufW1TkxEfPEDkBzl2x9J7pI9EpHzZ7w2sIc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1Dc22CK_qqF-JTIawtSn0F9wDtKwir8Nx/view)
  - **`ghtk_cod_reconciliation_batch.csv`** *(334 dòng, 8 cột)*: Bảng đối soát tiền mặt thu hộ COD (thiếu 16/350 đơn = 4.57% > ngưỡng 3% để kiểm thử Cầu chì Ngắt mạch Circuit Breaker) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1P-GmTSQgKVBWH-9wc1K8mEDhcO8AV7J9pAVds9En5y8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/17zP_tkTTjsxcU0S_DWN0UH_kpGA2E-0b/view)
  - **`ghtk_b2b_merchants.csv`** *(40 dòng, 7 cột)*: Danh mục khách hàng doanh nghiệp và đối tác gửi hàng B2B của GHTK (`merchant_id`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1oUqPsdVQ_j7rn_a9rGT8rPMCIPukbEYP_twU6Vph1fE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1OuShiXXuNHhBVMzetqf9LhvVxoponigJ/view)
- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**
  - **`ghtk_multi_source_schema_sample.csv`** *(380 dòng, 13 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1qyYp_lXwuNqvwRgJo2Pe4-y9YEENY0emYS71X1XW7jY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1QR2D6lFb112YF8pAGXTvr_OQPPtiyiGN/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1ktMJcNcm_THue6ZyzV5N0HkdjMi4HlBP/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S07_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/1tABe_7qqErQZF7jZbGBfmkCyztJVCG7-/view)

#### Bảng 4.1: Trích xuất mẫu `ghtk_shipment_orders_batch.csv` (5/350 dòng đầu)
| waybill_id | merchant_id | creation_date | weight_gram | origin_hub | destination_hub | cod_amount_vnd | shipping_fee_vnd |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GHTK_WB_80001 | MCH_1032 | 2024-10-02 | 2,000 | HUB_HCM_01 | HUB_HN_01 | 250,000 | 45,000 |
| GHTK_WB_80002 | MCH_1013 | 2024-10-14 | 1,200 | HUB_HCM_01 | HUB_HN_02 | 450,000 | 35,000 |
| GHTK_WB_80003 | MCH_1024 | 2024-10-18 | 2,000 | HUB_HCM_02 | HUB_HCM_01 | 250,000 | 37,000 |
| GHTK_WB_80004 | MCH_1040 | 2024-10-12 | 2,000 | HUB_HCM_01 | HUB_HN_01 | 680,000 | 45,000 |
| GHTK_WB_80005 | MCH_1019 | 2024-10-15 | 500 | HUB_HCM_02 | HUB_HCM_01 | 450,000 | 22,000 |

#### Bảng 4.2: Trích xuất mẫu `ghtk_tracking_scan_logs.csv` (5/1,050 dòng đầu)
| scan_id | waybill_id | scan_timestamp | hub_code | scan_event | scanner_device_id |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SCN_00001 | GHTK_WB_80001 | 2024-10-02 09:00:00 | HUB_HCM_01 | PICKUP_SCANNED | PDA_124 |
| SCN_00002 | GHTK_WB_80001 | 2024-10-02 17:00:00 | HUB_SORTING_CENTER | TRANSIT_HUB_SCANNED | PDA_143 |
| SCN_00003 | GHTK_WB_80001 | 2024-10-03 06:00:00 | HUB_HN_01 | DELIVERED_POD_SCANNED | PDA_121 |
| SCN_00004 | GHTK_WB_80002 | 2024-10-14 14:00:00 | HUB_HCM_01 | PICKUP_SCANNED | PDA_124 |
| SCN_00005 | GHTK_WB_80002 | 2024-10-14 22:00:00 | HUB_SORTING_CENTER | TRANSIT_HUB_SCANNED | PDA_132 |

#### Bảng 4.3: Trích xuất mẫu `ghtk_cod_reconciliation_batch.csv` (5/334 dòng đầu)
| waybill_id | reconciliation_date | cod_expected_vnd | cod_collected_vnd | service_fee_vnd | net_transfer_to_merchant_vnd | transfer_status | mismatch_flag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GHTK_WB_80001 | 2024-10-04 | 250,000 | 250,000 | 45,000 | 205,000 | TRANSFERRED | MATCHED |
| GHTK_WB_80002 | 2024-10-16 | 450,000 | 450,000 | 35,000 | 415,000 | TRANSFERRED | MATCHED |
| GHTK_WB_80003 | 2024-10-20 | 250,000 | 250,000 | 37,000 | 213,000 | TRANSFERRED | MATCHED |
| GHTK_WB_80004 | 2024-10-14 | 680,000 | 680,000 | 45,000 | 635,000 | TRANSFERRED | MATCHED |
| GHTK_WB_80005 | 2024-10-17 | 450,000 | 450,000 | 22,000 | 428,000 | TRANSFERRED | MATCHED |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `ghtk_shipment_orders_batch.csv` (350 vận đơn):**
  - Tổng cước vận chuyển chuẩn (`SUM(shipping_fee_vnd)`): **13,447,000 VNĐ** *(Nếu nối trực tiếp không khử trùng lặp với `ghtk_tracking_scan_logs.csv` 1,050 dòng sẽ bị nhân gấp 3 lần thành 40,341,000 VNĐ!)*
  - Tổng tiền thu hộ COD kỳ vọng (`SUM(cod_amount_vnd)`): **110,840,000 VNĐ**
  - Tỷ lệ vận đơn khuyết thông tin đối soát trong `ghtk_cod_reconciliation_batch.csv`: **16 / 350 đơn (4.57% > ngưỡng 3.0%)**
- **Tệp `ghtk_multi_source_schema_sample.csv` (380 dòng):**
  - Tổng giá trị COD khai báo (`SUM(declared_cod_vnd)`): **217,010,000 VNĐ**
  - Tổng phí vận chuyển (`SUM(shipping_fee_vnd)`): **15,566,000 VNĐ**
  - Tỷ lệ đồng bộ thành công (`sync_status == 'SYNC_OK'`): **82.37%**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Khảo sát Lược đồ Đa nguồn & Xây dựng Bảng Ánh xạ Schema Mapping
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát cấu trúc của 3 nguồn dữ liệu: Bảng thông tin vận đơn (`ghtk_shipment_orders_batch.csv`), Bảng nhật ký quét mã bưu phẩm (`ghtk_tracking_scan_logs.csv`) và Bảng đối soát tiền mặt COD (`ghtk_cod_reconciliation_batch.csv`). Sinh viên xây dựng Bảng ánh xạ lược đồ (Schema Mapping Table): - Xác định khóa chính (Primary Key) và khóa ngoại (Foreign Key) kết nối giữa các bảng. - Đồng nhất tên trường và chuẩn hóa kiểu dữ liệu (ví dụ: `order_id` kiểu int vs `tracking_code` kiểu string). - Phát hiện và xử lý trường hợp mã bưu phẩm bị gõ thêm ký tự khoảng trắng hoặc tiền tố đặc biệt.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent quét các cấu trúc bảng mẫu, lập ma trận ánh xạ các trường tương đương và kiểm tra tính tương thích của kiểu dữ liệu.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng đặc tả ánh xạ lược đồ dữ liệu (Schema Mapping Specification) cho hệ thống GHTK.**

---

### Nhiệm vụ 2: Phân tích Rủi ro & Giải pháp Phòng chống Bẫy Nhân dòng (Fan-out Trap)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Phân tích hiện tượng Fan-out Trap trong cơ sở dữ liệu quan hệ: Khi thực hiện phép nối (JOIN) giữa Bảng Vận đơn (1 dòng/đơn) và Bảng Lịch sử Vận chuyển (N dòng quét trạng thái tại các kho), số lượng dòng kết quả bị nhân lên gấp N lần. Nếu tính tổng cước phí `SUM(shipping_fee_vnd)` trên bảng kết quả này, con số doanh thu sẽ bị nhân sai N lần. Thiết kế 2 giải pháp phòng chống: (1) Tính toán tổng hợp trước khi JOIN (Pre-aggregation), (2) Sử dụng biểu thức cửa sổ `DENSE_RANK()` hoặc `DISTINCT ON`.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent viết ví dụ minh họa bằng câu lệnh SQL và mã Python thể hiện sự khác biệt trước và sau khi áp dụng giải pháp chống Fan-out Trap.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tài liệu kỹ thuật hướng dẫn kiểm soát Grain của dữ liệu và phòng chống Fan-out Trap.**

---

### Nhiệm vụ 3: Thiết kế Cơ chế Kiểm soát Lỗi & Cầu chì Ngắt mạch (Circuit Breaker Design)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế cơ chế tự động bảo vệ dữ liệu khi pipeline gặp sự cố: - Thiết lập ngưỡng kiểm tra tự động (Sanity Check Thresholds): Nếu tỷ lệ đơn hàng không tìm thấy thông tin đối soát COD vượt quá 3%, tự động ngắt luồng. - Xây dựng bảng nhật ký lỗi (Error Log Table) ghi nhận: Thời điểm, Tên nguồn tệp, Mã đơn lỗi, và Thông báo ngoại lệ. - Thiết kế thông báo cảnh báo tức thì gửi tới kênh vận hành.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent mô phỏng thuật toán Circuit Breaker bằng mã lệnh Python có khối `try - except - finally` hoàn chỉnh.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Sơ đồ kiến trúc xử lý lỗi và kịch bản hoạt động của Circuit Breaker trong Agentic Workflow.**

---

### Nhiệm vụ 4: Xuất bản Tài liệu Thiết kế Tích hợp Dữ liệu Logistics GHTK
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Tổng hợp toàn bộ các nội dung trên thành Tài liệu Thiết kế Quy trình Tích hợp Dữ liệu Logistics (Data Ingestion Architecture Document). Đưa ra checklist nghiệm thu 5 bước dành cho đội ngũ kỹ thuật trước khi đưa pipeline vào vận hành chính thức.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp tài liệu `ghtk_data_integration_architecture.md` định dạng Markdown chuyên nghiệp.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Tài liệu Thiết kế Tích hợp Dữ liệu Logistics `ghtk_data_integration_architecture.md` hoàn chỉnh.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S07_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S07_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 07: Thiết kế Lược đồ Tích hợp Dữ liệu Đa nguồn và Quy trình Pipeline Tự động tại GHTK
**Doanh nghiệp ứng dụng:** Công ty Cổ phần Giao Hàng Tiết Kiệm (GHTK)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Giao Hàng Tiết Kiệm]
- **Tập dữ liệu đầu vào sử dụng:** `ghtk_shipment_orders_batch.csv`, `ghtk_tracking_scan_logs.csv`, `ghtk_cod_reconciliation_batch.csv`, `ghtk_b2b_merchants.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Khảo sát Lược đồ Đa nguồn & Xây dựng Bảng Ánh xạ Schema Mapping | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng đặc tả ánh xạ lược đồ dữ liệu (Schema Mapping Specification) cho hệ thống GHTK. |
| **Task 2** | Phân tích Rủi ro & Giải pháp Phòng chống Bẫy Nhân dòng (Fan-out Trap) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tài liệu kỹ thuật hướng dẫn kiểm soát Grain của dữ liệu và phòng chống Fan-out Trap. |
| **Task 3** | Thiết kế Cơ chế Kiểm soát Lỗi & Cầu chì Ngắt mạch (Circuit Breaker Design) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Sơ đồ kiến trúc xử lý lỗi và kịch bản hoạt động của Circuit Breaker trong Agentic Workflow. |
| **Task 4** | Xuất bản Tài liệu Thiết kế Tích hợp Dữ liệu Logistics GHTK | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Tài liệu Thiết kế Tích hợp Dữ liệu Logistics `ghtk_data_integration_architecture.md` hoàn chỉnh. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Khảo sát Lược đồ Đa nguồn & Xây dựng Bảng Ánh xạ Schema Mapping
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
   - Tác động đến hoạt động vận hành / doanh thu của Giao Hàng Tiết Kiệm: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng đặc tả ánh xạ lược đồ dữ liệu (Schema Mapping Specification) cho hệ thống GHTK.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Phân tích Rủi ro & Giải pháp Phòng chống Bẫy Nhân dòng (Fan-out Trap)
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
   - Tác động đến hoạt động vận hành / doanh thu của Giao Hàng Tiết Kiệm: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tài liệu kỹ thuật hướng dẫn kiểm soát Grain của dữ liệu và phòng chống Fan-out Trap.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Thiết kế Cơ chế Kiểm soát Lỗi & Cầu chì Ngắt mạch (Circuit Breaker Design)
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
   - Tác động đến hoạt động vận hành / doanh thu của Giao Hàng Tiết Kiệm: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Sơ đồ kiến trúc xử lý lỗi và kịch bản hoạt động của Circuit Breaker trong Agentic Workflow.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Xuất bản Tài liệu Thiết kế Tích hợp Dữ liệu Logistics GHTK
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
   - Tác động đến hoạt động vận hành / doanh thu của Giao Hàng Tiết Kiệm: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Tài liệu Thiết kế Tích hợp Dữ liệu Logistics `ghtk_data_integration_architecture.md` hoàn chỉnh.**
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
   - Tên tệp nộp: `DA301_S07_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Giao Hàng Tiết Kiệm, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

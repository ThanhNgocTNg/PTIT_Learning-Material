# TỪ ĐIỂN DỮ LIỆU & HƯỚNG DẪN THỰC HÀNH (DATA DICTIONARY)
## Học phần: AI301 - Session 08 | Multi-Agent Orchestration & Optimization

### 1. Danh mục các tệp dữ liệu
1. `b2b_rfp_pipeline.csv` & `.csv`: 30 hồ sơ mời thầu (RFP) công nghệ quy mô lớn từ cơ quan chính phủ và tập đoàn hàng đầu.
2. `service_catalog_pricing.csv`: Biểu phí nhân công chuyên gia theo người/tháng (Man-month) và hạ tầng điện toán đám mây Viettel Cloud.

### 2. Kịch bản phân vai Multi-Agent System
- **Agent 1 (RFP Analyzer Agent):** Trích xuất điều kiện tiên quyết và phạm vi công việc từ hồ sơ thầu.
- **Agent 2 (Cost Estimator Agent):** Tính toán ngân sách nhân sự và hạ tầng theo biểu phí niêm yết.
- **Agent 3 (Proposal Writer Agent):** Đóng gói đề xuất kỹ thuật và bảng chiết tính gửi Hội đồng Thầu.

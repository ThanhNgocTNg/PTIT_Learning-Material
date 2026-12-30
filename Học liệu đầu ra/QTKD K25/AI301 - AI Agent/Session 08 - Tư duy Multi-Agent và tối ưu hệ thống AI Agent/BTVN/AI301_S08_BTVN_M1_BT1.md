# Bài tập về nhà: Xây dựng Subagent 'Research Agent' tự động phân tích hồ sơ doanh nghiệp và nhu cầu thầu B2B tại Viettel Solutions

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S08_BTVN_M1_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 08 - Tư duy Multi-Agent và tối ưu hệ thống AI Agent
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Tại Tổng Công ty Giải pháp Doanh nghiệp Viettel (Viettel Solutions), bộ phận Kinh doanh B2B tiếp nhận hàng trăm yêu cầu báo giá và hồ sơ mời thầu (RFP) mỗi tháng từ các tổ chức tài chính, ngân hàng và tập đoàn sản xuất lớn. Việc nghiên cứu thủ công hồ sơ khách hàng tốn quá nhiều thời gian của chuyên viên tư vấn.

## 3. Tình huống
Bạn được giao nhiệm vụ xây dựng Subagent `Research Agent` trên Google Antigravity. Agent có nhiệm vụ đọc tệp danh sách hồ sơ thầu B2B, tự động bóc tách quy mô doanh nghiệp, cơ cấu người ra quyết định công nghệ (CIO/CTO), các dự án CNTT đang triển khai và xuất bản Hồ sơ Nghiên cứu Khách hàng Doanh nghiệp.

## 4. Dữ liệu / Thông tin đầu vào
Tệp dữ liệu hồ sơ mời thầu `datasets/b2b_rfp_pipeline.csv` và từ điển dữ liệu `datasets/DATA_DICTIONARY.md`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập cấu hình System Prompt và chân dung chuyên gia cho Research Agent:** Định nghĩa vai trò Chuyên viên Nghiên cứu Thị trường & Khách hàng Doanh nghiệp B2B, nguyên tắc trích xuất thông tin có căn cứ xác thực.
- **Nhiệm vụ 2: Vận hành Research Agent xử lý tệp dữ liệu hồ sơ thầu:** Ra lệnh cho Agent quét các hồ sơ thầu trong pipeline, phân loại ngành nghề kinh doanh và trích xuất các yêu cầu công nghệ cốt lõi.
- **Nhiệm vụ 3: Yêu cầu Research Agent tự động xuất bản Hồ sơ Nghiên cứu Khách hàng:** Trích xuất bản hồ sơ hoàn chỉnh do Agent tạo ra sẵn sàng chuyển giao cho Lead Scoring Agent.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Hồ sơ Nghiên cứu Doanh nghiệp Mục tiêu & Nhu cầu Công nghệ (`enterprise_target_research_dossier.md`) do Research Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tổng quan khách hàng doanh nghiệp mục tiêu (Tên công ty, quy mô nhân sự, doanh thu ước tính, ngành nghề hoạt động).
  2. Cơ cấu nhân sự ra quyết định công nghệ: Danh sách chức danh chủ chốt (CIO, CISO, Head of IT Infrastructure).
  3. Phân tích hiện trạng hạ tầng CNTT và nhu cầu chuyển đổi số trọng tâm (Nhu cầu dịch chuyển lên Cloud, Nâng cấp An toàn thông tin).
  4. Xác định danh mục dịch vụ Viettel tiềm năng có thể đáp ứng và lưu ý văn hóa doanh nghiệp khi tiếp cận.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình prompt của Research Agent (`research_agent_config.md`).
- **Dung lượng tệp kết quả:** 450 - 600 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết lập chân dung và System Prompt cho Research Agent chuẩn mực (3.5 điểm)
  - System Prompt định nghĩa rõ năng lực phân tích thông tin doanh nghiệp B2B chuyên sâu (2.0 điểm).
  - Khai báo quy chuẩn bàn giao dữ liệu (Handoff Schema) sang Agent tiếp theo mạch lạc (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Hồ sơ Nghiên cứu do Research Agent xuất bản (4.0 điểm)
  - Hồ sơ có đủ 4 phần cấu trúc chuẩn, trích xuất thông tin đầy đủ và chính xác 100% (2.0 điểm).
  - Phân tích đúng nhu cầu công nghệ của khách hàng dựa trên dữ liệu pipeline (2.0 điểm).
- Tiêu chí 3: Tính thực tiễn của nhận định tiếp cận kinh doanh (2.5 điểm)
  - Nhận định văn hóa doanh nghiệp và danh mục dịch vụ Viettel đề xuất có tính thuyết phục cao (1.5 điểm).
  - Định dạng Markdown sạch đẹp, mạch lạc và chuyên nghiệp (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

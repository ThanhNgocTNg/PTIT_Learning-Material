# Bài tập về nhà: Vận hành hoàn chỉnh hệ thống Sales Intelligence Multi-Agent xuất bản Bộ Hồ sơ Đấu thầu B2B Toàn diện

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S08_BTVN_M5_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 08 - Tư duy Multi-Agent và tối ưu hệ thống AI Agent
- **Mức độ:** Mức 5: Đóng gói toàn diện (Toàn diện) - Bloom Level 5-6
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Tổng Công ty Giải pháp Doanh nghiệp Viettel (Viettel Solutions) tham gia đấu thầu gói giải pháp chuyển đổi số toàn diện cho một Tập đoàn Tài chính lớn. Ban Lãnh đạo yêu cầu vận hành hệ thống Sales Intelligence Multi-Agent để tự động tạo lập toàn bộ Bộ Hồ sơ Đấu thầu & Thẩm định Cơ hội hoàn chỉnh với độ chuẩn xác tuyệt đối.

## 3. Tình huống
Bạn hãy trực tiếp cấu hình, điều phối và vận hành toàn bộ hệ sinh thái Multi-Agent (Master Orchestrator + Research Agent + Lead Scoring Agent + Proposal Drafting Agent + HITL Approval). Hệ thống tiếp nhận hồ sơ từ `datasets/b2b_rfp_pipeline.csv` và tự động xuất bản Bộ Hồ sơ Đấu thầu Doanh nghiệp B2B Toàn diện.

## 4. Dữ liệu / Thông tin đầu vào
Toàn bộ tệp hồ sơ thầu B2B `datasets/b2b_rfp_pipeline.csv` và biểu giá dịch vụ `datasets/service_catalog_pricing.csv`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Cấu hình và kết nối toàn bộ hệ thống Multi-Agent trên Google Antigravity:** Khởi tạo Master Orchestrator, kết nối 3 Subagents chuyên trách và nạp toàn bộ dữ liệu nghiệp vụ.
- **Nhiệm vụ 2: Vận hành quy trình tự chủ liên hoàn và thực hiện phê duyệt HITL:** Ra lệnh cho hệ thống xử lý hồ sơ thầu mục tiêu, kiểm soát việc chuyển giao dữ liệu qua các bước và phê duyệt chiết khấu giá.
- **Nhiệm vụ 3: Yêu cầu hệ thống Multi-Agent tự động xuất bản Bộ Hồ sơ Đấu thầu Toàn diện:** Trích xuất tệp hồ sơ hoàn chỉnh gồm 4 khối nội dung chiến lược sẵn sàng trình Giám đốc Khối Khách hàng Doanh nghiệp.
- **Nhiệm vụ 4: Đóng gói toàn bộ hồ sơ dự án và nhật ký kiểm thử bàn giao:** Tập hợp mã nguồn cấu hình, tài liệu quy chuẩn bàn giao (Handoff Schema) và nhật ký Inter-Agent Trace.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Bộ Hồ sơ Đấu thầu & Thẩm định Khách hàng Doanh nghiệp B2B Toàn diện (`b2b_sales_intelligence_master_dossier.md`) do toàn bộ hệ thống Multi-Agent xuất bản.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tóm tắt điều hành dự án: Đánh giá cơ hội chiến lược, giá trị gói thầu và mục tiêu kinh doanh của Viettel Solutions.
  2. Báo cáo Nghiên cứu Khách hàng Doanh nghiệp Mục tiêu (Do Research Agent trích xuất): Hồ sơ tổ chức, cơ cấu nhân sự CNTT và bài toán công nghệ trọng tâm.
  3. Báo cáo Thẩm định BANT & Đánh giá Rủi ro (Do Lead Scoring Agent xuất ra): Điểm số chi tiết, xếp hạng Hot Lead và biện pháp phòng ngừa rủi ro hợp đồng.
  4. Bản Chào Giải pháp Viettel Cloud & An toàn thông tin Cá nhân hóa (Do Proposal Agent soạn thảo sau phê duyệt HITL): Kiến trúc kỹ thuật, biểu phí dịch vụ minh bạch và cam kết SLA.
  5. Biên bản Nghiệm thu Điều phối (Inter-Agent Trace Log): Xác nhận luồng bàn giao dữ liệu thông suốt và chữ ký số phê duyệt chiết khấu của Ban Giám đốc.
- **Tệp cấu hình đính kèm:** Toàn bộ thư mục dự án Multi-Agent gồm tệp điều phối (`orchestrator_blueprint.md`), cấu hình 3 Subagents và Nhật ký Trace.
- **Dung lượng tệp kết quả:** 1.000 - 1.200 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Kiến trúc Multi-Agent và khả năng điều phối liên tác hoàn hảo (3.0 điểm)
  - Hệ thống Multi-Agent vận hành thông suốt, cơ chế chuyển giao dữ liệu (Handoff) không xảy ra đứt gãy (1.5 điểm).
  - Tích hợp chuẩn mực Điểm dừng Phê duyệt HITL, bảo vệ an toàn thương mại tuyệt đối (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Bộ Hồ sơ Đấu thầu do hệ thống Multi-Agent xuất bản (4.5 điểm)
  - Hồ sơ đáp ứng hoàn hảo 5 khối cấu trúc chiến lược, ngôn từ thương mại B2B sắc bén và chuyên nghiệp (2.5 điểm).
  - Phương án kỹ thuật khả thi, bảng dự toán chi phí chính xác từng đồng, khớp 100% biểu giá (2.0 điểm).
- Tiêu chí 3: Giá trị chiến lược và tính sẵn sàng bàn giao của hồ sơ dự án (2.5 điểm)
  - Hồ sơ thầu có sức cạnh tranh cao, thuyết phục được cả Hội đồng kỹ thuật và Ban Tài chính khách hàng (1.5 điểm).
  - Định dạng Markdown xuất sắc, đóng gói đầy đủ các tệp cấu hình và nhật ký Trace (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

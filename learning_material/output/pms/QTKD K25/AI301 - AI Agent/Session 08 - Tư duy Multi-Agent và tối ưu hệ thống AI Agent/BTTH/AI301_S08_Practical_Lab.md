# AI301_S08: Bài tập thực hành - Xây dựng và Điều phối Hệ thống Multi-Agent Sales Intelligence trên Google Antigravity (Practical Lab 45 phút)

## 1. Thông tin chung
- **Học phần:** AI301 - AI Agent
- **Session:** Session 08 - Tư duy Multi-Agent và tối ưu hệ thống AI Agent
- **Thời lượng:** 45 phút thực hành trên lớp
- **Công cụ triển khai:** Google Antigravity (Multi-Agent Workspace & Inter-Agent Orchestration)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ
Tại Tổng Công ty Giải pháp Doanh nghiệp Viettel (Viettel Solutions), quy trình tiếp cận các khách hàng doanh nghiệp lớn (B2B Enterprise) đòi hỏi sự phối hợp chặt chẽ giữa 3 vai trò chuyên trách:
1. **Research Agent:** Tìm kiếm thông tin về quy mô doanh nghiệp, người ra quyết định công nghệ (CIO/CTO) và các dự án CNTT đang triển khai.
2. **Lead Scoring Agent:** Tính toán điểm số tiềm năng theo khung tiêu chuẩn BANT, phân loại nhóm ưu tiên và thẩm định rủi ro tài chính.
3. **Proposal Drafting Agent:** Soạn thảo bản chào giải pháp hạ tầng điện toán đám mây Viettel Cloud và an toàn thông tin cá nhân hóa.

Sinh viên trực tiếp xây dựng và điều phối hệ thống **Sales Intelligence Multi-Agent** trên môi trường **Google Antigravity**, gồm Master Orchestrator phối hợp 3 Subagents chuyên trách, đồng thời kích hoạt Điểm dừng Phê duyệt của con người (Human-in-the-loop) trước khi xuất bản hồ sơ chào hàng chính thức.

---

## 3. Mục tiêu thực hành & Yêu cầu sản phẩm bàn giao
- **Mục tiêu kỹ thuật:** Thiết lập kiến trúc điều phối tập trung (Centralized Orchestration) với Master Orchestrator và 3 Subagents chuyên trách.
- **Yêu cầu tương tác:** Thiết lập cơ chế chuyển giao dữ liệu (Handoff) mượt mà giữa Research Agent -> Lead Scoring Agent -> Proposal Agent, kèm điểm dừng phê duyệt HITL khi đề xuất chiết khấu giá.
- **Sản phẩm nộp (Kết quả trả ra của Hệ thống Multi-Agent):**
  - **Tệp Hồ sơ Đề xuất Giải pháp Doanh nghiệp B2B Hoàn chỉnh (`AI301_S08_Enterprise_Proposal_Dossier.md`) do chính hệ thống Multi-Agent tạo ra**, có đầy đủ 3 khối nội dung:
    1. Hồ sơ phân tích khách hàng doanh nghiệp mục tiêu và nhu cầu công nghệ (do Research Agent trích xuất).
    2. Bảng ma trận thẩm định điểm BANT, xếp hạng tiềm năng và đánh giá rủi ro (do Lead Scoring Agent xuất ra).
    3. Bản chào giải pháp Viettel Cloud & An toàn thông tin cá nhân hóa kèm bảng dự toán chi phí minh bạch (do Proposal Agent soạn thảo sau khi con người phê duyệt).
  - **Nhật ký điều phối (Inter-Agent Trace)** ghi nhận toàn bộ luồng trao đổi thông tin giữa các Agent và biên bản phê duyệt HITL.

---

## 4. Dữ liệu đầu vào

Bộ dữ liệu phục vụ điều phối hệ thống Đa AI Agent được đóng gói sẵn tại thư mục `datasets/`:
- **Danh sách hồ sơ mời thầu B2B:** `datasets/b2b_rfp_pipeline.csv`
- **Biểu phí dịch vụ & Hạ tầng đám mây:** `datasets/service_catalog_pricing.csv`
- **Từ điển dữ liệu & Quy chuẩn bàn giao:** `datasets/DATA_DICTIONARY.md`

---

## 5. Hướng dẫn thực hành chi tiết (45 Phút)

### Bước 1: Khởi tạo Master Orchestrator và Khai báo Subagents (10 Phút)
- Khởi tạo không gian làm việc Multi-Agent trên Google Antigravity.
- Khai báo Master Orchestrator với sơ đồ phân chia nhiệm vụ rõ ràng: Điều phối tiếp nhận hồ sơ -> Giao việc cho Research Agent -> Chuyển kết quả sang Lead Scoring Agent -> Chuyển sang Proposal Agent.

### Bước 2: Cấu hình 3 Subagents chuyên trách (15 Phút)
- Cấu hình `Research Agent`: Nạp dữ liệu `datasets/b2b_rfp_pipeline.csv`, tập trung phân tích bài toán kỹ thuật của doanh nghiệp.
- Cấu hình `Lead Scoring Agent`: Thiết lập ma trận tính điểm BANT và phân tầng cơ hội.
- Cấu hình `Proposal Drafting Agent`: Nạp biểu phí `datasets/service_catalog_pricing.csv` để lập cấu hình giải pháp và bảng giá.

### Bước 3: Thiết lập Điểm dừng Phê duyệt (Approval Breakpoint) và Chạy Luồng (10 Phút)
- Cài đặt điều kiện ngắt luồng: Khi Proposal Agent đề xuất mức chiết khấu vượt quá 10%, hệ thống bắt buộc dừng lại yêu cầu con người phê duyệt.
- Ra lệnh cho Orchestrator xử lý một hồ sơ thầu cụ thể và thực hiện phê duyệt trên giao diện Antigravity.

### Bước 4: Xuất bản Hồ sơ B2B và Rà soát Nhật ký Trace (10 Phút)
- Ra lệnh xuất bản toàn văn Hồ sơ Đề xuất Giải pháp B2B hoàn chỉnh.
- Kiểm tra tính nhất quán thông tin qua các bước chuyển giao và lưu trữ tệp kết quả.

---

## 6. Sản phẩm Bàn giao & Tiêu chí Đánh giá
Sinh viên nộp sản phẩm hoàn chỉnh bao gồm:
1. **Tệp Hồ sơ Đề xuất Giải pháp Doanh nghiệp B2B (`AI301_S08_Enterprise_Proposal_Dossier.md`) do hệ thống Multi-Agent tạo ra** với đầy đủ 3 phần cấu trúc chuẩn.
2. **Tệp nhật ký điều phối Inter-Agent Trace** thể hiện luồng chuyển giao dữ liệu và điểm dừng phê duyệt của con người.

---

## 7. Tiêu chí đánh giá sản phẩm (Rubric Chấm Điểm - Thang 10)
- Tiêu chí 1: Thiết kế kiến trúc điều phối Multi-Agent và cấu hình 3 Subagents chuẩn xác, chuyên nghiệp (3.0 điểm).
- Tiêu chí 2: Chất lượng tệp Hồ sơ B2B do hệ thống Multi-Agent xuất ra (4.0 điểm):
  - Đầy đủ 3 phần nội dung (Nghiên cứu doanh nghiệp, Điểm số BANT, Bản chào giải pháp Viettel Cloud) (2.0 điểm).
  - Tính chính xác của phương án kỹ thuật và bảng dự toán giá dịch vụ (2.0 điểm).
- Tiêu chí 3: Cơ chế chuyển giao dữ liệu (Handoff) mượt mà và thực thi Điểm dừng Phê duyệt HITL nghiêm túc (3.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

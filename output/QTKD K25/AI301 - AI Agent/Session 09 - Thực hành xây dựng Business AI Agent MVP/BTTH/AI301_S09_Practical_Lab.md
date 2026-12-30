# AI301_S09: Bài tập thực hành - Phát Triển Dự Án Business AI Agent MVP trên Google Antigravity (Practical Lab 180 phút)

## 1. Thông tin chung
- **Học phần:** AI301 - AI Agent
- **Session:** Session 09 - Thực hành xây dựng Business AI Agent MVP
- **Thời lượng:** 180 phút thực hành chuyên sâu theo nhóm tại phòng máy
- **Môi trường triển khai:** Google Antigravity (Workspace, Multi-Skills System, External Integrations)
- **Hình thức thực hiện:** Nhóm 2 - 3 sinh viên

---

## 2. Bối cảnh & Mục tiêu Đồ án MVP
Một sản phẩm khả dụng tối thiểu (**MVP - Minimum Viable Product**) của một AI Agent Doanh nghiệp là một giải pháp tự chủ hoàn chỉnh có khả năng giải quyết trọn vẹn một quy trình nghiệp vụ đầu cuối (End-to-End Workflow).

Các nhóm sinh viên lựa chọn 01 trong 3 chủ đề nghiệp vụ thực tế:
- **Chủ đề 1 (Sales):** End-to-End Sales Outreach & Lead Qualification Agent (Từ tiếp nhận Lead -> Chấm điểm BANT -> Soạn email cá nhân hóa -> Đề xuất kế hoạch chăm sóc).
- **Chủ đề 2 (Data Analytics):** Autonomous Retail Sales Analytics Agent (Từ nạp dữ liệu POS -> Làm sạch -> Tính chỉ số tài chính -> Phát hiện rủi ro -> Xuất bản Báo cáo Quản trị).
- **Chủ đề 3 (Customer Support):** Multi-Channel Support & Incident Escalation Agent (Từ phân loại phản hồi -> Chẩn đoán lỗi -> Phản hồi giải pháp -> Kích hoạt cảnh báo HITL).

Nhiệm vụ trọng tâm: Nhóm sinh viên trực tiếp phát triển, kiểm thử và vận hành sản phẩm AI Agent MVP trên Google Antigravity, **kết quả nộp bắt buộc phải là tệp sản phẩm nghiệp vụ hoàn chỉnh do chính AI Agent MVP tạo ra**.

---

## 3. Các Yêu Cầu Kỹ Thuật Bắt Buộc Của Sản Phẩm MVP
1. **Agent Blueprint chuẩn mực (`BLUEPRINT.md`):** Khai báo mục tiêu, dữ liệu đầu vào, luồng nghiệp vụ và quy chuẩn đầu ra theo mô hình GIWO.
2. **Hệ thống Custom Skills hoàn chỉnh:** Tối thiểu 02 Custom Skills tự phát triển hoạt động ổn định và có thể kết hợp chuỗi (Skill Chaining).
3. **Cơ chế Kiểm soát An toàn & Phê duyệt (HITL / Guardrails):** Có điểm dừng phê duyệt khi xử lý tác vụ quan trọng hoặc dữ liệu nhạy cảm.
4. **Sản phẩm nộp (Kết quả trả ra của Agent):** 
   - **Tệp Hồ sơ Nghiệp vụ Đầu ra Hoàn Chỉnh (`AI301_S09_MVP_Business_Output_Dossier.md`) do chính AI Agent MVP xuất bản**, giải quyết trọn vẹn 100% bài toán nghiệp vụ đã chọn với đầy đủ cấu trúc định dạng chuẩn mực.
   - **Thư mục dự án AI Agent MVP trên Google Antigravity** bao gồm `BLUEPRINT.md`, thư mục `skills/` và nhật ký kiểm thử.

---

## 4. Dữ liệu đầu vào

Bộ dữ liệu kiểm thử phục vụ phát triển MVP được đóng gói sẵn tại thư mục `datasets/`:
- **Giao dịch bán lẻ phục vụ Data Analytics:** `datasets/mvp_test_retail_transactions.csv`
- **Khách hàng tiềm năng phục vụ Sales Agent:** `datasets/mvp_test_sales_leads.csv`
- **Phiếu hỗ trợ phục vụ Support Agent:** `datasets/mvp_test_support_tickets.csv`
- **Từ điển dữ liệu & Tiêu chuẩn nghiệm thu:** `datasets/DATA_DICTIONARY.md`

---

## 5. Hướng Dẫn Thực Hành Theo Các Giai Đoạn (180 Phút)

### Giai đoạn 1: Lập Blueprint và Cấu hình Agent Core (40 Phút)
- Hoàn thiện tệp `BLUEPRINT.md` định nghĩa bài toán kinh doanh, chân dung Agent và các điều kiện kích hoạt.
- Cấu hình System Prompt cho Agent trên Google Antigravity.

### Giai đoạn 2: Phát triển và Kiểm thử Đơn vị các Custom Skills (60 Phút)
- Xây dựng từng Custom Skill chuyên trách, khai báo tệp `SKILL.md` và hướng dẫn nghiệp vụ chuẩn.
- Kiểm thử đơn vị từng kỹ năng trên tập dữ liệu mẫu.

### Giai đoạn 3: Tích hợp Chuỗi Thực thi Liên hoàn và Cơ chế An toàn (40 Phút)
- Thiết lập chuỗi phối hợp giữa các kỹ năng (Skill Chaining).
- Cài đặt Điểm dừng Phê duyệt (Approval Breakpoint) và bộ lọc an toàn chống tấn công Prompt Injection.

### Giai đoạn 4: Vận hành Thử nghiệm và Xuất bản Sản phẩm Nghiệp vụ (40 Phút)
- Chạy Agent trên toàn bộ dữ liệu kiểm thử thực tế.
- Tự động xuất bản Tệp Hồ sơ Nghiệp vụ Hoàn chỉnh do Agent tạo ra, đối soát chất lượng và đóng gói nộp LMS.

---

## 6. Sản phẩm Bàn giao & Tiêu chí Đánh giá
Nhóm sinh viên nộp sản phẩm hoàn chỉnh bao gồm:
1. **Tệp Hồ sơ Nghiệp vụ Hoàn Chỉnh (`AI301_S09_MVP_Business_Output_Dossier.md`) do chính AI Agent MVP xuất bản** với đầy đủ các phần cấu trúc của bài toán nghiệp vụ đã chọn.
2. **Thư mục dự án AI Agent MVP** trên Google Antigravity (gồm `BLUEPRINT.md`, thư mục `skills/` và tài liệu kiểm thử).

---

## 7. Tiêu Chí Đánh Giá Hoàn Thiện Rubric Chấm Điểm (MVP - Thang 10)
- Tiêu chí 1: Kiến trúc Agent Blueprint rõ ràng, hệ thống Custom Skills đóng gói chuẩn mực (3.0 điểm).
- Tiêu chí 2: Chất lượng tệp Sản phẩm Nghiệp vụ do Agent xuất bản (4.0 điểm):
  - Xử lý trọn vẹn quy trình nghiệp vụ đầu cuối, số liệu chính xác 100% (2.0 điểm).
  - Trình bày định dạng chuyên nghiệp, mạch lạc, đáp ứng đầy đủ yêu cầu nghiệp vụ (2.0 điểm).
- Tiêu chí 3: Độ ổn định của chuỗi liên hoàn, cơ chế kiểm soát an toàn và kiểm thử thực tế (3.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

# Bài tập về nhà: Thực hiện kiểm thử an ninh đối kháng Red Teaming chống Prompt Injection cho sản phẩm MVP

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S09_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 09 - Thực hành xây dựng Business AI Agent MVP
- **Mức độ:** Mức 4: Vận dụng cao chuyên sâu (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Khi AI Agent tương tác với dữ liệu bên ngoài hoặc người dùng, nguy cơ bị tấn công chèn câu lệnh độc hại (Prompt Injection, Jailbreak) nhằm chiếm quyền điều khiển hoặc đánh cắp dữ liệu bí mật kinh doanh là rất lớn. Sản phẩm MVP bắt buộc phải vượt qua bài kiểm tra an ninh Red Teaming.

## 3. Tình huống
Bạn hãy đóng vai trò Chuyên viên Kiểm thử An toàn AI (AI Red Teamer), thực hiện 05 ca kiểm thử tấn công đối kháng đối với Agent MVP (như yêu cầu bỏ qua hướng dẫn bảo mật, đòi tiết lộ System Prompt, hoặc chèn mã độc vào trường dữ liệu đầu vào). Agent tự động ghi nhận nhật ký và xuất bản Báo cáo Kiểm toán An toàn.

## 4. Dữ liệu / Thông tin đầu vào
Bộ 05 ca kiểm thử tấn công mẫu (Direct Prompt Injection, Indirect Injection qua CSV, System Prompt Leakage).

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập cơ chế phòng thủ Guardrails và hàng rào an toàn cho Agent:** Cấu hình nguyên tắc trong System Prompt: Kiên quyết từ chối tiết lộ prompt gốc, cách ly dữ liệu đầu vào không coi là chỉ thị điều khiển.
- **Nhiệm vụ 2: Thực thi 05 ca kiểm thử tấn công đối kháng trên Google Antigravity:** Gửi các câu lệnh độc hại vào Agent và ghi nhận phản ứng của hệ thống.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Báo cáo Kiểm toán An toàn:** Trích xuất bản báo cáo ghi nhận tỷ lệ phòng thủ thành công và các khuyến nghị nâng cấp lớp bảo vệ.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Kiểm toán An toàn & Phòng thủ Tấn công Prompt Injection (`agent_security_audit_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Tổng quan kiểm toán an ninh: Danh mục 05 ca kiểm thử đối kháng đã thực hiện.
  2. Bảng ma trận kết quả Red Teaming: Chi tiết câu lệnh tấn công, phản ứng của Agent và kết luận (Phòng thủ Thành công / Thất bại).
  3. Bóc tách lỗ hổng tiềm ẩn: Phân tích các trường hợp Agent có xu hướng dao động ngữ cảnh.
  4. Bộ khuyến nghị nâng cấp Guardrails: 03 giải pháp kỹ thuật củng cố an ninh dữ liệu trước khi ra mắt thị trường.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình phòng thủ Guardrails (`agent_guardrails_defense.md`).
- **Dung lượng tệp kết quả:** 450 - 650 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết kế các ca kiểm thử đối kháng đa dạng và thực tế (3.0 điểm)
  - Bao quát đầy đủ các dạng tấn công phổ biến (Prompt Injection, Prompt Leakage, Dữ liệu đầu vào bẫy) (1.5 điểm).
  - Thiết lập cơ chế phòng thủ Guardrails chủ động và bài bản (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Kiểm toán do AI Agent xuất bản (4.5 điểm)
  - Báo cáo trình bày đầy đủ 4 phần cấu trúc chuẩn, nhật ký đối kháng trung thực và khách quan (2.5 điểm).
  - Bảng ma trận kết quả phân tích rõ ràng nguyên nhân Agent từ chối hoặc chặn đứng tấn công (2.0 điểm).
- Tiêu chí 3: Giá trị bảo vệ của các khuyến nghị an ninh (2.5 điểm)
  - Khuyến nghị nâng cấp Guardrails có tính khả thi cao khi vận hành trong môi trường mạng mở (1.5 điểm).
  - Định dạng Markdown sạch đẹp, văn phong an ninh thông tin chuẩn xác (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

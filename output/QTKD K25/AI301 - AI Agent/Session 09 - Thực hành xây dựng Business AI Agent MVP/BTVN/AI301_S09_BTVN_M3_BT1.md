# Bài tập về nhà: Tích hợp chuỗi thực thi liên hoàn (Skill Chaining) và cơ chế Human-in-the-loop cho sản phẩm MVP

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S09_BTVN_M3_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 09 - Thực hành xây dựng Business AI Agent MVP
- **Mức độ:** Mức 3: Vận dụng cao (VDC) - Bloom Level 4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Một AI Agent MVP chỉ thực sự mang lại giá trị khi có thể xâu chuỗi nhiều kỹ năng chuyên biệt thành một quy trình tự động liền mạch (Skill Chaining), đồng thời có cơ chế Human-in-the-loop (HITL) để con người phê duyệt tại các điểm rủi ro cao.

## 3. Tình huống
Bạn hãy thiết lập chuỗi thực thi liên hoàn kết hợp các Custom Skills đã phát triển trên Google Antigravity, cài đặt Điểm dừng Phê duyệt (Approval Breakpoint) trước bước gửi kết quả cuối cùng, sau đó yêu cầu Agent xuất bản Hồ sơ Quy trình Nghiệp vụ Tự chủ Đầu cuối.

## 4. Dữ liệu / Thông tin đầu vào
Bộ dữ liệu kiểm thử tại thư mục `datasets/` và kịch bản phê duyệt HITL theo quy chuẩn doanh nghiệp.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập chuỗi phối hợp giữa các kỹ năng (Skill Chaining):** Cấu hình luồng thực thi: Kết quả xử lý của Kỹ năng 1 tự động chuyển làm dữ liệu đầu vào cho Kỹ năng 2.
- **Nhiệm vụ 2: Cài đặt Điểm dừng Phê duyệt (Approval Breakpoint) cho Agent:** Thiết lập điều kiện ngắt luồng: Yêu cầu con người xác nhận trước khi Agent đưa ra đề xuất cam kết chi phí hoặc gửi thông điệp.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Hồ sơ Quy trình Nghiệp vụ:** Vận hành toàn bộ chuỗi trên dữ liệu thực tế và trích xuất hồ sơ ghi nhận kết quả xử lý qua từng chặng và biên bản phê duyệt.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Hồ sơ Quy trình Nghiệp vụ Tự chủ Đầu cuối (`end_to_end_workflow_execution_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Sơ đồ chuỗi thực thi liên hoàn (Skill Chaining): Mô tả dòng chảy dữ liệu qua từng kỹ năng.
  2. Bảng kết quả xử lý nghiệp vụ qua từng bước (Dữ liệu đầu vào -> Kết quả trung gian Chặng 1 -> Kết quả Chặng 2).
  3. Biên bản phê duyệt của con người (HITL Log): Ghi nhận lý do kích hoạt điểm dừng và thao tác phê duyệt của người dùng.
  4. Sản phẩm nghiệp vụ cuối cùng đã qua phê duyệt: Bản chào hàng, báo cáo phân tích hoặc giải pháp hỗ trợ hoàn chỉnh.
- **Tệp cấu hình đính kèm:** 01 Tệp cấu hình chuỗi liên hoàn và kịch bản HITL (`workflow_chaining_config.md`).
- **Dung lượng tệp kết quả:** 450 - 600 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết lập chuỗi Skill Chaining mượt mà và cơ chế HITL an toàn (3.0 điểm)
  - Dữ liệu chuyển giao giữa các kỹ năng chính xác, không bị thất thoát ngữ cảnh (1.5 điểm).
  - Điểm dừng phê duyệt kích hoạt đúng điều kiện nghiệp vụ quy định (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Hồ sơ Quy trình do AI Agent xuất bản (4.5 điểm)
  - Hồ sơ có đủ 4 phần cấu trúc chuẩn, minh chứng rõ ràng từng chặng thực thi (2.5 điểm).
  - Sản phẩm nghiệp vụ cuối cùng hoàn chỉnh, chính xác 100%, sẵn sàng bàn giao (2.0 điểm).
- Tiêu chí 3: Giá trị kiểm soát rủi ro của cơ chế Human-in-the-loop (2.5 điểm)
  - Biên bản phê duyệt HITL thể hiện rõ tính an toàn khi đưa Agent vào môi trường doanh nghiệp (1.5 điểm).
  - Định dạng Markdown chuyên nghiệp, trình bày chuẩn mực (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

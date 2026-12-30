# Bài tập về nhà: Thiết lập hàng rào an toàn kiểm soát trích dẫn nguồn dữ liệu minh bạch (Fact Citation)

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S04_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 04 - Thực hành xây dựng Business Development Research Agent
- **Mức độ:** Mức 4: Đánh giá & Sáng tạo - Bloom Level 5-6
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm 2 sinh viên

## 2. Bối cảnh
FPT CyberGuard yêu cầu mọi báo cáo nghiên cứu trình Hội đồng Quản trị phải có độ tin cậy tuyệt đối, không chấp nhận bất kỳ con số nào do mô hình AI tự bịa đặt.

## 3. Tình huống
Bạn được giao thiết kế một cơ chế kiểm định nguồn trích dẫn học thuật và dữ liệu số (Fact-Citation Guardrail) tích hợp trực tiếp vào BizDev Research Agent trên Google Antigravity. Nếu AI Agent đưa ra con số quy mô thị trường mà không kèm trích dẫn văn bản chính phủ hoặc báo cáo tài chính kiểm toán, hệ thống sẽ tự động chặn xuất bản.

## 4. Dữ liệu / Thông tin đầu vào
Quy tắc trích dẫn bắt buộc: Mọi số liệu tỷ lệ phần trăm hoặc giá trị tiền tệ phải đính kèm: [Tên tổ chức phát hành, Tên báo cáo, Năm công bố, Trang tham chiếu].

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết kế bộ quy tắc Guardrails:** Soạn thảo các chỉ dẫn khắt khe trong `instructions.md` và quy tắc kiểm tra định dạng trích dẫn.
- **Nhiệm vụ 2: Thiết lập Kịch bản Prompting Kiểm định Nguồn Trích dẫn:** Viết prompt yêu cầu Agent rà soát báo cáo, phát hiện các câu chứa số liệu nhưng thiếu mã trích dẫn nguồn uy tín.
- **Nhiệm vụ 3: Thử nghiệm bẫy lỗi và kiểm chứng kết quả:** Thử đưa một đoạn văn bản chứa số liệu ảo giác và quan sát hệ thống giương cờ cảnh báo đỏ.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Kiểm toán Trích dẫn Markdown (.md).
- Dung lượng: 450 - 600 từ.
- Kèm bảng quy tắc đối chiếu nguồn dữ liệu và kết quả chạy thử nghiệm.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết kế quy tắc kiểm soát nguồn trích dẫn chặt chẽ (3.5 điểm).
 - Bộ quy tắc rõ ràng, tiêu chuẩn hóa theo thông lệ quốc tế (2.0 điểm).
 - Ngăn ngừa triệt để hiện tượng trích dẫn nguồn giả mạo của AI (1.5 điểm).
- Tiêu chí 2: Công cụ tính toán tự động kiểm định nguồn tự động hoạt động mượt mà (3.5 điểm).
 - Quy tắc nhận diện và đối chiếu bắt trọn mọi số liệu trong báo cáo (2.0 điểm).
 - Đưa ra danh sách chi tiết các câu vi phạm quy chuẩn trích dẫn (1.5 điểm).
- Tiêu chí 3: Kết quả thử nghiệm bẫy lỗi và giá trị thực tế (3.0 điểm).
 - Chặn đứng 100% các câu văn ảo giác không có căn cứ (1.5 điểm).
 - Nâng cao tính chuyên nghiệp và độ uy tín của tài liệu doanh nghiệp (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

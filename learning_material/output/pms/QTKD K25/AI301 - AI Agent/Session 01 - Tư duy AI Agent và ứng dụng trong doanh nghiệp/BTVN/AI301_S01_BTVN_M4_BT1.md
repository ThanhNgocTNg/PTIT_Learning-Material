# Bài tập về nhà: Thiết kế cấu trúc 4 thành phần và quy tắc an toàn cho AI Agent tại FPT Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S01_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 01 - Tư duy AI Agent và ứng dụng trong doanh nghiệp
- **Mức độ:** Mức 4: Đánh giá & Sáng tạo - Bloom Level 4-5
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm 2 sinh viên

## 2. Bối cảnh
FPT Telecom muốn mở rộng việc ứng dụng AI Agent sang mảng chăm sóc khách hàng hiện hữu: hỗ trợ giải đáp thắc mắc cước phí hàng tháng và đề xuất gia hạn hợp đồng Internet.

## 3. Tình huống
Để hệ thống vận hành ổn định, tiết kiệm chi phí và không bao giờ tính nhầm tiền cước của khách hàng, Ban Giám đốc yêu cầu bạn thiết kế cấu trúc 4 thành phần cốt lõi và bộ 4 quy tắc vận hành an toàn cho AI Agent này.

## 4. Dữ liệu / Thông tin đầu vào
Quy trình nghiệp vụ: Khách hàng hỏi cước phí -> AI Agent tra cứu lịch sử đóng cước -> Kiểm tra ưu đãi gia hạn -> Tính số tiền cần thanh toán -> Soạn câu trả lời rõ ràng cho khách hàng.
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Xác định vai trò của 4 thành phần cốt lõi:** Mô tả cụ thể chức năng của Bộ não điều phối (LLM Core), Bộ nhớ thông tin (Memory), Kỹ năng nghiệp vụ (Agent Skills) và Môi trường thực thi trong bài toán tra cứu cước và gia hạn.
- **Nhiệm vụ 2: Giải thích lợi ích của việc tách thành Kỹ năng nghiệp vụ (Agent Skills):** Phân tích tại sao nên đóng gói quy trình tính cước và gia hạn thành các Kỹ năng riêng thay vì dồn toàn bộ bảng giá vào một câu lệnh dài.
- **Nhiệm vụ 3: Thiết lập 4 quy tắc vận hành an toàn:** Áp dụng 4 quy tắc sống còn (Không để AI tự tính nhẩm số tiền, Bước con người kiểm duyệt, Phòng chống chèn câu lệnh giả mạo, Lưu nhật ký hoạt động) vào tình huống thực tế tại FPT Telecom.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo định dạng Markdown (`.md`).
- Dung lượng: Khoảng 450 - 600 từ.
- Nội dung trình bày rõ ràng, ngôn ngữ tự nhiên, bám sát quy trình nghiệp vụ và lý thuyết bài học.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Mô tả chính xác nguyên lý và vai trò của 4 thành phần AI Agent (3.5 điểm).
 - Giải thích rõ nhiệm vụ của từng thành phần trong bài toán chăm sóc khách hàng (2.0 điểm).
 - Phân biệt đúng Bộ nhớ ngắn hạn và Bộ nhớ dài hạn (1.5 điểm).
- Tiêu chí 2: Lập luận thuyết phục về hiệu quả của việc đóng gói Kỹ năng (3.0 điểm).
 - So sánh rõ sự khác biệt về chi phí và độ chính xác so với câu lệnh gộp chung (3.0 điểm).
- Tiêu chí 3: Vận dụng đầy đủ 4 quy tắc an toàn vào nghiệp vụ thực tế (3.5 điểm).
 - Nêu rõ cách áp dụng từng quy tắc để bảo vệ dữ liệu và doanh thu (3.5 điểm).

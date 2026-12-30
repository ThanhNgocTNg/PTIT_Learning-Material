# Bài tập về nhà: Phân tích bài toán theo khung GIWO và chia nhỏ công việc tại FPT Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S01_BTVN_M3_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 01 - Tư duy AI Agent và ứng dụng trong doanh nghiệp
- **Mức độ:** Mức 3: Phân tích & Tích hợp - Bloom Level 4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Mỗi ngày website của FPT Telecom ghi nhận hàng trăm khách hàng cá nhân và hộ gia đình chọn gói cước Internet nhưng bỏ dở ở bước nhập địa chỉ lắp đặt hoặc bước thanh toán.

## 3. Tình huống
Trước đây, đội ngũ từng thử dùng một câu lệnh gộp chung quá dài (Monolithic Prompt) để yêu cầu AI xử lý toàn bộ danh sách đơn bỏ dở, dẫn đến việc AI thường xuyên nhầm lẫn chính sách khuyến mãi và tự ý hứa giảm giá vượt mức quy định. Bạn cần áp dụng khung GIWO và phương pháp chia nhỏ công việc để thiết kế lại quy trình này.

## 4. Dữ liệu / Thông tin đầu vào
Quy định kinh doanh: Chỉ áp dụng mã giảm giá tối đa 10% phí lắp đặt cho khu vực còn cổng cáp quang; nếu khu vực hết cổng cáp quang thì tư vấn sang gói Internet không dây 5G FWA; không gửi tin nhắn chăm sóc từ 22:00 đến 07:30 sáng.
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Xác định 4 thành phần khung GIWO:** Trình bày rõ Mục tiêu (Goal), Đầu vào (Inputs), Quy trình (Workflow) và Đầu ra (Outputs) của bài toán phục hồi đơn đăng ký bỏ dở.
- **Nhiệm vụ 2: Lựa chọn mô hình chia nhỏ công việc phù hợp:** So sánh và giải thích cách kết hợp Mô hình Chuỗi tuần tự và Mô hình Rẽ nhánh theo điều kiện (còn cổng cáp quang vs hết cổng cáp quang) để xử lý từng hồ sơ.
- **Nhiệm vụ 3: Lập Bản thiết kế AI Agent (BLUEPRINT.md) cơ bản:** Viết bản thiết kế tóm tắt theo quy trình chung 4 bước, nêu rõ các quy tắc giới hạn an toàn để không vi phạm mức trần giảm giá 10%.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo định dạng Markdown (`.md`).
- Dung lượng: Khoảng 450 - 600 từ.
- Nội dung trình bày rõ ràng, ngôn ngữ tự nhiên, bám sát quy trình nghiệp vụ và lý thuyết bài học.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Phân tích đầy đủ và rõ ràng 4 thành phần GIWO (3.5 điểm).
 - Mục tiêu cụ thể, đo lường được; liệt kê đúng dữ liệu đầu vào và đầu ra (2.0 điểm).
 - Các bước quy trình ngắn gọn, mạch lạc (1.5 điểm).
- Tiêu chí 2: Chia nhỏ công việc và điều kiện rẽ nhánh hợp lý (3.5 điểm).
 - Phân tách rõ 4 bước tuần tự từ lọc đơn đến soạn tin nhắn (2.0 điểm).
 - Xử lý đúng 2 nhánh điều kiện hạ tầng mạng (1.5 điểm).
- Tiêu chí 3: Hoàn thiện Bản thiết kế và quy tắc giới hạn an toàn (3.0 điểm).
 - Trình bày đúng bố cục Bản thiết kế AI Agent (1.5 điểm).
 - Thiết lập chặt chẽ quy tắc trần ưu đãi 10% và khung giờ gửi tin (1.5 điểm).

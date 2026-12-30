# Nhật ký Hội thoại Lỗi & Quy chế Thiết kế `System Instructions` 4 Khối — SwiftPost (`S06 Practice Pack`)

> *Tình huống mô phỏng học tập tại doanh nghiệp giao vận giả định SwiftPost.*

## 1. Quy tắc Nghiệp vụ Chuẩn dùng cho Thiết kế Chatbot Hỗ trợ Giao vận SwiftPost
- **Ba nhóm người dùng chuẩn hóa tên nhãn xuyên suốt:** `Chủ shop mới`, `Đối tác VIP`, `Người nhận cuối`.
- **Thứ tự quy trình xử lý chuẩn 4 bước (Thống nhất giữa Bài 6.1, 6.2 và 6.3):**
  1. **Bước 1 — Tiếp nhận & Kiểm tra ranh giới thẩm quyền:** Nhận diện ý định ngay từ đầu; nếu thuộc nhóm *khiếu nại bồi thường hư hỏng, tranh chấp lệch tiền COD hoặc câu hỏi ngoài ngành vận chuyển* thì **dừng tự xử lý, hướng dẫn tạo phiếu và chuyển tiếp nhân sự chuyên trách ngay**.
  2. **Bước 2 — Kiểm tra đủ thông số đầu vào:** Với yêu cầu hỏi cước/thời gian giao trong phạm vi, kiểm tra đủ Tuyến gửi – nhận, Khối lượng cân thực tế và Kích thước 3 chiều (nếu thiếu thông số nào phải hỏi lại lịch sự, không tự đoán).
  3. **Bước 3 — Tra cứu biểu phí chuẩn (Không bắt LLM tự tính nhẩm số học):** Trong môi trường thực tế, phép tính trọng lượng quy đổi `(Dài × Rộng × Cao) / 6000` và phép nhân tiền cước phải do **công cụ bảng tính Google Sheets hoặc hàm tính cước hệ thống** thực hiện sẵn (`Sheets_Chargeable_Weight_Kg`); LLM chỉ giải thích nguyên tắc quy đổi và tra đúng bậc giá tương ứng trong bảng dữ liệu được cung cấp.
  4. **Bước 4 — Xuất phản hồi chuẩn định dạng:** Gọn dưới `120 từ`, nêu rõ khung thời gian dự kiến theo SLA tuyến (không hứa giờ giao tuyệt đối từng phút).

## 2. Bài học Thực tế Quốc tế Có Thật: Vụ kiện Chatbot của Hãng Hàng không Air Canada (2024)
- Năm 2024, tại vụ án dân sự công khai *Moffatt v. Air Canada* (Tòa án Giải quyết Tranh chấp Dân sự British Columbia, Canada), chatbot trên trang web của Air Canada đã tự sinh ra thông tin sai lệch rằng hành khách có thể mua vé nguyên giá trước rồi nộp đơn xin hoàn tiền ưu đãi tang lễ trong vòng 90 ngày sau chuyến bay (trái ngược quy chế thật trên trang web hãng). Tòa án bác bỏ lập luận của hãng cho rằng *"chatbot là thực thể riêng biệt"* và buộc hãng phải bồi thường thiệt hại cho hành khách. Đây là bài học kinh điển về lý do mọi chatbot doanh nghiệp bắt buộc phải có **Khối 4 – Rào chắn an toàn cấm tự cam kết chính sách tài chính**.

*Ghi chú: SwiftPost và bộ dữ liệu đi kèm là giả định phục vụ học tập; riêng vụ việc Moffatt v. Air Canada (2024) là án lệ thực tế công khai.*

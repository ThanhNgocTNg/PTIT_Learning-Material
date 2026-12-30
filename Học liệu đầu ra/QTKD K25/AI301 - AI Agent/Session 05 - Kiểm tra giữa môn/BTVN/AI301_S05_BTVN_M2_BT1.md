# Bài tập về nhà: Tinh chỉnh chỉ thị Instructions và xử lý ngoại lệ trong tính toán Lead Score

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S05_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 05 - Kiểm tra giữa môn
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Bloom Level 3-4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
FPT SmartRetail phát hiện trong bài thi giữa kỳ một số sinh viên gặp lỗi khi khách hàng nhập số tiền ngân sách bằng chữ (ví dụ: 'nửa tỷ đồng') thay vì nhập số.

## 3. Tình huống
Bạn được yêu cầu nâng cấp công cụ tính toán tự động tính điểm Lead Score để có khả năng chuẩn hóa tự động các định dạng số tiền bằng ngôn ngữ tự nhiên thành giá trị số nguyên VNĐ và bắt lỗi ngoại lệ khi khách hàng nhập dữ liệu không hợp lệ.

## 4. Dữ liệu / Thông tin đầu vào
Các biến thể dữ liệu ngân sách thực tế: '500tr', '1.5 tỷ', 'hai trăm triệu', 'chưa có tiền', 'thương lượng sau', null.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập Quy chuẩn Làm sạch Tiền tệ qua Prompting:** Viết kịch bản prompt hướng dẫn Agent nhận dạng và chuẩn hóa các cách viết tắt ('tr', 'tỷ', 'k') thành số nguyên hợp lệ.
- **Nhiệm vụ 2: Thiết lập cơ chế bắt lỗi Try - Except:** Đảm bảo khi gặp dữ liệu không thể chuyển đổi ('chưa có tiền', 'thương lượng'), hàm không bị crash mà gán điểm ngân sách bằng 0 và gắn cờ cảnh báo.
- **Nhiệm vụ 3: Kiểm thử với bộ dữ liệu hỗn hợp:** Chạy thử nghiệm trên 6 trường hợp dữ liệu ngân sách phức tạp nêu trên.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Kỹ thuật Markdown (.md).
- Dung lượng: 350 - 500 từ.
- Kèm bảng quy tắc xử lý ngoại lệ và kết quả thực hiện.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Hàm chuyển đổi tiền tệ hoạt động thông minh và chuẩn xác (4.0 điểm).
 - Xử lý được tất cả các cách viết tắt thông dụng trong tiếng Việt (2.0 điểm).
 - Quy tắc nhận diện và bóc tách dữ liệu chặt chẽ, tối ưu (2.0 điểm).
- Tiêu chí 2: Cơ chế bắt lỗi ngoại lệ kiên cường (3.0 điểm).
 - Quy trình xử lý không bị dừng đột ngột khi gặp dữ liệu rác (1.5 điểm).
 - Trả về mã lỗi có cấu trúc giúp Agent hiểu được ngữ cảnh (1.5 điểm).
- Tiêu chí 3: Kết quả kiểm thử bộ dữ liệu hỗn hợp đạt 100% (3.0 điểm).
 - Xử lý thành công cả 6 trường hợp dữ liệu biên phức tạp (1.5 điểm).
 - Tài liệu giải thích quy trình xử lý rõ ràng, mạch lạc (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

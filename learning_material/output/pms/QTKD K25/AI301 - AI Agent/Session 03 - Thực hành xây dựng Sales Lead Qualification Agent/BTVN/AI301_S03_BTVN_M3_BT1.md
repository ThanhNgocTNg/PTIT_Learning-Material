# Bài tập về nhà: Xây dựng Custom Skill 'sales_followup' soạn thảo thông điệp tiếp cận cá nhân hóa

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S03_BTVN_M3_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 03 - Thực hành xây dựng Sales Lead Qualification Agent
- **Mức độ:** Mức 3: Phân tích & Tích hợp - Bloom Level 4
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm 2 sinh viên

## 2. Bối cảnh
FPT SmartBiz muốn nâng cao tỷ lệ phản hồi email chào hàng từ mức 8% lên trên 25% bằng các thông điệp siêu cá nhân hóa đánh trúng nỗi đau quản trị.

## 3. Tình huống
Bạn được yêu cầu phát triển Custom Skill `sales_followup` tự động kết nối với đầu ra của Skill phân loại Lead để soạn thảo 3 mẫu email tiếp cận tương ứng với 3 phân khúc: Hot Lead (Mời hẹn Demo 1:1), Tặng tài liệu Case Study ngành (Warm Lead), và Cung cấp tài nguyên dùng thử miễn phí (Disqualified).

## 4. Dữ liệu / Thông tin đầu vào
Hồ sơ Lead điển hình: Tổng Giám đốc chuỗi 25 nhà hàng ăn uống tại TP.HCM, đang gặp khó khăn trong việc kiểm soát thất thoát nguyên vật liệu tươi sống, ngân sách 150 triệu.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Xây dựng cấu trúc Custom Skill:** Hoàn thiện `SKILL.md`, tài liệu chỉ dẫn phong cách viết (Tone of Voice) và các mẫu khung sườn email.
- **Nhiệm vụ 2: Thiết lập quy tắc cá nhân hóa động:** Hướng dẫn AI Agent cách trích xuất ngành nghề, chức danh và nỗi đau nghiệp vụ để đưa vào tiêu đề và nội dung thư.
- **Nhiệm vụ 3: Soạn thảo 3 bức thư thực tế:** Chạy Agent để sinh 3 bức thư hoàn chỉnh cho 3 Lead thuộc 3 phân khúc khác nhau.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Markdown (.md).
- Dung lượng: 400 - 550 từ.
- Kèm cấu trúc Skill và toàn văn 3 bức thư tiếp cận.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Cấu trúc Custom Skill chuẩn mực và chuyên nghiệp (3.0 điểm).
 - Đầy đủ SKILL.md, quy định rõ ràng giọng văn chuyên gia tư vấn (1.5 điểm).
 - Hàng rào an toàn không cam kết giảm giá sai thẩm quyền (1.5 điểm).
- Tiêu chí 2: Quy tắc cá nhân hóa sâu sắc và tự nhiên (3.5 điểm).
 - Trích xuất chuẩn xác nỗi đau ngành F&B và bài toán thất thoát (2.0 điểm).
 - Tiêu đề thư hấp dẫn, kích thích tỷ lệ mở thư cao (1.5 điểm).
- Tiêu chí 3: Chất lượng 3 bức thư đầu ra xuất sắc (3.5 điểm).
 - Văn phong trang trọng, đúng mực, truyền tải thông điệp giá trị (2.0 điểm).
 - Lời kêu gọi hành động (Call-to-Action) rõ ràng, cụ thể (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

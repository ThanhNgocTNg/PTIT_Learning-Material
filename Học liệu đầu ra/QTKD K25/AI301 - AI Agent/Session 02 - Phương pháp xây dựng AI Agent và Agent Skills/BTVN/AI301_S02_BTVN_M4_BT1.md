# Bài tập về nhà: Thiết kế chuỗi kết hợp kỹ năng (Skill Chaining) bán hàng tại VinFast

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S02_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 02 - Phương pháp xây dựng AI Agent và Agent Skills
- **Mức độ:** Mức 4: Đánh giá & Sáng tạo - Bloom Level 5-6
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm 2 sinh viên

## 2. Bối cảnh
VinFast Showroom hướng tới trải nghiệm khách hàng siêu cá nhân hóa, nơi mọi câu hỏi của khách hàng được giải quyết tức thì qua một chuỗi giá trị tự động.

## 3. Tình huống
Bạn được giao thiết kế quy trình kết hợp kỹ năng (Skill Chaining & Composition) phối hợp 3 Custom Skills độc lập: `lead_scoring` (Đánh giá tiềm năng) -> `ev_tco_calculator` (So sánh tổng chi phí sở hữu với xe xăng) -> `sales_quote_generator` (Soạn bản chào giá và thư mời lái thử).

## 4. Dữ liệu / Thông tin đầu vào
Khách hàng doanh nghiệp vận tải chạy 50.000 km/năm. Đang dùng xe xăng tiêu thụ 9 lít/100km (giá xăng 23.000đ/lít). Cân nhắc chuyển sang 10 xe điện VF 8 (tiêu thụ 19 kWh/100km, giá điện 3.200đ/kWh).

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết kế giao thức chuyển giao dữ liệu (Hand-off Protocol):** Định nghĩa Bảng thông tin chuẩn dữ liệu truyền giữa 3 mắt xích AI Agent.
- **Nhiệm vụ 2: Mô phỏng chuỗi thực thi tự chủ:** Diễn giải cách Agent tự động gọi tuần tự 3 kỹ năng để giải quyết trọn vẹn bài toán của khách hàng.
- **Nhiệm vụ 3: Đánh giá hiệu quả kinh tế:** Tính toán tổng số tiền tiết kiệm nhiên liệu trong 5 năm cho doanh nghiệp vận tải và xuất bản thảo đề xuất bán hàng.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Bản Thiết kế Tích hợp Markdown (.md).
- Dung lượng: 450 - 600 từ.
- Kèm sơ đồ chuỗi Skills và bản thảo chào giá mẫu.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết kế giao thức Hand-off Cấu trúc thông tin chuẩn chặt chẽ (3.0 điểm).
 - Các trường dữ liệu định lượng rõ ràng, không bị thất thoát thông tin (1.5 điểm).
 - Tính tương thích cao giữa các module kỹ năng độc lập (1.5 điểm).
- Tiêu chí 2: Mô phỏng chuỗi thực thi liên hoàn tự chủ (3.5 điểm).
 - Phối hợp mượt mà giữa suy luận LLM và công cụ tính toán số học (2.0 điểm).
 - Xử lý được các tình huống phát sinh ngoại lệ giữa chừng (1.5 điểm).
- Tiêu chí 3: Phân tích bài toán kinh tế và bản chào giá chuyên nghiệp (3.5 điểm).
 - Tính đúng số tiền tiết kiệm nhiên liệu hàng trăm triệu đồng (2.0 điểm).
 - Thư chào hàng cá nhân hóa, thuyết phục và truyền cảm hứng lối sống xanh (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

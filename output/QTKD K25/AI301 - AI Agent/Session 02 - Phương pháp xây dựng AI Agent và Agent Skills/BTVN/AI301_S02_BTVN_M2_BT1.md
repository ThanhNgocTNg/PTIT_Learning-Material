# Bài tập về nhà: Bóc tách cấu trúc 4 thành phần của Agent Skill tại VinFast

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S02_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 02 - Phương pháp xây dựng AI Agent và Agent Skills
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Bloom Level 3-4
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
VinFast chuẩn hóa toàn bộ hệ sinh thái kỹ năng AI Agent theo tiêu chuẩn Agent Skills Standard nhằm tối ưu hóa chi phí token và quản trị tri thức tập trung.

## 3. Tình huống
Bạn được yêu cầu đóng gói một Custom Skill có tên `ev_charging_adviser` giúp khách hàng tìm kiếm trạm sạc tương thích và tính thời gian sạc đầy pin. Bạn phải bóc tách và hoàn thiện đầy đủ 4 thành phần: SKILL.md, instructions, references, và scripts.

## 4. Dữ liệu / Thông tin đầu vào
Thông số pin xe điện: Dung lượng 87.7 kWh, cổng sạc chuẩn CCS1/NACS, công suất sạc tốc độ cao DC 250 kW (sạc từ 10% đến 70% trong 24 phút), sạc chậm AC tại nhà 11 kW.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Soạn thảo tệp hướng dẫn SKILL.md với thông tin khai báo kỹ năng chuẩn:** Đầy đủ name, description, triggers phục vụ cơ chế nạp động.
- **Nhiệm vụ 2: Xây dựng tệp tài liệu trong references/ và instructions.md:** Cung cấp thông số trạm sạc và quy trình hướng dẫn khách hàng an toàn.
- **Nhiệm vụ 3: Soạn thảo Kịch bản Prompting điều khiển Kỹ năng trên Google Antigravity:** Viết prompt chi tiết yêu cầu Agent nạp dữ liệu trạm sạc, tính thời gian sạc ước tính và xuất bảng khuyến nghị cho khách hàng.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Markdown (.md) trình bày cấu trúc thư mục và nội dung hướng dẫn của Kỹ năng.
- Dung lượng: 350 - 500 từ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Soạn thảo tệp hướng dẫn SKILL.md và thông tin khai báo kỹ năng chuẩn xác (3.0 điểm).
 - Metadata rõ ràng, mô tả súc tích, triggers kích hoạt nhạy bén (1.5 điểm).
 - Tuân thủ đúng chuẩn định dạng Google Antigravity (1.5 điểm).
- Tiêu chí 2: Tổ chức references và hướng dẫn quy trình chi tiết (3.5 điểm).
 - Dữ liệu trạm sạc chuẩn hóa dưới dạng bảng Markdown/CSV (1.5 điểm).
 - Hướng dẫn quy trình nghiệp vụ rõ ràng, an toàn (2.0 điểm).
- Tiêu chí 3: Soạn thảo Kịch bản Prompting & Kiểm thử Nghiệp vụ (3.5 điểm).
 - Kịch bản câu lệnh chi tiết, công thức tính thời gian sạc chuẩn xác (2.0 điểm).
 - Có cơ chế kiểm tra tham số đầu vào và bắt lỗi ngoại lệ (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

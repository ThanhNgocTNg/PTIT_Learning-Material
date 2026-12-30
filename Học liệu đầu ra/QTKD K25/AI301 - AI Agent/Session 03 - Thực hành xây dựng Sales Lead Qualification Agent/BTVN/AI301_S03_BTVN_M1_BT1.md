# Bài tập về nhà: Cấu hình bộ quy tắc chấm điểm Lead Scoring theo khung BANT tại FPT SmartBiz

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S03_BTVN_M1_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 03 - Thực hành xây dựng Sales Lead Qualification Agent
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
FPT SmartBiz cung cấp các giải pháp phần mềm quản trị doanh nghiệp (ERP, CRM, HRM) cho khối khách hàng vừa và lớn tại Việt Nam.

## 3. Tình huống
Để giảm tải thời gian sàng lọc thông tin ban đầu, bạn được giao cấu hình bộ quy tắc chấm điểm Lead Score tự động theo khung BANT cho Sales Lead Qualification Agent trên Google Antigravity.

## 4. Dữ liệu / Thông tin đầu vào
Bộ tiêu chí chấm điểm BANT thang 100: Ngân sách (Budget >= 200tr: 30đ; 50-200tr: 20đ; < 50tr: 5đ); Quyền hạn (C-Level/Chủ tịch: 30đ; Trưởng phòng: 20đ; Nhân viên: 5đ); Nhu cầu (Nhu cầu cấp bách/rõ ràng: 20đ; Đang tìm hiểu: 10đ); Thời gian (Triển khai trong 1 tháng: 20đ; 3 tháng: 10đ; Chưa rõ: 0đ).

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Xây dựng tệp ma trận điểm số:** Định dạng ma trận tiêu chí chấm điểm dưới dạng bảng tiêu chí chuẩn trong thư mục references.
- **Nhiệm vụ 2: Thiết lập Kịch bản Prompting Chấm điểm BANT:** Viết prompt yêu cầu Agent nhận thông tin một Lead và tính tổng điểm kèm nhận xét chi tiết từng tiêu chí.
- **Nhiệm vụ 3: Chạy thử nghiệm trên 3 Leads mẫu:** Chấm điểm thực tế 3 trường hợp khách hàng khác nhau và đánh giá mức độ hợp lý.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Markdown (.md).
- Dung lượng: 450 - 600 từ.
- Kèm bảng quy tắc chấm điểm và kết quả phân loại 3 khách hàng mẫu.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết kế ma trận tiêu chí BANT chuẩn hóa (3.0 điểm).
 - Phân bổ trọng số điểm hợp lý, phản ánh đúng thực tế bán hàng B2B (1.5 điểm).
 - Cấu trúc bảng tiêu chí rõ ràng, dễ bảo trì nâng cấp (1.5 điểm).
- Tiêu chí 2: Công cụ tính toán tự động tính toán số học chuẩn xác 100% (4.0 điểm).
 - Xử lý được các điều kiện rẽ nhánh và tính điểm đúng từng tiêu chí (2.0 điểm).
 - Trả về bảng kết quả có cấu trúc đầy đủ nhận xét (2.0 điểm).
- Tiêu chí 3: Thử nghiệm thực tế và đánh giá kết quả (3.0 điểm).
 - Chấm điểm chính xác 3 Leads mẫu không có sai số (1.5 điểm).
 - Nhận xét nghiệp vụ sắc sảo về mức độ tiềm năng của từng Lead (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

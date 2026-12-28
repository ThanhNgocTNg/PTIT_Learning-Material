# Bài tập về nhà: Thiết lập cơ chế Điểm dừng Phê duyệt (Approval Breakpoint) kiểm soát chiết khấu

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S05_BTVN_M4_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 05 - Kiểm tra giữa môn
- **Mức độ:** Mức 4: Đánh giá & Sáng tạo - Bloom Level 5-6
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm 2 sinh viên

## 2. Bối cảnh
Viettel Solutions kiểm soát nghiêm ngặt biên lợi nhuận của từng dự án; mọi mức chiết khấu giá thầu trên 10% bắt buộc phải có sự phê duyệt bằng văn bản của Giám đốc Khối.

## 3. Tình huống
Bạn được giao cấu hình cơ chế Điểm dừng Phê duyệt (Approval Breakpoint) thuộc mô hình Human-in-the-loop trên Google Antigravity cho AI Agent chào giá. Khi AI Agent tính toán thấy cần chiết khấu 15% để cạnh tranh, hệ thống phải tự động đóng băng luồng gửi thư, tạo phiếu xin ý kiến trên giao diện và chờ con người bấm nút phê duyệt.

## 4. Dữ liệu / Thông tin đầu vào
Quy chế thẩm quyền phê duyệt chiết khấu: Dưới 5%: AI Agent tự động quyết định; Từ 5% - 10%: Trưởng phòng Kinh doanh duyệt; Trên 10%: Giám đốc Khối duyệt.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết kế thuật toán phân luồng phê duyệt:** Mô tả logic điều kiện rẽ nhánh theo thẩm quyền phân cấp trong `instructions.md`.
- **Nhiệm vụ 2: Thiết kế giao diện Phiếu Xin Phê Duyệt (Approval Request):** Định dạng phiếu hiển thị trên Antigravity gồm: Tên khách hàng, Mức giá gốc, Mức chiết khấu đề xuất, Biên lợi nhuận còn lại và Lý do cạnh tranh.
- **Nhiệm vụ 3: Giả lập 2 kịch bản (Đồng ý & Từ chối điều chỉnh):** Mô phỏng phản ứng của AI Agent khi con người bấm 'Phê duyệt' hoặc bấm 'Từ chối, yêu cầu giảm chiết khấu về 8%'.

## 6. Yêu cầu sản phẩm đầu ra
- Định dạng: 01 Báo cáo Thiết kế Cơ chế Phê duyệt Markdown (.md).
- Dung lượng: 450 - 600 từ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thuật toán phân luồng phê duyệt chuẩn xác theo quy chế (3.5 điểm).
 - Logic rẽ nhánh chặt chẽ, không có kẽ hở vượt quyền (2.0 điểm).
 - Phân định rõ ràng trách nhiệm của từng cấp quản lý (1.5 điểm).
- Tiêu chí 2: Thiết kế Phiếu Yêu cầu Phê duyệt trực quan và đầy đủ (3.5 điểm).
 - Cung cấp đầy đủ số liệu tài chính để sếp ra quyết định nhanh chóng (2.0 điểm).
 - Tính toán chính xác biên lợi nhuận sau chiết khấu bằng công thức (1.5 điểm).
- Tiêu chí 3: Xử lý mượt mà cả 2 kịch bản can thiệp của con người (3.0 điểm).
 - AI Agent tuân thủ tuyệt đối chỉ thị điều chỉnh từ con người (1.5 điểm).
 - Nhật ký ghi vết kiểm toán minh bạch, phục vụ thanh tra nội bộ (1.5 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

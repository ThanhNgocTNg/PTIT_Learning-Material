# Bài tập về nhà: Xây dựng Kịch bản Trình diễn Trực tiếp và nhật ký chạy thử nghiệm thu trên Google Antigravity

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S10_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 10 - Thực hành cuối môn
- **Mức độ:** Mức 2: Vận dụng thực tế (VDT) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Phiên Live Demo kéo dài 5 phút trên Google Antigravity là phần thi then chốt để chứng minh sản phẩm AI Agent thực sự hoạt động độc lập, không phải là mô hình giả lập bằng slide hoặc kịch bản dàn dựng sẵn.

## 3. Tình huống
Bạn hãy thiết lập và thực hiện phiên chạy thử nghiệm thu trên Google Antigravity với bộ dữ liệu kiểm thử tải cao. Ra lệnh cho Agent thực thi toàn bộ luồng nghiệp vụ, ghi nhận nhật ký vận hành thực tế và tự động xuất bản Kịch bản Trình diễn Trực tiếp & Nhật ký Chạy Thử.

## 4. Dữ liệu / Thông tin đầu vào
Tệp dữ liệu kiểm thử tải cao `datasets/capstone_stress_test_dataset.csv` và tiêu chuẩn nghiệm thu Live Demo.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Thiết lập kịch bản thao tác từng bước cho phiên Live Demo 5 phút:** Xác định rõ câu lệnh nhập liệu đầu vào (Prompt), dữ liệu nạp và các điểm chạm tương tác chính.
- **Nhiệm vụ 2: Vận hành chạy thử nghiệm thu trên Google Antigravity và trích xuất nhật ký:** Ghi lại chính xác thời gian phản hồi, trạng thái gọi công cụ và các thông điệp phản hồi của Agent.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Kịch bản Demo & Nhật ký Nghiệm thu:** Trích xuất tệp tài liệu hoàn chỉnh làm cẩm nang thao tác trực tiếp phòng thi.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Kịch bản Trình diễn Trực tiếp & Nhật ký Chạy Thử Nghiệm Thu (`live_demo_execution_playbook.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Kịch bản từng bước phiên Live Demo 5 phút: Chi tiết thời gian từ Phút 0 đến Phút 5 và hành động tương ứng.
  2. Bảng dữ liệu đầu vào chuẩn bị sẵn: Câu lệnh kích hoạt và đường dẫn tệp CSV kiểm thử.
  3. Nhật ký Chạy Thử Nghiệm Thu (Live Execution Log): Ghi nhận chính xác kết quả đầu ra thực tế do Agent tạo ra.
  4. Hướng dẫn thao tác Điểm dừng Phê duyệt HITL trực tiếp trên giao diện Antigravity.
- **Tệp cấu hình đính kèm:** 01 Tệp kịch bản thao tác nhanh (`quick_demo_cheat_sheet.md`).
- **Dung lượng tệp kết quả:** 400 - 550 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Thiết kế kịch bản Live Demo mạch lạc, chặt chẽ trong 5 phút (3.0 điểm)
  - Phân bổ thời gian chính xác từng phút, các bước thao tác rõ ràng, dễ thực hiện (1.5 điểm).
  - Khai thác trọn vẹn các tính năng tự chủ nổi bật của AI Agent (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Nhật ký do AI Agent xuất bản (4.5 điểm)
  - Tài liệu có đủ 4 khối cấu trúc chuẩn, nhật ký chạy thử trung thực và khách quan (2.5 điểm).
  - Kết quả đầu ra của Agent hiển thị đầy đủ, chính xác 100%, không lỗi runtime (2.0 điểm).
- Tiêu chí 3: Tính thực tiễn của quy trình thao tác HITL phòng thi (2.5 điểm)
  - Thao tác điểm dừng phê duyệt rõ ràng, minh chứng được sự phối hợp giữa người và máy (1.5 điểm).
  - Định dạng Markdown chuyên nghiệp, cấu trúc rõ ràng (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

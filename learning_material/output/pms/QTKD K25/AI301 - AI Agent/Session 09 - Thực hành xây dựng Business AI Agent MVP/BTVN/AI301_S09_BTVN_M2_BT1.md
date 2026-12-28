# Bài tập về nhà: Phát triển và kiểm thử đơn vị tối thiểu 2 Custom Skills tự phát triển cho sản phẩm MVP

## 1. Thông tin bài tập
- **Mã bài tập:** AI301_S09_BTVN_M2_BT1
- **Học phần:** AI301 - AI Agent
- **Session:** Session 09 - Thực hành xây dựng Business AI Agent MVP
- **Mức độ:** Mức 2: Vận dụng thực tế (VDT) - Bloom Level 3
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Sức mạnh chuyên môn hóa của một AI Agent Doanh nghiệp nằm ở hệ thống các Custom Skills được đóng gói độc lập. Mỗi kỹ năng phải đảm nhiệm một nghiệp vụ chuyên biệt, có điều kiện kích hoạt rõ ràng và có khả năng xử lý dữ liệu chuẩn xác.

## 3. Tình huống
Bạn hãy xây dựng và kiểm thử đơn vị (Unit Testing) tối thiểu 02 Custom Skills tự phát triển trên Google Antigravity phục vụ bài toán MVP đã chọn. Vận hành Agent kích hoạt từng kỹ năng trên dữ liệu thực tế và xuất bản Báo cáo Kết quả Thực thi & Kiểm thử Nghiệp vụ.

## 4. Dữ liệu / Thông tin đầu vào
Bộ dữ liệu kiểm thử tại thư mục `datasets/` và tài liệu mô tả kỹ năng `datasets/DATA_DICTIONARY.md`.

## 5. Nhiệm vụ thực hành
- **Nhiệm vụ 1: Đóng gói hoàn chỉnh 2 thư mục Custom Skills:** Tạo tệp `SKILL.md` và hướng dẫn nghiệp vụ chuẩn (Instructions) cho từng kỹ năng (ví dụ: `lead_qualification` và `personalized_outreach`).
- **Nhiệm vụ 2: Vận hành kiểm thử đơn vị từng kỹ năng trên Google Antigravity:** Nạp dữ liệu kiểm thử, kích hoạt độc lập từng kỹ năng, kiểm tra các trường hợp biên và bắt lỗi dữ liệu.
- **Nhiệm vụ 3: Yêu cầu Agent tự động xuất bản Báo cáo Kết quả Thực thi:** Trích xuất bản báo cáo đối soát chứng minh cả 2 kỹ năng hoạt động chính xác và cho ra sản phẩm nghiệp vụ đạt chuẩn.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng sản phẩm nộp:** 01 Tệp Báo cáo Kết quả Thực thi & Kiểm thử Nghiệp vụ của Kỹ năng (`skills_execution_output_report.md`) do AI Agent xuất ra.
- **Cấu trúc tệp kết quả do AI Agent xuất ra:**
  1. Danh mục 2 Custom Skills tự phát triển: Mục tiêu, điều kiện kích hoạt và cấu trúc đầu ra của từng kỹ năng.
  2. Bảng kết quả chạy thực tế của Kỹ năng 1: Sản phẩm nghiệp vụ trích xuất từ dữ liệu kiểm thử.
  3. Bảng kết quả chạy thực tế của Kỹ năng 2: Sản phẩm nghiệp vụ trích xuất từ dữ liệu kiểm thử.
  4. Đánh giá kiểm thử đơn vị: Xác nhận tỷ lệ xử lý thành công, thời gian phản hồi và các lỗi biên đã bẫy được.
- **Tệp cấu hình đính kèm:** 02 Thư mục Custom Skills hoàn chỉnh (`skills/custom_skill_1/` và `skills/custom_skill_2/`).
- **Dung lượng tệp kết quả:** 400 - 550 từ

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Đóng gói 2 Custom Skills đúng chuẩn Google Antigravity (3.0 điểm)
  - Cấu trúc thư mục Skill chuẩn mực, tệp `SKILL.md` định nghĩa trigger conditions rõ ràng (1.5 điểm).
  - Hướng dẫn nghiệp vụ chi tiết, logic xử lý dữ liệu phân tách rành mạch (1.5 điểm).
- Tiêu chí 2: Chất lượng tệp Báo cáo Kết quả do AI Agent xuất bản (4.5 điểm)
  - Báo cáo có đủ 4 khối cấu trúc chuẩn, minh chứng sản phẩm nghiệp vụ thực tế của từng skill (2.5 điểm).
  - Số liệu và nội dung xử lý của cả 2 kỹ năng chuẩn xác 100%, không phát sinh lỗi ảo (2.0 điểm).
- Tiêu chí 3: Độ ổn định và khả năng bắt lỗi biên (2.5 điểm)
  - Kiểm thử đầy đủ các trường hợp ngoại lệ trên tập dữ liệu kiểm thử (1.5 điểm).
  - Định dạng Markdown chuẩn mực, trình bày chuyên nghiệp (1.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

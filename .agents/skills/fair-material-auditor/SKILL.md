---
name: fair-material-auditor
description: Kiểm toán, đánh giá và rà soát chất lượng học liệu hiện có dựa trên tiêu chuẩn FAIR-by-Design và tiêu chuẩn học liệu QTKD. Kích hoạt khi cần nghiệm thu, rà soát lỗi hoặc đánh giá chất lượng các file học liệu trong workspace.
skill_id: fair-material-auditor
domain: Curriculum Design & Assessment
evidence_strength: Strong
evidence_sources:
  - "Skills4EOSC D2.2 Methodology for FAIR-by-Design Training Materials (2023)."
  - "Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data, 3, 160018."
inputs:
  target_directory: "Đường dẫn thư mục hoặc file học liệu cần kiểm toán"
  audit_level: "Cấp độ kiểm toán: Full (Toàn diện), FAIR-only (Chỉ kiểm tra FAIR), hoặc Pedagogy-only (Chỉ kiểm tra sư phạm/nội dung)"
outputs:
  audit_report: "Báo cáo kiểm toán chi tiết dạng Markdown kèm chỉ số đánh giá (Score/100) và danh sách hành động khắc phục (CAPA)"
tags:
  - fair-by-design
  - quality-audit
  - lxd
  - qtkd
  - compliance
---

# KỸ NĂNG: FAIR MATERIAL AUDITOR (KIỂM TOÁN HỌC LIỆU FAIR-BY-DESIGN)

Kỹ năng này điều hướng AI Agent đóng vai trò là Chuyên gia Kiểm toán Chất lượng Học liệu (Quality Assurance & FAIR Auditor), chuyên rà soát, đánh giá và chấm điểm các tài nguyên học tập theo phương pháp luận **FAIR-by-Design** và tiêu chuẩn sư phạm Quản trị Kinh doanh.

---

## 🔍 Khung Kiểm toán 4 Trụ cột FAIR & Sư phạm

Khi thực hiện kiểm toán một thư mục hoặc file học liệu, Agent sẽ rà soát dựa trên 4 bộ tiêu chí sau:

### 1. Tiêu chí F - FINDABLE (Dễ tìm kiếm & Định danh) - 25 Điểm
- **Tên file quy chuẩn:** Kiểm tra tên file có tuân thủ cấu trúc `<Mã môn>_S<XX>_L<YY>_<Tên>.md` hoặc `<...>.csv` không? (Không có ký tự đặc biệt, không dùng khoảng trắng tùy tiện).
- **Siêu dữ liệu (Metadata):** File Markdown có khối YAML Frontmatter ở đầu (chứa `title`, `course_code`, `session`, `lesson`, `author`, `license`) không?
- **Cấu trúc Heading:** Tài liệu có phân cấp tiêu đề Markdown rõ ràng (H1 -> H2 -> H3) để dễ tạo Mục lục (TOC) không?

### 2. Tiêu chí A - ACCESSIBLE (Dễ truy cập & Định dạng mở) - 25 Điểm
- **Định dạng mở:** Tài liệu có được lưu dưới dạng chuẩn **Markdown (`.md`)** hoặc **CSV (`.csv`)** không? (Bị trừ điểm nặng nếu dùng `.docx` hay `.pdf` đóng kín).
- **Trực quan hóa chuẩn:** Các sơ đồ, flowchart, mindmap có được viết bằng mã **Mermaid Diagram** trực tiếp trong Markdown không? (Bị trừ điểm nếu dùng ảnh bitmap chụp màn hình không thể chỉnh sửa).
- **Ngôn ngữ & Văn phong:** Các thuật ngữ tiếng Anh chuyên ngành có được giải thích ngắn gọn bằng tiếng Việt không?

### 3. Tiêu chí I - INTEROPERABLE (Tương tác & Tích hợp LMS) - 25 Điểm
- **Tính chuẩn hóa CSV:** Các file Quiz `.csv` có tuân thủ đúng cấu trúc cột quy định tại `standards/He_thong_Quiz_Standard.md` không? Có lỗi dấu phẩy hay lỗi ký tự xuống dòng làm vỡ bảng khi import vào Moodle/Canvas không?
- **Tính nguyên tử (Atomicity):** Mỗi tài nguyên có tập trung vào đúng một bài học/mô-đun không bị phụ thuộc rườm rà vào các file bên ngoài không?

### 4. Tiêu chí R - REUSABLE & PEDAGOGY (Tái sử dụng & Chất lượng QTKD) - 25 Điểm
- **Nói KHÔNG với lý thuyết suông:** Bài đọc có mở đầu bằng "Nỗi đau doanh nghiệp" (Hook) không? Có Case Study thực chứng từ tập đoàn lớn không?
- **Thang đo Bloom trong Bài tập:** BTTH và Homework có đủ 4 Task (Vận dụng cơ bản -> Vận dụng chuyên sâu -> Phân tích -> Sáng tạo) và có gán vai trò (Role-playing) trong doanh nghiệp thực tế không?
- **Rubric chấm điểm:** Có bảng Rubric định lượng rõ ràng ở cuối bài tập không?
- **Giải thích Quiz:** Các câu hỏi Quiz có giải thích chi tiết lý do đúng/sai cho từng phương án không?

---

## 📑 Quy trình Thực thi Kiểm toán cho AI Agent

1. **Quét tài nguyên:** Sử dụng các tool đọc file/thư mục để kiểm tra toàn bộ nội dung trong `target_directory`.
2. **Chấm điểm theo Checklist:** Đánh giá từng file theo thang điểm 100 (25 điểm cho mỗi trụ cột F - A - I - R).
3. **Xuất Báo cáo Kiểm toán (Audit Report):** Tạo một báo cáo tổng kết với cấu trúc:
   - **Tổng điểm Đánh giá (Overall Score):** `<Số điểm>/100` (Phân loại: *🟢 Đạt chuẩn FAIR (>=85) / 🟡 Cần cải thiện (65-84) / 🔴 Không đạt (<65)*).
   - **Bảng Chi tiết Điểm số theo Trụ cột:** Phân tích điểm F, A, I, R.
   - **Danh sách Lỗi Phát hiện (Findings):** Chỉ rõ tên file, số dòng, và lỗi vi phạm cụ thể.
   - **Kế hoạch Hành động Khắc phục (CAPA - Corrective Actions):** Đưa ra hướng dẫn chính xác hoặc đoạn code/nội dung sửa đổi đề xuất để User áp dụng ngay.

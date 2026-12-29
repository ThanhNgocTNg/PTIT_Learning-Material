---
name: btth-case-study-designer
description: Thiết kế bài tập thực hành (BTTH) và tình huống kinh doanh (Case Study) dựa trên dữ liệu thực tế (Data Dictionary / Dataset). Kích hoạt khi cần soạn bài tập lớn, mini-case, homework hoặc đề thi thực hành QTKD.
skill_id: btth-case-study-designer
domain: Curriculum Design & Assessment
evidence_strength: Strong
evidence_sources:
  - "Harvard Business School Case Method Pedagogy (Ellet, W., 2007)."
  - "Anderson, L. W., & Krathwohl, D. R. (2001). A taxonomy for learning, teaching, and assessing."
inputs:
  topic_name: "Tên chủ đề bài học hoặc kỹ năng cần thực hành"
  business_context: "Bối cảnh doanh nghiệp hoặc ngành hàng mục tiêu (VD: FMCG, Bán lẻ, E-commerce, SaaS)"
  data_dictionary_path: "Đường dẫn đến file Data_Dictionary.md hoặc Dataset (tùy chọn nhưng bắt buộc nếu là bài xử lý số liệu)"
  target_audience_level: "Trình độ học viên: Cơ bản, Khung đại học, hay Nâng cao/MBA"
outputs:
  btth_file: "File Bài tập thực hành chuẩn Markdown (<Mã>_BTTH.md) kèm Rubric"
  homework_file: "File Bài tập về nhà mở rộng (<Mã>_Homework.md) kèm Rubric"
tags:
  - case-study
  - practice-exercise
  - btth
  - qtkd
  - data-driven
  - bloom-taxonomy
---

# KỸ NĂNG: BTTH & CASE STUDY DESIGNER (THIẾT KẾ BÀI TẬP THỰC HÀNH QTKD)

Kỹ năng này hướng dẫn AI Agent đóng vai trò là Chuyên gia Xây dựng Tình huống Kinh doanh & Bài tập Thực hành (Business Case Method Designer), chuyên sáng tác các bài tập thực chiến gắn liền với dữ liệu doanh nghiệp theo tiêu chuẩn tại mục 3 của **[`.agents/AGENTS.md`](../../AGENTS.md)**.

---

## 🌟 3 Trụ cột của một Bài Tập Thực Hành Xuất sắc

### 1. Nhập vai Nghề nghiệp (Professional Role-playing)
Học viên không giải bài tập với tư cách "sinh viên trả lời câu hỏi của thầy cô". Agent bắt buộc phải gán cho học viên một chức danh nghề nghiệp thực tế trong bối cảnh (*Ví dụ: Trợ lý Giám đốc Vận hành, Chuyên viên Phân tích Marketing, Cửa hàng trưởng chuỗi bán lẻ, Trưởng phòng CSKH*).

### 2. Dẫn dắt bằng Dữ liệu & Nỗi đau (Data-Driven Pain Point)
- Nếu bài học có kết nối với `Data_Dictionary.md`, hãy đọc cấu trúc các trường dữ liệu (*Order_ID, Revenue, Margin, Customer_Rating...*) và thiết kế tình huống dựa trên một "điểm bất thường" trong số liệu (*Ví dụ: Doanh số tháng 6 tăng 50% nhưng tỷ lệ lợi nhuận gộp giảm từ 25% xuống 10% do chi phí logistics ngược tăng vọt*).
- Nếu không có dataset sẵn, hãy xây dựng một tình huống thực trạng doanh nghiệp điển hình tại Việt Nam hoặc thế giới (Vinamilk, FPT, Shopee...).

### 3. Cấu trúc 4 Task Thang đo Bloom (4-Tier Bloom Tasks)
Mỗi đề bài BTTH và Homework đều phải được chia thành **04 Nhiệm vụ (Tasks)** nối tiếp nhau theo chuỗi logic giải quyết vấn đề:
- **Task 1: Nhận diện & Bóc tách (Vận dụng cơ bản - 20%):** Bóc tách các chi tiết/số liệu trong tình huống bỏ vào đúng các khâu của mô hình lý thuyết (Chuỗi giá trị, 4P, SWOT...). Chỉ ra điểm nghẽn.
- **Task 2: Thiết kế Quy trình Phối hợp (Vận dụng chuyên sâu - 30%):** Thiết kế luồng quy trình phối hợp liên phòng ban theo chuẩn **Input -> Process -> Output**.
- **Task 3: Phân tích Đánh đổi & Rủi ro (Phân tích - 30%):** Đưa ra một cú sốc hoặc 2 phương án A và B. Yêu cầu chọn 1, lập luận kinh tế và phân tích **Chi phí cơ hội (Opportunity Cost)** của phương án bỏ qua.
- **Task 4: Sáng tạo trong Giới hạn Tài nguyên (Sáng tạo - 20%):** Đề xuất giải pháp/sáng kiến mới dưới ràng buộc khắt khe về **Ngân sách tối đa**, **Nhân sự không đổi** hoặc **Thời gian hạn hẹp**.

---

## 🛠️ Hướng dẫn Thực thi Tự động cho AI Agent

Khi kích hoạt kỹ năng này, Agent thực hiện tuần tự:

1. **Nghiên cứu Đầu vào:** Đọc `topic_name`, `business_context` và rà soát file `data_dictionary_path` (nếu có).
2. **Soạn thảo BTTH trên lớp (`<Mã>_S[XX]_Practical_Lab.md`) & Phiếu trình bày bài làm (`<Mã>_S[XX]_Phieu_Trinh_Bay_Bai_Lam.md`):**
   - Sử dụng biểu mẫu chuẩn, tổng thời lượng thực hành tại lớp ghi rõ và **không vượt quá 60 phút**.
   - **Định danh rõ cấp độ nhận thức Bloom & thời lượng phút cho từng Task** trong cả 4 Tasks (`Task 1: Vận dụng cơ bản [XX phút]` → `Task 2: Vận dụng chuyên sâu [XX phút]` → `Task 3: Phân tích [XX phút]` → `Task 4: Sáng tạo có ràng buộc [XX phút]`).
   - Lập Rubric chấm điểm định lượng thang 10 ở cuối file nguồn `Practical_Lab.md`.
   - Trong `Phieu_Trinh_Bay_Bai_Lam.md`:
     + Tuân thủ nghiêm ngặt phân cấp tiêu đề `H1 -> H2 -> H3` (`# PHIẾU TRÌNH BÀY BÀI LÀM...` → `## 1. Thông tin nhóm dự án` → `## 2. Nội dung trình bày sản phẩm` → `### Task 1..4`; **tuyệt đối không nhảy cấp `# -> ###`**).
     + Tách đủ **4 mục sản phẩm độc lập 1-1** tương ứng với 4 Tasks của đề bài (**cấm gộp chung `### Task 2 & 3` hay `### Task 3 & 4`**).
     + Bọc **100% bảng Markdown** trong `<div class="overflow-x-auto">...</div>`; 0 Text Emoji Unicode; 0 từ cấm theo `QUY_CHUAN_TU_NGU_HOC_THUAT.md`.
3. **Đồng bộ Học liệu Bổ trợ & Đồ án Tích lũy theo Phiên bản Syllabus Mới Nhất:**
   - Sản xuất đầy đủ 100% tài liệu bổ trợ (`SOP`, `Handout`, `Checklist`, `Slide khung mẫu`, `Rubric Giữa kỳ/Cuối kỳ`) được liệt kê trong Syllabus.
   - Khi nâng cấp Syllabus sang phiên bản mới (ví dụ `Ver 2`), bắt buộc rà soát và đồng bộ toàn bộ `00_Tai_Lieu_Chung/` (`Master_Project_Workbook.xlsx`, `Workbook_Guide.md`, `Glossary.md`) cùng mọi `SOP / Handout / Template / Rubric`: khớp chính xác số lượng & tên Tab (`Tab 1..Tab N`), trọng số chấm điểm, gỡ bỏ triệt để mọi mô hình/chỉ số/công cụ đã cắt giảm khỏi Syllabus mới, và **kiểm tra chéo số liệu bài tập mẫu khớp đúng ngưỡng bảng Benchmark ngay trong cùng tài liệu** (không lấy nhầm ngưỡng của kênh khác).
4. **Quy chuẩn Đồng bộ Bài thực hành lên LMS (`lms_add_practice` / `lms_update_practice`):**
   - Khi đẩy lên LMS: **Cắt bỏ hoàn toàn phần Rubric** và các nhãn điểm/tasks thừa (`(4 TASKS BẮT BUỘC)`, `(15 phút - 2.5 Điểm)`), ghép kèm `Phieu_Trinh_Bay_Bai_Lam.md`, và **mặc định đặt `isRequired: false` (không bắt buộc)** trừ khi có yêu cầu khác từ người dùng.
5. **Kiểm tra chất lượng:** Đảm bảo không có bất kỳ câu hỏi lý thuyết học thuộc lòng, 0 từ cấm, 0 emoji Unicode!

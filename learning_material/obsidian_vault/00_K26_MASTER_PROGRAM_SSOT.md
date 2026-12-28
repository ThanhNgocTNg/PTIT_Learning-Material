# 00_K26_MASTER_PROGRAM_SSOT (Quy chuẩn Đào tạo)

> [!IMPORTANT] HƯỚNG DẪN DÀNH CHO AI AGENT
> Bất kỳ khi nào AI Agent (LLM) đọc được file này, Agent phải tuyệt đối tuân thủ các quy tắc sau khi sinh nội dung bài học, bài tập, hay tài liệu cho các môn học trong chương trình.

## 1. Định hướng Nghề nghiệp (Career Tracks)
Toàn bộ nội dung giảng dạy, ví dụ minh họa và bài tập thực hành phải hướng tới việc xây dựng năng lực cho **5 vị trí công việc cốt lõi** sau:
1. **Chuyên viên kinh doanh (Sales Specialist):** Kỹ năng chốt sale, B2B, B2C, tư vấn.
2. **Business Developer (BD):** Phát triển thị trường, đối tác, chiến lược tăng trưởng.
3. **Chuyên viên chuyển đổi số (Lark Builder/Applier):** Số hóa quy trình, thiết lập không gian làm việc số, ứng dụng Larksuite vào quản trị.
4. **Data Analyst (Thiên hướng AI):** Phân tích dữ liệu kinh doanh, BI, Dashboard, dự báo.
5. **AI Builder:** Xây dựng, tích hợp và triển khai các giải pháp AI/Agent cho doanh nghiệp để tăng hiệu suất.

## 2. Triết lý Đào tạo Doanh nghiệp (Project-Based Learning)
- **THỰC CHIẾN, KHÔNG HÀN LÂM:** Bỏ qua các định nghĩa dài dòng mang tính học thuật. Tập trung vào "Làm thế nào để ứng dụng nó trong công ty?".
- **HỌC QUA DỰ ÁN (PROJECT-BASED):** Mỗi kiến thức phải đi kèm với một case-study thực tế (ví dụ: Tối ưu quy trình chốt đơn cho chuỗi bán lẻ, Xây dựng AI Bot CSKH cho sàn TMĐT).
- **ỨNG DỤNG CÔNG CỤ:** Bắt buộc phải đưa các công cụ (Lark, ChatGPT, PowerBI, Excel, Antigravity) vào từng bước thực hành.

## 3. Tính Kế thừa và Liên kết (Prerequisites & Inheritance)
- Mỗi môn học không đứng độc lập mà nằm trong một chuỗi cung ứng tri thức.
- **KHÔNG DẠY LẠI LÝ THUYẾT (STRICT DEDUPLICATION):** Nếu môn học yêu cầu kiến thức từ các môn tiên quyết (được ghi trong phần Liên kết), Agent phải giả định học viên ĐÃ NẮM VỮNG lý thuyết đó. Tuyệt đối không định nghĩa lại hay dạy lại từ đầu.
- *(Ví dụ: Nếu sinh viên đã học vẽ quy trình BPMN ở môn "Quản trị vận hành", thì khi sang môn "Phân tích nghiệp vụ (BA)", Agent không được dạy lại BPMN là gì, mà phải yêu cầu sinh viên dùng luôn BPMN để phân tích bài toán mới).*
- Hệ thống phải luôn đẩy học viên vào trạng thái **ỨNG DỤNG** và **GIẢI QUYẾT VẤN ĐỀ** thay vì học lại lý thuyết cũ. Tái sử dụng bối cảnh dự án cũ để phát triển lên mức sâu hơn.

## 4. Ma trận các môn học & Định hướng triển khai (Syllabus Integration)
Dưới đây là danh sách các môn học cốt lõi và định hướng liên kết. Khi người dùng tải lên Syllabus (PMs) của bất kỳ môn nào, Agent có trách nhiệm cập nhật chi tiết nội dung triển khai (chủ đề, bài tập, case-study, công cụ) vào đúng vị trí tương ứng dưới đây, đảm bảo tính kế thừa từ các môn trước đó.

### 4.1. Nhóm môn Quản trị & Nghiệp vụ (Business & Management)
- **Quản trị vận hành (Operations Management):**
  - **Mục tiêu:** Hiểu chuỗi giá trị, tối ưu quy trình vận hành doanh nghiệp.
  - **Công cụ/Kỹ năng:** Vẽ quy trình BPMN, sơ đồ luồng công việc (Workflow).
  - **Trạng thái Syllabus:** `[Chưa cập nhật]` 
- **Phân tích nghiệp vụ (Business Analysis - BA):**
  - **Liên kết:** Kế thừa BPMN từ Quản trị vận hành. Không dạy lại lý thuyết vẽ quy trình, yêu cầu sinh viên ứng dụng ngay vào phân tích yêu cầu.
  - **Trạng thái Syllabus:** `[Chưa cập nhật]`
- **Quản trị nguồn nhân lực (HRM) / Marketing (MKT) / Tài chính (FIN):**
  - **Liên kết:** Được sử dụng làm domain context (bối cảnh nghiệp vụ) cho các dự án chuyển đổi số và phân tích dữ liệu ở các môn sau.
  - **Trạng thái Syllabus:** `[Chưa cập nhật]`

### 4.2. Nhóm môn Công nghệ & Chuyển đổi số (Tech & Digital Transformation)
- **Chuyển đổi số doanh nghiệp (với Larksuite):**
  - **Liên kết:** Lấy bài toán từ nhóm môn Quản trị & Nghiệp vụ (HRM, MKT, BA) để số hóa lên hệ thống Lark.
  - **Mục tiêu:** Xây dựng Base, Approval, Workflow tự động hóa.
  - **Trạng thái Syllabus:** `[Chưa cập nhật]`
- **Phân tích dữ liệu kinh doanh (QDA / Data Analysis):**
  - **Liên kết:** Kế thừa dữ liệu sinh ra từ các hệ thống số hóa (Larksuite) hoặc các kịch bản kinh doanh.
  - **Mục tiêu:** Phân tích, trực quan hóa (PowerBI, Python) và đưa ra insight.
  - **Trạng thái Syllabus:** `[Chưa cập nhật]`

### 4.3. Nhóm môn AI & Tự động hóa (AI & Automation)
- **Ứng dụng AI trong Doanh nghiệp (AI Builder / Agentic Workflow):**
  - **Liên kết:** Kế thừa toàn bộ quy trình nghiệp vụ (BA) và hệ thống số (Lark). Tích hợp AI Agent vào các điểm chạm (touchpoints) để tự động hóa.
  - **Trạng thái Syllabus:** `[Chưa cập nhật]`

> [!INSTRUCTION] KHI NHẬN ĐƯỢC SYLLABUS MỚI
> 1. Đọc và phân tích kỹ Syllabus (PMs) được cung cấp.
> 2. Trích xuất các nội dung cốt lõi: Module, Chủ đề, Bài tập thực hành, Case-study.
> 3. Điền vào phần `Trạng thái Syllabus` của môn học tương ứng, chuyển thành `[Đã cập nhật]` và tóm tắt cách triển khai môn này.
> 4. Rà soát lại **Tính Kế thừa (Prerequisites)** để đảm bảo môn học mới không bị trùng lặp lý thuyết với các môn trước, và tạo ra các bài tập mang tính tiếp nối dự án.

---
*Tags: #system #guidelines #prompts #syllabus*

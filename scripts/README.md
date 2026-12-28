# 🛠️ TRUNG TÂM QUẢN TRỊ SCRIPTS & CÔNG CỤ TỰ ĐỘNG HÓA HỌC LIỆU
> **Thư mục lưu trữ toàn bộ các mã nguồn xử lý, sinh học liệu và kiểm toán**  
> **Áp dụng tại:** `scripts/` trong repo

---

## 📂 1. Cấu trúc phân cấp

### 📁 `by_course/` (Phân theo từng môn học)
Chứa toàn bộ các script Generator, Auditor, Synchronizer, BTVN Builder, Quiz Builder riêng cho từng môn học:
- `ai101/`: Scripts cho AI101 (AI Foundation)
- `ai301/`: Scripts cho AI301 (AI Agent)
- `bi301/`: Scripts cho BI301 (Business Intelligence - 61 scripts)
- `man101/`: Scripts cho MAN101 (Quản trị học - 51 scripts + data json)
- `sel101/`: Scripts cho SEL101 (Kỹ năng bán hàng thực chiến - 67 scripts + data json)
- `ssk101/`: Scripts cho SSK101 (Học tập chủ động & Phát triển bản thân)
- `ssk102/`: Scripts cho SSK102 (Tin học ứng dụng - 32 scripts)
- `ssk103/`: Scripts cho SSK103 (Tư duy phân tích - 34 scripts)

### 📁 `common_utilities/` (Công cụ dùng chung & Kiểm thử)
Chứa các script tiện ích chung cho toàn bộ hệ thống:
- Kiểm tra liên kết, bẫy lỗi (`check_links.py`, `check_quiz_answers.py`...)
- Đồng bộ LMS (`test_post_quiz.py`, `test_set_reading.py`, `test_add_homework.py`...)
- Rà soát từ cấm & format (`scan_quiz_forbidden.py`, `standardize_practical_labs.py`...)

---

## 🚀 2. Luồng làm việc chuẩn (Standard Workflow)

1. **Khởi tạo / Cập nhật học liệu:**
   - Sử dụng các script tương ứng trong `scripts/by_course/<mã_môn>/`.
   - Dữ liệu đầu vào: Lấy từ `PMs/01_Course_PMs/`.
   - Dữ liệu đầu ra: Xuất thẳng vào `learning_material/output/pms/<Khóa>/<Mã môn - Tên môn>/`.

2. **Kiểm toán chất lượng (Audit):**
   - Chạy các script `audit_<mã_môn>_*.py` để kiểm tra từ cấm, cấu trúc 8 thành phần bài đọc, 7 phần BTVN và rubric không table.

3. **Đồng bộ lên LMS:**
   - Chạy các script `upload_<mã_môn>_*.py` hoặc sử dụng MCP LMS tools để đẩy bài đọc, quiz và homework lên hệ thống. Chỉ chạy khi người phụ trách yêu cầu; token đọc từ biến môi trường `LMS_TOKEN`, không ghi vào script.

> Nhiều script cũ ghi cứng đường dẫn `D:\Tài nguyên học tập` hoặc chỉ dành cho một lần sửa của một môn. Đọc nội dung script trước khi chạy, và không chạy lại script sửa hàng loạt trên môn đã xong.

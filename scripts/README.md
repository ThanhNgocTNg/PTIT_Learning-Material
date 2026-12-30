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
- `verify_learning_material.py`: kiểm định cấu trúc, từ cấm, quiz của một môn. **Dùng cho mọi môn.**
- `audit_citations_and_facts.py`: kiểm tra trích dẫn và số liệu. **Dùng cho mọi môn.**
- Các tệp còn lại là script cũ, dùng một lần; hơn một nửa đã hỏng (toàn byte 0). Không dựa vào chúng; danh sách ở [`TEP_HONG_VA_CHUA_THU.md`](TEP_HONG_VA_CHUA_THU.md).

---

## 🚀 2. Luồng làm việc chuẩn (Standard Workflow)

1. **Khởi tạo / Cập nhật học liệu:**
   - Sử dụng các script tương ứng trong `scripts/by_course/<mã_môn>/`.
   - Dữ liệu đầu vào: Lấy từ `Khung chương trình/01_Course_PMs/`.
   - Dữ liệu đầu ra: Xuất thẳng vào `Học liệu đầu ra/<Khóa>/<Mã môn - Tên môn>/`.

2. **Kiểm toán chất lượng (Audit):**
   - Chạy các script `audit_<mã_môn>_*.py` để kiểm tra từ cấm, cấu trúc 8 thành phần bài đọc, 7 phần BTVN và rubric không table.

3. **Đồng bộ lên LMS:**
   - Chạy các script `upload_<mã_môn>_*.py` hoặc sử dụng MCP LMS tools để đẩy bài đọc, quiz và homework lên hệ thống. Chỉ chạy khi người phụ trách yêu cầu; token đọc từ biến môi trường `LMS_TOKEN`, không ghi vào script.

> Script tự tính thư mục gốc của repo qua biến `REPO_ROOT`, nên chạy được dù clone ở đâu; script mới cũng làm như vậy, không ghi cứng ổ đĩa. Script đưa tệp lên Google Drive cần `gdrive`; đặt biến môi trường `GDRIVE_CMD` nếu cài ở chỗ khác mặc định. Nhiều script cũ chỉ dành cho một lần sửa của một môn. Đọc nội dung script trước khi chạy, và không chạy lại script sửa hàng loạt trên môn đã xong.

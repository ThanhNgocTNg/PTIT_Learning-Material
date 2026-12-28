# 📁 THƯ MỤC QUY HOẠCH TOÀN BỘ PMS (PROGRAM MASTER & CURRICULUM)
> **Trung tâm lưu trữ và quản lý Chương trình khung (PM) & Đề cương chi tiết**  
> **Áp dụng tại:** `PMs/` trong repo

---

## 📂 Cấu trúc thư mục

### 1. `00_Master_Program/`
Chứa các file PM khung tổng thể toàn bộ chương trình đào tạo của Học viện:
- `PM_PTIT_2026_Chương trình đào tạo.xlsx`: Tên tệp dễ nhầm: nội dung là chương trình **Công nghệ thông tin** (mã môn `IT-…`), không phải khung QTKD. Không dùng cho môn QTKD.
- `Chương trình Cử nhân Quản trị kinh doanh số K26.xlsx`: Khung chương trình QTKD K26. Số buổi của MAN101 (13) và SEL101 (18) trong tệp là bản cũ; số đang áp dụng là 11 và 17. Danh sách môn và số buổi hiện hành nằm ở [`AGENTS.md`](../AGENTS.md) mục 4.
- `PM_Template_Standard.xlsx`: Biểu mẫu chuẩn để xây dựng PM mới.

### 2. `01_Course_PMs/`
Chứa toàn bộ file Excel PM chi tiết từng buổi học (Sessions, Lessons, Details, Objectives) của các môn học đang vận hành, được phân cấp theo khóa:
- **`QTKD K25/`**:
  - `SKL104 - Kỹ năng thuyết trình (K25).xlsx`
- **`QTKD K26/`**:
  - `MAN101 - Quản trị học.xlsx`
  - `SEL101 - Kỹ năng bán hàng thực chiến.xlsx`
  - `SSK101 - Kỹ năng Học tập chủ động & Phát triển bản thân.xlsx`
  - `SSK102 - Tin học ứng dụng.xlsx`
  - `SSK103 - Tư duy phân tích.xlsx`
  - `AI301 - AI Agent.xlsx` *(môn của K25, tệp đang nằm trong thư mục K26)*
  - `MKT101 - Digital Marketing.xlsx`

*(Các file này cũng được đồng bộ với `learning_material/documents/` để phục vụ các script sinh học liệu tự động).*

### 3. `02_Outlines_27_Courses/`
Lưu trữ toàn bộ 27 thư mục đề cương môn học dạng Markdown/Text chuẩn bị phát triển trong các giai đoạn tiếp theo (`AI202`, `DA203`, `MAN202`, `SSK204`, `PRJ101`...). Có 18/27 đề cương đang hỏng hoặc chứa nội dung không liên quan; mở kiểm tra trước, tệp hỏng thì báo người phụ trách.

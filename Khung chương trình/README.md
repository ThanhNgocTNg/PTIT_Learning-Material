# 📁 THƯ MỤC QUY HOẠCH TOÀN BỘ PMS (PROGRAM MASTER & CURRICULUM)
> **Trung tâm lưu trữ và quản lý Chương trình khung (PM) & Đề cương chi tiết**  
> **Áp dụng tại:** `Khung chương trình/` trong repo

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
**Không dùng.** Toàn bộ tệp trong 27 thư mục này đã hỏng hoặc chứa nội dung của tệp khác (kiểm tra 29/12/2026). Giữ lại vì chính sách không xóa.

Thông tin chung của từng môn (học kỳ, số buổi, công cụ, môn tiên quyết) còn nguyên tại `learning_material/obsidian_vault/Học kỳ <số>/`. Ở đó chưa có danh sách buổi, bài và CLO, nên môn mới vẫn cần PM chi tiết; xem mục 4 của [`AGENTS.md`](../AGENTS.md).

### 4. Tình trạng PM chi tiết

| Tình trạng | Môn |
| :--- | :--- |
| Mở được trong `01_Course_PMs/` | AI101, MAN101, MKT101, AI301, DA301, SKL104 |
| Chỉ có trong `learning_material/documents/` | DA101, SKL105 |
| Tệp hỏng ở cả hai nơi | SEL101, SSK101, SSK102, SSK103 |
| Chưa có tệp PM | BI301, PRJ101 và mọi môn từ kỳ II đến kỳ V của K26 |

Khi soạn PM mới, theo cấu trúc của `AI101 - AI Foundation.xlsx` (trang `CLO môn học` và `PM chi tiết`). `PM_Template_Standard.xlsx` là ví dụ của môn lập trình Python.

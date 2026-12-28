# Bài tập về nhà Session 09: Thực hành tổng hợp

<div style="background: linear-gradient(135deg, #fdf4ff, #fae8ff); border-left: 6px solid #c026d3; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #4a044e; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>🚀</span> Tình Huống Thực Tế: Xây Dựng & Đóng Gói Bộ Sản Phẩm Số Doanh Nghiệp (Digital Capstone Portfolio) (Windows & macOS)
  </h3>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7;">
    Khép lại học phần <strong>SSK102 - Tin học ứng dụng</strong>, bạn được giao trọng trách hoàn thiện gói tài liệu số chuyên nghiệp cho một đề án khởi nghiệp hoặc sự kiện sinh viên (ví dụ: Ngày hội Công nghệ PTIT InnoFest hoặc Chiến dịch Kinh doanh Xanh). Gói sản phẩm này đòi hỏi sự phối hợp liên thông nhịp nhàng giữa cả 4 công cụ cốt lõi: <strong>Google Sheets</strong> (phân tích ngân sách), <strong>Google Docs</strong> (soạn thảo đề án liên kết biểu đồ động), <strong>Google Slides</strong> (thiết kế Pitch Deck gọi vốn) và hạ tầng lưu trữ bảo mật <strong>Google Drive</strong>.
  </p>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7; margin-bottom: 0;">
    Nhiệm vụ của bạn là hoàn thiện trực tiếp bộ 3 sản phẩm số liên thông, tổ chức không gian lưu trữ và thiết lập ma trận phân quyền trên Google Drive, đồng thời tạo một trang danh mục điều hướng trung tâm (Portfolio Index Document) bằng Google Docs trên cả hai nền tảng Windows và macOS.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Hỗ Trợ Đa Nền Tảng (Windows & macOS):**
> - Sinh viên thực hiện bài làm trên máy tính chạy **Windows** hoặc **macOS (MacBook)** thông qua bộ ứng dụng đám mây **Google Workspace**.
> - Nắm vững bảng tổng hợp phím tắt thao tác liên thông giữa các phần mềm theo bảng đối chiếu chi tiết bên dưới.

---

### 🧭 Bảng Đối Chiếu Thao Tác Tương Đương: Windows vs macOS

| Nghiệp Vụ Liên Thông Bộ Ứng Dụng | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Khóa tọa độ ô công thức Sheets ($)** | Nhấn phím **`F4`** | Nhấn **`Fn + F4`** (hoặc **`Cmd + T`**) |
| **Chèn siêu liên kết (Hyperlink Docs/Slides)** | Nhấn **`Ctrl + K`** | Nhấn **`Cmd + K`** |
| **Ngắt trang mới trong Docs** | Nhấn **`Ctrl + Enter`** | Nhấn **`Cmd + Enter`** |
| **Nhân bản slide trong Slides** | Nhấn **`Ctrl + D`** | Nhấn **`Cmd + D`** |
| **Nhóm đối tượng đồ họa (Group)** | Nhấn **`Ctrl + Alt + G`** | Nhấn **`Cmd + Option + G`** |
| **Dán liên kết biểu đồ Sheets vào Docs** | `Ctrl + V` ➔ Chọn **Link to spreadsheet** | `Cmd + V` ➔ Chọn **Link to spreadsheet** |
| **Chụp ảnh minh chứng nộp LMS** | Nhấn `Win + Shift + S` ➔ `Ctrl + V` | Nhấn `Cmd + Control + Shift + 4` ➔ `Cmd + V` |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Hoàn Thiện & Đồng Bộ Bộ Ba Sản Phẩm Số Liên Thông (Tỷ trọng: 40%)
1. **Bảng tính dự toán ngân sách trên Google Sheets:**
   - Xây dựng bảng dữ liệu thu chi gồm ít nhất 15 dòng dữ liệu nghiệp vụ (Mã khoản mục, Tên hạng mục, Đơn vị tính, Số lượng, Đơn giá, Thành tiền, Nhóm chi phí, Tình trạng thanh toán).
   - Thiết lập đầy đủ công thức tự động: Khóa tọa độ tuyệt đối (`$` bằng phím `F4` trên Windows / `Fn + F4` trên macOS), tính tổng (`SUM`), giá trị trung bình (`AVERAGE`), tổng có điều kiện (`SUMIF`), hàm logic phân loại (`IF`).
   - Định dạng tiền tệ chuẩn mực (Việt Nam Đồng `₫`), kẻ bảng ngay ngắn, và tạo 01 biểu đồ cột (Column Chart) hoặc biểu đồ tròn thể hiện cơ cấu chi phí.
2. **Bản Đề án Kế hoạch Hoàn chỉnh trên Google Docs (3-5 trang):**
   - Thiết lập khổ giấy **A4**, chế độ Pages, căn lề chuẩn `2.0 - 2.0 - 3.0 - 2.0 cm`, font chữ **Arial** (`11pt`) hoặc **Times New Roman** (`12pt`), giãn dòng `1.15 lines`.
   - Sử dụng hệ thống **Styles phân cấp (Heading 1, Heading 2, Heading 3)** để tạo **Mục lục tự động (Table of Contents)** có số trang và liên kết nhấp chuột (Clickable links).
   - Thiết lập **Header & Footer**: Đánh số trang tự động ở góc phải chân trang (khác trang bìa), đầu trang ghim tên đề án.
   - Sao chép biểu đồ chi phí từ Google Sheets và dán (Paste) vào tài liệu Google Docs với tùy chọn **Liên kết với bảng tính (Link to spreadsheet)** để biểu đồ tự động cập nhật khi dữ liệu Sheets thay đổi.
3. **Bộ Slide Trình Chiếu Pitch Deck trên Google Slides (5-7 slide):**
   - Tỷ lệ khung hình **16:9**, ứng dụng công cụ **Edit theme (Slide Master)** để cài đặt đồng bộ phông chữ, màu sắc nhận diện và logo dự án.
   - Thiết kế các slide nội dung theo cấu trúc trực quan **Bento Grid**, chèn các con số thống kê trọng tâm và biểu đồ từ Google Sheets.
   - Soạn thảo kịch bản thuyết minh chi tiết trong phần **Ghi chú của người thuyết trình (Speaker Notes)** ở từng trang slide.

---

### Nhiệm Vụ 2: Tổ Chức Không Gian Lưu Trữ & Ma Trận Phân Quyền Google Drive (Tỷ trọng: 35%)
1. **Xây dựng cây thư mục dự án chuẩn hóa 3 tầng trên Google Drive:**
   ```text
   [MãDựÁn]_[MSSV]_[HoVaTen]_DigitalPortfolio/
   ├── 01_Du_Lieu_Nguon/
   ├── 02_Tai_Lieu_Lam_Viec/
   │   ├── 01_Bang_Tinh_Ngan_Sach.gsheet
   │   ├── 02_De_An_Ke_Hoach.gdoc
   │   └── 03_Pitch_Deck_Trinh_Chieu.gslides
   └── 03_An_Pham_Xuat_Ban_PDF/
       ├── 01_Bang_Tinh_Ngan_Sach.pdf
       ├── 02_De_An_Ke_Hoach.pdf
       └── 03_Pitch_Deck_Trinh_Chieu.pdf
   ```
2. **Cấu hình phân quyền chia sẻ đa cấp (Access Control):**
   - Thư mục làm việc `02_Tai_Lieu_Lam_Viec`: Cấu hình chia sẻ đích danh qua email cho Giảng viên hướng dẫn với quyền **Người nhận xét (Commenter)**.
   - Thư mục xuất bản `03_An_Pham_Xuat_Ban_PDF`: Cấu hình chia sẻ liên kết ở quyền **Người xem (Viewer)** cho công chúng, đồng thời kích hoạt tùy chọn *"Người xem và người nhận xét có thể nhìn thấy tùy chọn tải xuống, in và sao chép"* để hạn chế sao chép trái phép nếu là tài liệu nội bộ.

---

### Nhiệm Vụ 3: Tạo Trang Điều Hướng Danh Mục Sản Phẩm (Portfolio Index Page) (Tỷ trọng: 25%)
- Tạo 01 trang văn bản Google Docs tóm tắt danh mục dự án:
  - Bảng tổng hợp thông tin dự án (Tên đề án, Thành viên, Mục tiêu cốt lõi).
  - Bảng ma trận 3 sản phẩm số (Sheets, Docs, Slides) kèm siêu liên kết (**Hyperlink - `Ctrl + K` trên Windows / `Cmd + K` trên macOS**) dẫn trực tiếp đến từng tệp đang lưu trên Google Drive.
  - Hướng dẫn truy cập và ghi chú về các điểm nổi bật của từng sản phẩm.
- Xuất bản toàn bộ 3 sản phẩm và trang Index ra tệp định dạng **PDF**, tải lên thư mục `03_An_Pham_Xuat_Ban_PDF`.
- Nộp đường liên kết thư mục Google Drive Portfolio hoàn chỉnh lên cổng học tập LMS.

---

## 📋 Hướng Dẫn Hình Thức & Tiêu Chí Đánh Giá

### 1. Hình Thức Nộp Bài:
- 01 Đường liên kết truy cập thư mục Google Drive Portfolio (thiết lập đúng quyền hạn truy cập để Giảng viên mở chấm được bài).
- 01 Tệp PDF tóm tắt danh mục Portfolio Index Page nộp trực tiếp lên LMS.

### 2. Tiêu Chí Đánh Giá Chi Tiết (Rubric Chấm Điểm):

| Tiêu Chí | Mức Đạt Xuất Sắc (8.5 - 10) | Mức Đạt Khá (7.0 - 8.4) | Mức Cần Hoàn Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Chất lượng Bảng tính Sheets & Biểu đồ (30%)** | Dữ liệu thu chi chuẩn mực; công thức tự động (`SUM`, `AVERAGE`, `SUMIF`, `IF`, `$`) vận hành chính xác 100%; định dạng tiền tệ đẹp mắt; biểu đồ trực quan, liên kết động mượt mà. | Đầy đủ dữ liệu và công thức cơ bản nhưng còn sai sót ở hàm điều kiện hoặc định dạng tiền tệ chưa đồng bộ; biểu đồ chưa tối ưu. | Thiếu công thức tự động (nhập số thủ công); không khóa tọa độ ô; không vẽ được biểu đồ. |
| **Văn bản Đề án Docs & Thể thức (30%)** | Thể thức A4 chuẩn `2-2-3-2 cm`; hệ thống Styles Heading tạo Mục lục tự động chuẩn xác; Header & Footer tách bìa hoàn hảo; nhúng biểu đồ động từ Sheets hiển thị sắc nét. | Soạn thảo đúng thể thức nhưng Mục lục chưa cập nhật số trang; Header & Footer chưa tách biệt được trang bìa; biểu đồ dán dạng ảnh tĩnh. | Sai lề trang; dùng phím cách để thụt lề; gõ mục lục thủ công bằng tay; không nhúng biểu đồ. |
| **Slide Pitch Deck & Nhận diện (20%)** | Tỷ lệ 16:9, quản trị đồng bộ qua Slide Master/Theme; bố cục Bento Grid hiện đại; trực quan hóa số liệu xuất sắc; Speaker Notes chi tiết và chuyên nghiệp. | Slide đúng tỷ lệ 16:9 nhưng màu sắc và phông chữ chưa đồng bộ qua Slide Master; có Speaker Notes nhưng còn sơ lược. | Thiết kế slide lộn xộn, quá tải chữ; không dùng Slide Master; thiếu kịch bản Speaker Notes. |
| **Không gian Drive, Phân quyền & Index (20%)** | Cây thư mục 3 tầng quy chuẩn; phân quyền truy cập chuẩn xác; trang Index có siêu liên kết (`Ctrl+K` / `Cmd+K`) hoạt động tốt; xuất bản đầy đủ tệp PDF. | Cây thư mục đúng nhưng phân quyền còn nhầm lẫn; trang Index chưa gắn đủ liên kết trực tiếp. | Thư mục Drive lộn xộn, trống rỗng; đường link bị khóa quyền truy cập riêng tư; thiếu tệp PDF. |

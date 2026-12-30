# Bài tập về nhà Session 03: Thực hành soạn thảo và định dạng văn bản

<div style="background: linear-gradient(135deg, #fdf4ff, #fae8ff); border-left: 6px solid #c026d3; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #4a044e; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>📘</span> Tình Huống Thực Tế: Chuẩn Hóa Cẩm Nang Onboarding Nhân Sự Dài 5 Trang (Windows & macOS)
  </h3>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7;">
    Phòng Nhân sự và Chuyển đổi số của doanh nghiệp vừa biên soạn một bản thảo dài 5 trang: <strong>"Sổ Tay Chào Đón &amp; Hướng Dẫn Tiếp Nhận Nhân Viên Mới (Employee Onboarding Handbook)"</strong>. Hiện tại tài liệu này được ghép nối từ nhiều nguồn: Chưa có trang bìa quy chuẩn, chưa có mục lục tự động, các tiêu đề mục gõ to bằng tay thay vì dùng Styles, bảng danh mục trang thiết bị bàn giao dài 2 trang bị mất tiêu đề khi sang trang, và số trang hiển thị lộ cả ở trang bìa.
  </p>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7; margin-bottom: 0;">
    Nhiệm vụ của bạn là vận dụng toàn diện kỹ thuật quản trị văn bản trang dài trong <strong>Google Docs</strong>: Thiết lập hệ thống Styles phân cấp, ngắt trang chuyên nghiệp bằng phím tắt, tạo mục lục tự động có số trang, ghim hàng tiêu đề bảng (Pin Header Row), và đánh số trang chuẩn mực với Different First Page trên cả hai hệ điều hành Windows và macOS.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Hỗ Trợ Đa Nền Tảng (Windows & macOS):**
> - Sinh viên thực hiện bài làm trên máy tính chạy **Windows** hoặc **macOS (MacBook)** thông qua trình duyệt web trên **Google Docs**.
> - Nắm vững hệ thống phím tắt phân cấp Heading và thao tác ngắt trang tương đương giữa hai nền tảng theo bảng đối chiếu chi tiết bên dưới.

---

### 🧭 Bảng Đối Chiếu Thao Tác Tương Đương: Windows vs macOS

| Nghiệp Vụ Google Docs Trang Dài | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Ngắt trang mới (Page Break)** | Nhấn **`Ctrl + Enter`** | Nhấn **`Cmd + Enter`** |
| **Áp dụng kiểu Tiêu đề 1 (Heading 1)** | `Ctrl + Alt + 1` | `Cmd + Option + 1` |
| **Áp dụng kiểu Tiêu đề 2 (Heading 2)** | `Ctrl + Alt + 2` | `Cmd + Option + 2` |
| **Áp dụng kiểu Văn bản thường (Normal)** | `Ctrl + Alt + 0` | `Cmd + Option + 0` |
| **Căn đều hai bên (Justify)** | `Ctrl + Shift + J` | `Cmd + Shift + J` |
| **Chèn Mục lục tự động** | `Chèn ➔ Mục lục (Insert ➔ Table of contents)` | `Chèn ➔ Mục lục (Insert ➔ Table of contents)` |
| **Ghim tiêu đề bảng khi tràn trang** | Chuột phải ➔ Thuộc tính bảng ➔ Tích **Ghim hàng tiêu đề** | Chạm 2 ngón tay ➔ Thuộc tính bảng ➔ Tích **Ghim hàng tiêu đề** |
| **Tách trang bìa (Ẩn Header/Số trang)** | Tích chọn **Trang đầu tiên khác nhau (Different first page)** | Tích chọn **Trang đầu tiên khác nhau (Different first page)** |
| **Chụp ảnh màn hình nộp minh chứng** | Nhấn `Win + Shift + S` ➔ `Ctrl + V` | Nhấn `Cmd + Control + Shift + 4` ➔ `Cmd + V` |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Quản Trị Hệ Thống Styles Phân Cấp & Bố Cục Trang Dài (Tỷ trọng: 35%)
- Thiết lập Trang 1 là **Trang Bìa Sổ Tay**: Tiêu đề in hoa đậm nét, có đầy đủ logo, thông tin doanh nghiệp, năm phát hành, căn giữa trang trọng.
- Định cấu hình và áp dụng thống nhất hệ thống Styles:
  - **Heading 1**: Cỡ chữ `16pt`, in đậm, màu xanh Navy đậm (`#1e3a8a`), khoảng cách trước `12pt`, sau `6pt`. Phím tắt: `Ctrl + Alt + 1` (Windows) / `Cmd + Option + 1` (macOS).
  - **Heading 2**: Cỡ chữ `13pt - 14pt`, in đậm, màu xám đậm (`#1f2937`), sau `4pt`. Phím tắt: `Ctrl + Alt + 2` (Windows) / `Cmd + Option + 2` (macOS).
  - **Normal text**: Cỡ chữ `12pt`, Times New Roman, line spacing 1.5, space after 6pt, căn đều Justify (`Ctrl + Shift + J` / `Cmd + Shift + J`).
- Sử dụng phím tắt **Ngắt trang (`Ctrl + Enter` trên Windows / `Cmd + Enter` trên macOS)** để đẩy từng Chương lớn sang đầu trang mới. Tuyệt đối không bấm phím Enter nhiều lần liên tiếp để đẩy trang.

---

### Nhiệm Vụ 2: Mục Lục Tự Động & Ghim Tiêu Đề Bảng Biểu Kéo Dài (Tỷ trọng: 35%)
- Chèn **Mục lục tự động (Table of Contents)** tại Trang 2 (ngay sau trang bìa), hiển thị đầy đủ các cấp độ Heading 1, Heading 2 kèm số trang thẳng hàng bên phải.
- Xây dựng bảng danh mục trang thiết bị và tài nguyên số bàn giao cho nhân sự (gồm 12-15 dòng, kéo dài qua 2 trang):
  - Kẻ bảng 5 cột: `STT | Tên Thiết Bị / Tài Nguyên | Đơn Vị Cấp Phát | Thời Hạn Bàn Giao | Tình Trạng`.
  - Kích hoạt tính năng **Ghim hàng tiêu đề (Pin header row / Repeat header rows)** trong bảng:
    - Nhấp chuột phải (hoặc chạm 2 ngón trên Mac) vào dòng đầu tiên của bảng ➔ Chọn **Table properties (Thuộc tính bảng)** ➔ Thẻ **Row (Hàng)** ➔ Đánh dấu ô **Pin header row (Ghim hàng tiêu đề)** để tiêu đề tự động lặp lại khi sang trang mới.

---

### Nhiệm Vụ 3: Header, Footer, Đánh Số Trang & Xuất Bản Kỹ Thuật Số (Tỷ trọng: 30%)
- Thiết lập **Header**: Ghi tên sổ tay *"Cẩm Nang Onboarding Nhân Sự 2026"* (cỡ `9pt`, in nghiêng, căn phải).
- Thiết lập **Footer**: Đánh số trang tự động ở góc dưới bên phải (`Chèn ➔ Số trang ➔ Góc dưới bên phải`).
- Kích hoạt tùy chọn **Trang đầu tiên khác nhau (Different first page)**: Ẩn hoàn toàn Header, Footer và số trang trên trang bìa. Trang 2 bắt đầu hiển thị mạch lạc.
- Xuất bản tệp PDF (`SSK102_S03_BTVN_Onboarding_[HọVàTên].pdf`) và gửi kèm liên kết Google Docs (quyền Commenter).

---

## 📋 Hướng Dẫn Hình Thức & Tiêu Chí Đánh Giá

### 1. Hình Thức Nộp Bài:
- Sản phẩm nộp bao gồm: 01 đường link Google Docs (quyền Commenter) + 01 tệp xuất bản định dạng PDF tải lên LMS.

### 2. Tiêu Chí Đánh Giá Chi Tiết (Rubric Chấm Điểm):

| Tiêu Chí | Mức Đạt Xuất Sắc (8.5 - 10) | Mức Đạt Khá (7.0 - 8.4) | Mức Cần Hoàn Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Quản trị Styles & Bố cục trang dài** | Trang bìa ấn tượng; cấu hình Styles Heading 1, 2 thống nhất 100%; sử dụng `Ctrl + Enter` / `Cmd + Enter` ngắt trang chuẩn mực; căn đều Justify toàn bài. | Có gán Heading nhưng còn vài chỗ định dạng tay; ngắt trang cơ bản tốt. | Không dùng Styles (chỉ chỉnh cỡ chữ); ngắt trang bằng phím Enter liên tiếp; văn bản vỡ trang. |
| **Mục lục & Ghim tiêu đề bảng** | Mục lục tự động cập nhật đúng trang; bảng biểu dài sang trang lặp lại hàng tiêu đề (Pin header row) thành công. | Mục lục tự động đúng nhưng vị trí chưa chuẩn; bảng biểu có lặp tiêu đề nhưng căn lề cột chưa đẹp. | Tự gõ mục lục thủ công; bảng biểu tràn trang không có tiêu đề lặp lại. |
| **Header/Footer & Tách trang bìa** | Header/Footer đầy đủ; bật Different First Page giấu sạch số trang ở bìa; xuất PDF sắc nét và link mở đúng quyền. | Đánh được số trang nhưng còn để lộ số trang mờ trên bìa; nộp đủ link và PDF. | Thiếu số trang hoặc Header/Footer; không biết cách tách bìa; link bị khóa. |

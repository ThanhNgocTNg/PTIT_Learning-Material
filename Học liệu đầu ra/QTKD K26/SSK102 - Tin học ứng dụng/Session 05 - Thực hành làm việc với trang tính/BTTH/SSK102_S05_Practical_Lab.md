# Bài tập Thực hành Session 05: Thực hành làm việc với trang tính theo mẫu

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 6px solid #16a34a; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #14532d; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>📊</span> Bối Cảnh Nghiệp Vụ Phân Tích Dữ Liệu Bán Lẻ
  </h3>
  <p style="font-size: 1.05em; color: #14532d; line-height: 1.7;">
    Bạn đang đảm nhiệm vai trò chuyên viên phân tích dữ liệu bán lẻ (Retail Data Analyst) tại chuỗi cửa hàng công nghệ. Ban giám đốc yêu cầu bạn xử lý và chuẩn hóa dữ liệu bán hàng cuối tháng từ một báo cáo thô gồm 20 giao dịch. Báo cáo hiện tại chỉ có Mã sản phẩm và Số lượng, thiếu toàn bộ thông tin về Tên sản phẩm, Đơn giá và chưa có cơ chế tính chiết khấu tự động.
  </p>
  <p style="font-size: 1.05em; color: #14532d; line-height: 1.7; margin-bottom: 0;">
    Nhiệm vụ của bạn là sử dụng <strong>Google Sheets</strong> để: Tra cứu tự động thông tin sản phẩm bằng hàm <strong>VLOOKUP</strong>, thiết lập chính sách chiết khấu bằng hàm <strong>IF</strong>, thống kê đa chiều với <strong>SUMIFS/COUNTIFS</strong>, và cuối cùng xây dựng một bảng điều khiển động bằng <strong>PivotTable</strong> kết hợp <strong>Slicer</strong> để phục vụ báo cáo quản trị.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Kỷ Luật Thiết Lập Bảng Tính & Tương Thích Đa Nền Tảng (Windows & macOS):**
> - **Hỗ trợ đầy đủ 100% cho cả 2 hệ điều hành**: Sinh viên sử dụng máy tính chạy **Windows** hoặc **macOS (MacBook)** đều thực hiện đầy đủ các nhiệm vụ theo bảng đối chiếu thao tác tương đương bên dưới.
> - **Thao tác cố định ô ($) trên macOS**: Bàn phím MacBook mặc định hàng phím F1-F12 được gán cho các tính năng hệ thống (độ sáng, âm lượng, Spotlight). Do đó, để khóa tham chiếu tuyệt đối, sinh viên dùng Mac bấm tổ hợp **`Fn + F4`** hoặc phím tắt **`Cmd + T`** trong Google Sheets.
> - **Định dạng Quốc gia (Locale)**: Kiểm tra tại `Tệp ➔ Cài đặt`. Nếu Locale là *Hoa Kỳ (US)*, sử dụng dấu phẩy `,` ngăn cách đối số hàm; nếu là *Việt Nam*, sử dụng dấu chấm phẩy `;`.

---

### 🧭 Bảng Đối Chiếu Thao Tác & Phím Tắt Tương Đương: Windows vs macOS

| Nghiệp Vụ Kỹ Thuật | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Khóa tuyệt đối dải ô ($ trong VLOOKUP)** | Nhấn phím **`F4`** | Nhấn phím **`Fn + F4`** (hoặc tổ hợp **`Cmd + T`**) |
| **Tạo bảng tổng hợp PivotTable** | `Chèn ➔ Bảng tổng hợp` | `Chèn ➔ Bảng tổng hợp` |
| **Chèn bộ lọc tương tác (Slicer)** | `Dữ liệu ➔ Thêm bộ điều khiển bộ lọc` | `Dữ liệu ➔ Thêm bộ điều khiển bộ lọc` |
| **Tự động điền công thức (AutoFill)** | Nhấp đúp vào Fill handle | Nhấp đúp vào Fill handle |
| **Thao tác Menu chuột phải** | Nhấp chuột phải | Chạm 2 ngón tay trên Trackpad |
| **Hoàn tác / Làm lại (Undo / Redo)** | `Ctrl + Z` / `Ctrl + Y` | `Cmd + Z` / `Cmd + Shift + Z` |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Thiết Lập Cấu Trúc Đa Sheet & Chuẩn Hóa Dữ Liệu Đầu Vào
1. **Khởi tạo và đặt tên tệp:**
   - Tạo một tệp Google Sheets mới, đặt tên tệp: `SSK102_Lab05_[MãSV]_[HọVaTên]`.
   - Tạo **02 trang tính (Sheets)** riêng biệt và đổi tên:
     - Sheet 1 đặt tên là: **`Data_GiaoDich`** (Trang dữ liệu bán hàng).
     - Sheet 2 đặt tên là: **`DM_SanPham`** (Trang danh mục tham chiếu sản phẩm).
2. **Khởi tạo dữ liệu danh mục:**
   - Sao chép dữ liệu danh mục sản phẩm (từ Bộ Dữ Liệu Nguồn bên dưới) vào Sheet `DM_SanPham`.
3. **Nhập dữ liệu giao dịch và tạo Dropdown:**
   - Sao chép 20 bản ghi giao dịch thô vào Sheet `Data_GiaoDich`.
   - **Áp dụng Data Validation:** Thiết lập danh sách thả xuống (Dropdown) cho cột *Chi Nhánh* (`C2:C21`) lấy dữ liệu trực tiếp từ một danh sách tùy chỉnh gồm: `Hà Nội`, `Đà Nẵng`, `TP.HCM`.

---

### Nhiệm Vụ 2: Tra Cứu Tự Động & Hàm Logic Xử Lý Bán Hàng
1. **Tra cứu Tên sản phẩm và Đơn giá (VLOOKUP):**
   - Tại cột E (`Tên Sản Phẩm`), sử dụng hàm **`VLOOKUP`** để tự động dò tìm Tên sản phẩm dựa vào *Mã Sản Phẩm* ở cột D đối chiếu sang bảng `DM_SanPham`.
   - Lặp lại thao tác VLOOKUP tương tự cho cột F (`Đơn Giá`).
   - *Lưu ý bắt buộc:* Bôi đen dải ô bảng tham chiếu (ví dụ `DM_SanPham!A2:C6`) và nhấn ngay **`F4`** (hoặc `Fn+F4`/`Cmd+T`) để khóa tuyệt đối trước khi đóng công thức.
2. **Tính Chiết khấu bằng hàm Logic đa điều kiện (IF):**
   - Tại cột G (`% Chiết Khấu`), thiết lập chính sách sau bằng hàm **`IF`** lồng nhau:
     - Nếu `Số Lượng >= 10`: Chiết khấu `10%`.
     - Nếu `Số Lượng >= 5`: Chiết khấu `5%`.
     - Còn lại: Chiết khấu `0%`.
   - Cú pháp tham khảo: `=IF(CộtSốLượng >= 10, 10%, IF(CộtSốLượng >= 5, 5%, 0%))`
3. **Tính Thành Tiền Thực Thu:**
   - Cột H (`Thành Tiền`): Thiết lập công thức `= Đơn Giá × Số Lượng × (1 - % Chiết Khấu)`.
   - Sao chép công thức cho toàn bộ 20 giao dịch và định dạng cột Thành Tiền sang kiểu tiền tệ Việt Nam (₫), căn lề phải tự nhiên.

---

### Nhiệm Vụ 3: Thống Kê Phức Hợp (SUMIFS & COUNTIFS)
Tại các khoảng trống phía dưới cùng của Sheet `Data_GiaoDich` (hoặc tạo một bảng phụ nhỏ):
1. **Tổng hợp đa điều kiện (SUMIFS):**
   - Lập công thức tính Tổng doanh thu (Thành Tiền) riêng cho chi nhánh **Hà Nội**.
   - Cú pháp: `=SUMIFS(CộtThànhTiền, CộtChiNhánh, "Hà Nội")`
2. **Đếm giao dịch có điều kiện (COUNTIFS):**
   - Đếm xem có bao nhiêu đơn hàng mua với Số lượng `>= 5` tại chi nhánh **TP.HCM**.
   - Cú pháp: `=COUNTIFS(CộtChiNhánh, "TP.HCM", CộtSốLượng, ">=5")`

---

### Nhiệm Vụ 4: Xây Dựng PivotTable & Bộ Điều Khiển Slicer
1. **Khởi tạo Bảng tổng hợp (PivotTable):**
   - Bôi đen toàn bộ dữ liệu tại `Data_GiaoDich`, vào `Chèn ➔ Bảng tổng hợp`. Chọn chèn sang một Trang tính mới và đổi tên trang tính đó thành `Dashboard`.
   - Thiết lập PivotTable:
     - **Hàng (Rows)**: `Tên Sản Phẩm`.
     - **Giá trị (Values)**: `Thành Tiền` (chọn hàm SUM để tính tổng doanh thu).
2. **Chèn Bộ điều khiển (Slicer):**
   - Đứng tại Sheet `Dashboard`, vào `Dữ liệu ➔ Thêm bộ điều khiển bộ lọc (Add a slicer)`.
   - Cài đặt Slicer cho cột **Chi Nhánh**.
   - Trải nghiệm lọc dữ liệu: Thử chọn chỉ xem doanh thu của "Đà Nẵng" và quan sát PivotTable tự động cập nhật số liệu tương tác.
3. **Phân Quyền Truy Cập & Nộp Bài:**
   - Bấm vào nút **Chia sẻ (Share)** ở góc trên bên phải.
   - Tại mục *Quyền truy cập chung*, chọn **Bất kỳ ai có đường liên kết** với vai trò **Người nhận xét (Commenter)**.
   - Sao chép đường liên kết và nộp lên hệ thống học tập LMS.

---

## 📋 BỘ DỮ LIỆU NGUỒN CHUẨN HÓA (STANDARDIZED DATASET)

**1. Sheet `DM_SanPham` (Nhập tại ô A1:C5)**

| Mã Sản Phẩm | Tên Sản Phẩm | Đơn Giá (VNĐ) |
| :--- | :--- | :--- |
| SP01 | Laptop ThinkPad X1 | 35.000.000 |
| SP02 | Màn hình Dell UltraSharp | 12.000.000 |
| SP03 | Bàn phím cơ Keychron | 2.500.000 |
| SP04 | Chuột không dây Logitech | 1.800.000 |

**2. Sheet `Data_GiaoDich` (Sao chép vào từ hàng 1 đến hàng 21)**

| Mã GD | Ngày Bán | Chi Nhánh | Mã Sản Phẩm | Số Lượng | Tên Sản Phẩm | Đơn Giá | % Chiết Khấu | Thành Tiền |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GD001 | 01/10/2026 | Hà Nội | SP01 | 2 | | | | |
| GD002 | 02/10/2026 | TP.HCM | SP02 | 5 | | | | |
| GD003 | 02/10/2026 | Đà Nẵng | SP04 | 12 | | | | |
| GD004 | 03/10/2026 | Hà Nội | SP03 | 8 | | | | |
| GD005 | 04/10/2026 | TP.HCM | SP01 | 1 | | | | |
| GD006 | 05/10/2026 | TP.HCM | SP02 | 15 | | | | |
| GD007 | 06/10/2026 | Hà Nội | SP04 | 4 | | | | |
| GD008 | 08/10/2026 | Đà Nẵng | SP03 | 6 | | | | |
| GD009 | 09/10/2026 | TP.HCM | SP01 | 10 | | | | |
| GD010 | 10/10/2026 | Hà Nội | SP02 | 3 | | | | |
| GD011 | 11/10/2026 | Đà Nẵng | SP04 | 7 | | | | |
| GD012 | 12/10/2026 | TP.HCM | SP03 | 2 | | | | |
| GD013 | 13/10/2026 | Hà Nội | SP01 | 4 | | | | |
| GD014 | 15/10/2026 | TP.HCM | SP02 | 8 | | | | |
| GD015 | 16/10/2026 | Đà Nẵng | SP04 | 1 | | | | |
| GD016 | 17/10/2026 | Hà Nội | SP03 | 11 | | | | |
| GD017 | 18/10/2026 | TP.HCM | SP01 | 6 | | | | |
| GD018 | 19/10/2026 | Hà Nội | SP02 | 9 | | | | |
| GD019 | 20/10/2026 | Đà Nẵng | SP04 | 14 | | | | |
| GD020 | 21/10/2026 | TP.HCM | SP03 | 5 | | | | |

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ CHI TIẾT (RUBRIC ĐÁNH GIÁ)

| Tiêu Chí Đánh Giá | Xuất Sắc (8.5 - 10) | Khá (7.0 - 8.4) | Cần Cải Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Tra cứu VLOOKUP & Hàm IF** | Tra cứu chuẩn xác Tên và Đơn giá, khóa dải ô bảng phụ hoàn hảo bằng phím F4 (hoặc Fn+F4); viết đúng logic hàm IF lồng nhau tính chiết khấu. | VLOOKUP đúng nhưng quên cố định bảng tham chiếu dẫn đến lỗi #N/A khi kéo xuống; hàm IF tính sai 1 khoảng bậc. | Gõ tay dữ liệu thay vì dùng hàm VLOOKUP; không viết được hàm IF. |
| **Thống kê SUMIFS & COUNTIFS** | Áp dụng chính xác cú pháp thống kê đa điều kiện, ra kết quả chuẩn và định dạng tiền tệ đẹp mắt. | Dùng đúng hàm nhưng sai kiểu dữ liệu điều kiện (quên để chữ trong ngoặc kép). | Không thống kê được bằng hàm, cộng tay thủ công. |
| **Dashboard (PivotTable & Slicer)** | PivotTable gom nhóm chuẩn xác; Slicer tương tác mượt mà, phản hồi đúng khi lọc theo chi nhánh. | Làm được PivotTable nhưng chưa biết cách chèn Slicer. | Không tạo được PivotTable. |
| **Chia sẻ & Tính toàn vẹn** | Chia sẻ đường link đúng quyền Commenter; bố cục bảng gọn gàng, định dạng số chuẩn. | Chia sẻ đường link nhưng đặt quyền Viewer. | Link bị khóa (Restricted) hoặc sao chép bài của người khác. |

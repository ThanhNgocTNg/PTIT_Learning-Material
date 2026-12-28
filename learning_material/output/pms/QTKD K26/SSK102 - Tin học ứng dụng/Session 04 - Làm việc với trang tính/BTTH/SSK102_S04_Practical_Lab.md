# Bài tập Thực hành Session 04: Xây dựng và Xử lý Bảng tính Doanh thu Bán lẻ trên Google Sheets

<div style="background: linear-gradient(135deg, #f0fdfa, #ccfbf1); border-left: 6px solid #0d9488; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #134e4a; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>📊</span> Bối Cảnh Thực Hành Nghiệp Vụ
  </h3>
  <p style="font-size: 1.05em; color: #115e59; line-height: 1.7;">
    Bạn đang làm việc tại bộ phận Kế toán - Phân tích dữ liệu bán hàng của chuỗi siêu thị bán lẻ Rikkei Mart. Quản lý cửa hàng vừa chuyển cho bạn bảng dữ liệu thô ghi nhận các giao dịch bán hàng thiết bị công nghệ trong tuần qua. Bảng dữ liệu này hiện chưa được định dạng kiểu số tiền tệ, các cột số lượng và đơn giá chưa có công thức tính Thành tiền, chưa tính tiền Thuế VAT và Doanh thu thực nhận sau chiết khấu.
  </p>
  <p style="font-size: 1.05em; color: #115e59; line-height: 1.7; margin-bottom: 0;">
    Nhiệm vụ của bạn là sử dụng <strong>Google Sheets</strong> để chuẩn hóa cấu trúc bảng tính: Thiết lập định dạng số liệu, cố định hàng tiêu đề (Freeze Panes), áp dụng các công thức tính toán và hàm thống kê (SUM, AVERAGE, MIN, MAX, COUNT/COUNTA), tạo quy tắc định dạng có điều kiện (Conditional Formatting) và thiết lập bộ lọc (Filter) phục vụ báo cáo quản trị.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Nguyên Tắc Quản Trị Dữ Liệu Bảng Tính & Tương Thích Đa Nền Tảng (Windows & macOS):**
> - **Hỗ trợ đầy đủ cho cả 2 hệ điều hành**: Sinh viên sử dụng máy tính chạy **Windows** hoặc **macOS (MacBook)** đều thao tác trên Google Sheets với các tổ hợp phím tắt và thiết lập tương ứng bên dưới.
> - Tuyệt đối không nhập thủ công kết quả tính toán. Toàn bộ các cột `Thành tiền`, `Chiết khấu`, `VAT`, `Thực thu` và dòng tổng cộng bắt buộc phải sử dụng công thức toán học và hàm bảng tính.
> - Cột số tiền phải có dấu phân cách hàng nghìn kèm ký hiệu tiền tệ `₫` hoặc `VNĐ`.
> - **Lưu ý định dạng Quốc gia (Locale)**: Vào `Tệp ➔ Cài đặt` kiểm tra Quốc gia. Nếu là *Hoa Kỳ (United States)*, dấu ngăn cách đối số trong hàm là dấu phẩy (`,`); nếu là *Việt Nam*, dấu ngăn cách là dấu chấm phẩy (`;`).

---

### 🧭 Bảng Đối Chiếu Thao Tác & Phím Tắt Tương Đương: Windows vs macOS

| Nghiệp Vụ Kỹ Thuật | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Khóa dải ô tuyệt đối ($ trong công thức)** | Nhấn phím **`F4`** | Nhấn phím **`Fn + F4`** (hoặc tổ hợp **`Cmd + T`**) |
| **Chỉnh sửa nội dung ô (Edit Cell)** | Nhấn phím **`F2`** | Nhấn phím **`Return` (Enter)** |
| **Xuống dòng trong cùng 1 ô (Line Break)** | `Alt + Enter` | `Option + Enter` (hoặc `Control + Option + Enter`) |
| **Sao chép công thức xuống dưới (Fill Down)** | Nhấp đúp vào góc Fill handle hoặc `Ctrl + D` | Nhấp đúp vào góc Fill handle hoặc `Cmd + D` |
| **Chèn hàng / cột mới** | `Ctrl + Alt + =` | `Cmd + Option + =` |
| **Chọn toàn bộ bảng tính (Select All)** | `Ctrl + A` | `Cmd + A` |
| **Định dạng Tiền tệ / Số** | Dùng thanh công cụ `123` hoặc menu `Định dạng ➔ Số ➔ Tiền tệ` | Dùng thanh công cụ `123` hoặc menu `Định dạng ➔ Số ➔ Tiền tệ` *(Tránh `Cmd + Shift + 4` vì trùng chụp màn hình Mac)* |
| **Thao tác Menu chuột phải trên ô** | Nhấp chuột phải | Chạm 2 ngón trên Trackpad hoặc `Control + Click` |
| **Hoàn tác / Làm lại (Undo / Redo)** | `Ctrl + Z` / `Ctrl + Y` | `Cmd + Z` / `Cmd + Shift + Z` |
| **Xuất tệp PDF bảng tính** | `Ctrl + P` hoặc `Tệp ➔ Tải xuống ➔ PDF` | `Cmd + P` hoặc `Tệp ➔ Tải xuống ➔ PDF` |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Chuẩn Hóa Cấu Trúc Bảng Tính & Định Dạng Dữ Liệu (30% Thang điểm)
1. **Thiết lập giao diện & Tiêu đề:**
   - Dòng 1-2: Tiêu đề bảng: **BẢNG TỔNG HỢP DOANH THU BÁN LẺ THIẾT BỊ CÔNG NGHỆ**, cỡ chữ `16pt`, in đậm, căn giữa bảng (sử dụng Merge Cells hoặc căn giữa vùng chọn).
   - Dòng tiêu đề cột: Nền màu xanh cổ vịt (`#0d9488`), chữ trắng in đậm, căn giữa chiều dọc và chiều ngang, bật tính năng **Wrap Text (Xuống dòng tự động)**.
2. **Cố định hàng (Freeze Rows):**
   - Cố định dòng tiêu đề cột (`Xem ➔ Cố định ➔ 1 hàng`) để khi cuộn trang xem danh sách dài, tiêu đề luôn được ghim cố định trên cùng.
3. **Định dạng kiểu dữ liệu chuyên nghiệp:**
   - Cột Ngày bán: Định dạng hiển thị kiểu ngày tháng Việt Nam `DD/MM/YYYY` (`Định dạng ➔ Số ➔ Ngày tùy chỉnh`).
   - Cột Số lượng: Định dạng Số nguyên, căn lề Phải.
   - Các cột Đơn giá, Thành tiền, Chiết khấu, VAT, Thực thu: Định dạng tiền tệ Việt Nam `#,##0 "₫"` (vào menu `Định dạng ➔ Số ➔ Tiền tệ tùy chỉnh`), căn lề Phải.
   - Cột Mã đơn, Mã nhân viên: Căn lề Giữa. Tên sản phẩm, Ngành hàng: Căn lề Trái.

---

### Nhiệm Vụ 2: Xây Dựng Công Thức Tính Toán & Hàm Thống Kê (35% Thang điểm)
1. **Xây dựng công thức tính toán theo dòng:**
   - `Thành tiền = Số lượng * Đơn giá` (Ví dụ tại ô F2: `=E2*F2`, chỉnh sửa ô bằng `F2` trên Windows / `Return` trên macOS).
   - `Tiền chiết khấu = Thành tiền * Tỷ lệ chiết khấu (%)`.
   - `Thuế VAT = (Thành tiền - Tiền chiết khấu) * 10%`.
   - `Doanh thu thực thu = (Thành tiền - Tiền chiết khấu) + Thuế VAT`.
   - Sao chép công thức nhanh xuống toàn bộ các hàng bên dưới bằng cách nhấp đúp chuột vào góc dưới bên phải ô (Fill handle) hoặc dùng phím tắt `Ctrl + D` (Windows) / `Cmd + D` (macOS).
2. **Ứng dụng khối hàm thống kê tổng hợp cuối bảng:**
   - Dòng **Tổng cộng**: Sử dụng hàm `=SUM(...)` tính tổng số lượng bán và tổng doanh thu thực thu.
   - Dòng **Doanh thu trung bình mỗi đơn**: Sử dụng hàm `=AVERAGE(...)`.
   - Dòng **Đơn hàng có giá trị cao nhất**: Sử dụng hàm `=MAX(...)`.
   - Dòng **Đơn hàng có giá trị thấp nhất**: Sử dụng hàm `=MIN(...)`.
   - Dòng **Tổng số giao dịch đã thực hiện**: Sử dụng hàm `=COUNT(...)` hoặc `=COUNTA(...)`.

---

### Nhiệm Vụ 3: Định Dạng Có Điều Kiện & Bộ Lọc Tương Tác (25% Thang điểm)
1. **Thiết lập Định dạng có điều kiện (Conditional Formatting):**
   - Vào menu `Định dạng ➔ Định dạng có điều kiện`.
   - Quy tắc 1: Tô màu nền xanh lá nhạt (`#dcfce7`) cho các ô tại cột `Doanh thu thực thu` có giá trị từ `15.000.000 ₫` trở lên (Đơn hàng lớn VIP).
   - Quy tắc 2: Tô màu chữ đỏ in đậm cho cột `Số lượng` đối với các đơn hàng có số lượng `>= 5` chiếc.
2. **Thiết lập Bộ lọc dữ liệu (Filter):**
   - Bật tính năng tạo bộ lọc (`Dữ liệu ➔ Tạo bộ lọc`).
   - Thực hành lọc dữ liệu theo điều kiện: Nhấp vào biểu tượng phễu lọc tại cột Ngành Hàng ➔ Chỉ tích chọn ngành hàng `Laptop & Máy tính`.

---

### Nhiệm Vụ 4: Trực Quan Hóa Dữ Liệu & Nộp Bài (10% Thang điểm)
1. **Chèn biểu đồ doanh thu:**
   - Quét chọn vùng dữ liệu ngành hàng và doanh thu thực thu ➔ Vào menu `Chèn ➔ Biểu đồ`.
   - Tạo một Biểu đồ cột (Column Chart) thể hiện So sánh Doanh thu thực thu giữa các Ngành hàng hoặc theo từng Nhân viên kinh doanh.
   - Đặt biểu đồ ngay ngắn bên dưới bảng tổng hợp, có tiêu đề biểu đồ rõ ràng.
2. **Chia sẻ và đóng gói:**
   - Chia sẻ liên kết Google Sheets ở chế độ **Người nhận xét (Commenter)**.
   - Xuất tệp bảng tính sang định dạng **PDF** (`Tệp ➔ Tải xuống ➔ Tài liệu PDF (.pdf)` hoặc `Ctrl + P` / `Cmd + P`), chọn khổ A4 ngang, căn giữa trang tính nộp kèm link.

---

## 📄 DỮ LIỆU BẢNG TÍNH THÔ ĐẦU VÀO (RAW DATA)

```text
Mã Đơn | Ngày Bán | Tên Sản Phẩm | Ngành Hàng | Số Lượng | Đơn Giá | Tỷ Lệ Chiết Khấu | Nhân Viên
DH001 | 01/09/2026 | Laptop Dell Vostro 5410 | Laptop & Máy tính | 2 | 18500000 | 5% | Hoàng Long
DH002 | 01/09/2026 | Chuột không dây Logitech M331 | Phụ kiện | 10 | 350000 | 10% | Thu Trang
DH003 | 02/09/2026 | Màn hình Dell 24 inch FHD | Màn hình | 3 | 3800000 | 0% | Minh Quân
DH004 | 02/09/2026 | Bàn phím cơ DareU EK87 | Phụ kiện | 5 | 650000 | 5% | Hoàng Long
DH005 | 03/09/2026 | Laptop Asus ZenBook 14 | Laptop & Máy tính | 1 | 24900000 | 8% | Thu Trang
DH006 | 03/09/2026 | Ổ cứng SSD Kingston 500GB | Linh kiện | 4 | 950000 | 0% | Minh Quân
DH007 | 04/09/2026 | Tai nghe chụp tai Sony WH-CH520 | Phụ kiện | 6 | 1200000 | 5% | Thu Trang
DH008 | 04/09/2026 | Laptop HP Pavilion 15 | Laptop & Máy tính | 2 | 16200000 | 5% | Hoàng Long
DH009 | 05/09/2026 | Màn hình cong Samsung 27 inch | Màn hình | 2 | 5200000 | 5% | Minh Quân
DH010 | 05/09/2026 | Webcam Logitech C920 FHD | Phụ kiện | 3 | 1750000 | 0% | Thu Trang
DH011 | 06/09/2026 | RAM Kingston Fury 16GB DDR4 | Linh kiện | 8 | 1100000 | 10% | Hoàng Long
DH012 | 06/09/2026 | Laptop MacBook Air M2 | Laptop & Máy tính | 1 | 26500000 | 0% | Minh Quân
```

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ CHI TIẾT (RUBRIC CHẤM ĐIỂM)

| Tiêu Chí Đánh Giá | Xuất Sắc (8.5 - 10) | Khá (7.0 - 8.4) | Cần Cải Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Cấu trúc bảng & Định dạng số (30%)** | Tiêu đề đẹp; cố định hàng chuẩn xác; định dạng chuẩn tiền tệ `#,##0 "₫"`, ngày tháng chuẩn Việt Nam; căn lề chuẩn mực (số phải, chữ trái, mã giữa) chuẩn xác trên cả Windows và macOS. | Cố định được hàng nhưng định dạng số thiếu ký hiệu tiền tệ hoặc căn lề cột số chưa sang phải. | Bảng tính lộn xộn, không cố định hàng; cột số tiền để dạng văn bản thô không phân cách hàng nghìn. |
| **Công thức & Hàm thống kê (35%)** | 100% các cột dùng công thức tính toán tự động chuẩn xác; hàm SUM, AVERAGE, MIN, MAX, COUNT áp dụng chính xác không có lỗi `#VALUE!`. | Tính đúng các cột nhưng áp dụng thiếu 1 hàm thống kê hoặc nhầm lẫn giữa COUNT và COUNTA. | Nhập kết quả bằng tay; công thức sai cú pháp hoặc gây lỗi tham chiếu `#REF!`. |
| **Định dạng có điều kiện & Lọc (25%)** | Cấu hình chuẩn xác 2 quy tắc Conditional Formatting; màu sắc hài hòa dễ quan sát; thiết lập bộ lọc hoạt động mượt mà. | Thiết lập được Conditional Formatting nhưng chọn sai dải ô hoặc phạm vi lọc chưa bao quát bảng. | Không làm được định dạng có điều kiện hoặc tô màu thủ công bằng tay. |
| **Biểu đồ & Đóng gói nộp bài (10%)** | Biểu đồ trực quan, đặt đúng vị trí, nhãn số liệu rõ ràng; nộp liên kết Commenter và tệp PDF căn trang ngay ngắn. | Có biểu đồ nhưng thiếu tiêu đề trục; xuất PDF còn bị tràn cột sang trang thứ 2. | Không chèn được biểu đồ; link nộp bài bị khóa không có quyền truy cập. |

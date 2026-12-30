# Bài tập về nhà Session 04: Làm việc với trang tính

<div style="background: linear-gradient(135deg, #fdf4ff, #fae8ff); border-left: 6px solid #c026d3; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #4a044e; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>📈</span> Tình Huống Thực Tế: Xây Dựng Bảng Theo Dõi & Đánh Giá Doanh Số Chi Nhánh (Windows & macOS)
  </h3>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7;">
    Bạn đang là trợ lý dữ liệu tại chuỗi bán lẻ thiết bị số Rikkei Store. Ban Giám đốc yêu cầu bạn lập <strong>"Bảng Theo Dõi Doanh Số Bán Hàng &amp; Đánh Giá Hiệu Suất Tháng 9/2026"</strong> tổng hợp số liệu từ 4 chi nhánh (Cầu Giấy, Đống Đa, Hai Bà Trưng, Hà Đông). Dữ liệu gửi về hiện đang là các con số thô, chưa có công thức tính chỉ tiêu, chưa phân loại đơn hàng đạt/chưa đạt KPI và chưa có biểu đồ trực quan hóa để Ban Giám đốc quan sát nhanh trong cuộc họp điều hành.
  </p>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7; margin-bottom: 0;">
    Vận dụng kiến thức cơ bản về bảng tính trong <strong>Google Sheets</strong>, bạn cần chuẩn hóa toàn bộ dữ liệu, thiết lập công thức tính toán tự động, sử dụng khối hàm thống kê, áp dụng định dạng có điều kiện cảnh báo rủi ro và vẽ biểu đồ so sánh tăng trưởng doanh thu trên cả hai hệ điều hành Windows và macOS.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Hỗ Trợ Đa Nền Tảng (Windows & macOS):**
> - Sinh viên thực hiện bài làm trên máy tính chạy **Windows** hoặc **macOS (MacBook)** thông qua trình duyệt web trên **Google Sheets**.
> - Nắm vững phím tắt khóa tọa độ tham chiếu ô tuyệt đối và xử lý dấu phân cách đối số trong công thức giữa hai nền tảng theo bảng bên dưới.

---

### 🧭 Bảng Đối Chiếu Thao Tác Tương Đương: Windows vs macOS

| Nghiệp Vụ Google Sheets | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Khóa tọa độ ô tuyệt đối ($)** | Nhấn phím **`F4`** | Nhấn **`Fn + F4`** (hoặc tổ hợp phím **`Cmd + T`**) |
| **Chèn ngày tháng hiện tại** | Nhấn **`Ctrl + ;`** | Nhấn **`Cmd + ;`** |
| **Dán chỉ lấy giá trị (Paste Values)** | `Ctrl + Shift + V` | `Cmd + Shift + V` |
| **Chọn toàn bộ khối dữ liệu liên tục** | `Ctrl + Shift + Mũi tên` | `Cmd + Shift + Mũi tên` |
| **Tự động điền công thức (Auto-fill)** | Nhấp đúp chuột vào chấm xanh Fill handle | Nhấp đúp chạm nhẹ trên bàn di Trackpad |
| **Dấu phân cách hàm theo cài đặt** | Dấu phẩy (`,`) hoặc chấm phẩy (`;`) | Dấu phẩy (`,`) hoặc chấm phẩy (`;`) |
| **Chụp ảnh màn hình nộp minh chứng** | Nhấn `Win + Shift + S` ➔ `Ctrl + V` | Nhấn `Cmd + Control + Shift + 4` ➔ `Cmd + V` |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Chuẩn Hóa Cấu Trúc Bảng Tính & Định Dạng Tiền Tệ (Tỷ trọng: 35%)
- Khởi tạo bảng tính gồm tối thiểu 15 dòng dữ liệu giao dịch thuộc 4 chi nhánh.
- Cố định dòng tiêu đề cột (**Freeze 1 row**: `Xem ➔ Cố định ➔ 1 hàng`) để tiêu đề luôn hiển thị khi cuộn trang.
- Định dạng kiểu dữ liệu chuyên nghiệp:
  - Cột Ngày: Định dạng ngày tháng Việt Nam `DD/MM/YYYY`.
  - Cột Doanh số mục tiêu, Doanh số thực đạt, Chênh lệch, Hoa hồng: Định dạng tiền tệ `#,##0 "₫"`, căn lề Phải.
  - Cột Tỷ lệ hoàn thành KPI: Định dạng Phần trăm `0.0%`, căn lề Phải.
  - Cột Mã chi nhánh, Mã nhân viên: Căn lề Giữa.

---

### Nhiệm Vụ 2: Xây Dựng Công Thức Tự Động & Khối Hàm Thống Kê (Tỷ trọng: 35%)
- Xây dựng công thức theo từng dòng (sử dụng phím **`F4`** trên Windows hoặc **`Fn + F4` / `Cmd + T`** trên macOS khi cần cố định ô tham chiếu):
  - `Chênh lệch doanh số = Doanh số thực đạt - Doanh số mục tiêu`.
  - `Tỷ lệ hoàn thành KPI = Doanh số thực đạt / Doanh số mục tiêu`.
  - `Tiền thưởng hoa hồng`: Sử dụng công thức toán học hoặc hàm `=IF(Doanh số thực đạt >= Doanh số mục tiêu, Doanh số thực đạt * 2%, 0)`.
- Áp dụng khối hàm thống kê tổng hợp ở chân bảng:
  - `=SUM(...)`: Tính tổng doanh số mục tiêu và tổng doanh số thực đạt của toàn chuỗi.
  - `=AVERAGE(...)`: Tính doanh số trung bình mỗi đơn hàng.
  - `=MAX(...)` và `=MIN(...)`: Xác định doanh số cao nhất và thấp nhất trong tháng.
  - `=COUNT(...)` hoặc `=COUNTA(...)`: Đếm tổng số giao dịch đã xử lý.

---

### Nhiệm Vụ 3: Định Dạng Có Điều Kiện & Trực Quan Hóa Biểu Đồ (Tỷ trọng: 30%)
- Thiết lập **Conditional Formatting (Định dạng có điều kiện)**:
  - Quy tắc 1: Tô nền xanh lá nhạt (`#dcfce7`) cho các ô có `Tỷ lệ hoàn thành KPI >= 100%` (Vượt chỉ tiêu).
  - Quy tắc 2: Tô nền đỏ nhạt (`#fee2e2`) và chữ đỏ đậm cho các ô có `Tỷ lệ hoàn thành KPI < 80%` (Cảnh báo rủi ro).
- Tạo 01 **Biểu đồ cột (Column Chart)** so sánh Tổng doanh số thực đạt giữa 4 Chi nhánh, có nhãn dữ liệu (Data Labels) và tiêu đề biểu đồ chuẩn mực.
- Xuất bản file sang **PDF** và chia sẻ đường liên kết Google Sheets (quyền Commenter).

---

## 📋 Hướng Dẫn Hình Thức & Tiêu Chí Đánh Giá

### 1. Hình Thức Nộp Bài:
- Nộp đường link Google Sheets trực tuyến (quyền Commenter) + Tệp xuất bản PDF trang tính tải lên LMS.

### 2. Tiêu Chí Đánh Giá Chi Tiết (Rubric Chấm Điểm):

| Tiêu Chí | Mức Đạt Xuất Sắc (8.5 - 10) | Mức Đạt Khá (7.0 - 8.4) | Mức Cần Hoàn Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Cấu trúc & Định dạng bảng tính** | Freeze hàng chuẩn; định dạng tiền tệ `#,##0 "₫"` và phần trăm `%` đồng bộ; căn lề chuẩn mực (số phải, chữ trái, mã giữa). | Freeze được hàng; định dạng số có phân cách hàng nghìn nhưng thiếu ký hiệu tiền tệ. | Bảng tính lộn xộn; không freeze hàng; cột số tiền để dạng text thô, căn lề lộn xộn. |
| **Công thức & Hàm thống kê** | 100% dùng công thức tự động; hàm SUM, AVERAGE, MIN, MAX, COUNT áp dụng chuẩn xác không phát sinh lỗi. | Dùng công thức đúng phần lớn các cột; hàm thống kê làm đúng nhưng thiếu 1 chỉ số. | Gõ số thủ công bằng tay; công thức sai cú pháp hoặc gây lỗi `#VALUE!`, `#DIV/0!`. |
| **Định dạng có điều kiện & Biểu đồ** | Cấu hình 2 quy tắc Conditional Formatting màu sắc tinh tế; biểu đồ cột rõ ràng, nhãn số liệu chuẩn; nộp đủ link và PDF. | Thiết lập được định dạng có điều kiện; có biểu đồ nhưng thiếu nhãn dữ liệu hoặc xuất PDF bị vỡ trang. | Không làm được định dạng có điều kiện; không vẽ được biểu đồ; link nộp bài bị khóa. |

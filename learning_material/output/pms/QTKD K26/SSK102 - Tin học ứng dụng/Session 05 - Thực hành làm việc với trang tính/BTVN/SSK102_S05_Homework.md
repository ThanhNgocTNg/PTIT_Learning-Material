# Bài tập về nhà Session 05: Thực hành làm việc với trang tính

<div style="background: linear-gradient(135deg, #fdf4ff, #fae8ff); border-left: 6px solid #c026d3; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #4a044e; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>📊</span> Tình Huống Thực Tế: Xây Dựng Báo Cáo Phân Tích Bán Hàng Đa Chi Nhánh Bằng PivotTable (Windows & macOS)
  </h3>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7;">
    Bạn đang đảm nhận vị trí Chuyên viên Phân tích Dữ liệu Bán lẻ (Retail Data Analyst) tại Tập đoàn Thương mại Điện tử Rikkei. Giám đốc Kinh doanh vừa bàn giao cho bạn tệp dữ liệu gồm hơn 50 dòng giao dịch bán lẻ đa chi nhánh của quý vừa qua. Ban điều hành yêu cầu một bản <strong>Báo Cáo Quản Trị Kinh Doanh Đa Chiều</strong> để trả lời các câu hỏi chiến lược: Ngành hàng nào đóng góp doanh thu lớn nhất? Nhân viên nào đạt hiệu suất xuất sắc nhất? Và cơ cấu doanh thu theo từng tháng biến động ra sao?
  </p>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7; margin-bottom: 0;">
    Vận dụng các kỹ năng nâng cao đã học trong Session 04 và 05, bạn cần sử dụng <strong>Google Sheets</strong> để: Tự động tra cứu thông tin sản phẩm bằng hàm dò tìm (VLOOKUP / XLOOKUP), thống kê dữ liệu có điều kiện (SUMIFS, COUNTIFS), và thiết lập <strong>PivotTable kết hợp Bộ điều khiển Slicer</strong> thành một Dashboard báo cáo chuyên nghiệp trên cả hai hệ điều hành Windows và macOS.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Hỗ Trợ Đa Nền Tảng (Windows & macOS):**
> - Sinh viên thực hiện bài làm trên máy tính chạy **Windows** hoặc **macOS (MacBook)** thông qua trình duyệt web trên **Google Sheets**.
> - Nắm vững phím tắt cố định dải ô tuyệt đối `$A$1:$D$20` và thao tác chèn Slicer, PivotTable giữa hai nền tảng theo bảng đối chiếu chi tiết bên dưới.

---

### 🧭 Bảng Đối Chiếu Thao Tác Tương Đương: Windows vs macOS

| Nghiệp Vụ Google Sheets Nâng Cao | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Khóa dải ô tuyệt đối ($A$1:$D$20)** | Nhấn phím **`F4`** khi chọn dải ô | Nhấn **`Fn + F4`** (hoặc tổ hợp phím **`Cmd + T`**) |
| **Tạo bảng tổng hợp PivotTable** | `Chèn ➔ Bảng tổng hợp (Insert ➔ Pivot table)` | `Chèn ➔ Bảng tổng hợp (Insert ➔ Pivot table)` |
| **Chèn bộ lọc tương tác (Slicer)** | `Dữ liệu ➔ Thêm bộ điều khiển bộ lọc (Data ➔ Add a slicer)` | `Dữ liệu ➔ Thêm bộ điều khiển bộ lọc (Data ➔ Add a slicer)` |
| **Dán chỉ lấy giá trị (Paste Values)** | `Ctrl + Shift + V` | `Cmd + Shift + V` |
| **Dấu phân cách đối số hàm** | Dấu phẩy (`,`) hoặc chấm phẩy (`;`) tùy Locale | Dấu phẩy (`,`) hoặc chấm phẩy (`;`) tùy Locale |
| **Chụp ảnh màn hình nộp minh chứng** | Nhấn `Win + Shift + S` ➔ `Ctrl + V` | Nhấn `Cmd + Control + Shift + 4` ➔ `Cmd + V` |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Tra Cứu Tự Động & Xử Lý Dữ Liệu Bằng Hàm (Tỷ trọng: 35%)
- Sử dụng hàm tra cứu **`=VLOOKUP(...)`** hoặc **`=XLOOKUP(...)`** để tự động điền Tên sản phẩm, Đơn giá và Nhóm ngành hàng từ Sheet danh mục gốc `DM_SanPham` sang Sheet dữ liệu bán hàng `Data_GiaoDich`.
  - *Lưu ý kỹ thuật*: Luôn sử dụng phím **`F4`** (Windows) hoặc **`Fn + F4` / `Cmd + T`** (macOS) để khóa tuyệt đối dải ô tham chiếu bảng danh mục (ví dụ: `$A$2:$D$25`).
- Áp dụng hàm điều kiện đa tầng:
  - Tính tỷ lệ chiết khấu: Sử dụng hàm `=IF(...)` hoặc `=IFS(...)` phân bậc: Nếu số lượng `>= 10` chiết khấu `10%`, từ `5 đến 9` chiết khấu `5%`, dưới `5` không chiết khấu (`0%`).
  - Xử lý triệt để các lỗi hiển thị bằng hàm `=IFERROR(...)` để bảng tính không bao giờ xuất hiện lỗi `#N/A` gây mất thẩm mỹ.

---

### Nhiệm Vụ 2: Tổng Hợp Dữ Liệu Đa Điều Kiện (SUMIFS & COUNTIFS) (Tỷ trọng: 35%)
- Tạo một bảng báo cáo tóm tắt theo Chi nhánh và Ngành hàng:
  - Sử dụng hàm **`=SUMIFS(...)`** để tính Tổng doanh thu thực thu theo từng Chi nhánh kết hợp điều kiện Ngành hàng (Ví dụ: Tổng doanh thu Laptop tại Chi nhánh Hà Nội).
  - Sử dụng hàm **`=COUNTIFS(...)`** để đếm Tổng số đơn hàng có giá trị trên 10 triệu đồng tại từng khu vực.
  - Sử dụng hàm `=AVERAGEIF(...)` tính giá trị đơn hàng bình quân của từng nhân viên kinh doanh.

---

### Nhiệm Vụ 3: Thiết Kế Báo Cáo Đa Chiều PivotTable & Slicer Tương Tác (Tỷ trọng: 30%)
- Khởi tạo **PivotTable** trên một trang tính mới đặt tên là `Dashboard_BaoCao`:
  - Hàng (Rows): Danh sách Ngành hàng và Tên sản phẩm.
  - Cột (Columns): Tên Chi nhánh (hoặc Tháng bán hàng).
  - Giá trị (Values): Tổng Doanh thu thực thu (`SUM`) và Số lượng giao dịch (`COUNTA`).
- Chèn **Bộ điều khiển bộ lọc (Slicer)** cho phép người dùng nhấp chọn lọc dữ liệu tương tác theo *Chi Nhánh* hoặc *Nhân Viên*.
- Tạo một **Biểu đồ tròn (Donut Chart)** thể hiện Tỷ trọng doanh thu giữa các Ngành hàng.
- Xuất bản trang tính ra **PDF** và chia sẻ đường liên kết Google Sheets (quyền Commenter).

---

## 📋 Hướng Dẫn Hình Thức & Tiêu Chí Đánh Giá

### 1. Hình Thức Nộp Bài:
- Nộp đường liên kết Google Sheets trực tuyến (quyền Commenter) + Tệp xuất bản PDF tải lên hệ thống LMS.

### 2. Tiêu Chí Đánh Giá Chi Tiết (Rubric Chấm Điểm):

| Tiêu Chí | Mức Đạt Xuất Sắc (8.5 - 10) | Mức Đạt Khá (7.0 - 8.4) | Mức Cần Hoàn Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Tra cứu VLOOKUP/XLOOKUP & Hàm IF** | Tra cứu chuẩn xác 100%, khóa dải ô tuyệt đối `$A$1:$D$20` chuẩn mực (`F4` / `Fn+F4`); hàm IF/IFS phân tầng đúng; bao bọc IFERROR sạch sẽ. | Tra cứu đúng nhưng quên cố định dải ô tham chiếu khiến công thức bị lệch khi sao chép; hàm IF chạy tốt. | Tra cứu sai cột chỉ mục; phát sinh lỗi `#N/A` hàng loạt; gõ tay thủ công giá sản phẩm. |
| **Thống kê SUMIFS & COUNTIFS** | Cú pháp SUMIFS, COUNTIFS đa điều kiện chính xác; bảng tổng hợp số liệu logic, căn lề và định dạng tiền tệ đẹp mắt. | Dùng được SUMIFS nhưng cú pháp điều kiện còn lúng túng hoặc thiếu điều kiện lọc ngày tháng. | Dùng sai hàm hoặc không tính toán được thống kê đa điều kiện. |
| **PivotTable, Slicer & Dashboard** | PivotTable cấu trúc đa chiều chuyên nghiệp; bộ điều khiển Slicer lọc tương tác mượt mà; biểu đồ Donut Chart trực quan sắc nét; nộp bài đầy đủ. | Tạo được PivotTable nhưng chưa nhóm đa chiều hoặc biểu đồ chưa hiển thị tỷ lệ phần trăm. | Không tạo được PivotTable; không biết chèn Slicer; link nộp bài bị khóa. |

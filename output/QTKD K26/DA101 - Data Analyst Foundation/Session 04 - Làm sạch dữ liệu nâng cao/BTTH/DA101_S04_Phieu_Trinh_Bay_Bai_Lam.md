# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 04

## Thông tin sinh viên
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 04 — Làm sạch dữ liệu nâng cao (Thời lượng: 60 phút)
- **Doanh nghiệp tình huống:** Biti's Hunter (420 giao dịch Quý 1/2025)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S04_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Nhập nguyên bản dữ liệu thô và cấu hình Locale (10 phút — 2.0 điểm)
- **Xác nhận khởi tạo:**
  - [ ] Đã nhập `bitis_hunter_raw_transactions.csv` vào `01_Raw_Data` với `Convert text to numbers, dates, and formulas = No`.
  - [ ] Đã nhân bản sang `02_Transform_Work`.
- **Thiết lập Locale đã chọn (`File → Settings → Locale`):** `........................................`

### Task 2: Chuẩn hóa ngày tháng 3 định dạng và tách cột `Product_Code_Combo` (20 phút — 3.0 điểm)
- **03 Công thức chuẩn hóa ngày (`Order_Date_Clean`) theo từng bước lọc Filter:**
  1. *Chuẩn Việt Nam (`DD/MM/YYYY`, lọc chứa `/`):* `=........................................................................`
  2. *Chuẩn ISO (`YYYY-MM-DD`, lọc bắt đầu `2025-`):* `=....................................................................`
  3. *Chuẩn Mỹ (`MM-DD-YYYY`, các dòng còn lại):* `=..........................................................................`
- **Kiểm chứng phân bổ tháng sau chuẩn hóa (`Month`):**
  - Giá trị nhỏ nhất (`MIN`): .......... | Giá trị lớn nhất (`MAX`): .......... | 100% thuộc Quý 1/2025: [ ] Đạt
- **Công thức tách `Product_Code_Combo` thành 3 cột (`SKU_Code`, `Color`, `Shoe_Size`):**  
  `=...................................................................................................................................`

### Task 3: Chuẩn hóa họ tên, chuyển đổi tiền tệ sang số và Paste Values (15 phút — 3.0 điểm)
- **Công thức chuẩn hóa `Customer_Name_Clean`:** `=....................................................................`
- **Công thức chuyển đổi `Unit_Price_VND`:** `=.............................................................................`
- **Công thức chuyển đổi `Discount_VND`:** `=................................................................................`
- **Đối soát Control Totals trên `03_Clean_Data` (đã `Paste Values Only`):**

<div class="overflow-x-auto">

| Chỉ tiêu đối soát | Kết quả đạt được trên `03_Clean_Data` | Kiểm tra `ISNUMBER` (`TRUE`) |
| :--- | :---: | :---: |
| Tổng số giao dịch (`COUNT`) | ............ | — |
| Tổng số đôi bán ra (`SUM Quantity`) | ............ | [ ] TRUE |
| Tổng chiết khấu (`SUM Discount_VND`) | .................... VNĐ | [ ] TRUE |
| Tổng doanh thu thuần (`SUM Net_Revenue_VND`) | .................... VNĐ | [ ] TRUE |

</div>

### Task 4: Kiểm chứng số liệu Quý 1 (Filter + Status Bar) và Đề xuất quy chuẩn CSV (15 phút — 2.0 điểm)
- **Kết quả kiểm chứng qua Filter & Status Bar trên `03_Clean_Data`:**
  - Tháng có doanh thu thuần cao nhất: Tháng .......... (`.................... VNĐ`); Tháng có tổng chiết khấu cao nhất: Tháng .......... (`.................... VNĐ`).
  - Khu vực đóng góp sản lượng lớn nhất: `........................` (.......... đôi); Cỡ giày phổ biến nhất: Size .......... (.......... đôi).
- **Đề xuất quy chuẩn xuất tệp CSV cho hệ thống đại lý Biti's Hunter:**  
  ................................................................................................................................................................

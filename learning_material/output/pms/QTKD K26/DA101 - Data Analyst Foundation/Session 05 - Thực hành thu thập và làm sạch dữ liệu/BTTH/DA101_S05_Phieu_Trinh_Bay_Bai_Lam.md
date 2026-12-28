# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 05

## Thông tin sinh viên / Nhóm thực hiện
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 05 — Thực hành thu thập và làm sạch dữ liệu (Thời lượng: 90 phút — Buổi thực hành chuyên sâu theo kế hoạch học phần)
- **Doanh nghiệp tình huống:** Biti's Hunter (Dự án làm sạch 540 giao dịch Quý 1/2025)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S05_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Khởi tạo Pipeline 4 tab và Kiểm toán hiện trạng bản thô (15 phút — 2.0 điểm)
- **Xác nhận 4 tab trên Google Sheets:** `01_Raw_Data` (`Convert = No`), `02_Staging_Formulas`, `03_Clean_Data`, `04_Audit_Summary` — [ ] Đã khởi tạo đầy đủ.
- **Thống kê hiện trạng bản thô (`01_Raw_Data`):**
  - Tổng số dòng thô: .......... | Số dòng trùng `Order_ID`: .......... | Số dòng lỗi `Quantity` (âm/0/trống): ..........
  - Biến thể lỗi `Channel_Raw` phát hiện được: ....................................................................................
  - Biến thể lỗi `Order_Status_Raw` phát hiện được: ..............................................................................

### Task 2: Loại trùng, Chuẩn hóa ngày 3 định dạng và Tách đa cột (30 phút — 3.0 điểm)
- **Số đơn duy nhất sau `Remove Duplicates`:** .......... đơn.
- **Kiểm tra chuẩn hóa ngày (`Order_Date_Clean` & `Month`):** 100% đơn nằm trong tháng 1, 2, 3 năm 2025: [ ] Đạt.
- **Kiểm tra tách cột trên `02_Staging_Formulas`:**
  - `Customer_Full_Info` → `Customer_Name` (`PROPER(TRIM)`) + `City` chuẩn hóa: [ ] Đạt
  - `SKU_Spec_Combo` → `Model_Code`, `Collection`, `Color`, `Shoe_Size`: [ ] Đạt

### Task 3: Chuẩn hóa danh mục, Ép kiểu tiền tệ, `Valid_Flag` và `03_Clean_Data` (25 phút — 3.0 điểm)
- **Công thức gắn `Valid_Flag` đã sử dụng (chỉ dùng `IF` + `AND` + `ISNUMBER` với địa chỉ ô thực tế):**  
  `=...................................................................................................................................`
- **Xác nhận bàn giao tab `03_Clean_Data`:**
  - [ ] Đã chuyển đổi 100% `Unit_Price_VND` và `Promo_Discount_VND` sang kiểu số (`ISNUMBER = TRUE`).
  - [ ] Đã `Paste Values Only` các cột sạch sang `03_Clean_Data` và cài `Data Validation` cho `Channel`, `City`, `Order_Status`.

### Task 4: Bảng kiểm toán Trước – Sau và Tổng hợp nhanh Quý 1 (20 phút — 2.0 điểm)
- **Bảng 4A — Đối soát Kiểm toán Trước và Sau Làm sạch:**

<div class="overflow-x-auto">

| Tiêu chí đối soát | Bản thô (`01_Raw_Data`) | Bản sạch (`03_Clean_Data`) | Ghi chú kiểm chứng |
| :--- | :---: | :---: | :--- |
| Tổng số dòng bản ghi | 540 | ............ (đơn duy nhất) | Loại 20 dòng trùng `Order_ID` |
| Số đơn `Hoàn thành` hợp lệ (`Valid_Flag = "Hợp lệ"`) | — | ............ đơn | Loại 12 lỗi số lượng & đơn hủy |
| Tổng sản lượng hợp lệ (`SUM Quantity`) | — | ............ đôi | Khớp Control Total |
| Tổng doanh thu thuần hợp lệ (`SUM Net_Revenue_VND`) | — | .................... VNĐ | Khớp Control Total |

</div>

- **Bảng 4B — Tổng hợp theo Tháng & Bộ sưu tập (`Valid_Flag = "Hợp lệ"`):**

<div class="overflow-x-auto">

| Chiều phân tích | Nhóm | Số đơn / Sản lượng (đôi) | Doanh thu thuần (VNĐ) |
| :--- | :--- | :---: | :---: |
| **Theo Tháng** | Tháng 1 / Tháng 2 / Tháng 3 | ......... / ......... / ......... | ............... / ............... / ............... |
| **Theo Bộ sưu tập** | Street / HunterX / Core | ......... / ......... / ......... | ............... / ............... / ............... |

</div>

- **Nhận định ngắn Quý 1/2025 (4–5 dòng về mùa vụ và khác biệt giữa sản lượng và giá trị đơn theo Bộ sưu tập):**  
  ................................................................................................................................................................

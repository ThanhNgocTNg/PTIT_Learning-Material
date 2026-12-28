# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 02

## Thông tin sinh viên
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 02 — Tổ chức và làm sạch dữ liệu (Thời lượng: 60 phút)
- **Doanh nghiệp tình huống:** Coolmate
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S02_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Khởi tạo bảng chuẩn, kiểm định kiểu dữ liệu và Conditional Formatting (10 phút — 2.0 điểm)
- **Xác nhận cấu trúc & Kiểm định kiểu dữ liệu:**
  - [ ] Đã nhập `coolmate_raw_orders_basic.csv` vào `01_Raw_Data` (450 dòng × 9 cột, đóng băng dòng 1) và nhân bản sang `02_Clean_Data`.
  - Kết quả kiểm định mẫu: `ISDATE(Order_Date)` = .......... | `ISTEXT(City)` = .......... | `ISNUMBER(Quantity)` = ..........
- **Xác nhận 03 quy tắc Conditional Formatting trên `02_Clean_Data`:**
  1. Ô rỗng (`Is empty` trên `A2:I451`): [ ] Đã áp dụng
  2. Số lượng bất thường (`<= 0` hoặc `> 50` trên `G2:G451`): [ ] Đã áp dụng
  3. Trùng `Order_ID` (`=COUNTIF($A$2:$A$500, A2)>1` trên `A2:A451`): [ ] Đã áp dụng

### Task 2: Remove Duplicates và Chuẩn hóa danh mục bằng Find & Replace (15 phút — 3.0 điểm)
- **Kết quả Remove Duplicates theo `Order_ID`:**
  - Số dòng trùng đã xóa: .......... dòng | Số đơn duy nhất còn lại: .......... đơn.
- **Kết quả chuẩn hóa Find & Replace:**
  - Các biến thể `City` đã chuẩn hóa (ví dụ: `Da Nang` → `Đà Nẵng`, ...): ........................................................
  - Các biến thể `Order_Status` đã chuẩn hóa về 3 nhãn chuẩn: ........................................................................

### Task 3: Xử lý giá trị thiếu, sai giá, ngoại lai và Đối soát Trước – Sau (20 phút — 3.0 điểm)
- **Đối chiếu sửa đơn giá theo `coolmate_product_price_list.csv`:** Số dòng thiếu số 0 đã chỉnh chuẩn: .......... dòng.
- **Bảng đối chiếu kiểm toán Trước và Sau làm sạch:**

<div class="overflow-x-auto">

| Tiêu chí kiểm soát | Trước làm sạch (`01_Raw_Data`) | Sau làm sạch (`02_Clean_Data`) | Quy tắc xử lý đã áp dụng |
| :--- | :---: | :---: | :--- |
| Tổng số dòng bản ghi | 450 | ............ | Xóa trùng theo `Order_ID` |
| Số ô trống `City` | ............ | 0 (đã gắn nhãn) | Điền `"Chưa xác định"` |
| Số ô trống `Order_Status` | ............ | 0 (đã gắn nhãn) | Điền `"Chưa xác định"` |
| Số dòng lỗi `Quantity` (âm/rỗng/ngoại lai) | ............ | ............ (gắn cờ) | Gắn `Data_Flag = "Loại - Lỗi số lượng"` |
| Số đơn `Hoàn thành` hợp lệ tính doanh thu | — | ............ | Lọc `Data_Flag = "Hợp lệ"` & `Order_Status = "Hoàn thành"` |

</div>

- **Ghi chú phân biệt nghiệp vụ:** Vì sao doanh thu kế toán chỉ tính trên **301 đơn Hoàn thành hợp lệ** (`176,492,000 VNĐ`) thay vì toàn bộ 429 đơn đặt hàng có số lượng hợp lệ?  
  ................................................................................................................................................................

### Task 4: Thiết lập hàng rào Data Validation chống tái diễn lỗi (15 phút — 2.0 điểm)
- **Danh mục quy tắc Data Validation đã cài đặt (chế độ `Reject the input`):**

<div class="overflow-x-auto">

| Cột áp dụng | Loại quy tắc (`Criteria`) | Giá trị cho phép | Kết quả kiểm thử nhập sai |
| :--- | :--- | :--- | :--- |
| `City` | Dropdown | Hà Nội, TP.HCM, Đà Nẵng, Hải Phòng, Cần Thơ, Chưa xác định | [ ] Đã chặn thành công |
| `Order_Status` | Dropdown | Hoàn thành, Đang giao, Đã hủy, Chưa xác định | [ ] Đã chặn thành công |
| `Quantity` | Number (`Between`) | 1 đến 50 | [ ] Đã chặn thành công |

</div>

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 03

## Thông tin sinh viên / Nhóm thực hiện
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 03 — Thực hành thu thập và làm sạch dữ liệu cơ bản (Thời lượng: 90 phút — Buổi thực hành chuyên sâu theo kế hoạch học phần)
- **Doanh nghiệp tình huống:** Coolmate (Đơn hàng đa kênh Website, Shopee Mall, TikTok Shop)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S03_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Thiết kế cấu trúc thu thập Google Form & Kiểm toán 5 nhóm lỗi trước làm sạch (15 phút — 2.0 điểm)
- **Cấu trúc biểu mẫu Google Form thu thập đơn hoàn trả (tối thiểu 6 trường bắt buộc & quy tắc kiểm soát):**
  1. `Order_ID` (Short answer — Regex/độ dài chuẩn): ....................................................................
  2. `Province` (Dropdown — danh sách tỉnh chuẩn): ....................................................................
  3. `Sales_Channel` (Dropdown — 3 kênh chuẩn): ........................................................................
  4. `Quantity` (Number — số nguyên > 0): ..................................................................................
  5. `Order_Status` (Dropdown — 3 trạng thái): ...........................................................................
  6. `Return_Reason` (Dropdown — chỉ bắt buộc khi Hoàn trả/Hủy): ..............................................
- **Bảng Kiểm toán 5 nhóm lỗi trước làm sạch (ghi nhận từ `02_Audit_Log`):**

<div class="overflow-x-auto">

| STT | Nhóm lỗi dữ liệu | Số lượng phát hiện | Cách kiểm tra (`Filter` / Công thức mẫu) |
| :-: | :--- | :---: | :--- |
| 1 | Bản ghi trùng `Order_ID` | ............ | Remove Duplicates / CF trùng |
| 2 | Ô rỗng bất hợp lệ (`Province`, `Sales_Channel`, `Quantity`, `Order_Status`) | ............ | Filter `(Blanks)` + Status Bar / `COUNTBLANK` mẫu |
| 3 | Lỗi miền giá trị & ngoại lai (`Quantity <= 0`, `Quantity >= 100`, `Shipping_Fee_VND < 0`) | ............ | Filter / `COUNTIF` mẫu |
| 4 | Sai nhất quán danh mục (`Province`, `Sales_Channel`, `Order_Status`) | ............ biến thể | Filter kiểm tra danh sách giá trị duy nhất |
| 5 | Mâu thuẫn logic (`Order_Status = "Hoàn thành"` nhưng có `Return_Reason`) | ............ | Filter chéo / `COUNTIFS` mẫu |

</div>

- **Giải thích nghiệp vụ:** Vì sao ô trống tại cột `Return_Reason` của đơn `Hoàn thành` không bị tính là lỗi thiếu dữ liệu?  
  ................................................................................................................................................................

### Task 2: Thực thi quy trình làm sạch trên tab `03_Clean_Data` (30 phút — 3.0 điểm)
- **Kết quả khử trùng:** Từ **520** dòng thô → xóa .......... dòng trùng → còn **..........** đơn duy nhất.
- **Chuẩn hóa danh mục theo `coolmate_province_channel_dict.csv`:**
  - [ ] Đã chuẩn hóa 100% `Province` (`HCM`/`SG` → `TP.HCM`, `HN` → `Hà Nội`, `DN` → `Đà Nẵng`, `BD` → `Bình Dương`, `HP` → `Hải Phòng`).
  - [ ] Đã chuẩn hóa 100% `Sales_Channel` và `Order_Status`.
  - [ ] Đã điền `"Chưa xác định"` cho ô trống danh mục và tạo cột `Record_Quality_Flag` phân loại toàn bộ dòng lỗi mà không xóa tùy tiện.

### Task 3: Đánh giá sai lệch Trước – Sau và Thống kê hoàn trả theo 3 kênh (25 phút — 3.0 điểm)
- **Bảng 3A — So sánh sai lệch Trước và Sau làm sạch:**

<div class="overflow-x-auto">

| Chỉ số | Trước làm sạch (`01_Raw_Data`) | Sau làm sạch hợp lệ (`Hoàn thành` & `Hợp lệ`) | Chênh lệch tuyệt đối | Chênh lệch (%) |
| :--- | :---: | :---: | :---: | :---: |
| Số đơn tính doanh thu | 520 | ............ | ............ | ............% |
| Tổng doanh thu ước tính (VNĐ) | .................... | .................... | .................... | ............% |

</div>

- **Bảng 3B — Thống kê trạng thái đơn hợp lệ theo 3 kênh bán:**

<div class="overflow-x-auto">

| Kênh bán (`Sales_Channel`) | Hoàn thành | Hoàn trả | Đã hủy | Tổng đơn hợp lệ | Tỷ lệ Hoàn trả (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Website | ............ | ............ | ............ | ............ | ............% |
| Shopee Mall | ............ | ............ | ............ | ............ | ............% |
| TikTok Shop | ............ | ............ | ............ | ............ | ............% |

</div>

- **Kết luận phân tích:** Kênh có tỷ lệ hoàn trả cao nhất là `........................` với lý do phổ biến nhất là `........................`.

### Task 4: Thiết lập hàng rào phòng ngừa lỗi và Đề xuất 03 quy tắc Data Validation / nhập liệu (20 phút — 2.0 điểm)
- **Xác nhận cấu hình trên `03_Clean_Data`:**
  - [ ] Đã cài đủ Data Validation (`Reject the input`) cho `Province`, `Sales_Channel`, `Order_Status`, `Quantity`, `Shipping_Fee_VND`.
  - [ ] Đã cài Conditional Formatting cảnh báo lỗi mâu thuẫn logic bằng công thức mẫu dán sẵn (`=AND($K2="Hoàn thành", $L2<>"")`).
- **03 Quy tắc Data Validation / nhập liệu cho đội vận hành 3 kênh:**
  1. *Quy tắc 1:* ........................................................................................................................................
  2. *Quy tắc 2:* ........................................................................................................................................
  3. *Quy tắc 3:* ........................................................................................................................................

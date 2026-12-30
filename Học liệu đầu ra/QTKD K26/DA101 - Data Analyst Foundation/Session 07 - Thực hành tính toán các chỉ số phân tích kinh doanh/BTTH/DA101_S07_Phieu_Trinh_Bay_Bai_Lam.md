# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 07

## Thông tin sinh viên / Nhóm thực hiện
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 07 — Thực hành tính toán các chỉ số phân tích kinh doanh (Thời lượng: 90 phút — Buổi thực hành chuyên sâu theo kế hoạch học phần)
- **Doanh nghiệp tình huống:** Thế Giới Di Động (MWG — Quý 2/2025, 540 dòng cân bằng 180 dòng/tháng)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S07_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Thiết lập bảng tính toán 8 cột chỉ số mở rộng trên `02_Calculated_Data` (15 phút — 2.0 điểm)
- **Xác nhận hoàn thiện 8 cột công thức bọc `IFERROR` trên 540 dòng:** [ ] Đạt (0 lỗi `#DIV/0!`, `#VALUE!`).
- **Đối soát Control Totals Quý 2/2025:**
  - Tổng đơn hoàn thành: .................... | Tổng đơn hủy: .................... | Tổng khách mới: ....................
  - Tổng Doanh thu thuần: .................... VNĐ | Tổng Lợi nhuận gộp: .................... VNĐ | Tổng Lợi nhuận ròng: .................... VNĐ

### Task 2: Hệ thống 3 Bảng KPI đa điều kiện trên `03_KPI_Dashboard_Tables` (30 phút — 3.0 điểm)
- **Bảng 1 — So sánh Hiệu quả 3 Kênh bán hàng (tính tỷ lệ từ Tổng tử số / Tổng mẫu số):**

<div class="overflow-x-auto">

| Kênh bán (`Sales_Channel`) | Doanh thu thuần (VNĐ) | Lợi nhuận ròng (VNĐ) | Net Margin (%) | Discount Rate (%) | Cancel Rate (%) | CVR (%) | CPA (VNĐ) | MKT / DT (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Cửa hàng trực tiếp | .................... | .................... | ......% | ......% | ......% | ......% | .......... | ......% |
| Website MWG | .................... | .................... | ......% | ......% | ......% | ......% | .......... | ......% |
| Sàn TMĐT | .................... | .................... | ......% | ......% | ......% | ......% | .......... | ......% |

</div>

- **Bảng 2 — Diễn biến `Sàn TMĐT` qua 3 tháng (`2025-04` → `2025-06`):**
  - Doanh thu thuần: T4 `................` → T5 `................` → T6 `................` (Tăng trưởng T6 vs T4: ........%)
  - Biên lợi nhuận ròng (`Net Margin %`): T4 `......%` → T5 `......%` → T6 `......%`
- **Bảng 3 — Kiểm đếm cảnh báo lỗ (`Net_Profit_VND < 0`):**
  - Tổng số bản ghi lỗ toàn Quý 2: .......... bản ghi. Hai cặp Kênh × Ngành hàng lỗ nặng nhất: `........................` và `........................`.

### Task 3: Phân tích nghịch lý tăng trưởng và điểm rò rỉ lợi nhuận (25 phút — 3.0 điểm)
- **Chứng minh nghịch lý trên `Sàn TMĐT` (số liệu `Discount Rate`, `Mkt_To_Rev_Pct`, `CPA`, `Cancel Rate`):**  
  ................................................................................................................................................................
- **Lý giải nguyên nhân lỗ tại cặp `Sàn TMĐT × Laptop` / `Điện thoại` và vai trò cân bằng của `Cửa hàng trực tiếp` & `Phụ kiện`:**  
  ................................................................................................................................................................

### Task 4: Đề xuất hành động Quý 3 và So sánh 02 kịch bản kinh doanh (20 phút — 2.0 điểm)
- **03 Hành động điều chỉnh Quý 3 (không tăng tổng ngân sách Marketing):**
  1. *Hành động 1 (Trần chiết khấu/trợ giá):* ..........................................................................................
  2. *Hành động 2 (Cơ cấu sản phẩm & bán chéo Phụ kiện):* ...................................................................
  3. *Hành động 3 (Kiểm soát tỷ lệ hủy đơn):* .........................................................................................
- **So sánh 02 kịch bản kinh doanh có sẵn số liệu giả định (Kịch bản A vs Kịch bản B):**
  - *Kịch bản A (Giảm Discount `Sàn TMĐT` T6 `2 điểm %`, sản lượng giảm `3%`):* Lợi nhuận ròng dự kiến thay đổi .................... VNĐ.
  - *Kịch bản B (Chuyển `15%` ngân sách MKT từ `Sàn TMĐT × Laptop` sang bán chéo `Phụ kiện`, doanh thu Phụ kiện tăng `12%`):* Lợi nhuận ròng dự kiến thay đổi .................... VNĐ.
  - *Phương án lựa chọn & lập luận ngắn:* .......................................................................................................

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 06

## Thông tin sinh viên
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 06 — Các chỉ số phân tích trong kinh doanh (Thời lượng: 60 phút)
- **Doanh nghiệp tình huống:** Thế Giới Di Động (MWG — 6 tháng đầu năm 2025)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S06_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Tính 6 cột chỉ số cấp dòng trên `02_KPI_Calculation` (10 phút — 2.0 điểm)
- **Xác nhận hoàn thiện công thức bọc `IFERROR` trên 432 dòng:**
  - [ ] `Gross_Profit_VND`, `Net_Profit_VND`, `AOV_VND`, `Net_Margin_Pct`, `CVR_Pct`, `CPA_VND` (0 lỗi `#DIV/0!`, `#VALUE!`).
- **Đối soát Control Totals toàn mẫu:**
  - Tổng đơn hàng: .................... | Tổng doanh thu: .................... VNĐ
  - Tổng lợi nhuận gộp: .................... VNĐ | Tổng lợi nhuận ròng: .................... VNĐ

### Task 2: Bảng tổng hợp KPI bằng `SUMIF`/`SUMIFS` trên `03_KPI_Summary` (20 phút — 3.0 điểm)
- **Bảng 1 — Hiệu quả theo 4 Ngành hàng (tính tỷ lệ từ Tổng tử số / Tổng mẫu số):**

<div class="overflow-x-auto">

| Ngành hàng (`Category`) | Tổng Doanh thu (VNĐ) | Tỷ trọng DT (%) | Gross Margin (%) | Net Margin (%) | AOV (VNĐ) | CPA (VNĐ) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Điện thoại | .................... | ........% | ........% | ........% | ............ | ............ |
| Laptop | .................... | ........% | ........% | ........% | ............ | ............ |
| Phụ kiện | .................... | ........% | ........% | ........% | ............ | ............ |
| Đồng hồ thông minh | .................... | ........% | ........% | ........% | ............ | ............ |

</div>

- **Bảng 2 — Tổng hợp CVR (%) theo 3 Khu vực (`Region`):**
  - Miền Bắc: ........% | Miền Trung: ........% | Miền Nam: ........%

### Task 3: Tăng trưởng theo tháng (`MoM Growth`) và Phân tích đối chiếu (15 phút — 3.0 điểm)
- **Bảng 3 — Diễn biến 6 tháng (`2025-01` đến `2025-06`):**

<div class="overflow-x-auto">

| Tháng | 2025-01 | 2025-02 | 2025-03 | 2025-04 | 2025-05 | 2025-06 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Doanh thu (Tỷ VNĐ) | ........ | ........ | ........ | ........ | ........ | ........ |
| MoM Growth (%) | — | ........% | ........% | ........% | ........% | ........% |

</div>

- **Kết luận đối chiếu:**
  - Ngành hàng doanh thu cao nhất nhưng biên mỏng nhất: `........................` | Ngành hàng biên cao nhất & CPA thấp nhất: `........................`
  - Khu vực có `CVR` thấp hơn mặt bằng chung: `........................` (chênh lệch so với chuẩn `mwg_category_kpi_benchmarks.csv`: ........%).

### Task 4: Đề xuất tối ưu lợi nhuận ròng và Chỉ số mục tiêu (15 phút — 2.0 điểm)
- **Giải pháp 1 (Hành động cụ thể — Ngành hàng/Khu vực áp dụng — `Target Metric` sau 3 tháng):**  
  ................................................................................................................................................................
- **Giải pháp 2 (Hành động cụ thể — Ngành hàng/Khu vực áp dụng — `Target Metric` sau 3 tháng):**  
  ................................................................................................................................................................

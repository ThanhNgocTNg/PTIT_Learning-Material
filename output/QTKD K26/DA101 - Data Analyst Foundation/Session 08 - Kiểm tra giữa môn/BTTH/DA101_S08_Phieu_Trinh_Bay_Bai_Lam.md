# PHIẾU TRÌNH BÀY BÀI KIỂM TRA GIỮA MÔN — SESSION 08

## Thông tin sinh viên dự thi
- **Học phần:** `DA101` — Data Analyst Foundation
- **Bài thi:** Kiểm tra Thực hành Giữa môn — Session 08 (Thời lượng: 90 phút — Buổi đánh giá tổng hợp theo kế hoạch học phần)
- **Doanh nghiệp tình huống:** Hệ thống Nhà thuốc FPT Long Châu (Quý 1/2025)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_Midterm_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi 4 Nhiệm vụ bài kiểm tra

### Task 1: Làm sạch dữ liệu cơ bản – nâng cao trên `02_Cleaning_Work` (30 phút — 3.0 điểm)
- **Bảng Kiểm toán Làm sạch (đối soát từ 525 dòng thô):**

<div class="overflow-x-auto">

| Tiêu chí kiểm toán | Kết quả thực hiện | Ghi chú xác nhận |
| :--- | :---: | :--- |
| Tổng dòng thô (`01_Raw_Data`, `Convert = No`) | 525 | Giữ nguyên trạng |
| Số dòng trùng `Order_ID` đã xóa / Đơn duy nhất | ........ / ........ | Remove Duplicates |
| Số dòng `Quantity` lỗi (`<= 0` hoặc rỗng) | ........ | Gắn cờ trong `Valid_Flag` |
| Số đơn `Hoàn thành` hợp lệ (`Valid_Flag = "Hợp lệ"`) | ........ | Sẵn sàng tính KPI |

</div>

- **Xác nhận chuẩn hóa kỹ thuật:** [ ] 100% ngày tháng thuộc T1–T3/2025 | [ ] Tách đủ `SKU_ID`, `Category`, `Unit` | [ ] Chuẩn hóa `Region`, `Channel`, `Order_Status`, `Customer_Name`, `Unit_Price_VND`.

### Task 2: Cố định bảng sạch `03_Clean_Data` & Tính 4 cột tài chính cấp đơn (15 phút — 2.0 điểm)
- **Xác nhận `Paste Values Only` sang `03_Clean_Data` & Đối soát Control Totals:**
  - Tổng Doanh thu hợp lệ (`SUM Total_Revenue_VND`): .................... VNĐ
  - Tổng Lợi nhuận gộp (`SUM Gross_Profit_VND`): .................... VNĐ
  - Tổng Lợi nhuận đóng góp sau Marketing (`SUM Contribution_After_Mkt_VND`): .................... VNĐ

### Task 3: Hệ thống 3 Bảng KPI Quý 1 trên `04_KPI_Report` (25 phút — 3.0 điểm)
- **Bảng 1 — Hiệu quả theo 4 Nhóm hàng (`Category`):**

<div class="overflow-x-auto">

| Nhóm hàng (`Category`) | Số đơn hợp lệ | Doanh thu (VNĐ) | Tỷ trọng DT (%) | Lợi nhuận gộp (VNĐ) | Gross Margin (%) | AOV (VNĐ) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| ThuocKeDon | ........ | ................ | ......% | ................ | ......% | .......... |
| ThucPhamChucNang | ........ | ................ | ......% | ................ | ......% | .......... |
| DuocMyPham | ........ | ................ | ......% | ................ | ......% | .......... |
| ThietBiYTe | ........ | ................ | ......% | ................ | ......% | .......... |

</div>

- **Bảng 2 — Hiệu quả theo 3 Kênh bán hàng (`Channel`):**

<div class="overflow-x-auto">

| Kênh bán (`Channel`) | Số đơn | Doanh thu (VNĐ) | Chi phí MKT (VNĐ) | MKT / Đơn (VNĐ) | Contribution After Mkt (VNĐ) | Contribution Margin (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Nhà thuốc | ........ | ................ | ................ | .......... | ................ | ......% |
| App Long Châu | ........ | ................ | ................ | .......... | ................ | ......% |
| Website | ........ | ................ | ................ | .......... | ................ | ......% |

</div>

- **Bảng 3 — Tăng trưởng `MoM Growth %` (T1 → T2 → T3):**
  - Toàn hệ thống: T2 vs T1 `........%` | T3 vs T2 `........%`
  - Riêng `App Long Châu`: T2 vs T1 `........%` | T3 vs T2 `........%`

### Task 4: Nhận định kinh doanh và Đề xuất quản trị Quý 2/2025 (20 phút — 2.0 điểm)
- **03 Phát hiện cốt lõi có dẫn chứng số liệu:**
  1. *Về cơ cấu nhóm hàng (`ThuocKeDon` vs `ThucPhamChucNang`/`DuocMyPham`):* ..........................................
  2. *Về hiệu quả kênh & chi phí Marketing (`App Long Châu`, `Nhà thuốc`, `Website`):* ...................................
  3. *Về xu hướng tăng trưởng Quý 1:* ............................................................................................................
- **02 Quyết định quản trị ưu tiên cho Quý 2/2025:**
  1. *Quyết định 1 (Kênh/Nhóm hàng đầu tư — Căn cứ số liệu):* ........................................................................
  2. *Quyết định 2 (Khoản chi/Kênh cần siết chặt — Căn cứ số liệu):* ...............................................................

---

## Phần 2: Cam kết trung thực học thuật
- Tôi cam kết bài làm được thực hiện độc lập, toàn bộ công thức trên Google Sheets là do bản thân tự xây dựng.
- **Điểm tự đánh giá dự kiến:** .......... / 10.0 điểm.

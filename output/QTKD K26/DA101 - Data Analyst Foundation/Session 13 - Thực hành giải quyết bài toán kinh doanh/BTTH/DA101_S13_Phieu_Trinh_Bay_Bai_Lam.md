# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 13

## Thông tin sinh viên / Nhóm thực hiện
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 13 — Thực hành giải quyết bài toán kinh doanh End-to-End (Thời lượng: 90 phút — Buổi thực hành chuyên sâu theo kế hoạch học phần)
- **Doanh nghiệp tình huống:** CellphoneS (624 dòng giao dịch 6 tháng đầu năm 2025)
- **Nhóm / Họ và tên (MSSV):** ....................................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S13_[TenNhom/HoTen]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Kiểm toán và Làm sạch dữ liệu trên `02_Clean_Data` (20 phút — 2.0 điểm)
<div class="overflow-x-auto">

| Bước kiểm soát dữ liệu | Số dòng / Bản ghi | Trạng thái xác nhận |
| :--- | :---: | :---: |
| Tổng dòng thô (`01_Raw_Data`, `Convert = No`) | 624 | [ ] Đạt |
| Số dòng trùng `Order_ID` đã loại / Đơn duy nhất còn lại | ...... / ...... | [ ] Đạt (24 / 600) |
| Số dòng lỗi `Quantity` / Số đơn `Đã hủy` (gắn trong `Valid_Flag`) | ...... / ...... | [ ] Đạt |
| Số đơn `Hoàn thành` hợp lệ (`Valid_Flag = "Hợp lệ"`) | ...... | [ ] Đạt (516) |

</div>

### Task 2: Tính toán KPI và Kết quả 3 Bảng Pivot Table trên `03_Analysis_Pivot` (20 phút — 3.0 điểm)
- **Đối soát Control Totals (516 đơn hợp lệ):**
  - Tổng Doanh thu: .................... VNĐ | Tổng Lợi nhuận gộp: .................... VNĐ | Tổng Lợi nhuận đóng góp: .................... VNĐ.
- **Tóm tắt Pivot 1 & Pivot 2 theo 3 Kênh bán hàng:**

<div class="overflow-x-auto">

| Kênh bán (`Channel`) | DT Q1 (Tỷ) | DT Q2 (Tỷ) | Contribution Margin Q1 / Q2 (%) | MKT / DT Q1 / Q2 (%) | Tỷ lệ `Warranty_Attach = Yes` (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Cửa hàng trực tiếp | ...... | ...... | ......% / ......% | ......% / ......% | ......% |
| Website & Online | ...... | ...... | ......% / ......% | ......% / ......% | ......% |
| Sàn TMĐT | ...... | ...... | ......% / ......% | ......% / ......% | ......% |

</div>

- **Tóm tắt Pivot 3 (4 Ngành hàng):** Ngành hàng tỷ trọng DT cao nhất: `................` (`......%`); Ngành hàng `Gross Margin` cao nhất: `................` (`......%`).

### Task 3: Dashboard 1 màn hình & Phân tích nghịch lý kênh Online trên `04_Dashboard_Story` (25 phút — 3.0 điểm)
- **4 Thẻ KPI Scorecard (công thức động):**
  1. *Tổng Doanh thu hợp lệ:* .................... VNĐ
  2. *Tổng Lợi nhuận đóng góp & Biên đóng góp:* .................... VNĐ (`........%`)
  3. *Tổng Đơn hợp lệ & AOV:* .......... đơn (`.................... VNĐ/đơn`)
  4. *Tỷ lệ `Warranty_Attach = Yes` toàn hệ thống:* `........%`
- **Danh mục 3 Biểu đồ cốt lõi:**

<div class="overflow-x-auto">

| Biểu đồ | Loại biểu đồ | Tiêu đề hành động (Action Title) |
| :---: | :--- | :--- |
| **Biểu đồ 1** | Combo Chart 2 trục (DT & Contribution Margin %) | "...................................................................................." |
| **Biểu đồ 2** | 100% Stacked Bar (`Warranty_Attach` Yes vs No) | "...................................................................................." |
| **Biểu đồ 3** | Combo 2 trục / 2 Bar tách (Tỷ trọng DT % vs Gross Margin %) | "...................................................................................." |

</div>

- **Giải mã câu hỏi xuyên suốt (*Vì sao doanh thu `Website & Online` tăng Q1→Q2 nhưng lợi nhuận đóng góp không tăng tương xứng?* — kết nối `Marketing / Revenue %`, cơ cấu ngành hàng và `Warranty_Attach`):**  
  ................................................................................................................................................................

### Task 4: Câu chuyện Dữ liệu 4 phần và 03 Sáng kiến Quý 3/2025 (25 phút — 2.0 điểm)
- **Câu chuyện Dữ liệu 4 phần:**
  1. **Bối cảnh / Câu hỏi kinh doanh:** ........................................................................................................
  2. **Observation:** ....................................................................................................................................
  3. **Insight:** ............................................................................................................................................
  4. **Recommendation:** ............................................................................................................................
- **03 Sáng kiến thương mại Quý 3/2025:**

<div class="overflow-x-auto">

| STT | Sáng kiến đề xuất | Bộ phận phụ trách & Thời hạn | KPI mục tiêu định lượng |
| :-: | :--- | :--- | :--- |
| 1 | .................................................... | .................................... | .................................... |
| 2 | .................................................... | .................................... | .................................... |
| 3 | .................................................... | .................................... | .................................... |

</div>

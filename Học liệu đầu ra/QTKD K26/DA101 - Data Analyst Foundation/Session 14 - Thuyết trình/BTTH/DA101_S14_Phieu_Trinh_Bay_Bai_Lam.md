# PHIẾU TRÌNH BÀY DỰ ÁN CUỐI MÔN & THUYẾT TRÌNH — SESSION 14

## Thông tin nhóm thực hiện & Phân công nhiệm vụ
- **Học phần:** `DA101` — Data Analyst Foundation
- **Dự án:** Dự án Cuối môn & Thuyết trình — Session 14 (Thời lượng: 90 phút — Buổi đánh giá tổng kết theo kế hoạch học phần: 70 phút thực hành + 20 phút thuyết trình/Q&A)
- **Doanh nghiệp tình huống:** PNJ — Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (750 giao dịch năm 2025)
- **Tên nhóm / Lớp:** ........................................ | QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_Final_PNJ_[TenNhom/HoTen]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

<div class="overflow-x-auto">

| STT | Họ và tên thành viên | MSSV | Nhiệm vụ phụ trách chính | Tỷ lệ đóng góp (%) |
| :-: | :--- | :---: | :--- | :---: |
| 1 | ........................................ | ............ | .................................................... | ......% |
| 2 | ........................................ | ............ | .................................................... | ......% |
| 3 | ........................................ | ............ | .................................................... | ......% |
| 4 | ........................................ | ............ | .................................................... | ......% |

</div>

---

## Phần 1: Báo cáo thực thi 4 Nhiệm vụ Dự án Cuối môn (Tổng 10.0 điểm)

### Task 1: Kiểm toán & Làm sạch toàn diện trên `02_Clean_Data` (15 phút — 2.0 điểm)
<div class="overflow-x-auto">

| Bước kiểm soát dữ liệu | Số dòng / Bản ghi | Đối chiếu chuẩn (Control Totals) |
| :--- | :---: | :---: |
| Tổng dòng thô (`01_Raw_Data`, `Convert = No`) | 750 | 750 |
| Số dòng trùng `Order_ID` đã loại / Đơn duy nhất còn lại | ...... / ...... | 30 / 720 |
| Số dòng lỗi `Quantity` / Số đơn `Đã hủy` (trong `Valid_Flag`) | ...... / ...... | 16 / 93 |
| Số đơn `Hoàn thành` hợp lệ (`Valid_Flag = "Hợp lệ"`) | ...... | 613 |

</div>

- **Xác nhận chuẩn hóa & đối chiếu `pnj_collection_store_master.csv`:** [ ] Chuẩn hóa đủ 3 định dạng ngày, 4 vùng, 3 kênh, tách `Collection_SKU_Combo`, ép kiểu số giá bán và `Paste Values Only` sang `02_Clean_Data`.

### Task 2: Hệ thống KPI & 04 Bảng Pivot Table trên `03_Analysis_Pivot` (20 phút — 2.5 điểm)
- **Đối soát Control Totals tài chính (613 đơn hợp lệ):**
  - Tổng Doanh thu thuần: .................... VNĐ | Tổng Lợi nhuận gộp: .................... VNĐ | Tổng Lợi nhuận đóng góp: .................... VNĐ.
- **Tóm tắt Pivot 1 (Mùa vụ 12 Tháng):** Top 2 tháng đỉnh doanh thu: Tháng `......` & `......`; Giai đoạn thấp điểm Tháng 5–7 chiếm `......%` doanh thu năm.
- **Tóm tắt Pivot 2 (4 Bộ sưu tập & Phân khúc `Gen Z & Millennial`):**

<div class="overflow-x-auto">

| Bộ sưu tập (`Collection`) | Số đơn | Doanh thu thuần (VNĐ) | Tỷ trọng DT (%) | Tỷ trọng LN gộp (%) | Gross Margin (%) | AOV (VNĐ) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| KimCuong | ...... | ................ | ......% | ......% | ......% | ............ |
| Vang18K | ...... | ................ | ......% | ......% | ......% | ............ |
| BacSilver | ...... | ................ | ......% | ......% | ......% | ............ |
| QuaTang | ...... | ................ | ......% | ......% | ......% | ............ |

</div>

- *Bộ sưu tập dẫn đầu nhóm `Gen Z & Millennial`:* `........................` (.......... đơn; .................... VNĐ).
- **Tóm tắt Pivot 3 (3 Kênh & Biến động Tháng 5–7 của `Sàn TMĐT Mall` — lưu ý `Discount Rate` chia `Gross Revenue`, còn `MKT / DT` & `Contribution Margin` chia `Net Revenue`):**

<div class="overflow-x-auto">

| Kênh / Giai đoạn | Doanh thu thuần (VNĐ) | Discount Rate (%) | MKT / DT (%) | Contribution Profit (VNĐ) | Contribution Margin (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Cửa hàng PNJ | ................ | ......% | ......% | ................ | ......% |
| Website PNJ.com.vn | ................ | ......% | ......% | ................ | ......% |
| Sàn TMĐT Mall (Cả năm) | ................ | ......% | ......% | ................ | ......% |
| *Sàn TMĐT Mall (Tháng 5–7 vs Các tháng khác)* | ...... / ...... | ......% / ......% | ......% / ......% | ...... / ...... | ......% / ......% |

</div>

- **Tóm tắt Pivot 4 (Ma trận Vùng × Kênh — `Online Share %`):** TP.HCM: `......%` | Hà Nội & Miền Bắc: `......%` | Miền Trung: `......%` | Miền Tây: `......%`.

### Task 3: Executive Dashboard 1 màn hình & Kết luận 4 câu hỏi HĐQT trên `04_Dashboard_Report` (20 phút — 2.5 điểm)
- **4 Thẻ KPI Scorecard (công thức động từ `03_Analysis_Pivot`):**
  1. *Tổng Doanh thu thuần 2025:* .................... Tỷ VNĐ
  2. *Lợi nhuận đóng góp & Biên đóng góp:* .................... Tỷ VNĐ (`........%`)
  3. *Tổng Đơn hợp lệ & AOV:* .......... đơn (`.................... Triệu VNĐ/đơn`)
  4. *Tỷ lệ Đơn kênh Online (`Online Order Share`):* `........%`
- **Danh mục 04 Biểu đồ trên Dashboard:**

<div class="overflow-x-auto">

| Biểu đồ | Loại biểu đồ & Trục dữ liệu | Tiêu đề hành động (Action Title) |
| :---: | :--- | :--- |
| **Biểu đồ 1** | Line Chart (12 tháng) | "...................................................................................." |
| **Biểu đồ 2** | Combo / 2 Column (4 Bộ sưu tập) | "...................................................................................." |
| **Biểu đồ 3** | Clustered Bar / Combo (3 Kênh & T5–T7 Mall) | "...................................................................................." |
| **Biểu đồ 4** | 100% Stacked Bar (4 Vùng × 3 Kênh) | "...................................................................................." |

</div>

- **Kết luận trực tiếp cho 4 câu hỏi chiến lược của HĐQT (bám sát 4 Pivot & 4 Biểu đồ):**
  1. *Nhịp mùa vụ 12 tháng & chi phí Tháng 5–7:* ..................................................................................................
  2. *Bộ sưu tập chủ lực LN gộp & dẫn đầu phân khúc `Gen Z & Millennial`:* .........................................................
  3. *Biến động biên lợi nhuận `Sàn TMĐT Mall` Tháng 5–7 vs các tháng khác:* .......................................................
  4. *Dư địa kênh số O2O tại `Miền Tây` và `Miền Trung`:* ..................................................................................

### Task 4: Data Storytelling 4 phần, 03 Đề xuất Chiến lược 2026 & Thuyết trình (35 phút: 15' chuẩn bị + 20' thuyết trình/Q&A — 3.0 điểm)
- **Câu chuyện Dữ liệu 4 phần trình Hội đồng Quản trị PNJ:**
  1. **Bối cảnh / Câu hỏi kinh doanh:** ........................................................................................................
  2. **Observation:** ....................................................................................................................................
  3. **Insight:** ............................................................................................................................................
  4. **Recommendation:** ............................................................................................................................
- **Mẫu trình bày 03 Đề xuất Chiến lược Năm 2026:**

<div class="overflow-x-auto">

| STT | Vấn đề & Bằng chứng dữ liệu | Mục tiêu & Hành động cụ thể | Đối tượng / Khu vực & Bộ phận phụ trách | Thời hạn & KPI định lượng |
| :-: | :--- | :--- | :--- | :--- |
| **1** | ........................................ | ........................................ | ........................................ | .................................... |
| **2** | ........................................ | ........................................ | ........................................ | .................................... |
| **3** | ........................................ | ........................................ | ........................................ | .................................... |

</div>

---

## Phần 2: Tự kiểm tra hồ sơ bàn giao
- **Checklist 4 tab chuẩn trên Google Sheets:** [ ] `01_Raw_Data` | [ ] `02_Clean_Data` | [ ] `03_Analysis_Pivot` | [ ] `04_Dashboard_Report`
- **Xác nhận quyền truy cập:** [ ] Đã bật quyền `Anyone with the link — Viewer` cho liên kết Google Sheets trước khi nộp bài.

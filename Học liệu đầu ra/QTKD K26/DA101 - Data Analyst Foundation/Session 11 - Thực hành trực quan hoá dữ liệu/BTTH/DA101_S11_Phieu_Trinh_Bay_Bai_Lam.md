# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 11

## Thông tin sinh viên / Nhóm thực hiện
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 11 — Thực hành trực quan hóa dữ liệu (Thời lượng: 90 phút — Buổi thực hành chuyên sâu theo kế hoạch học phần)
- **Doanh nghiệp tình huống:** Sunhouse Mall trên Shopee (Dashboard Tổng kết cả năm 2025)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S11_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Hệ thống 4 Bảng tổng hợp nguồn trên `02_Pivot_Engine` (15 phút — 2.0 điểm)
- **Đối soát Control Totals cả năm 2025 (576 dòng):**
  - Tổng đơn hàng (`SUM Orders`): .................... | Tổng Doanh thu: .................... Triệu VNĐ | Tổng Lợi nhuận ròng: .................... Triệu VNĐ.
- **Tóm tắt P2B & P4 theo 3 Nguồn lưu lượng (`Traffic_Source`):**

<div class="overflow-x-auto">

| Nguồn lưu lượng | Doanh thu (Tr.VNĐ) | Net Margin (%) | ROAS thực tế (vs Mục tiêu) | COGS / DT (%) | Ad Spend / DT (%) | Platform Fee / DT (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Shopee Ads | ............ | ......% | ...... (vs 5.5) | ......% | ......% | ......% |
| Shopee Live | ............ | ......% | ...... (vs 8.0) | ......% | ......% | ......% |
| Organic & Voucher | ............ | ......% | ...... (vs 12.0) | ......% | ......% | ......% |

</div>

- **Kiểm tra đối soát P4:** Tổng `COGS% + Ad_Spend% + Platform_Fee% + Net_Profit%` = `100.0%` (±0.1%) cho cả 3 nguồn: [ ] Đạt.

### Task 2: Danh mục 4 Biểu đồ chuyên sâu đã thiết kế (25 phút — 3.0 điểm)
<div class="overflow-x-auto">

| Biểu đồ | Loại biểu đồ | Nguồn (`02_Pivot_Engine`) | Tiêu đề hành động (Action Title) |
| :---: | :--- | :---: | :--- |
| **Biểu đồ 1** | Combo Chart (2 trục) | P1 (12 tháng) | "...................................................................................." |
| **Biểu đồ 2** | Clustered Column / Line | P2 (Quý × Nguồn) | "...................................................................................." |
| **Biểu đồ 3** | Horizontal Bar Chart | P3 (4 nhóm hàng) | "...................................................................................." |
| **Biểu đồ 4** | 100% Stacked Bar Chart | P4 (% Cơ cấu chi phí) | "...................................................................................." |

</div>

### Task 3: Bố cục Executive Dashboard 1 màn hình & Phân tích Key Takeaways trên `03_Dashboard_Report` (25 phút — 3.0 điểm)
- **4 Thẻ KPI Scorecard (nối công thức động từ `02_Pivot_Engine`):**
  1. *Tổng Doanh thu 2025:* .................... Triệu VNĐ
  2. *Lợi nhuận ròng & Net Margin:* .................... Triệu VNĐ (`........%`)
  3. *Tổng Đơn hàng & AOV:* .................... đơn (`.................... VNĐ/đơn`)
  4. *ROAS Tổng hợp Toàn gian hàng (tính gộp gồm cả Organic & Voucher):* `............`
- **Kiểm tra bố cục 1 màn hình (`A1:P38`, zoom 90%–100%):** [ ] Tắt Gridlines | [ ] 4 biểu đồ xếp lưới 2×2 thẳng hàng | [ ] 3 dòng Executive Key Takeaways đặt dưới lưới biểu đồ.
- **3 dòng Executive Key Takeaways (phân tích sự đánh đổi doanh thu – biên lợi nhuận Quý 4, hiệu quả nguồn traffic & cơ cấu chi phí):**
  1. ............................................................................................................................................................
  2. ............................................................................................................................................................
  3. ............................................................................................................................................................

### Task 4: Phân tích 02 phát hiện trực quan & 03 Khuyến nghị năm 2026 (25 phút — 2.0 điểm)
- **02 Phát hiện quan trọng nhất (dẫn chứng từ ít nhất 2 biểu đồ khác nhau):**
  1. *Phát hiện 1:* ........................................................................................................................................
  2. *Phát hiện 2:* ........................................................................................................................................
- **03 Khuyến nghị vận hành năm 2026:**

<div class="overflow-x-auto">

| STT | Vấn đề nhận diện | Hành động đề xuất | Căn cứ số liệu Dashboard | KPI theo dõi năm 2026 |
| :-: | :--- | :--- | :--- | :--- |
| 1 | ............................ | ........................................ | .................................... | .................................... |
| 2 | ............................ | ........................................ | .................................... | .................................... |
| 3 | ............................ | ........................................ | .................................... | .................................... |

</div>

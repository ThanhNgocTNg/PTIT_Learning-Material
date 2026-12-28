# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 09

## Thông tin sinh viên
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 09 — Bảng tổng hợp (Pivot Table) (Thời lượng: 60 phút)
- **Doanh nghiệp tình huống:** Vinamilk (600 bản ghi doanh số 2025)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S09_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Cấu hình và Đối soát Pivot Table 1 (`02_Pivot_Region_Channel`) (10 phút — 2.0 điểm)
- **Xác nhận cấu hình Pivot Table 1:**
  - `Rows`: `Region` → `Province` (Sort Descending theo Doanh thu) | `Columns`: `Channel` | `Values`: `SUM of Revenue_Million_VND` | `Filters`: `Order_Status = Hoàn thành`.
- **Đối soát `Grand Total` (570 bản ghi Hoàn thành):** .................... Triệu VNĐ (khớp Control Total `405,740.45`).

### Task 2: Kết quả Pivot Table 2A & 2B (`03_Pivot_Product_Quarter`) (15 phút — 3.0 điểm)
- **Bảng 2A — Cơ cấu & Biên lợi nhuận gộp theo 4 Dòng sản phẩm (`Order_Status = Hoàn thành`):**

<div class="overflow-x-auto">

| Dòng sản phẩm (`Product_Line`) | Doanh thu (Triệu VNĐ) | Tỷ trọng DT (%) | Lợi nhuận gộp (Triệu VNĐ) | Gross Margin (%) |
| :--- | :---: | :---: | :---: | :---: |
| 1. ........................................ | .................... | ........% | .................... | ........% |
| 2. ........................................ | .................... | ........% | .................... | ........% |
| 3. ........................................ | .................... | ........% | .................... | ........% |
| 4. ........................................ | .................... | ........% | .................... | ........% |
| **Grand Total** | **....................** | **100.0%** | **....................** | **........%** |

</div>

- **Bảng 2B — Xu hướng 3 Kênh phân phối qua 4 Quý (Triệu VNĐ):**

<div class="overflow-x-auto">

| Kênh phân phối (`Channel`) | Q1-2025 | Q2-2025 | Q3-2025 | Q4-2025 | Tăng trưởng Q4 vs Q1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| GT (Truyền thống) | ............ | ............ | ............ | ............ | ........% |
| MT (Siêu thị) | ............ | ............ | ............ | ............ | ........% |
| E-commerce | ............ | ............ | ............ | ............ | ........% |

</div>

### Task 3: Phân tích đa chiều và lập luận yếu tố ưu tiên (15 phút — 3.0 điểm)
1. **Khu vực, 2 tỉnh/thành (đối chiếu `Annual_Target_Rev_Million_VND`) và kênh phân phối đóng góp doanh thu lớn nhất:**  
   ................................................................................................................................................................
2. **Kênh có tốc độ tăng trưởng Q4 vs Q1 cao nhất (%), số liệu chứng minh và ý nghĩa dịch chuyển kênh năm 2026:**  
   ................................................................................................................................................................
3. **So sánh dòng sản phẩm dẫn đầu Doanh thu với dòng dẫn đầu Biên lợi nhuận gộp (đối chiếu chuẩn `38.5%`) & 01 yếu tố ưu tiên cần theo dõi:**  
   ................................................................................................................................................................

### Task 4: Đề xuất chiến lược kênh 2026 & Bản thiết kế Pivot Table mở rộng (20 phút — 2.0 điểm)
- **02 Định hướng chiến lược kênh và danh mục sản phẩm năm 2026 (ràng buộc: ngân sách MKT tăng tối đa 10%, không mở thêm NPP mới trong 6 tháng đầu năm):**
  1. *Định hướng 1 (Căn cứ số liệu → Mục tiêu KPI kỳ vọng → Điều kiện triển khai):* ...............................................
  2. *Định hướng 2 (Căn cứ số liệu → Mục tiêu KPI kỳ vọng → Điều kiện triển khai):* ...............................................
- **Bản thiết kế cấu hình Pivot Table thứ 3 đề xuất mở rộng (sản phẩm thiết kế, không bắt buộc dựng bảng thực tế):**
  - `Rows`: `..................` | `Columns`: `..................` | `Values`: `..................` | `Filters`: `..................`
  - *Câu hỏi quản trị & mục tiêu kiểm chứng:* .....................................................................................................

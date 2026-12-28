# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH — SESSION 12

## Thông tin sinh viên / Nhóm thực hiện
- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 12 — Kỹ năng kể chuyện với dữ liệu (Thời lượng: 60 phút)
- **Doanh nghiệp tình huống:** The Coffee House (540 bản ghi 10 cụm cửa hàng, 6 tháng đầu năm 2025)
- **Họ và tên:** ....................................................................................
- **Mã số sinh viên (MSSV):** ................................................................
- **Lớp / Khóa học:** QTKD K26 — PTIT x Rikkei Education
- **Đường dẫn tệp Google Sheets (`DA101_S12_[HoTen]_[MaSV]`, chế độ Viewer):**  
  `https://docs.google.com/spreadsheets/d/...`

---

## Phần 1: Báo cáo thực thi chuỗi nhiệm vụ (4 Tasks độc lập)

### Task 1: Tổng hợp dữ liệu và Xác định cụm điểm nóng trên `02_Story_Analysis` (10 phút — 2.0 điểm)
- **Đối soát Control Totals trên `01_Raw_Data` (trung bình đơn giản 540 dòng):** Tổng Doanh thu = .................... Tr.VNĐ | Tổng Đơn lặp lại = .................... | Thời gian chờ TB = .......... phút.
- **Quy tắc phân loại cụm điểm nóng (theo `tch_store_cluster_benchmarks.csv`):** Vi phạm từ 2/3 ngưỡng SLA (`Churn > 18.0%`, `Wait Time > 4.0 phút`, `CSAT < 4.4`) hoặc `Churn > 18.0%` liên tục từ 3 tháng trở lên.
- **Kết quả xác định nhóm điểm nóng vs nhóm ổn định (có trọng số `Active_Members` ở Bảng 2):**
  - Các cụm cửa hàng điểm nóng xác định được: ........................................................................................
  - Hạng thành viên (`Member_Tier`) chịu tác động mạnh nhất & `Weighted Churn Rate`: ..................................

### Task 2: Danh mục 02 Biểu đồ dẫn chuyện trên `02_Story_Analysis` (15 phút — 3.0 điểm)
<div class="overflow-x-auto">

| Biểu đồ | Loại biểu đồ & Chỉ số thể hiện | Tiêu đề hành động (Action Title) | Phát hiện trực quan chính |
| :---: | :--- | :--- | :--- |
| **Biểu đồ 1** | Line Chart (Nhóm điểm nóng vs TB nhóm ổn định) | "...................................................................." | .................................................... |
| **Biểu đồ 2** | Combo Chart 2 trục theo tháng (Nhóm điểm nóng: `Avg_Wait_Time_Min` vs `..........`) | "...................................................................." | .................................................... |

</div>

- **Lý do chọn chỉ số trục phải (`Churn_Rate_Pct` hoặc `CSAT_Score_5`) & Lưu ý tương quan (Correlation) vs nhân quả (Causation):**  
  ................................................................................................................................................................

### Task 3: Ma trận Observation – Insight và Ước tính doanh thu suy giảm (15 phút — 3.0 điểm)
<div class="overflow-x-auto">

| Cặp | Quan sát thuần số liệu (`Observation`) | Phát hiện cốt lõi (`Insight` — Bám sát bằng chứng dữ liệu) |
| :-: | :--- | :--- |
| **01** | ........................................................................ | ........................................................................ |
| **02** | ........................................................................ | ........................................................................ |

</div>

- **Ước tính doanh thu mua lặp lại suy giảm tại nhóm điểm nóng (T1–T6/2025):**
  - Công thức / Giả định ước tính: ............................................................................................................
  - Con số ước tính: .................... Triệu VNĐ *(Ghi chú: Đây là giá trị ước tính phục vụ minh họa quy mô, không phải tổn thất hạch toán xác nhận).*

### Task 4: Câu chuyện Dữ liệu 4 phần & 02 Giải pháp kèm KPI sau 60 ngày (20 phút — 2.0 điểm)
- **Executive Data Story (200–250 từ theo đúng 4 phần):**
  1. **Bối cảnh / Câu hỏi kinh doanh:** ........................................................................................................
  2. **Observation:** ....................................................................................................................................
  3. **Insight:** ............................................................................................................................................
  4. **Recommendation:** ............................................................................................................................
- **Bảng chi tiết 02 Giải pháp vận hành / ứng dụng:**

<div class="overflow-x-auto">

| STT | Giải pháp đề xuất | Bộ phận thực hiện & Thời hạn | Chỉ số nền hiện tại | KPI mục tiêu sau 60 ngày |
| :-: | :--- | :--- | :---: | :---: |
| 1 | ........................................ | .................................... | .................... | .................... |
| 2 | ........................................ | .................................... | .................... | .................... |

</div>

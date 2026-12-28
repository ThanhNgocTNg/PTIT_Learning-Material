# Bài thực hành Session 12: Kỹ năng Kể chuyện với Dữ liệu — Giải mã Tỷ lệ Rời bỏ Hội viên tại The Coffee House

- **Học phần:** `DA101` — Data Analyst Foundation
- **Buổi học:** Session 12 — Kỹ năng kể chuyện với dữ liệu (Buổi Lý thuyết)
- **Chuẩn đầu ra liên kết:** `CLO5`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ:** Google Sheets và Phiếu trình bày bài làm (`DA101_S12_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Phân biệt rạch ròi ba cấp độ lập luận dữ liệu: **Quan sát (`Observation`)**, **Phát hiện cốt lõi (`Insight`)** và **Đề xuất hành động (`Recommendation`)**.
- Kết hợp tổng hợp số liệu và vẽ biểu đồ dẫn chuyện (`Line Chart` với màu nhấn tương phản và `Combo Chart` 2 trục) trên Google Sheets để chứng minh mối liên hệ giữa biến vận hành và kết quả kinh doanh.
- Xây dựng hoàn chỉnh một **Câu chuyện Dữ liệu 4 phần (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`)** ngắn gọn, thuyết phục dành cho cấp quản lý.

---

## 2. Bối cảnh doanh nghiệp & Bộ dữ liệu

### Vai trò của bạn
Bạn là **Chuyên viên Phân tích Trải nghiệm Khách hàng & Hội viên (CRM & Customer Analytics Specialist)** tại **The Coffee House**.

### Tình huống kinh doanh
Trong 6 tháng đầu năm 2025 (`2025-01` đến `2025-06`), Giám đốc Marketing lo ngại khi thấy số lượng hội viên hoạt động (`Active_Members`) và doanh thu mua lặp lại suy giảm tại một số cụm cửa hàng. Một số ý kiến đề xuất *"tung mã giảm giá 30% trên App toàn chuỗi để giữ khách"*. Trước khi phê duyệt ngân sách khuyến mãi tốn kém, Ban Giám đốc yêu cầu bạn kiểm tra bộ dữ liệu 540 dòng trên **10 cụm cửa hàng** (kết hợp chỉ số hội viên `Retention`, `Churn` và chỉ số vận hành `Avg_Wait_Time_Min`, `CSAT_Score_5`) để tìm bằng chứng thực sự và kể lại câu chuyện dữ liệu trong **60 phút**.

### Bộ dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 12):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/15yEVyTjx-Y9swv4VabXSJAwFQCvEIDBc)
- **Tệp dữ liệu quy mô lớn (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`tch_loyalty_retention_2025.csv`** *(540 dòng × 13 cột — 6 tháng × 10 cụm cửa hàng × 3 khung giờ × 3 hạng thẻ)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1UocSpnlvj_fzVtXu37uL4KgLFa_kuhyHOtzA5PpJBGk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1NxHZxgWy7J_Wi5B4Szx1ClpB3-HkbjVS/view)
  - **`tch_store_cluster_benchmarks.csv`** *(10 dòng × 8 cột — Bảng chuẩn SLA 10 cụm cửa hàng: `Max_Wait_Time_Min = 4.0 phút`, `Target_CSAT_5 = 4.4`, `Target_Retention_Pct = 82.0%`, `Max_Churn_Pct = 18.0%` — liên kết qua khóa `Store_Cluster` để xác định cụm điểm nóng vượt ngưỡng)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1kfm7NSLLWxmCbY0q5c4qngXPFSB1iQuc6CrQh7uKbY8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ERFTFIGLKEsVR71Gt2nGCjK4muLPODAq/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/17pZUPnB7qIlQzMpAi492Om0WaQ6Ed-f_/view)

#### Bảng trích xuất mẫu `tch_loyalty_retention_2025.csv` (5/540 dòng đầu × 13 cột):
<div class="overflow-x-auto">

| Month | City | Store_Cluster | Peak_Time_Slot | Member_Tier | Active_Members | Repeat_Orders | Avg_Order_Value_VND | Revenue_Million_VND | Retention_Rate_Pct | Churn_Rate_Pct | Avg_Wait_Time_Min | CSAT_Score_5 |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 2025-01 | TP.HCM | Quận 1 - Văn phòng | Sáng (07:30-09:30) | Thành viên Mới | 1419 | 1463 | 58000 | 84.9 | 70.1 | 29.9 | 6.4 | 4.4 |
| 2025-01 | TP.HCM | Quận 1 - Văn phòng | Sáng (07:30-09:30) | Hạng Bạc | 1008 | 2035 | 72000 | 146.5 | 81.7 | 18.3 | 6.4 | 4.4 |
| 2025-01 | TP.HCM | Quận 1 - Văn phòng | Sáng (07:30-09:30) | Hạng Vàng & Kim Cương | 404 | 1435 | 94000 | 134.9 | 88.8 | 11.2 | 6.8 | 4.5 |
| 2025-01 | TP.HCM | Quận 1 - Văn phòng | Chiều (14:00-17:00) | Thành viên Mới | 1007 | 1131 | 58000 | 65.6 | 76.4 | 23.6 | 4.3 | 4.8 |
| 2025-01 | TP.HCM | Quận 1 - Văn phòng | Chiều (14:00-17:00) | Hạng Bạc | 760 | 1573 | 72000 | 113.3 | 83.8 | 16.2 | 4.7 | 4.8 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`tch_loyalty_retention_2025.csv`:** **540 dòng sạch** (6 tháng × 10 cụm cửa hàng × 3 khung giờ × 3 hạng thẻ).
  - Tổng doanh thu (`SUM Revenue_Million_VND`): **69,947.80 Triệu VNĐ**.
  - Tổng số đơn mua lặp lại (`SUM Repeat_Orders`): **900,431** đơn.
  - Thời gian chờ trung bình toàn mẫu (`AVERAGE Avg_Wait_Time_Min` trên 540 dòng): **4.90 phút** (`Churn_Rate_Pct` trung bình đơn giản theo dòng: **17.1%**; `CSAT_Score_5` trung bình đơn giản theo dòng: **4.73** — *lưu ý: các giá trị trung bình theo dòng này dùng để đối soát nhập tệp gốc; khi tổng hợp so sánh theo hạng thành viên có quy mô hội viên khác nhau ở Nhiệm vụ 1, cần dùng trung bình có trọng số theo `Active_Members` hoặc tách riêng theo từng hạng thẻ*).
- **`tch_store_cluster_benchmarks.csv`:** Bảng chuẩn SLA gồm **10 dòng** (`TCH-BM-01` đến `TCH-BM-10`).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Chuỗi nhiệm vụ thực hành (Tổng thời lượng: 60 phút)

### Nhiệm vụ 1: Tổng hợp số liệu và nhận diện cụm điểm nóng theo quy tắc SLA (10 phút — Vận dụng cơ bản — 20%)
1. Tạo tệp Google Sheets `DA101_S12_[HoTen]_[MaSV]`, nhập `tch_loyalty_retention_2025.csv` vào tab `01_Raw_Data` và đối soát 3 Control Totals (`69,947.80` triệu DT; `900,431` đơn lặp lại; `4.90` phút chờ TB).
2. Trên tab `02_Story_Analysis`, dùng Pivot Table lập 2 bảng phân tích bắt buộc:
   - **Bảng 1 (Theo Cụm cửa hàng & Tháng):** Lập bảng tổng hợp **đủ cả 4 chỉ số bắt buộc** (`AVERAGE Churn_Rate_Pct`, `AVERAGE Avg_Wait_Time_Min`, `AVERAGE CSAT_Score_5`, `SUM Revenue_Million_VND`) theo 10 cụm cửa hàng (và bảng `Churn_Rate_Pct` theo `Month × Store_Cluster` làm nguồn vẽ Biểu đồ 1). Đối chiếu chuẩn `tch_store_cluster_benchmarks.csv` theo **quy tắc phân loại thống nhất**: xếp vào **nhóm cụm điểm nóng (Hotspot)** nếu cụm vi phạm **từ 2/3 ngưỡng SLA trở lên** (`Churn > 18.0%`, `Wait Time > 4.0 phút`, `CSAT < 4.4`) hoặc có `Churn > 18.0%` liên tục từ 3 tháng trở lên; các cụm còn lại thuộc **nhóm ổn định**.
   - **Bảng 2 (Theo Hạng thành viên `Member_Tier`):** So sánh `SUM Active_Members`, `SUM Revenue_Million_VND` và **tỷ lệ rời bỏ có trọng số** (`Weighted Churn Rate = SUM(Active_Members * Churn_Rate_Pct) / SUM(Active_Members)` — hoặc trình bày tách riêng từng hạng thẻ) giữa nhóm điểm nóng và nhóm ổn định để tránh sai lệch khi quy mô hội viên giữa các hạng thẻ khác nhau.

### Nhiệm vụ 2: Thiết kế 02 biểu đồ dẫn chuyện có điểm nhấn thị giác (15 phút — Vận dụng nâng cao — 30%)
Trên tab `02_Story_Analysis`, vẽ **02 biểu đồ cốt lõi** với màu nhấn tương phản (đỏ/cam cho cụm điểm nóng, xám nhạt cho nhóm ổn định) và **Action Title** rõ ràng:
1. **Biểu đồ 1 — Line Chart (Phát hiện điểm nóng, chống rối mắt):** Diễn biến `Churn_Rate_Pct` qua 6 tháng (`2025-01`..`2025-06`). *Để tránh rối mắt khi vẽ đồng thời 10 đường*, chỉ hiển thị các **cụm điểm nóng** (màu đỏ/cam nổi bật) đặt cạnh **đường trung bình nhóm ổn định** (hoặc 2 cụm ổn định tiêu biểu màu xám nhạt).
2. **Biểu đồ 2 — Combo Chart 2 trục (Đối chiếu chỉ số vận hành):** Tổng hợp dữ liệu **theo từng tháng (`2025-01`..`2025-06`) lọc riêng cho nhóm cụm điểm nóng**; đặt cột `AVERAGE Avg_Wait_Time_Min` (trục trái, phút) song song với đường `AVERAGE Churn_Rate_Pct` hoặc `AVERAGE CSAT_Score_5` (trục phải — nêu rõ lý do chọn chỉ số này). *(Lưu ý phương pháp luận: biểu đồ thể hiện **mối liên hệ đồng biến/nghịch biến — Correlation**, không tự chứng minh quan hệ nhân quả tuyệt đối — Causation).*

### Nhiệm vụ 3: Chuẩn hóa Ma trận Observation – Insight và Ước tính doanh thu suy giảm (15 phút — Phân tích — 30%)
Điền vào Phiếu trình bày bài làm (tuân thủ rạch ròi: `Observation` = mô tả thuần số liệu khách quan; `Insight` = giải thích ý nghĩa kinh doanh từ bằng chứng đối chiếu đa biến; `Recommendation` = hành động cụ thể):
1. Viết **02 Quan sát (`Observation`)** thuần số liệu mô tả chính xác diễn biến tại cụm điểm nóng, khung giờ cao điểm (`Peak_Time_Slot`) và hạng thành viên.
2. Chuyển hóa thành **02 `Insight` bám sát bằng chứng dữ liệu** (diễn giải thận trọng mối liên hệ giữa thời gian chờ vượt ngưỡng SLA, `CSAT` giảm và `Churn Rate` tăng tại khung giờ cao điểm — từ đó đánh giá vì sao giải pháp giảm giá 30% tràn lan chưa chạm đúng điểm nghẽn vận hành; không suy diễn nguyên nhân ngoài phạm vi dữ liệu).
3. Thực hiện một phép **ước tính minh bạch** biến động doanh thu mua lặp lại tại nhóm điểm nóng từ Tháng 1 đến Tháng 6 bằng công thức rõ ràng: sử dụng chênh lệch `(Repeat_Orders_T6 - Repeat_Orders_T1) × Avg_Order_Value_VND` (hoặc chênh lệch `SUM Revenue_Million_VND` của nhóm điểm nóng giữa T6 và T1). Nêu rõ giả định, giới hạn và ghi chú đây là **con số ước tính quy mô**, không phải tổn thất hạch toán thực tế.

### Nhiệm vụ 4: Soạn thảo Câu chuyện Dữ liệu 4 phần trình Ban Giám đốc (20 phút — Sáng tạo — 20%)
Hoàn thiện bản **Executive Data Story** (200–250 từ) trên Phiếu trình bày theo đúng khung thống nhất **4 phần**:
1. **Bối cảnh / Câu hỏi kinh doanh:** Vấn đề sụt giảm hội viên và câu hỏi trước quyết định ngân sách giảm giá 30%.
2. **Observation:** Số liệu cụ thể về điểm nóng, khung giờ và hạng thẻ.
3. **Insight:** Mối liên hệ giữa điểm nghẽn thời gian chờ (`Avg_Wait_Time_Min`), điểm hài lòng (`CSAT_Score_5`) và tỷ lệ rời bỏ (`Churn_Rate_Pct`).
4. **Recommendation:** Đề xuất **02 giải pháp vận hành/ứng dụng cụ thể** kèm bộ phận thực hiện, thời hạn và **KPI mục tiêu sau 60 ngày** (ghi rõ mức nền hiện tại và mức mục tiêu hợp lý do sinh viên đề xuất từ dữ liệu).

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`DA101_S12_[HoTen]_[MaSV]`):**
   - Tab `01_Raw_Data`: Nguyên trạng 540 dòng gốc.
   - Tab `02_Story_Analysis`: Đủ 2 bảng phân tích và 2 biểu đồ dẫn chuyện có Action Title và phối màu tương phản.
2. **Phiếu trình bày bài làm:** Hoàn thành `BTTH/DA101_S12_Phieu_Trinh_Bay_Bai_Lam.md` kèm đường dẫn Google Sheets (`Viewer`).

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm: **10.0 điểm**:

- **Tiêu chí 1 — Tổng hợp dữ liệu và xác định điểm nóng có căn cứ SLA (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đối soát đúng Control Totals (`69,947.80` triệu DT; `900,431` đơn lặp lại; `4.90` phút chờ TB); lập đúng 2 bảng phân tích và xác định chính xác nhóm điểm nóng dựa trên tiêu chí đối chiếu `tch_store_cluster_benchmarks.csv`.
  - *Khá (1.4 – 1.7):* Tổng hợp đúng theo cụm nhưng chưa bóc tách rõ sự khác biệt giữa 3 hạng hội viên.
  - *Trung bình (1.0 – 1.3):* Chỉ tính trung bình chung toàn chuỗi làm mờ điểm nóng cục bộ.
  - *Chưa đạt (< 1.0):* Sai số liệu tổng hợp.
- **Tiêu chí 2 — Thiết kế 02 biểu đồ dẫn chuyện có điểm nhấn thị giác (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Đủ 2 biểu đồ (Line Chart tách biệt nhóm điểm nóng bằng màu nhấn vs nền xám; Combo Chart 2 trục đối chiếu `Avg_Wait_Time_Min` với `Churn`/`CSAT` kèm giải thích chọn chỉ số), có Action Title sắc bén.
  - *Khá (2.1 – 2.6):* Đủ 2 biểu đồ nhưng phối màu thiếu điểm nhấn hoặc tiêu đề chưa nêu rõ thông điệp.
  - *Trung bình (1.5 – 2.0):* Chỉ vẽ 1 biểu đồ hoặc chưa thể hiện được mối liên hệ giữa hai biến.
  - *Chưa đạt (< 1.5):* Không có biểu đồ hỗ trợ kể chuyện.
- **Tiêu chí 3 — Phân biệt chuẩn xác Observation – Insight và phép ước tính minh bạch (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0):* Tách bạch hoàn toàn `Observation` (mô tả thuần số liệu) với `Insight` (giải thích ý nghĩa từ bằng chứng, diễn giải thận trọng mối liên hệ tương quan — không suy diễn nhân quả tuyệt đối ngoài dữ liệu); phép ước tính biến động doanh thu mua lặp lại nêu rõ công thức (`Repeat_Orders × AOV` hoặc chênh lệch `Revenue`), giả định và giới hạn.
  - *Khá (2.1 – 2.6):* Tìm đúng mối liên hệ vận hành nhưng diễn đạt còn hơi lẫn giữa Observation và Insight.
  - *Trung bình (1.5 – 2.0):* Insight chỉ lặp lại mô tả số liệu bề mặt.
  - *Chưa đạt (< 1.5):* Không bám sát bằng chứng dữ liệu.
- **Tiêu chí 4 — Cấu trúc Câu chuyện Dữ liệu 4 phần và KPI sau 60 ngày (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0):* Đủ 4 phần (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`) mạch lạc; 2 giải pháp thực tế có bộ phận phụ trách, mức nền hiện tại và KPI mục tiêu đo lường sau 60 ngày.
  - *Khá (1.4 – 1.7):* Đủ 4 phần nhưng giải pháp thiếu chỉ tiêu định lượng hoặc chưa rõ đơn vị thực thi.
  - *Trung bình (1.0 – 1.3):* Viết dài dòng, thiếu cấu trúc 4 phần.
  - *Chưa đạt (< 1.0):* Không hoàn thành bài Data Story.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Kiểm tra tính nhất quán 100% giữa con số trên 2 bảng, 2 biểu đồ và bài viết Data Story 4 phần (đối soát Control Totals).
- Nộp link Google Sheets (chế độ `Viewer`) và Phiếu trình bày bài làm lên LMS.

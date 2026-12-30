# Bài tập về nhà: Thực hành tính toán KPI vận hành nhóm hàng Tươi – Khô và kiểm soát hao hụt tại Bách Hóa Xanh

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S07_BTVN_M5_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thực hành tổng hợp đa chiều, tính toán bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro hiệu quả trên dữ liệu thực tế)
- **Session:** Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Bách Hóa Xanh** (chuỗi siêu thị mini chuyên thực phẩm tươi sống và hàng tiêu dùng thiết yếu) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `bachhoaxanh_fresh_dry_operations.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Region`), Loại cửa hàng (`Store_Type`), Khối ngành hàng (`Department`: Tươi/Khô), Nhóm sản phẩm (`Product_Group`) và Trạng thái cửa hàng (`Store_Status`). Ban Vận hành Bách Hóa Xanh cần đánh giá hiệu quả `400` bản ghi vận hành năm 2025 (`39.292.919.000 VNĐ` doanh thu thuần, `9.056.535.000 VNĐ` lợi nhuận gộp) giữa khối Hàng Tươi sống và Hàng Khô, đặc biệt có `64` bản ghi ở trạng thái `Cảnh báo hao hụt` (`Shrinkage_Spoilage_VND`) đe dọa lợi nhuận cửa hàng. Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **Bách Hóa Xanh**, bạn được giao xử lý trọn bộ dữ liệu `bachhoaxanh_fresh_dry_operations.csv` (400 bản ghi) trong phạm vi kiến thức *Thực hành tính toán các chỉ số phân tích kinh doanh*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu `$`, đối chiếu KPI thực tế với ngưỡng mục tiêu và nhận diện phân khúc rủi ro (biên lợi nhuận âm, hao hụt cao, dưới điểm hòa vốn)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Bách Hóa Xanh.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 07):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1NvbO44aeIVZpGzObjOID6aITvMEAcKZy)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`bachhoaxanh_fresh_dry_operations.csv`** *(400 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1dHvQbj6CPob-Tf6TJgOFh_9QJCgCOYd4weOwJU8aeJ4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1SGw4wE6RKIJShvSu4jZOE53uOiKXK9jz/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1ESfPKscQ7_Cz3fCwERpMtxkD6nlu7X9b/view)

#### Bảng trích xuất mẫu `bachhoaxanh_fresh_dry_operations.csv` (5/400 dòng đầu — hiển thị 12/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Record_ID | Report_Date | Region | Store_Type | Department | Product_Group | Transactions_Count | Net_Revenue_VND | COGS_VND | Shrinkage_Spoilage_VND | Operating_Cost_VND | Store_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| BHX07-1001 | 2025-08-25 | TP.HCM | BHX Mini Khu dân cư | Hàng Khô & FMCG | Đồ uống & Sữa | 1026 | 152874000 | 123828000 | 759000 | 18119000 | Hoạt động ổn định |
| BHX07-1002 | 2025-03-16 | Bình Dương | BHX Mini Khu dân cư | Hàng Tươi sống | Trái cây tươi | 588 | 90552000 | 67008000 | 2943000 | 12222000 | Hoạt động ổn định |
| BHX07-1003 | 2025-11-16 | Đồng Nai | BHX Mini Khu dân cư | Hàng Tươi sống | Thịt & Thủy sản | 738 | 105534000 | 82317000 | 5942000 | 14757000 | Hoạt động ổn định |
| BHX07-1004 | 2025-11-13 | Đà Nẵng | BHX Chợ truyền thống | Hàng Khô & FMCG | Đồ uống & Sữa | 874 | 128478000 | 104067000 | 954000 | 18527000 | Hoạt động ổn định |
| BHX07-1005 | 2025-06-25 | Bình Dương | BHX Mini Khu dân cư | Hàng Tươi sống | Trái cây tươi | 299 | 37076000 | 27436000 | 1747000 | 5563000 | Hoạt động ổn định |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`bachhoaxanh_fresh_dry_operations.csv`:** **400 dòng × 17 cột** dữ liệu sạch cả năm 2025 (Q1–Q4/2025), gồm `294` bản ghi `Hoạt động ổn định`, `64` bản ghi `Cảnh báo hao hụt`, `42` bản ghi `Đang tối ưu mặt bằng`.
  - Tổng doanh thu thuần (`SUM Net_Revenue_VND`): **39.292.919.000 VNĐ**.
  - Tổng lợi nhuận gộp (`Net_Revenue_VND - COGS_VND`, tự tính): **9.056.535.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Chuẩn bị dữ liệu và tính cột chỉ số nền:** Mở tệp `bachhoaxanh_fresh_dry_operations.csv`, bảo toàn 400 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` để lập các cột công thức động nền tảng và đối soát khớp 100% Control Totals.
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Thiết kế hoàn chỉnh bảng báo cáo KPI vận hành Tươi – Khô trên tab `03_KPI_Report` gồm 3 bảng tổng hợp (`Department × Store_Type`, `Product_Group`, `Quarter × Region`) bằng 100% công thức động khóa `$` và `IFERROR`.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Tổng hợp chẩn đoán hiệu quả vận hành năm 2025 của Bách Hóa Xanh và đề xuất 03 hành động ưu tiên nhằm kiểm soát hao hụt và nâng lợi nhuận vận hành.
4. **Hoàn thiện khuyến nghị quản trị định lượng:** Kiểm tra lại toàn bộ khóa tham chiếu `$`, hàm bẫy lỗi `IFERROR` và nguyên lý Tổng tử số / Tổng mẫu số trên tab `03_KPI_Report`, sau đó chốt phương án tối ưu kèm mục tiêu KPI cho Bách Hóa Xanh.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (400 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (hệ thống 3 bảng tổng hợp KPI liên hoàn bằng 100% công thức `SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS`, khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho Bách Hóa Xanh:** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu cả năm 2025 (Q1–Q4/2025), nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `bachhoaxanh_fresh_dry_operations.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `bachhoaxanh_fresh_dry_operations.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế hệ thống báo cáo KPI quản trị 3 chiều liên hoàn bằng 100% công thức động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế hoàn chỉnh tab `03_KPI_Report` gồm đủ 3 bảng tổng hợp liên hoàn theo đúng các lát cắt yêu cầu bằng 100% công thức động (`SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS`, khóa `$`, bọc `IFERROR`), tính mọi tỷ lệ KPI (chỉ gồm bộ chỉ số đã học như Biên LN, AOV, CVR, CPA, tỷ lệ hủy/hao hụt) đúng nguyên lý Tổng tử số / Tổng mẫu số, 0 lỗi công thức và 0 giá trị nhập tay.
  - *Giỏi (2.8 – < 3.15 điểm):* Hoàn thiện đủ 3 bảng tổng hợp khớp 100% Control Totals bằng công thức động nhưng bố cục trình bày hoặc định dạng đơn vị ở 1 bảng phụ chưa thật đồng nhất.
  - *Khá (2.25 – < 2.8 điểm):* Dựng được 2/3 bảng tổng hợp chuẩn công thức động, bảng còn lại còn thiếu chỉ số hoặc chưa bọc `IFERROR`/khóa `$` đầy đủ.
  - *Trung bình (1.75 – < 2.25 điểm):* Hệ thống bảng báo cáo rời rạc, còn trộn lẫn số liệu nhập tay tĩnh hoặc sai nguyên lý tính tỷ lệ ở 1 bảng.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện hệ thống 3 bảng KPI động hoặc gõ tay kết quả.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho Bách Hóa Xanh (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của Bách Hóa Xanh giai đoạn cả năm 2025 (Q1–Q4/2025) trên toàn bộ các lát cắt (Khu vực (`Region`), Loại cửa hàng (`Store_Type`), Khối ngành hàng (`Department`: Tươi/Khô), Nhóm sản phẩm (`Product_Group`) và Trạng thái cửa hàng (`Store_Status`)), xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của Bách Hóa Xanh nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `bachhoaxanh_fresh_dry_operations.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

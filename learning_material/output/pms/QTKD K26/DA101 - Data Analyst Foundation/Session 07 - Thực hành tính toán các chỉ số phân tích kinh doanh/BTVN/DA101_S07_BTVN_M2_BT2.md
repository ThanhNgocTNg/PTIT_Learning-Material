# Bài tập về nhà: Thực hành tính toán KPI vận hành nhóm hàng Tươi – Khô và kiểm soát hao hụt tại Bách Hóa Xanh

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S07_BTVN_M2_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thực hành tổng hợp đa chiều, tính toán bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro hiệu quả trên dữ liệu thực tế)
- **Session:** Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Bách Hóa Xanh** (chuỗi siêu thị mini chuyên thực phẩm tươi sống và hàng tiêu dùng thiết yếu) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `bachhoaxanh_fresh_dry_operations.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Region`), Loại cửa hàng (`Store_Type`), Khối ngành hàng (`Department`: Tươi/Khô), Nhóm sản phẩm (`Product_Group`) và Trạng thái cửa hàng (`Store_Status`). Ban Vận hành Bách Hóa Xanh cần đánh giá hiệu quả `400` bản ghi vận hành năm 2025 (`39.292.919.000 VNĐ` doanh thu thuần, `9.056.535.000 VNĐ` lợi nhuận gộp) giữa khối Hàng Tươi sống và Hàng Khô, đặc biệt có `64` bản ghi ở trạng thái `Cảnh báo hao hụt` (`Shrinkage_Spoilage_VND`) đe dọa lợi nhuận cửa hàng. Ở giai đoạn rà soát nâng cao (M2), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `bachhoaxanh_fresh_dry_operations.csv` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.

## 3. Tình huống
Đóng vai **Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)** tại **Bách Hóa Xanh**, bạn được giao xử lý trọn bộ dữ liệu `bachhoaxanh_fresh_dry_operations.csv` (400 bản ghi) trong phạm vi kiến thức *Thực hành tính toán các chỉ số phân tích kinh doanh*. Ở mức độ **M2**, yêu cầu đặt ra là mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu `$`, đối chiếu KPI thực tế với ngưỡng mục tiêu và nhận diện phân khúc rủi ro (biên lợi nhuận âm, hao hụt cao, dưới điểm hòa vốn)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Bách Hóa Xanh.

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Mở rộng bảng tổng hợp bằng `SUMIFS`/`AVERAGEIFS` theo `Store_Type` và `Product_Group`, tính thêm Tỷ lệ mua hàng (`Transactions_Count / Footfall_Customers`) và Giá trị giỏ hàng thực tế (`SUM Net_Revenue / SUM Transactions_Count`).
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** So sánh hiệu quả sinh lời sau hao hụt giữa Hàng Tươi sống và Hàng Khô, nêu 02 nhận định định lượng rõ ràng.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **250 – 400 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (400 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng tổng hợp 2 chiều dùng hàm điều kiện đa tiêu chí (`SUMIFS` kèm `AVERAGEIFS`/`COUNTIFS` theo yêu cầu M2), khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (250 – 400 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 nhận định định lượng cho Bách Hóa Xanh:** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `bachhoaxanh_fresh_dry_operations.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `bachhoaxanh_fresh_dry_operations.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật mở rộng bảng KPI 2 chiều bằng hàm điều kiện đa tiêu chí đúng nguyên lý Tổng tử số / Tổng mẫu số (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết lập chính xác 100% bảng tổng hợp 2 chiều bằng `SUMIFS` và `AVERAGEIFS` theo `Store_Type` và `Product_Group`, tính đủ Tỷ lệ mua hàng, Giá trị giỏ hàng thực tế, Tỷ lệ hao hụt và Biên LN vận hành; mọi tỷ lệ phần trăm và chỉ số bình quân tính đúng nguyên lý Tổng tử số / Tổng mẫu số, sạch lỗi công thức.
  - *Giỏi (2.8 – < 3.15 điểm):* Kết quả bảng 2 chiều khớp Control Totals nhưng còn thiếu tối ưu khóa `$` ở 1 vùng kéo công thức hoặc thiếu `IFERROR` ở 1 phép chia phụ.
  - *Khá (2.25 – < 2.8 điểm):* Dựng được bảng 2 chiều bằng công thức nhưng còn sai 1 điều kiện trong `SUMIFS`/`COUNTIFS` hoặc tính sai mẫu số của 1 chỉ số tỷ lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ dựng được bảng 1 chiều rời rạc, chưa kết hợp đúng hàm đa điều kiện hoặc còn gõ tay kết quả ở vài ô.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không sử dụng hàm điều kiện đa tiêu chí hoặc bảng KPI sai lệch nghiêm trọng.
- **Tiêu chí 3 — So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho Bách Hóa Xanh (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* So sánh chính xác theo 2 chiều dữ liệu thực có (Khu vực (`Region`), Loại cửa hàng (`Store_Type`), Khối ngành hàng (`Department`: Tươi/Khô), Nhóm sản phẩm (`Product_Group`) và Trạng thái cửa hàng (`Store_Status`)) và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `bachhoaxanh_fresh_dry_operations.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* So sánh đúng xu hướng giữa các nhóm của Bách Hóa Xanh và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.
  - *Khá (1.95 – < 2.4 điểm):* Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* So sánh sai lệch với số liệu thực tế trong `bachhoaxanh_fresh_dry_operations.csv` hoặc không rút ra được nhận định nào.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 250 – 400 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M2, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

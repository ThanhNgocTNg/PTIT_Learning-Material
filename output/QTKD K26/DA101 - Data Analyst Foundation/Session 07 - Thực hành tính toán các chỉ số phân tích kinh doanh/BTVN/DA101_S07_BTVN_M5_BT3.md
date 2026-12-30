# Bài tập về nhà: Thực hành phân tích KPI tài chính cửa hàng theo mô hình WinMart và WinMart+ tại WinCommerce (WinMart / WinMart+)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S07_BTVN_M5_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thực hành tổng hợp đa chiều, tính toán bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro hiệu quả trên dữ liệu thực tế)
- **Session:** Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**WinCommerce (WinMart / WinMart+)** (hệ thống bán lẻ hiện đại vận hành song song mô hình siêu thị và cửa hàng tiện lợi) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `winmart_store_format_financials.csv` quy mô **380 dòng × 16 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Cơ cấu ngành hàng (`Category_Mix`), Quý (`Quarter`) và Trạng thái tài chính (`Store_Status`). Ban Tài chính WinCommerce rà soát `380` bản ghi kết quả kinh doanh cửa hàng năm 2025 (`177.443.649.000 VNĐ` doanh thu thuần, `42.529.942.000 VNĐ` lợi nhuận gộp) phân tách theo mô hình `WinMart` / `WinMart+` và cấu trúc chi phí mặt bằng (`Rent_Utility_VND`) – nhân sự (`Staff_Operating_VND`). Hiện có `58` bản ghi ở trạng thái `Dưới điểm hòa vốn` và `42` bản ghi `Cần rà soát chi phí` cần được lượng hóa nguyên nhân. Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **WinCommerce (WinMart / WinMart+)**, bạn được giao xử lý trọn bộ dữ liệu `winmart_store_format_financials.csv` (380 bản ghi) trong phạm vi kiến thức *Thực hành tính toán các chỉ số phân tích kinh doanh*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu `$`, đối chiếu KPI thực tế với ngưỡng mục tiêu và nhận diện phân khúc rủi ro (biên lợi nhuận âm, hao hụt cao, dưới điểm hòa vốn)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của WinCommerce (WinMart / WinMart+).

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 07):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1NvbO44aeIVZpGzObjOID6aITvMEAcKZy)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`winmart_store_format_financials.csv`** *(380 dòng × 16 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1kuizyIjApx1e6BHm_UPuxGrERZ_ktyg4K-bSggIAhQM/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1yzjkqsldQcK7AAnP3dcRpGQZQ8sCmXSJ/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1ESfPKscQ7_Cz3fCwERpMtxkD6nlu7X9b/view)

#### Bảng trích xuất mẫu `winmart_store_format_financials.csv` (5/380 dòng đầu — hiển thị 12/16 cột tiêu biểu):
<div class="overflow-x-auto">

| Record_ID | Month | Quarter | Region | Store_Format | Category_Mix | Bills_Count | Net_Revenue_VND | COGS_VND | Rent_Utility_VND | Staff_Operating_VND | Store_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WINC07-1001 | 2025-06 | Q2-2025 | Hải Phòng | WinMart+ Khu dân cư | Đồ uống & Sữa | 1919 | 274417000 | 219534000 | 19666000 | 32630000 | Cần rà soát chi phí |
| WINC07-1002 | 2025-10 | Q4-2025 | Cần Thơ | WinMart+ Rural | Đồ uống & Sữa | 1809 | 170046000 | 136037000 | 18225000 | 16738000 | Đạt chỉ tiêu |
| WINC07-1003 | 2025-08 | Q3-2025 | TP.HCM | WinMart+ Rural | Phi thực phẩm | 2063 | 233119000 | 167846000 | 14419000 | 25950000 | Đạt chỉ tiêu |
| WINC07-1004 | 2025-06 | Q2-2025 | TP.HCM | WinMart+ Khu dân cư | Thực phẩm Tươi sống | 2389 | 305792000 | 226286000 | 18531000 | 26740000 | Đạt chỉ tiêu |
| WINC07-1005 | 2025-12 | Q4-2025 | Cần Thơ | WinMart+ Khu dân cư | Đồ uống & Sữa | 1974 | 238854000 | 191083000 | 23770000 | 22833000 | Cần rà soát chi phí |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`winmart_store_format_financials.csv`:** **380 dòng × 16 cột** dữ liệu sạch cả năm 2025 (Q1–Q4/2025), gồm `280` bản ghi `Đạt chỉ tiêu`, `58` bản ghi `Dưới điểm hòa vốn`, `42` bản ghi `Cần rà soát chi phí`.
  - Tổng doanh thu thuần (`SUM Net_Revenue_VND`): **177.443.649.000 VNĐ**.
  - Tổng lợi nhuận gộp (`Net_Revenue_VND - COGS_VND`, tự tính): **42.529.942.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Chuẩn bị dữ liệu và tính cột chỉ số nền:** Mở tệp `winmart_store_format_financials.csv`, bảo toàn 380 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` để lập các cột công thức động nền tảng và đối soát khớp 100% Control Totals.
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Thiết kế hoàn chỉnh bảng báo cáo KPI tài chính điểm bán trên tab `03_KPI_Report` gồm 3 bảng tổng hợp (`Store_Format`, `Region × Category_Mix`, `Quarter × Store_Status`) dùng 100% công thức động khóa `$` và `IFERROR`.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Trình bày đánh giá toàn diện sức khỏe tài chính chuỗi WinMart / WinMart+ năm 2025 và đề xuất 03 khuyến nghị quản trị chi phí – điểm hòa vốn theo mức độ ưu tiên.
4. **Hoàn thiện khuyến nghị quản trị định lượng:** Kiểm tra lại toàn bộ khóa tham chiếu `$`, hàm bẫy lỗi `IFERROR` và nguyên lý Tổng tử số / Tổng mẫu số trên tab `03_KPI_Report`, sau đó chốt phương án tối ưu kèm mục tiêu KPI cho WinCommerce (WinMart / WinMart+).

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (hệ thống 3 bảng tổng hợp KPI liên hoàn bằng 100% công thức `SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS`, khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho WinCommerce (WinMart / WinMart+):** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu cả năm 2025 (Q1–Q4/2025), nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `winmart_store_format_financials.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `winmart_store_format_financials.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế hệ thống báo cáo KPI quản trị 3 chiều liên hoàn bằng 100% công thức động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế hoàn chỉnh tab `03_KPI_Report` gồm đủ 3 bảng tổng hợp liên hoàn theo đúng các lát cắt yêu cầu bằng 100% công thức động (`SUMIF/SUMIFS/COUNTIF/COUNTIFS/AVERAGEIFS`, khóa `$`, bọc `IFERROR`), tính mọi tỷ lệ KPI (chỉ gồm bộ chỉ số đã học như Biên LN, AOV, CVR, CPA, tỷ lệ hủy/hao hụt) đúng nguyên lý Tổng tử số / Tổng mẫu số, 0 lỗi công thức và 0 giá trị nhập tay.
  - *Giỏi (2.8 – < 3.15 điểm):* Hoàn thiện đủ 3 bảng tổng hợp khớp 100% Control Totals bằng công thức động nhưng bố cục trình bày hoặc định dạng đơn vị ở 1 bảng phụ chưa thật đồng nhất.
  - *Khá (2.25 – < 2.8 điểm):* Dựng được 2/3 bảng tổng hợp chuẩn công thức động, bảng còn lại còn thiếu chỉ số hoặc chưa bọc `IFERROR`/khóa `$` đầy đủ.
  - *Trung bình (1.75 – < 2.25 điểm):* Hệ thống bảng báo cáo rời rạc, còn trộn lẫn số liệu nhập tay tĩnh hoặc sai nguyên lý tính tỷ lệ ở 1 bảng.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện hệ thống 3 bảng KPI động hoặc gõ tay kết quả.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho WinCommerce (WinMart / WinMart+) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của WinCommerce (WinMart / WinMart+) giai đoạn cả năm 2025 (Q1–Q4/2025) trên toàn bộ các lát cắt (Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Cơ cấu ngành hàng (`Category_Mix`), Quý (`Quarter`) và Trạng thái tài chính (`Store_Status`)), xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của WinCommerce (WinMart / WinMart+) nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `winmart_store_format_financials.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

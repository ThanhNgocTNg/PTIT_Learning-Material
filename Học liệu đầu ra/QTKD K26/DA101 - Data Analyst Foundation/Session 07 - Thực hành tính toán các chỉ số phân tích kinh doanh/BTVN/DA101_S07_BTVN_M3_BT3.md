# Bài tập về nhà: Thực hành phân tích KPI tài chính cửa hàng theo mô hình WinMart và WinMart+ tại WinCommerce (WinMart / WinMart+)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S07_BTVN_M3_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thực hành tổng hợp đa chiều, tính toán bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro hiệu quả trên dữ liệu thực tế)
- **Session:** Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**WinCommerce (WinMart / WinMart+)** (hệ thống bán lẻ hiện đại vận hành song song mô hình siêu thị và cửa hàng tiện lợi) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `winmart_store_format_financials.csv` quy mô **380 dòng × 16 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Cơ cấu ngành hàng (`Category_Mix`), Quý (`Quarter`) và Trạng thái tài chính (`Store_Status`). Ban Tài chính WinCommerce rà soát `380` bản ghi kết quả kinh doanh cửa hàng năm 2025 (`177.443.649.000 VNĐ` doanh thu thuần, `42.529.942.000 VNĐ` lợi nhuận gộp) phân tách theo mô hình `WinMart` / `WinMart+` và cấu trúc chi phí mặt bằng (`Rent_Utility_VND`) – nhân sự (`Staff_Operating_VND`). Hiện có `58` bản ghi ở trạng thái `Dưới điểm hòa vốn` và `42` bản ghi `Cần rà soát chi phí` cần được lượng hóa nguyên nhân. Tại vòng phân tích chuyên sâu (M3), nhóm nghiệp vụ cần bóc tách cơ cấu dữ liệu theo nhiều chiều Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Cơ cấu ngành hàng (`Category_Mix`), Quý (`Quarter`) và Trạng thái tài chính (`Store_Status`) để giải thích rõ điểm chênh lệch và nguyên nhân tác động đến hiệu quả kinh doanh.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu Kinh doanh (Business Data Analyst)** tại **WinCommerce (WinMart / WinMart+)**, bạn được giao xử lý trọn bộ dữ liệu `winmart_store_format_financials.csv` (380 bản ghi) trong phạm vi kiến thức *Thực hành tính toán các chỉ số phân tích kinh doanh*. Ở mức độ **M3**, yêu cầu đặt ra là đối chiếu đa chiều không có gợi ý từng bước để chẩn đoán nguyên nhân sai lệch hoặc chênh lệch hiệu suất bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu `$`, đối chiếu KPI thực tế với ngưỡng mục tiêu và nhận diện phân khúc rủi ro (biên lợi nhuận âm, hao hụt cao, dưới điểm hòa vốn)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của WinCommerce (WinMart / WinMart+).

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Lập bảng đối chiếu 2 chiều `Region × Store_Format` bằng `SUMIFS`/`COUNTIFS` (đếm số bản ghi `Dưới điểm hòa vốn` và số bản ghi `Store_Net_Profit < 0`), phân tích nguyên nhân tài chính của 58 bản ghi dưới điểm hòa vốn.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Đối chiếu cột `Financial_Note` để phân biệt rõ cửa hàng lỗ do doanh thu thấp (thiếu lượt khách/hóa đơn nhỏ) với cửa hàng lỗ do chi phí mặt bằng hoặc nhân sự vượt ngưỡng.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 450 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng đối chiếu đa chiều và chỉ số tăng trưởng/rủi ro bằng hàm điều kiện động, khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 450 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Chẩn đoán nguyên nhân cho WinCommerce (WinMart / WinMart+):** Chỉ rõ nguyên nhân cốt lõi gây ra sự chênh lệch/sai lệch trong giai đoạn cả năm 2025 (Q1–Q4/2025) bằng chứng cứ số liệu từ `winmart_store_format_financials.csv`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `winmart_store_format_financials.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `winmart_store_format_financials.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật công thức đối chiếu đa chiều, tốc độ tăng trưởng/tỷ lệ rủi ro và khóa tham chiếu động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Triển khai chính xác 100% `SUMIFS` và `COUNTIFS` dựng bảng chéo `Region × Store_Format` (đếm đúng số bản ghi `Dưới điểm hòa vốn` và `Store_Net_Profit < 0`) kết hợp đối chiếu cấu trúc chi phí, khóa tham chiếu `$` chuẩn mực và bọc `IFERROR` cho mọi phép chia, đảm bảo số liệu đối chiếu khớp 100% Control Totals và không lỗi công thức.
  - *Giỏi (2.8 – < 3.15 điểm):* Đáp ứng đúng các bảng đối chiếu và chỉ số trọng tâm nhưng còn thiếu `IFERROR` ở 1 công thức tỷ lệ/tăng trưởng hoặc định dạng phần trăm chưa đồng nhất.
  - *Khá (2.25 – < 2.8 điểm):* Lập được bảng đối chiếu chính nhưng sai công thức tăng trưởng/tỷ lệ rủi ro ở 1 nhóm hoặc chưa lọc đúng trạng thái hợp lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Số liệu đối chiếu còn phải tính thủ công ngoài lề, công thức không cập nhật động khi kéo dòng/cột.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện bảng đối chiếu đa chiều hoặc công thức lỗi hàng loạt.
- **Tiêu chí 3 — Phân tích nguyên nhân chênh lệch đa chiều có bằng chứng dữ liệu cho WinCommerce (WinMart / WinMart+) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Phân tích sắc nét theo nhiều chiều dữ liệu thực có (Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Cơ cấu ngành hàng (`Category_Mix`), Quý (`Quarter`) và Trạng thái tài chính (`Store_Status`)), tách bạch rõ số liệu mô tả với chẩn đoán nguyên nhân cốt lõi của sự chênh lệch/sai lệch tại WinCommerce (WinMart / WinMart+) trong giai đoạn cả năm 2025 (Q1–Q4/2025), mọi lập luận đều có con số dẫn chứng trực tiếp từ `winmart_store_format_financials.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, chỉ ra được nguyên nhân chính có số liệu từ `winmart_store_format_financials.csv` nhưng chưa làm rõ hết mối tương tác giữa các chiều dữ liệu.
  - *Khá (1.95 – < 2.4 điểm):* Nêu đúng điểm chênh lệch nổi bật của WinCommerce (WinMart / WinMart+) nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Lập luận cảm tính, suy diễn nguyên nhân không có số liệu kiểm chứng từ `winmart_store_format_financials.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Phân tích mâu thuẫn với dữ liệu thực tế hoặc bỏ trống phần chẩn đoán nguyên nhân.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 450 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M3, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

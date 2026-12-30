# Bài tập về nhà: Thực hành phân tích KPI tài chính cửa hàng theo mô hình WinMart và WinMart+ tại WinCommerce (WinMart / WinMart+)

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S07_BTVN_M4_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thực hành tổng hợp đa chiều, tính toán bộ chỉ số kinh doanh và phát hiện phân khúc rủi ro hiệu quả trên dữ liệu thực tế)
- **Session:** Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**WinCommerce (WinMart / WinMart+)** (hệ thống bán lẻ hiện đại vận hành song song mô hình siêu thị và cửa hàng tiện lợi) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `winmart_store_format_financials.csv` quy mô **380 dòng × 16 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Cơ cấu ngành hàng (`Category_Mix`), Quý (`Quarter`) và Trạng thái tài chính (`Store_Status`). Ban Tài chính WinCommerce rà soát `380` bản ghi kết quả kinh doanh cửa hàng năm 2025 (`177.443.649.000 VNĐ` doanh thu thuần, `42.529.942.000 VNĐ` lợi nhuận gộp) phân tách theo mô hình `WinMart` / `WinMart+` và cấu trúc chi phí mặt bằng (`Rent_Utility_VND`) – nhân sự (`Staff_Operating_VND`). Hiện có `58` bản ghi ở trạng thái `Dưới điểm hòa vốn` và `42` bản ghi `Cần rà soát chi phí` cần được lượng hóa nguyên nhân. Nhằm phục vụ cuộc họp điều hành định kỳ (M4), trưởng bộ phận cần một bảng phân tích có chọn lọc, ưu tiên rõ các phân khúc rủi ro cao cùng nhận định ngắn gọn dựa trên bằng chứng số liệu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Cao cấp (Senior Data Analyst)** tại **WinCommerce (WinMart / WinMart+)**, bạn được giao xử lý trọn bộ dữ liệu `winmart_store_format_financials.csv` (380 bản ghi) trong phạm vi kiến thức *Thực hành tính toán các chỉ số phân tích kinh doanh*. Ở mức độ **M4**, yêu cầu đặt ra là xử lý tình huống dữ liệu có xung đột/bất thường và đề xuất phương án cải thiện khả thi dưới ràng buộc nguồn lực bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu `$`, đối chiếu KPI thực tế với ngưỡng mục tiêu và nhận diện phân khúc rủi ro (biên lợi nhuận âm, hao hụt cao, dưới điểm hòa vốn)), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của WinCommerce (WinMart / WinMart+).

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Theo dõi xu hướng Biên LN gộp và Biên LN ròng theo 4 Quý (`Quarter`) dùng `SUMIF` và công thức tăng trưởng QoQ bọc `IFERROR`, nhận diện quý có áp lực chi phí vận hành lớn nhất.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Đề xuất 02 giải pháp tối ưu hiệu quả điểm bán (điều chỉnh cơ cấu hàng bán `Category_Mix`, tối ưu chi phí mặt bằng hoặc ca nhân sự) cho nhóm `Dưới điểm hòa vốn`.
4. **Hoàn thiện khuyến nghị quản trị định lượng:** Kiểm tra lại toàn bộ khóa tham chiếu `$`, hàm bẫy lỗi `IFERROR` và nguyên lý Tổng tử số / Tổng mẫu số trên tab `03_KPI_Report`, sau đó chốt phương án tối ưu kèm mục tiêu KPI cho WinCommerce (WinMart / WinMart+).

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` (kèm `AVERAGEIFS`/QoQ nếu yêu cầu), khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 giải pháp cải thiện cho WinCommerce (WinMart / WinMart+):** Nêu rõ 02 phương án khả thi gắn trực tiếp với điểm nghẽn phát hiện từ dữ liệu cả năm 2025 (Q1–Q4/2025), chỉ rõ đối tượng áp dụng và tiêu chí đo lường.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `winmart_store_format_financials.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `winmart_store_format_financials.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` và kiểm soát ngưỡng KPI động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Vận dụng chính xác 100% `SUMIF` kết hợp công thức tăng trưởng QoQ (%) bọc `IFERROR` qua 4 Quý (`Quarter`) để nhận diện quý chịu áp lực chi phí mặt bằng/nhân sự lớn nhất; mọi công thức khóa `$` và bọc `IFERROR` chạy sạch không lỗi, khoanh vùng chính xác từng phân khúc vượt ngưỡng rủi ro hoặc suy giảm hiệu quả.
  - *Giỏi (2.8 – < 3.15 điểm):* Khoanh vùng đúng các phân khúc rủi ro chính bằng công thức động nhưng còn thiếu 1 chỉ số phụ trợ hoặc chưa tối ưu khóa `$`.
  - *Khá (2.25 – < 2.8 điểm):* Đếm/tổng hợp được nhóm rủi ro cơ bản nhưng còn sai điều kiện lọc ở 1 phân khúc hoặc chưa tính đúng tỷ lệ theo tổng tử số / tổng mẫu số.
  - *Trung bình (1.75 – < 2.25 điểm):* Khoanh vùng phân khúc rủi ro chủ yếu bằng cách nhìn bảng thủ công thay vì chứng minh bằng công thức `SUMIFS`/`COUNTIFS`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không khoanh vùng được phân khúc rủi ro bằng công thức động hoặc kết quả sai lệch số liệu gốc.
- **Tiêu chí 3 — Khoanh vùng điểm nghẽn rủi ro và đề xuất 02 giải pháp cải thiện khả thi cho WinCommerce (WinMart / WinMart+) (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Khoanh vùng chính xác các phân khúc/nhóm rủi ro trọng điểm từ `winmart_store_format_financials.csv` và đề xuất **02 giải pháp cải thiện khả thi** gắn trực tiếp với bằng chứng dữ liệu, tôn trọng ràng buộc nguồn lực và kèm tiêu chí đo lường rõ ràng.
  - *Giỏi (2.4 – < 2.7 điểm):* Xác định đúng nhóm rủi ro và đề xuất đủ 02 giải pháp hợp lý cho WinCommerce (WinMart / WinMart+) nhưng tiêu chí đo lường hiệu quả hoặc ràng buộc triển khai còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Khoanh vùng được vấn đề nhưng giải pháp còn chung chung, mới gắn được 01 giải pháp sát trực tiếp với con số phân tích.
  - *Trung bình (1.5 – < 1.95 điểm):* Đề xuất giải pháp mang tính lý thuyết, chưa liên kết chặt với nhóm rủi ro vừa phát hiện từ `winmart_store_format_financials.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Không khoanh vùng được điểm nghẽn hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M4, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

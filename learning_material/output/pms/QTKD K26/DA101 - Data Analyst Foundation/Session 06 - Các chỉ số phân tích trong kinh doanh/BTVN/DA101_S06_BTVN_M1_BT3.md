# Bài tập về nhà: Thực hành phân tích hiệu quả chiến dịch Digital Marketing và lợi nhuận ngành hàng tại CellphoneS

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S06_BTVN_M1_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)
- **Session:** Session 06 - Các chỉ số phân tích trong kinh doanh
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**CellphoneS** (hệ thống bán lẻ thiết bị di động triển khai quảng cáo số đa nền tảng) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `cellphones_digital_campaign_metrics.csv` quy mô **380 dòng × 16 cột**, phản ánh hoạt động thực tế theo các chiều Nền tảng quảng cáo (`Ad_Platform`), Khu vực (`Region`), Ngành hàng (`Product_Category`) và Quý (`Quarter`). Phòng Performance Marketing CellphoneS quản lý `380` chiến dịch Digital trong năm 2025 (`326` dòng Hoàn thành đạt `163.798.700.000 VNĐ` doanh thu thuần và `27.544.530.000 VNĐ` lợi nhuận gộp) trên nhiều nền tảng (`Ad_Platform`). Ban lãnh đạo cần bóc tách rõ nền tảng nào tạo ra đơn hàng và lợi nhuận thực thay vì chỉ nhìn vào chỉ số hiển thị (`Impressions`, `Clicks`). Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng (M1), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.

## 3. Tình huống
Đóng vai **Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)** tại **CellphoneS**, bạn được giao xử lý trọn bộ dữ liệu `cellphones_digital_campaign_metrics.csv` (380 bản ghi) trong phạm vi kiến thức *Các chỉ số phân tích trong kinh doanh*. Ở mức độ **M1**, yêu cầu đặt ra là thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của CellphoneS.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 06):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1myevUnELPqb0ggjNKXedxns2lFt2oZEt)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`cellphones_digital_campaign_metrics.csv`** *(380 dòng × 16 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1oaH0OD1RRXpdOcAyBNsECc58Xy2EEoT26y4rpyBW5Zw/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1U807JHULfprK6N61k3hEk22fd-CMjy0t/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19gIc0ZZQm4g9dDwp1dtxhURnCteRIlhK/view)

#### Bảng trích xuất mẫu `cellphones_digital_campaign_metrics.csv` (5/380 dòng đầu — hiển thị 11/16 cột tiêu biểu):
<div class="overflow-x-auto">

| Campaign_ID | Campaign_Date | Region | Ad_Platform | Product_Category | Impressions | Clicks | Orders_Completed | Ad_Spend_VND | Net_Revenue_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CELL06-1001 | 2025-01-24 | Cần Thơ | YouTube Review Seeding | Âm thanh & Phụ kiện | 119108 | 3823 | 56 | 7540000 | 165200000 | Hoàn thành |
| CELL06-1002 | 2025-08-06 | Hải Phòng | TikTok Shop Live | Laptop | 111362 | 2036 | 34 | 39240000 | 677280000 | Hoàn thành |
| CELL06-1003 | 2025-03-10 | Cần Thơ | Meta Conversion Ads | Smartphone | 83413 | 2154 | 47 | 50480000 | 801350000 | Hoàn thành |
| CELL06-1004 | 2025-02-21 | Đà Nẵng | Google Search Ads | Smartphone | 56712 | 1331 | 14 | 9700000 | 241640000 | Hoàn thành |
| CELL06-1005 | 2025-02-06 | Hải Phòng | Meta Conversion Ads | Laptop | 27262 | 998 | 28 | 31950000 | 610400000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`cellphones_digital_campaign_metrics.csv`:** **380 dòng × 16 cột** dữ liệu sạch cả năm 2025 (Q1–Q4/2025, `0` trùng lặp), trong đó có **326 chiến dịch `Hoàn thành`**, `37` `Đã hủy`, `17` `Hoàn trả`.
  - Tổng doanh thu thuần (`Order_Status = Hoàn thành`): **163.798.700.000 VNĐ**.
  - Tổng lợi nhuận gộp (`Net_Revenue_VND - COGS_VND`, `Order_Status = Hoàn thành`): **27.544.530.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Chuẩn bị dữ liệu và tính cột chỉ số nền:** Mở tệp `cellphones_digital_campaign_metrics.csv`, bảo toàn 380 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` để lập các cột công thức động nền tảng và đối soát khớp 100% Control Totals.
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Tạo cột `Gross_Profit = Net_Revenue_VND - COGS_VND` trên tab `02_Working`, dùng `COUNTIF`/`SUMIF` đối soát khớp `326` chiến dịch Hoàn thành / Doanh thu `163.798.700.000 VNĐ` / LN gộp `27.544.530.000 VNĐ`.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Lập bảng tổng hợp theo Nền tảng quảng cáo (`Ad_Platform`) cho các dòng Hoàn thành bằng `SUMIFS` bọc `IFERROR`, tính CTR (`Clicks / Impressions`), CVR (`Orders_Completed / Traffic_Visits`) và CPA (`Ad_Spend / Orders_Completed`).

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **200 – 300 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng tổng hợp 1 chiều cơ bản dùng hàm điều kiện theo đúng đề bài M1, khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (200 – 300 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Diễn giải kết quả cơ bản cho CellphoneS:** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn cả năm 2025 (Q1–Q4/2025) đúng yêu cầu Mục 5.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `cellphones_digital_campaign_metrics.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `cellphones_digital_campaign_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật cột công thức nền và bảng tổng hợp KPI 1 chiều cơ bản đúng nguyên lý Tổng tử số / Tổng mẫu số (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Vận dụng chính xác 100% `COUNTIF/SUMIF` đối soát tổng và `SUMIFS`, khóa `$`, bọc `IFERROR` để tính CTR, CVR và CPA theo Nền tảng quảng cáo (`Ad_Platform`) trên chiến dịch Hoàn thành; mọi tỷ lệ KPI đều tính đúng nguyên lý Tổng tử số / Tổng mẫu số, không phát sinh lỗi `#DIV/0!`, `#VALUE!`, `#REF!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Tính đúng kết quả KPI tổng khớp Control Totals nhưng còn thiếu khóa `$` hoặc quên bọc `IFERROR` ở 1–2 ô công thức phụ.
  - *Khá (2.25 – < 2.8 điểm):* Lập được bảng tổng hợp chính bằng công thức nhưng có sai sót ở 1 điều kiện lọc hoặc tính trung bình cộng các tỷ lệ thay vì chia tổng tử số cho tổng mẫu số.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức nửa nhập tay số liệu tĩnh, hoặc để sót lỗi công thức trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Gõ tay toàn bộ kết quả KPI mà không có công thức Google Sheets chứng minh.
- **Tiêu chí 3 — Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho CellphoneS (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Trình bày chính xác các con số đối soát khớp Control Totals của `cellphones_digital_campaign_metrics.csv` trong giai đoạn cả năm 2025 (Q1–Q4/2025), diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.
  - *Giỏi (2.4 – < 2.7 điểm):* Đối soát đúng số liệu tổng của CellphoneS và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.
  - *Khá (1.95 – < 2.4 điểm):* Nêu lại được số liệu tổng từ `cellphones_digital_campaign_metrics.csv` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.
  - *Trung bình (1.5 – < 1.95 điểm):* Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `cellphones_digital_campaign_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `cellphones_digital_campaign_metrics.csv` hoặc bỏ trống phần diễn giải kết quả.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 200 – 300 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M1, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

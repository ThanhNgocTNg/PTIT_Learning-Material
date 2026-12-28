# Bài tập về nhà: Thực hành phân tích hiệu quả chiến dịch Digital Marketing và lợi nhuận ngành hàng tại CellphoneS

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S06_BTVN_M3_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)
- **Session:** Session 06 - Các chỉ số phân tích trong kinh doanh
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**CellphoneS** (hệ thống bán lẻ thiết bị di động triển khai quảng cáo số đa nền tảng) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `cellphones_digital_campaign_metrics.csv` quy mô **380 dòng × 16 cột**, phản ánh hoạt động thực tế theo các chiều Nền tảng quảng cáo (`Ad_Platform`), Khu vực (`Region`), Ngành hàng (`Product_Category`) và Quý (`Quarter`). Phòng Performance Marketing CellphoneS quản lý `380` chiến dịch Digital trong năm 2025 (`326` dòng Hoàn thành đạt `163.798.700.000 VNĐ` doanh thu thuần và `27.544.530.000 VNĐ` lợi nhuận gộp) trên nhiều nền tảng (`Ad_Platform`). Ban lãnh đạo cần bóc tách rõ nền tảng nào tạo ra đơn hàng và lợi nhuận thực thay vì chỉ nhìn vào chỉ số hiển thị (`Impressions`, `Clicks`). Tại vòng phân tích chuyên sâu (M3), nhóm nghiệp vụ cần bóc tách cơ cấu dữ liệu theo nhiều chiều Nền tảng quảng cáo (`Ad_Platform`), Khu vực (`Region`), Ngành hàng (`Product_Category`) và Quý (`Quarter`) để giải thích rõ điểm chênh lệch và nguyên nhân tác động đến hiệu quả kinh doanh.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu Kinh doanh (Business Data Analyst)** tại **CellphoneS**, bạn được giao xử lý trọn bộ dữ liệu `cellphones_digital_campaign_metrics.csv` (380 bản ghi) trong phạm vi kiến thức *Các chỉ số phân tích trong kinh doanh*. Ở mức độ **M3**, yêu cầu đặt ra là đối chiếu đa chiều không có gợi ý từng bước để chẩn đoán nguyên nhân sai lệch hoặc chênh lệch hiệu suất bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của CellphoneS.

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Lập bảng đối chiếu 2 chiều `Ad_Platform × Product_Category` bằng `SUMIFS`, so sánh CVR và CPA giữa các nhóm sản phẩm điện tử có đơn giá khác nhau (`Avg_Unit_Price_VND`).
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Phân tích nguyên nhân chênh lệch giữa CTR cao và CVR/CPA thực tế, chỉ ra tổ hợp nền tảng – ngành hàng đang có chi phí quảng cáo kém hiệu quả.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 450 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng đối chiếu đa chiều và chỉ số tăng trưởng/rủi ro bằng hàm điều kiện động, khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 450 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Chẩn đoán nguyên nhân cho CellphoneS:** Chỉ rõ nguyên nhân cốt lõi gây ra sự chênh lệch/sai lệch trong giai đoạn cả năm 2025 (Q1–Q4/2025) bằng chứng cứ số liệu từ `cellphones_digital_campaign_metrics.csv`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `cellphones_digital_campaign_metrics.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `cellphones_digital_campaign_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật công thức đối chiếu đa chiều, tốc độ tăng trưởng/tỷ lệ rủi ro và khóa tham chiếu động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Triển khai chính xác 100% `SUMIFS` cho ma trận 2 chiều `Ad_Platform × Product_Category` đối chiếu CTR, CVR và CPA giữa các nhóm sản phẩm có đơn giá khác nhau, khóa tham chiếu `$` chuẩn mực và bọc `IFERROR` cho mọi phép chia, đảm bảo số liệu đối chiếu khớp 100% Control Totals và không lỗi công thức.
  - *Giỏi (2.8 – < 3.15 điểm):* Đáp ứng đúng các bảng đối chiếu và chỉ số trọng tâm nhưng còn thiếu `IFERROR` ở 1 công thức tỷ lệ/tăng trưởng hoặc định dạng phần trăm chưa đồng nhất.
  - *Khá (2.25 – < 2.8 điểm):* Lập được bảng đối chiếu chính nhưng sai công thức tăng trưởng/tỷ lệ rủi ro ở 1 nhóm hoặc chưa lọc đúng trạng thái hợp lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Số liệu đối chiếu còn phải tính thủ công ngoài lề, công thức không cập nhật động khi kéo dòng/cột.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện bảng đối chiếu đa chiều hoặc công thức lỗi hàng loạt.
- **Tiêu chí 3 — Phân tích nguyên nhân chênh lệch đa chiều có bằng chứng dữ liệu cho CellphoneS (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Phân tích sắc nét theo nhiều chiều dữ liệu thực có (Nền tảng quảng cáo (`Ad_Platform`), Khu vực (`Region`), Ngành hàng (`Product_Category`) và Quý (`Quarter`)), tách bạch rõ số liệu mô tả với chẩn đoán nguyên nhân cốt lõi của sự chênh lệch/sai lệch tại CellphoneS trong giai đoạn cả năm 2025 (Q1–Q4/2025), mọi lập luận đều có con số dẫn chứng trực tiếp từ `cellphones_digital_campaign_metrics.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, chỉ ra được nguyên nhân chính có số liệu từ `cellphones_digital_campaign_metrics.csv` nhưng chưa làm rõ hết mối tương tác giữa các chiều dữ liệu.
  - *Khá (1.95 – < 2.4 điểm):* Nêu đúng điểm chênh lệch nổi bật của CellphoneS nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Lập luận cảm tính, suy diễn nguyên nhân không có số liệu kiểm chứng từ `cellphones_digital_campaign_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Phân tích mâu thuẫn với dữ liệu thực tế hoặc bỏ trống phần chẩn đoán nguyên nhân.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 450 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M3, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

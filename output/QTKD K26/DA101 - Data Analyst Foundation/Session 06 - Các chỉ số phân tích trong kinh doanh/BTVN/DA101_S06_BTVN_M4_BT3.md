# Bài tập về nhà: Thực hành phân tích hiệu quả chiến dịch Digital Marketing và lợi nhuận ngành hàng tại CellphoneS

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S06_BTVN_M4_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)
- **Session:** Session 06 - Các chỉ số phân tích trong kinh doanh
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**CellphoneS** (hệ thống bán lẻ thiết bị di động triển khai quảng cáo số đa nền tảng) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `cellphones_digital_campaign_metrics.csv` quy mô **380 dòng × 16 cột**, phản ánh hoạt động thực tế theo các chiều Nền tảng quảng cáo (`Ad_Platform`), Khu vực (`Region`), Ngành hàng (`Product_Category`) và Quý (`Quarter`). Phòng Performance Marketing CellphoneS quản lý `380` chiến dịch Digital trong năm 2025 (`326` dòng Hoàn thành đạt `163.798.700.000 VNĐ` doanh thu thuần và `27.544.530.000 VNĐ` lợi nhuận gộp) trên nhiều nền tảng (`Ad_Platform`). Ban lãnh đạo cần bóc tách rõ nền tảng nào tạo ra đơn hàng và lợi nhuận thực thay vì chỉ nhìn vào chỉ số hiển thị (`Impressions`, `Clicks`). Nhằm phục vụ cuộc họp điều hành định kỳ (M4), trưởng bộ phận cần một bảng phân tích có chọn lọc, ưu tiên rõ các phân khúc rủi ro cao cùng nhận định ngắn gọn dựa trên bằng chứng số liệu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Cao cấp (Senior Data Analyst)** tại **CellphoneS**, bạn được giao xử lý trọn bộ dữ liệu `cellphones_digital_campaign_metrics.csv` (380 bản ghi) trong phạm vi kiến thức *Các chỉ số phân tích trong kinh doanh*. Ở mức độ **M4**, yêu cầu đặt ra là xử lý tình huống dữ liệu có xung đột/bất thường và đề xuất phương án cải thiện khả thi dưới ràng buộc nguồn lực bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của CellphoneS.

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
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Dùng `COUNTIFS` và `SUMIFS` kiểm tra nhóm chiến dịch bị `Đã hủy` (`37`) hoặc `Hoàn trả` (`17`) và phân tích diễn biến CVR, CPA và Biên LN gộp theo 4 Quý (`Quarter`).
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** Đề xuất 02 phương án tái phân bổ ngân sách `Ad_Spend_VND` giữa các nền tảng quảng cáo với ràng buộc giữ nguyên tổng ngân sách năm.
4. **Hoàn thiện khuyến nghị quản trị định lượng:** Kiểm tra lại toàn bộ khóa tham chiếu `$`, hàm bẫy lỗi `IFERROR` và nguyên lý Tổng tử số / Tổng mẫu số trên tab `03_KPI_Report`, sau đó chốt phương án tối ưu kèm mục tiêu KPI cho CellphoneS.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (380 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` (kèm `AVERAGEIFS`/QoQ nếu yêu cầu), khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 giải pháp cải thiện cho CellphoneS:** Nêu rõ 02 phương án khả thi gắn trực tiếp với điểm nghẽn phát hiện từ dữ liệu cả năm 2025 (Q1–Q4/2025), chỉ rõ đối tượng áp dụng và tiêu chí đo lường.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `cellphones_digital_campaign_metrics.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `cellphones_digital_campaign_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật khoanh vùng phân khúc rủi ro bằng `SUMIFS`/`COUNTIFS` và kiểm soát ngưỡng KPI động (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Vận dụng chính xác 100% `COUNTIFS` và `SUMIFS` kiểm tra nhóm chiến dịch `Đã hủy`/`Hoàn trả` và theo dõi diễn biến CVR, CPA, Biên LN gộp theo 4 Quý (`Quarter`); mọi công thức khóa `$` và bọc `IFERROR` chạy sạch không lỗi, khoanh vùng chính xác từng phân khúc vượt ngưỡng rủi ro hoặc suy giảm hiệu quả.
  - *Giỏi (2.8 – < 3.15 điểm):* Khoanh vùng đúng các phân khúc rủi ro chính bằng công thức động nhưng còn thiếu 1 chỉ số phụ trợ hoặc chưa tối ưu khóa `$`.
  - *Khá (2.25 – < 2.8 điểm):* Đếm/tổng hợp được nhóm rủi ro cơ bản nhưng còn sai điều kiện lọc ở 1 phân khúc hoặc chưa tính đúng tỷ lệ theo tổng tử số / tổng mẫu số.
  - *Trung bình (1.75 – < 2.25 điểm):* Khoanh vùng phân khúc rủi ro chủ yếu bằng cách nhìn bảng thủ công thay vì chứng minh bằng công thức `SUMIFS`/`COUNTIFS`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không khoanh vùng được phân khúc rủi ro bằng công thức động hoặc kết quả sai lệch số liệu gốc.
- **Tiêu chí 3 — Khoanh vùng điểm nghẽn rủi ro và đề xuất 02 giải pháp cải thiện khả thi cho CellphoneS (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Khoanh vùng chính xác các phân khúc/nhóm rủi ro trọng điểm từ `cellphones_digital_campaign_metrics.csv` và đề xuất **02 giải pháp cải thiện khả thi** gắn trực tiếp với bằng chứng dữ liệu, tôn trọng ràng buộc nguồn lực và kèm tiêu chí đo lường rõ ràng.
  - *Giỏi (2.4 – < 2.7 điểm):* Xác định đúng nhóm rủi ro và đề xuất đủ 02 giải pháp hợp lý cho CellphoneS nhưng tiêu chí đo lường hiệu quả hoặc ràng buộc triển khai còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Khoanh vùng được vấn đề nhưng giải pháp còn chung chung, mới gắn được 01 giải pháp sát trực tiếp với con số phân tích.
  - *Trung bình (1.5 – < 1.95 điểm):* Đề xuất giải pháp mang tính lý thuyết, chưa liên kết chặt với nhóm rủi ro vừa phát hiện từ `cellphones_digital_campaign_metrics.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Không khoanh vùng được điểm nghẽn hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M4, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

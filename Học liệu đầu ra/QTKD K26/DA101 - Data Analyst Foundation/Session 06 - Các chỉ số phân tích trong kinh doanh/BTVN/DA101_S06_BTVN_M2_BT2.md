# Bài tập về nhà: Thực hành tính toán và đối chiếu KPI bán lẻ thiết bị điện tử theo khu vực và kênh tại FPT Shop

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S06_BTVN_M2_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Thiết lập và tính toán chuẩn xác hệ thống Metrics/KPIs Bán hàng, Tài chính và Marketing bằng hàm tổng hợp có điều kiện trên Google Sheets)
- **Session:** Session 06 - Các chỉ số phân tích trong kinh doanh
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**FPT Shop** (hệ thống bán lẻ sản phẩm công nghệ và thiết bị điện tử chính hãng) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `fptshop_regional_channel_kpis.csv` quy mô **400 dòng × 18 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Ngành hàng điện tử (`Product_Category`) và Quý (`Quarter`). Ban Kinh doanh FPT Shop cần đánh giá hiệu quả bán lẻ thiết bị điện tử năm 2025 (`400` giao dịch sạch, trong đó `327` đơn Hoàn thành đạt `7.328.300.000 VNĐ` doanh thu thuần và `870.850.000 VNĐ` lợi nhuận gộp). Hiện các nhóm kinh doanh đang đánh giá hiệu quả kênh chỉ qua doanh thu mà chưa tính đồng thời Biên LN gộp, tỷ lệ chuyển đổi (CVR) và chi phí trên mỗi đơn hàng (CPA). Ở giai đoạn rà soát nâng cao (M2), quản lý trực tiếp yêu cầu đối chiếu chéo nhiều điều kiện đồng thời trên tệp `fptshop_regional_channel_kpis.csv` nhằm phát hiện sớm sai lệch và khoanh vùng nhóm bất thường.

## 3. Tình huống
Đóng vai **Chuyên viên Hỗ trợ Dữ liệu Vận hành (Junior Operations Analyst)** tại **FPT Shop**, bạn được giao xử lý trọn bộ dữ liệu `fptshop_regional_channel_kpis.csv` (400 bản ghi) trong phạm vi kiến thức *Các chỉ số phân tích trong kinh doanh*. Ở mức độ **M2**, yêu cầu đặt ra là mở rộng thêm chiều đối chiếu và tự kiểm tra tính nhất quán giữa các nhóm dữ liệu bằng đúng nhóm công cụ của buổi học (các hàm `SUMIF`, `SUMIFS`, `COUNTIF`, `COUNTIFS`, `AVERAGEIFS`, bẫy lỗi `IFERROR`, khóa tham chiếu tuyệt đối `$`, tính bộ chỉ số Bán hàng (Doanh thu, Đơn hàng, AOV, MoM/QoQ Growth), Tài chính (Lợi nhuận gộp/ròng, Biên LN gộp/ròng) và Marketing (CVR, CPA) theo đúng nguyên lý Tổng tử số / Tổng mẫu số), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của FPT Shop.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 06):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1myevUnELPqb0ggjNKXedxns2lFt2oZEt)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`fptshop_regional_channel_kpis.csv`** *(400 dòng × 18 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1yCYH2XRvzjHx04Y9SWNZm8KkCwnTKpY9jKYu2FN-QGk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1eGaC7u-BA9k1qR7rePCM6_VxnVDiP8Df/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19gIc0ZZQm4g9dDwp1dtxhURnCteRIlhK/view)

#### Bảng trích xuất mẫu `fptshop_regional_channel_kpis.csv` (5/400 dòng đầu — hiển thị 11/18 cột tiêu biểu):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Region | Sales_Channel | Product_Category | Traffic_Visits | Quantity | Net_Revenue_VND | COGS_VND | Marketing_Spend_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FPTS06-1001 | 2025-06-15 | Cần Thơ | Hotline Doanh nghiệp | Laptop | 156 | 1 | 16440000 | 15040000 | 610000 | Hoàn thành |
| FPTS06-1002 | 2025-09-01 | TP.HCM | Sàn TMĐT Mall | Laptop | 403 | 1 | 15990000 | 13590000 | 620000 | Hoàn thành |
| FPTS06-1003 | 2025-02-13 | TP.HCM | Cửa hàng FPT Shop | Phụ kiện công nghệ | 372 | 2 | 6980000 | 4470000 | 280000 | Hoàn thành |
| FPTS06-1004 | 2025-07-12 | Đà Nẵng | Sàn TMĐT Mall | Phụ kiện công nghệ | 195 | 3 | 10260000 | 6700000 | 420000 | Hoàn thành |
| FPTS06-1005 | 2025-01-18 | TP.HCM | Cửa hàng FPT Shop | Smartphone | 326 | 3 | 44970000 | 37770000 | 1430000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`fptshop_regional_channel_kpis.csv`:** **400 dòng × 18 cột** dữ liệu sạch cả năm 2025 (Q1–Q4/2025, `0` trùng lặp), trong đó có **327 đơn hàng `Hoàn thành`**, `49` `Đã hủy`, `24` `Hoàn trả`.
  - Tổng doanh thu thuần (`Order_Status = Hoàn thành`): **7.328.300.000 VNĐ**.
  - Tổng lợi nhuận gộp (`Net_Revenue_VND - COGS_VND`, `Order_Status = Hoàn thành`): **870.850.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Chuẩn bị dữ liệu và tính cột chỉ số nền:** Mở tệp `fptshop_regional_channel_kpis.csv`, bảo toàn 400 dòng gốc tại tab `01_Raw_Data`, nhân bản sang `02_Working` để lập các cột công thức động nền tảng và đối soát khớp 100% Control Totals.
2. **Tổng hợp đa chiều và tính bộ KPI bằng hàm điều kiện:** Mở rộng bảng tổng hợp theo Ngành hàng (`Product_Category`) và Khu vực (`Region`) dùng `SUMIFS`, tính thêm CVR (`Orders / Traffic_Visits`) và CPA (`Marketing_Spend / Orders`) theo nguyên lý Tổng tử số / Tổng mẫu số.
3. **Diễn giải kết quả KPI và chẩn đoán trọng điểm:** So sánh hiệu quả giữa các ngành hàng điện tử và chỉ ra 02 ngành hàng có Biên LN gộp hoặc hiệu quả chuyển đổi (CVR/CPA) nổi bật nhất.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **250 – 400 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có đủ 3 tab `01_Raw_Data` (400 dòng gốc), `02_Working` (các cột công thức nền) và `03_KPI_Report` (bảng tổng hợp 2 chiều dùng hàm điều kiện đa tiêu chí (`SUMIFS` kèm `AVERAGEIFS`/`COUNTIFS` theo yêu cầu M2), khóa `$`, bọc `IFERROR`, tuyệt đối không nhập tay kết quả tĩnh).
  2. **Báo cáo kết quả theo từng nhiệm vụ (250 – 400 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **02 nhận định định lượng cho FPT Shop:** Trình bày rõ 02 phát hiện rút ra từ kết quả so sánh 2 chiều kèm con số dẫn chứng cụ thể.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `fptshop_regional_channel_kpis.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `fptshop_regional_channel_kpis.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Kỹ thuật mở rộng bảng KPI 2 chiều bằng hàm điều kiện đa tiêu chí đúng nguyên lý Tổng tử số / Tổng mẫu số (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết lập chính xác 100% bảng tổng hợp 2 chiều bằng `SUMIFS`, khóa `$`, bọc `IFERROR` theo `Product_Category` và `Region` tính đủ Doanh thu thuần, Biên LN gộp, CVR và CPA; mọi tỷ lệ phần trăm và chỉ số bình quân tính đúng nguyên lý Tổng tử số / Tổng mẫu số, sạch lỗi công thức.
  - *Giỏi (2.8 – < 3.15 điểm):* Kết quả bảng 2 chiều khớp Control Totals nhưng còn thiếu tối ưu khóa `$` ở 1 vùng kéo công thức hoặc thiếu `IFERROR` ở 1 phép chia phụ.
  - *Khá (2.25 – < 2.8 điểm):* Dựng được bảng 2 chiều bằng công thức nhưng còn sai 1 điều kiện trong `SUMIFS`/`COUNTIFS` hoặc tính sai mẫu số của 1 chỉ số tỷ lệ.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ dựng được bảng 1 chiều rời rạc, chưa kết hợp đúng hàm đa điều kiện hoặc còn gõ tay kết quả ở vài ô.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không sử dụng hàm điều kiện đa tiêu chí hoặc bảng KPI sai lệch nghiêm trọng.
- **Tiêu chí 3 — So sánh đối chiếu 2 chiều và rút ra 02 nhận định định lượng cho FPT Shop (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* So sánh chính xác theo 2 chiều dữ liệu thực có (Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Ngành hàng điện tử (`Product_Category`) và Quý (`Quarter`)) và rút ra đúng **02 nhận định định lượng** sắc nét, có đầy đủ con số dẫn chứng từ `fptshop_regional_channel_kpis.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* So sánh đúng xu hướng giữa các nhóm của FPT Shop và nêu đủ 02 nhận định nhưng 01 nhận định còn thiếu con số đối chiếu cụ thể.
  - *Khá (1.95 – < 2.4 điểm):* Chỉ mới nêu được 01 nhận định định lượng rõ ràng hoặc so sánh chưa bao quát hết 2 chiều dữ liệu yêu cầu.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận xét còn dàn trải, thiếu số liệu định lượng cụ thể làm bằng chứng so sánh.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* So sánh sai lệch với số liệu thực tế trong `fptshop_regional_channel_kpis.csv` hoặc không rút ra được nhận định nào.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 250 – 400 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M2, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

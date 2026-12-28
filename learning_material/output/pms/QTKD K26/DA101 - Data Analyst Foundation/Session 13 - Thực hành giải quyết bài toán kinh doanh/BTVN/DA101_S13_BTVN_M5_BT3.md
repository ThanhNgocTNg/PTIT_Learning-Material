# Bài tập về nhà: Thiết kế quy trình giải quyết bài toán kinh doanh tại Di Động Việt

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S13_BTVN_M5_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1 - CLO5 (Vận dụng trọn vẹn quy trình phân tích dữ liệu 4 bước từ làm sạch, tổng hợp, trực quan hóa đến đề xuất giải pháp kinh doanh)
- **Session:** Session 13 - Thực hành giải quyết bài toán kinh doanh
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Di Động Việt** (hệ thống bán lẻ điện thoại thông minh, laptop văn phòng và phụ kiện bảo hành VIP tại Việt Nam) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)** nhằm xử lý bài toán hiệu suất sinh lời (ROI) theo khu vực mặt bằng cửa hàng và kênh bán thiết bị công nghệ chưa đồng đều, đặc biệt tỷ lệ hoàn trả cao trên một số phân khúc máy năm 2025. Hệ thống quản trị trích xuất tệp dữ liệu `didongviet_store_location_roi.csv` quy mô **380 dòng × 17 cột** phản ánh chi tiết dữ liệu theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Dòng sản phẩm công nghệ (`Product_Combo`: `DDV-Smartphone-Flagship`, `DDV-Smartphone-MidRange`, `DDV-Laptop-VanPhong`, `DDV-PhuKien-BaoHanhVIP`). Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để thiết kế khung báo cáo tái sử dụng, ma trận ưu tiên hành động và quy chuẩn kiểm soát chất lượng dữ liệu định kỳ.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Dữ liệu Vận hành (Lead Business Analyst)** tại **Di Động Việt**, bạn được giao chủ trì xử lý bộ dữ liệu `didongviet_store_location_roi.csv` (380 bản ghi) trong phạm vi *Thực hành giải quyết bài toán kinh doanh*. Vấn đề thực tế cần tháo gỡ là hiệu suất sinh lời (ROI) theo khu vực mặt bằng cửa hàng và kênh bán thiết bị công nghệ chưa đồng đều, đặc biệt tỷ lệ hoàn trả cao trên một số phân khúc máy năm 2025. Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **60 phút**.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 13):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1KJMusgEDrPsFobqgaaAXYpMU6houJ-_o)
- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`didongviet_store_location_roi.csv`** *(380 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1yF0QZIkATudqj7pkjZilWnfH4YM37XVOZM-HFyz8lZ8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1oVqC-8MjMmUdTyFmn2FPLlb8-iFgPV_c/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1RNbW-2iFRTGfrvkb_kwqLXstBNPL0Awm/view)

#### Bảng trích xuất mẫu `didongviet_store_location_roi.csv` (5/380 dòng đầu × 17 cột):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Quarter | Region | Sales_Channel | Product_Combo | Customer_Name | Traffic_Visits |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DING13-1023 | 2025-11-08 | Q4-2025 | Cần Thơ | Shopee Mall | DDV-Smartphone-MidRange | Phạm   ĐỨC  Giang | 73 |
| DING13-1352 | 25/04/2025 | Q2-2025 | Đà Nẵng | cua hang | DDV-Laptop-VanPhong | ĐỖ TUẤN   GIANG | 48 |
| DING13-1165 | 06/09/2025 | Q3-2025 | HCM | Shopee | DDV-Smartphone-Flagship | LÝ  thị   hà | 61 |
| DING13-1054 | 24/06/2025 | Q2-2025 | Cần Thơ | cua hang | DDV-Smartphone-MidRange | Ngô   TUẤN  Kiệt | 142 |
| DING13-1132 | 12-21-2025 | Q4-2025 | Hà Nội | TikTok Shop | DDV-Smartphone-Flagship | ĐỖ  khánh   linh | 84 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`didongviet_store_location_roi.csv`:** Tổng **380 dòng thô × 17 cột** (16 dòng trùng lặp chính xác -> còn 364 dòng duy nhất; 6 dòng lỗi số lượng (âm, bằng 0 hoặc trống)).
  - Phân bổ trạng thái sau khi khử trùng: `Hoàn thành`: 285, `Hoàn trả`: 49, `Đã hủy`: 30.
  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **279**.
  - Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **8,344,830,000 VNĐ**.
  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **1,140,190,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Thiết kế kiến trúc sổ làm việc End-to-End 3 lớp (`01_Raw_Data`, `02_Cleaning_QC`, `03_Business_Solution`) từ `didongviet_store_location_roi.csv` (380 dòng), tích hợp ô kiểm tra chéo khớp 100% Control Totals.
2. Xây dựng hệ thống Pivot Table + `Slicer` + **03 biểu đồ cơ bản gọn nhẹ** theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Dòng sản phẩm công nghệ (`Product_Combo`: `DDV-Smartphone-Flagship`, `DDV-Smartphone-MidRange`, `DDV-Laptop-VanPhong`, `DDV-PhuKien-BaoHanhVIP`), bảo đảm mọi chỉ số biên lợi nhuận/tỷ lệ đều tính bằng công thức động (`IFERROR`, khóa `$`) và tự cập nhật khi thêm dữ liệu mới.
3. Thiết kế **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** phân loại các nhóm sản phẩm/kênh/phân khúc của **Di Động Việt** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`).
4. Hoàn thiện **SOP quản trị dữ liệu bán hàng điện tử** (chuẩn hóa cột, `Data Validation`, lịch đối soát) kèm kế hoạch triển khai 30–60 ngày cho **Di Động Việt**.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **420 - 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn 380 dòng dữ liệu gốc tại tab `01_Raw_Data` từ `didongviet_store_location_roi.csv` và tổ chức các tab xử lý/tổng hợp bằng công thức hoặc Pivot Table động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả 4 nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho Di Động Việt:** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `didongviet_store_location_roi.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ 380 dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `didongviet_store_location_roi.csv` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `didongviet_store_location_roi.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của Mức 5: Thiết kế (TK): thiết kế khung phân tích End-to-End 3 lớp có kiểm tra chéo Control Totals, Pivot Table + `Slicer` và 03 biểu đồ cơ bản gọn nhẹ tái sử dụng; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ 380 dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức hoặc Pivot Table chứng minh trên Google Sheets.
- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho Di Động Việt (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy Mức 5: Thiết kế (TK): xây dựng Ma trận Ưu tiên 4 ô dựa trên `AVERAGE`/`MEDIAN`, hoàn thiện SOP quản trị dữ liệu và lộ trình triển khai 30–60 ngày; mọi lập luận đều dẫn chứng chính xác từ `didongviet_store_location_roi.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **Di Động Việt** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **Di Động Việt** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu 380 dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `didongviet_store_location_roi.csv` hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **420 - 500 từ**, trình bày mạch lạc đầy đủ 4 nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ 4 nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

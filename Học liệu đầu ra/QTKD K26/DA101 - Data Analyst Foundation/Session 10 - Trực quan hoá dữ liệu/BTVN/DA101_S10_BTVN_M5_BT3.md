# Bài tập về nhà: Thiết kế bộ biểu đồ báo cáo chuẩn hoá tại Tập đoàn Kangaroo

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S10_BTVN_M5_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Lựa chọn đúng loại biểu đồ cơ bản, loại bỏ yếu tố gây nhiễu và viết tiêu đề hành động trên Google Sheets)
- **Session:** Session 10 - Trực quan hoá dữ liệu
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Tập đoàn Kangaroo** (doanh nghiệp sản xuất và kinh doanh thiết bị gia dụng, máy lọc nước và điện gia dụng tại Việt Nam) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)** nhằm xử lý bài toán tính mùa vụ của doanh số gia dụng theo quý và sự chênh lệch chi phí tiếp thị so với doanh thu giữa các khu vực địa lý năm 2025. Hệ thống quản trị trích xuất tệp dữ liệu `kangaroo_seasonal_appliance_sales.csv` quy mô **380 dòng × 17 cột** phản ánh chi tiết dữ liệu theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`). Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để thiết kế khung báo cáo tái sử dụng, ma trận ưu tiên hành động và quy chuẩn kiểm soát chất lượng dữ liệu định kỳ.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Dữ liệu Vận hành (Lead Business Analyst)** tại **Tập đoàn Kangaroo**, bạn được giao chủ trì xử lý bộ dữ liệu `kangaroo_seasonal_appliance_sales.csv` (380 bản ghi) trong phạm vi *Trực quan hoá dữ liệu*. Vấn đề thực tế cần tháo gỡ là tính mùa vụ của doanh số gia dụng theo quý và sự chênh lệch chi phí tiếp thị so với doanh thu giữa các khu vực địa lý năm 2025. Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **60 phút**.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 10):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1zRPjnDhgclr3IHw0SQk40O7LT-bwWIOV)
- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`kangaroo_seasonal_appliance_sales.csv`** *(380 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1VOinRpSv2iEOjwyM3Rf_ISIUFJSqjwmsVYi8rCFv_Ew/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1K0-6Pw7SuDBkskxMm8vWYmVBKirVVuzu/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1vu_SQ3QKpLLYQ6vZnvLFbyeqZ0vtiVk6/view)

#### Bảng trích xuất mẫu `kangaroo_seasonal_appliance_sales.csv` (5/380 dòng đầu × 17 cột):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Quarter | Region | Sales_Channel | Product_Combo | Customer_Name | Traffic_Visits |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TPON10-1001 | 2025-01-02 | Q1-2025 | Cần Thơ | TikTok Shop | Dòng Chủ lực Cao cấp | Đặng Bảo Tùng | 164 |
| TPON10-1002 | 2025-02-25 | Q1-2025 | Cần Thơ | Website Chính thức | Dòng Phổ thông Bán chạy | Nguyễn Tuấn Tùng | 235 |
| TPON10-1003 | 2025-03-12 | Q1-2025 | Hải Phòng | Website Chính thức | Dòng Mới Ra mắt 2025 | Bùi Ngọc Thảo | 101 |
| TPON10-1004 | 2025-04-07 | Q2-2025 | Hà Nội | TikTok Shop | Nhóm Phụ kiện & Combo | Vũ Minh Bình | 123 |
| TPON10-1005 | 2025-05-11 | Q2-2025 | Cần Thơ | Website Chính thức | Dòng Chủ lực Cao cấp | Phan Đức Kiệt | 100 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`kangaroo_seasonal_appliance_sales.csv`:** Tổng **380 dòng × 17 cột** (0 dòng trùng lặp, 0 dòng lỗi số lượng).
  - Phân bổ trạng thái sau khi khử trùng: `Hoàn thành`: 307, `Đã hủy`: 43, `Hoàn trả`: 30.
  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **307**.
  - Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **274,870,000 VNĐ**.
  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **115,598,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Thiết lập sổ làm việc 3 lớp (`01_Raw_Data`, `02_Chart_Data`, `03_Visual_Report`) từ `kangaroo_seasonal_appliance_sales.csv` (380 dòng), tích hợp kiểm tra chéo khớp 100% Control Totals.
2. Thiết kế **bộ 03 biểu đồ cơ bản chuẩn hóa** (`Line`, `Bar/Column`, `Combo` hoặc `Donut`) theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`) thống nhất bảng màu nhận diện (1 màu nhấn + màu xám trung tính), định dạng trục chuẩn và `Action Title` tự động cập nhật khi có dữ liệu kỳ mới.
3. Xây dựng **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** phân loại các nhóm kinh doanh của **Tập đoàn Kangaroo** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`).
4. Đóng gói **hướng dẫn tiêu chuẩn trình bày biểu đồ (Visual SOP ngắn gọn)** quy định nguyên tắc chọn biểu đồ, màu sắc, `Action Title` và lịch rà soát dữ liệu kèm lộ trình hành động 30–60 ngày cho **Tập đoàn Kangaroo**.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **420 - 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn 380 dòng dữ liệu gốc tại tab `01_Raw_Data` từ `kangaroo_seasonal_appliance_sales.csv` và tổ chức các tab xử lý/tổng hợp bằng công thức hoặc Pivot Table động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả 4 nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho Tập đoàn Kangaroo:** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `kangaroo_seasonal_appliance_sales.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ 380 dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `kangaroo_seasonal_appliance_sales.csv` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `kangaroo_seasonal_appliance_sales.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của Mức 5: Thiết kế (TK): thiết kế bộ 03 biểu đồ cơ bản đồng bộ nhận diện, sạch `Chart Junk`, có kiểm tra chéo Control Totals và cập nhật động; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ 380 dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức hoặc Pivot Table chứng minh trên Google Sheets.
- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho Tập đoàn Kangaroo (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy Mức 5: Thiết kế (TK): xây dựng Ma trận Ưu tiên 4 ô dựa trên `AVERAGE`/`MEDIAN`, hoàn thiện Visual SOP và lộ trình hành động 30–60 ngày khả thi; mọi lập luận đều dẫn chứng chính xác từ `kangaroo_seasonal_appliance_sales.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **Tập đoàn Kangaroo** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **Tập đoàn Kangaroo** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu 380 dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `kangaroo_seasonal_appliance_sales.csv` hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **420 - 500 từ**, trình bày mạch lạc đầy đủ 4 nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ 4 nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

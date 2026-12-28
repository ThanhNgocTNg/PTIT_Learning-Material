# Bài tập về nhà: Thiết kế bảng điều khiển trực quan dữ liệu tại Tefal Việt Nam

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S11_BTVN_M5_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Kết hợp Pivot Table, Slicer và hệ thống biểu đồ cơ bản để xây dựng trang tổng quan dữ liệu gọn nhẹ trên Google Sheets)
- **Session:** Session 11 - Thực hành trực quan hoá dữ liệu
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Tefal Việt Nam** (nhãn hàng đồ gia dụng nhà bếp và thiết bị chăm sóc gia đình phân phối qua hệ thống đa kênh) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)** nhằm xử lý bài toán nhu cầu trực quan hóa hiệu suất đóng góp doanh thu, lợi nhuận gộp và mức độ hài lòng khách hàng (`Customer_Rating_5`) giữa các khu vực phân phối trong năm 2025. Hệ thống quản trị trích xuất tệp dữ liệu `tefal_dealer_scorecard_2025.csv` quy mô **380 dòng × 17 cột** phản ánh chi tiết dữ liệu theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`). Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để thiết kế khung báo cáo tái sử dụng, ma trận ưu tiên hành động và quy chuẩn kiểm soát chất lượng dữ liệu định kỳ.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Dữ liệu Vận hành (Lead Business Analyst)** tại **Tefal Việt Nam**, bạn được giao chủ trì xử lý bộ dữ liệu `tefal_dealer_scorecard_2025.csv` (380 bản ghi) trong phạm vi *Thực hành trực quan hoá dữ liệu*. Vấn đề thực tế cần tháo gỡ là nhu cầu trực quan hóa hiệu suất đóng góp doanh thu, lợi nhuận gộp và mức độ hài lòng khách hàng (`Customer_Rating_5`) giữa các khu vực phân phối trong năm 2025. Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **60 phút**.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 11):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1LG_ruiMAeJSUCntXtjg5ycft8t4Vxp4F)
- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`tefal_dealer_scorecard_2025.csv`** *(380 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1WgwTPHpFs-6f8Xwc_rE3xRjbsc0XXAP1AnFhaEOQS2Y/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1g-VLK7e6fGU47e0dMEI-3UIN3zsn9M4G/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1yuZojVk-zXGs2a5WhewW6Yv0HoIL4xlz/view)

#### Bảng trích xuất mẫu `tefal_dealer_scorecard_2025.csv` (5/380 dòng đầu × 17 cột):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Quarter | Region | Sales_Channel | Product_Combo | Customer_Name | Traffic_Visits |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TEFA11-1001 | 2025-01-01 | Q1-2025 | Cần Thơ | Website Chính thức | Dòng Chủ lực Cao cấp | Dương Mai Yến | 129 |
| TEFA11-1002 | 2025-02-25 | Q1-2025 | Hải Phòng | Cửa hàng Flagship | Dòng Phổ thông Bán chạy | Nguyễn Mai Lan | 140 |
| TEFA11-1003 | 2025-03-11 | Q1-2025 | Hải Phòng | TikTok Shop | Dòng Mới Ra mắt 2025 | Đỗ Minh An | 73 |
| TEFA11-1004 | 2025-04-09 | Q2-2025 | Hải Phòng | Shopee Mall | Nhóm Phụ kiện & Combo | Lê Mai Hưng | 295 |
| TEFA11-1005 | 2025-05-13 | Q2-2025 | Hà Nội | TikTok Shop | Dòng Chủ lực Cao cấp | Dương Hải Linh | 110 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`tefal_dealer_scorecard_2025.csv`:** Tổng **380 dòng × 17 cột** (0 dòng trùng lặp, 0 dòng lỗi số lượng).
  - Phân bổ trạng thái sau khi khử trùng: `Hoàn thành`: 322, `Đã hủy`: 30, `Hoàn trả`: 28.
  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **322**.
  - Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **289,470,000 VNĐ**.
  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **122,020,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Thiết kế sổ làm việc 3 lớp (`01_Raw_Data`, `02_Pivot_Source`, `03_Visual_Dashboard`) từ `tefal_dealer_scorecard_2025.csv` (380 dòng), tích hợp ô kiểm tra chéo khớp 100% Control Totals.
2. Hoàn thiện **Dashboard 1 trang gọn nhẹ, dễ tái sử dụng** theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`) gồm khung tóm tắt chỉ số động (`IFERROR`, khóa `$`), **03 biểu đồ cơ bản** đồng bộ màu nhấn + `Action Title` và **01–02 `Slicer`** lọc tương tác.
3. Xây dựng **Ma trận Ưu tiên Hành động 4 ô (Tác động × Khả thi)** phân loại các nhóm kinh doanh của **Tefal Việt Nam** dựa trên ngưỡng trung bình hoặc trung vị (`AVERAGE`/`MEDIAN`).
4. Đóng gói **SOP vận hành và cập nhật Dashboard định kỳ** (cập nhật dữ liệu mới, kiểm tra Slicer, đối soát Control Totals) kèm kế hoạch hành động 30–60 ngày cho **Tefal Việt Nam**.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **420 - 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn 380 dòng dữ liệu gốc tại tab `01_Raw_Data` từ `tefal_dealer_scorecard_2025.csv` và tổ chức các tab xử lý/tổng hợp bằng công thức hoặc Pivot Table động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả 4 nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho Tefal Việt Nam:** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `tefal_dealer_scorecard_2025.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ 380 dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `tefal_dealer_scorecard_2025.csv` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `tefal_dealer_scorecard_2025.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của Mức 5: Thiết kế (TK): thiết kế Dashboard 1 trang gọn nhẹ, tái sử dụng tốt với 03 biểu đồ cơ bản đồng bộ, `Slicer` hoạt động chuẩn và ô kiểm tra chéo Control Totals; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ 380 dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức hoặc Pivot Table chứng minh trên Google Sheets.
- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho Tefal Việt Nam (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy Mức 5: Thiết kế (TK): xây dựng Ma trận Ưu tiên 4 ô dựa trên `AVERAGE`/`MEDIAN`, hoàn thiện SOP cập nhật Dashboard và kế hoạch 30–60 ngày; mọi lập luận đều dẫn chứng chính xác từ `tefal_dealer_scorecard_2025.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **Tefal Việt Nam** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **Tefal Việt Nam** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu 380 dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `tefal_dealer_scorecard_2025.csv` hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **420 - 500 từ**, trình bày mạch lạc đầy đủ 4 nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ 4 nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

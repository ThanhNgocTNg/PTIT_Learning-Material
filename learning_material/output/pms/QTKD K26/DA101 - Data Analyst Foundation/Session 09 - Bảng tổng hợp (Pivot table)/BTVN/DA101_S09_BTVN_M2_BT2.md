# Bài tập về nhà: Đối soát đa chiều bằng Pivot Table và Slicer tại TH True Milk

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S09_BTVN_M2_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO3, CLO4 (Tổ chức và phân tích dữ liệu đa chiều bằng Pivot Table, Slicer và hiển thị tỷ trọng chuẩn trên Google Sheets)
- **Session:** Session 09 - Bảng tổng hợp (Pivot table)
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**TH True Milk** (thương hiệu sữa tươi sạch và đồ uống dinh dưỡng quy mô lớn tại Việt Nam) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)** nhằm xử lý bài toán sự khác biệt về tốc độ tăng trưởng doanh thu thuần, tỷ lệ đơn hủy và chi phí tiếp thị giữa 4 kênh bán hàng qua 4 quý năm 2025. Hệ thống quản trị trích xuất tệp dữ liệu `th_truemilk_channel_quarterly.csv` quy mô **400 dòng × 17 cột** phản ánh chi tiết dữ liệu theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`). Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để đối soát dữ liệu đa chiều và phát hiện các khoảng cách hiệu suất trọng yếu.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu (Junior Data Analyst)** tại **TH True Milk**, bạn được giao chủ trì xử lý bộ dữ liệu `th_truemilk_channel_quarterly.csv` (400 bản ghi) trong phạm vi *Bảng tổng hợp (Pivot table)*. Vấn đề thực tế cần tháo gỡ là sự khác biệt về tốc độ tăng trưởng doanh thu thuần, tỷ lệ đơn hủy và chi phí tiếp thị giữa 4 kênh bán hàng qua 4 quý năm 2025. Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **45 phút**.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 09):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1zv2gPsm4S6XAc4_cVn2mDA20CYf8gSOp)
- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`th_truemilk_channel_quarterly.csv`** *(400 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1NUCBbG7aojrOUQPxXlkcOD62RUUrZxxdvh-C6rsMk3s/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1avXmF6vmSkdpdlqKlk2nnODlm0tsqJdf/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1YfB9_YLB8Vx5pk5W9JALeniIzjBUZUoZ/view)

#### Bảng trích xuất mẫu `th_truemilk_channel_quarterly.csv` (5/400 dòng đầu × 17 cột):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Quarter | Region | Sales_Channel | Product_Combo | Customer_Name | Traffic_Visits |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| THTR09-1001 | 2025-01-11 | Q1-2025 | TP.HCM | Cửa hàng Flagship | Dòng Chủ lực Cao cấp | Bùi Khánh Long | 79 |
| THTR09-1002 | 2025-02-12 | Q1-2025 | Hà Nội | TikTok Shop | Dòng Phổ thông Bán chạy | Trịnh Đức Kiệt | 44 |
| THTR09-1003 | 2025-03-17 | Q1-2025 | Hà Nội | Cửa hàng Flagship | Dòng Mới Ra mắt 2025 | Ngô Gia Chi | 56 |
| THTR09-1004 | 2025-04-20 | Q2-2025 | Cần Thơ | Shopee Mall | Nhóm Phụ kiện & Combo | Trần Hoàng Ngân | 45 |
| THTR09-1005 | 2025-05-13 | Q2-2025 | Hà Nội | Cửa hàng Flagship | Dòng Chủ lực Cao cấp | Võ Đức Giang | 146 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`th_truemilk_channel_quarterly.csv`:** Tổng **400 dòng × 17 cột** (0 dòng trùng lặp, 0 dòng lỗi số lượng).
  - Phân bổ trạng thái sau khi khử trùng: `Hoàn thành`: 328, `Đã hủy`: 47, `Hoàn trả`: 25.
  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **328**.
  - Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **307,340,000 VNĐ**.
  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **130,223,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Tổ chức tab `01_Raw_Data` từ `th_truemilk_channel_quarterly.csv` (400 dòng) và kiểm tra khớp 100% Control Totals.
2. Tạo tab `02_Pivot_Analysis` gồm **02 Pivot Table đối soát** theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Nhóm sản phẩm (`Product_Combo`) (lọc đơn `Hoàn thành`, hiển thị `% of column` hoặc `% of row`, gắn ít nhất **01 Slicer** lọc động theo chiều phân tích chính), đồng thời tính biên lợi nhuận gộp ở bảng phụ bên ngoài bằng công thức cơ bản `=IFERROR(Gross_Profit/Revenue, 0)` có khóa `$`.
3. Chỉ ra **02 khoảng cách hiệu suất lớn nhất** tại **TH True Milk** (kèm số liệu từ Pivot Table và cơ chế phát sinh chênh lệch) và đề xuất **02 giải pháp điều chỉnh có chỉ tiêu đo lường**.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **300 - 380 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn 400 dòng dữ liệu gốc tại tab `01_Raw_Data` từ `th_truemilk_channel_quarterly.csv` và tổ chức các tab xử lý/tổng hợp bằng công thức hoặc Pivot Table động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả 3 nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho TH True Milk:** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `th_truemilk_channel_quarterly.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ 400 dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `th_truemilk_channel_quarterly.csv` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `th_truemilk_channel_quarterly.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của Mức 2: Vận dụng nâng cao (VDNC): dựng 02 Pivot Table đa chiều kèm `Filters`, `% of column`/`% of row`, `Slicer` lọc động và bảng tính phụ có khóa `$`, bọc `IFERROR`; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ 400 dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức hoặc Pivot Table chứng minh trên Google Sheets.
- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho TH True Milk (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy Mức 2: Vận dụng nâng cao (VDNC): chỉ ra chính xác 02 khoảng cách hiệu suất lớn nhất, giải thích cơ chế phát sinh và đề xuất 02 giải pháp có chỉ tiêu đo lường cụ thể; mọi lập luận đều dẫn chứng chính xác từ `th_truemilk_channel_quarterly.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **TH True Milk** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **TH True Milk** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu 400 dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `th_truemilk_channel_quarterly.csv` hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **300 - 380 từ**, trình bày mạch lạc đầy đủ 3 nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ 3 nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

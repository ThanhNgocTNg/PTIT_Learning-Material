# Bài tập về nhà: Chẩn đoán hiệu suất và cấu trúc bài thuyết trình tại Bảo Tín Minh Châu

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S14_BTVN_M3_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1 - CLO5 (Tổng hợp phân tích dữ liệu, xây dựng bộ biểu đồ minh họa và hoàn thiện kịch bản thuyết trình ra quyết định kinh doanh)
- **Session:** Session 14 - Thuyết trình
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Bảo Tín Minh Châu** (thương hiệu vàng bạc đá quý lâu đời phục vụ đa thế hệ khách hàng từ vàng tích trữ đến trang sức cưới và trang sức trẻ) đang triển khai đợt đánh giá hiệu suất vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)** nhằm xử lý bài toán chênh lệch biên lợi nhuận và xu hướng mua sắm giữa dòng vàng tích trữ truyền thống (Vàng Rồng Thăng Long, dây chuyền vàng ta) với dòng trang sức trẻ 14K và trang sức cưới 18K trình Ban Lãnh đạo. Hệ thống quản trị trích xuất tệp dữ liệu `baotinminhchau_generational_sales.csv` quy mô **380 dòng × 17 cột** phản ánh chi tiết dữ liệu theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Dòng sản phẩm theo thế hệ (`Product_Combo`: `BTMC-VangRongThangLong`, `BTMC-DayChuyenVangTa`, `BTMC-TrangSucCuoi-18K`, `BTMC-TrangSucTre-14K`). Ban quản lý yêu cầu bộ phận phân tích khai thác trực tiếp tập dữ liệu này trên Google Sheets để chẩn đoán nguyên nhân gốc rễ, phát hiện điểm dị biệt và so sánh chi phí cơ hội giữa các phương án can thiệp.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Kinh doanh (Business Data Analyst)** tại **Bảo Tín Minh Châu**, bạn được giao chủ trì xử lý bộ dữ liệu `baotinminhchau_generational_sales.csv` (380 bản ghi) trong phạm vi *Thuyết trình*. Vấn đề thực tế cần tháo gỡ là chênh lệch biên lợi nhuận và xu hướng mua sắm giữa dòng vàng tích trữ truyền thống (Vàng Rồng Thăng Long, dây chuyền vàng ta) với dòng trang sức trẻ 14K và trang sức cưới 18K trình Ban Lãnh đạo. Bạn cần triển khai đầy đủ các bước xử lý bằng công thức/công cụ động trên Google Sheets, đối soát khớp 100% với bộ chỉ số chuẩn (Control Totals) và chuyển hóa kết quả phân tích thành đề xuất thực thi rõ ràng trong khung thời gian **50 phút**.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 14):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1hDdWJUu_nXGY448SiZ1uDEthcgT2g3WU)
- **Tệp dữ liệu đầu vào (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`baotinminhchau_generational_sales.csv`** *(380 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/17nnDc0yTOdFo30IXlGMb9aWDOr8wYMra7z7Ol2rhCRY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1kFj0z-9h0dUiI92lkj8AlCMoITZj98Cw/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1a1K4hprBLIWcmPRzVdzHN9_ylP5-LgiU/view)

#### Bảng trích xuất mẫu `baotinminhchau_generational_sales.csv` (5/380 dòng đầu × 17 cột):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Quarter | Region | Sales_Channel | Product_Combo | Customer_Name | Traffic_Visits |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| BOTN14-1001 | 25/01/2025 | Q1-2025 | Cần Thơ | Website Chính thức | BTMC-TrangSucCuoi-18K | đỗ   ngọc  TUẤN | 107 |
| BOTN14-1002 | 2025-02-04 | Q1-2025 | Cần Thơ | Shopee Mall | BTMC-DayChuyenVangTa | Trần   PHƯƠNG  Trang | 171 |
| BOTN14-1003 | 03-09-2025 | Q1-2025 | TP.HCM | Website Chính thức | BTMC-TrangSucCuoi-18K | PHẠM  phương   dũng | 216 |
| BOTN14-1004 | 2025-04-16 | Q2-2025 | Đà Nẵng | Website Chính thức | BTMC-TrangSucCuoi-18K | DƯƠNG THỊ   LINH | 293 |
| BOTN14-1005 | 27/05/2025 | Q2-2025 | Đà Nẵng | Website Chính thức | BTMC-TrangSucTre-14K | lý   minh  BÌNH | 107 |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`baotinminhchau_generational_sales.csv`:** Tổng **380 dòng × 17 cột** (0 dòng trùng lặp, 0 dòng lỗi số lượng).
  - Phân bổ trạng thái sau khi khử trùng: `Hoàn thành`: 321, `Hoàn trả`: 27, `Đã hủy`: 32.
  - Số đơn hoàn thành hợp lệ (`Valid & Completed`): **321**.
  - Tổng doanh thu thuần hợp lệ (`Valid Net Revenue`): **12,547,910,000 VNĐ**.
  - Tổng lợi nhuận gộp hợp lệ (`Valid Gross Profit`): **2,736,510,000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Xây dựng sổ làm việc 3 tab (`01_Raw_Data`, `02_Processing`, `03_Presentation_Summary`) từ `baotinminhchau_generational_sales.csv` (380 dòng), chuẩn hóa dữ liệu (định dạng ngày không đồng nhất ở `Order_Date` và khoảng trắng thừa/hoa thường ở `Customer_Name` (0 dòng trùng lặp, 0 dòng lỗi số lượng)) và đối soát khớp 100% Control Totals.
2. Phân tích đa chiều theo Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`) và Dòng sản phẩm theo thế hệ (`Product_Combo`: `BTMC-VangRongThangLong`, `BTMC-DayChuyenVangTa`, `BTMC-TrangSucCuoi-18K`, `BTMC-TrangSucTre-14K`) (dùng Pivot Table + `Slicer` + công thức tính tỷ lệ theo trọng số tổng tránh bẫy trung bình cộng) và thiết kế **02–03 biểu đồ Highlight** kèm `Action Title` rõ thông điệp cho từng luận điểm.
3. Chẩn đoán **nguyên nhân gốc rễ** của chênh lệch biên lợi nhuận giữa các dòng trang sức/vàng hoặc phân khúc khách hàng tại **Bảo Tín Minh Châu**, định lượng tác động tài chính.
4. Hoàn thiện **kịch bản thuyết trình 4 phần** (`Bối cảnh/Câu hỏi kinh doanh – Observation – Insight – Recommendation`), so sánh **chi phí cơ hội của 02 phương án** và chuẩn bị câu trả lời cho **02 câu hỏi phản biện khó**.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo phân tích ngắn gọn định dạng Markdown (dung lượng **350 - 430 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets hoàn chỉnh:** Bảo toàn nguyên vẹn 380 dòng dữ liệu gốc tại tab `01_Raw_Data` từ `baotinminhchau_generational_sales.csv` và tổ chức các tab xử lý/tổng hợp bằng công thức hoặc Pivot Table động (tuyệt đối không gõ tay kết quả tĩnh).
  2. **Báo cáo kết quả 4 nhiệm vụ:** Tóm tắt gọn các công thức/cấu hình đã dùng, bảng kết quả đã đối soát khớp 100% Control Totals và phân tích trọng tâm theo đúng yêu cầu từng nhiệm vụ.
  3. **Khuyến nghị hành động cho Bảo Tín Minh Châu:** Nêu rõ giải pháp, bộ phận thực thi và chỉ số đo lường hiệu quả.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu đầu vào `baotinminhchau_generational_sales.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập chuẩn toàn bộ 380 dòng từ liên kết Dataset Google Drive, tách biệt rõ tab dữ liệu gốc `01_Raw_Data` và các tab xử lý, cố định tiêu đề, đối soát khớp 100% Control Totals.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng và tách tab đúng quy chuẩn, đối soát đúng số liệu tổng nhưng định dạng hiển thị tiền tệ hoặc ngày tháng chưa đồng nhất ở một vài cột phụ.
  - *Khá (1.6 – < 2.0 điểm):* Tải đúng tệp `baotinminhchau_generational_sales.csv` nhưng đặt tên tab chưa khoa học hoặc thiếu bước đối soát một phần chỉ số Control Totals.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác trực tiếp trên tab dữ liệu gốc `01_Raw_Data` hoặc sao chép thiếu bản ghi của tệp `baotinminhchau_generational_sales.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc sử dụng sai tệp dữ liệu được giao.
- **Tiêu chí 2 — Kỹ thuật xử lý dữ liệu, công thức và trực quan hóa đúng phạm vi buổi học (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thực hiện chính xác 100% yêu cầu kỹ thuật của Mức 3: Phân tích (PT): chuẩn hóa dữ liệu, phân tích đa chiều đúng trọng số tổng bằng Pivot Table/`Slicer` và thiết kế 2–3 biểu đồ Highlight + `Action Title` cho thuyết trình; mọi kết quả đều truy xuất động, không phát sinh lỗi `#VALUE!`, `#REF!`, `#DIV/0!`.
  - *Giỏi (2.8 – < 3.15 điểm):* Thực hiện đúng hướng kỹ thuật trọng tâm trên toàn bộ 380 dòng và cho kết quả chính xác nhưng còn thiếu tối ưu nhỏ về khóa tham chiếu, nhãn trục hoặc bố cục trình bày.
  - *Khá (2.25 – < 2.8 điểm):* Áp dụng được phần lớn thao tác kỹ thuật chính nhưng còn sai sót ở 01 điều kiện lọc, thiếu bước chuẩn hóa hoặc biểu đồ còn yếu tố gây nhiễu.
  - *Trung bình (1.75 – < 2.25 điểm):* Kết hợp nửa công thức động nửa nhập tay thủ công, hoặc còn lỗi công thức chưa xử lý trên bảng tổng hợp.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Nhập tay toàn bộ số liệu kết quả mà không có công thức hoặc Pivot Table chứng minh trên Google Sheets.
- **Tiêu chí 3 — Chiều sâu phân tích và tính khả thi của giải pháp cho Bảo Tín Minh Châu (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Đáp ứng trọn vẹn yêu cầu tư duy Mức 3: Phân tích (PT): chẩn đoán chính xác nguyên nhân gốc rễ, so sánh chi phí cơ hội của 02 phương án và hoàn thiện kịch bản thuyết trình 4 phần kèm trả lời 02 câu hỏi phản biện; mọi lập luận đều dẫn chứng chính xác từ `baotinminhchau_generational_sales.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, có số liệu đối chiếu chính xác từ dữ liệu của **Bảo Tín Minh Châu** và nêu được giải pháp phù hợp nhưng một vài chỉ tiêu đo lường hoặc lập luận đánh đổi còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Nêu được xu hướng tăng/giảm chính từ dữ liệu của **Bảo Tín Minh Châu** nhưng phần giải thích nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Nhận định chung chung, thiếu con số dẫn chứng cụ thể vừa tính được từ bộ dữ liệu 380 dòng.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `baotinminhchau_generational_sales.csv` hoặc bỏ trống phần đề xuất giải pháp.
- **Tiêu chí 4 — Trình bày báo cáo học thuật và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng **350 - 430 từ**, trình bày mạch lạc đầy đủ 4 nhiệm vụ, văn phong học thuật chuẩn mực, tệp Google Sheets sạch đẹp và dễ tra cứu.
  - *Giỏi (0.8 – < 0.9 điểm):* Bố cục rõ ràng, đủ 4 nhiệm vụ, diễn đạt mạch lạc nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ nội dung cốt lõi nhưng định dạng tiêu đề chưa đồng nhất hoặc còn một vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu cấu trúc phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

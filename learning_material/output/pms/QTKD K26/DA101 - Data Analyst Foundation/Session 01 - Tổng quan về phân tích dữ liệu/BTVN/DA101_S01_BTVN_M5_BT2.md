# Bài tập về nhà: Thực hành phân loại nguồn dữ liệu và khám phá đơn hàng D2C tại Coolmate

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S01_BTVN_M5_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Hiểu bản chất dữ liệu kinh doanh, phân biệt Data – Information – Insight, phân loại kiểu dữ liệu và vận dụng quy trình phân tích 5 bước)
- **Session:** Session 01 - Tổng quan về phân tích dữ liệu
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Coolmate** (thương hiệu thời trang nam bán trực tiếp đến người tiêu dùng (D2C)) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `coolmate_d2c_orders_survey.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`). Đội ngũ D2C của Coolmate đang tổng hợp dữ liệu đơn hàng kết hợp đánh giá khách hàng cả năm 2025 (`400` bản ghi, gồm cả dữ liệu có cấu trúc và ghi chú phi cấu trúc `Customer_Note`), nhưng các bộ phận đang tranh luận liệu đơn hủy/hoàn trả có đang làm sai lệch nhận định về doanh thu thực tế hay không. Để chuẩn bị hồ sơ tổng hợp trình lãnh đạo khối (M5), đơn vị yêu cầu thiết kế cấu trúc bảng tính sạch, minh bạch quy tắc kiểm soát số liệu và hệ thống hóa phát hiện trọng yếu có tính thuyết phục cao.

## 3. Tình huống
Đóng vai **Trưởng nhóm Phân tích Vận hành (Lead Operations Data Analyst)** tại **Coolmate**, bạn được giao xử lý trọn bộ dữ liệu `coolmate_d2c_orders_survey.csv` (400 bản ghi) trong phạm vi kiến thức *Tổng quan về phân tích dữ liệu*. Ở mức độ **M5**, yêu cầu đặt ra là tự chủ hoàn toàn trong việc thiết kế cấu trúc bảng xử lý, quy tắc kiểm soát lỗi và bộ tiêu chí đối chiếu quản trị trên toàn bộ tập dữ liệu bằng đúng nhóm công cụ của buổi học (mở tệp CSV trên Google Sheets, đóng băng dòng tiêu đề (Freeze), đọc nhanh thanh trạng thái Status Bar (SUM/COUNT/AVERAGE góc phải dưới), phân loại 4 kiểu dữ liệu (Text, Number, Date/Time, Boolean), phân biệt dữ liệu có cấu trúc/phi cấu trúc, xác định cách thức thu thập dữ liệu theo mục tiêu đầu ra và vận dụng quy trình phân tích 5 bước), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Coolmate.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 01):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1e-Jrx4PMPvPcqle06f3IO2EBRBq8fmtP)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`coolmate_d2c_orders_survey.csv`** *(400 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1l6Of6Rkdy4OFEtlIXGlib4-0orXdk2KEzsVaQBZxmIs/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ZLBtP4srNIS3hQ3CizKx92MGfGkcc_gB/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19E8jxSxI8gcNpPqsJfdgTcFbug4hOf1A/view)

#### Bảng trích xuất mẫu `coolmate_d2c_orders_survey.csv` (5/400 dòng đầu — hiển thị 9/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Record_ID | Order_Date | Quarter | Region | Sales_Channel | Product_Combo | Quantity | Net_Revenue_VND | Order_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| COOL01-1001 | 2025-01-21 | Q1-2025 | TP.HCM | Shopee Mall | Dòng Chủ lực Cao cấp | 2 | 1360000 | Hoàn thành |
| COOL01-1002 | 2025-02-09 | Q1-2025 | Cần Thơ | TikTok Shop | Dòng Phổ thông Bán chạy | 3 | 1050000 | Hoàn thành |
| COOL01-1003 | 2025-03-02 | Q1-2025 | Hải Phòng | TikTok Shop | Dòng Mới Ra mắt 2025 | 1 | 520000 | Hoàn thành |
| COOL01-1004 | 2025-04-08 | Q2-2025 | Đà Nẵng | Cửa hàng Flagship | Nhóm Phụ kiện & Combo | 1 | 190000 | Hoàn thành |
| COOL01-1005 | 2025-05-24 | Q2-2025 | Hải Phòng | TikTok Shop | Dòng Chủ lực Cao cấp | 1 | 680000 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`coolmate_d2c_orders_survey.csv`:** **400 dòng × 17 cột** dữ liệu sạch (`0` trùng lặp) cả năm 2025 (Q1–Q4/2025), gồm `332` đơn `Hoàn thành`, `38` đơn `Đã hủy`, `30` đơn `Hoàn trả`.
  - Số đơn `Hoàn thành` hợp lệ: **332** đơn.
  - Tổng doanh thu thuần đơn `Hoàn thành` (`Net_Revenue_VND`): **285.360.000 VNĐ**.
  - Tổng lợi nhuận gộp đơn `Hoàn thành` (`Net_Revenue_VND - COGS_VND`): **120.401.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo bảng tính và đối soát đầu vào:** Mở tệp `coolmate_d2c_orders_survey.csv` trên Google Sheets từ liên kết ở Mục 4 (tạo bản sao cá nhân), đặt tab dữ liệu gốc là `01_Raw_Data` (400 dòng), đóng băng dòng tiêu đề (`Freeze`) và nhân bản sang tab `02_Working` để thao tác.
2. **Thực hành phân loại dữ liệu và khám phá cấu trúc (không dùng công thức hàm):** Thiết kế kế hoạch phân tích dữ liệu D2C cả năm 2025 theo quy trình 5 bước, bao gồm bản đồ nguồn dữ liệu (Website/TMĐT/CRM/Khảo sát), danh mục chuẩn hóa 17 trường dữ liệu (4 kiểu dữ liệu + có cấu trúc/phi cấu trúc) và ma trận câu hỏi phân tích cho 3 lát cắt (`Quarter`, `Sales_Channel`, `Product_Combo`).
3. **Vận dụng quy trình 5 bước và chuyển hóa nhận định quản trị:** Trình bày 03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên nhằm nâng cao chất lượng thu thập dữ liệu và giảm tỷ lệ hủy/hoàn trả đơn hàng D2C.
4. **Kiểm tra chéo và hoàn thiện đề xuất:** Đối chiếu lại toàn bộ số liệu trích từ `Status Bar` với Control Totals ở Mục 4, bảo đảm mọi khuyến nghị về thu thập dữ liệu và vận hành cho Coolmate đều có căn cứ rõ ràng và khả thi trong thực tế.

*Lưu ý quan trọng: Ở Session 01, sinh viên chỉ sử dụng thao tác giao diện nền tảng (mở CSV, đóng băng tiêu đề Freeze, chọn cột đọc thanh trạng thái Status Bar), tuyệt đối chưa cần viết công thức hàm trên Google Sheets.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **400 – 500 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` bảo toàn 400 dòng gốc của `coolmate_d2c_orders_survey.csv` và tab `02_Working` đã đóng băng dòng tiêu đề (`Freeze`), lập bảng phân loại 4 kiểu dữ liệu/nguồn dữ liệu và ghi lại bảng số liệu đọc từ `Status Bar` (không dùng công thức hàm).
  2. **Báo cáo kết quả theo từng nhiệm vụ (400 – 500 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **03 khuyến nghị quản trị ưu tiên cho Coolmate:** Hệ thống hóa 03 khuyến nghị theo thứ tự ưu tiên gắn trực tiếp với chẩn đoán dữ liệu cả năm 2025 (Q1–Q4/2025), nêu rõ bộ phận phụ trách và chỉ tiêu KPI theo dõi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `coolmate_d2c_orders_survey.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `coolmate_d2c_orders_survey.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế đề cương phân tích 5 bước, bản đồ nguồn dữ liệu và ma trận câu hỏi đa chiều (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Thiết kế hoàn chỉnh đề cương phân tích theo quy trình 5 bước cho Coolmate, bao gồm bản đồ nguồn dữ liệu, danh mục đầy đủ các trường dữ liệu chuẩn (4 kiểu dữ liệu, định tính/định lượng, có cấu trúc/phi cấu trúc), ma trận câu hỏi theo các chiều (Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`)) và bảng đối soát số liệu nền tảng từ `Status Bar`.
  - *Giỏi (2.8 – < 3.15 điểm):* Đề cương đủ các thành phần chính và đúng phạm vi S01 nhưng ma trận câu hỏi hoặc bảng phân loại biến còn thiếu 1–2 chi tiết nhỏ.
  - *Khá (2.25 – < 2.8 điểm):* Xây dựng được đề cương 5 bước và bảng phân loại cột cơ bản nhưng thiếu liên kết giữa ma trận câu hỏi với các chỉ số đối soát từ `Status Bar`.
  - *Trung bình (1.75 – < 2.25 điểm):* Đề cương còn sơ lược, thiếu bản đồ nguồn dữ liệu hoặc chưa phân loại đủ các cột của `coolmate_d2c_orders_survey.csv`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không hoàn thiện được đề cương phân tích trên Google Sheets và báo cáo.
- **Tiêu chí 3 — Chẩn đoán tổng thể đa chiều và hệ thống hóa 03 khuyến nghị quản trị ưu tiên cho Coolmate (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Tổng hợp chẩn đoán toàn diện sức khỏe dữ liệu/kinh doanh của Coolmate giai đoạn cả năm 2025 (Q1–Q4/2025) trên toàn bộ các lát cắt (Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`)), xây dựng **03 khuyến nghị quản trị sắp xếp theo thứ tự ưu tiên** (hoặc bộ quy chuẩn kiểm soát định kỳ) có căn cứ định lượng, bộ phận thực thi và chỉ tiêu KPI theo dõi cụ thể.
  - *Giỏi (2.4 – < 2.7 điểm):* Chẩn đoán tổng thể chặt chẽ, đủ 03 khuyến nghị ưu tiên có dẫn chứng số liệu nhưng mức độ cụ thể hóa KPI theo dõi ở 01 khuyến nghị còn hơi rộng.
  - *Khá (1.95 – < 2.4 điểm):* Đánh giá được bức tranh chính của Coolmate nhưng 03 khuyến nghị chưa phân định rõ thứ tự ưu tiên hoặc thiếu bộ phận thực thi cụ thể.
  - *Trung bình (1.5 – < 1.95 điểm):* Chẩn đoán còn rời rạc theo từng lát cắt đơn lẻ, khuyến nghị chưa đủ 03 trọng tâm khả thi.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với dữ liệu thực tế trong `coolmate_d2c_orders_survey.csv` hoặc không xây dựng được kế hoạch khuyến nghị.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 400 – 500 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M5, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

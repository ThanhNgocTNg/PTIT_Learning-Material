# Bài tập về nhà: Thực hành phân loại nguồn dữ liệu và khám phá đơn hàng D2C tại Coolmate

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S01_BTVN_M3_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Hiểu bản chất dữ liệu kinh doanh, phân biệt Data – Information – Insight, phân loại kiểu dữ liệu và vận dụng quy trình phân tích 5 bước)
- **Session:** Session 01 - Tổng quan về phân tích dữ liệu
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Coolmate** (thương hiệu thời trang nam bán trực tiếp đến người tiêu dùng (D2C)) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `coolmate_d2c_orders_survey.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`). Đội ngũ D2C của Coolmate đang tổng hợp dữ liệu đơn hàng kết hợp đánh giá khách hàng cả năm 2025 (`400` bản ghi, gồm cả dữ liệu có cấu trúc và ghi chú phi cấu trúc `Customer_Note`), nhưng các bộ phận đang tranh luận liệu đơn hủy/hoàn trả có đang làm sai lệch nhận định về doanh thu thực tế hay không. Tại vòng phân tích chuyên sâu (M3), nhóm nghiệp vụ cần bóc tách cơ cấu dữ liệu theo nhiều chiều Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`) để giải thích rõ điểm chênh lệch và nguyên nhân tác động đến hiệu quả kinh doanh.

## 3. Tình huống
Đóng vai **Chuyên viên Phân tích Dữ liệu Kinh doanh (Business Data Analyst)** tại **Coolmate**, bạn được giao xử lý trọn bộ dữ liệu `coolmate_d2c_orders_survey.csv` (400 bản ghi) trong phạm vi kiến thức *Tổng quan về phân tích dữ liệu*. Ở mức độ **M3**, yêu cầu đặt ra là đối chiếu đa chiều không có gợi ý từng bước để chẩn đoán nguyên nhân sai lệch hoặc chênh lệch hiệu suất bằng đúng nhóm công cụ của buổi học (mở tệp CSV trên Google Sheets, đóng băng dòng tiêu đề (Freeze), đọc nhanh thanh trạng thái Status Bar (SUM/COUNT/AVERAGE góc phải dưới), phân loại 4 kiểu dữ liệu (Text, Number, Date/Time, Boolean), phân biệt dữ liệu có cấu trúc/phi cấu trúc, xác định cách thức thu thập dữ liệu theo mục tiêu đầu ra và vận dụng quy trình phân tích 5 bước), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Coolmate.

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
2. **Thực hành phân loại dữ liệu và khám phá cấu trúc (không dùng công thức hàm):** Vận dụng quy trình phân tích 5 bước để xây dựng bộ câu hỏi phân tích đa chiều (`Quarter`, `Region`, `Sales_Channel`, `Product_Combo`, `Order_Status`) gắn với vấn đề đơn hủy/hoàn trả của Coolmate.
3. **Vận dụng quy trình 5 bước và chuyển hóa nhận định quản trị:** Phân tích mối liên hệ giữa dữ liệu định lượng (`Net_Revenue_VND`, `Customer_Rating_5`) và dữ liệu phi cấu trúc (`Customer_Note`), chỉ rõ rủi ro nếu báo cáo doanh thu gộp chung cả `68` đơn hủy/hoàn trả.

*Lưu ý quan trọng: Ở Session 01, sinh viên chỉ sử dụng thao tác giao diện nền tảng (mở CSV, đóng băng tiêu đề Freeze, chọn cột đọc thanh trạng thái Status Bar), tuyệt đối chưa cần viết công thức hàm trên Google Sheets.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **350 – 450 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` bảo toàn 400 dòng gốc của `coolmate_d2c_orders_survey.csv` và tab `02_Working` đã đóng băng dòng tiêu đề (`Freeze`), lập bảng phân loại 4 kiểu dữ liệu/nguồn dữ liệu và ghi lại bảng số liệu đọc từ `Status Bar` (không dùng công thức hàm).
  2. **Báo cáo kết quả theo từng nhiệm vụ (350 – 450 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Chẩn đoán nguyên nhân cho Coolmate:** Chỉ rõ nguyên nhân cốt lõi gây ra sự chênh lệch/sai lệch trong giai đoạn cả năm 2025 (Q1–Q4/2025) bằng chứng cứ số liệu từ `coolmate_d2c_orders_survey.csv`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `coolmate_d2c_orders_survey.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `coolmate_d2c_orders_survey.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Vận dụng quy trình phân tích 5 bước để phân rã bài toán và đánh giá độ đầy đủ dữ liệu (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Triển khai mạch lạc trọn vẹn 5 bước của quy trình phân tích dữ liệu, chuyển hóa đúng bài toán tại Coolmate thành bộ câu hỏi phân tích bám sát các chiều thực có (Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`)) và chỉ rõ phạm vi dữ liệu hiện có đã đáp ứng hay còn thiếu trường nào.
  - *Giỏi (2.8 – < 3.15 điểm):* Áp dụng đúng đủ 5 bước và xây dựng được bộ câu hỏi theo các chiều dữ liệu nhưng phần đánh giá trường dữ liệu còn thiếu chưa thật sắc nét.
  - *Khá (2.25 – < 2.8 điểm):* Trình bày đủ khung 5 bước nhưng câu hỏi phân tích còn chung chung, chưa gắn sát từng cột thực có trong `coolmate_d2c_orders_survey.csv`.
  - *Trung bình (1.75 – < 2.25 điểm):* Nhầm lẫn thứ tự các bước trong quy trình phân tích hoặc đặt câu hỏi dựa trên cột không tồn tại trong tệp dữ liệu.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không áp dụng quy trình 5 bước hoặc không gắn với bộ dữ liệu được giao.
- **Tiêu chí 3 — Phân tích nguyên nhân chênh lệch đa chiều có bằng chứng dữ liệu cho Coolmate (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Phân tích sắc nét theo nhiều chiều dữ liệu thực có (Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`)), tách bạch rõ số liệu mô tả với chẩn đoán nguyên nhân cốt lõi của sự chênh lệch/sai lệch tại Coolmate trong giai đoạn cả năm 2025 (Q1–Q4/2025), mọi lập luận đều có con số dẫn chứng trực tiếp từ `coolmate_d2c_orders_survey.csv`.
  - *Giỏi (2.4 – < 2.7 điểm):* Phân tích logic, chỉ ra được nguyên nhân chính có số liệu từ `coolmate_d2c_orders_survey.csv` nhưng chưa làm rõ hết mối tương tác giữa các chiều dữ liệu.
  - *Khá (1.95 – < 2.4 điểm):* Nêu đúng điểm chênh lệch nổi bật của Coolmate nhưng phần lý giải nguyên nhân còn thiên về mô tả bề mặt.
  - *Trung bình (1.5 – < 1.95 điểm):* Lập luận cảm tính, suy diễn nguyên nhân không có số liệu kiểm chứng từ `coolmate_d2c_orders_survey.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Phân tích mâu thuẫn với dữ liệu thực tế hoặc bỏ trống phần chẩn đoán nguyên nhân.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 350 – 450 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M3, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

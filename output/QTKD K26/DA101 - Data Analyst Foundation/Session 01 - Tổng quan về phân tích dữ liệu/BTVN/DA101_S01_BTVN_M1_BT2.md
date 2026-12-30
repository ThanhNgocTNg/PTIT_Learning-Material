# Bài tập về nhà: Thực hành phân loại nguồn dữ liệu và khám phá đơn hàng D2C tại Coolmate

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S01_BTVN_M1_BT2`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Hiểu bản chất dữ liệu kinh doanh, phân biệt Data – Information – Insight, phân loại kiểu dữ liệu và vận dụng quy trình phân tích 5 bước)
- **Session:** Session 01 - Tổng quan về phân tích dữ liệu
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**Coolmate** (thương hiệu thời trang nam bán trực tiếp đến người tiêu dùng (D2C)) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `coolmate_d2c_orders_survey.csv` quy mô **400 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Quý (`Quarter`), Khu vực (`Region`), Kênh bán hàng (`Sales_Channel`), Nhóm sản phẩm (`Product_Combo`) và Trạng thái đơn (`Order_Status`). Đội ngũ D2C của Coolmate đang tổng hợp dữ liệu đơn hàng kết hợp đánh giá khách hàng cả năm 2025 (`400` bản ghi, gồm cả dữ liệu có cấu trúc và ghi chú phi cấu trúc `Customer_Note`), nhưng các bộ phận đang tranh luận liệu đơn hủy/hoàn trả có đang làm sai lệch nhận định về doanh thu thực tế hay không. Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng (M1), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.

## 3. Tình huống
Đóng vai **Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)** tại **Coolmate**, bạn được giao xử lý trọn bộ dữ liệu `coolmate_d2c_orders_survey.csv` (400 bản ghi) trong phạm vi kiến thức *Tổng quan về phân tích dữ liệu*. Ở mức độ **M1**, yêu cầu đặt ra là thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng bằng đúng nhóm công cụ của buổi học (mở tệp CSV trên Google Sheets, đóng băng dòng tiêu đề (Freeze), đọc nhanh thanh trạng thái Status Bar (SUM/COUNT/AVERAGE góc phải dưới), phân loại 4 kiểu dữ liệu (Text, Number, Date/Time, Boolean), phân biệt dữ liệu có cấu trúc/phi cấu trúc, xác định cách thức thu thập dữ liệu theo mục tiêu đầu ra và vận dụng quy trình phân tích 5 bước), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của Coolmate.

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
2. **Thực hành phân loại dữ liệu và khám phá cấu trúc (không dùng công thức hàm):** Mở tệp `coolmate_d2c_orders_survey.csv`, cố định dòng tiêu đề (`Freeze`), phân loại chính xác 17 cột theo 4 kiểu dữ liệu (`Text`, `Number`, `Date/Time`, `Boolean`) và tách rõ nhóm cột dữ liệu có cấu trúc với cột dữ liệu phi cấu trúc (`Customer_Note`).
3. **Vận dụng quy trình 5 bước và chuyển hóa nhận định quản trị:** Chọn các cột số (`Quantity`, `Net_Revenue_VND`, `Customer_Rating_5`) đọc tổng/trung bình trên `Status Bar`, đối chiếu với chỉ số Control Totals của `332` đơn `Hoàn thành` ở Mục 4 để giải thích vì sao cần phân tách trạng thái đơn, đồng thời minh họa 01 chuỗi Data -> Information -> Insight.

*Lưu ý quan trọng: Ở Session 01, sinh viên chỉ sử dụng thao tác giao diện nền tảng (mở CSV, đóng băng tiêu đề Freeze, chọn cột đọc thanh trạng thái Status Bar), tuyệt đối chưa cần viết công thức hàm trên Google Sheets.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **200 – 300 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` bảo toàn 400 dòng gốc của `coolmate_d2c_orders_survey.csv` và tab `02_Working` đã đóng băng dòng tiêu đề (`Freeze`), lập bảng phân loại 4 kiểu dữ liệu/nguồn dữ liệu và ghi lại bảng số liệu đọc từ `Status Bar` (không dùng công thức hàm).
  2. **Báo cáo kết quả theo từng nhiệm vụ (200 – 300 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Diễn giải kết quả cơ bản cho Coolmate:** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn cả năm 2025 (Q1–Q4/2025) đúng yêu cầu Mục 5.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `coolmate_d2c_orders_survey.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 400 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 400 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `coolmate_d2c_orders_survey.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thao tác mở tệp, đóng băng tiêu đề, phân loại 4 kiểu dữ liệu và đọc Status Bar (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Đóng băng đúng dòng tiêu đề (`Freeze`), phân loại chính xác 100% các cột của `coolmate_d2c_orders_survey.csv` vào 4 kiểu dữ liệu (`Text`, `Number`, `Date/Time`, `Boolean`), tách đúng cột có cấu trúc/phi cấu trúc và đọc chuẩn tổng/trung bình trên `Status Bar` mà không cần viết công thức hàm.
  - *Giỏi (2.8 – < 3.15 điểm):* Đóng băng tiêu đề và đọc đúng các giá trị `Status Bar` trên `coolmate_d2c_orders_survey.csv` nhưng còn nhầm nhẹ kiểu dữ liệu của 1–2 cột phụ.
  - *Khá (2.25 – < 2.8 điểm):* Phân loại được đa số cột cơ bản nhưng chưa tách bạch rõ dữ liệu có cấu trúc với phi cấu trúc hoặc ghi thiếu chỉ số từ `Status Bar`.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ mở được tệp và phân loại sơ lược một vài cột, chưa đối chiếu số liệu từ `Status Bar`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không thực hiện thao tác cơ bản trên Google Sheets hoặc làm nhầm bộ dữ liệu được giao.
- **Tiêu chí 3 — Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho Coolmate (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Trình bày chính xác các con số đối soát khớp Control Totals của `coolmate_d2c_orders_survey.csv` trong giai đoạn cả năm 2025 (Q1–Q4/2025), diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.
  - *Giỏi (2.4 – < 2.7 điểm):* Đối soát đúng số liệu tổng của Coolmate và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.
  - *Khá (1.95 – < 2.4 điểm):* Nêu lại được số liệu tổng từ `coolmate_d2c_orders_survey.csv` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.
  - *Trung bình (1.5 – < 1.95 điểm):* Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `coolmate_d2c_orders_survey.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `coolmate_d2c_orders_survey.csv` hoặc bỏ trống phần diễn giải kết quả.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 200 – 300 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M1, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

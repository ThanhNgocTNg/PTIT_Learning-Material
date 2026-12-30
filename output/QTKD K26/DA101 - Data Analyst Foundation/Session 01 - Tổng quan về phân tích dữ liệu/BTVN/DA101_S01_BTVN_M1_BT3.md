# Bài tập về nhà: Thực hành khám phá nhật ký lô hàng thực phẩm tươi sống tại WinMart+

## 1. Thông tin bài tập
- **Mã bài tập:** `DA101_S01_BTVN_M1_BT3`
- **Học phần:** DA101 - Data Analyst Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Hiểu bản chất dữ liệu kinh doanh, phân biệt Data – Information – Insight, phân loại kiểu dữ liệu và vận dụng quy trình phân tích 5 bước)
- **Session:** Session 01 - Tổng quan về phân tích dữ liệu
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 40 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
**WinMart+** (chuỗi bán lẻ thực phẩm tươi sống và tiêu dùng nhanh) đang triển khai đợt rà soát dữ liệu vận hành giai đoạn **cả năm 2025 (Q1–Q4/2025)**. Hệ thống nội bộ xuất ra tệp dữ liệu `winmart_fresh_batch_logs.csv` quy mô **380 dòng × 17 cột**, phản ánh hoạt động thực tế theo các chiều Khu vực (`Region`), Mô hình cửa hàng (`Store_Format`), Ngành hàng tươi sống (`Fresh_Category`) và Trạng thái lô (`Batch_Status`). Bộ phận vận hành hàng tươi sống WinMart+ cần theo dõi `380` lô hàng nhập trong năm 2025 gồm Rau củ quả, Thịt tươi sống, Thủy hải sản và Thực phẩm chế biến sẵn. Hiện tượng hủy lô hỏng và hao hụt (`Spoilage_Qty_Kg`) ở các mặt hàng hạn dùng ngắn (`Shelf_Life_Days` 1–3 ngày) đang ảnh hưởng trực tiếp tới hiệu quả quầy hàng. Trong đợt kiểm tra bước đầu ở cấp độ tiếp nhận nền tảng (M1), bộ phận vận hành cần một bản tổng hợp chính xác các chỉ số đối soát cốt lõi trước khi triển khai các bước xử lý sâu hơn.

## 3. Tình huống
Đóng vai **Thực tập sinh Phân tích Dữ liệu (Data Analyst Intern)** tại **WinMart+**, bạn được giao xử lý trọn bộ dữ liệu `winmart_fresh_batch_logs.csv` (380 bản ghi) trong phạm vi kiến thức *Tổng quan về phân tích dữ liệu*. Ở mức độ **M1**, yêu cầu đặt ra là thực hiện tuần tự các thao tác nền tảng có hướng dẫn rõ ràng bằng đúng nhóm công cụ của buổi học (mở tệp CSV trên Google Sheets, đóng băng dòng tiêu đề (Freeze), đọc nhanh thanh trạng thái Status Bar (SUM/COUNT/AVERAGE góc phải dưới), phân loại 4 kiểu dữ liệu (Text, Number, Date/Time, Boolean), phân biệt dữ liệu có cấu trúc/phi cấu trúc, xác định cách thức thu thập dữ liệu theo mục tiêu đầu ra và vận dụng quy trình phân tích 5 bước), đảm bảo mọi con số trình bày trong báo cáo đều khớp tuyệt đối với bộ chỉ số đối soát chuẩn (Control Totals) và phản ánh đúng bối cảnh nghiệp vụ của WinMart+.

## 4. Dữ liệu / Thông tin đầu vào
- **Thư mục Dataset Google Drive (Session 01):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1e-Jrx4PMPvPcqle06f3IO2EBRBq8fmtP)
- **Tệp dữ liệu thực hành (Truy cập trực tiếp Google Sheets hoặc tải CSV gốc):**
  - **`winmart_fresh_batch_logs.csv`** *(380 dòng × 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1dxyTcbYxBIHkB7ob2Gul46nwgG40vYgfnGIFKDAdXLc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1QxibwqZhDEyr9n7bsUs4EQJBCqdZOHZm/view)
- **Từ điển dữ liệu & Quy tắc đối soát:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/19E8jxSxI8gcNpPqsJfdgTcFbug4hOf1A/view)

#### Bảng trích xuất mẫu `winmart_fresh_batch_logs.csv` (5/380 dòng đầu — hiển thị 9/17 cột tiêu biểu):
<div class="overflow-x-auto">

| Batch_ID | Receive_Date | Quarter | Region | Store_Format | Fresh_Category | Received_Qty_Kg | Spoilage_Qty_Kg | Batch_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WMB01-1001 | 2025-10-21 | Q4-2025 | Cần Thơ | WinMart+ Khu dân cư | Thực phẩm chế biến sẵn | 48.3 | 1.7 | Hoàn thành |
| WMB01-1002 | 2025-12-02 | Q4-2025 | Cần Thơ | WinMart+ Khu dân cư | Thịt tươi sống | 43.8 | 0.5 | Hoàn thành |
| WMB01-1003 | 2025-10-09 | Q4-2025 | Cần Thơ | WinMart Siêu thị | Rau củ quả | 48.6 | 1.3 | Hoàn thành |
| WMB01-1004 | 2025-11-04 | Q4-2025 | Hà Nội | WinMart+ Văn phòng | Thịt tươi sống | 38.1 | 0.6 | Hoàn thành |
| WMB01-1005 | 2025-05-28 | Q2-2025 | Đà Nẵng | WinMart+ Văn phòng | Thủy hải sản | 53.3 | 2.9 | Hoàn thành |

</div>

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **`winmart_fresh_batch_logs.csv`:** **380 dòng × 17 cột** nhật ký lô hàng sạch (`0` trùng lặp) cả năm 2025 (Q1–Q4/2025), gồm `320` lô `Hoàn thành`, `34` lô `Hủy lô hỏng`, `26` lô `Chuyển kho`.
  - Số lô `Hoàn thành` hợp lệ: **320** lô.
  - Tổng doanh thu thuần lô `Hoàn thành` (`Net_Revenue_VND`): **1.684.756.000 VNĐ**.
  - Tổng lợi nhuận gộp lô `Hoàn thành` (`Net_Revenue_VND - COGS_VND`): **367.009.000 VNĐ**.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. **Khởi tạo bảng tính và đối soát đầu vào:** Mở tệp `winmart_fresh_batch_logs.csv` trên Google Sheets từ liên kết ở Mục 4 (tạo bản sao cá nhân), đặt tab dữ liệu gốc là `01_Raw_Data` (380 dòng), đóng băng dòng tiêu đề (`Freeze`) và nhân bản sang tab `02_Working` để thao tác.
2. **Thực hành phân loại dữ liệu và khám phá cấu trúc (không dùng công thức hàm):** Mở tệp `winmart_fresh_batch_logs.csv`, cố định dòng tiêu đề (`Freeze`), phân loại 17 cột theo 4 kiểu dữ liệu chuẩn (`Text`, `Number`, `Date/Time`, `Boolean`) và xác định nhóm nguồn dữ liệu vận hành/kho bãi nội bộ.
3. **Vận dụng quy trình 5 bước và chuyển hóa nhận định quản trị:** Chọn các cột số (`Received_Qty_Kg`, `Sold_Qty_Kg`, `Spoilage_Qty_Kg`, `Net_Revenue_VND`) đọc nhanh `SUM`/`AVERAGE` trên `Status Bar`, đối chiếu với Control Totals của `320` lô `Hoàn thành` ở Mục 4 và minh họa 01 chuỗi Data -> Information -> Insight từ nhật ký lô hàng.

*Lưu ý quan trọng: Ở Session 01, sinh viên chỉ sử dụng thao tác giao diện nền tảng (mở CSV, đóng băng tiêu đề Freeze, chọn cột đọc thanh trạng thái Status Bar), tuyệt đối chưa cần viết công thức hàm trên Google Sheets.*

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo ngắn định dạng Markdown (dung lượng **200 – 300 từ**) đính kèm **liên kết tệp Google Sheets cá nhân** đã mở quyền xem (*Anyone with the link - Viewer*).
- **Cấu trúc sản phẩm bắt buộc:**
  1. **Tệp Google Sheets thực hành:** Có tab `01_Raw_Data` bảo toàn 380 dòng gốc của `winmart_fresh_batch_logs.csv` và tab `02_Working` đã đóng băng dòng tiêu đề (`Freeze`), lập bảng phân loại 4 kiểu dữ liệu/nguồn dữ liệu và ghi lại bảng số liệu đọc từ `Status Bar` (không dùng công thức hàm).
  2. **Báo cáo kết quả theo từng nhiệm vụ (200 – 300 từ):** Trình bày ngắn gọn bảng số liệu đối soát khớp Control Totals ở Mục 4 và kết quả thực hành theo đúng yêu cầu từng nhiệm vụ ở Mục 5.
  3. **Diễn giải kết quả cơ bản cho WinMart+:** Trình bày ngắn gọn ý nghĩa của các con số đối soát thực tế giai đoạn cả năm 2025 (Q1–Q4/2025) đúng yêu cầu Mục 5.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%), đánh giá theo 5 mức chất lượng chuẩn LMS:

- **Tiêu chí 1 — Tổ chức bảng tính Google Sheets và đối soát dữ liệu `winmart_fresh_batch_logs.csv` (25% - 2.5 điểm):**
  - *Xuất sắc (2.25 – 2.5 điểm):* Nhập đủ toàn bộ 380 dòng từ liên kết Google Drive, tách biệt rõ tab `01_Raw_Data` và các tab xử lý, đóng băng dòng tiêu đề và đối soát khớp 100% Control Totals ở Mục 4.
  - *Giỏi (2.0 – < 2.25 điểm):* Nhập đủ 380 dòng, tách tab đúng quy chuẩn và đối soát khớp số liệu tổng nhưng định dạng hiển thị số hoặc tiêu đề cột chưa thật đồng nhất.
  - *Khá (1.6 – < 2.0 điểm):* Dùng đúng bộ dữ liệu nhưng đặt tên tab chưa nhất quán hoặc thiếu bước kiểm tra đối chiếu số dòng ban đầu.
  - *Trung bình (1.25 – < 1.6 điểm):* Thao tác chỉnh sửa trực tiếp lên tab `01_Raw_Data` hoặc sao chép thiếu một phần bản ghi của `winmart_fresh_batch_logs.csv`.
  - *Yếu/Kém — Không đạt (< 1.25 điểm):* Không đính kèm liên kết Google Sheets mở quyền xem được hoặc làm nhầm tệp dữ liệu.
- **Tiêu chí 2 — Thao tác mở tệp, đóng băng tiêu đề, phân loại 4 kiểu dữ liệu và đọc Status Bar (35% - 3.5 điểm):**
  - *Xuất sắc (3.15 – 3.5 điểm):* Đóng băng đúng dòng tiêu đề (`Freeze`), phân loại chính xác 100% các cột của `winmart_fresh_batch_logs.csv` vào 4 kiểu dữ liệu (`Text`, `Number`, `Date/Time`, `Boolean`), tách đúng cột có cấu trúc/phi cấu trúc và đọc chuẩn tổng/trung bình trên `Status Bar` mà không cần viết công thức hàm.
  - *Giỏi (2.8 – < 3.15 điểm):* Đóng băng tiêu đề và đọc đúng các giá trị `Status Bar` trên `winmart_fresh_batch_logs.csv` nhưng còn nhầm nhẹ kiểu dữ liệu của 1–2 cột phụ.
  - *Khá (2.25 – < 2.8 điểm):* Phân loại được đa số cột cơ bản nhưng chưa tách bạch rõ dữ liệu có cấu trúc với phi cấu trúc hoặc ghi thiếu chỉ số từ `Status Bar`.
  - *Trung bình (1.75 – < 2.25 điểm):* Chỉ mở được tệp và phân loại sơ lược một vài cột, chưa đối chiếu số liệu từ `Status Bar`.
  - *Yếu/Kém — Không đạt (< 1.75 điểm):* Không thực hiện thao tác cơ bản trên Google Sheets hoặc làm nhầm bộ dữ liệu được giao.
- **Tiêu chí 3 — Đối soát kết quả nền tảng và diễn giải thông tin cơ bản cho WinMart+ (30% - 3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0 điểm):* Trình bày chính xác các con số đối soát khớp Control Totals của `winmart_fresh_batch_logs.csv` trong giai đoạn cả năm 2025 (Q1–Q4/2025), diễn giải rõ ràng kết quả cơ bản đúng yêu cầu M1 (như chuỗi Data – Information – Insight, chênh lệch trước – sau làm sạch hoặc bức tranh KPI 1 chiều) mà không suy diễn ngoài dữ liệu.
  - *Giỏi (2.4 – < 2.7 điểm):* Đối soát đúng số liệu tổng của WinMart+ và rút ra được ý nghĩa cơ bản nhưng cách diễn giải mối liên hệ với bối cảnh vận hành còn hơi ngắn gọn.
  - *Khá (1.95 – < 2.4 điểm):* Nêu lại được số liệu tổng từ `winmart_fresh_batch_logs.csv` nhưng phần giải thích ý nghĩa thực tế còn thiên về liệt kê cơ học.
  - *Trung bình (1.5 – < 1.95 điểm):* Diễn giải chung chung, ít trích dẫn con số cụ thể vừa đối soát từ `winmart_fresh_batch_logs.csv`.
  - *Yếu/Kém — Không đạt (< 1.5 điểm):* Kết luận mâu thuẫn với số liệu thực tế trong `winmart_fresh_batch_logs.csv` hoặc bỏ trống phần diễn giải kết quả.
- **Tiêu chí 4 — Trình bày báo cáo ngắn gọn và tuân thủ quy chuẩn bàn giao (10% - 1.0 điểm):**
  - *Xuất sắc (0.9 – 1.0 điểm):* Đạt chuẩn dung lượng 200 – 300 từ, bố cục mạch lạc theo đúng các nhiệm vụ của M1, văn phong học thuật chuẩn mực và không chứa lỗi trình bày.
  - *Giỏi (0.8 – < 0.9 điểm):* Đủ nội dung các phần yêu cầu, trình bày rõ ràng nhưng vượt hoặc hụt nhẹ dưới 15% dung lượng từ khuyến nghị.
  - *Khá (0.65 – < 0.8 điểm):* Đủ ý chính nhưng trình bày bảng tóm tắt chưa đồng nhất hoặc còn vài lỗi diễn đạt nhỏ.
  - *Trung bình (0.5 – < 0.65 điểm):* Báo cáo sơ sài, thiếu phân mục rõ ràng cho từng nhiệm vụ.
  - *Yếu/Kém — Không đạt (< 0.5 điểm):* Nộp bài thiếu nghiêm túc, sao chép rập khuôn hoặc vi phạm quy định nộp bài.

# Bài tập về nhà: So sánh hiệu quả dự báo giữa Trung bình trượt có trọng số WMA và Làm trơn hàm mũ đơn giản tại WinCommerce

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S10_BTVN_M2_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 10 - Tư duy xây dựng Predictive & Decision Support Agent
- **Mức độ:** Mức 2: Phân tích (PT - Trung bình)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại WinCommerce, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Phân tích Dự báo (Forecasting Analyst) tại WinCommerce.
- **Tình huống phát sinh:** Phương pháp trung bình trượt đơn giản gán trọng số như nhau cho mọi tuần quá khứ nên phản ứng chậm khi nhu cầu bán lẻ WinCommerce bắt đầu có xu hướng tăng.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 10):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1aS3LIiNnk6pIiuXLvnAUuJdAcuq6amg4)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`wincommerce_seasonal_sales_series.csv`** *(416 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1qi7HpO7w80dRR4twsGpJZB7NbmruR_O9XbQYeuvT0Vw/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1s_HkD4dqLay1U4qQnOwfHKXANyzismX2/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1C4CQ0UvpCPx8VUlOU4-6zBv2laiHDvic/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `wincommerce_seasonal_sales_series.csv` (5/416 dòng đầu)
| week_id | start_date | category_name | actual_sales_volume | price_index | is_holiday_week | promotional_discount_pct | week_seq |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| W2024_01 | 2023-10-01 | Thuc pham tuoi song | 5,350 | 99.3 | 0 | 0 | 1 |
| W2024_01 | 2023-10-01 | Thuc pham tuoi song | 3,885 | 99.6 | 0 | 0 | 1 |
| W2024_01 | 2023-10-01 | Thuc pham che bien | 4,556 | 100 | 0 | 0 | 1 |
| W2024_01 | 2023-10-01 | Thuc pham che bien | 3,468 | 101.5 | 0 | 0 | 1 |
| W2024_01 | 2023-10-01 | Hoa my pham & Cham soc nha | 2,583 | 100.3 | 0 | 0 | 1 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `wincommerce_seasonal_sales_series.csv` (416 dòng / 52 tuần):**
  - Tổng sản lượng tiêu thụ toàn chuỗi (`SUM(actual_sales_volume)`): **1,524,294 đơn vị**
  - Sản lượng trung bình tuần lễ/Tết (`is_holiday_week == 1`): **3,781.8 đơn vị/dòng** vs tuần thường (`is_holiday_week == 0`): **3,645.9 đơn vị/dòng**
- **Tệp `wincommerce_pos_daily_demand.csv` (365 ngày):**
  - Số dòng hợp lệ: **360 ngày** *(5 ngày khuyết `daily_units_sold` cần nội suy làm sạch)*
  - Tổng sản lượng bán của 360 ngày hợp lệ: **126,800 đơn vị**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `wincommerce_seasonal_sales_series.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`week_id, start_date, category_name, actual_sales_volume, price_index, is_holiday_week, promotional_discount_pct`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Triển khai đồng thời trong Python Sandbox 2 kỹ thuật dự báo trên `wincommerce_seasonal_sales_series.csv`: Trung bình trượt có trọng số `WMA(3)` (trọng số 0.5, 0.3, 0.2 cho 3 tuần gần nhất) và Làm trơn hàm mũ `SES` với 2 mức tham số `alpha = 0.3` và `alpha = 0.6`; đánh giá bằng đầy đủ 3 chỉ số `MAE`, `RMSE`, `MAPE` và đối chiếu với chuẩn `Naive Baseline`.
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý WinCommerce.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 500 - 650 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho WinCommerce.
- **Sản phẩm kỹ thuật đặc thù của bài:** Bảng so sánh hiệu năng dự báo (`MAE`, `RMSE`, `MAPE`) của `Naive`, `WMA(3)`, `SES(0.3)` và `SES(0.6)` kèm kết luận mô hình vượt chuẩn Naive.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S10_BTVN_M2_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `wincommerce_seasonal_sales_series.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bảng so sánh hiệu năng dự báo (`MAE`, `RMSE`, `MAPE`) của `Naive`, `WMA(3)`, `SES(0.3)` và `SES(0.6)` kèm kết luận mô hình vượt chuẩn Naive. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại WinCommerce, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (500 - 650 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S10_BTVN_M2_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

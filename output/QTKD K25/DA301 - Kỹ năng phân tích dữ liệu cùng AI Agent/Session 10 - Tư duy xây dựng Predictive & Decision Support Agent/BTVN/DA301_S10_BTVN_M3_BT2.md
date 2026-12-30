# Bài tập về nhà: Bóc tách thành phần Xu hướng - Mùa vụ và thực hiện kiểm định Backtesting chuẩn cho chuỗi WinCommerce

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S10_BTVN_M3_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 10 - Tư duy xây dựng Predictive & Decision Support Agent
- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC - Khá)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại WinCommerce, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Phân tích Dự báo Cao cấp (Senior Forecasting Analyst) tại WinCommerce.
- **Tình huống phát sinh:** Để đánh giá trung thực độ chính xác dự báo trước khi áp dụng cho hơn 3.500 điểm bán WinMart/WinMart+, phòng dữ liệu bắt buộc áp dụng kiểm định trên tập giữ lại (Hold-out Backtesting) thay vì chỉ đo sai số trên dữ liệu huấn luyện.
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
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `wincommerce_seasonal_sales_series.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`week_id, start_date, category_name, actual_sales_volume, price_index, is_holiday_week, promotional_discount_pct`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ chuyên sâu trên `wincommerce_seasonal_sales_series.csv`: (1) Chia dữ liệu chuỗi thời gian theo đúng thứ tự thời gian thành tập Huấn luyện (75% tuần đầu) và tập Kiểm thử Hold-out (25% tuần cuối); (2) Bóc tách xu hướng tuyến tính (Trend) và chỉ số mùa vụ theo chu kỳ tháng/tuần lễ (Seasonal Index); (3) Chạy so sánh 3 mô hình trên tập Hold-out (Naive, Exponential Smoothing, Linear Regression có biến khuyến mãi & ngày lễ) bằng `MAE`, `RMSE`, `MAPE`; (4) Phân tích lý do vì sao `RMSE` phạt nặng các tuần lễ hơn `MAE`.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại WinCommerce (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo WinCommerce, nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 600 - 750 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho WinCommerce.
- **Sản phẩm kỹ thuật đặc thù của bài:** Báo cáo Backtesting trên tập Hold-out kèm bảng chỉ số `MAE/RMSE/MAPE` và lựa chọn mô hình tối ưu cho từng ngành hàng.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S10_BTVN_M3_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `wincommerce_seasonal_sales_series.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Báo cáo Backtesting trên tập Hold-out kèm bảng chỉ số `MAE/RMSE/MAPE` và lựa chọn mô hình tối ưu cho từng ngành hàng. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại WinCommerce, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (600 - 750 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S10_BTVN_M3_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

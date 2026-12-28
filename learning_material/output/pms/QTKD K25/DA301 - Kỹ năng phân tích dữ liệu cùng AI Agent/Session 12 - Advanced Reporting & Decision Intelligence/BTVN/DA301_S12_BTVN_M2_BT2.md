# Bài tập về nhà: Phân tích chênh lệch kế hoạch và đóng góp lợi nhuận gộp theo từng dòng sản phẩm trang sức PNJ

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S12_BTVN_M2_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 12 - Advanced Reporting & Decision Intelligence
- **Mức độ:** Mức 2: Phân tích (PT - Trung bình)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại PNJ, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Phân tích Kinh doanh (BI Business Analyst) tại PNJ.
- **Tình huống phát sinh:** Các dòng sản phẩm của PNJ (`product_line`: Vàng trang sức Ý, Kim cương, Vàng miếng...) có quy mô doanh thu và biên lợi nhuận gộp rất chênh lệch, đòi hỏi báo cáo quản trị phải thể hiện rõ sự khác biệt giữa tăng trưởng doanh thu và tăng trưởng lợi nhuận.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 12):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/17oR-vCMRrMRGaHEq6XSVWNr930jCuqyd)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`pnj_executive_kpi_snapshot.csv`** *(60 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1mL0gewRfhSFihaSDjGxayCSGgh_N2TE5Nf4NrHO5qTg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1lvgEeA_aOdZiw15zUpGDmSX180Y1zzSK/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1BrzIkbENZy3KXHkOhKd09y7aJciyMZpb/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `pnj_executive_kpi_snapshot.csv` (5/60 dòng đầu)
| region_code | sales_channel | product_line | revenue_actual_bil | revenue_budget_bil | gross_profit_bil | vip_customer_count | month_period |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mien Bac | Retail_Stores | Vang Tai Chinh | 38.65 | 35.99 | 1.4339 | 1,187 | 2024-10 |
| Mien Bac | Retail_Stores | Trang Suc Vang | 21.34 | 22.12 | 6.1118 | 886 | 2024-10 |
| Mien Bac | Retail_Stores | Da Quy & Kim Cuong | 28.04 | 26.57 | 6.1295 | 1,160 | 2024-10 |
| Mien Bac | Retail_Stores | PNJSilver | 59.38 | 59.78 | 13.6396 | 2,316 | 2024-10 |
| Mien Bac | TT_ThuongMai | Vang Tai Chinh | 44.08 | 44.04 | 1.1461 | 1,605 | 2024-10 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `pnj_executive_kpi_snapshot.csv` (60 dòng):**
  - Tổng Doanh thu kế hoạch (`SUM(revenue_budget_bil)`): **2,451.88 tỷ VNĐ**
  - Tổng Doanh thu thực tế (`SUM(revenue_actual_bil)`): **2,446.70 tỷ VNĐ**
  - Tổng Lợi nhuận gộp thực tế (`SUM(gross_profit_bil)`): **461.88 tỷ VNĐ**
  - Tổng lượng khách hàng VIP (`SUM(vip_customer_count)`): **88,376 khách hàng**
- **Tệp `pnj_store_sales.csv` (420 giao dịch):**
  - Tổng Doanh thu thuần (`SUM(net_revenue_vnd)`): **5,990,141,295 VNĐ**
  - Tổng Lợi nhuận gộp (`SUM(gross_profit_vnd)`): **1,456,098,306 VNĐ**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `pnj_executive_kpi_snapshot.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`region_code, sales_channel, product_line, revenue_actual_bil, revenue_budget_bil, gross_profit_bil, vip_customer_count`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Nhóm `pnj_executive_kpi_snapshot.csv` theo `product_line` trong Sandbox; tính `Revenue_Variance_Bil = revenue_actual_bil - revenue_budget_bil`, tỷ trọng doanh thu, tỷ trọng lợi nhuận gộp, `Gross_Margin_%` và số lượng khách VIP `vip_customer_count`; phân tích vì sao dòng doanh thu lớn nhất chưa chắc là dòng đóng góp lợi nhuận gộp lớn nhất.
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý PNJ.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 500 - 650 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho PNJ.
- **Sản phẩm kỹ thuật đặc thù của bài:** Bảng đối chiếu tỷ trọng Doanh thu vs Lợi nhuận gộp theo `product_line` kèm 02 nhận định quản trị sắc bén.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S12_BTVN_M2_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `pnj_executive_kpi_snapshot.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bảng đối chiếu tỷ trọng Doanh thu vs Lợi nhuận gộp theo `product_line` kèm 02 nhận định quản trị sắc bén. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại PNJ, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (500 - 650 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S12_BTVN_M2_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

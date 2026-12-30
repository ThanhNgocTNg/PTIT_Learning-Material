# Bài tập về nhà: Xây dựng câu chuyện dữ liệu 4 nhịp (4-Arc Data Storytelling) giải bài toán hiệu suất kênh bán hàng PNJ

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S12_BTVN_M3_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 12 - Advanced Reporting & Decision Intelligence
- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC - Khá)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại PNJ, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Data Storytelling Cao cấp (Senior BI Analyst) tại PNJ.
- **Tình huống phát sinh:** Ban điều hành PNJ cần một bản tường thuật dữ liệu thuyết phục để quyết định phân bổ lại ngân sách truyền thông và chăm sóc khách hàng VIP giữa các kênh (`TT_ThuongMai`, Cửa hàng độc lập, Online).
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
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `pnj_executive_kpi_snapshot.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`region_code, sales_channel, product_line, revenue_actual_bil, revenue_budget_bil, gross_profit_bil, vip_customer_count`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ chuyên sâu trên `pnj_executive_kpi_snapshot.csv`: (1) Chạy phân tích đa chiều `sales_channel x product_line` trong Sandbox đo lường `Budget_Achievement_%`, `Gross_Margin_%` và mật độ `vip_customer_count`; (2) Xây dựng câu chuyện dữ liệu đầy đủ 4 nhịp chuẩn (Bối cảnh & Mục tiêu -> Xung đột số liệu/Khoảng cách kế hoạch -> Bằng chứng nguyên nhân gốc rễ -> Quyết sách & Lộ trình hành động); (3) Đề xuất loại biểu đồ trực quan phù hợp nhất cho từng nhịp kèm giải thích lựa chọn; (4) Lượng hóa tác động lợi nhuận gộp dự kiến nếu thu hẹp 50% khoảng cách hụt kế hoạch tại kênh yếu nhất.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại PNJ (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo PNJ, nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 600 - 750 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho PNJ.
- **Sản phẩm kỹ thuật đặc thù của bài:** Bản Data Storytelling 4 nhịp hoàn chỉnh kèm đặc tả biểu đồ minh họa và dự toán tác động lợi nhuận gộp.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S12_BTVN_M3_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `pnj_executive_kpi_snapshot.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bản Data Storytelling 4 nhịp hoàn chỉnh kèm đặc tả biểu đồ minh họa và dự toán tác động lợi nhuận gộp. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại PNJ, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (600 - 750 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S12_BTVN_M3_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

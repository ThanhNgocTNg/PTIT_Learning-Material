# Bài tập về nhà: Milestone 1 - Thiết kế cấu trúc bảng chỉ số quản trị 3 cấp độ (Vận hành, Chiến thuật, Chiến lược)

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Thiết kế Automated BI Reporting Workflow và Data Storytelling vào giải quyết bài toán kinh doanh cụ thể tại doanh nghiệp PNJ.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác 100% của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại doanh nghiệp PNJ, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn 1 của dự án nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 12):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/17oR-vCMRrMRGaHEq6XSVWNr930jCuqyd)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`pnj_store_sales.csv`** *(420 dòng, 19 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1DgKIgD9zPAunD4bOqCbm6X5HANyp0-BEF3LSxm7KtVo/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/119OoRDfJB2J2EBNGwg8KPj4bm47sofu8/view)
  - **`pnj_product_margins.csv`** *(20 dòng, 5 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1jn7pG0IocdbQ1ffCWA8MD7DF7mTLI1esOmADBSmLnzM/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/14fPsZV7SSpf9y-LE9-tfwydkdBngwcec/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1BrzIkbENZy3KXHkOhKd09y7aJciyMZpb/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `pnj_store_sales.csv` (5/420 dòng đầu)
| transaction_id | store_id | channel | transaction_date | product_line | product_name | metal_weight_chi | labor_fee_vnd |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PNJ_TX_10001 | PNJ_STR_021 | B2B_Wholesale | 2024-10-24 | PL_GOLD_24K | Vang Mieng & Nhan Tron Tron 24K | 0.61 | 0 |
| PNJ_TX_10002 | PNJ_STR_003 | Mall_Store | 2024-10-07 | PL_SILVER | Trang Suc Bac PNJSilver | 0 | 1,500,000 |
| PNJ_TX_10003 | PNJ_STR_017 | Online_Ecom | 2024-10-08 | PL_SILVER | Trang Suc Bac PNJSilver | 0 | 250,000 |
| PNJ_TX_10004 | PNJ_STR_019 | Street_Store | 2024-10-11 | PL_JEWEL_14K | Trang Suc Vang 14K Thoi Trang | 4.14 | 250,000 |
| PNJ_TX_10005 | PNJ_STR_005 | Flagship_Store | 2024-10-26 | PL_JEWEL_18K | Trang Suc Vang 18K Y & Kim Cuong | 4.81 | 800,000 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `pnj_product_margins.csv` (5/20 dòng đầu)
| Product_Line_Code | Product_Line_Name | Category_Group | Target_Gross_Margin_Pct | Avg_Ticket_VND |
| :--- | :--- | :--- | :--- | :--- |
| PL_GOLD_24K | Vang Mieng & Nhan Tron Tron 24K | Vang Tai Chinh | 1.8 | 8,200,000 |
| PL_JEWEL_18K | Trang Suc Vang 18K Y & Kim Cuong | Trang Suc Cao Cap | 28.5 | 18,500,000 |
| PL_JEWEL_14K | Trang Suc Vang 14K Thoi Trang | Trang Suc Pho Thong | 34 | 9,200,000 |
| PL_DIAMOND | Kim Cuong Roi & Da Quy GIA | Da Quy & Kim Cuong | 22 | 45,000,000 |
| PL_SILVER | Trang Suc Bac PNJSilver | Trang Suc Bac | 45 | 850,000 |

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
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (15 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone 1 (30 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Thiết kế cấu trúc bảng chỉ số quản trị 3 cấp độ (Vận hành, Chiến thuật, Chiến lược).
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (15 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành PNJ, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp dữ liệu đầu ra đã được làm sạch hoặc bảng chỉ số tổng hợp (định dạng CSV hoặc Excel) nếu bài thực hành có yêu cầu xuất bản dữ liệu.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S12_BTVN_M1_BT1_[MãSinhViên]`.
- Nén thư mục thành tệp định dạng `.zip` và tải lên đúng vị trí quy định trên cổng hệ thống học tập LMS trước hạn chót được thông báo.
- Đảm bảo quyền truy cập tệp ở chế độ công khai để giảng viên và trợ giảng có thể tải về chấm điểm thuận tiện.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1 - Mức độ hoàn thành quy trình kỹ thuật và độ chính xác số liệu (Đánh giá tối đa 4.0 điểm):
  - Tiếp nhận và xử lý đầy đủ các trường dữ liệu theo đúng yêu cầu đề bài (1.0 điểm).
  - Kết quả tính toán các chỉ số thống kê, bảng số liệu và biểu đồ hoàn toàn chính xác, không có sai số số học (2.0 điểm).
  - Thao tác công cụ mượt mà, lưu vết đầy đủ các bước thực hiện trong báo cáo (1.0 điểm).
- Tiêu chí 2 - Độ sâu sắc của nhận định kinh doanh và chất lượng khuyến nghị (Đánh giá tối đa 4.0 điểm):
  - Nhận định chỉ ra đúng bản chất nguyên nhân, dựa trên bằng chứng dữ liệu xác thực, không suy diễn cảm tính (2.0 điểm).
  - Đề xuất được giải pháp hành động khả thi, phù hợp với bối cảnh kinh doanh thực tế của doanh nghiệp (2.0 điểm).
- Tiêu chí 3 - Kỹ năng trình bày và tính chuyên nghiệp của hồ sơ nộp bài (Đánh giá tối đa 2.0 điểm):
  - Báo cáo có bố cục mạch lạc, văn phong chuẩn mực kinh doanh, không lỗi chính tả (1.0 điểm).
  - Đặt tên tệp đúng quy cách, đóng gói sản phẩm ngăn nắp và nộp bài đúng hạn quy định (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

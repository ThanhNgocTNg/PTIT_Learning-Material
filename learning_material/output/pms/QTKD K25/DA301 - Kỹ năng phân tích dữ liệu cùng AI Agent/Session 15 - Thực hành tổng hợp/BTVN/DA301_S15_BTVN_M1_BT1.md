# Bài tập về nhà: Milestone 1 - Rà soát và hoàn thiện hồ sơ kiến trúc giải pháp phân tích dữ liệu toàn diện

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Hoàn thiện hồ sơ năng lực và báo cáo dự án phân tích dữ liệu tốt nghiệp vào giải quyết bài toán kinh doanh cụ thể tại doanh nghiệp Tập đoàn Masan.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác 100% của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại doanh nghiệp Tập đoàn Masan, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn 1 của dự án nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 15):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1B3wIl2pyv7Jus0lHZWJPfPh8xds2zLEv)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`masan_consumer_ecosystem.csv`** *(350 dòng, 14 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/17oHy34do7gQvir68tLkLSwR2JrI6s1Iy_WtoyuB7RF4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1pT9QB34fetmPjL4h1nS42nNaO3jotB_J/view)
  - **`masan_synergy_metrics.csv`** *(40 dòng, 10 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Lu13A_1DqQXUajLiXmODATDd_h75H2vpJsjZ19gg7LU/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1kgHokVhENf4davM-ZYqM28dn03Met-Cl/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1wjEPpjtBW3OxgajvWZiGTCtPvUJO5TNw/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `masan_consumer_ecosystem.csv` (5/350 dòng đầu)
| order_id | order_date | region | store_type | is_win_member | consumer_brand | has_masan_consumer_item | cross_sell_bundle_id |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MSN_ECO_1001 | 2024-11-28 | Mien Trung | WinMart_Supermarket | 1 | Chinsu_Condiments | 1 | CS_01 |
| MSN_ECO_1002 | 2024-09-01 | Mien Nam | WinMart_Plus | 1 | PhucLong_Tea | 0 | CS_02 |
| MSN_ECO_1003 | 2024-11-25 | Mien Tay | WinMart_Supermarket | 1 | Vinacafe_Coffee | 0 | CS_02 |
| MSN_ECO_1004 | 2024-08-07 | Mien Bac | WinMart_Plus | 1 | Vinacafe_Coffee | 1 | NONE |
| MSN_ECO_1005 | 2024-08-04 | Mien Trung | WinMart_Plus | 1 | VinhHao_MineralWater | 1 | CS_02 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `masan_synergy_metrics.csv` (5/40 dòng đầu)
| synergy_id | region | retail_channel | ecosystem_partner | synergy_mechanism | standalone_baseline_mil | synergy_actual_revenue_mil | revenue_uplift_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SYN_001 | Mien Bac | WinMart_Plus | Masan_Consumer_Chinsu | Cross_Sell_Combo | 1,206.49 | 1,313.87 | 8.9 |
| SYN_002 | Mien Bac | WinMart_Plus | Masan_MEATLife_MEATDeli | Fresh_Traffic_Driver | 1,325.86 | 1,582.15 | 19.33 |
| SYN_003 | Mien Bac | WinMart_Supermarket | PhucLong_Kiosk | Shop_In_Shop_Synergy | 938.96 | 1,023.28 | 8.98 |
| SYN_004 | Mien Bac | WinMart_Supermarket | Masan_Consumer_Omachi | Endcap_Promo_Bundle | 452.64 | 505.51 | 11.68 |
| SYN_005 | Mien Bac | WIN_Membership_App | Techcombank_Cashless | Payment_Loyalty_Synergy | 691.14 | 815.06 | 17.93 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `masan_consumer_ecosystem.csv` (350 giỏ hàng):**
  - Tổng doanh thu thanh toán (`SUM(total_checkout_vnd)`): **56,299,860 VNĐ**
  - Giá trị giỏ hàng trung bình (AOV) của Hội viên WIN (`is_win_member == 1`, 220 đơn): **185,000 VNĐ/đơn** vs Khách vãng lai (`is_win_member == 0`, 130 đơn): **120,000 VNĐ/đơn** *(cao hơn **+54.2%**)*
  - Tỷ lệ giỏ hàng có chứa sản phẩm Masan Consumer (`MEAN(has_masan_consumer_item)`): **74.9%**
- **Tệp `masan_capstone_stress_test_sales.csv` (480 bản ghi):**
  - Số bản ghi hợp lệ (`error_flag == 0`): **466 / 480 dòng** *(14 bản ghi bẫy lỗi `error_flag != 0` cần tách vào nhật ký cách ly)*
  - Tổng doanh thu gộp tập sạch (`SUM(gross_revenue_vnd)` của 466 dòng hợp lệ `error_flag == 0`): **198,387,356,248 VNĐ**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (15 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone 1 (30 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Rà soát và hoàn thiện hồ sơ kiến trúc giải pháp phân tích dữ liệu toàn diện.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (15 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Tập đoàn Masan, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp dữ liệu đầu ra đã được làm sạch hoặc bảng chỉ số tổng hợp (định dạng CSV hoặc Excel) nếu bài thực hành có yêu cầu xuất bản dữ liệu.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S15_BTVN_M1_BT1_[MãSinhViên]`.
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

# Bài tập về nhà: Thiết kế khung năng lực vận hành trung tâm xuất sắc AI Analytics (CoE) và lộ trình nhân rộng toàn Tập đoàn Masan

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S15_BTVN_M5_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 15 - Thực hành tổng hợp
- **Mức độ:** Mức 5: Thiết kế (TK - Xuất sắc)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Tập đoàn Masan, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Kiến trúc sư Chiến lược AI & Dữ liệu (Enterprise Data Strategy Architect) tại Tập đoàn Masan.
- **Tình huống phát sinh:** Sau khi đồ án Capstone vượt qua vòng kiểm thử áp lực thành công, Ban Tổng Giám đốc Tập đoàn Masan yêu cầu một bản lộ trình chiến lược 12 tháng để thiết lập Trung tâm Xuất sắc Phân tích Dữ liệu cùng AI Agent (Agentic Analytics CoE) dùng chung cho cả 4 công ty thành viên.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 15):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1B3wIl2pyv7Jus0lHZWJPfPh8xds2zLEv)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`masan_capstone_stress_test_sales.csv`** *(480 dòng, 16 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1bWOTqHoG5UDtXzuJoh1339wJLSY_wyMFs0B3hOfW_YE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1gqJIo7f_LoVEx_IWh_JbNf3t9K_meaLP/view)
  - **`masan_capstone_inventory_finance.csv`** *(20 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1VGEZuSmGO_pjJ4TgqjpFj-MBNOmgJkASTZD9T7kvCm8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1FJxaq1yjb5m4BuVM6MB4-jMtFQfa962S/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1wjEPpjtBW3OxgajvWZiGTCtPvUJO5TNw/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `masan_capstone_stress_test_sales.csv` (5/480 dòng đầu)
| stress_test_id | business_unit | store_or_hub_id | transaction_timestamp | gross_revenue_vnd | cogs_vnd | logistics_cost_vnd | error_flag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| STRESS_10001 | BU_PHUCLONG | MSN_LOC_001 | 2024-10-13 12:00:00 | 372,654,788 | 141,608,819 | 21,613,978 | 0 |
| STRESS_10002 | BU_OMACHI | MSN_LOC_002 | 2024-10-07 12:00:00 | 408,828,029 | 256,089,876 | 23,712,026 | 0 |
| STRESS_10003 | BU_OMACHI | MSN_LOC_003 | 2024-10-08 12:00:00 | 234,435,244 | 160,447,480 | 13,597,244 | 0 |
| STRESS_10004 | BU_PHUCLONG | MSN_LOC_004 | 2024-10-03 12:00:00 | 268,425,046 | 102,001,517 | 15,568,653 | 0 |
| STRESS_10005 | BU_WINMART_PLUS | MSN_LOC_005 | 2024-10-28 12:00:00 | 268,171,036 | 220,114,785 | 15,553,920 | 0 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `masan_capstone_inventory_finance.csv` (5/20 dòng đầu)
| business_unit | working_capital_bil | inventory_turnover | cash_flow_from_ops_bil | gross_margin_target_pct | unit_name |
| :--- | :--- | :--- | :--- | :--- | :--- |
| BU_CHINSU | 850 | 12.5 | 1,250 | 48.5 | Masan Consumer - Gia vi Chinsu Nam Ngu |
| BU_OMACHI | 620 | 14.8 | 890 | 42 | Masan Consumer - Mi Omachi & Kokomi |
| BU_VINACAFE | 380 | 9.2 | 450 | 38.5 | Vinacafe Bien Hoa & Wake-up 247 |
| BU_MEATDELI | 450 | 28 | 310 | 26 | Masan MEATLife - Thit mat MEATDeli |
| BU_WINMART | 1,850 | 8.5 | 950 | 22.5 | WinCommerce - Chuoi Sieu thi WinMart |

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
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `masan_capstone_stress_test_sales.csv, masan_capstone_inventory_finance.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`stress_test_id, business_unit, store_or_hub_id, transaction_timestamp, gross_revenue_vnd, cogs_vnd, logistics_cost_vnd, error_flag | business_unit, working_capital_bil, inventory_turnover, cash_flow_from_ops_bil, gross_margin_target_pct`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ thiết kế: (1) Đánh giá mức độ ưu tiên triển khai giữa 4 đơn vị thành viên dựa trên bằng chứng định lượng từ `masan_capstone_stress_test_sales.csv` và `masan_capstone_inventory_finance.csv` (quy mô doanh thu, khoảng cách biên lãi mục tiêu, mức độ lỗi dữ liệu); (2) Thiết kế mô hình tổ chức và phân vai vận hành CoE (Data Governance, Analytics Skill Builders, Business Validators); (3) Xây dựng bộ tiêu chuẩn kiểm toán bắt buộc cho mọi AI Agent đưa vào sản xuất (Read-only Guard, Deterministic Sandbox, 3D Framework, Idempotency); (4) Lập lộ trình triển khai 4 quý kèm mục tiêu KPI và ROI tổng thể cho Tập đoàn Masan.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Tập đoàn Masan (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Tập đoàn Masan, nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 700 - 850 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Tập đoàn Masan.
- **Sản phẩm kỹ thuật đặc thù của bài:** Bản thiết kế mô hình Agentic Analytics CoE, bảng xếp hạng ưu tiên 4 đơn vị và Lộ trình chuyển đổi 12 tháng cho Masan.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S15_BTVN_M5_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `masan_capstone_stress_test_sales.csv, masan_capstone_inventory_finance.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bản thiết kế mô hình Agentic Analytics CoE, bảng xếp hạng ưu tiên 4 đơn vị và Lộ trình chuyển đổi 12 tháng cho Masan. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Tập đoàn Masan, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (700 - 850 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S15_BTVN_M5_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

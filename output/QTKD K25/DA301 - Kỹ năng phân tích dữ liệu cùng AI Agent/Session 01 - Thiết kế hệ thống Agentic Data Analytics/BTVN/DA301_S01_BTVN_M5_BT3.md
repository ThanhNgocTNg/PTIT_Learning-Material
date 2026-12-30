# Bài tập về nhà: Thiết kế hệ thống phân quyền truy cập dữ liệu và cổng kiểm duyệt Human-in-the-loop đa cấp cho Thế Giới Di Động

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S01_BTVN_M5_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 01 - Thiết kế hệ thống Agentic Data Analytics
- **Mức độ:** Mức 5: Thiết kế (TK - Xuất sắc)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Thế Giới Di Động (MWG), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Kiến trúc sư Quản trị AI & Dữ liệu (AI Data Governance Architect) tại Thế Giới Di Động (MWG).
- **Tình huống phát sinh:** Khi Thế Giới Di Động cấp quyền sử dụng Data Analytics Agent cho 3 nhóm người dùng (Cửa hàng trưởng, Giám đốc Miền, Ban Tổng Giám đốc), doanh nghiệp cần kiến trúc phân vùng dữ liệu và cơ chế phê duyệt nhiều tầng để phòng ngừa rò rỉ dữ liệu và quyết định tự động vượt thẩm quyền.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 01):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1-dbLwP4hvM1S85FBWpUQfJdtpfHJ6C28)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`mwg_manual_reporting_workflow.csv`** *(40 dòng, 8 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1KmGZpVxNsGMUaD_9DeQFkjl7OeVKK25iqy2apPBIuMQ/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1DBJc6UIQa0CStk1wBSr4b-1FqIAR4DKj/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1xobGWB0ZsMlssohHjwbMfSZAQG8yXLRc/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu hiệu suất vận hành chi nhánh (`mwg_manual_reporting_workflow.csv`)
| store_id | store_name | region | category | target_revenue_mil | actual_revenue_mil | units_sold | stockout_rate_pct |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| ST_001 | MWG Chi nhanh 1 | Mien Trung | Laptop | 535.0 | 476.0 | 95 | 3.7% |
| ST_002 | MWG Chi nhanh 2 | Mien Nam | Phu kien | 570.0 | 530.0 | 106 | 4.9% |
| ST_003 | MWG Chi nhanh 3 | Tay Nguyen | Dien gia dung | 605.0 | 586.0 | 117 | 6.1% |
| ST_004 | MWG Chi nhanh 4 | Mien Tay | Dong ho | 640.0 | 646.0 | 129 | 7.3% |
| ST_005 | MWG Chi nhanh 5 | Mien Bac | Dien thoai | 675.0 | 708.0 | 141 | 8.5% |
| ST_006 | MWG Chi nhanh 6 | Mien Trung | Laptop | 710.0 | 660.0 | 132 | 9.7% |
| ST_007 | MWG Chi nhanh 7 | Mien Nam | Phu kien | 745.0 | 714.0 | 143 | 10.9% |
| ST_008 | MWG Chi nhanh 8 | Tay Nguyen | Dien gia dung | 780.0 | 770.0 | 154 | 12.1% |

#### Bảng tổng hợp đối soát dữ liệu chuẩn (Control Totals):
- **Quy mô khảo sát:** 40 cửa hàng đại diện phân bổ đều tại 5 vùng miền kinh doanh (8 cửa hàng mỗi vùng).
- **Tổng chỉ tiêu doanh thu kế hoạch (Target):** 34,300.0 triệu VNĐ.
- **Tổng doanh thu thực tế đạt được (Actual):** 33,252.0 triệu VNĐ.
- **Chênh lệch doanh thu toàn chuỗi (Actual - Target):** -1,048.0 triệu VNĐ (Hụt kế hoạch 3.06%, tỷ lệ hoàn thành đạt 96.94%).
- **Tổng sản lượng sản phẩm bán ra:** 6,636 sản phẩm.
- **Tỷ lệ đứt hàng bình quân toàn chuỗi:** 7.12% (Dao động từ 3.7% đến 12.1% tại các chi nhánh).
- **Tỷ lệ hoàn thành kế hoạch theo vùng:**
  - Miền Bắc (8 cửa hàng): Target 7,100.0 mil | Actual 6,969.0 mil | Đạt 98.15%
  - Tây Nguyên (8 cửa hàng): Target 6,540.0 mil | Actual 6,404.0 mil | Đạt 97.92%
  - Miền Tây (8 cửa hàng): Target 6,820.0 mil | Actual 6,671.0 mil | Đạt 97.82%
  - Miền Nam (8 cửa hàng): Target 7,060.0 mil | Actual 6,777.0 mil | Đạt 95.99%
  - Miền Trung (8 cửa hàng): Target 6,780.0 mil | Actual 6,431.0 mil | Đạt 94.85% (Khu vực có tỷ lệ hụt chỉ tiêu cao nhất: -349.0 triệu VNĐ).

*Quy tắc bắt buộc: Toàn bộ phép tính tổng, trung bình, tỷ lệ hoàn thành kế hoạch và tỷ lệ hụt chỉ tiêu phải được thực thi thông qua Python Sandbox trong Google Antigravity, tuyệt đối không tự suy diễn nhẩm.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `mwg_manual_reporting_workflow.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`store_id, store_name, region, category, target_revenue_mil, actual_revenue_mil, units_sold, stockout_rate_pct`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ thiết kế: (1) Thiết kế ma trận phân quyền đọc dữ liệu (Role-Based Read-Only Access) đối với các trường trong `mwg_manual_reporting_workflow.csv` cho 3 cấp quản lý; (2) Xây dựng lưu đồ 3 tầng cổng kiểm duyệt Human-in-the-loop gắn với các ngưỡng biến động doanh thu và tỷ lệ đứt hàng thực đo từ tập dữ liệu; (3) Thiết kế cấu trúc nhật ký kiểm toán (Audit Trail Schema) ghi nhận mọi lệnh tính toán của Agent; (4) Kiểm chứng kịch bản cảnh báo tự động trên tập dữ liệu 40 chi nhánh và lập báo cáo khuyến nghị triển khai.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Thế Giới Di Động (MWG) (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Thế Giới Di Động (MWG), nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 700 - 850 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Thế Giới Di Động (MWG).
- **Sản phẩm kỹ thuật đặc thù của bài:** Hồ sơ thiết kế kiến trúc phân quyền & Human-in-the-loop đa cấp kèm bảng thống kê số lượng cảnh báo kích hoạt ở từng cấp quản lý từ dữ liệu MWG.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S01_BTVN_M5_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `mwg_manual_reporting_workflow.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Hồ sơ thiết kế kiến trúc phân quyền & Human-in-the-loop đa cấp kèm bảng thống kê số lượng cảnh báo kích hoạt ở từng cấp quản lý từ dữ liệu MWG. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Thế Giới Di Động (MWG), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (700 - 850 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S01_BTVN_M5_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

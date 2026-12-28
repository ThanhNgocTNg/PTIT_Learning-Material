# Bài tập về nhà: Kiểm định chất lượng dữ liệu bưu gửi và tính biên lợi nhuận vận hành cơ bản tại Viettel Post

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S14_BTVN_M1_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 14 - Thực hành phát triển Advanced Data Analytics Agent MVP
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB - Dễ)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Viettel Post, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Phân tích Dữ liệu MVP (Junior MVP Data Analyst) tại Viettel Post.
- **Tình huống phát sinh:** Nhóm phát triển MVP phân tích dữ liệu tại Viettel Post nhận tệp `vtp_enterprise_analytics_mvp_data.csv` (380 vận đơn) và cần thực hiện bước đầu tiên: kiểm tra sức khỏe dữ liệu và tính toán lợi nhuận vận hành của từng chuyến hàng.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 14):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1pn5PoN55isJWFrXJ-dcGGbMQfsRzjKq8)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`vtp_enterprise_analytics_mvp_data.csv`** *(380 dòng, 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1ypmp7SW4xJiKu128Cx7dQ0RaiXXoKgiJxeEEoMIKFlk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/12dopiBnvvZgfsjvQzlCba6C0td1ngTps/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1gUOO4xzkyg6CaexEjRh20KNEqueZ7PUm/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `vtp_enterprise_analytics_mvp_data.csv` (5/380 dòng đầu)
| tracking_no | customer_segment | service_type | route_origin | route_dest | revenue_vnd | operating_cost_vnd | on_time_flag |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| VTP20241020001 | Cross_Border | VTP_Economy_Freight | Hai Phong | Can Tho | 28,843 | 33,500 | 1 |
| VTP20241020002 | Corporate_B2B | VTP_Document | Da Nang | Can Tho | 57,440 | 41,000 | 1 |
| VTP20241020003 | Ecom_Top_Merchant | VTP_Document | Hai Phong | Nghe An | 101,219 | 68,500 | 1 |
| VTP20241020004 | Corporate_B2B | VTP_Fast | Hai Phong | Quang Ninh | 114,783 | 90,500 | 1 |
| VTP20241020005 | Corporate_B2B | VTP_Express_SLA | Da Nang | Binh Duong | 99,377 | 84,500 | 1 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `viettelpost_network_volume.csv` (600 dòng — 60 ngày × 10 bưu cục/tuyến):**
  - Tổng sản lượng bưu kiện tiếp nhận (`SUM(parcel_count)`): **3,764,022 bưu kiện**
  - Tổng sản lượng giao thành công (`SUM(parcels_delivered)`): **3,576,406 bưu kiện**
  - Tỷ lệ giao đúng hẹn toàn mạng lưới (`SUM(on_time_parcels) / SUM(parcels_delivered)`): **96.64%**
  - Tổng chi phí vận chuyển chuyến (`SUM(total_trip_cost_vnd)`): **1,315,002,100 VNĐ**
- **Tệp `vtp_enterprise_analytics_mvp_data.csv` (380 vận đơn):**
  - Tổng doanh thu cước (`SUM(revenue_vnd)`): **32,867,523 VNĐ**
  - Tổng chi phí vận hành (`SUM(operating_cost_vnd)`): **25,346,500 VNĐ**
  - Tỷ lệ vận đơn đúng hạn (`MEAN(on_time_flag)`): **86.84%**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `vtp_enterprise_analytics_mvp_data.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`tracking_no, customer_segment, service_type, route_origin, route_dest, revenue_vnd, operating_cost_vnd, on_time_flag`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Sử dụng Python Sandbox kiểm tra thiếu dữ liệu, trùng lặp `tracking_no`, kiểm tra giá trị hợp lệ của `revenue_vnd`, `operating_cost_vnd` và `on_time_flag`; tính cho từng dòng `Operating_Profit_VND = revenue_vnd - operating_cost_vnd` và `Operating_Margin_% = (Operating_Profit_VND / revenue_vnd) * 100%`; tổng hợp kết quả toàn bộ 60 bưu gửi.
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý Viettel Post.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 450 - 600 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Viettel Post.
- **Sản phẩm kỹ thuật đặc thù của bài:** Báo cáo kiểm định sức khỏe dữ liệu Viettel Post và bảng chỉ số tổng hợp Doanh thu, Chi phí, Lợi nhuận và Tỷ lệ đúng hẹn.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S14_BTVN_M1_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `vtp_enterprise_analytics_mvp_data.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Báo cáo kiểm định sức khỏe dữ liệu Viettel Post và bảng chỉ số tổng hợp Doanh thu, Chi phí, Lợi nhuận và Tỷ lệ đúng hẹn. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Viettel Post, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (450 - 600 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S14_BTVN_M1_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

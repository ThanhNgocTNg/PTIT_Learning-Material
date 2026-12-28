# Bài tập về nhà: Phân rã nguyên nhân suy giảm biên lợi nhuận chặng cuối và xây dựng Actionable Insights chuẩn F-C-A-I cho Viettel Post

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S14_BTVN_M3_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 14 - Thực hành phát triển Advanced Data Analytics Agent MVP
- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC - Khá)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Viettel Post, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Chẩn đoán Vận hành Cao cấp (Senior Diagnostic Analyst) tại Viettel Post.
- **Tình huống phát sinh:** Đội ngũ phát triển MVP cần chứng minh khả năng chẩn đoán sâu (Diagnostic Reasoning) của AI Agent thay vì chỉ vẽ biểu đồ mô tả: chỉ rõ nút thắt nào đang kéo biên lợi nhuận chung của Viettel Post xuống thấp.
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
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `vtp_enterprise_analytics_mvp_data.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`tracking_no, customer_segment, service_type, route_origin, route_dest, revenue_vnd, operating_cost_vnd, on_time_flag`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ chuyên sâu trên `vtp_enterprise_analytics_mvp_data.csv`: (1) Xây dựng bảng chéo `service_type x customer_segment` đo đồng thời `Operating_Margin_%` và `On_Time_Rate_%` trong Sandbox; (2) Tính tỷ trọng đóng góp vào tổng lợi nhuận và tổng số đơn giao trễ của từng tổ hợp để cô lập điểm nghẽn theo nguyên tắc Pareto 80/20; (3) Lượng hóa tổn thất lợi nhuận từ các đơn giao trễ hoặc các tuyến có biên lãi dưới 20%; (4) Viết 03 Actionable Insights chuẩn F-C-A-I gắn mức độ tin cậy (Confidence Level) gửi Giám đốc Vận hành.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Viettel Post (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Viettel Post, nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 600 - 750 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Viettel Post.
- **Sản phẩm kỹ thuật đặc thù của bài:** Bảng chéo chẩn đoán Pareto 80/20 và 03 Actionable Insights chuẩn F-C-A-I định lượng cho Viettel Post.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S14_BTVN_M3_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `vtp_enterprise_analytics_mvp_data.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bảng chéo chẩn đoán Pareto 80/20 và 03 Actionable Insights chuẩn F-C-A-I định lượng cho Viettel Post. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Viettel Post, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (600 - 750 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S14_BTVN_M3_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

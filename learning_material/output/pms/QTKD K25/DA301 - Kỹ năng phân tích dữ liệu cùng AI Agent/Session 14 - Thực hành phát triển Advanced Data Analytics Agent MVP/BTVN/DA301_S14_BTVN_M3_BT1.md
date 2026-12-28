# Bài tập về nhà: Milestone 3 - Phân tích thống kê và chẩn đoán các nút thắt cổ chai trong quy trình giao vận

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Xây dựng sản phẩm khả dụng tối thiểu (MVP) phân tích dữ liệu chuyển phát vào giải quyết bài toán kinh doanh cụ thể tại doanh nghiệp Viettel Post.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác 100% của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại doanh nghiệp Viettel Post, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn 3 của dự án nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 14):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1pn5PoN55isJWFrXJ-dcGGbMQfsRzjKq8)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`viettelpost_network_volume.csv`** *(600 dòng, 24 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1hJxywuC_LeZH46YOmzafpTovhvh79xUeMcCL6a46gPE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1KYl1UCZhuTxc31BexdiRMlByhG-l1CDv/view)
  - **`viettelpost_route_costs.csv`** *(45 dòng, 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1qRmMboWNS-aEMswHEHlJ7stDVfv3GCYsNSjvrnRJWTA/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1ZrPE7hSB3Y4wb4r56Rax85RpOBQU8YsC/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1gUOO4xzkyg6CaexEjRh20KNEqueZ7PUm/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `viettelpost_network_volume.csv` (5/600 dòng đầu)
| trip_id | hub_id | route_id | route_name | trip_date | active_couriers_count | parcel_count | parcels_delivered |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| VTP_TRP_0001 | VTP_HUB_01 | RT_HN_HCM | Ha Noi - TP Ho Chi Minh | 2024-09-01 | 95 | 12,061 | 11,272 |
| VTP_TRP_0002 | VTP_HUB_02 | RT_HN_DN | Ha Noi - Da Nang | 2024-09-01 | 38 | 3,556 | 3,402 |
| VTP_TRP_0003 | VTP_HUB_03 | RT_HCM_DN | TP Ho Chi Minh - Da Nang | 2024-09-01 | 32 | 2,163 | 2,011 |
| VTP_TRP_0004 | VTP_HUB_04 | RT_HN_HP | Ha Noi - Hai Phong | 2024-09-01 | 48 | 5,831 | 5,547 |
| VTP_TRP_0005 | VTP_HUB_05 | RT_HCM_CT | TP Ho Chi Minh - Can Tho | 2024-09-01 | 30 | 1,925 | 1,777 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `viettelpost_route_costs.csv` (5/45 dòng đầu)
| Route_ID | Route_Name | Route_Type | Distance_Km | Standard_SLA_Hours | Toll_Fee_VND | Base_Transport_Cost_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| RT_HN_HCM | Ha Noi - TP Ho Chi Minh | Truc Bac Nam | 1,720 | 36 | 1,850,000 | 3,200,000 |
| RT_HN_DN | Ha Noi - Da Nang | Truc Bac Trung | 760 | 18 | 950,000 | 1,950,000 |
| RT_HCM_DN | TP Ho Chi Minh - Da Nang | Truc Nam Trung | 960 | 22 | 1,150,000 | 2,200,000 |
| RT_HN_HP | Ha Noi - Hai Phong | Lien Tinh Phia Bac | 120 | 3.5 | 280,000 | 650,000 |
| RT_HCM_CT | TP Ho Chi Minh - Can Tho | Tuyen Mien Tay | 165 | 4 | 320,000 | 750,000 |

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
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (15 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone 3 (30 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Phân tích thống kê và chẩn đoán các nút thắt cổ chai trong quy trình giao vận.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (15 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Viettel Post, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp dữ liệu đầu ra đã được làm sạch hoặc bảng chỉ số tổng hợp (định dạng CSV hoặc Excel) nếu bài thực hành có yêu cầu xuất bản dữ liệu.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S14_BTVN_M3_BT1_[MãSinhViên]`.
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

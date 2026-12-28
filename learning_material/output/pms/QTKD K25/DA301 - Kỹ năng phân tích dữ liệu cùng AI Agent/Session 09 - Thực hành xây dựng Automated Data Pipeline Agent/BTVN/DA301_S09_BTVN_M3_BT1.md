# Bài tập về nhà: Milestone 3 - Triển khai cơ chế nạp dữ liệu Idempotent với kỹ thuật UPSERT cho bảng vận đơn

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Milestone 3 - Triển khai cơ chế nạp dữ liệu Idempotent với kỹ thuật UPSERT cho bảng vận đơn vào giải quyết bài toán kinh doanh cụ thể tại Công ty Cổ phần Giao Hàng Nhanh J&T Express Việt Nam.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại Công ty Cổ phần Giao Hàng Nhanh J&T Express Việt Nam, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 09):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/129zH3RjEmVG9pcsls7yCHNO8TBFUqYQw)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`jtexpress_waybills_day1.csv`** *(450 dòng, 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1rVN-C1BiCz45yzCd4G9lIB8IpD3fR8dkGb6tH_VRYeE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1CtSYM45Sy9Xv0TpUK3C6X0zb6cMp_UZm/view)
  - **`jtexpress_hubs_master.csv`** *(20 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/18oPUNZeOulhHvJ5O4vzDronWe0mTdAJwoNCg_H51UsM/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1GTKQK-0J2juNzKb-f7Y0cbgK8e7iVqmG/view)
  - **`jtexpress_tariffs.csv`** *(15 dòng, 10 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1-iXLXwJrnalXO0gpR89YO59XpGG6CcVJW9A2esxEHSg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1_52uzDq2X0TGa800tRyRnZGlOCU8iACg/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1wGdlYy93K-O3cvhtxFgLfXLrlYtuMMy6/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `jtexpress_waybills_day1.csv` (5/450 dòng đầu)
| Waybill_Number | Origin_Hub | Destination_Hub | Service_Type | Weight_Kg | COD_Amount | COD_Amount_VND | Shipping_Fee |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| JT_WB_30001 | HUB_HCM_02 | HUB_HP_01 | TF_TIET_KIEM | 0 | 150,000 | 150,000 | 38,000 |
| JT_WB_30002 | HUB_CT_01 | HUB_SUB_15 | TF_SPECIAL_13 | -1.2 | 650,000 | 650,000 | 93,000 |
| JT_WB_30003 | HUB_SUB_14 | HUB_DL_01 | TF_SPECIAL_13 | 0 | 150,000 | 150,000 | 38,000 |
| JT_WB_30004 | HUB_SUB_12 | HUB_SUB_13 | TF_SPECIAL_09 | 0 | 650,000 | 650,000 | 93,000 |
| JT_WB_30005 | HUB_HCM_02 | HUB_HN_01 | TF_SPECIAL_10 | -1.2 | 0 | 0 | 58,000 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `jtexpress_hubs_master.csv` (5/20 dòng đầu)
| Hub_ID | Hub_Name | Province | Region | Capacity_Parcels_Day | Hub_Type |
| :--- | :--- | :--- | :--- | :--- | :--- |
| HUB_HN_01 | Mega Hub Ha Noi Me Linh | Ha Noi | Mien Bac | 250,000 | Mega_Sorting_Center |
| HUB_HN_02 | Transit Hub Ha Noi Gia Lam | Ha Noi | Mien Bac | 120,000 | Mega_Sorting_Center |
| HUB_HP_01 | Hub Hai Phong An Duong | Hai Phong | Mien Bac | 80,000 | Mega_Sorting_Center |
| HUB_DN_01 | Mega Hub Da Nang Hoa Cam | Da Nang | Mien Trung | 160,000 | Mega_Sorting_Center |
| HUB_HUE_01 | Hub Thua Thien Hue Huong Thuy | Thua Thien Hue | Mien Trung | 60,000 | Mega_Sorting_Center |

#### Bảng 3.3: Trích xuất mẫu dữ liệu `jtexpress_tariffs.csv` (5/15 dòng đầu)
| Service_Code | Service_Name | Min_Weight_Kg | Base_Weight_Kg | Base_Price_VND | Next_500g_Price_VND | Base_Price | Next_500g_Price |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TF_NOI_TINH | Noi Tinh Tieu Chuan | 0 | 2 | 16,500 | 3,000 | 16,500 | 3,000 |
| TF_NOI_VUNG | Lien Tinh Noi Vung | 0 | 2 | 26,000 | 4,500 | 26,000 | 4,500 |
| TF_LIEN_VUNG | Lien Vung Chuyen Phat Nhanh | 0 | 2 | 34,000 | 7,000 | 34,000 | 7,000 |
| TF_HOA_TOC | Hoa Toc Duong Hang Khong | 0 | 1 | 45,000 | 12,000 | 45,000 | 12,000 |
| TF_TIET_KIEM | Duong Bo Tiet Kiem | 0 | 5 | 38,000 | 3,500 | 38,000 | 3,500 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `jtexpress_waybills_day1.csv` (450 vận đơn):**
  - Tổng số vận đơn đầu vào: **450 dòng**
  - Số vận đơn vi phạm nghiêm trọng (`Weight_Kg <= 0` hoặc `Destination_Hub` không tồn tại trong `jtexpress_hubs_master.csv`): **24 / 450 đơn (5.33% > ngưỡng 4.0% → Kích hoạt Circuit Breaker)**
  - Tổng cước phí báo giá trên tập hợp lệ (`426` đơn hợp lệ khóa & trọng lượng): **25,991,500 VNĐ**
  - Tỷ lệ đạt chuẩn thời gian cam kết (`SLA_Compliance == 'ON_TIME'`): **67.33%**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (10 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone (40 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Thiết kế và chạy thử nghiệm quy trình nạp dữ liệu có tính chất Idempotent (chạy nhiều lần không sinh bản ghi trùng lặp) bằng kỹ thuật UPSERT.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (10 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Công ty Cổ phần Giao Hàng Nhanh J&T Express Việt Nam, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Bảng nhật ký kiểm thử nạp lặp (Idempotent Load Test Log) chứng minh không phát sinh đơn hàng trùng.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S09_BTVN_M3_BT1_[MãSinhViên]`.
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

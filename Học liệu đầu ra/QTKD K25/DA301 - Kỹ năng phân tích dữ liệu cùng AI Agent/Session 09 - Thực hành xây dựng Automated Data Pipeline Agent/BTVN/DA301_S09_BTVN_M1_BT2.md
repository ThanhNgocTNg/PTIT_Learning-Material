# Bài tập về nhà: Kiểm tra tính hợp lệ khóa liên kết giữa bảng vận đơn, trung tâm khai thác và biểu cước J&T Express

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S09_BTVN_M1_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 09 - Thực hành xây dựng Automated Data Pipeline Agent
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB - Dễ)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Công ty Cổ phần Giao Hàng Nhanh J&T Express Việt Nam, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Dữ liệu Đường ống (Junior Data Pipeline Analyst) tại Công ty Cổ phần Giao Hàng Nhanh J&T Express Việt Nam.
- **Tình huống phát sinh:** Trước khi tự động hóa tính cước và đánh giá SLA cho 450 vận đơn trong `jtexpress_waybills_day1.csv`, đội kỹ thuật J&T Express cần xác minh mọi mã `Origin_Hub`, `Destination_Hub` và `Service_Type` đều khớp hoàn toàn với 2 bảng danh mục gốc.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 09):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/129zH3RjEmVG9pcsls7yCHNO8TBFUqYQw)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`jtexpress_waybills_day1.csv`** *(450 dòng, 17 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1rVN-C1BiCz45yzCd4G9lIB8IpD3fR8dkGb6tH_VRYeE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1CtSYM45Sy9Xv0TpUK3C6X0zb6cMp_UZm/view)
  - **`jtexpress_hubs_master.csv`** *(20 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/18oPUNZeOulhHvJ5O4vzDronWe0mTdAJwoNCg_H51UsM/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1GTKQK-0J2juNzKb-f7Y0cbgK8e7iVqmG/view)
  - **`jtexpress_tariffs.csv`** *(15 dòng, 10 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1-iXLXwJrnalXO0gpR89YO59XpGG6CcVJW9A2esxEHSg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1_52uzDq2X0TGa800tRyRnZGlOCU8iACg/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1wGdlYy93K-O3cvhtxFgLfXLrlYtuMMy6/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `jtexpress_waybills_day1.csv` (5/450 dòng đầu)
| Waybill_Number | Origin_Hub | Destination_Hub | Service_Type | Weight_Kg | COD_Amount | Shipping_Fee | Transit_Time_Hours |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| JT_WB_30001 | HUB_HCM_02 | HUB_HP_01 | TF_TIET_KIEM | 0 | 150,000 | 38,000 | 84.1 |
| JT_WB_30002 | HUB_CT_01 | HUB_SUB_15 | TF_SPECIAL_13 | -1.2 | 650,000 | 93,000 | 54.9 |
| JT_WB_30003 | HUB_SUB_14 | HUB_DL_01 | TF_SPECIAL_13 | 0 | 150,000 | 38,000 | 57 |
| JT_WB_30004 | HUB_SUB_12 | HUB_SUB_13 | TF_SPECIAL_09 | 0 | 650,000 | 93,000 | 45.8 |
| JT_WB_30005 | HUB_HCM_02 | HUB_HN_01 | TF_SPECIAL_10 | -1.2 | 0 | 58,000 | 40.2 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `jtexpress_hubs_master.csv` (5/20 dòng đầu)
| Hub_ID | Hub_Name | Province | Capacity_Parcels_Day | Region | Hub_Type |
| :--- | :--- | :--- | :--- | :--- | :--- |
| HUB_HN_01 | Mega Hub Ha Noi Me Linh | Ha Noi | 250,000 | Mien Bac | Mega_Sorting_Center |
| HUB_HN_02 | Transit Hub Ha Noi Gia Lam | Ha Noi | 120,000 | Mien Bac | Mega_Sorting_Center |
| HUB_HP_01 | Hub Hai Phong An Duong | Hai Phong | 80,000 | Mien Bac | Mega_Sorting_Center |
| HUB_DN_01 | Mega Hub Da Nang Hoa Cam | Da Nang | 160,000 | Mien Trung | Mega_Sorting_Center |
| HUB_HUE_01 | Hub Thua Thien Hue Huong Thuy | Thua Thien Hue | 60,000 | Mien Trung | Mega_Sorting_Center |

#### Bảng 3.3: Trích xuất mẫu dữ liệu `jtexpress_tariffs.csv` (5/15 dòng đầu)
| Service_Code | Service_Name | Base_Weight_Kg | Base_Price | Next_500g_Price | SLA_Hours | Min_Weight_Kg | Base_Price_VND |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TF_NOI_TINH | Noi Tinh Tieu Chuan | 2 | 16,500 | 3,000 | 72 | 0 | 16,500 |
| TF_NOI_VUNG | Lien Tinh Noi Vung | 2 | 26,000 | 4,500 | 72 | 0 | 26,000 |
| TF_LIEN_VUNG | Lien Vung Chuyen Phat Nhanh | 2 | 34,000 | 7,000 | 72 | 0 | 34,000 |
| TF_HOA_TOC | Hoa Toc Duong Hang Khong | 1 | 45,000 | 12,000 | 72 | 0 | 45,000 |
| TF_TIET_KIEM | Duong Bo Tiet Kiem | 5 | 38,000 | 3,500 | 72 | 0 | 38,000 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `jtexpress_waybills_day1.csv` (450 vận đơn):**
  - Tổng số vận đơn đầu vào: **450 dòng**
  - Số vận đơn vi phạm nghiêm trọng (`Weight_Kg <= 0` hoặc `Destination_Hub` không tồn tại trong `jtexpress_hubs_master.csv`): **24 / 450 đơn (5.33% > ngưỡng 4.0% → Kích hoạt Circuit Breaker)**
  - Tổng cước phí báo giá trên tập hợp lệ (`426` đơn hợp lệ khóa & trọng lượng): **25,991,500 VNĐ**
  - Tỷ lệ đạt chuẩn thời gian cam kết (`SLA_Compliance == 'ON_TIME'`): **67.33%**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `jtexpress_waybills_day1.csv, jtexpress_hubs_master.csv, jtexpress_tariffs.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`Waybill_Number, Origin_Hub, Destination_Hub, Service_Type, Weight_Kg, COD_Amount, Shipping_Fee, Transit_Time_Hours, Delivery_Status, SLA_Compliance | Hub_ID, Hub_Name, Province, Capacity_Parcels_Day | Service_Code, Service_Name, Base_Weight_Kg, Base_Price, Next_500g_Price, SLA_Hours`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Sử dụng Python Sandbox nối `jtexpress_waybills_day1.csv` với `jtexpress_hubs_master.csv` (theo cả `Origin_Hub` và `Destination_Hub`) và `jtexpress_tariffs.csv` (theo `Service_Type = Service_Code`); thống kê tỷ lệ khớp khóa (Match Rate %), liệt kê các bản ghi lỗi tham chiếu (nếu có) và thống kê sản lượng vận đơn theo từng `Service_Type`.
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý Công ty Cổ phần Giao Hàng Nhanh J&T Express Việt Nam.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 450 - 600 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Công ty Cổ phần Giao Hàng Nhanh J&T Express Việt Nam.
- **Sản phẩm kỹ thuật đặc thù của bài:** Báo cáo kiểm định toàn vẹn tham chiếu 3 bảng dữ liệu J&T Express kèm bảng phân bổ sản lượng theo loại dịch vụ.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S09_BTVN_M1_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `jtexpress_waybills_day1.csv, jtexpress_hubs_master.csv, jtexpress_tariffs.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Báo cáo kiểm định toàn vẹn tham chiếu 3 bảng dữ liệu J&T Express kèm bảng phân bổ sản lượng theo loại dịch vụ. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Công ty Cổ phần Giao Hàng Nhanh J&T Express Việt Nam, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (450 - 600 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S09_BTVN_M1_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

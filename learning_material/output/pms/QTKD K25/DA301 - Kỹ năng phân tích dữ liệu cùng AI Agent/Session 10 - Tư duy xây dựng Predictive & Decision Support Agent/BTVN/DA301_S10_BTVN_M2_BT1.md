# Bài tập về nhà: Milestone 2 - Dự báo nhu cầu đặt hàng bằng phương pháp Trung bình trượt và Làm trơn hàm mũ

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Tư duy xây dựng Predictive & Decision Support Agent dự báo nhu cầu vào giải quyết bài toán kinh doanh cụ thể tại doanh nghiệp WinCommerce.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác 100% của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại doanh nghiệp WinCommerce, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn 2 của dự án nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 10):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1aS3LIiNnk6pIiuXLvnAUuJdAcuq6amg4)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`wincommerce_pos_daily_demand.csv`** *(365 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1sFPwdjxRWUWGjCoHBJuEVZSosEztC-ZsehKlv84uBlY/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1vF2oOuxQJPUpQmPuWUsU5B73sJt3GL-s/view)
  - **`wincommerce_store_cluster.csv`** *(40 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Vb7-8mWWVw-tw8ZtbOs4bR_vdvgGIJ5Yw7daMk37yeU/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1O8hfzZN-FYZUcHylIl66i8Y0ClVCew4j/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1C4CQ0UvpCPx8VUlOU4-6zBv2laiHDvic/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `wincommerce_pos_daily_demand.csv` (5/365 dòng đầu)
| date | store_id | store_cluster | daily_units_sold | unit_price_vnd | daily_revenue_vnd | inventory_units | promotion_active |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2024-01-01 | WMT_HN_01 | Urban_Supermarket | 403 | 42,000 | 16,926,000 | 481 | 0 |
| 2024-01-02 | WMP_HCM_02 | Residential_MiniMart | 272 | 42,000 | 11,424,000 | 385 | 0 |
| 2024-01-03 | WMT_DN_03 | Suburban_Store | 240 | 42,000 | 10,080,000 | 315 | 0 |
| 2024-01-04 | WMT_HN_01 | Urban_Supermarket | 395 | 42,000 | 16,590,000 | 474 | 0 |
| 2024-01-05 | WMP_HCM_02 | Residential_MiniMart | 293 | 42,000 | 12,306,000 | 453 | 0 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `wincommerce_store_cluster.csv` (5/40 dòng đầu)
| store_id | store_name | store_cluster | floor_area_m2 | skus_count | avg_daily_footfall |
| :--- | :--- | :--- | :--- | :--- | :--- |
| WCM_STR_001 | WinMart+ Diem Ban 1 | Urban_High_Density | 220 | 1,818 | 727 |
| WCM_STR_002 | WinMart+ Diem Ban 2 | Suburban_Residential | 85 | 2,534 | 741 |
| WCM_STR_003 | WinMart+ Diem Ban 3 | Office_Express_CBD | 120 | 2,636 | 309 |
| WCM_STR_004 | WinMart+ Diem Ban 4 | Rural_Township | 85 | 2,366 | 874 |
| WCM_STR_005 | WinMart+ Diem Ban 5 | Urban_High_Density | 150 | 1,931 | 701 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `wincommerce_seasonal_sales_series.csv` (416 dòng / 52 tuần):**
  - Tổng sản lượng tiêu thụ toàn chuỗi (`SUM(actual_sales_volume)`): **1,524,294 đơn vị**
  - Sản lượng trung bình tuần lễ/Tết (`is_holiday_week == 1`): **3,781.8 đơn vị/dòng** vs tuần thường (`is_holiday_week == 0`): **3,645.9 đơn vị/dòng**
- **Tệp `wincommerce_pos_daily_demand.csv` (365 ngày):**
  - Số dòng hợp lệ: **360 ngày** *(5 ngày khuyết `daily_units_sold` cần nội suy làm sạch)*
  - Tổng sản lượng bán của 360 ngày hợp lệ: **126,800 đơn vị**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (15 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone 2 (30 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Dự báo nhu cầu đặt hàng bằng phương pháp Trung bình trượt và Làm trơn hàm mũ.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (15 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành WinCommerce, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp dữ liệu đầu ra đã được làm sạch hoặc bảng chỉ số tổng hợp (định dạng CSV hoặc Excel) nếu bài thực hành có yêu cầu xuất bản dữ liệu.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S10_BTVN_M2_BT1_[MãSinhViên]`.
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

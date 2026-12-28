# Bài tập về nhà: Milestone 2 - So sánh độ tin cậy giữa Mean/SD và Median/IQR trong dữ liệu có ngoại lai

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Khám phá phân phối dữ liệu và phân tích thống kê mô tả vào giải quyết bài toán kinh doanh cụ thể tại doanh nghiệp Highlands Coffee.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác 100% của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại doanh nghiệp Highlands Coffee, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn 2 của dự án nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 03):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/15gNTAKDw5fpHMdSj4CEPu9nFgWqe2-bv)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`highlands_store_orders.csv`** *(480 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1IiJsTSL0hqFci2N9n9l40iof9CS358aroPaIVbebyoc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/16NFF6svUaI-p0jGFULU2k5o5zOomMvLd/view)
  - **`highlands_daily_weather.csv`** *(93 dòng, 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1t5DBWOXHUDcrEb-1uCw46826oYiuui1kyDB4DZ2_BbI/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1Xqt2aks4Egs23PY7PZ8p_S-z1VYVhRNv/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1dGS_92xz3BkojBkimVlBzI4aXKL4rj-w/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `highlands_store_orders.csv` (5/480 dòng đầu)
| order_id | store_id | order_timestamp | drink_category | drink_name | size | quantity | unit_price_vnd |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| HL_ORD_10001 | HL_010 | 2024-10-16 08:39:00 | Traditional Coffee | Phin Den Da | M | 1 | 35,000 |
| HL_ORD_10002 | HL_005 | 2024-10-09 20:18:00 | Traditional Coffee | Phin Sua Da | L | 1 | 45,000 |
| HL_ORD_10003 | HL_001 | 2024-10-10 08:26:00 | Freeze | Freeze Socola | S | 1 | 49,000 |
| HL_ORD_10004 | HL_015 | 2024-10-09 19:03:00 | Traditional Coffee | Phin Sua Da | M | 2 | 39,000 |
| HL_ORD_10005 | HL_016 | 2024-10-01 15:53:00 | Freeze | Freeze Tra Xanh | S | 2 | 49,000 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `highlands_daily_weather.csv` (5/93 dòng đầu)
| record_date | region | avg_temperature_c | rainfall_mm | weather_condition | is_weekend | peak_footfall_index |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2024-10-01 | Mien Bac | 29.30 | 8.30 | Cloudy | 0 | 93.50 |
| 2024-10-01 | Mien Trung | 26.90 | 5.70 | Cloudy | 0 | 94.70 |
| 2024-10-01 | Mien Nam | 26.50 | 11.40 | Rainy | 0 | 87.50 |
| 2024-10-02 | Mien Bac | 21.40 | 3 | Cloudy | 0 | 93.50 |
| 2024-10-02 | Mien Trung | 28 | 0 | Cloudy | 0 | 102.40 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
1. **Tệp `highlands_store_orders.csv` (480 đơn):**
   - Tổng doanh thu ghi nhận (`SUM(total_amount_vnd)`): **29,883,000 VNĐ**
   - Tổng sản lượng ly bán ra (`SUM(quantity)`): **681 ly**
   - Giá trị đơn hàng trung bình (AOV): **62,256 VNĐ**
   - Tỷ trọng cơ cấu nhóm sản phẩm:
     + Trà Sen Vàng & Trà Thạch Đào (Tea): chiếm ~32% tổng sản lượng.
     + Freeze Trà Xanh & Freeze Socola (Freeze): chiếm ~28% sản lượng nhưng đóng góp ~38% doanh thu nhờ đơn giá cao.
     + Phin Sữa Đá & Cà phê truyền thống (Traditional Coffee): chiếm ~30% sản lượng.
   - Khung giờ cao điểm: Tập trung 54% tổng số đơn vào 2 khung: Sáng (7:00 - 9:00) và Chiều (14:00 - 16:00).
2. **Tệp `highlands_daily_weather.csv` (93 bản ghi):**
   - Nhiệt độ bình quân 3 miền: Bắc (24.3°C), Trung (26.7°C), Nam (28.7°C).
   - Hệ số tương quan Pearson giữa Lượng mưa (`rainfall_mm`) và Lưu lượng khách (`peak_footfall_index`): $r pprox -0.72$ (tương quan nghịch chặt chẽ).

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (15 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone 2 (30 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: So sánh độ tin cậy giữa Mean/SD và Median/IQR trong dữ liệu có ngoại lai.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (15 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Highlands Coffee, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp dữ liệu đầu ra đã được làm sạch hoặc bảng chỉ số tổng hợp (định dạng CSV hoặc Excel) nếu bài thực hành có yêu cầu xuất bản dữ liệu.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S03_BTVN_M2_BT1_[MãSinhViên]`.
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

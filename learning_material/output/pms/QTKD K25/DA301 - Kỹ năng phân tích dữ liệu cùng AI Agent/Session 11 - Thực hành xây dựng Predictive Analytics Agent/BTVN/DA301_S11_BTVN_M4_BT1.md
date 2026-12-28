# Bài tập về nhà: Milestone 4 - Mô phỏng kịch bản biến động nhu cầu cuối tuần và ngày lễ đối với mức tồn kho an toàn

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Milestone 4 - Mô phỏng kịch bản biến động nhu cầu cuối tuần và ngày lễ đối với mức tồn kho an toàn vào giải quyết bài toán kinh doanh cụ thể tại Hệ thống Siêu thị Co.opmart (Saigon Co.op).
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại Hệ thống Siêu thị Co.opmart (Saigon Co.op), bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 11):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1cKMhDk07XSwMdt2amkoLUWZjSNw36df9)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`coopmart_fresh_daily_sales.csv`** *(1,092 dòng, 16 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1YUoXFDv3Hkuo9G46SlPd0252n04hZvf8QPeert-pzUs/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1WmwFJ5TPd91wsO2z0jhHYGabD1JW8SKd/view)
  - **`coopmart_fresh_inventory.csv`** *(25 dòng, 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1uPUIUhTXW31zJ8uEpdugX2e2WW7G2nz56Ic3xR_zsO4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1x_Wb_ZGIO8-6z-YshZeNWGlfa4DfQ2w2/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1JZJ1HnKWxmUfFUPnxtQ6wBLZY08ssvgH/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `coopmart_fresh_daily_sales.csv` (5/1,092 dòng đầu)
| Date | Week_Number | Store_Name | Item_SKU | Item_Name | Category | Unit_Price_VND | Temperature_C |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2024-01-01 | 1 | Co.opmart Cong Quynh | SKU_FRESH_01 | Thit heo ba roi Vissan | Thịt Tươi | 155,000 | 27.1 |
| 2024-01-01 | 1 | Co.opmart Cong Quynh | SKU_FRESH_03 | Ca hoi Nauy tuoi nguyen con | Thủy Hải Sản | 390,000 | 27.1 |
| 2024-01-01 | 1 | Co.opmart Cong Quynh | SKU_FRESH_05 | Rau cai ngot Co.op Organic | Rau Củ | 28,000 | 27.1 |
| 2024-01-02 | 1 | Co.opmart Phan Van Tri | SKU_FRESH_01 | Thit heo ba roi Vissan | Thịt Tươi | 155,000 | 29.1 |
| 2024-01-02 | 1 | Co.opmart Phan Van Tri | SKU_FRESH_03 | Ca hoi Nauy tuoi nguyen con | Thủy Hải Sản | 390,000 | 29.1 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `coopmart_fresh_inventory.csv` (5/25 dòng đầu)
| Item_SKU | Item_Name | Category | Shelf_Life_Days | Cost_Price | Selling_Price | Salvage_Value | Cost_Price_Kg |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SKU_FRESH_01 | Thit heo ba roi Vissan | Thịt Tươi | 3 | 115,000 | 155,000 | 40,250 | 115,000 |
| SKU_FRESH_02 | Thit bo uc phi le | Thịt Tươi | 4 | 185,000 | 260,000 | 64,750 | 185,000 |
| SKU_FRESH_03 | Ca hoi Nauy tuoi nguyen con | Thủy Hải Sản | 2 | 280,000 | 390,000 | 98,000 | 280,000 |
| SKU_FRESH_04 | Tom su tuoi song | Thủy Hải Sản | 2 | 210,000 | 295,000 | 73,500 | 210,000 |
| SKU_FRESH_05 | Rau cai ngot Co.op Organic | Rau Củ | 2 | 18,000 | 28,000 | 6,300 | 18,000 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `coopmart_fresh_daily_sales.csv` (1,092 dòng — đủ 52 tuần `Week_Number` từ 1 đến 52):**
  - Tổng lượng đặt hàng (`SUM(Order_Stock_Kg)`): **121,685.0 kg**
  - Tổng nhu cầu thực tế (`SUM(Actual_Demand_Kg)`): **125,577.6 kg**
  - Tổng sản lượng bán thực tế (`SUM(Sold_Kg)`): **116,866.1 kg**
  - Tổng lượng hàng hủy quá hạn (`SUM(Wastage_Kg)`): **4,818.9 kg**
  - Tổng sản lượng mất bán do hết hàng (`SUM(Lost_Sales_Kg)`): **8,711.5 kg**
  - Tổng lợi nhuận ròng thực tế (`SUM(Net_Daily_Profit)`): **4,878,212,835 VNĐ**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (10 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone (40 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Thực hiện mô phỏng độ nhạy nhu cầu (Sensitivity Analysis) khi sức mua tăng 25% vào dịp cuối tuần, đánh giá rủi ro đứt hàng so với rủi ro tồn ứ.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (10 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Hệ thống Siêu thị Co.opmart (Saigon Co.op), nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Báo cáo kịch bản đứt hàng và thất thoát theo các mức độ dự trữ an toàn khác nhau.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S11_BTVN_M4_BT1_[MãSinhViên]`.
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

# Bài tập về nhà: Milestone 2 - Mô hình hóa phân rã PVM (Price - Volume - Mix) xác định động lực tăng trưởng

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Milestone 2 - Mô hình hóa phân rã PVM (Price - Volume - Mix) xác định động lực tăng trưởng vào giải quyết bài toán kinh doanh cụ thể tại Tập đoàn TH (TH True Milk).
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 45 phút.

## 2. Bối cảnh nghiệp vụ
Tại Tập đoàn TH (TH True Milk), bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 06):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1L-6rKakA6_MvSLDeKOcDPV1mslyGI4Wu)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`thtruemilk_regional_sales.csv`** *(360 dòng, 23 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1z7P80N9ki7es8M3DMGleBuU85Z2K-acYvEwCJvLt7-o/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1v3NV4BC13GQ0bJwRXkqFD5RT2Z8G96OF/view)
  - **`thtruemilk_product_master.csv`** *(25 dòng, 10 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1URcOiNQPti_wtGd0WEuya8YRker4NioGn5n_p1mNoQE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1FVTAalqc4_PHjMZPpzA-hReFO_mE6IKX/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1z3UfdxQT7CkFN9g1YuWZY0bB9CXjF_bC/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `thtruemilk_regional_sales.csv` (5/360 dòng đầu)
| Record_ID | Region | Sales_Channel | Product_SKU | Product_Name | Category | Prior_Volume | Current_Volume |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TH_REC_0001 | Mien Bac | General Trade (GT) | TH_SKU_01 | Sua tuoi tiet trung TH 180ml | Sua tuoi tiet trung | 576 | 530 |
| TH_REC_0002 | Mien Bac | General Trade (GT) | TH_SKU_02 | Sua tuoi thanh trung TH 1L | Sua tuoi thanh trung | 839 | 802 |
| TH_REC_0003 | Mien Bac | General Trade (GT) | TH_SKU_03 | Sua chua an TH TopKid | Sua chua an | 517 | 474 |
| TH_REC_0004 | Mien Bac | General Trade (GT) | TH_SKU_04 | Sua hat cao cap TH Macca Oc Cho | Sua hat cao cap | 953 | 904 |
| TH_REC_0005 | Mien Bac | General Trade (GT) | TH_SKU_05 | Sua tuoi tiet trung It Duong 110ml | Sua tuoi tiet trung | 448 | 438 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `thtruemilk_product_master.csv` (5/25 dòng đầu)
| SKU | Product_Name | Category | Std_Cost | Base_Price | Actual_Avg_Price | Margin | Target_Margin_Pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TH_SKU_01 | Sua tuoi tiet trung TH 180ml | Sua tuoi tiet trung | 225,000 | 340,000 | 334,000 | 33.82 | 35.32 |
| TH_SKU_02 | Sua tuoi thanh trung TH 1L | Sua tuoi thanh trung | 265,000 | 420,000 | 410,000 | 36.9 | 38.4 |
| TH_SKU_03 | Sua chua an TH TopKid | Sua chua an | 175,000 | 285,000 | 277,000 | 38.6 | 40.1 |
| TH_SKU_04 | Sua hat cao cap TH Macca Oc Cho | Sua hat cao cap | 310,000 | 520,000 | 514,000 | 40.38 | 41.88 |
| TH_SKU_05 | Sua tuoi tiet trung It Duong 110ml | Sua tuoi tiet trung | 165,000 | 250,000 | 250,000 | 34 | 35.5 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `thtruemilk_regional_sales.csv` (360 dòng):**
  - Tổng Doanh thu kế hoạch / kỳ gốc (`SUM(Prior_Revenue)`): **100,000.00 triệu VNĐ**
  - Tổng Doanh thu thực tế (`SUM(Current_Revenue)`): **91,500.00 triệu VNĐ**
  - Tổng Chênh lệch doanh thu (`SUM(Revenue_Variance)`): **-8,500.00 triệu VNĐ**
  - Tổng Sản lượng thực tế (`SUM(Current_Volume)`): **255,741 thùng**
  - Tỷ lệ đứt hàng bình quân toàn mạng lưới (`MEAN(OOS_Rate_Pct)`): **6.83%**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (10 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone (25 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Triển khai công thức phân rã PVM bóc tách biến động doanh thu thành 3 thành phần: Hiệu ứng Giá (Price Effect), Hiệu ứng Sản lượng (Volume Effect) và Hiệu ứng Cơ cấu (Mix Effect).
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (10 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Tập đoàn TH (TH True Milk), nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Bảng kết quả phân rã PVM chi tiết cho từng dòng sản phẩm sữa tươi, sữa chua và sữa hạt.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S06_BTVN_M2_BT1_[MãSinhViên]`.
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

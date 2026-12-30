# Bài tập về nhà: Milestone 3 - Phát hiện ngoại lai doanh số và tách danh sách cách ly (Quarantine Log)

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Milestone 3 - Phát hiện ngoại lai doanh số và tách danh sách cách ly (Quarantine Log) vào giải quyết bài toán kinh doanh cụ thể tại Hệ thống Bán lẻ FPT Shop (FPT Retail).
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại Hệ thống Bán lẻ FPT Shop (FPT Retail), bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 02):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1GIx7iILYcSHaFTX4721spEWz8nczzZVS)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`fpt_shop_raw_sales.csv`** *(365 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1ewW8iCAhdnuQPei3fy94StGogpLmo0cm4k50n0vrhpg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1t9FCn2Xknqzu1tWU7I9B9GzQ05LLC6C5/view)
  - **`fpt_shop_store_master.csv`** *(30 dòng, 8 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1wZTL1JRFcp9UZOCiAIp67A7zorKmvgh8gVc8Pj1SIj8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1eJOU4Y3XJdpIeqY_hLJ1th_uLZWGCE_-/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1_CXj39zMWc4uuvCLdyN8QBCMudcCYXlO/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `fpt_shop_raw_sales.csv` (5/365 dòng đầu)
| Order_ID | Order_Date | Store_ID | Customer_ID | Product_Category | Product_Name | Sales_Channel | Quantity |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| ORD_10001 | 2024-10-28 | FPT_003 | CUST_1052 | Laptop | Dell Inspiron 15 | Shopee_Mall | 2 |
| ORD_10002 | 2024-10-07 | FPT_006 | CUST_1344 | Phu kien | Chuot Logitech M331 | Telesales | 1 |
| ORD_10003 | 2024-10-06 | FPT_018 | CUST_1237 | Dien thoai | Samsung Galaxy S24 Ultra | Shopee_Mall | 2 |
| ORD_10004 | 2024-10-25 | FPT_022 | CUST_1398 | Gia dung thong minh | Robot hut bui Dreame D9 | POS_Store | 1 |
| ORD_10005 | 2024-10-07 | FPT_013 | CUST_1291 | Dien thoai | Xiaomi 14 5G | Telesales | 1 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `fpt_shop_store_master.csv` (5/30 dòng đầu)
| Store_ID | Store_Name | Region | Province | Manager | Store_Tier | Open_Date | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FPT_001 | FPT Shop Ha Noi 1 | Mien Bac | Ha Noi | Nguyen Van B | Flagship | 2018-03-07 | Active |
| FPT_002 | FPT Shop Nghe An 2 | Mien Trung | Nghe An | Nguyen Van C | Flagship | 2018-05-11 | Active |
| FPT_003 | FPT Shop Binh Duong 3 | Mien Nam | Binh Duong | Nguyen Van D | Flagship | 2018-07-15 | Active |
| FPT_004 | FPT Shop Dak Lak 4 | Tay Nguyen | Dak Lak | Nguyen Van E | Mini | 2018-09-18 | Active |
| FPT_005 | FPT Shop Ca Mau 5 | Mien Tay | Ca Mau | Nguyen Van F | Flagship | 2018-11-22 | Active |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
1. **Tổng số bản ghi ban đầu:** 365 dòng (gồm 360 dòng phát sinh + 5 dòng nhân bản lặp lại).
2. **Danh mục bất thường cần Agent phát hiện và cách ly (Quarantine Filter):**
   - **Bản ghi trùng lặp (Duplicate rows):** 5 bản ghi lặp hoàn toàn.
   - **Bản ghi khuyết thiếu mã khách hàng (`Customer_ID` is null):** 7 bản ghi.
   - **Bản ghi lỗi định dạng ngày (`DD/MM/YYYY` hoặc `MM-DD-YYYY`):** 6 bản ghi.
   - **Bản ghi có khoảng trắng thừa (`Product_Name`):** 5 bản ghi.
   - **Bản ghi có số lượng âm (`Quantity <= 0`):** 3 bản ghi (trả hàng).
   - **Bản ghi vi phạm khóa ngoại (`Store_ID` không tồn tại trong Master):** 3 bản ghi (`FPT_990`, `FPT_991`, `FPT_993`).
   - **Bản ghi chiết khấu ngoại lai (`Discount_Pct > 50%`):** 2 bản ghi.
3. **Control Totals sau làm sạch (Clean Dataset):**
   - Tổng số bản ghi đạt chuẩn đưa vào phân tích: **340 bản ghi**.
   - Tổng số bản ghi chuyển vào phân vùng cách ly (Quarantine): **25 bản ghi**.

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (10 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone (40 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Phát hiện ngoại lai doanh số bán lẻ bằng quy tắc nghiệp vụ và phương pháp thống kê, chuyển các bản ghi lỗi vào phân vùng cách ly (Quarantine Store).
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (10 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Hệ thống Bán lẻ FPT Shop (FPT Retail), nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp danh sách cách ly lỗi (quarantine_records.csv) kèm mã định danh lỗi phân loại (ERR_01 đến ERR_05).
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S02_BTVN_M3_BT1_[MãSinhViên]`.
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

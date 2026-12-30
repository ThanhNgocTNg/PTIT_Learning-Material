# Bài tập về nhà: Milestone 4 - Xây dựng kịch bản trình bày Executive Dashboard theo nguyên lý Minto Pyramid

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Milestone 4 - Xây dựng kịch bản trình bày Executive Dashboard theo nguyên lý Minto Pyramid vào giải quyết bài toán kinh doanh cụ thể tại Tập đoàn Vàng bạc Đá quý DOJI.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại Tập đoàn Vàng bạc Đá quý DOJI, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 13):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1bX7dLGbm2at3jszC8I61l9gIj4aOc17R)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`doji_store_transactions.csv`** *(450 dòng, 19 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/14GDHCATlnB5gFQORCTzn04Oo-j7KKIpRJkQDDlQYPhc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1wgINF1aZ6kWHodw5dWUn1wrk7Nv5LoC2/view)
  - **`doji_regional_target.csv`** *(30 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1wrGZ4QkbJGd1tp3-CM3siYRQC91reecWfHFvu5v7HHw/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/12YovLzbUecnkr0TKAgvWLvmXSYJm2U67/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1rMM-fyT4zPELbXZR5hJFQdrGmsxw19WR/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `doji_store_transactions.csv` (5/450 dòng đầu)
| Transaction_ID | Branch_ID | Branch_Name | Region | Product_Line | Gold_Type | Customer_Segment | Quantity_Pieces |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DOJI_TX_50001 | DOJI_BR_002 | Trung tam Vang bac Trang suc DOJI 2 | Central | Dong ho Cao cap | Luxury_Watch | Walk_In_Retail | 1 |
| DOJI_TX_50002 | DOJI_BR_003 | Trung tam Vang bac Trang suc DOJI 3 | South | Trang suc Kim cuong | Diamond_18K | Wedding_Couple | 2 |
| DOJI_TX_50003 | DOJI_BR_004 | Trung tam Vang bac Trang suc DOJI 4 | South | Trang suc Cuoi Wedding Land | Gold_18K | Wedding_Couple | 1 |
| DOJI_TX_50004 | DOJI_BR_005 | Trung tam Vang bac Trang suc DOJI 5 | South | Vang 24K | Au_9999 | Wedding_Couple | 1 |
| DOJI_TX_50005 | DOJI_BR_006 | Trung tam Vang bac Trang suc DOJI 6 | North | Dong ho Cao cap | Luxury_Watch | Wedding_Couple | 1 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `doji_regional_target.csv` (5/30 dòng đầu)
| Branch_ID | Branch_Name | Region | Province | Store_Tier | Monthly_Target_VND | Monthly_Rent_VND | Staff_Count |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DOJI_BR_001 | Trung tam Vang bac Trang suc DOJI 1 | North | Ha Noi | Flagship_Tower | 3,756,000,000 | 170,871,489 | 32 |
| DOJI_BR_002 | Trung tam Vang bac Trang suc DOJI 2 | Central | Hai Phong | Flagship_Tower | 1,965,000,000 | 122,526,049 | 39 |
| DOJI_BR_003 | Trung tam Vang bac Trang suc DOJI 3 | South | Da Nang | Flagship_Tower | 4,575,000,000 | 339,378,767 | 32 |
| DOJI_BR_004 | Trung tam Vang bac Trang suc DOJI 4 | South | Hue | Flagship_Tower | 2,116,000,000 | 341,560,582 | 34 |
| DOJI_BR_005 | Trung tam Vang bac Trang suc DOJI 5 | South | TP Ho Chi Minh | Flagship_Tower | 2,311,000,000 | 239,016,542 | 23 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `doji_store_transactions.csv` (450 giao dịch) & `doji_regional_target.csv` (30 chi nhánh):**
  - Tổng Doanh thu thực tế toàn chuỗi (`SUM(Transaction_Value)`): **37,754,800,000 VNĐ**
  - Tổng Chỉ tiêu doanh thu kế hoạch (`SUM(Monthly_Target_VND)`): **40,080,000,000 VNĐ** *(Tỷ lệ hoàn thành kế hoạch toàn chuỗi = **94.2%**)*
  - Tổng Lợi nhuận gộp toàn chuỗi (`SUM(Gross_Profit)`): **6,153,280,130 VNĐ**
  - Biên lợi nhuận gộp bình quân gia quyền: **16.30%**
  - Điểm hài lòng trung bình (`MEAN(Satisfaction_Score)`): **4.40 / 5.0**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (10 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone (40 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Cấu trúc hóa nội dung báo cáo quản trị điều hành theo nguyên tắc Kim tự tháp Minto (Thông điệp trọng tâm đặt trước, các lập luận và số liệu bổ trợ đặt sau).
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (10 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Tập đoàn Vàng bạc Đá quý DOJI, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Kịch bản tóm tắt điều hành (Executive Summary Narrative) mạch lạc, súc tích dành cho Tổng Giám đốc.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S13_BTVN_M4_BT1_[MãSinhViên]`.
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

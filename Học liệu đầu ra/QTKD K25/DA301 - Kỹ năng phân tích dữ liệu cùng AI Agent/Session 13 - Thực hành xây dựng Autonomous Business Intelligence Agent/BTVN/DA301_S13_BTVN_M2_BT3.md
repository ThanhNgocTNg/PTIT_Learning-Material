# Bài tập về nhà: Đối chiếu tiến độ hoàn thành mục tiêu tháng và xếp hạng hiệu suất 10 trung tâm vàng bạc DOJI

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S13_BTVN_M2_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent
- **Mức độ:** Mức 2: Phân tích (PT - Trung bình)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Tập đoàn Vàng bạc Đá quý DOJI, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Phân tích Hiệu suất Chi nhánh (Branch Performance Analyst) tại Tập đoàn Vàng bạc Đá quý DOJI.
- **Tình huống phát sinh:** Ban điều hành DOJI cần bảng xếp hạng minh bạch 10 trung tâm (`Branch_ID`) dựa trên tỷ lệ đạt chỉ tiêu tháng `Achievement_% = (Actual_Revenue / Monthly_Target_VND) * 100%` đồng thời đối chiếu với tổng lợi nhuận gộp đóng góp.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 13):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1bX7dLGbm2at3jszC8I61l9gIj4aOc17R)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`doji_store_transactions.csv`** *(450 dòng, 19 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/14GDHCATlnB5gFQORCTzn04Oo-j7KKIpRJkQDDlQYPhc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1wgINF1aZ6kWHodw5dWUn1wrk7Nv5LoC2/view)
  - **`doji_regional_target.csv`** *(30 dòng, 11 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1wrGZ4QkbJGd1tp3-CM3siYRQC91reecWfHFvu5v7HHw/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/12YovLzbUecnkr0TKAgvWLvmXSYJm2U67/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1rMM-fyT4zPELbXZR5hJFQdrGmsxw19WR/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `doji_store_transactions.csv` (5/450 dòng đầu)
| Transaction_ID | Branch_ID | Branch_Name | Region | Product_Line | Customer_Segment | Transaction_Value | Gross_Profit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DOJI_TX_50001 | DOJI_BR_002 | Trung tam Vang bac Trang suc DOJI 2 | Central | Dong ho Cao cap | Walk_In_Retail | 37,900,000 | 7,849,090 |
| DOJI_TX_50002 | DOJI_BR_003 | Trung tam Vang bac Trang suc DOJI 3 | South | Trang suc Kim cuong | Wedding_Couple | 151,300,000 | 42,575,820 |
| DOJI_TX_50003 | DOJI_BR_004 | Trung tam Vang bac Trang suc DOJI 4 | South | Trang suc Cuoi Wedding Land | Wedding_Couple | 38,200,000 | 9,962,560 |
| DOJI_TX_50004 | DOJI_BR_005 | Trung tam Vang bac Trang suc DOJI 5 | South | Vang 24K | Wedding_Couple | 102,500,000 | 3,362,000 |
| DOJI_TX_50005 | DOJI_BR_006 | Trung tam Vang bac Trang suc DOJI 6 | North | Dong ho Cao cap | Wedding_Couple | 40,300,000 | 9,539,010 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `doji_regional_target.csv` (5/30 dòng đầu)
| Branch_ID | Branch_Name | Region | Monthly_Target_VND | Province | Store_Tier | Monthly_Rent_VND | Staff_Count |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DOJI_BR_001 | Trung tam Vang bac Trang suc DOJI 1 | North | 3,756,000,000 | Ha Noi | Flagship_Tower | 170,871,489 | 32 |
| DOJI_BR_002 | Trung tam Vang bac Trang suc DOJI 2 | Central | 1,965,000,000 | Hai Phong | Flagship_Tower | 122,526,049 | 39 |
| DOJI_BR_003 | Trung tam Vang bac Trang suc DOJI 3 | South | 4,575,000,000 | Da Nang | Flagship_Tower | 339,378,767 | 32 |
| DOJI_BR_004 | Trung tam Vang bac Trang suc DOJI 4 | South | 2,116,000,000 | Hue | Flagship_Tower | 341,560,582 | 34 |
| DOJI_BR_005 | Trung tam Vang bac Trang suc DOJI 5 | South | 2,311,000,000 | TP Ho Chi Minh | Flagship_Tower | 239,016,542 | 23 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `doji_store_transactions.csv` (450 giao dịch) & `doji_regional_target.csv` (30 chi nhánh):**
  - Tổng Doanh thu thực tế toàn chuỗi (`SUM(Transaction_Value)`): **37,754,800,000 VNĐ**
  - Tổng Chỉ tiêu doanh thu kế hoạch (`SUM(Monthly_Target_VND)`): **40,080,000,000 VNĐ** *(Tỷ lệ hoàn thành kế hoạch toàn chuỗi = **94.2%**)*
  - Tổng Lợi nhuận gộp toàn chuỗi (`SUM(Gross_Profit)`): **6,153,280,130 VNĐ**
  - Biên lợi nhuận gộp bình quân gia quyền: **16.30%**
  - Điểm hài lòng trung bình (`MEAN(Satisfaction_Score)`): **4.40 / 5.0**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `doji_store_transactions.csv, doji_regional_target.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`Transaction_ID, Branch_ID, Branch_Name, Region, Product_Line, Customer_Segment, Transaction_Value, Gross_Profit, Margin_Percentage, Sales_Rep_ID, Satisfaction_Score | Branch_ID, Branch_Name, Region, Monthly_Target_VND`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Nối bảng tổng hợp từ `doji_store_transactions.csv` với `doji_regional_target.csv` theo khóa `Branch_ID` trong Python Sandbox; tính `Actual_Revenue`, `Monthly_Target_VND`, `Revenue_Gap_VND`, `Achievement_%` và `Gross_Profit` cho từng chi nhánh; phân nhóm chi nhánh Vượt chỉ tiêu (`>= 100%`), Cận đạt (`80-99%`) và Cần cảnh báo (`< 80%`).
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý Tập đoàn Vàng bạc Đá quý DOJI.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 500 - 650 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Tập đoàn Vàng bạc Đá quý DOJI.
- **Sản phẩm kỹ thuật đặc thù của bài:** Bảng xếp hạng đầy đủ 10 trung tâm DOJI theo tỷ lệ đạt mục tiêu và lợi nhuận gộp kèm danh sách chi nhánh cần hỗ trợ.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S13_BTVN_M2_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `doji_store_transactions.csv, doji_regional_target.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bảng xếp hạng đầy đủ 10 trung tâm DOJI theo tỷ lệ đạt mục tiêu và lợi nhuận gộp kèm danh sách chi nhánh cần hỗ trợ. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Tập đoàn Vàng bạc Đá quý DOJI, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (500 - 650 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S13_BTVN_M2_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

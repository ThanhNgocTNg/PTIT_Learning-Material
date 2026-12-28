# Bài tập về nhà: Xây dựng cơ chế tự động phát hiện giao dịch dị biệt và chốt kiểm duyệt Human-in-the-loop cho BI Agent DOJI

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S13_BTVN_M3_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent
- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC - Khá)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Tập đoàn Vàng bạc Đá quý DOJI, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Tự động hóa BI (BI Automation Specialist) tại Tập đoàn Vàng bạc Đá quý DOJI.
- **Tình huống phát sinh:** Khi Autonomous BI Agent tự động tổng hợp dữ liệu giao dịch trang sức giá trị lớn (hàng trăm triệu đồng/đơn), bất kỳ sai sót nhập liệu nào về `Transaction_Value`, `Gross_Profit` hay `Satisfaction_Score` thấp bất thường đều cần được tự động cô lập và kiểm duyệt.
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
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `doji_store_transactions.csv, doji_regional_target.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`Transaction_ID, Branch_ID, Branch_Name, Region, Product_Line, Customer_Segment, Transaction_Value, Gross_Profit, Margin_Percentage, Sales_Rep_ID, Satisfaction_Score | Branch_ID, Branch_Name, Region, Monthly_Target_VND`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ: (1) Áp dụng quy tắc Tukey IQR và ngưỡng nghiệp vụ (`Margin_Percentage <= 0` hoặc `> 60%`, `Satisfaction_Score <= 2`) quét toàn bộ 450 giao dịch trong `doji_store_transactions.csv` qua Sandbox; (2) Phân loại các bản ghi gắn cờ thành 2 nhóm: Giao dịch VIP giá trị cao (cần xác nhận không xóa) và Giao dịch rủi ro chất lượng/trải nghiệm (cần cảnh báo Giám đốc chi nhánh); (3) Thiết kế luồng Human-in-the-loop duyệt báo cáo trước khi gửi Hội đồng Quản trị; (4) Đề xuất cấu trúc bảng cảnh báo tự động đặt trên trang đầu Dashboard.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Tập đoàn Vàng bạc Đá quý DOJI (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Tập đoàn Vàng bạc Đá quý DOJI, nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 600 - 750 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Tập đoàn Vàng bạc Đá quý DOJI.
- **Sản phẩm kỹ thuật đặc thù của bài:** Danh sách giao dịch gắn cờ phân loại 2 nhóm, luồng kiểm duyệt Human-in-the-loop và thiết kế khối cảnh báo Dashboard.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S13_BTVN_M3_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `doji_store_transactions.csv, doji_regional_target.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Danh sách giao dịch gắn cờ phân loại 2 nhóm, luồng kiểm duyệt Human-in-the-loop và thiết kế khối cảnh báo Dashboard. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Tập đoàn Vàng bạc Đá quý DOJI, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (600 - 750 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S13_BTVN_M3_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

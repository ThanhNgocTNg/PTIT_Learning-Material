# Bài tập về nhà: Xây dựng bộ quy tắc phòng ngừa lỗi tại nguồn (Input Validation Rules) cho hệ thống POS FPT Shop

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S02_BTVN_M4_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 02 - Thực hành xây dựng Data Quality & Preparation Agent
- **Mức độ:** Mức 4: Sáng tạo (ST - Giỏi)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Hệ thống Bán lẻ FPT Shop (FPT Retail), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên gia Tư vấn Vận hành Dữ liệu (Data Operations Consultant) tại Hệ thống Bán lẻ FPT Shop (FPT Retail).
- **Tình huống phát sinh:** Việc làm sạch dữ liệu ở khâu hậu kỳ tốn nhiều thời gian xử lý ngoại lệ. Ban lãnh đạo FPT Shop muốn chuyển sang kiểm soát chất lượng ngay tại thời điểm nhân viên tạo đơn trên phần mềm POS.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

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
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `fpt_shop_raw_sales.csv, fpt_shop_store_master.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`Order_ID, Order_Date, Store_ID, Customer_ID, Product_Category, Quantity, Unit_Price, Payment_Method | Store_ID, Store_Name, Region, Manager, Status`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ: (1) Tổng hợp tần suất và thiệt hại dữ liệu của từng nhóm lỗi thực tế tìm thấy trong `fpt_shop_raw_sales.csv`; (2) Thiết kế bộ 8 quy tắc kiểm tra nhập liệu bắt buộc tại nguồn POS (Dropdown cố định cho `Product_Category`, Mask ngày ISO, chặn `Quantity <= 0`, cảnh báo xác nhận 2 lớp cho đơn `> 150 triệu VNĐ`); (3) Ước lượng mức cải thiện tỷ lệ `Clean_Yield_Rate_%` sau khi áp dụng; (4) Lập lộ trình triển khai 3 giai đoạn cùng tiêu chí đo lường KPI chất lượng dữ liệu cho cửa hàng trưởng.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Hệ thống Bán lẻ FPT Shop (FPT Retail) (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Hệ thống Bán lẻ FPT Shop (FPT Retail), nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 650 - 800 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Hệ thống Bán lẻ FPT Shop (FPT Retail).
- **Sản phẩm kỹ thuật đặc thù của bài:** Tài liệu đặc tả 8 quy tắc kiểm soát POS tại nguồn kèm bảng lượng hóa mức giảm lỗi dự kiến và KPI chất lượng dữ liệu cho chi nhánh.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S02_BTVN_M4_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `fpt_shop_raw_sales.csv, fpt_shop_store_master.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Tài liệu đặc tả 8 quy tắc kiểm soát POS tại nguồn kèm bảng lượng hóa mức giảm lỗi dự kiến và KPI chất lượng dữ liệu cho chi nhánh. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Hệ thống Bán lẻ FPT Shop (FPT Retail), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (650 - 800 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S02_BTVN_M4_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

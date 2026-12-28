# Bài tập về nhà: Đối chiếu lợi nhuận thực tế từng ngày với công thức hạch toán từ bảng giá vốn thực phẩm tươi sống Co.opmart

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S11_BTVN_M1_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 11 - Thực hành xây dựng Predictive Analytics Agent
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB - Dễ)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Hệ thống Siêu thị Co.opmart (Saigon Co.op), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Kiểm định Dữ liệu Bán lẻ (Retail Data Analyst) tại Hệ thống Siêu thị Co.opmart (Saigon Co.op).
- **Tình huống phát sinh:** Để đảm bảo số liệu đầu vào của mô hình dự báo Newsvendor hoàn toàn chính xác, đội dữ liệu Co.opmart cần đối soát cột `Net_Daily_Profit` trên 1,092 dòng giao dịch (52 tuần) với cấu trúc giá vốn, giá bán và giá thanh lý cuối ngày trong `coopmart_fresh_inventory.csv`.
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 11):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1cKMhDk07XSwMdt2amkoLUWZjSNw36df9)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`coopmart_fresh_daily_sales.csv`** *(1,092 dòng, 16 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1YUoXFDv3Hkuo9G46SlPd0252n04hZvf8QPeert-pzUs/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1WmwFJ5TPd91wsO2z0jhHYGabD1JW8SKd/view)
  - **`coopmart_fresh_inventory.csv`** *(25 dòng, 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1uPUIUhTXW31zJ8uEpdugX2e2WW7G2nz56Ic3xR_zsO4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1x_Wb_ZGIO8-6z-YshZeNWGlfa4DfQ2w2/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1JZJ1HnKWxmUfFUPnxtQ6wBLZY08ssvgH/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `coopmart_fresh_daily_sales.csv` (5/1,092 dòng đầu)
| Date | Store_Name | Item_SKU | Item_Name | Category | Order_Stock_Kg | Actual_Demand_Kg | Sold_Kg |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 2024-01-01 | Co.opmart Cong Quynh | SKU_FRESH_01 | Thit heo ba roi Vissan | Thịt Tươi | 91.7 | 92.7 | 91.7 |
| 2024-01-01 | Co.opmart Cong Quynh | SKU_FRESH_03 | Ca hoi Nauy tuoi nguyen con | Thủy Hải Sản | 68.4 | 72.8 | 68.4 |
| 2024-01-01 | Co.opmart Cong Quynh | SKU_FRESH_05 | Rau cai ngot Co.op Organic | Rau Củ | 135.3 | 120.4 | 120.4 |
| 2024-01-02 | Co.opmart Phan Van Tri | SKU_FRESH_01 | Thit heo ba roi Vissan | Thịt Tươi | 98.4 | 97.9 | 97.9 |
| 2024-01-02 | Co.opmart Phan Van Tri | SKU_FRESH_03 | Ca hoi Nauy tuoi nguyen con | Thủy Hải Sản | 78.3 | 68.9 | 68.9 |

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
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp tệp `coopmart_fresh_daily_sales.csv, coopmart_fresh_inventory.csv` vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`Date, Store_Name, Item_SKU, Item_Name, Category, Order_Stock_Kg, Actual_Demand_Kg, Sold_Kg, Wastage_Kg, Stockout_Occurred, Lost_Sales_Kg, Net_Daily_Profit | Item_SKU, Item_Name, Category, Shelf_Life_Days, Cost_Price, Selling_Price, Salvage_Value`) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Nối `coopmart_fresh_daily_sales.csv` với `coopmart_fresh_inventory.csv` theo `Item_SKU` trong Sandbox; kiểm tra các đẳng thức `Sold_Kg = min(Order_Stock_Kg, Actual_Demand_Kg)`, `Wastage_Kg = max(0, Order_Stock_Kg - Actual_Demand_Kg)`, `Lost_Sales_Kg = max(0, Actual_Demand_Kg - Order_Stock_Kg)` và đối chiếu lợi nhuận ròng theo `Selling_Price`, `Cost_Price`, `Salvage_Value` cho 7 mã SKU.
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý Hệ thống Siêu thị Co.opmart (Saigon Co.op).

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 450 - 600 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Hệ thống Siêu thị Co.opmart (Saigon Co.op).
- **Sản phẩm kỹ thuật đặc thù của bài:** Báo cáo kiểm định đẳng thức số học cho 1,092 dòng dữ liệu tươi sống và bảng thông số biên lãi 7 mã SKU Co.opmart.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S11_BTVN_M1_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `coopmart_fresh_daily_sales.csv, coopmart_fresh_inventory.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Báo cáo kiểm định đẳng thức số học cho 1,092 dòng dữ liệu tươi sống và bảng thông số biên lãi 7 mã SKU Co.opmart. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Hệ thống Siêu thị Co.opmart (Saigon Co.op), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (450 - 600 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S11_BTVN_M1_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

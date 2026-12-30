# Bài tập về nhà: Kiểm chứng hiệu quả tài chính của mô hình Newsvendor tối ưu Q* so với lịch sử đặt hàng Co.opmart

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S11_BTVN_M3_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 11 - Thực hành xây dựng Predictive Analytics Agent
- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC - Khá)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Hệ thống Siêu thị Co.opmart (Saigon Co.op), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Tối ưu hóa Tồn kho (Inventory Optimization Analyst) tại Hệ thống Siêu thị Co.opmart (Saigon Co.op).
- **Tình huống phát sinh:** Để thuyết phục Ban Giám đốc Saigon Co.op triển khai Predictive Analytics Agent, đội dự án cần chạy kiểm thử hồi cứu (Backtest) chứng minh lượng đặt hàng tối ưu `Q*` theo công thức Newsvendor thực sự mang lại tổng lợi nhuận cao hơn lượng đặt thủ công `Order_Stock_Kg`.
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
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `coopmart_fresh_daily_sales.csv, coopmart_fresh_inventory.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`Date, Store_Name, Item_SKU, Item_Name, Category, Order_Stock_Kg, Actual_Demand_Kg, Sold_Kg, Wastage_Kg, Stockout_Occurred, Lost_Sales_Kg, Net_Daily_Profit | Item_SKU, Item_Name, Category, Shelf_Life_Days, Cost_Price, Selling_Price, Salvage_Value`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ: (1) Tính `Cu`, `Co`, tỷ lệ tới hạn `CF = Cu / (Cu + Co)`, giá trị chuẩn hóa `z = norm.ppf(CF)` và lượng đặt tối ưu `Q* = Mean + z * SD` cho 7 mã SKU trong Python Sandbox; (2) Chạy mô phỏng áp dụng `Q*` trở lại trên chính tập dữ liệu nhu cầu lịch sử `Actual_Demand_Kg` của 1,092 bản ghi (52 tuần); (3) So sánh tổng `Wastage_Kg`, tổng `Lost_Sales_Kg` và tổng `Net_Daily_Profit` giữa Cách đặt cũ và Mô hình Newsvendor `Q*`; (4) Rút ra kết luận định lượng về mức cải thiện lợi nhuận (%) và tỷ lệ giảm rác thải thực phẩm.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Hệ thống Siêu thị Co.opmart (Saigon Co.op) (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Hệ thống Siêu thị Co.opmart (Saigon Co.op), nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 600 - 750 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Hệ thống Siêu thị Co.opmart (Saigon Co.op).
- **Sản phẩm kỹ thuật đặc thù của bài:** Bảng Backtest đối chiếu Lợi nhuận & Tỷ lệ hủy hàng giữa Quy trình cũ vs Mô hình Newsvendor `Q*` cho 7 SKU.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S11_BTVN_M3_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `coopmart_fresh_daily_sales.csv, coopmart_fresh_inventory.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bảng Backtest đối chiếu Lợi nhuận & Tỷ lệ hủy hàng giữa Quy trình cũ vs Mô hình Newsvendor `Q*` cho 7 SKU. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Hệ thống Siêu thị Co.opmart (Saigon Co.op), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (600 - 750 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S11_BTVN_M3_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

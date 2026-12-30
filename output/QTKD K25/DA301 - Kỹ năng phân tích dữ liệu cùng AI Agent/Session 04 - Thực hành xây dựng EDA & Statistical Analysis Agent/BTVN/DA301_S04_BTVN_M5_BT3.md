# Bài tập về nhà: Thiết kế khung phân tích Ma trận BCG mở rộng kết hợp điểm hài lòng khách hàng cho thực đơn Phúc Long

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S04_BTVN_M5_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent
- **Mức độ:** Mức 5: Thiết kế (TK - Xuất sắc)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Kiến trúc sư Chiến lược Sản phẩm & Dữ liệu (Product Analytics Architect) tại Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea).
- **Tình huống phát sinh:** Trước kỳ tái cơ cấu thực đơn quý mới, Giám đốc Sản phẩm Phúc Long cần một mô hình định vị khoa học cho toàn bộ 15 mã SKU dựa trên 3 trục định lượng: Tốc độ tiêu thụ (`Quantity`), Biên lợi nhuận thực sau chiết khấu (`Actual_Margin_%`) và Đánh giá khách hàng (`Customer_Rating`).
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 04):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1A8q0kZvDy_JFJ7-N-Q7TRAGmzvgpEzc0)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`phuclong_pos_orders.csv`** *(460 dòng, 12 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/120JGls_onrGAqn4Rk0hEvb1ly-DmrLbRzP0VMMiSU9Y/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1dWMWpHYerOHPlj5SpscOFw4Z_0DL3gdg/view)
  - **`phuclong_customer_ratings.csv`** *(460 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1guZHg7Fzgh9f0yCdY23OZ8OV_d2NWjI4ZtTyhIkjoMM/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/14WVPx7l_TFHlRycL-lhM8A9Oefpraz0y/view)
  - **`phuclong_menu_items.csv`** *(35 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/14Dovz963429Iicov1vYTYsLzscl1pKWgiw6h7iah7yg/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1Chl22qr1Jqn5tLs4sIPrfDUxW5Dus6hZ/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1HR_ANpp76mB_GJ8hJQ3Tjs5R_UUvnbrB/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `phuclong_pos_orders.csv` (5/460 dòng đầu)
| Order_Code | Store_Code | Store_Format | Order_Channel | Order_Date | Hour_Of_Day | SKU | Quantity |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PL_ORD_10001 | PL_STR_13 | Kiosk_Express | Dine_In | 2024-10-21 | 11 | SKU_PL_16 | 1 |
| PL_ORD_10002 | PL_STR_15 | Kiosk_Express | Dine_In | 2024-10-02 | 19 | SKU_PL_19 | 1 |
| PL_ORD_10003 | PL_STR_07 | Kiosk_Express | GrabFood | 2024-10-26 | 9 | SKU_PL_02 | 1 |
| PL_ORD_10004 | PL_STR_08 | Kiosk_Express | Dine_In | 2024-10-18 | 12 | SKU_PL_21 | 2 |
| PL_ORD_10005 | PL_STR_14 | Street_Front | Dine_In | 2024-10-28 | 12 | SKU_PL_20 | 2 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `phuclong_customer_ratings.csv` (5/460 dòng đầu)
| Rating_ID | Order_Code | Customer_Rating | Prep_Wait_Minutes | Feedback_Tag | Survey_Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| PL_RAT_10001 | PL_ORD_10001 | 4.50 | 13 | Phuc_Vu_Nhanh_Than_Thien | QR_Receipt_Survey |
| PL_RAT_10002 | PL_ORD_10002 | 4.50 | 14 | Phuc_Vu_Nhanh_Than_Thien | PhucLong_Member_App |
| PL_RAT_10003 | PL_ORD_10003 | 4 | 15 | Da_Hoi_Tan_Khi_Giao | GrabFood_App_Review |
| PL_RAT_10004 | PL_ORD_10004 | 4 | 17 | Cho_Hoi_Lau_Gio_Cao_Diem | QR_Receipt_Survey |
| PL_RAT_10005 | PL_ORD_10005 | 4.50 | 15 | Phuc_Vu_Nhanh_Than_Thien | PhucLong_Member_App |

#### Bảng 3.3: Trích xuất mẫu dữ liệu `phuclong_menu_items.csv` (5/35 dòng đầu)
| SKU | Item_Name | Category | Base_Cost | Selling_Price | Margin_Pct |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SKU_PL_01 | Tra Sua Phuc Long | Tra Sua | 12,000 | 45,000 | 73.33 |
| SKU_PL_02 | Tra Dao Cam Sa | Tra Trai Cay | 11,000 | 50,000 | 78 |
| SKU_PL_03 | Tra Vai Sen | Tra Trai Cay | 11,500 | 50,000 | 77 |
| SKU_PL_04 | Tra Oolong Sua | Tra Sua | 13,000 | 48,000 | 72.92 |
| SKU_PL_05 | Tra Lai Dac Biet | Tra Nguyen Ban | 8,000 | 35,000 | 77.14 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `phuclong_pos_orders.csv` (460 đơn):**
  - Tổng doanh thu thuần (`SUM(Net_Amount)`): **31,823,000 VNĐ**
  - Tổng sản lượng món bán (`SUM(Quantity)`): **683 sản phẩm**
  - Tỷ lệ đơn giao hàng qua ứng dụng (`GrabFood` / `ShopeeFood`): **47.4%**
  - Món Best-seller đóng góp doanh thu lớn nhất: Trà Sữa Phúc Long (`SKU_PL_01`) và Trà Đào Cam Sả (`SKU_PL_02`).
- **Tệp `phuclong_customer_ratings.csv` (460 phiếu đánh giá):**
  - Điểm hài lòng trung bình toàn chuỗi (`MEAN(Customer_Rating)`): **4.40 / 5.0 điểm**
  - Thời gian chờ trung bình (`MEAN(Prep_Wait_Minutes)`): **12.47 phút**
  - Tỷ lệ đơn hàng đạt đánh giá tích cực (`Customer_Rating >= 4.0`): **89.3%**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `phuclong_pos_orders.csv, phuclong_customer_ratings.csv, phuclong_menu_items.csv` (kết nối theo khóa `Order_Code` và `SKU`) vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`Order_Code, Store_Code, Store_Format, Order_Channel, Order_Date, Hour_Of_Day, SKU, Quantity, Unit_Price, Discount_Amount, Net_Amount, Payment_Type` (`phuclong_pos_orders.csv`) | `Rating_ID, Order_Code, Customer_Rating, Prep_Wait_Minutes, Feedback_Tag, Survey_Source` (`phuclong_customer_ratings.csv`) | `SKU, Item_Name, Category, Base_Cost, Selling_Price, Margin_Pct` (`phuclong_menu_items.csv`)) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ thiết kế: (1) Tính toán đồng thời 3 trục chỉ số cho toàn bộ các mã SKU hiện có trong `phuclong_pos_orders.csv` và `phuclong_menu_items.csv`; (2) Thiết lập ngưỡng phân chia 4 góc phần tư (Ngôi sao, Bò sữa, Dấu hỏi, Nhóm cần tái cấu trúc) theo giá trị `Median` để chống nhiễu ngoại lai; (3) Định vị từng mã SKU vào đúng nhóm chiến lược; (4) Xây dựng bản kế hoạch hành động cụ thể cho từng nhóm SKU (giữ giá, đẩy combo, tối ưu giá vốn hoặc loại bỏ).
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea) (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea), nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 700 - 850 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea).
- **Sản phẩm kỹ thuật đặc thù của bài:** Bảng định vị toàn bộ 15 SKU theo Ma trận 3 trục và Bản kế hoạch tái cơ cấu thực đơn quý mới cho Phúc Long.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S04_BTVN_M5_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `phuclong_pos_orders.csv, phuclong_customer_ratings.csv, phuclong_menu_items.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Bảng định vị toàn bộ 15 SKU theo Ma trận 3 trục và Bản kế hoạch tái cơ cấu thực đơn quý mới cho Phúc Long. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (700 - 850 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S04_BTVN_M5_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

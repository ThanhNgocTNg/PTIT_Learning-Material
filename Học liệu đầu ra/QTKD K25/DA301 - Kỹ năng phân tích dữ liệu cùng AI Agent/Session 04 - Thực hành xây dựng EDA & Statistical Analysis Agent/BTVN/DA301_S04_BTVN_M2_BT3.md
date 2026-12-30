# Bài tập về nhà: Đánh giá mối liên hệ giữa quy mô đơn hàng, khung giờ và mức độ hài lòng khách hàng tại Phúc Long

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S04_BTVN_M2_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent
- **Mức độ:** Mức 2: Phân tích (PT - Trung bình)
- **Thời gian làm bài dự kiến:** Tối đa 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea), đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên viên Phân tích Trải nghiệm Khách hàng (CX Data Analyst) tại Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea).
- **Tình huống phát sinh:** Đội quản lý chất lượng Phúc Long nhận thấy điểm đánh giá `Customer_Rating` có dấu hiệu giảm ở một số khung giờ đông khách hoặc với những đơn có số lượng ly lớn (`Quantity`).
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
- **Nhiệm vụ 1: Khảo sát cấu trúc và tiền kiểm định dữ liệu đầu vào (10 phút)**
  - Nạp bộ tệp `phuclong_pos_orders.csv, phuclong_customer_ratings.csv, phuclong_menu_items.csv` (kết nối theo khóa `Order_Code` và `SKU`) vào môi trường làm việc của Google Antigravity Agent và đối chiếu đầy đủ các trường dữ liệu (`Order_Code, Store_Code, Store_Format, Order_Channel, Order_Date, Hour_Of_Day, SKU, Quantity, Unit_Price, Discount_Amount, Net_Amount, Payment_Type` (`phuclong_pos_orders.csv`) | `Rating_ID, Order_Code, Customer_Rating, Prep_Wait_Minutes, Feedback_Tag, Survey_Source` (`phuclong_customer_ratings.csv`) | `SKU, Item_Name, Category, Base_Cost, Selling_Price, Margin_Pct` (`phuclong_menu_items.csv`)) với tệp `datasets/DATA_DICTIONARY.md`.
  - Xác nhận số dòng, kiểu dữ liệu, tỷ lệ khuyết thiếu và các giá trị bất thường ban đầu trong Python Sandbox trước khi thực hiện phép tính.
- **Nhiệm vụ 2: Thực thi quy trình phân tích dữ liệu trọng tâm cùng AI Agent (25 phút)**
  - Điều phối AI Agent chạy tính toán trong môi trường Sandbox cô lập (cấm mô hình ngôn ngữ tự ước lượng số học) để hoàn thành yêu cầu cốt lõi: Chạy phân tích tương quan Spearman/Pearson giữa `Customer_Rating` với `Quantity`, `Hour_Of_Day`, `Discount_Amount` và `Net_Amount` trong Sandbox; thống kê điểm `Customer_Rating` trung bình theo từng `Order_Channel` và `Store_Format` để xác định điểm nghẽn dịch vụ.
  - Đối chiếu tổng đối soát (Control Total) nhằm đảm bảo độ chính xác số học 100% giữa bảng chi tiết và bảng tổng hợp.
- **Nhiệm vụ 3: Rút trích nhận định kinh doanh và đề xuất khuyến nghị vận hành (10 phút)**
  - Tóm tắt ít nhất 02 phát hiện định lượng có dẫn chứng số liệu rõ ràng từ kết quả phân tích.
  - Đề xuất tối thiểu 02 khuyến nghị hành động cụ thể, khả thi cho ban quản lý Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea).

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 500 - 650 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea).
- **Sản phẩm kỹ thuật đặc thù của bài:** Ma trận tương quan với `Customer_Rating` và bảng phân tích điểm hài lòng theo kênh bán hàng và định dạng cửa hàng.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S04_BTVN_M2_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `phuclong_pos_orders.csv, phuclong_customer_ratings.csv, phuclong_menu_items.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Ma trận tương quan với `Customer_Rating` và bảng phân tích điểm hài lòng theo kênh bán hàng và định dạng cửa hàng. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Chuỗi Cà phê và Trà Phúc Long (Phúc Long Coffee & Tea), dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (500 - 650 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S04_BTVN_M2_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

# Lesson 1: Cấu trúc dữ liệu kinh doanh

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Khái niệm Mô Hình Dữ Liệu Chiều (Dimensional Modeling)

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày định nghĩa Mô hình hóa Dữ liệu Chiều (Dimensional Modeling) do Ralph Kimball khởi xướng. Nêu vai trò và mối quan hệ giữa Bảng Sự kiện (Fact Table) và Bảng Chiều (Dimension Table) trong một kho dữ liệu phân tích.

**Tiêu chí đánh giá (Rubric):**
- Định nghĩa chuẩn xác mô hình chiều theo trường phái Ralph Kimball: 10 Điểm.
- Trình bày đặc điểm và vai trò của Bảng Sự kiện (Fact Table): 10 Điểm.
- Trình bày đặc điểm và vai trò của Bảng Chiều (Dimension Table) và mối liên kết khóa: 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Mô hình hóa Dữ liệu Chiều (Dimensional Modeling) là phương pháp thiết kế cơ sở dữ liệu phân tích do chuyên gia Ralph Kimball tiên phong, nhằm mục tiêu tối ưu hóa khả năng hiểu của người dùng nghiệp vụ và gia tăng vượt bậc tốc độ thực thi các câu lệnh truy vấn phân tích tổng hợp trên khối lượng dữ liệu khổng lồ.

Cấu trúc gồm hai thành phần cốt lõi:
1. Bảng Sự kiện (Fact Table): Là bảng trung tâm ghi nhận các biến cố, giao dịch kinh doanh đã phát sinh trong quá khứ (ví dụ: từng đơn hàng, từng lượt quét mã, từng lần thanh toán). Fact Table chứa hai loại cột:
   - Các khóa ngoại (Foreign Keys) liên kết đến các bảng chiều xung quanh.
   - Các độ đo định lượng (Numeric Measures) có thể tính toán số học (ví dụ: Số lượng bán, Doanh thu, Tiền giảm giá, Lợi nhuận gộp).
2. Bảng Chiều (Dimension Table): Là các bảng vệ tinh cung cấp bối cảnh, ngữ cảnh mô tả chi tiết cho các sự kiện trong Fact Table (Ai thực hiện, Mua sản phẩm gì, Ở kênh nào, Vào thời điểm nào). Dimension Table chứa khóa chính (Primary Key / Surrogate Key) và các thuộc tính văn bản mô tả (ví dụ: Tên khách hàng, Tỉnh thành, Phân loại sản phẩm, Nhóm tuổi).

Mối quan hệ: Bảng Sự kiện và Bảng Chiều được kết nối với nhau qua mối quan hệ Một - Nhiều (1-to-Many), trong đó một bản ghi trong Bảng Chiều có thể xuất hiện nhiều lần trong Bảng Sự kiện.

---

### Câu 2: So Sánh Mô Hình Ngôi Sao (Star Schema) và Mô Hình Bông Tuyết (Snowflake Schema)

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân biệt Mô hình Ngôi sao (Star Schema) và Mô hình Bông tuyết (Snowflake Schema). Phân tích ưu và nhược điểm của từng mô hình về tốc độ truy vấn, độ phức tạp của câu lệnh SQL và dung lượng lưu trữ.

**Tiêu chí đánh giá (Rubric):**
- So sánh chi tiết cấu trúc (mức độ chuẩn hóa của Dimension Table) giữa Star và Snowflake: 15 Điểm.
- Phân tích ưu nhược điểm về hiệu năng truy vấn, khả năng bảo trì và tài nguyên tính toán: 15 Điểm.
- Trình bày mạch lạc, kết luận chuẩn xác: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Sự khác biệt cốt lõi giữa Star Schema và Snowflake Schema:
- Mô hình Ngôi sao (Star Schema): Các Bảng Chiều hoàn toàn ở trạng thái Phi chuẩn hóa (Denormalized). Bảng Fact nằm ở trung tâm và kết nối trực tiếp với từng Bảng Chiều độc lập. Không có mối quan hệ trung gian giữa các bảng chiều với nhau.
- Mô hình Bông tuyết (Snowflake Schema): Các Bảng Chiều được Chuẩn hóa (Normalized) một phần hoặc toàn bộ thành các bảng phân cấp nhỏ hơn (ví dụ: Bảng Chiều Sản phẩm tách thành Bảng Sản phẩm -> Bảng Nhóm hàng -> Bảng Ngành hàng). Cấu trúc nhìn giống các nhánh bông tuyết.

So sánh ưu nhược điểm:
1. Về Tốc độ truy vấn: Star Schema vượt trội vì câu lệnh SQL chỉ cần thực hiện các phép JOIN đơn giản giữa 1 bảng Fact với vài bảng Dimension. Ngược lại, Snowflake Schema đòi hỏi nhiều phép JOIN phức tạp qua nhiều cấp bậc bảng chiều, làm tiêu tốn CPU và làm chậm tốc độ truy vấn khi dữ liệu lớn.
2. Về Mức độ dễ hiểu đối với người dùng BI: Star Schema rất trực quan, các nhà phân tích nghiệp vụ dễ dàng kéo thả các trường trên công cụ BI (Power BI, Tableau) mà không sợ nhầm lẫn mối quan hệ; trong khi Snowflake có nhiều bảng liên kết phức tạp.
3. Về Dung lượng lưu trữ và Tính toàn vẹn: Snowflake Schema tiết kiệm dung lượng lưu trữ hơn vì triệt tiêu dữ liệu văn bản lặp lại, đồng thời dễ cập nhật thuộc tính danh mục mà không sợ sai lệch dữ liệu. Tuy nhiên, trong kỷ nguyên điện toán đám mây hiện đại khi chi phí lưu trữ ngày càng rẻ, ưu thế tiết kiệm dung lượng của Snowflake không còn quan trọng bằng ưu thế tốc độ truy vấn vượt trội của Star Schema. Vì vậy, Star Schema là tiêu chuẩn vàng được ưu tiên hàng đầu trong các dự án BI hiện đại.

---

### Câu 3: Thiết Kế Mô Hình Dữ Liệu Thương Mại Điện Tử Đa Kênh cho Coolmate

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Doanh nghiệp thời trang nam D2C Coolmate vận hành bán hàng trên cả Website riêng và các sàn thương mại điện tử (Shopee, TikTok Shop, Lazada). Hãy đề xuất một cấu trúc Mô hình Ngôi sao (Star Schema) gồm 1 Bảng Sự kiện chính và 4 Bảng Chiều vệ tinh để hợp nhất dữ liệu bán hàng đa kênh, nêu rõ các trường thông tin cốt lõi của từng bảng.

**Tiêu chí đánh giá (Rubric):**
- Thiết kế chuẩn xác 1 Fact Table và 4 Dimension Tables phù hợp mô hình D2C của Coolmate: 15 Điểm.
- Liệt kê đầy đủ các khóa (Primary Key, Foreign Key) và các độ đo/thuộc tính quan trọng: 15 Điểm.
- Giải thích được tính ứng dụng trong việc so sánh hiệu quả giữa Website và Sàn TMĐT: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Đề xuất cấu trúc Mô hình Ngôi sao (Star Schema) hợp nhất dữ liệu cho Coolmate:

1. Bảng Sự kiện Trung tâm: `Fact_Sales_Orders`
   - Khóa ngoại liên kết: `Date_Key`, `Customer_Key`, `Product_Key`, `Channel_Key`.
   - Các độ đo định lượng (Numeric Measures):
     - `Quantity` (Số lượng sản phẩm mua)
     - `Gross_Sales_Amount` (Doanh thu gộp theo giá niêm yết)
     - `Discount_Amount` (Số tiền giảm giá / voucher)
     - `Platform_Fee` (Phí sàn thương mại điện tử trích lại)
     - `Shipping_Fee_Subsidized` (Phí vận chuyển Coolmate trợ giá)
     - `Net_Sales_Amount` (Doanh thu thuần = Gross - Discount)
     - `COGS` (Giá vốn hàng bán)
     - `Gross_Profit` (Lợi nhuận gộp = Net Sales - COGS - Platform Fee - Shipping Subsidized)

2. Bốn Bảng Chiều Vệ tinh (Dimension Tables):
   - `Dim_Date`: `Date_Key` (PK), `Full_Date`, `Day_of_Week`, `Month`, `Quarter`, `Year`, `Is_Weekend`, `Is_Megasale_Day` (Đánh dấu ngày sale số đôi 11/11, ngày Lương về).
   - `Dim_Customer`: `Customer_Key` (PK), `Customer_ID`, `Full_Name`, `Phone_Number`, `City`, `Gender`, `First_Order_Date`, `Customer_Segment` (Mới, Thân thiết, VIP).
   - `Dim_Product`: `Product_Key` (PK), `SKU`, `Product_Name`, `Category` (Áo thun, Quần lót, Quần short, Phụ kiện), `Color`, `Size`, `Material` (Cotton Compact, Excool), `Unit_Cost`.
   - `Dim_Channel`: `Channel_Key` (PK), `Channel_Name` (Coolmate Website, Shopee Mall, TikTok Shop, Lazada), `Channel_Type` (Direct Website vs 3rd Party Marketplace), `Commission_Rate_Standard`.

Ý nghĩa ứng dụng: Mô hình này cho phép Coolmate dễ dàng phân tích so sánh tỷ suất lợi nhuận gộp thực tế giữa các kênh: Mặc dù doanh số TikTok Shop rất cao nhưng sau khi trừ Phí sàn và Chi phí voucher thì biên lợi nhuận ròng có cao hơn kênh Website riêng hay không.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

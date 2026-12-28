# Lesson 2: Dimension, Measure và Grain

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: Định Nghĩa Mức Độ Chi Tiết Dữ Liệu (Grain)

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày định nghĩa Mức độ chi tiết của dữ liệu (Data Grain). Nêu rõ tầm quan trọng sống còn của việc xác định Grain trước khi thiết kế bất kỳ bảng Fact nào trong kho dữ liệu.

**Tiêu chí đánh giá (Rubric):**
- Định nghĩa chuẩn xác khái niệm Data Grain: 10 Điểm.
- Giải thích câu hỏi bản chất: 'Một dòng trong bảng đại diện cho điều gì?': 10 Điểm.
- Phân tích rủi ro khi thiết kế Fact Table không xác định rõ Grain (nhầm lẫn cấp độ tổng hợp, tính trùng lặp số liệu): 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Mức độ chi tiết của dữ liệu (Data Grain) là sự định nghĩa chính xác và nhất quán về việc một dòng dữ liệu (single row) trong Bảng Sự kiện (Fact Table) đại diện cụ thể cho thực thể hoặc sự kiện kinh doanh gì trong thế giới thực.
Ví dụ:
- Grain ở mức Giao dịch đơn hàng: Một dòng đại diện cho một Đơn hàng hoàn tất (Header level).
- Grain ở mức Chi tiết món hàng: Một dòng đại diện cho một Mặt hàng (SKU) nằm trong một Đơn hàng (Line-item level).
- Grain ở mức Tổng hợp định kỳ: Một dòng đại diện cho Tổng doanh thu của một Cửa hàng trong một Ngày (Daily Store Summary level).

Tầm quan trọng sống còn của Grain:
Ralph Kimball khẳng định rằng việc xác định Grain là bước quan trọng số 1 khi thiết kế Fact Table. Nếu không thống nhất Grain ngay từ đầu, kỹ sư dữ liệu sẽ vô tình trộn lẫn các dòng dữ liệu ở mức độ chi tiết khác nhau vào cùng một bảng (ví dụ: dòng thì là tổng tiền đơn hàng, dòng lại là chi tiết từng chiếc áo). Hệ quả là khi người dùng viết lệnh `SUM(Sales)`, kết quả tính toán sẽ bị nhân đôi hoặc sai lệch nghiêm trọng, làm sụp đổ hoàn toàn độ tin cậy của toàn bộ hệ thống báo cáo BI.

---

### Câu 2: Phân Biệt 3 Loại Measure: Additive, Semi-additive và Non-additive

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Phân tích sự khác biệt giữa 3 nhóm độ đo định lượng trong Fact Table: Độ đo có thể cộng dồn (Additive Measures), Độ đo cộng dồn một phần (Semi-additive Measures) và Độ đo không thể cộng dồn (Non-additive Measures). Cho ví dụ thực tế minh họa cho từng loại.

**Tiêu chí đánh giá (Rubric):**
- Phân tích chuẩn xác đặc tính của Additive Measures kèm ví dụ: 10 Điểm.
- Phân tích chuẩn xác đặc tính của Semi-additive Measures kèm ví dụ (ảnh hưởng của chiều thời gian): 12 Điểm.
- Phân tích chuẩn xác đặc tính của Non-additive Measures kèm ví dụ (tỷ lệ phần trăm, đơn giá): 13 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Phân biệt 3 loại độ đo định lượng trong Bảng Sự kiện:
1. Độ đo Cộng dồn Hoàn toàn (Additive Measures):
   - Bản chất: Là các độ đo có ý nghĩa số học hợp lệ khi thực hiện phép tính tổng cộng (`SUM`) trên TẤT CẢ các chiều phân tích (theo Thời gian, theo Khách hàng, theo Sản phẩm, theo Chi nhánh).
   - Ví dụ: Số lượng sản phẩm bán ra (`Quantity`), Doanh thu bán hàng (`Sales_Amount`), Chi phí vốn (`COGS`). Bạn có thể cộng doanh thu của 7 ngày trong tuần, hoặc cộng doanh thu của 10 cửa hàng để ra tổng số chuẩn xác.
2. Độ đo Cộng dồn Một phần (Semi-additive Measures):
   - Bản chất: Là các độ đo có thể tính tổng hợp lệ trên một số chiều (như theo Sản phẩm, theo Chi nhánh) nhưng TUYỆT ĐỐI KHÔNG THỂ CỘNG DỒN theo Chiều Thời gian (`Time Dimension`).
   - Ví dụ: Số lượng hàng tồn kho (`Inventory_Count`) hoặc Số dư tài khoản ngân hàng (`Account_Balance`). Nếu cửa hàng có 100 chiếc áo vào thứ Hai và 100 chiếc vào thứ Ba, tổng số áo tồn kho không thể là `100 + 100 = 200 chiếc`. Với chiều thời gian, chúng ta phải áp dụng phép tính lấy giá trị cuối kỳ (`Last`), đầu kỳ (`First`) hoặc trung bình (`Average`).
3. Độ đo Không thể Cộng dồn (Non-additive Measures):
   - Bản chất: Là các độ đo KHÔNG THỂ thực hiện phép tính tổng (`SUM`) trên bất kỳ chiều phân tích nào vì kết quả sẽ hoàn toàn vô nghĩa về mặt toán học.
   - Ví dụ: Đơn giá sản phẩm (`Unit_Price`), Tỷ lệ biên lợi nhuận gộp (`Gross_Margin_Percentage`), Tỷ lệ chuyển đổi (`Conversion_Rate`). Không thể cộng tỷ lệ lợi nhuận 20% của sản phẩm A với 30% của sản phẩm B để thành 50%. Cách xử lý duy nhất trong BI là lưu trữ các thành phần cấu thành (Tổng lợi nhuận và Tổng doanh thu) rồi tính lại phép chia ở tầng độ đo (Calculated Measure).

---

### Câu 3: Xử Lý Xung Đột Grain trong Báo Cáo Bán Lẻ tại Coolmate

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Trong hệ thống bán hàng của Coolmate, dữ liệu Đơn hàng có hai cấp độ: Cấp độ Tiêu đề Đơn hàng (Header) chứa Tiền phí vận chuyển và Mã giảm giá chung toàn đơn; Cấp độ Chi tiết Món hàng (Line-item) chứa Số lượng và Đơn giá từng chiếc áo. Hãy phân tích cách giải quyết xung đột Grain này để người quản lý tính toán chính xác Lợi nhuận ròng trên từng chiếc áo mà không bị sai lệch số liệu.

**Tiêu chí đánh giá (Rubric):**
- Nhận diện đúng sự xung đột Grain giữa cấp độ Header (1 đơn) và cấp độ Line-item (nhiều sản phẩm): 15 Điểm.
- Đề xuất giải pháp phân bổ (Allocation logic) chi phí vận chuyển và voucher xuống từng dòng sản phẩm: 15 Điểm.
- Lập luận logic, minh họa bằng công thức toán học: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Xung đột Grain phát sinh khi người quản lý muốn biết: "Mỗi chiếc áo polo bán ra mang lại bao nhiêu lợi nhuận ròng sau khi đã trừ phí ship và voucher giảm giá?". Tuy nhiên, khách hàng thanh toán 1 đơn hàng gồm 1 áo polo (300.000đ) và 2 đôi tất (100.000đ), được áp voucher giảm 40.000đ cho cả đơn và tiền ship là 20.000đ. Cả voucher và tiền ship đều nằm ở Header, trong khi áo polo và tất nằm ở Line-item.

Giải pháp kỹ thuật chuẩn mực trong Dimensional Modeling:
1. Lựa chọn Grain cơ sở chi tiết nhất: Thiết kế bảng `Fact_Sales_Item` ở cấp độ Line-item (mỗi dòng là một sản phẩm trong đơn).
2. Áp dụng Logic Phân bổ Tỷ lệ (Proportional Allocation):
   - Tính Tỷ trọng đóng góp doanh thu của từng sản phẩm trong đơn hàng: `Weight_i = Item_Sales_i / Total_Order_Sales`.
   - Phân bổ số tiền voucher giảm giá xuống từng dòng: `Item_Discount_i = Order_Total_Discount * Weight_i`.
   - Phân bổ chi phí vận chuyển trợ giá xuống từng dòng: `Item_Shipping_Cost_i = Order_Shipping_Cost * Weight_i`.
3. Tính toán Lợi nhuận ròng trên từng dòng sản phẩm:
   `Item_Net_Profit = Item_Sales_i - Item_Discount_i - Item_COGS_i - Item_Shipping_Cost_i`.

Cách giải quyết này đảm bảo tính bảo toàn toán học: Khi cộng tổng lợi nhuận của tất cả các dòng sản phẩm lại, kết quả sẽ khớp 100% với lợi nhuận ròng trên Báo cáo tài chính tổng thể của Coolmate, đồng thời cho phép bộ phận sản phẩm đào sâu phân tích hiệu quả sinh lời của từng SKU độc lập.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

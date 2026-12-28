# Lesson 3: Chất lượng dữ liệu

## KHUNG ĐÁNH GIÁ NĂNG LỰC BÀI TẬP TỰ LUẬN

Tài liệu này bao gồm 3 câu hỏi tự luận phân tầng theo Thang đo nhận thức Bloom (Cấp độ 1: Nhớ và Cấp độ 2: Thông hiểu), nhằm kiểm tra năng lực tiếp thu kiến thức nền tảng, thấu hiểu nguyên lý vận hành và khả năng liên hệ giải quyết vấn đề từ bài đọc.

- Câu 1 (Nhớ - Bloom Level 1): 30 Điểm
- Câu 2 (Thông hiểu - Bloom Level 2): 35 Điểm
- Câu 3 (Thông hiểu & Liên hệ Thực tiễn - Bloom Level 2): 35 Điểm

---

## DANH SÁCH CÂU HỎI VÀ HƯỚNG DẪN ĐÁNH GIÁ

### Câu 1: 6 Chiều Kích Chất Lượng Dữ Liệu theo Tiêu Chuẩn DAMA

- Mức độ: Nhớ (Bloom Level 1)
- Thang điểm: 30 Điểm

**Đề bài:** Trình bày 6 chiều kích đo lường chất lượng dữ liệu cốt lõi theo khung quản trị quốc tế DAMA (Data Management Association): Tính đầy đủ (Completeness), Tính chính xác (Accuracy), Tính nhất quán (Consistency), Tính kịp thời (Timeliness), Tính hợp lệ (Validity), và Tính duy nhất (Uniqueness).

**Tiêu chí đánh giá (Rubric):**
- Kể tên đầy đủ 6 chiều kích chất lượng dữ liệu của DAMA: 10 Điểm.
- Trình bày định nghĩa và bản chất của từng chiều kích: 15 Điểm.
- Văn phong chuẩn mực, trình bày có cấu trúc: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Khung 6 chiều kích chất lượng dữ liệu chuẩn mực theo DAMA-DMBOK:
1. Tính Đầy đủ (Completeness): Tỷ lệ các trường dữ liệu bắt buộc không bị bỏ trống (NULL hoặc Blank). Dữ liệu đầy đủ đảm bảo mọi thông tin cần thiết cho phân tích đều được ghi nhận (ví dụ: 100% đơn hàng đều có số điện thoại người nhận).
2. Tính Chính xác (Accuracy): Mức độ dữ liệu phản ánh trung thực và đúng đắn thực tế khách quan ngoài đời thực (ví dụ: Địa chỉ giao hàng đúng vị trí nhà thực tế, doanh thu khớp với sao kê ngân hàng).
3. Tính Nhất quán (Consistency): Mức độ tương thích và không có mâu thuẫn giữa các bảng dữ liệu hoặc giữa các hệ thống khác nhau khi cùng mô tả một thông tin (ví dụ: Tổng doanh thu trên hệ thống POS phải khớp với tổng doanh thu trên phần mềm kế toán ERP).
4. Tính Kịp thời (Timeliness): Độ trễ thời gian từ lúc sự kiện kinh doanh phát sinh cho đến khi dữ liệu được nạp vào kho dữ liệu sẵn sàng cho báo cáo, đảm bảo thông tin còn giá trị hỗ trợ ra quyết định.
5. Tính Hợp lệ (Validity): Mức độ dữ liệu tuân thủ các quy tắc định dạng, cú pháp hoặc dải giá trị được định trước (ví dụ: Số điện thoại phải đủ 10 chữ số, ngày tháng phải đúng chuẩn YYYY-MM-DD, tỷ lệ giảm giá từ 0% đến 100%).
6. Tính Duy nhất (Uniqueness): Mỗi thực thể hoặc giao dịch chỉ được biểu diễn duy nhất một lần trong cơ sở dữ liệu, không có bản ghi trùng lặp (No Duplicates).

---

### Câu 2: Nguyên Tắc 'Garbage In, Garbage Out' (GIGO) và Chi Phí Dữ Liệu Bẩn

- Mức độ: Thông hiểu (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Giải thích nguyên lý kinh điển 'Garbage In, Garbage Out' (Rác vào thì Rác ra) trong lĩnh vực Business Intelligence. Phân tích Quy tắc 1-10-100 về chi phí chất lượng dữ liệu của George Labovitz và Yu Sang Chang.

**Tiêu chí đánh giá (Rubric):**
- Giải thích sâu sắc nguyên lý GIGO và tác hại đến niềm tin vào hệ sinh thái BI: 15 Điểm.
- Phân tích chi tiết Quy tắc 1-10-100 (Chi phí ngăn ngừa $1, Chi phí sửa chữa $10, Chi phí thất bại $100): 15 Điểm.
- Lập luận thuyết phục: 5 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Nguyên lý 'Garbage In, Garbage Out' (GIGO):
Trong hệ thống BI, dù thuật toán mô hình hóa có phức tạp đến đâu, dù giao diện Dashboard có đẹp mắt đến mấy, nhưng nếu dữ liệu đầu vào bị sai lệch, thiếu sót hoặc trùng lặp thì kết quả phân tích đầu ra chắc chắn sẽ là thông tin rác và dẫn đến các quyết định quản trị sai lầm. Nguy hiểm nhất của GIGO là làm xói mòn niềm tin của các nhà lãnh đạo vào hệ thống BI. Một khi ban giám đốc phát hiện số liệu báo cáo không khớp thực tế, họ sẽ quay trở lại thói quen ra quyết định bằng cảm tính.

Quy tắc 1-10-100 về Chi phí Chất lượng Dữ liệu:
Mô hình của Labovitz và Chang chỉ ra rằng chi phí xử lý dữ liệu bẩn tăng theo cấp số nhân tùy thuộc vào giai đoạn can thiệp:
- Mức 1 USD - Chi phí Ngăn ngừa (Prevention Cost): Chi phí thiết lập các ràng buộc kiểm tra hợp lệ dữ liệu ngay tại thời điểm nhập liệu (ví dụ: validation trên form đăng ký app, kiểm tra ràng buộc khóa trong database). Đây là giải pháp tiết kiệm và hiệu quả nhất.
- Mức 10 USD - Chi phí Sửa chữa (Correction / Remediation Cost): Chi phí khi dữ liệu bẩn đã lọt vào hệ thống, buộc các kỹ sư dữ liệu phải tốn công sức viết code làm sạch, lọc trùng lặp và chuyển đổi trong quy trình ETL trước khi đưa vào kho dữ liệu.
- Mức 100 USD - Chi phí Thất bại (Failure Cost): Chi phí phát sinh khi dữ liệu sai lệch đã được đưa lên Dashboard và ban giám đốc đã ban hành quyết định sai lầm dựa trên số liệu đó (ví dụ: nhập thừa hàng tỷ đồng hàng tồn kho do số liệu nhu cầu ảo, gửi nhầm hàng nghìn gói hàng khiến khách hủy đơn). Đây là tổn thất vô cùng nặng nề về cả tiền bạc và uy tín thương hiệu.

---

### Câu 3: Xây Dựng Quy Tắc Kiểm Tra Chất Lượng Dữ Liệu (DQ Checklist) cho Coolmate

- Mức độ: Thông hiểu & Liên hệ Thực tiễn (Bloom Level 2)
- Thang điểm: 35 Điểm

**Đề bài:** Trong đợt khuyến mãi siêu sale số đôi 11/11 của Coolmate, hệ thống ghi nhận hàng trăm nghìn đơn hàng đổ về từ Website, Shopee và TikTok Shop. Hãy thiết kế một Danh mục kiểm tra Chất lượng Dữ liệu (Data Quality Checklist) gồm 5 quy tắc nghiệp vụ tự động (Automated Business Rules) để ngăn chặn dữ liệu lỗi lọt vào Dashboard phân tích của Ban Giám đốc.

**Tiêu chí đánh giá (Rubric):**
- Đề xuất 5 quy tắc kiểm tra tương ứng với các tình huống lỗi thực tế của E-commerce: 15 Điểm.
- Gắn từng quy tắc với chiều kích chất lượng dữ liệu của DAMA: 10 Điểm.
- Mô tả rõ hành động xử lý tự động khi phát hiện vi phạm (Flagging, Quarantine): 10 Điểm.

**Câu trả lời mẫu chi tiết (Model Answer):**
Hệ thống 5 Quy tắc Kiểm tra Chất lượng Dữ liệu (DQ Checklist) tự động cho Coolmate:

1. Quy tắc Kiểm tra Tính Duy nhất (Uniqueness Rule) - Đơn hàng trùng lặp:
   - Quy tắc: Cặp giá trị `(Channel_Name, Platform_Order_ID)` phải là duy nhất tuyệt đối trong toàn bảng Fact.
   - Hành động xử lý: Nếu phát hiện bản ghi trùng lặp mã đơn trên cùng một kênh, hệ thống tự động giữ lại bản ghi có trạng thái cập nhật mới nhất và đẩy bản ghi trùng lặp vào Bảng Cách ly (Quarantine Table) để ghi nhận nhật ký lỗi.

2. Quy tắc Kiểm tra Tính Hợp lệ (Validity Rule) - Giá trị đơn hàng và Doanh thu:
   - Quy tắc: `Net_Sales_Amount >= 0` VÀ `Discount_Amount <= Gross_Sales_Amount`. Không thể có đơn hàng mang giá trị âm hoặc số tiền giảm giá lớn hơn tổng giá trị tiền hàng niêm yết (trừ trường hợp quà tặng 0 đồng).
   - Hành động xử lý: Đánh dấu cờ (Flag) cảnh báo gian lận `Fraud_Alert = 1` và chặn không cho tổng hợp vào doanh thu bán hàng cho đến khi bộ phận Kiểm toán xác nhận.

3. Quy tắc Kiểm tra Tính Đầy đủ (Completeness Rule) - Thông tin Vận chuyển:
   - Quy tắc: Trường `Shipping_Address_City` và `Tracking_Code` không được phép nhận giá trị NULL hoặc chuỗi rỗng khi trạng thái đơn hàng là 'Shipped' hoặc 'Delivered'.
   - Hành động xử lý: Tự động gắn nhãn `City = 'Unknown'` và gửi thông báo cảnh báo qua kênh vận hành để đối soát mã vận đơn với đơn vị bưu chính.

4. Quy tắc Kiểm tra Tính Nhất quán (Consistency Rule) - Trạng thái đơn hàng:
   - Quy tắc: Đơn hàng có trạng thái `Cancelled` (Đã hủy) hoặc `Returned` (Đã trả hàng) thì các trường số lượng bán ròng `Net_Quantity` bắt buộc phải bằng 0 và không được ghi nhận doanh thu thuần.
   - Hành động xử lý: Kích hoạt truy vấn điều chỉnh tự động (Reverse Entry) để loại bỏ số tiền của đơn hủy ra khỏi KPI Doanh thu lũy kế trên Dashboard thời gian thực.

5. Quy tắc Kiểm tra Tính Kịp thời & Giới hạn Hợp lý (Outlier & Timeliness Rule) - Số lượng mua bất thường:
   - Quy tắc: Với mô hình D2C cá nhân, nếu một đơn hàng có `Quantity > 50 chiếc` cho cùng 1 SKU, đây có thể là dấu hiệu gom hàng của đại lý hoặc lỗi kẹt phím của người dùng.
   - Hành động xử lý: Hệ thống tự động gắn cờ `Bulk_Purchase_Review` và chuyển thông tin cho đội ngũ Chăm sóc khách hàng liên hệ trực tiếp xác minh đơn trước khi xuất kho.

Danh mục kiểm tra tự động trên bảo đảm dữ liệu hiển thị trên Dashboard của Ban Giám đốc luôn đạt độ tin cậy tuyệt đối, phản ánh chính xác kết quả chiến dịch siêu sale 11/11.

---

## HƯỚNG DẪN TỰ ĐÁNH GIÁ VÀ CHẤM ĐIỂM

- Tái hiện chính xác định nghĩa, khái niệm và cấu trúc mô hình lý thuyết: Chiếm 40% tổng số điểm.
- Giải thích rõ ràng bản chất, lập luận logic và liên hệ sâu sắc với tình huống bài đọc: Chiếm 40% tổng số điểm.
- Trình bày mạch lạc, ngôn ngữ học thuật chuẩn mực, chia đoạn khoa học: Chiếm 20% tổng số điểm.

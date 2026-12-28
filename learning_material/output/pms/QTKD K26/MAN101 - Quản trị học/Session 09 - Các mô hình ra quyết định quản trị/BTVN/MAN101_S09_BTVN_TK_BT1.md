# Bài tập về nhà: Thiết kế cây quyết định Decision Tree và tính EMV mở rộng sản xuất tại Biti's

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S09_L03_BTVN_TK_BT1

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 09 - Các mô hình ra quyết định quản trị

- **Lesson:** Lesson 3: Các mô hình ra quyết định phổ biến

- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT

- **Thời gian làm bài dự kiến:** 60 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Công ty Cổ phần Sản xuất Hàng tiêu dùng Bình Tiên (Biti's) đang ghi nhận sự tăng trưởng vượt bậc của dòng sản phẩm Biti's Hunter tại thị trường nội địa và các đơn hàng xuất khẩu sang Nhật Bản. Các xưởng sản xuất hiện hữu tại TP.HCM và Đồng Nai đã vận hành 100% công suất thiết kế nhưng vẫn không đáp ứng kịp các đơn đặt hàng cho năm tài chính tới.

Trước áp lực mở rộng sản lượng, Ban Giám đốc Khối Sản xuất và Kỹ thuật đệ trình lên Hội đồng Quản trị hai phương án chiến lược:

- **Phương án 1 (Tự đầu tư xây dựng nhà máy mới tại Long An):** Tổng vốn đầu tư ban đầu là 50 tỷ đồng. Nếu thị trường tăng trưởng mạnh (xác suất 70%), dự án sẽ mang về dòng tiền thu hồi 100 tỷ đồng (Lợi nhuận ròng = 50 tỷ). Nếu thị trường suy thoái (xác suất 30%), dự án thất bại và mất trắng toàn bộ vốn đầu tư 50 tỷ đồng (Lợi nhuận ròng = -50 tỷ).

- **Phương án 2 (Thuê gia công ngoài - Outsourcing tại các xưởng đối tác):** Tổng chi phí đặt cọc, chuyển giao khuôn mẫu và kiểm định chất lượng là 10 tỷ đồng. Nếu thị trường tăng trưởng mạnh (xác suất 80%), dòng tiền thu hồi là 30 tỷ đồng (Lợi nhuận ròng = 20 tỷ). Nếu thị trường suy thoái (xác suất 20%), dự án mất toàn bộ chi phí 10 tỷ đồng (Lợi nhuận ròng = -10 tỷ).

## 3. Tình huống

Sinh viên trong vai trò Giám đốc Chiến lược Đầu tư &amp; Kế hoạch Tài chính của Biti's, nhận nhiệm vụ thiết kế mô hình Cây Quyết định (Decision Tree), lượng hóa Giá trị Tiền tệ Kỳ vọng (Expected Monetary Value - EMV) cho từng nhánh rẽ và lập luận bảo vệ quyết định tối ưu trước Hội đồng Quản trị.

Cây quyết định là công cụ mô hình hóa đồ họa trực quan tích hợp giữa các nút quyết định (Decision Nodes), các nút cơ hội / biến cố ngẫu nhiên (Chance Nodes), các xác suất trạng thái thị trường và các giá trị kết quả tài chính cuối cùng, giúp nhà quản trị đưa ra lựa chọn khoa học và khách quan nhất trong điều kiện rủi ro.

## 4. Dữ liệu / Thông tin đầu vào

Bảng tham số kỹ thuật và cấu trúc dòng tiền của 2 phương án mở rộng sản xuất:

| Phương án chiến lược | Chi phí đầu tư ban đầu | Trạng thái thị trường | Xác suất xảy ra (P) | Dòng tiền thu hồi | Lợi nhuận ròng của nhánh (Payoff) |
| --- | --- | --- | --- | --- | --- |
| **Nhánh 1: Tự xây nhà máy mới** | 50 tỷ đồng | Cầu thị trường cao | 0.70 (70%) | 100 tỷ đồng | 100 - 50 = +50 tỷ đồng |
|  |  | Cầu thị trường thấp | 0.30 (30%) | 0 tỷ đồng | 0 - 50 = -50 tỷ đồng |
| **Nhánh 2: Thuê gia công ngoài** | 10 tỷ đồng | Cầu thị trường cao | 0.80 (80%) | 30 tỷ đồng | 30 - 10 = +20 tỷ đồng |
|  |  | Cầu thị trường thấp | 0.20 (20%) | 0 tỷ đồng | 0 - 10 = -10 tỷ đồng |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên môn sau:

### Nhiệm vụ 1: Nhận diện hiện trạng và thiết kế mô hình Cây quyết định (Decision Tree)

Thiết kế sơ đồ Cây quyết định hoàn chỉnh (trình bày dạng sơ đồ khối ký tự hoặc bảng cấu trúc phân cấp): Thể hiện đầy đủ Nút quyết định gốc (Hình vuông), 2 Nhánh phương án, các Nút cơ hội ngẫu nhiên (Hình tròn), các nhánh xác suất trạng thái thị trường và kết quả lợi nhuận ròng ở các nút lá tận cùng.

### Nhiệm vụ 2: Lượng hóa giá trị tiền tệ kỳ vọng (EMV) cho các nhánh quyết định

Áp dụng công thức tính giá trị tiền tệ kỳ vọng: EMV = SUM(Xác suất Pi * Lợi nhuận ròng Ri). Tính toán cụ thể EMV của Nhánh 1 (Tự xây nhà máy) và EMV của Nhánh 2 (Thuê gia công). So sánh kết quả và chỉ ra phương án dẫn đầu về mặt toán học kỳ vọng.

### Nhiệm vụ 3: Đánh giá đánh đổi chiến lược và phân tích độ nhạy rủi ro

Phân tích sự đánh đổi chuyên sâu: Nhánh 1 có EMV cao hơn nhưng biên độ dao động rất lớn (+50 tỷ đến -50 tỷ, rủi ro mất 50 tỷ nếu thất bại); Nhánh 2 có EMV khiêm tốn hơn nhưng mức rủi ro tối đa chỉ là mất 10 tỷ đồng. Phân tích tác động đến quyết định nếu Biti's đang có tỷ lệ đòn bẩy nợ vay ngân hàng cao.

### Nhiệm vụ 4: Thiết lập kế hoạch quản trị rủi ro và điều khoản hợp đồng gia công

Xây dựng kế hoạch bảo vệ chất lượng nếu chọn phương án thuê ngoài (cơ chế kiểm soát KCS độc lập tại xưởng gia công, bảo mật mẫu thiết kế độc quyền của Biti's Hunter), hoặc kế hoạch phân kỳ xây dựng nếu chọn phương án tự mở nhà máy.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích cây quyết định và thẩm định phương án đầu tư (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Sơ đồ thiết kế Cây quyết định hoàn chỉnh kèm đầy đủ tham số.

- Bảng tính toán lượng hóa giá trị EMV cho 2 phương án.

- Phân tích độ nhạy rủi ro và đánh đổi chiến lược tài chính.

- Đề xuất kế hoạch kiểm soát rủi ro thực thi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Kỹ năng thiết kế cấu trúc Cây quyết định chuẩn mực (3.0 điểm)**

Thiết kế đúng cấu trúc logic: Nút quyết định gốc (Vuông) -&gt; 2 Nhánh phương án -&gt; Nút cơ hội (Tròn) -&gt; Các nhánh trạng thái kèm xác suất -&gt; Nút kết quả (1.5 điểm).

- Thể hiện đầy đủ, chính xác các con số chi phí, xác suất và lợi nhuận ròng trên sơ đồ (1.5 điểm).

- **Tiêu chí 2: Tính toán chính xác giá trị tiền tệ kỳ vọng EMV (3.0 điểm)**

Tính đúng công thức EMV Nhánh 1: EMV(Xây nhà máy) = (50 * 0.70) + (-50 * 0.30) = 35 - 15 = +20 tỷ đồng (1.25 điểm).

- Tính đúng công thức EMV Nhánh 2: EMV(Thuê ngoài) = (20 * 0.80) + (-10 * 0.20) = 16 - 2 = +14 tỷ đồng (1.25 điểm).

- So sánh và khẳng định về mặt thuần toán học kỳ vọng thì Phương án 1 tối ưu hơn Phương án 2 một lượng chênh lệch là 20 - 14 = 6 tỷ đồng (0.5 điểm).

- **Tiêu chí 3: Phân tích độ nhạy và khẩu vị rủi ro doanh nghiệp (2.5 điểm)**

Phân tích xuất sắc sự đánh đổi giữa lợi nhuận kỳ vọng và biên độ an toàn vốn: Nếu doanh nghiệp có tiềm lực tài chính mạnh và chấp nhận rủi ro, chọn Phương án 1; nếu doanh nghiệp đang thắt chặt thanh khoản, Phương án 2 là lựa chọn sinh tồn khôn ngoan (1.5 điểm).

- Phân tích được rủi ro mất 50 tỷ tương đương đe dọa dòng tiền hoạt động của Biti's (1.0 điểm).

- **Tiêu chí 4: Thiết kế giải pháp kiểm soát rủi ro vận hành (1.5 điểm)**

Đưa ra các điều khoản kiểm soát chất lượng gia công hoặc kế hoạch phân kỳ vốn đầu tư thuyết phục (1.0 điểm).

- Định dạng chuẩn Markdown, không bảng rubric, không từ cấm (0.5 điểm).
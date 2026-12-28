# DA101 — Từ điển Thuật ngữ & Công thức Phân tích Dữ liệu Kinh doanh (Glossary)

## 1. Nhóm Thuật ngữ Nền tảng & Tổ chức Dữ liệu (Session 01 – 05)
- **Data (Dữ liệu thô):** Các giá trị, bản ghi sự kiện hoặc con số chưa qua xử lý, chưa gắn ngữ cảnh kinh doanh (ví dụ: dãy số `125000`, chuỗi `"2025-05-12"`).
- **Information (Thông tin):** Dữ liệu đã được làm sạch, sắp xếp, tổng hợp và gắn ngữ cảnh rõ ràng để trả lời câu hỏi *"Cái gì đang xảy ra?"* (ví dụ: *"Doanh thu tháng 5 của cửa hàng Quận 1 đạt 1,25 tỷ đồng"*).
- **Insight (Phát hiện sâu sắc có bằng chứng):** Nhận định giải thích động lực hành vi hoặc nguyên nhân khả dĩ đằng sau dữ liệu dựa trên bằng chứng đối chiếu (tránh khẳng định nhân quả tuyệt đối khi chưa kiểm chứng) và mở ra hướng can thiệp tạo giá trị kinh doanh.
- **Quy trình phân tích dữ liệu 5 bước:** Chuỗi khép kín chuẩn của học phần gồm: **Xác định vấn đề (SMART) → Thu thập → Làm sạch → Phân tích → Trình bày & Đề xuất**.
- **Nguyên tắc tổ chức bảng tính sạch (Broman & Woo, 2018):** Bốn nguyên tắc thực hành trên bảng tính gồm: 1 dòng tiêu đề duy nhất, không gộp ô, không dòng trống/tổng phụ xen giữa, mỗi cột 1 kiểu dữ liệu thống nhất (bổ trợ thực hành cho 3 nguyên tắc **Tidy Data** của Wickham, 2014: mỗi biến là 1 cột, mỗi quan sát là 1 dòng, mỗi loại đơn vị quan sát là 1 bảng).
- **Record (Bản ghi / Hàng):** Một dòng dữ liệu đại diện cho một đối tượng hoặc một sự kiện đơn lẻ (ví dụ: 1 đơn hàng, 1 khách hàng).
- **Field (Trường dữ liệu / Cột):** Một cột dữ liệu thể hiện một thuộc tính cụ thể của bản ghi (ví dụ: `Order_Date`, `Channel`, `Revenue`).
- **Header (Dòng tiêu đề):** Dòng đầu tiên của bảng định danh duy nhất tên của từng Field.
- **Primary Key (Khóa định danh duy nhất):** Trường dữ liệu có giá trị không trùng lặp giúp phân biệt từng bản ghi (ví dụ: `Order_ID`, `Customer_ID`).
- **Data Cleaning (Làm sạch dữ liệu):** Quá trình phát hiện và xử lý các sai lỗi dữ liệu (giá trị thiếu `Missing`, trùng lặp `Duplicates`, sai kiểu dữ liệu, không nhất quán chính tả/đơn vị, giá trị ngoại lai/không hợp lệ `Invalid`).
- **Data Validation (Kiểm soát tính hợp lệ dữ liệu):** Cơ chế đặt quy tắc giới hạn giá trị được phép nhập vào ô trên Google Sheets để ngăn lỗi dữ liệu phát sinh từ đầu nguồn.

## 2. Nhóm Chỉ số Kinh doanh & Công thức Chuẩn (Session 06 – 08)
- **Metric (Chỉ số đo lường):** Bất kỳ đại lượng định lượng nào dùng để theo dõi một hoạt động kinh doanh cụ thể (lượt truy cập, số đơn hàng, số phút giao hàng...).
- **KPI (Key Performance Indicator — Chỉ số hiệu suất cốt lõi):** Tập con những Metric quan trọng nhất gắn trực tiếp với mục tiêu chiến lược và có ngưỡng mục tiêu (Target) rõ ràng.
- **Gross Revenue (Doanh thu gộp):** Tổng giá trị bán hàng theo giá niêm yết trước khi trừ chiết khấu và hàng hoàn trả.
- **Net Revenue (Doanh thu thuần):** Tổng giá trị tiền bán hàng thực thu sau khi trừ chiết khấu, hàng trả lại và đơn hủy: $\text{Doanh thu thuần} = \text{Doanh thu gộp} - \text{Chiết khấu} - \text{Hàng trả lại}$.
- **Discount Rate (Tỷ lệ chiết khấu):** $(\text{Tổng tiền chiết khấu} / \text{Doanh thu gộp}) \times 100\%$.
- **Cancel Rate (Tỷ lệ hủy đơn):** $(\text{Số đơn hủy} / \text{Tổng số đơn đặt}) \times 100\%$.
- **Orders (Số lượng đơn hàng thành công):** Tổng số mã đơn hàng hợp lệ duy nhất không bị hủy/hoàn trả.
- **AOV (Average Order Value — Giá trị đơn hàng trung bình):**
  $$\text{AOV} = \frac{\text{Tổng Doanh thu thuần}}{\text{Tổng số Đơn hàng thành công}}$$
- **Gross Profit (Lợi nhuận gộp) & Gross Margin (Biên lợi nhuận gộp):** $\text{LN gộp} = \text{Doanh thu thuần} - \text{Giá vốn hàng bán (COGS)}$; $\text{Biên LN gộp (\%)} = (\text{LN gộp} / \text{Doanh thu thuần}) \times 100\%$.
- **Net Profit (Lợi nhuận ròng) & Net Margin (Biên lợi nhuận ròng):** $\text{LN ròng} = \text{LN gộp} - \text{Chi phí vận hành, Marketing \& Thuế}$; $\text{Biên LN ròng (\%)} = (\text{LN ròng} / \text{Doanh thu thuần}) \times 100\%$.
- **CVR (Conversion Rate — Tỷ lệ chuyển đổi):**
  $$\text{CVR (\%)} = \frac{\text{Số đơn hàng thành công (hoặc Số lượt mua)}}{\text{Tổng lượt truy cập (Traffic / Visits)}} \times 100\%$$
- **CPA (Cost per Acquisition / Conversion — Chi phí chuyển đổi):**
  $$\text{CPA} = \frac{\text{Chi phí Marketing}}{\text{Tổng số đơn hàng thành công (chuyển đổi)}}$$
  *(Đo chi phí quảng cáo bình quân trên mỗi đơn hàng thành công phát sinh từ chiến dịch).*
- **Growth Rate (Tốc độ tăng trưởng kỳ sau so với kỳ trước — MoM / QoQ / YoY):**
  $$\text{Tốc độ tăng trưởng (\%)} = \frac{\text{Giá trị kỳ này} - \text{Giá trị kỳ trước}}{\text{Giá trị kỳ trước}} \times 100\%$$

## 3. Nhóm Tổng hợp, Trực quan hóa & Kể chuyện với Dữ liệu (Session 09 – 14)
- **Pivot Table (Bảng tổng hợp đa chiều):** Công cụ tự động nhóm, lọc và tổng hợp nhanh khối lượng lớn dữ liệu theo nhiều chiều (`Rows`, `Columns`, `Values`, `Filters`), phân biệt rõ phép tính tổng hợp (`Summarize by`: `SUM`, `COUNTA`, `COUNTUNIQUE`, `AVERAGE`) với chế độ hiển thị (`Show as`: `% of row`, `% of column`, `% of grand total`).
- **Slicer (Thanh lọc tương tác):** Công cụ lọc đặt trực tiếp trên trang báo cáo, đồng bộ cùng lúc nhiều bảng Pivot và biểu đồ nếu các đối tượng dùng chung phạm vi dữ liệu nguồn.
- **Data Visualization (Trực quan hóa dữ liệu):** Quá trình chuyển hóa bảng số liệu thành biểu đồ (Column, Bar, Line, Pie/Donut, Combo có trục phụ `Right axis`) giúp người xem nhận diện ngay xu hướng, so sánh và điểm bất thường.
- **Chart Junk (Nhiễu thị giác trên biểu đồ):** Các chi tiết trang trí thừa thãi (hiệu ứng 3D, quá nhiều màu sắc sặc sỡ, lưới dày đặc, nhãn số chồng chéo) làm phân tán sự chú ý khỏi thông điệp chính.
- **Data Storytelling (Kể chuyện với dữ liệu):** Nghệ thuật kết hợp **Dữ liệu (Data) + Trực quan hóa (Visuals) + Dẫn dắt mạch truyện (Narrative)** theo cấu trúc 4 phần thống nhất: **Bối cảnh/Câu hỏi kinh doanh → Observation → Insight → Recommendation**.
- **Observation (Quan sát / Phát hiện bề mặt):** Mô tả sự kiện đo được trên biểu đồ (*"Cái gì đang tăng/giảm?"*), chưa giải thích nguyên nhân.
- **Recommendation (Đề xuất hành động):** Giải pháp kinh doanh cụ thể trả lời đủ 4 yếu tố: *Làm gì? Nhắm vào phân khúc/kênh nào? Dự kiến tác động bao nhiêu? Thời điểm triển khai?*

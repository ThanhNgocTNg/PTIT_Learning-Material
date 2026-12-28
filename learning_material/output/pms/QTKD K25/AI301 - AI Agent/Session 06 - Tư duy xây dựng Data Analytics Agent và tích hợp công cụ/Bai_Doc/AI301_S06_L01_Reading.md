# Lesson 1: Quy trình xây dựng Data Analytics Agent: Data Input – Cleaning – Analysis – Insight – Report.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Quy trình chung 5 giai đoạn phân tích dữ liệu bằng AI Agent</strong>: Tiếp nhận dữ liệu – Làm sạch – Tính toán chỉ số – Tìm nguyên nhân – Xuất báo cáo.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Phân biệt rõ ưu thế của AI Agent phân tích dữ liệu tự động so với việc làm bảng tính Excel thủ công hoặc xem biểu đồ tĩnh (Dashboard).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Ứng dụng quy trình 5 bước trên Google Antigravity để tự động tổng hợp báo cáo doanh thu, phát hiện nguyên nhân sụt giảm và đề xuất hành động tại chuỗi bán lẻ WinCommerce.</li>
  </ul>
</div>

---

## 2. WinCommerce và Bước Chuyển Dịch Sang Phân Tích Dữ Liệu Tự Chủ

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (thành viên Tập đoàn Masan) hiện vận hành mạng lưới bán lẻ hiện đại lớn nhất Việt Nam với hơn 3.600 siêu thị WinMart và cửa hàng tiện lợi WinMart+. Mỗi ngày, hệ thống máy tính tiền (POS) ghi nhận hàng chục triệu giao dịch với hàng trăm nghìn mã sản phẩm (SKU) khác nhau.
  </p>
</div>

Trước đây, đội ngũ phân tích kinh doanh (Business Intelligence) phải trải qua một quy trình xử lý dữ liệu thủ công vô cùng vất vả: Mỗi sáng thứ Hai, các chuyên viên phải tải hàng chục tệp Excel từ các vùng miền, dùng các hàm lọc để xóa dòng trống, ghép nối các bảng tính và viết công thức tính toán doanh thu, tỷ suất lợi nhuận gộp theo từng ngành hàng. Báo cáo hiệu suất tuần thường chỉ hoàn thành vào chiều thứ Tư. Sự chậm trễ này khiến ban giám đốc bị động trong việc điều chuyển nguồn hàng tươi sống, dẫn đến tỷ lệ hư hỏng hao hụt hàng hóa tăng cao.

Nhận thức rõ nút thắt này, WinCommerce đã triển khai dự án xây dựng **Data Analytics Agent** tự chủ trên môi trường Google Antigravity. Áp dụng quy trình 5 bước chuẩn mực: **Data Input – Cleaning – Analysis – Insight – Report**, AI Agent tự động nạp dữ liệu POS lúc 05:00 sáng, làm sạch các bản ghi lỗi, tự động tính toán các chỉ số KPI, nhận diện các điểm bất thường và xuất bản báo cáo quản trị kèm khuyến nghị hành động vào đúng 06:30 sáng mỗi ngày. Thời gian sản xuất báo cáo được rút ngắn từ 3 ngày xuống còn 90 phút, giúp giảm 22% tỷ lệ hao hụt hàng tươi sống và tối ưu hóa vòng quay hàng tồn kho toàn chuỗi.

---

## 3. Quy Trình 5 Giai Đoạn Chuẩn Mực Của Data Analytics Agent

Nếu thiếu quy trình phân tích tự chủ và các công cụ tự động hóa dữ liệu, đội ngũ phân tích kinh doanh và nhân sự quản lý chuỗi cung ứng tuyến đầu sẽ bị chôn vùi trong những bảng tính Excel cồng kềnh với hàng triệu dòng giao dịch rời rạc. Áp lực thao tác thủ công, gõ lệnh lọc và chắp vá bảng biểu qua lại giữa các chi nhánh khiến thời gian hoàn tất báo cáo bị trì hoãn nhiều ngày, làm tê liệt khả năng ra quyết định tác nghiệp.

Hậu quả trực tiếp là ban điều hành hoàn toàn bị động trước các biến động tiêu dùng tại từng điểm bán, hàng hóa tươi sống tồn kho bị hư hỏng hao hụt gây thiệt hại doanh thu hàng tỷ đồng, và các cơ hội điều chuyển nguồn hàng theo nhu cầu thực tế bị bỏ lỡ. Do đó, việc nắm vững quy trình 5 bước kỹ thuật khép kín (Input – Cleaning – Analysis – Insight – Report) là điều kiện tiên quyết để xây dựng hệ thống AI Agent phân tích dữ liệu hiệu quả cao.

### 3.1. Quy trình chung 5 giai đoạn phân tích dữ liệu bằng AI Agent

Một hệ thống AI Agent phân tích dữ liệu chuyên nghiệp không đoán số liệu dựa trên văn bản mà vận hành theo **quy trình chung gồm 5 giai đoạn** chặt chẽ:

1. **Giai đoạn 1 - Tiếp nhận và Kiểm tra dữ liệu (Data Input):**
   - **Nguyên lý hoạt động:** Tự động đọc dữ liệu từ các tệp CSV, Excel hoặc kết nối phần mềm bán hàng; kiểm tra tính đầy đủ của các cột, số dòng dữ liệu và đối chiếu với từ điển dữ liệu chuẩn.
2. **Giai đoạn 2 - Làm sạch và Chuẩn hóa dữ liệu (Data Cleaning):**
   - **Nguyên lý hoạt động:** Tự động phát hiện và xử lý các dòng bị bỏ trống thông tin, tách riêng các bản ghi trùng lặp mã giao dịch, chuẩn hóa định dạng ngày tháng và đơn vị tiền tệ.
3. **Giai đoạn 3 - Phân tích và Tính toán chỉ số (Data Analysis):**
   - **Nguyên lý hoạt động:** Sử dụng công cụ tính toán tự động để tính chính xác các chỉ số kinh doanh cốt lõi như Tổng doanh thu (GMV), Giá trị đơn hàng trung bình (AOV), Biên lợi nhuận gộp và xu hướng tăng trưởng theo thời gian.
4. **Giai đoạn 4 - Tìm nguyên nhân và Điểm bất thường (Insight Generation):**
   - **Nguyên lý hoạt động:** Phân tích mối liên hệ giữa các yếu tố (khu vực, nhóm hàng, thời điểm, tồn kho) để chỉ ra nguyên nhân gốc rễ khiến doanh số tăng vọt hoặc sụt giảm bất thường.
5. **Giai đoạn 5 - Xuất bản Báo cáo quản trị (Report Generation):**
   - **Nguyên lý hoạt động:** Tổng hợp toàn bộ số liệu và nhận định thành bản báo cáo hoàn chỉnh gồm Tóm tắt điều hành, bảng chỉ số KPI và các đề xuất hành động cụ thể cho người quản lý.

### 3.2. Phân tích so sánh: Bảng tính thủ công vs Dashboard tĩnh vs AI Agent phân tích dữ liệu

| Tiêu Chí So Sánh | Bảng Tính Thủ Công (Excel) | Dashboard Tĩnh (Power BI/Tableau) | AI Agent Phân Tích Tự Chủ (Data Agent) |
| :--- | :--- | :--- | :--- |
| **Mức độ tự động hóa** | Rất thấp, con người thao tác từng bước | Trung bình, dữ liệu tự làm mới nhưng đồ thị cố định | Cực cao, tự xử lý dữ liệu và tự viết báo cáo phân tích |
| **Khả năng giải thích nguyên nhân** | Không có, phụ thuộc chuyên viên đọc số | Không có, người xem tự nhìn biểu đồ suy diễn | Rất mạnh, tự động đào sâu tìm nguyên nhân gốc rễ |
| **Độ trễ thông tin** | Kéo dài nhiều ngày làm việc | Theo lịch làm mới (Daily/Hourly) | Thời gian thực, kích hoạt theo sự kiện dữ liệu mới |
| **Khả năng đề xuất giải pháp** | Không có | Không có | Có, tự đề xuất các kịch bản hành động nghiệp vụ |
| **Chi phí nhân sự vận hành** | Rất cao cho các tác vụ lặp lại | Tốn chi phí thiết kế và bảo trì Dashboard | Tối ưu, giải phóng chuyên viên tập trung chiến lược |

### 3.3. Thực hành chuẩn mực và các cạm bẫy trong quy trình làm sạch dữ liệu

1. **Thực hành chuẩn mực (Best Practices):**
   - Luôn lưu giữ tệp dữ liệu thô gốc và chỉ thao tác trên bản sao lưu tạm thời trong bộ nhớ.
   - Ghi nhật ký chi tiết các bản ghi bị loại bỏ kèm lý do (Missing values, Duplicate ID).
   - Sử dụng các phương pháp thống kê chuẩn (IQR, Z-Score) để phát hiện điểm dị biệt.
   - Kiểm tra tính nhất quán logic giữa các trường liên quan (Ngày giao hàng phải sau ngày đặt hàng).
2. **Cạm bẫy cần tránh (Anti-patterns):**
   - Tự ý xóa bỏ các bản ghi ngoại lai mà không phân tích xem đó là lỗi hay xu hướng mới.
   - Điền giá trị trung bình tùy tiện vào các trường dữ liệu quan trọng như Doanh số, Lãi suất.
   - Bỏ qua bước chuẩn hóa múi giờ dẫn đến sai lệch dữ liệu giao dịch đêm.
   - Để mô hình ngôn ngữ tự tính nhẩm số liệu thay vì sử dụng công cụ tính toán tự động chuyên dụng.

---

## 4. Tự động hóa báo cáo hiệu suất tại WinCommerce

### 4.1. Bài toán kinh doanh thực tế
Chuỗi bán lẻ WinMart+ vận hành hơn 600 cửa hàng tại khu vực Hà Nội với hơn 1.450.000 giao dịch mỗi ngày. Mỗi buổi sáng lúc 05:00, giám đốc vận hành khu vực cần nắm rõ: Tổng doanh thu (GMV), Giá trị đơn trung bình (AOV), Tỷ suất lợi nhuận gộp theo từng ngành hàng, và các cửa hàng gặp sự cố tồn kho đứt hàng (Out-of-Stock) để kịp thời điều phối xe tải giao hàng trước giờ cao điểm.

### 4.2. Quy trình phân tích dữ liệu bằng AI Agent 5 bước
1. **Bước 1 - Data Input:** Agent tự động nạp dữ liệu giao dịch bán lẻ hàng ngày từ tệp `datasets/winmart_sales_daily.csv`.
2. **Bước 2 - Data Cleaning:** Phát hiện và cách ly các đơn hàng có doanh thu âm hoặc trùng mã hóa đơn vào tệp kiểm toán.
3. **Bước 3 - Data Analysis:** Tự động tính toán các chỉ số kinh doanh cốt lõi (GMV, AOV, Gross Margin).
4. **Bước 4 - Insight Generation:** Phân tích tương quan thời tiết, nhiệt độ và lượng tiêu thụ để phát hiện các mặt hàng bùng nổ nhu cầu.
5. **Bước 5 - Report Generation:** Xuất bản Báo cáo Điều hành (Executive Summary) gửi ban giám đốc.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- AI Agent phát hiện doanh số đồ uống giải khát tại 12 cửa hàng quận Cầu Giấy tăng 45% do nắng nóng bất thường nhưng tỷ lệ hết hàng lên tới 35%.
- Giám đốc Vận hành lập tức phê duyệt điều chuyển 1 xe tải chở nước giải khát từ kho tổng Đan Phượng tiếp ứng trước 14:00 chiều, giúp chuỗi WinMart+ thu thêm hơn 180 triệu đồng doanh thu trong ngày.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng Data Analytics Agent, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không thao tác hoặc ghi đè trực tiếp lên tệp dữ liệu thô gốc; không để mô hình ngôn ngữ tự cộng trừ nhân chia số liệu tài chính; không tùy tiện xóa bỏ các giá trị ngoại lai (outliers) khi chưa phân tích nguyên nhân vì có thể đó là xu hướng tiêu dùng đột biến mới.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bắt buộc ủy quyền toàn bộ phép tính toán thống kê cho thư viện Python (Pandas, NumPy) chạy độc lập; thiết lập nhật ký cách ly dữ liệu lỗi minh bạch; gắn kết mọi phát hiện dữ liệu với các khuyến nghị hành động kinh doanh cụ thể và khả thi.</p>
</div>

---

## 6. Tổng kết

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #FFFFFF; border: 2px solid #3B82F6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(59,130,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">1. Chu Trình 5 Bước Khép Kín</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tiếp nhận dữ liệu -> Làm sạch -> Tính toán KPI -> Trích xuất Insight -> Xuất bản báo cáo quản trị.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #10B981; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">2. An Toàn Dữ Liệu Gốc</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tuyệt đối bảo toàn dữ liệu gốc, chỉ xử lý trên bản sao lưu và ghi nhật ký cách ly dữ liệu lỗi rõ ràng.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #F59E0B; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(245,158,11,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">3. Phân Định Rõ Vai Trò</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Python script đảm nhận 100% phép tính số học; LLM đảm nhận suy luận tương quan và diễn giải ngôn ngữ.</p>
  </div>
  <div style="background: #FFFFFF; border: 2px solid #8B5CF6; border-radius: 20px; padding: 20px; box-shadow: 0 4px 12px rgba(139,92,246,0.05);">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px;">
      <h4 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">4. Giá Trị Thực Tiễn WinCommerce</h4>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Rút ngắn thời gian sản xuất báo cáo từ 3 ngày xuống 90 phút, giảm 22% tỷ lệ hao hụt hàng tươi sống.</p>
  </div>
</div>

---

## 7. Tài liệu tham khảo

1. McKinney, W. (2022). *Python for Data Analysis (3rd ed.)*. O'Reilly Media.
2. Provost, F., & Fawcett, T. (2013). *Data Science for Business*. O'Reilly Media.
3. Davenport, T. H. (2018). *The AI Advantage: How to Put the Artificial Intelligence Revolution to Work*. MIT Press.
4. Masan Group. (2024). *WinCommerce Retail Analytics & Automated Supply Chain Operations Report*.

# Lesson 1: Thiết kế Automated BI Reporting Workflow.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Phân định rõ ranh giới và đặc trưng cấu trúc của <strong>Hệ thống Báo cáo Quản trị 3 cấp độ (3-Tier Management Reporting)</strong> gồm Báo cáo Vận hành, Báo cáo Chiến thuật và Báo cáo Chiến lược.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Thiết lập hoàn chỉnh <strong>Quy trình 4 bước Tự động hóa Báo cáo BI (Automated BI Reporting Workflow)</strong> từ tích hợp dữ liệu, chuẩn hóa chỉ số đến trực quan hóa và kiểm duyệt phân quyền phát hành.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Ứng dụng AI Agent để tự động hóa bảng điều khiển giám sát doanh số vàng trang sức và quản trị hiệu suất bán hàng đa kênh tại PNJ.</li>
  </ul>
</div>

---

## 2. PNJ và Bài Toán Chuẩn Hóa Hệ Thống Báo Cáo Quản Trị Đa Tầng

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ) là thương hiệu bán lẻ trang sức hàng đầu Việt Nam với mạng lưới hơn 400 trung tâm kim hoàn và hàng nghìn điểm bán hàng liên kết trên toàn quốc, phục vụ đa dạng các phân khúc khách hàng từ quà tặng cá nhân, trang sức cưới đến vàng miếng tích lũy.
  </p>
</div>

Trong ngành kinh doanh vàng bạc đá quý, giá vàng nguyên liệu biến động theo từng phút theo giá vàng thế giới và tỷ giá hối đoái. Đồng thời, cấu trúc sản phẩm của PNJ có độ phức tạp rất cao: Giá bán một món trang sức vàng 18K gắn kim cương được cấu thành từ giá nguyên liệu vàng, tiền công chế tác và giá trị đá quý đính kèm. Trước đây, các cửa hàng trưởng, giám đốc khu vực và ban tổng giám đốc đều sử dụng chung những tệp bảng tính xuất dữ liệu thô dài hàng nghìn dòng. Tình trạng "ngập lụt dữ liệu nhưng đói thông tin" diễn ra phổ biến: Cửa hàng trưởng mất cả buổi sáng tổng hợp số liệu tồn quầy thay vì chăm sóc khách hàng VIP; giám đốc khu vực thiếu công cụ so sánh tỷ lệ hoàn thành kế hoạch tuần giữa các chi nhánh; và Hội đồng Quản trị phải đối mặt với các báo cáo chậm trễ nhiều ngày khiến việc phòng ngừa rủi ro biến động giá vàng bị giảm hiệu quả.

Trước thách thức đó, PNJ đã xây dựng **Automated BI Reporting Workflow** trên nền tảng Google Antigravity. Hệ thống phân tách mạch lạc dữ liệu theo kiến trúc 3 cấp độ báo cáo: Cửa hàng trưởng nhận bảng thông báo vận hành tức thời theo giờ; Giám đốc khu vực theo dõi bảng chỉ số chiến thuật so sánh kế hoạch (Variance Analysis) theo tuần; và Ban Lãnh đạo nhận báo cáo chiến lược tích hợp trực tiếp các khuyến nghị hành động Minto. Toàn bộ chu trình từ thu thập giao dịch POS đến xuất bản báo cáo phân quyền hoàn tất tự động chỉ trong 15 phút đầu giờ làm việc, giúp PNJ tăng 28% tốc độ ra quyết định điều chuyển hàng hóa giữa các trung tâm kim hoàn và tối ưu hóa biên lợi nhuận ròng.

---

## 3. Kiến Trúc Báo Cáo Quản Trị 3 Cấp Độ Và Quy Trình Tự Động Hóa BI

Để báo cáo thực sự phục vụ công tác điều hành thay vì trở thành gánh nặng giấy tờ, hệ thống thông tin thông minh (Business Intelligence - BI) phải phân loại đúng đối tượng thụ hưởng và tự động hóa toàn bộ đường ống xử lý dữ liệu.

### 3.1. Hệ thống Báo cáo Quản trị 3 cấp độ (3-Tier Management Reporting Architecture)

```
+----------------------------------------------------------------------------------------------------+
|                          KIẾN TRÚC BÁO CÁO QUẢN TRỊ DOANH NGHIỆP 3 CẤP ĐỘ                          |
+------------------------------------+----------------------------------+----------------------------+
| 1. BÁO CÁO VẬN HÀNH (OPERATIONAL)  | 2. BÁO CÁO CHIẾN THUẬT (TACTICAL)| 3. BÁO CÁO CHIẾN LƯỢC      |
| Cấp bậc: Cửa hàng trưởng / Trưởng ca| Cấp bậc: Giám đốc Vùng / Ngành hàng| Cấp bậc: Tổng Giám đốc / HĐQT|
| Tần suất: Theo giờ / Hàng ngày     | Tần suất: Hàng tuần / Hàng tháng | Tần suất: Hàng tháng / Hàng quý|
| Chi tiết: Từng mã SKU, quầy vàng   | Chi tiết: Phân tích lệch KPI vùng| Chi tiết: Sức khỏe tài chính, P&L|
+------------------------------------+----------------------------------+----------------------------+
```

1. **Cấp độ 1 - Báo cáo Vận hành (Operational Reporting):**
   - *Đối tượng phục vụ:* Cửa hàng trưởng, Trưởng quầy trang sức, Giám sát kho hàng.
   - *Đặc điểm:* Tần suất cập nhật liên tục (theo giờ hoặc cuối mỗi ca làm việc); cấp độ dữ liệu chi tiết nhất (Transaction & SKU Level).
   - *Mục tiêu:* Phục vụ các quyết định tức thời: Kiểm đếm số lượng trang sức vàng tại từng tủ trưng bày, cảnh báo sản phẩm đã xuất kho nhưng chưa thanh toán, và rà soát các giao dịch có giá trị đơn hàng vượt định mức.
2. **Cấp độ 2 - Báo cáo Chiến thuật (Tactical Reporting):**
   - *Đối tượng phục vụ:* Giám đốc Khu vực, Giám đốc Chi nhánh, Trưởng phòng Ngành hàng Trang sức Vàng ta / Vàng tây / Bạc Style by PNJ.
   - *Đặc điểm:* Tần suất định kỳ hàng tuần hoặc hàng tháng; tập trung vào phân tích khoảng cách sai lệch giữa mục tiêu kế hoạch và thực tế (Variance Analysis).
   - *Mục tiêu:* Đánh giá hiệu suất nhân viên tư vấn, đối chiếu chỉ số doanh thu trên từng mét vuông mặt sàn quầy kệ, và đề xuất điều chuyển mã hàng tồn chậm giữa các chi nhánh lân cận.
3. **Cấp độ 3 - Báo cáo Chiến lược (Strategic / Executive Reporting):**
   - *Đối tượng phục vụ:* Chủ tịch Hội đồng Quản trị, Tổng Giám đốc, Giám đốc Tài chính (CFO), Giám đốc Khối Bán lẻ.
   - *Đặc điểm:* Tần suất định kỳ hàng tháng, hàng quý hoặc báo cáo thường niên; trình bày dưới dạng bảng chỉ số tinh gọn (Executive KPI Dashboard) gắn kèm nhận định điều hành.
   - *Mục tiêu:* Cung cấp bức tranh toàn diện về chỉ số hoàn vốn đầu tư (ROI), biên lợi nhuận gộp toàn chuỗi, xu hướng biến động giá vàng thị trường và kịch bản tăng trưởng thị phần trong dài hạn.

### 3.2. Quy trình 4 bước Tự động hóa Báo cáo BI (Automated BI Reporting Workflow)

1. **Bước 1 - Đồng bộ hóa và kiểm định chất lượng dữ liệu nguồn (Source Ingestion & Gate Check):**
   - AI Agent kết nối tự động với hệ thống ERP SAP và cơ sở dữ liệu bán hàng POS thông qua các công cụ MCP.
   - Thực thi chốt kiểm tra dữ liệu đầu vào: Xác thực đủ các trường doanh thu, trọng lượng vàng, tiền công và loại trừ các giao dịch ghi nhận thử nghiệm.
2. **Bước 2 - Tính toán và chuẩn hóa bảng chỉ số đo lường (Metric Aggregation & KPI Modeling):**
   - Thực hiện gom nhóm dữ liệu theo các chiều phân tích chuẩn: Thời gian (Ngày/Tuần/Tháng), Kênh bán hàng (Cửa hàng truyền thống PNJ Gold / PNJ Silver / E-commerce), Khu vực địa lý (Miền Bắc / Miền Trung / Miền Nam).
   - Tính toán các chỉ số dẫn dắt: Doanh thu thuần, Biên lợi nhuận gộp %, Giá trị đơn hàng trung bình (AOV), Tỷ lệ chuyển đổi khách vào cửa hàng (Footfall-to-Conversion Rate).
3. **Bước 3 - Bố cục trực quan hóa và tổng hợp nhận định tự động (Layout Rendering & Insight Synthesis):**
   - Áp dụng các nguyên tắc thiết kế thị giác: Đặt các thẻ tóm tắt chỉ số chính (KPI Metric Cards) ở góc trên bên trái, biểu đồ đường thể hiện xu hướng thời gian, và biểu đồ cột so sánh hiệu suất giữa các vùng.
   - Kích hoạt kỹ năng phân tích của Agent để tự động phát hiện các điểm bất thường và diễn giải lý do ngắn gọn dưới từng biểu đồ.
4. **Bước 4 - Kiểm chứng chéo và phát hành theo phân quyền (Cross-verification & Role-based Distribution):**
   - Đối chiếu tổng kiểm tra (Control Totals) giữa tổng doanh thu trên báo cáo BI và sổ sách kế toán ERP.
   - Tự động xuất bản và gửi báo cáo theo đúng phân quyền bảo mật: Cửa hàng trưởng chỉ xem số liệu của cửa hàng mình, Giám đốc vùng xem toàn vùng, Ban Tổng Giám đốc xem toàn tập đoàn.

| Tiêu Chí Phân Định | Báo Cáo Vận Hành | Báo Cáo Chiến Thuật | Báo Cáo Chiến Lược |
| :--- | :--- | :--- | :--- |
| **Cấp độ người dùng** | Cửa hàng trưởng / Trưởng ca | Giám đốc Vùng / Trưởng ngành hàng | Ban Tổng Giám đốc / HĐQT |
| **Độ trễ dữ liệu** | Gần thời gian thực (< 1 giờ) | Chậm 1 ngày (Daily / Weekly) | Định kỳ tháng / quý |
| **Nội dung chủ đạo** | Danh mục SKU, tồn quầy, lỗi giao dịch | Đạt tiến độ KPI, hiệu suất nhân sự | Lợi nhuận gộp, ROIC, rủi ro thị trường |
| **Hình thức hiển thị** | Bảng chi tiết, danh sách kiểm tra | Biểu đồ đối chiếu mục tiêu, bảng xếp hạng | Thẻ KPI cô đọng, tóm tắt điều hành |

---

## 4. Ứng Dụng Thực Tế Và Phối Hợp Skills Của AI Agent Tại PNJ

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tại PNJ Chi nhánh Miền Tây, kỳ tổng kết tháng 10 ghi nhận một hiện tượng bất thường: Tổng doanh thu toàn chi nhánh vượt 8% so với kế hoạch tháng, nhưng tổng lợi nhuận gộp thực tế lại hụt 12% so với ngân sách dự kiến. Giám đốc Chi nhánh cần một báo cáo BI tự động phân tích rõ nguyên nhân sai lệch và đề xuất phương án điều chỉnh ngay trước cuộc họp giao ban với Tổng Giám đốc.

### 4.2. Quy trình phân tích và phối hợp Skills của AI Agent
1. **Bước 1 - Nạp và kết nối bảng dữ liệu (`bi_data_integrator`):** Agent kết hợp bảng doanh số bán lẻ `pnj_store_sales.csv` với bảng định mức chi phí sản phẩm `pnj_product_margins.csv`.
2. **Bước 2 - Phân rã chỉ số chênh lệch kế hoạch (`variance_analyzer`):**
   Agent thực hiện phân rã chênh lệch lợi nhuận gộp và phát hiện:
   - Ngành hàng Vàng miếng tích lũy (biên lợi nhuận gộp chỉ 1,2%) đạt doanh thu tăng vọt 45% do giá vàng thế giới sốt nóng.
   - Ngành hàng Trang sức Vàng đính đá Cz và Kim cương (biên lợi nhuận gộp cao từ 28% đến 35%) lại giảm doanh số 14% do đội ngũ tư vấn dồn lực tiếp đón khách mua vàng miếng.
   - Sự dịch chuyển cơ cấu sản phẩm (Product Mix Shift) theo hướng tiêu cực chính là căn nguyên khiến doanh thu tăng nhưng lợi nhuận giảm.
3. **Bước 3 - Thiết kế bố cục báo cáo 3 cấp độ (`dashboard_layout_architect`):**
   Agent định dạng báo cáo chiến thuật: Đặt biểu đồ thác nước (Waterfall Chart) thể hiện tác động của từng ngành hàng vào lợi nhuận ở trung tâm, đi kèm danh sách 5 trung tâm kim hoàn có tỷ lệ bán hàng trang sức sụt giảm sâu nhất.
4. **Bước 4 - Soạn thảo tóm tắt điều hành theo nguyên lý Minto (`executive_narrator`):**
   Agent đưa trực tiếp khuyến nghị lên đầu trang: Yêu cầu áp dụng cơ chế thưởng hoa hồng bổ sung cho dòng trang sức chế tác cao cấp và tái phân bổ quầy giao dịch vàng miếng riêng biệt để không chiếm dụng thời gian tư vấn trang sức cao cấp.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Báo cáo phân tích tự động xuất bản trước cuộc họp 30 phút, nhận được sự đánh giá rất cao từ Ban Giám đốc nhờ số liệu sắc bén và chỉ ra đúng căn nguyên cơ cấu sản phẩm.
- Chi nhánh triển khai ngay chính sách phân tách quầy vàng miếng và tái định hướng KPI tuần: Trong 2 tuần tiếp theo của tháng 11, tỷ trọng doanh số trang sức đính đá phục hồi trở lại mức 32%, đưa lợi nhuận gộp toàn chi nhánh trở về đúng quỹ đạo mục tiêu.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng đường ống tự động hóa Báo cáo BI, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không được phép gửi cùng một mẫu báo cáo chi tiết dày đặc dữ liệu cho cấp lãnh đạo chiến lược; tránh để đường ống tự động phát hành báo cáo khi chưa hoàn tất bước đối soát tổng kiểm tra (Control Totals) với sổ cái kế toán; tuyệt đối không vi phạm nguyên tắc bảo mật phân quyền dữ liệu khiến thông tin nhạy cảm về biên lợi nhuận bị rò rỉ rộng rãi.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Thiết kế giao diện trực quan hóa bám sát nhu cầu tác nghiệp thực tế của từng tầng quản trị; chuẩn hóa từ điển chỉ số dữ liệu (Data Dictionary) thống nhất trên toàn tập đoàn; luôn tích hợp khả năng mở rộng đi sâu vào chi tiết (Drill-down) từ tổng quan cấp tập đoàn xuống từng cửa hàng khi người dùng có nhu cầu kiểm tra sâu.</p>
</div>

---

## 6. Tổng kết

<table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px;">
  <thead>
    <tr style="background: #0284C7; color: #FFFFFF; text-align: left;">
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Giai Đoạn Báo Cáo</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Quy Trình Kỹ Thuật Trọng Tâm</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Ý Nghĩa Vận Hành Tại PNJ</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">1. Phân tầng kiến trúc báo cáo</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Thiết lập 3 cấp độ: Vận hành (cửa hàng), Chiến thuật (khu vực), Chiến lược (HĐQT).</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đúng người, đúng thông tin, đúng thời điểm; loại bỏ hoàn toàn tình trạng thừa dữ liệu thừa giấy tờ.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">2. Tính toán & Mô hình hóa chỉ số</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Tự động gom nhóm doanh thu theo mã hàng, tính toán biên lợi nhuận gộp và mức độ lệch kế hoạch.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Phát hiện ngay lập tức các hiện tượng suy giảm biên lợi nhuận do biến động cơ cấu sản phẩm.</td>
    </tr>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">3. Trực quan hóa thị giác chuẩn mực</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Sử dụng thẻ KPI tinh gọn, biểu đồ đường xu hướng và biểu đồ thác nước thể hiện cơ cấu.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Giúp các nhà quản trị nắm bắt bản chất vấn đề chỉ trong vòng 30 giây quan sát.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">4. Đối soát và Phân quyền tự động</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Kiểm tra tổng đối soát trước khi gửi và áp dụng chính sách phân quyền truy cập nghiêm ngặt.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Bảo mật tuyệt đối thông tin kinh doanh chiến lược và đảm bảo tính chính xác 100% của báo cáo.</td>
    </tr>
  </tbody>
</table>

---

## 7. Tài liệu tham khảo

1. Few, S. (2013). *Information Dashboard Design: Displaying Data for At-a-Glance Monitoring* (2nd ed.). Analytics Press.
2. Eckerson, W. W. (2010). *Performance Dashboards: Measuring, Monitoring, and Managing Your Business* (2nd ed.). John Wiley & Sons.
3. Kimball, R., & Ross, M. (2013). *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling* (3rd ed.). John Wiley & Sons.
4. Parmenter, D. (2015). *Key Performance Indicators: Developing, Implementing, and Using Winning KPIs* (3rd ed.). John Wiley & Sons.

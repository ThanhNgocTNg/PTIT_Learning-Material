# Lesson 1: Thiết kế KPI Framework và phân tích hiệu suất kinh doanh.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững phương pháp thiết kế <strong>Mô hình cây chỉ số KPI (KPI Driver Tree)</strong> kết nối mục tiêu chiến lược với các chỉ số tác nghiệp.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Làm chủ 3 hệ quy chiếu so sánh hiệu suất chuẩn: So với kỳ trước (YoY/MoM), So với kế hoạch ngân sách (Actual vs Target) và So với chuẩn ngành (Benchmark).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Vận dụng KPI Framework để phân tích hiệu suất kinh doanh ngành hàng sữa nước tại Công ty Cổ phần Sữa Việt Nam (Vinamilk).</li>
  </ul>
</div>

---

## 2. Vinamilk và Thách Thức Quản Trị Hiệu Suất Hệ Thống Phân Phối Đa Kênh

Là doanh nghiệp dẫn đầu ngành sữa tại Việt Nam với thị phần áp đảo, Công ty Cổ phần Sữa Việt Nam (Vinamilk) sở hữu mạng lưới phân phối rộng khắp gồm hơn 250.000 điểm bán lẻ truyền thống (kênh GT), hàng nghìn siêu thị hiện đại (kênh MT) và hệ thống cửa hàng Giấc Mơ Sữa Việt. Mỗi quý, ban giám đốc phải quản lý hàng trăm chỉ tiêu hiệu suất trải dài từ sản lượng tiêu thụ, doanh thu thuần, tỷ suất lợi nhuận gộp đến thị phần từng vùng địa lý.

Trước khi ứng dụng KPI Framework chuẩn mực trên hệ thống AI Agent, bộ phận phân tích tài chính đối mặt với 3 trở ngại lớn:
1. **Thiếu sự liên kết toán học giữa các chỉ số:** Khi doanh thu thuần của một khu vực không đạt kế hoạch, các phòng ban thường đổ lỗi cho nhau (bộ phận bán hàng cho rằng giá cao, bộ phận tiếp thị cho rằng khuyến mãi ít, bộ phận chuỗi cung ứng cho rằng đứt hàng) mà không có mô hình cây chỉ số để lượng hóa chính xác tỷ trọng đóng góp của từng nguyên nhân.
2. **Khập khiễng trong hệ quy chiếu so sánh:** Việc so sánh doanh thu tháng này với tháng trước (MoM) thường bị méo mó bởi tính chất mùa vụ (ví dụ: mùa hè nhu cầu sữa chua tăng cao, mùa tựu trường nhu cầu sữa học đường tăng mạnh).
3. **Phân tích dừng lại ở số liệu rời rạc:** Các báo cáo hiệu suất chỉ liệt kê danh sách các chỉ số đơn lẻ mà không chỉ ra được đòn bẩy kinh doanh then chốt cần can thiệp để phục hồi mục tiêu lợi nhuận.

Doanh nghiệp đòi hỏi một **Mô hình cây chỉ số KPI Driver Tree khép kín**, giúp AI Agent tự động bóc tách các yếu tố cấu thành doanh thu và lợi nhuận, so sánh theo các hệ quy chiếu chuẩn và chỉ ra chính xác điểm nghẽn hiệu suất.

---

## 3. Khung Lý Thuyết Về Thiết Kế KPI Framework & So Sánh Hiệu Suất

Nếu doanh nghiệp theo dõi các chỉ số KPI một cách rời rạc mà không có sự liên kết cấu trúc cây, nhà quản trị sẽ bị ngập chìm trong hàng trăm biểu đồ con số mà vẫn không hiểu được bức tranh tổng thể về sức khỏe tài chính.

Hậu quả là việc phân bổ ngân sách và nguồn lực bị dàn trải, các biện pháp can thiệp tác nghiệp không tác động đúng vào đòn bẩy dẫn dắt mục tiêu, làm suy giảm hiệu quả sinh lời trên vốn đầu tư. Nắm vững phương pháp thiết kế KPI Driver Tree và 3 hệ quy chiếu so sánh là chìa khóa để vận hành phân tích hiệu suất kinh doanh chính xác.

### 3.1. Mô hình Cây chỉ số KPI Driver Tree trong sản xuất và phân phối

Mô hình KPI Driver Tree phân rã chỉ số mục tiêu tài chính cấp cao nhất (North Star Metric) thành các tầng chỉ số thành phần theo công thức toán học chặt chẽ:

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 1.5px solid #3B82F6; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(59,130,246,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #2563EB; font-size: 15px;">Tầng 1: Mục tiêu Lợi nhuận gộp</h4>
    <p style="margin: 0 0 8px 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Lợi nhuận gộp (Gross Profit) = Doanh thu thuần (Net Revenue) x Tỷ suất lợi nhuận gộp (Gross Margin Rate %).</p>
    <p style="margin: 0; font-size: 12.5px; color: #64748B;">Phản ánh năng lực sinh lời cốt lõi của hoạt động sản xuất kinh doanh sữa.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #10B981; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(16,185,129,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #059669; font-size: 15px;">Tầng 2: Phân rã Doanh thu thuần</h4>
    <p style="margin: 0 0 8px 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Doanh thu thuần = Sản lượng tiêu thụ (Volume - Tấn) x Giá bán trung bình thực tế (Realized Net Price per Ton).</p>
    <p style="margin: 0; font-size: 12.5px; color: #64748B;">Bóc tách tác động của yếu tố sản lượng tiêu thụ và yếu tố giá bán sau chiết khấu.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #F59E0B; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(245,158,11,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #D97706; font-size: 15px;">Tầng 3: Đòn bẩy Mạng lưới bán lẻ</h4>
    <p style="margin: 0 0 8px 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Sản lượng tiêu thụ = Số điểm bán hoạt động (Active Outlets) x Sản lượng tiêu thụ bình quân mỗi điểm bán (Drop Size).</p>
    <p style="margin: 0; font-size: 12.5px; color: #64748B;">Đo lường độ phủ của kênh phân phối và hiệu quả bán hàng tại từng cửa hàng tạp hóa/siêu thị.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #8B5CF6; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(139,92,246,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #7C3AED; font-size: 15px;">Tầng 4: Yếu tố Chi phí & Khuyến mãi</h4>
    <p style="margin: 0 0 8px 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Giá bán thực tế = Giá niêm yết danh nghĩa - Chiết khấu thương mại (Trade Promo) - Chi phí hỗ trợ người tiêu dùng (Consumer Promo).</p>
    <p style="margin: 0; font-size: 12.5px; color: #64748B;">Kiểm soát ngân sách xúc tiến bán hàng và biên độ giảm giá thực tế.</p>
  </div>
</div>

### 3.2. Ba hệ quy chiếu so sánh hiệu suất kinh doanh chuẩn mực

Để đánh giá một chỉ số đạt hay không đạt, hệ thống bắt buộc đặt chỉ số vào 3 hệ quy chiếu:
1. **So sánh với cùng kỳ năm trước (Year-over-Year - YoY):**
   - Loại trừ hoàn toàn yếu tố mùa vụ và chu kỳ lễ Tết trong tiêu thụ hàng FMCG.
   - Công thức: $	ext{YoY Growth \%} = rac{	ext{Actual}_t - 	ext{Actual}_{t-12}}{	ext{Actual}_{t-12}} 	imes 100\%$.
2. **So sánh với kế hoạch ngân sách (Actual vs Target / Budget):**
   - Đo lường mức độ hoàn thành cam kết chiến lược được Hội đồng quản trị thông qua.
   - Công thức: $	ext{Variance \%} = rac{	ext{Actual} - 	ext{Target}}{	ext{Target}} 	imes 100\%$.
3. **So sánh với chuẩn đối chứng hoặc nhóm tương đương (Benchmark / Cohort Comparison):**
   - So sánh hiệu suất giữa các vùng địa lý có đặc thù tương đồng (ví dụ: so sánh tốc độ tăng trưởng miền Tây Nam Bộ với miền Đông Nam Bộ).

---

## 4. Xây Dựng Cây KPI Phân Tích Hiệu Suất Doanh Thu Tại Vinamilk

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tại Vinamilk, dữ liệu tệp `vinamilk_monthly_kpi_summary.csv` tổng hợp kết quả kinh doanh 5 dòng sản phẩm tại 3 miền Bắc, Trung, Nam. Ban Điều hành nhận thấy doanh thu quý 3 ngành hàng Sữa nước tại miền Trung đạt 485 tỷ đồng, giảm 6.7% so với mục tiêu kế hoạch 520 tỷ đồng, trong khi các miền khác đều vượt chỉ tiêu.

### 4.2. Quy trình phân tích và phối hợp Kỹ năng của AI Agent
AI Agent ứng dụng KPI Driver Tree để phân rã 3 tầng số liệu:
1. **Bước 1 - Phân rã Doanh thu thành Giá và Sản lượng:**
   - Sản lượng thực tế: 19.400 tấn (Mục tiêu: 20.000 tấn, hụt 3.0%).
   - Giá bán bình quân thực tế: 25.0 triệu VNĐ/tấn (Mục tiêu: 26.0 triệu VNĐ/tấn, hụt 3.8%).
   - Kết luận sơ bộ: Cả sản lượng tiêu thụ và giá bán thực tế đều sụt giảm, trong đó yếu tố giá bán đóng góp hơn 55% vào tổng mức chênh lệch thiếu hụt doanh thu.
2. **Bước 2 - Khoan sâu tầng điểm bán (Outlet Level):**
   - Số điểm bán hoạt động (Active Outlets) đạt 42.000 điểm, vượt kế hoạch 40.000 điểm.
   - Tuy nhiên, sản lượng bình quân mỗi điểm bán (Drop Size) giảm mạnh từ 500 kg/tháng xuống còn 462 kg/tháng (giảm 7.6%).
3. **Bước 3 - Kiểm tra chiết khấu thương mại:** Tỷ lệ chiết khấu thương mại tăng từ 4.5% lên 7.2% do các đại lý đẩy mạnh chương trình giảm giá cạnh tranh, nhưng không thúc đẩy được sức mua tương xứng.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Cây chỉ số KPI chỉ rõ: Điểm nghẽn không nằm ở độ phủ đại lý mà nằm ở sức mua tại từng điểm bán sụt giảm kết hợp với việc lãng phí ngân sách chiết khấu không hiệu quả.
- Ban Giám đốc Vinamilk quyết định dừng ngay chính sách chiết khấu tiền mặt đại trà tại miền Trung, chuyển ngân sách sang chương trình quà tặng trải nghiệm sản phẩm trực tiếp cho người tiêu dùng tại trường học và khu dân cư.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không so sánh hiệu suất tháng này với tháng liền kề (MoM) cho các ngành hàng có tính chu kỳ mùa vụ cao như sữa và đồ uống mà bỏ qua so sánh cùng kỳ năm trước (YoY); không gán ghép các chỉ số rời rạc vào một cây KPI nếu các nhánh không thỏa mãn công thức toán học xác định; tránh việc chỉ nhìn vào chỉ số doanh thu tổng mà bỏ qua tỷ suất lợi nhuận gộp.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Xây dựng cây KPI Driver Tree có quan hệ toán học chặt chẽ từ chỉ số cấp cao đến chỉ số tác nghiệp; luôn đối chiếu đồng thời trên cả 3 hệ quy chiếu: YoY, Actual vs Target và Benchmark; phân rã rõ ràng ranh giới giữa yếu tố khối lượng (Volume) và yếu tố giá trị (Price/Mix).</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Tầng cây chỉ số</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 35%;">Công thức liên kết toán học</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 40%;">Ý nghĩa điều hành tại Vinamilk</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">1. Lợi nhuận gộp</td>
        <td style="padding: 12px 16px; color: #475569;">Doanh thu thuần x Gross Margin %</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Mục tiêu tài chính cấp cao của Hội đồng quản trị</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">2. Doanh thu thuần</td>
        <td style="padding: 12px 16px; color: #475569;">Sản lượng tiêu thụ x Giá bán thực tế</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Phân định đóng góp giữa sản lượng và chính sách giá</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">3. Đòn bẩy mạng lưới</td>
        <td style="padding: 12px 16px; color: #475569;">Số điểm bán hoạt động x Sản lượng/điểm bán</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đánh giá sức khỏe độ phủ kênh phân phối GT và MT</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">4. Giá thực tế</td>
        <td style="padding: 12px 16px; color: #475569;">Giá niêm yết - Chiết khấu thương mại</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Kiểm soát hiệu quả chi phí ngân sách khuyến mãi</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Parmenter, D. (2015). *Key Performance Indicators: Developing, Implementing, and Using Winning KPIs (3rd ed.)*. John Wiley & Sons.
2. Kaplan, R. S., & Norton, D. P. (1996). *The Balanced Scorecard: Translating Strategy into Action*. Harvard Business School Press.
3. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten (2nd ed.)*. Analytics Press.

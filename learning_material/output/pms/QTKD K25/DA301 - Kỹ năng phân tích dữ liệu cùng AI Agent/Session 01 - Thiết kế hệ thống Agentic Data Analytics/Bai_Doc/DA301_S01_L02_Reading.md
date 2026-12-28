# Lesson 2: Chuyển đổi Business Questions thành Analytical Tasks.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Khung chuyển đổi B2A 4 bước</strong> để dịch chuyển câu hỏi kinh doanh trừu tượng thành các tác vụ phân tích dữ liệu cụ thể.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ phương pháp xác định chỉ số mục tiêu, chỉ số thành phần và các chiều cắt dữ liệu trong bán lẻ.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Áp dụng thành thạo công thức tính Doanh thu thuần, Giá trị đơn hàng trung bình (AOV) và Tỷ suất lợi nhuận gộp tại Thế Giới Di Động.</li>
  </ul>
</div>

---

## 2. Thế Giới Di Động và Thách Thức Dịch Chuyển Yêu Cầu Quản Trị Thành Tác Vụ Dữ Liệu

Ban Giám đốc chuỗi Điện Thoại Siêu Rẻ và Thế Giới Di Động thường đưa ra những câu hỏi quản trị mang tính định hướng cao như: *"Tại sao doanh số ngành hàng phụ kiện tháng này tăng trưởng chậm hơn kỳ vọng?"* hoặc *"Cần điều chỉnh cơ cấu tồn kho thế nào để cải thiện biên lợi nhuận trước mùa mua sắm cuối năm?"*.

Những câu hỏi kinh doanh này chứa đựng nhiều khái niệm trừu tượng. Nếu chuyên viên phân tích nạp nguyên văn câu hỏi chung chung vào công cụ tìm kiếm hoặc AI Agent mà không qua khâu phân rã nhiệm vụ, hệ thống sẽ đưa ra những câu trả lời lý thuyết chung chung, không có căn cứ định lượng thực tế.

Doanh nghiệp đòi hỏi một **Quy trình chuyển đổi chuẩn hóa (B2A Framework)** nhằm bóc tách mục tiêu quản trị thành danh mục dữ liệu cần trích xuất, công thức chỉ số cần tính toán và các giả thuyết cụ thể cần kiểm chứng.

---

## 3. Khung Lý Thuyết Chuyển Đổi Business Questions Thành Analytical Tasks

Nếu người làm dữ liệu không nắm vững phương pháp chuyển đổi câu hỏi kinh doanh thành tác vụ phân tích, họ sẽ rơi vào cái bẫy phân tích lan man: trích xuất hàng triệu dòng dữ liệu không cần thiết, tính toán hàng chục chỉ số không liên quan đến quyết định quản trị và đưa ra những bảng số liệu rườm rà.

Hậu quả là ban lãnh đạo không tìm thấy thông tin cần thiết để ra quyết định, bỏ lỡ thời điểm vàng giải phóng tồn kho hoặc điều chỉnh giá bán, dẫn đến thất thoát cơ hội doanh thu lớn. Nắm vững khung chuyển đổi 4 bước giúp kết nối chặt chẽ giữa tư duy kinh doanh và kỹ thuật phân tích dữ liệu.

### 3.1. Khung chuyển đổi B2A bốn bước chuẩn mực

Quy trình chuyển đổi câu hỏi kinh doanh thành tác vụ phân tích được thực hiện tuần tự qua 4 bước:

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 1.5px solid #3B82F6; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(59,130,246,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #2563EB; font-size: 15px;">Bước 1: Định hình câu hỏi & Mục tiêu quyết định</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Làm rõ mục tiêu quản trị: Quyết định kinh doanh nào sẽ được đưa ra sau phân tích? Ai là người sử dụng kết quả và giới hạn thời gian thực hiện?</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #10B981; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(16,185,129,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #059669; font-size: 15px;">Bước 2: Xác định hệ thống chỉ số & Chiều phân tích</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Xác định chỉ số mục tiêu cốt lõi (Target Metric), các chỉ số thành phần dẫn dắt (Driver Metrics) và các chiều cắt dữ liệu (Dimensions) như khu vực, cửa hàng, kênh bán.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #F59E0B; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(245,158,11,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #D97706; font-size: 15px;">Bước 3: Lựa chọn phương pháp phân tích phù hợp</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Lựa chọn phương pháp: Phân tích mô tả (Descriptive), Phân tích chẩn đoán tìm nguyên nhân (Diagnostic), Phân tích dự báo (Predictive) hay Đề xuất giải pháp (Prescriptive).</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #8B5CF6; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(139,92,246,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #7C3AED; font-size: 15px;">Bước 4: Phân rã thành chuỗi Tác vụ nguyên tử</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Chia nhỏ thành chuỗi tác vụ cụ thể: Lọc dữ liệu -> Làm sạch -> Tính toán công thức -> Đối chiếu chênh lệch -> Tổng hợp nhận định có kiểm chứng.</p>
  </div>
</div>

### 3.2. Hệ thống công thức chỉ số bán lẻ cốt lõi tại Thế Giới Di Động

Để đảm bảo tính nhất quán số liệu trên toàn hệ thống, các công thức chỉ số tài chính bán lẻ được chuẩn hóa như sau:
- **Doanh thu thuần (Net Revenue):**
  $$	ext{Net Revenue} = 	ext{Gross Sales} - 	ext{Discount Amount} - 	ext{Return Amount}$$
- **Giá trị đơn hàng trung bình (Average Order Value - AOV):**
  $$	ext{AOV} = rac{	ext{Net Revenue}}{	ext{Completed Orders}}$$
- **Tỷ suất lợi nhuận gộp (Gross Margin Rate %):**
  $$	ext{Gross Margin \%} = rac{	ext{Net Revenue} - 	ext{Cost of Goods Sold (COGS)}}{	ext{Net Revenue}} 	imes 100\%$$

---

## 4. Ứng Dụng Khung B2A Giải Quyết Bài Toán Doanh Thu Phụ Kiện Tại Thế Giới Di Động

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tổng Giám đốc đặt câu hỏi: *"Doanh thu phụ kiện tháng này tăng 12% so với tháng trước nhưng tại sao lợi nhuận gộp của ngành hàng lại sụt giảm 5%?"*. Chuyên viên dữ liệu cần ứng dụng khung B2A để thiết lập kịch bản phân tích cho AI Agent.

### 4.2. Quy trình phân tích và phối hợp Kỹ năng của AI Agent
1. **Bước 1 - Dịch câu hỏi thành mục tiêu định lượng:** Xác định biến động của 3 yếu tố: Giá trị chiết khấu trung bình trên mỗi đơn hàng, cơ cấu tỷ trọng sản phẩm bán ra (Product Mix) và giá vốn hàng bán.
2. **Bước 2 - Phân rã thành 3 tác vụ phân tích:**
   - *Tác vụ 1:* Tính toán Doanh thu gộp, Chiết khấu và Doanh thu thuần của từng nhóm phụ kiện (Ốp lưng, Cáp sạc, Tai nghe, Pin dự phòng).
   - *Tác vụ 2:* Tính tỷ suất lợi nhuận gộp từng nhóm và đối chiếu với tháng trước.
   - *Tác vụ 3:* Phân tích tương quan giữa mức giảm giá và sản lượng tiêu thụ để phát hiện nhóm sản phẩm giảm giá sâu nhưng không kéo theo sản lượng bù đắp.
3. **Bước 3 - Thực thi và kiểm chứng:** Agent chạy công cụ tính toán số học trên tập dữ liệu giao dịch phụ kiện và phát hiện: Doanh thu tăng chủ yếu từ dòng pin sạc dự phòng giảm giá 35% có biên lợi nhuận thấp, trong khi dòng ốp lưng có biên lợi nhuận cao lại giảm 18% sản lượng.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Báo cáo phân tích chỉ rõ nguyên nhân cốt lõi gây sụt giảm lợi nhuận là do chính sách khuyến mãi lệch hướng vào nhóm sản phẩm có giá vốn cao.
- Ban Giám đốc lập tức quyết định điều chỉnh chính sách combo: Bán kèm pin sạc với ốp lưng và tai nghe cao cấp để phục hồi biên lợi nhuận gộp về mức mục tiêu 42%.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không giao câu hỏi quản trị chung chung trực tiếp cho AI Agent mà không xác định công thức và tiêu chí kiểm tra; không nhầm lẫn giữa doanh thu gộp và doanh thu thuần khi tính toán biên lợi nhuận; tránh việc thu thập dư thừa các trường dữ liệu không phục vụ trực tiếp cho câu hỏi quản trị.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn bám sát quy trình 4 bước B2A trước khi viết kịch bản câu lệnh cho Agent; định nghĩa tường minh công thức toán học và đơn vị tính cho từng chỉ số; thiết lập tiêu chuẩn nghiệm thu kết quả rõ ràng cho từng tác vụ phân tích con.</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Thành tố chuyển đổi</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 35%;">Nội dung nghiệp vụ</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 40%;">Đầu ra kỹ thuật cho AI Agent</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">1. Mục tiêu quyết định</td>
        <td style="padding: 12px 16px; color: #475569;">Làm rõ bài toán kinh doanh cần tháo gỡ</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">System Prompt định hình vai trò và phạm vi</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">2. Hệ thống chỉ số KPI</td>
        <td style="padding: 12px 16px; color: #475569;">Xác định chỉ số đo lường và chiều phân tích</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Công thức toán học và ràng buộc lọc dữ liệu</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">3. Phương pháp phân tích</td>
        <td style="padding: 12px 16px; color: #475569;">Lựa chọn mô tả, chẩn đoán hay dự báo</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Danh mục Kỹ năng nghiệp vụ tương ứng cần gọi</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">4. Tác vụ nguyên tử</td>
        <td style="padding: 12px 16px; color: #475569;">Chuỗi bước thực thi nối tiếp có kiểm chứng</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Quy trình điều phối Workflow tuần tự không lỗi</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O'Reilly Media.
2. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten (2nd ed.)*. Analytics Press.
3. Parmenter, D. (2015). *Key Performance Indicators: Developing, Implementing, and Using Winning KPIs (3rd ed.)*. John Wiley & Sons.

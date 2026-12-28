# Lesson 3: Phát triển Analytics Skills cho phát hiện bất thường và hình thành giả thuyết.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững 3 phương pháp phát hiện điểm dữ liệu bất thường (Outlier Detection): Phương pháp IQR, Phương pháp Z-Score và Quy tắc nghiệp vụ.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Làm chủ cấu trúc thiết lập một Giả thuyết kinh doanh chuẩn có thể kiểm chứng được (Testable Business Hypothesis).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Vận dụng kỹ năng phát hiện dị biệt và đề xuất giả thuyết kiểm chứng cho chuỗi đồ uống Highlands Coffee.</li>
  </ul>
</div>

---

## 2. Highlands Coffee và Thách Thức Nhận Diện Giao Dịch Bất Thường Tại Các Điểm Bán

Tại hệ thống Highlands Coffee, mỗi ngày có hàng trăm nghìn giao dịch được ghi nhận qua máy tính tiền POS và ứng dụng di động. Trong biển dữ liệu này, thường xuyên xuất hiện những điểm dữ liệu bất thường: một hóa đơn mua 100 ly cà phê trị giá 5 triệu đồng của doanh nghiệp đặt tiệc hội nghị, một cửa hàng có doanh thu giảm 80% trong ngày do sự cố cúp điện, hoặc một nhân viên áp dụng tỷ lệ chiết khấu vượt mức quy định của công ty.

Nếu hệ thống xử lý dữ liệu tự động xóa bỏ toàn bộ những điểm ngoại lai này, doanh nghiệp sẽ đánh mất cơ hội phục vụ các khách hàng B2B lớn hoặc bỏ lọt những dấu hiệu gian lận nội bộ. Ngược lại, nếu để nguyên những số liệu đột biến này mà không gắn cờ phân loại, các chỉ số trung bình và dự báo doanh số của chuỗi sẽ bị sai lệch nghiêm trọng.

Doanh nghiệp đòi hỏi phải **Phát triển Analytics Skills chuyên biệt để phát hiện bất thường**, phân loại chính xác nguyên nhân và chuyển hóa các điểm dị biệt thành những giả thuyết kinh doanh có giá trị hành động.

---

## 3. Khung Lý Thuyết Phát Hiện Điểm Bất Thường & Thiết Lập Giả Thuyết Kinh Doanh

Nếu người làm dữ liệu không nắm chắc các kỹ thuật phát hiện ngoại lai, họ sẽ lúng túng trong việc xử lý dữ liệu biên: hoặc loại bỏ nhầm dữ liệu quan trọng, hoặc để dữ liệu rác làm ô nhiễm kết quả phân tích.

Hậu quả là các quyết định quản trị bị đưa ra dựa trên những số liệu méo mó, dẫn đến việc đánh giá sai hiệu quả vận hành của các cửa hàng. Việc nắm vững 3 phương pháp phát hiện bất thường và cấu trúc giả thuyết kiểm chứng là công cụ sắc bén giúp người làm phân tích bảo vệ tính toàn vẹn của dữ liệu.

### 3.1. Ba phương pháp phát hiện điểm bất thường chuẩn mực

Tùy theo đặc tính phân phối của dữ liệu, hệ thống áp dụng 3 kỹ thuật phát hiện điểm ngoại lai:
1. **Phương pháp Khoảng tứ phân vị (IQR Method):**
   - Phù hợp nhất cho dữ liệu có phân phối lệch, dữ liệu bán lẻ và tài chính.
   - Xác định ranh giới an toàn:
     $$	ext{Ngưỡng dưới} = Q_1 - 1.5 	imes IQR$$
     $$	ext{Ngưỡng trên} = Q_3 + 1.5 	imes IQR$$
   - Điểm dữ liệu được gắn cờ ngoại lai nếu $X < 	ext{Ngưỡng dưới}$ hoặc $X > 	ext{Ngưỡng trên}$.
2. **Phương pháp Điểm chuẩn hóa Z-Score (Z-Score Method):**
   - Phù hợp cho dữ liệu có phân phối chuẩn đối xứng.
   - Công thức tính Z-Score cho từng quan sát:
     $$Z = rac{X - \mu}{\sigma}$$
   - Điểm dữ liệu được xác định là bất thường cực đoan khi $|Z| > 3.0$ (xác suất xuất hiện trong phân phối chuẩn nhỏ hơn 0.27%).
3. **Phương pháp Quy tắc nghiệp vụ (Domain Business Rules):**
   - Dựa trên các giới hạn vật lý và quy chế nội bộ của doanh nghiệp.
   - Ví dụ tại Highlands Coffee: Tỷ lệ chiết khấu vượt quá 50% trên một đơn hàng, thời gian pha chế một ly nước vượt quá 20 phút, hoặc số lượng ly đồ uống trên một đơn cá nhân vượt quá 20 ly.

### 3.2. Cấu trúc Giả thuyết kinh doanh chuẩn có thể kiểm chứng được

Một giả thuyết kinh doanh chuẩn mực không phải là lời phỏng đoán vu vơ mà phải tuân theo cấu trúc 4 thành phần:
$$	ext{Nếu [Nguyên nhân / Biến tác động X]}, 	ext{thì [Chỉ số kinh doanh Y sẽ thay đổi theo hướng Z]}, 	ext{được kiểm chứng bằng [Tiêu chí & Ngưỡng số liệu cụ thể]}.$$

- **Ví dụ chuẩn:** *"Nếu Highlands Coffee triển khai làn nhận hàng riêng (Priority Pickup Lane) cho các đơn đặt trước trên ứng dụng di động tại các quán văn phòng, thì thời gian chờ trung bình của khách hàng sẽ giảm tối thiểu 35% và doanh thu khung giờ 7:30 - 8:30 sáng sẽ tăng ít nhất 20%, được kiểm chứng qua số liệu nhật ký giao dịch POS trong 30 ngày thử nghiệm."*

---

## 4. Phát Hiện Ngoại Lai Doanh Thu Và Hình Thành Giả Thuyết Tại Highlands Coffee

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Ban Kiểm soát Nội bộ của Highlands Coffee rà soát tệp `highlands_store_daily_metrics.csv` ghi nhận doanh số hàng ngày của 15 quán cà phê trong 60 ngày để phát hiện những ngày có doanh thu biến động bất thường so với mức hoạt động tiêu chuẩn.

### 4.2. Quy trình phân tích và phối hợp Kỹ năng của AI Agent
AI Agent vận hành Kỹ năng `anomaly_hypothesis_generator` qua 3 bước:
1. **Bước 1 - Tính toán ngưỡng IQR:** Xác định phân vị $Q_1 = 18.5$ triệu VNĐ, $Q_3 = 26.2$ triệu VNĐ, khoảng tứ phân vị $IQR = 7.7$ triệu VNĐ. Thiết lập ngưỡng ngoại lai trên là $26.2 + 1.5 	imes 7.7 = 37.75$ triệu VNĐ.
2. **Bước 2 - Gắn cờ bản ghi bất thường:**
   - Phát hiện ngày 14/11 tại Quán HL_ST_05 có doanh thu đạt 85 triệu đồng ($Z = 4.2 > 3.0$). Agent kiểm tra ghi chú và xác nhận đây là đơn đặt hàng trọn gói phục vụ hội nghị khách hàng của một ngân hàng lân cận, chuyển sang danh sách khách hàng doanh nghiệp tiềm năng.
   - Phát hiện ngày 28/11 tại Quán HL_ST_12 có doanh thu chỉ đạt 3.2 triệu đồng (thấp hơn ngưỡng dưới 6.95 triệu đồng). Agent đối chiếu nhật ký vận hành và phát hiện quán bị ngập nước cục bộ do bão lớn.
3. **Bước 3 - Hình thành giả thuyết kinh doanh:**
   *"Các quán cà phê nằm gần cụm tòa nhà tài chính có tiềm năng khai thác mảng tiệc hội nghị B2B rất lớn; nếu Highlands Coffee xây dựng gói dịch vụ catering chuyên nghiệp cho doanh nghiệp, mảng này có thể đóng góp thêm 15% tổng doanh thu của quán."*

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Phân loại rõ ràng giữa doanh thu bất thường do cơ hội thương mại lớn với doanh thu sụt giảm do rủi ro vận hành thời tiết.
- Ban Giám đốc thành lập Bộ phận Khách hàng Doanh nghiệp B2B thí điểm, ký hợp đồng cung cấp đồ uống định kỳ cho 12 tập đoàn lớn.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không tự ý xóa bỏ các điểm ngoại lai khi chưa phân tích bản chất nghiệp vụ đằng sau; không áp dụng quy tắc Z-Score cho tập dữ liệu có phân phối lệch mạnh vì sẽ bỏ sót các điểm dị biệt quan trọng; tránh việc đưa ra các giả thuyết kinh doanh mơ hồ không thể kiểm chứng bằng số liệu.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Sử dụng kết hợp phương pháp IQR và quy tắc nghiệp vụ để phát hiện ngoại lai toàn diện; phân loại điểm dị biệt thành hai nhóm: rủi ro cần phòng ngừa và cơ hội tăng trưởng cần nhân rộng; thiết kế giả thuyết kinh doanh tuân thủ chặt chẽ cấu trúc điều kiện - chỉ số - ngưỡng kiểm chứng.</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Phương pháp phát hiện</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 35%;">Nguyên lý kỹ thuật</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 40%;">Phạm vi ứng dụng tối ưu</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">1. Phương pháp IQR</td>
        <td style="padding: 12px 16px; color: #475569;">Q1 - 1.5*IQR và Q3 + 1.5*IQR</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Dữ liệu doanh thu bán lẻ có độ lệch lớn</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">2. Phương pháp Z-Score</td>
        <td style="padding: 12px 16px; color: #475569;">Chuẩn hóa độ lệch theo độ lệch chuẩn |Z| > 3.0</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Dữ liệu định lượng đối xứng, phân phối chuẩn</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">3. Quy tắc nghiệp vụ</td>
        <td style="padding: 12px 16px; color: #475569;">Giới hạn trần chính sách và hạn mức vận hành</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Kiểm soát gian lận chiết khấu và sự cố thời gian chờ</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">4. Giả thuyết kinh doanh</td>
        <td style="padding: 12px 16px; color: #475569;">Cấu trúc Nếu [Nguyên nhân] thì [Chỉ số] kiểm chứng</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Chuyển hóa dị biệt thành sáng kiến tăng trưởng</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Barnett, V., & Lewis, T. (1994). *Outliers in Statistical Data (3rd ed.)*. John Wiley & Sons.
2. Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O'Reilly Media.
3. Anderson, D. R., Sweeney, D. J., Williams, T. A., Camm, J. D., & Cochran, J. J. (2018). *Statistics for Business & Economics (13th ed.)*. Cengage Learning.

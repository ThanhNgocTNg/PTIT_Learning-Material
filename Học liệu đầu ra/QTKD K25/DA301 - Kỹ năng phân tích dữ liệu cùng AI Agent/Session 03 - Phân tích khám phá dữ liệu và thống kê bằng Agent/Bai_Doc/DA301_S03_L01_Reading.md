# Lesson 1: Thiết kế EDA Workflow và lựa chọn phương pháp phân tích.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Quy trình 4 giai đoạn Phân tích khám phá dữ liệu (EDA Workflow)</strong> trong môi trường Agentic.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Làm chủ phương pháp lựa chọn kỹ thuật EDA phù hợp theo từng kiểu biến dữ liệu (định lượng, định danh, thứ bậc, chuỗi thời gian).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Vận dụng EDA Workflow trên Google Antigravity để khám phá hành vi tiêu dùng của khách hàng tại Highlands Coffee.</li>
  </ul>
</div>

---

## 2. Highlands Coffee và Thách Thức Khám Phá Hành Vi Tiêu Dùng Đa Phân Khúc

Tại chuỗi đồ uống Highlands Coffee với hơn 700 quán cà phê trên toàn quốc, hàng triệu lượt khách hàng ghé thăm mỗi tuần tạo ra kho dữ liệu giao dịch khổng lồ. Khách hàng đến quán vào nhiều khung giờ khác nhau với các nhu cầu đa dạng: nhân viên văn phòng mua cà phê mang đi lúc sáng sớm, các cuộc gặp đối tác công việc vào buổi chiều, hay nhóm bạn bè trò chuyện thưởng thức Freeze trà vào buổi tối.

Trước khi ứng dụng quy trình EDA bằng AI Agent, đội ngũ phân tích kinh doanh đối mặt với 3 thách thức lớn:
1. **Thiếu cái nhìn tổng quan về phân phối dữ liệu:** Chuyên viên thường chỉ nhìn vào con số trung bình doanh thu trên mỗi hóa đơn mà bỏ qua sự biến thiên lệch mạnh của các phân khúc khách hàng khác nhau.
2. **Khó khăn trong nhận diện kiểu dữ liệu phức tạp:** Các trường dữ liệu về hạng thành viên (Bronze, Silver, Gold, Diamond), khung giờ giao dịch và nhiệt độ thời tiết thường bị đối xử như nhau, dẫn đến việc áp dụng sai phương pháp thống kê.
3. **Mất nhiều thời gian để hình thành nhận định ban đầu:** Việc vẽ biểu đồ và tính toán phân vị thủ công mất hàng tuần lễ, khiến các chương trình khuyến mãi theo mùa vụ thường được tung ra dựa trên cảm tính thay vì số liệu thực chứng.

Doanh nghiệp đòi hỏi một **Quy trình EDA chuẩn hóa 4 giai đoạn** được tự động hóa bằng AI Agent, giúp nhanh chóng nhận diện kiểu biến, khám phá quy luật ẩn và hình thành các giả thuyết kinh doanh vững chắc.

---

## 3. Khung Lý Thuyết Về EDA Workflow & Lựa Chọn Phương Pháp Phân Tích

Nếu thiếu quy trình phân tích khám phá dữ liệu bài bản, chuyên viên phân tích dễ rơi vào cái bẫy thiên vị xác nhận (Confirmation Bias): chỉ tìm kiếm những con số ủng hộ định kiến ban đầu và bỏ qua những tín hiệu cảnh báo quan trọng trong dữ liệu.

Hậu quả kinh doanh là việc đầu tư ngân sách tiếp thị sai thời điểm hoặc thiết kế các combo đồ uống không phù hợp với nhu cầu thực tế của từng phân khúc khách hàng. Nắm vững EDA Workflow 4 giai đoạn giúp doanh nghiệp xây dựng nền tảng vững chắc trước khi tiến hành các bước phân tích chẩn đoán hay dự báo chuyên sâu.

### 3.1. Bốn giai đoạn của EDA Workflow trong môi trường Agentic

Quy trình khám phá dữ liệu tự chủ được cấu trúc qua 4 giai đoạn liên hoàn:

<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 1.5px solid #3B82F6; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(59,130,246,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #2563EB; font-size: 15px;">Giai đoạn 1: Khảo sát cấu trúc & Kiểu dữ liệu</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Đọc lược đồ dữ liệu, kiểm tra số dòng, số cột, tỷ lệ giá trị khuyết và phân loại chính xác từng trường thông tin thành biến định lượng hoặc biến phân loại.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #10B981; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(16,185,129,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #059669; font-size: 15px;">Giai đoạn 2: Phân tích đơn biến (Univariate Analysis)</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Khảo sát hình dạng phân phối của từng biến riêng lẻ: đo lường độ tập trung (Mean, Median), độ phân tán (Standard Deviation, IQR) và độ lệch (Skewness).</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #F59E0B; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(245,158,11,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #D97706; font-size: 15px;">Giai đoạn 3: Phân tích đa biến & Mối quan hệ</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Khảo sát mối liên hệ giữa các cặp biến: tương quan giữa giá trị hóa đơn với nhiệt độ thời tiết, hoặc so sánh mức chi tiêu giữa các hạng hội viên bằng bảng chéo.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #8B5CF6; border-radius: 16px; padding: 18px; box-shadow: 0 4px 10px rgba(139,92,246,0.06);">
    <h4 style="margin: 0 0 8px 0; color: #7C3AED; font-size: 15px;">Giai đoạn 4: Tóm tắt phát hiện & Hình thành giả thuyết</h4>
    <p style="margin: 0; font-size: 13.5px; color: #334155; line-height: 1.6;">Đóng gói các điểm dị biệt quan trọng thành giả thuyết kinh doanh có thể kiểm chứng được để chuyển giao sang bước phân tích chẩn đoán.</p>
  </div>
</div>

### 3.2. Ma trận lựa chọn kỹ thuật EDA theo kiểu biến dữ liệu

Việc lựa chọn kỹ thuật thống kê phụ thuộc trực tiếp vào bản chất kiểu dữ liệu của biến:

| Kiểu biến dữ liệu | Ví dụ thực tế tại Highlands Coffee | Thống kê đo lường trọng tâm | Kỹ thuật biểu diễn trực quan |
| :--- | :--- | :--- | :--- |
| **Biến định lượng liên tục (Continuous Numerical)** | Giá trị hóa đơn, nhiệt độ thời tiết ngoài trời | Trung bình, Trung vị, Độ lệch chuẩn, Khoảng tứ phân vị IQR | Biểu đồ phân phối Histogram, Biểu đồ hộp Boxplot |
| **Biến định lượng rời rạc (Discrete Numerical)** | Số lượng ly đồ uống trên mỗi hóa đơn, tần suất mua | Tần số xuất hiện, Trung vị, Yếu vị (Mode) | Biểu đồ cột Bar Chart, Bảng tần số phân phối |
| **Biến phân loại định danh (Nominal Categorical)** | Kênh mua hàng (Tại quán, Mang đi, Giao hàng) | Tỷ lệ phần trăm cơ cấu, Yếu vị (Mode) | Biểu đồ tròn Donut Chart, Bảng cơ cấu tỷ trọng |
| **Biến thứ bậc (Ordinal Categorical)** | Hạng hội viên (Bronze < Silver < Gold < Diamond) | Trung vị phân vị, Tỷ lệ tích lũy phân tầng | Biểu đồ thanh ngang sắp xếp theo bậc |
| **Biến chuỗi thời gian (Temporal)** | Khung giờ giao dịch trong ngày, ngày trong tuần | Xu hướng trung bình động, Tính chu kỳ mùa vụ | Biểu đồ đường Line Chart theo trục thời gian |

---

## 4. Khám Phá Dữ Liệu Khách Hàng Thành Viên Tại Highlands Coffee

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Ban Tiếp thị của Highlands Coffee muốn hiểu rõ đặc tính tiêu dùng của 50 khách hàng thành viên mẫu trong tệp `highlands_customer_revenue_sample.csv` (chứa các trường: mã khách hàng, hạng hội viên, tần suất mua hàng trong tháng, giá trị đơn trung bình, khung giờ mua phổ biến, chi tiêu khuyến mãi và nhiệt độ ngoài trời). Chuyên viên cần cấu hình EDA Agent để tìm kiếm các đặc điểm khác biệt.

### 4.2. Quy trình phân tích và phối hợp Kỹ năng của AI Agent
1. **Bước 1 - Khảo sát kiểu biến:** Agent quét 50 dòng dữ liệu, xác định 2 biến phân loại (`member_tier`), 5 biến định lượng (`visit_frequency_month`, `avg_order_value`, `peak_hour_visit`, `promo_spend_vnd`, `temp_celsius`).
2. **Bước 2 - Phân tích đơn biến:** Tính toán phân phối cho thấy biến `avg_order_value` có phân phối lệch phải với giá trị trung bình 115.000 VNĐ nhưng trung vị chỉ 95.000 VNĐ do có một nhóm nhỏ khách hàng Diamond chi tiêu cao kéo lệch số liệu.
3. **Bước 3 - Phân tích hai biến:** So sánh mức chi tiêu theo khung giờ cho thấy khách hàng đến quán lúc 7 - 9 giờ sáng có giá trị đơn hàng thấp (chủ yếu mua cà phê phin mang đi), trong khi khách đến lúc 18 - 21 giờ tối có giá trị đơn hàng cao gấp đôi (đi nhóm 3 - 4 người và gọi kèm bánh mì, Freeze trà).
4. **Bước 4 - Tạo lập giả thuyết:** `Nếu Highlands Coffee thiết kế gói combo ăn sáng kèm cà phê đóng gói sẵn trước 9 giờ sáng, thì giá trị đơn hàng trung bình buổi sáng sẽ tăng tối thiểu 25%`.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Cung cấp bức tranh phân tích toàn diện chỉ trong 30 giây, phát hiện khoảng trống khai thác doanh thu vào khung giờ buổi sáng.
- Ban Giám đốc phê duyệt ngay chương trình thử nghiệm *"Combo Bánh Mì Que & Phin Sữa Tươi"* tại 50 quán khu vực trung tâm, nâng AOV buổi sáng từ 45.000 VNĐ lên 68.000 VNĐ.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không sử dụng duy nhất giá trị trung bình (Mean) để đại diện cho tập dữ liệu có độ lệch lớn vì sẽ làm sai lệch bản chất hành vi khách hàng; không áp dụng các phép toán tương quan tuyến tính cho các biến định danh không có thứ bậc; tránh việc suy đoán kết luận khi cỡ mẫu khảo sát quá nhỏ.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn kiểm tra hình dạng phân phối dữ liệu trước khi chọn đại lượng đo lường; ưu tiên sử dụng cặp đại lượng Trung vị (Median) và Khoảng tứ phân vị (IQR) khi phân phối dữ liệu bị lệch; kết hợp phân tích đa chiều giữa biến định tính và định lượng để phát hiện góc nhìn sâu sắc.</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Giai đoạn EDA</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 35%;">Mục tiêu kỹ thuật</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 40%;">Giá trị mang lại cho Highlands Coffee</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">1. Data Profiling</td>
        <td style="padding: 12px 16px; color: #475569;">Nhận diện kiểu dữ liệu và tỷ lệ khuyết thiếu</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đảm bảo tính sẵn sàng của dữ liệu hội viên</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">2. Phân tích đơn biến</td>
        <td style="padding: 12px 16px; color: #475569;">Khảo sát độ lệch và phân phối từng trường</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Hiểu đúng mức chi tiêu thực tế thay vì con số trung bình</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">3. Phân tích đa biến</td>
        <td style="padding: 12px 16px; color: #475569;">So sánh tương quan giữa các cặp biến</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Phát hiện mối liên hệ giữa thời tiết, giờ mua và giỏ hàng</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">4. Hình thành giả thuyết</td>
        <td style="padding: 12px 16px; color: #475569;">Đóng gói các phát hiện thành giả thuyết kiểm chứng</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đề xuất combo bán hàng tăng trưởng doanh thu thiết thực</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Tukey, J. W. (1977). *Exploratory Data Analysis*. Addison-Wesley.
2. Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O'Reilly Media.
3. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten (2nd ed.)*. Analytics Press.

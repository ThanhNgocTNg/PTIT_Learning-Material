# Lesson 2: Tích hợp thống kê mô tả và phân tích mối quan hệ giữa các biến.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững bộ chỉ số thống kê mô tả chuẩn: Trung bình, Trung vị, Độ lệch chuẩn, Khoảng tứ phân vị (IQR) và Hệ số biến thiên (CV).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Làm chủ phương pháp phân tích tương quan Pearson và Spearman, phân biệt rạch ròi giữa Kết quả thống kê và Suy diễn của AI.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Vận dụng công cụ tính toán số học để phân tích mối liên hệ giữa nhiệt độ thời tiết và cơ cấu giỏ hàng tại Highlands Coffee.</li>
  </ul>
</div>

---

## 2. Highlands Coffee và Bài Toán Phân Tích Mối Liên Hệ Giữa Thời Tiết Và Doanh Số Đồ Uống

Tại các thành phố lớn như Hà Nội và TP.HCM, hoạt động kinh doanh của Highlands Coffee chịu sự tác động rõ nét của yếu tố thời tiết và mùa vụ. Những ngày nắng nóng trên 35 độ C, nhu cầu tiêu thụ các dòng Freeze đá xay và trà hoa quả tăng đột biến; ngược lại trong những đợt gió mùa đông lạnh, khách hàng có xu hướng chuyển dịch mạnh sang cà phê sữa nóng và cà phê pha phin truyền thống.

Trước đây, khi chuyên viên sử dụng AI trò chuyện thông thường để phân tích bảng số liệu, mô hình ngôn ngữ thường tự đưa ra nhận xét vội vã như *"Thời tiết nắng nóng làm cho doanh thu quán cà phê tăng gấp đôi"*. Nhận định này mang tính suy đoán cảm tính, nhầm lẫn giữa mối tương quan ngẫu nhiên và quan hệ nhân quả thực tế, đồng thời bỏ qua yếu tố vị trí quán (quán văn phòng có máy lạnh vs quán ngoài trời).

Hệ thống đòi hỏi một **Quy trình tích hợp thống kê mô tả và phân tích tương quan chặt chẽ**, nơi AI Agent kích hoạt công cụ tính toán số học độc lập để đo lường hệ số tương quan chính xác, kiểm chứng độ tin cậy và phân biệt rõ dữ kiện thống kê với nhận định suy đoán.

---

## 3. Khung Lý Thuyết Về Thống Kê Mô Tả & Phân Tích Mối Quan Hệ Giữa Các Biến

Nếu người phân tích dữ liệu không nắm chắc nguyên lý thống kê, họ rất dễ bị đánh lừa bởi các hiện tượng tương quan giả tạo (Spurious Correlation) do biến nhiễu ẩn giấu gây ra. Việc nhầm lẫn giữa tương quan thống kê và quan hệ nhân quả là nguyên nhân hàng đầu dẫn đến các quyết định chiến lược sai lầm.

Hậu quả là doanh nghiệp có thể dồn ngân sách khuyến mãi vào những yếu tố không thực sự tác động đến hành vi mua hàng, gây lãng phí chi phí mà không tạo ra tăng trưởng. Xây dựng nền tảng tư duy phản biện thống kê giúp khai thác dữ liệu chính xác và khách quan.

### 3.1. Bộ chỉ số thống kê mô tả cốt lõi và ứng dụng

Bộ chỉ số thống kê mô tả cung cấp cái nhìn toàn diện về phân phối của biến dữ liệu:
- **Đại lượng đo xu hướng trung tâm:**
  - *Trung bình cộng (Mean):* Tổng giá trị chia cho số lượng quan sát. Nhạy cảm với giá trị ngoại lai.
  - *Trung vị (Median):* Giá trị nằm chính giữa tập dữ liệu sau khi sắp xếp. Không bị ảnh hưởng bởi giá trị cực đoan.
  - *Yếu vị (Mode):* Giá trị có tần suất xuất hiện nhiều nhất trong tập mẫu.
- **Đại lượng đo độ biến thiên:**
  - *Độ lệch chuẩn (Standard Deviation - SD):* Đo lường mức độ phân tán trung bình của các điểm dữ liệu xung quanh giá trị trung bình.
  - *Khoảng tứ phân vị (Interquartile Range - IQR):* Khoảng cách giữa phân vị thứ 75 và phân vị thứ 25 ($IQR = Q_3 - Q_1$), đại diện cho độ biến thiên của 50% dữ liệu ở trung tâm.
  - *Hệ số biến thiên (Coefficient of Variation - CV):* Đo lường mức độ biến động tương đối, tính theo công thức:
    $$CV = rac{SD}{Mean} 	imes 100\%$$
    Khi $CV > 30\%$, tập dữ liệu có độ biến động cao và phân tán lớn.

### 3.2. Phân tích tương quan tuyến tính Pearson và tương quan hạng Spearman

Để đánh giá mối quan hệ giữa hai biến định lượng, hệ thống áp dụng 2 hệ số đo lường:
1. **Hệ số tương quan Pearson ($r$):** Đo lường mức độ và chiều hướng của mối quan hệ tuyến tính giữa hai biến định lượng có phân phối chuẩn.
   - Giá trị $r$ nằm trong khoảng từ $-1.0$ đến $+1.0$.
   - $r > 0$: Tương quan thuận; $r < 0$: Tương quan nghịch; $r = 0$: Không có tương quan tuyến tính.
   - Thang đánh giá mức độ tương quan: $|r| < 0.3$ (Yếu), $0.3 \le |r| < 0.7$ (Trung bình), $|r| \ge 0.7$ (Mạnh).
2. **Hệ số tương quan hạng Spearman ($
ho$):** Đo lường mối quan hệ phi tuyến hoặc áp dụng cho biến có phân phối lệch, biến thứ bậc. Hệ số tính toán dựa trên thứ hạng (Rank) của các quan sát thay vì giá trị thô, giúp chống lại tác động của điểm ngoại lai.

### 3.3. Phân biệt Kết quả thống kê và Suy diễn của AI

Doanh nghiệp thiết lập nguyên tắc kiểm chứng bắt buộc để phân biệt 2 khái niệm:
- **Kết quả thống kê (Statistical Fact):** Là con số toán học được tính toán chính xác 100% bằng công cụ trong Sandbox (ví dụ: hệ số tương quan Pearson giữa nhiệt độ và doanh thu trà Freeze là $r = 0.68$, giá trị trung vị hóa đơn là 85.000 VNĐ).
- **Suy diễn của AI (AI Inference):** Là nhận định do mô hình ngôn ngữ đề xuất dựa trên bối cảnh kinh doanh. Suy diễn này chỉ có giá trị tham khảo và bắt buộc phải gắn nhãn *"Giả định cần kiểm chứng thêm"*, không được phép xem là sự thật hiển nhiên khi chưa loại trừ các biến can thiệp (Confounding Variables).

---

## 4. Phân Tích Mối Quan Hệ Giữa Nhiệt Độ Và Nhóm Sản Phẩm Tại Highlands Coffee

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Ban Vận hành Highlands Coffee cần xác định mối liên hệ giữa nhiệt độ thời tiết trong ngày với sản lượng tiêu thụ của 2 nhóm sản phẩm chủ lực: Nhóm Đồ uống lạnh (Trà sen vàng, Freeze sô-cô-la) và Nhóm Cà phê nóng (Phin sữa nóng, Cà phê đen nóng) dựa trên tập dữ liệu 60 ngày bán hàng tại 15 quán.

### 4.2. Quy trình phân tích và phối hợp Kỹ năng của AI Agent
1. **Bước 1 - Tính toán thống kê mô tả:** Kích hoạt Kỹ năng tính toán trong Sandbox, xác định nhiệt độ dao động từ 18 độ C đến 38 độ C, giá trị trung bình 28.5 độ C, độ lệch chuẩn 5.2 độ C.
2. **Bước 2 - Đo lường hệ số tương quan:**
   - Tương quan giữa nhiệt độ và sản lượng Trà & Freeze: $r = +0.76$ (Tương quan thuận rất mạnh).
   - Tương quan giữa nhiệt độ và sản lượng Cà phê nóng: $r = -0.62$ (Tương quan nghịch mức độ trung bình khá).
3. **Bước 3 - Rà soát biến can thiệp:** Agent kiểm tra biến ngày trong tuần (Cuối tuần vs Ngày làm việc) và phát hiện: Dù nhiệt độ cao làm tăng nhu cầu đồ uống lạnh, nhưng vào ngày cuối tuần sản lượng Freeze tại các trung tâm thương mại luôn cao vượt trội bất chấp thời tiết nhờ lượng khách gia đình dẫn theo trẻ nhỏ.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Báo cáo phân tích cung cấp bảng ma trận tương quan có kiểm chứng, giúp đội ngũ quản lý kho chuẩn bị sẵn nguyên liệu đá bào, kem tươi và thạch sen trước các đợt nắng nóng dự báo.
- Tránh được việc điều chuyển dư thừa cà phê phin vào mùa hè, giúp giảm thiểu 8% chi phí hao hụt nguyên liệu cận hạn sử dụng.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không đồng nhất mối quan hệ tương quan thống kê với quan hệ nhân quả trực tiếp; không áp dụng hệ số Pearson khi dữ liệu chứa nhiều giá trị ngoại lai dị biệt; tránh việc tin tưởng mù quáng vào các lời giải thích mang tính suy diễn của mô hình ngôn ngữ khi chưa có số liệu đối soát.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bắt buộc chạy các phép tính thống kê qua công cụ tính toán số học độc lập trong Sandbox; luôn kiểm tra độ nhạy và rà soát các biến can thiệp tiềm ẩn; tách biệt rõ ràng giữa phần dữ kiện thống kê và phần khuyến nghị kinh doanh trong báo cáo.</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Chỉ số thống kê</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 35%;">Công thức toán học</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 40%;">Ý nghĩa ứng dụng tại Highlands Coffee</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">1. Trung vị (Median)</td>
        <td style="padding: 12px 16px; color: #475569;">Điểm cắt chia đôi tập dữ liệu sắp xếp</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đại diện chuẩn cho giá trị đơn hàng điển hình</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">2. Khoảng tứ phân vị IQR</td>
        <td style="padding: 12px 16px; color: #475569;">IQR = Q3 - Q1</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đo độ phân tán của 50% nhóm khách hàng trung tâm</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">3. Hệ số tương quan Pearson</td>
        <td style="padding: 12px 16px; color: #475569;">r đo độ tuyến tính giữa 2 biến chuẩn</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đo mức độ gắn kết giữa thời tiết và sản lượng bán</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">4. Hệ số tương quan Spearman</td>
        <td style="padding: 12px 16px; color: #475569;">rho đo tương quan dựa trên thứ hạng</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đo lường sự gắn kết khi dữ liệu có độ lệch lớn</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Freedman, D., Pisani, R., & Purves, R. (2007). *Statistics (4th ed.)*. W. W. Norton & Company.
2. Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O'Reilly Media.
3. Pearl, J., & Mackenzie, D. (2018). *The Book of Why: The New Science of Cause and Effect*. Basic Books.

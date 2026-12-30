# Lesson 2: Phân tích kịch bản và mô phỏng các quyết định kinh doanh.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Thiết lập khung phân tích giả định What-if và xây dựng hoàn chỉnh <strong>3 kịch bản kinh doanh chuẩn (Cơ sở, Khả quan, Thận trọng)</strong> để đánh giá độ nhạy của các quyết định quản trị.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Xác lập các giả định định lượng và kiểm định biên an toàn (Boundary & Capacity Validation) nhằm loại trừ các kịch bản vượt quá giới hạn năng lực vận hành thực tế.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Ứng dụng AI Agent để mô phỏng tác động tài chính và lập phương án phòng vệ cho các đợt biến động chuỗi cung ứng tại WinCommerce.</li>
  </ul>
</div>

---

## 2. WinCommerce và Bài Toán Mô Phỏng Kịch Bản Nhập Hàng Dịp Lễ Tết

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Vào quý 4 hàng năm, WinCommerce bước vào chiến dịch chuẩn bị hàng Tết - giai đoạn chiếm hơn 35% tổng doanh thu bán lẻ cả năm. Việc chốt số lượng đặt hàng trước 60 ngày với các nhà cung cấp bánh kẹo, đồ uống và giỏ quà tặng đặt ra thách thức cân não cho ban điều hành.
  </p>
</div>

Nếu doanh nghiệp chỉ dựa vào một con số dự báo điểm duy nhất (Point Forecast), rủi ro sai lệch là rất lớn: Nếu thị trường bùng nổ mà lượng hàng đặt quá ít, siêu thị sẽ cháy hàng vào tuần giáp Tết và nhường toàn bộ thị phần cho đối thủ; ngược lại, nếu sức mua người tiêu dùng sụt giảm mà lượng tồn kho chất đầy các kho tổng, chi phí lưu kho, lãi vay vốn lưu động và áp lực bán xả lỗ sau Tết sẽ bào mòn toàn bộ lợi nhuận của quý.

Để chủ động thích ứng với mọi diễn biến của thị trường, bộ phận Kế hoạch Kinh doanh của WinCommerce đã xây dựng mô hình **Scenario Simulation & What-if Analysis** tích hợp trên hệ thống AI Agent. Thay vì đưa ra một con số cứng nhắc, Agent mô phỏng đồng thời 3 kịch bản vận hành độc lập gắn liền với các điều kiện kinh tế vĩ mô và mức độ co giãn chi tiêu. Mỗi kịch bản đi kèm một bộ giả định cụ thể về tỷ lệ tăng trưởng doanh số, mức chiết khấu nhà cung cấp và giới hạn sức chứa của hệ thống kho lạnh. Nhờ đó, WinCommerce đã phê duyệt thành công hợp đồng khung linh hoạt (Flexible Framework Contract) cho phép điều chỉnh sản lượng giao hàng từng đợt theo tín hiệu bán hàng thực tế, tiết kiệm hơn 45 tỷ đồng chi phí lưu kho và đạt tỷ lệ giải phóng hàng tồn Tết lên tới 98,6%.

---

## 3. Khung Phân Tích Giả Định What-If Và Xây Dựng 3 Kịch Bản Kinh Doanh Chuẩn

Dự báo kinh doanh trong môi trường biến động không phải là việc cố gắng đoán trước tương lai một cách tuyệt đối, mà là chuẩn bị sẵn sàng các phương án hành động khả thi cho những trạng thái tương lai khác nhau. Kỹ thuật phân tích giả định What-if kết hợp ma trận 3 kịch bản cung cấp cho nhà quản trị tầm nhìn đa chiều về lợi nhuận kỳ vọng và rủi ro tiềm ẩn.

### 3.1. Phân tích độ nhạy What-if và Cấu trúc 3 Kịch bản Kinh doanh Chuẩn

```
+----------------------------------------------------------------------------------------------------+
|                             HỆ THỐNG 3 KỊCH BẢN KINH DOANH CHUẨN                                   |
+------------------------------------+----------------------------------+----------------------------+
| KỊCH BẢN 1: CƠ SỞ (BASELINE)       | KỊCH BẢN 2: KHẢ QUAN (OPTIMISTIC)| KỊCH BẢN 3: THẬN TRỌNG     |
| Xác suất xảy ra: 50% - 60%         | Xác suất xảy ra: 20% - 25%       | Xác suất xảy ra: 20% - 25% |
| Điều kiện: Xu hướng duy trì        | Điều kiện: Kích cầu thành công   | Điều kiện: Thị trường suy yếu|
| Mục tiêu: Kế hoạch vận hành chuẩn  | Mục tiêu: Khai thác tối đa quy mô| Mục tiêu: Bảo toàn vốn, phòng vệ|
+------------------------------------+----------------------------------+----------------------------+
```

1. **Kịch bản Cơ sở (Baseline Scenario):**
   - *Bản chất:* Phản ánh tình huống điều kiện kinh doanh, sức mua thị trường và chuỗi cung ứng diễn biến theo đúng xu hướng trung bình lịch sử, không có cú sốc vĩ mô hay biến động đột biến.
   - *Mục tiêu quản trị:* Làm căn cứ xác lập ngân sách hoạt động chuẩn, định biên nhân sự và ký kết các hợp đồng cung ứng dài hạn định kỳ.
2. **Kịch bản Khả quan (Optimistic / High-Growth Scenario):**
   - *Bản chất:* Mô phỏng trạng thái thị trường thuận lợi vượt kỳ vọng: Thu nhập khả dụng của người tiêu dùng tăng, chiến dịch khuyến mãi lan tỏa mạnh mẽ hoặc đối thủ cạnh tranh gặp sự cố nguồn hàng khiến lượng khách dồn về chuỗi cửa hàng.
   - *Mục tiêu quản trị:* Chuẩn bị trước năng lực cung ứng bổ sung, cơ chế tăng ca cho nhân viên kho và phương án tăng đơn hàng nhanh với các nhà cung cấp vệ tinh.
3. **Kịch bản Thận trọng / Bất lợi (Conservative / Downside Scenario):**
   - *Bản chất:* Mô phỏng trạng thái thị trường đối mặt với khó khăn: Lạm phát khiến người dân thắt chặt hầu bao, giá nguyên liệu đầu vào tăng hoặc nhà cung cấp chủ lực bị gián đoạn vận chuyển.
   - *Mục tiêu quản trị:* Xác định mức đáy an toàn tài chính, đặt ngưỡng cắt giảm chi phí linh hoạt, thiết lập mức tồn kho an toàn tối thiểu và phương án đàm phán kéo dài thời hạn công nợ.

### 3.2. Thiết lập giả định và kiểm định biên giới hạn vận hành (Boundary Validation)

Một kịch bản mô phỏng chỉ có giá trị khi các giả định đưa vào được lượng hóa rõ ràng và nằm trong giới hạn thực thi vật lý của doanh nghiệp:

1. **Lượng hóa giả định tham số (Parametric Assumptions):**
   - Thay vì mô tả định tính "bán tốt hơn", giả định phải được cụ thể hóa: *"Sức mua tăng 15% so với cùng kỳ, hệ số co giãn giá trị đơn hàng đạt 1,12 và thời gian hoàn vốn hàng tồn kho là 18 ngày"*.
2. **Kiểm tra giới hạn công suất thực tế (Capacity Constraint Validation):**
   - Kịch bản khả quan dự báo lượng tiêu thụ hàng tươi sống tăng 50%, nhưng diện tích tủ mát và kho lạnh tại cửa hàng chỉ cho phép lưu trữ tối đa tăng 25%. Nếu không kiểm định giới hạn công suất, việc đặt hàng theo kịch bản này sẽ dẫn đến hư hại sản phẩm do không có chỗ bảo quản.
3. **Kiểm tra giới hạn dòng tiền và công nợ (Cash Flow & Working Capital Boundary):**
   - Đánh giá xem lượng vốn lưu động cần thiết để nhập hàng trong kịch bản tăng trưởng có vượt quá hạn mức tín dụng ngân hàng đã cấp cho doanh nghiệp hay không.

| Tham Số Kịch Bản | Kịch Bản Thận Trọng (Downside) | Kịch Bản Cơ Sở (Baseline) | Kịch Bản Khả Quan (Optimistic) |
| :--- | :--- | :--- | :--- |
| **Tăng trưởng doanh số so với cùng kỳ** | -5% đến 0% | +8% đến +10% | +20% đến +25% |
| **Biên lợi nhuận gộp mục tiêu** | 18,5% (chiết khấu kích cầu) | 22,0% (chuẩn mực) | 24,5% (bán nguyên giá) |
| **Vòng quay hàng tồn kho (ngày)** | 35 ngày | 24 ngày | 16 ngày |
| **Hành động cung ứng tương ứng** | Đặt 70% hạn mức, thanh lý nhanh | Đặt 100% hợp đồng chuẩn | Đặt 100% + quyền mua thêm 30% |

---

## 4. Ứng Dụng Thực Tế Và Phối Hợp Skills Của AI Agent Tại WinCommerce

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Vào dịp cao điểm mua sắm Tết Nguyên Đán, bộ phận Thu mua ngành hàng Bánh kẹo & Quà biếu của WinCommerce phải ra quyết định về số lượng nhập hàng cho 350 cửa hàng WinMart+ khu vực miền Trung. Tổng ngân sách dự kiến là 120 tỷ đồng. Do ảnh hưởng của bão lũ cục bộ tại một số tỉnh duyên hải, sức mua của người dân có thể phân hóa mạnh giữa khu vực thành thị và nông thôn.

### 4.2. Quy trình phân tích và phối hợp Skills của AI Agent
1. **Bước 1 - Khởi tạo tham số và biến số What-if (`scenario_configurator`):** Agent thiết lập 3 biến số nhạy cảm: Tốc độ tăng trưởng thu nhập, Mức độ sẵn có của các thương hiệu nội địa và Chi phí vận chuyển liên tỉnh.
2. **Bước 2 - Mô phỏng 3 kịch bản chi tiết (`what_if_simulator`):**
   - *Kịch bản Cơ sở:* Doanh thu đạt 135 tỷ đồng, lợi nhuận gộp 29,7 tỷ đồng, lượng tồn kho dư thừa sau Tết ước tính 4,2 tỷ đồng.
   - *Kịch bản Khả quan:* Doanh thu đạt 158 tỷ đồng, lợi nhuận gộp 38,7 tỷ đồng, cháy hàng cục bộ tại 15% số cửa hàng đô thị.
   - *Kịch bản Thận trọng:* Doanh thu đạt 112 tỷ đồng, lợi nhuận gộp 20,7 tỷ đồng, tồn kho ứ đọng lên tới 18,5 tỷ đồng.
3. **Bước 3 - Kiểm định giới hạn sức chứa kho bãi (`capacity_constraint_checker`):** Agent rà soát sức chứa của Trung tâm Phân phối WinCommerce Đà Nẵng: Phát hiện nếu chạy theo kịch bản khả quan, thể tích hàng nhập sẽ vượt 12% dung tích chứa tối đa của kho bánh kẹo trong tuần cuối tháng Chạp.
4. **Bước 4 - Đề xuất phương án tối ưu (`decision_matrix_builder`):** Agent kiến nghị giải pháp: Ký hợp đồng nhập trước 80% theo Kịch bản Cơ sở, đồng thời đàm phán phụ lục với nhà cung cấp nội địa giữ hàng tại kho của nhà sản xuất và cam kết giao bổ sung trong 48 giờ nếu tín hiệu bán hàng 10 ngày trước Tết vượt mốc cơ sở.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Giám đốc Vận hành WinCommerce phê duyệt kế hoạch nhập hàng phân kỳ theo đề xuất của AI Agent.
- Kết quả thực tế dịp Tết: Sức mua tăng 14%, doanh thu đạt 142 tỷ đồng; nhờ cơ chế gọi hàng bổ sung linh hoạt, tỷ lệ cháy hàng bằng 0 và tỷ lệ tồn kho sau Tết chỉ còn 1,8% (thấp nhất trong 5 năm gần nhất).

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng mô hình phân tích kịch bản và mô phỏng What-if, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không được phép xây dựng các kịch bản mơ hồ dựa trên cảm tính định tính mà thiếu các giả định số liệu có thể đo đếm được; tránh bỏ qua các rào cản vật lý và giới hạn nguồn lực thực tế của doanh nghiệp như diện tích kho bãi và hạn mức vốn vay; không nên xem kịch bản thận trọng chỉ là một bài tập lý thuyết mà không chuẩn bị sẵn kế hoạch ứng phó cụ thể khi rủi ro xảy ra.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn gắn kèm xác suất xảy ra kỳ vọng cho từng kịch bản để tính toán giá trị kỳ vọng (Expected Monetary Value); gắn chặt các mốc chỉ báo sớm (Early Warning Triggers) để nhận diện thời điểm chuyển dịch giữa các kịch bản; thiết lập các hợp đồng khung linh hoạt với đối tác để có thể điều chỉnh quy mô cung ứng theo sát diễn biến thực tế.</p>
</div>

---

## 6. Tổng kết

<table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px;">
  <thead>
    <tr style="background: #0284C7; color: #FFFFFF; text-align: left;">
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Yếu Tố Cấu Thành Kịch Bản</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Yêu Cầu Chuẩn Hóa Phương Pháp</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Tác Động Quản Trị Tại WinCommerce</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">1. Phân tích What-if độ nhạy</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đo lường mức độ thay đổi của lợi nhuận khi các biến số đầu vào (giá bán, sức mua, chi phí) dịch chuyển.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Khoanh vùng chính xác các biến số nhạy cảm nhất cần tập trung giám sát chặt chẽ.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">2. Bộ 3 kịch bản chuẩn</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Phân tách rõ Kịch bản Cơ sở (Baseline), Khả quan (Optimistic) và Thận trọng (Conservative).</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Chủ động kế hoạch nhập hàng Tết, không bị động trước sự tăng giảm đột ngột của sức mua.</td>
    </tr>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">3. Kiểm định biên giới hạn</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đối chiếu sản lượng dự báo với trần sức chứa kho bãi và hạn mức tài chính khả dụng.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Ngăn chặn tình trạng quá tải kho trung chuyển và kiểm soát an toàn dòng vốn lưu động.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">4. Chỉ báo chuyển dịch kịch bản</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Thiết lập các ngưỡng theo dõi hàng ngày (POS triggers) để tự động chuyển kịch bản điều hành.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Rút ngắn thời gian phản ứng từ cấp chỉ đạo đến các cửa hàng trưởng xuống dưới 24 giờ.</td>
    </tr>
  </tbody>
</table>

---

## 7. Tài liệu tham khảo

1. Schoemaker, P. J. (1995). Scenario planning: a tool for strategic thinking. *Sloan Management Review*, 36(2), 25-40.
2. Wack, P. (1985). Scenarios: uncharted waters ahead. *Harvard Business Review*, 63(5), 72-89.
3. Powell, S. G., & Batt, R. J. (2019). *Modeling for Insight: A Master Class in Business Modeling with Spreadsheets*. John Wiley & Sons.
4. Render, B., Stair, R. M., Hanna, M. E., & Hale, T. S. (2018). *Quantitative Analysis for Management* (13th ed.). Pearson.

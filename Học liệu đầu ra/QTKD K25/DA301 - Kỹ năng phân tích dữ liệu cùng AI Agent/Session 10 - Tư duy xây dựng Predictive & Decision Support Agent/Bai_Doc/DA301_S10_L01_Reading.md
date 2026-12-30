# Lesson 1: Thiết kế Predictive Analytics Workflow và lựa chọn phương pháp dự báo.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Thiết lập hoàn chỉnh <strong>Quy trình 5 bước Dự báo kinh doanh bằng AI Agent (Predictive Analytics Workflow)</strong> từ xác định chân trời dự báo, tiền xử lý chuỗi thời gian đến phân rã thành phần và kiểm định mô hình.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">So sánh ưu nhược điểm và điều kiện ứng dụng của <strong>3 kỹ thuật dự báo nền tảng</strong> gồm Trung bình trượt (SMA/WMA), Làm trơn hàm mũ có mùa vụ (Exponential Smoothing / Seasonal Index) và Hồi quy tuyến tính (Linear Regression).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Ứng dụng kỹ thuật phân rã chuỗi thời gian để dự báo nhu cầu hàng tiêu dùng nhanh (FMCG) tại chuỗi siêu thị WinCommerce.</li>
  </ul>
</div>

---

## 2. WinCommerce và Bài Toán Tối Ưu Tồn Kho Bằng Dự Báo Nhu Cầu Chuỗi Thời Gian

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (thành viên Tập đoàn Masan) hiện vận hành mạng lưới bán lẻ hiện đại quy mô lớn nhất Việt Nam với hơn 3.600 siêu thị WinMart và cửa hàng WinMart+ trên khắp 63 tỉnh thành, phục vụ trên 30 triệu lượt khách hàng mỗi tháng.
  </p>
</div>

Trong ngành bán lẻ thực phẩm và hàng tiêu dùng nhanh, việc cân đối giữa rủi ro thiếu hàng (Out-of-Stock) và rủi ro tồn kho quá hạn (Overstock/Spoilage) là bài toán sống còn. Trước đây, nhiều cửa hàng trưởng tại WinMart+ đặt hàng hàng ngày dựa trên cảm tính hoặc phương pháp dự báo ngây thơ (lấy doanh số tuần trước làm chỉ tiêu tuần sau). Khi nhu cầu thị trường biến động theo thời tiết, các đợt khuyến mãi ngày hội thành viên hoặc chu kỳ lương cuối tháng, sự sai lệch số liệu diễn ra thường xuyên: Một số cửa hàng thiếu hụt rau xanh và sữa tươi vào cuối tuần làm mất doanh thu, trong khi nhóm hàng đồ hộp lại tồn kho quá 45 ngày gây đọng vốn lưu động.

Nhằm giải quyết triệt để sự mất cân đối này, WinCommerce đã triển khai hệ thống **Predictive Analytics Agent** trên nền tảng Google Antigravity. Hệ thống tự động trích xuất chuỗi thời gian bán hàng theo từng ngành hàng tại từng cụm cửa hàng, phân rã doanh số thành ba thành phần: Xu hướng tăng trưởng dài hạn, Chỉ số mùa vụ theo ngày trong tuần và Tác động của các đợt kích cầu. Nhờ quy trình dự báo chuỗi thời gian chuẩn mực, sai số dự báo nhu cầu đặt hàng tại WinCommerce giảm từ 24,5% xuống còn 8,2%, giúp tỷ lệ sẵn có của hàng hóa trên quầy kệ duy trì trên 97,5% đồng thời giảm 18% chi phí hao hụt hàng tươi sống.

---

## 3. Quy Trình Dự Báo Kinh Doanh Và Các Kỹ Thuật Dự Báo Nền Tảng

Nếu không có quy trình dự báo khoa học, các nhà quản lý thường dễ mắc bẫy ngoại suy tuyến tính giản đơn hoặc chạy theo các thuật toán phức tạp mà bỏ qua việc kiểm định dữ liệu chuỗi thời gian. Một mô hình dự báo đáng tin cậy trong môi trường doanh nghiệp phải đi qua 5 bước tuần tự và lựa chọn phương pháp phù hợp với đặc thù dữ liệu.

### 3.1. Quy trình 5 bước Dự báo kinh doanh bằng AI Agent

1. **Bước 1 - Xác định mục tiêu, khung thời gian và độ chi tiết (Scope & Granularity):**
   - Xác định rõ chỉ số mục tiêu (Doanh thu, Sản lượng tiêu thụ, Lượng khách ghé thăm).
   - Xác định chân trời dự báo (Forecast Horizon: 7 ngày tới cho đặt hàng tươi sống, 1 tháng cho kế hoạch ca kíp, 1 quý cho ngân sách).
   - Xác định cấp độ hạt (Granularity: Theo từng mã SKU, theo nhóm ngành hàng, hoặc theo khu vực địa lý).
2. **Bước 2 - Chuẩn bị chuỗi thời gian và xử lý bất thường (Time Series Preparation):**
   - Kiểm tra tính liên tục của mốc thời gian, điền khuyết các ngày thiếu dữ liệu bằng phương pháp nội suy hoặc giá trị trung bình trượt gần nhất.
   - Phát hiện và gắn nhãn các điểm ngoại lai bất thường (như ngày bão lũ cửa hàng phải đóng cửa).
3. **Bước 3 - Phân rã thành phần chuỗi thời gian (Time Series Decomposition):**
   - Bóc tách dữ liệu lịch sử thành:
     - **Xu hướng (Trend - $T_t$):** Chiều hướng tăng hoặc giảm dài hạn của chuỗi dữ liệu.
     - **Tính mùa vụ (Seasonality - $S_t$):** Quy luật lặp lại có chu kỳ cố định (chu kỳ ngày trong tuần, tuần trong tháng, mùa trong năm).
     - **Nhiễu ngẫu nhiên (Residual / Irregular - $I_t$):** Các biến động ngẫu nhiên không thể giải thích bằng xu hướng hay mùa vụ.
   - Mô hình nhân tính: $Y_t = T_t \times S_t \times I_t$ (thường dùng trong bán lẻ khi biên độ mùa vụ tăng theo quy mô doanh thu).
4. **Bước 4 - Lựa chọn và thực thi mô hình dự báo (Model Selection & Fitting):**
   - Kích hoạt kỹ thuật dự báo phù hợp (SMA/WMA, Exponential Smoothing, Seasonal Holt-Winters, hoặc Hồi quy đa biến).
5. **Bước 5 - Kiểm định sai số trên tập kiểm thử (Backtesting & Out-of-sample Validation):**
   - Tuyệt đối không đánh giá chất lượng dự báo trên chính tập dữ liệu đã dùng để huấn luyện.
   - Chia dữ liệu thành tập Huấn luyện (Train set: 80% lịch sử đầu) và tập Kiểm thử (Test set: 20% các kỳ gần nhất) để đo lường độ chính xác thực tế trước khi ứng dụng vào vận hành.

### 3.2. Ba kỹ thuật dự báo nền tảng trong kinh doanh bán lẻ

```
+----------------------------------------------------------------------------------------------------+
|                               CÁC KỸ THUẬT DỰ BÁO CHUỖI THỜI GIAN                                 |
+------------------------------------+----------------------------------+----------------------------+
| 1. TRUNG BÌNH TRƯỢT (SMA / WMA)    | 2. LÀM TRƠN HÀM MŨ CÓ MÙA VỤ     | 3. HỒI QUY TUYẾN TÍNH      |
| Phù hợp: Nhu cầu ổn định, ít dốc   | Phù hợp: Có chu kỳ tuần/tháng    | Phù hợp: Có biến tác động  |
| Công thức: Bình quân k kỳ gần nhất | Công thức: Trọng số giảm theo mũ | Công thức: Y = a + bX + e  |
+------------------------------------+----------------------------------+----------------------------+
```

1. **Phương pháp Trung bình trượt đơn giản (Simple Moving Average - SMA) và có trọng số (WMA):**
   - **SMA:** Lấy trung bình cộng của $k$ kỳ gần nhất để dự báo cho kỳ tiếp theo:
     $$F_{t+1} = \frac{1}{k} \sum_{i=0}^{k-1} Y_{t-i}$$
   - **WMA:** Gán trọng số cao hơn cho các kỳ gần nhất ($w_1 > w_2 > \dots > w_k$ với $\sum w_i = 1$):
     $$F_{t+1} = \sum_{i=0}^{k-1} w_{i+1} Y_{t-i}$$
   - *Ưu điểm:* Đơn giản, trực quan, loại bỏ tốt các dao động nhiễu ngắn hạn.
   - *Hạn chế:* Luôn có độ trễ (Lag) so với xu hướng thực tế; không tự nắm bắt được tính mùa vụ.
2. **Phương pháp Làm trơn hàm mũ và Phân tích chỉ số mùa vụ (Seasonal Indexing):**
   - Tính toán chỉ số mùa vụ cho từng ngày trong tuần ($SI_d = \frac{\text{Doanh số trung bình ngày } d}{\text{Doanh số trung bình các ngày}}$).
   - Dự báo bằng cách kết hợp mức nền tảng làm trơn hàm mũ nhân với chỉ số mùa vụ tương ứng.
   - *Ưu điểm:* Nắm bắt cực kỳ chính xác đặc thù sức mua tăng vọt vào thứ Bảy và Chủ Nhật của ngành siêu thị.
3. **Phương pháp Hồi quy tuyến tính đa biến (Multivariate Linear Regression):**
   - Mô hình hóa mối quan hệ giữa biến phụ thuộc (Sản lượng bán $Y$) và các biến giải thích ($X_1$: Tỷ lệ giảm giá %, $X_2$: Số ngày lễ Tết, $X_3$: Nhiệt độ trung bình):
     $$Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \epsilon$$
   - *Ưu điểm:* Lượng hóa được tác động của các quyết định kinh doanh chủ động (như khuyến mãi, đổi giá) lên nhu cầu khách hàng.

| Tiêu Chí Đánh Giá | Trung Bình Trượt (SMA/WMA) | Làm Trơn Hàm Mũ & Mùa Vụ | Hồi Quy Tuyến Tính |
| :--- | :--- | :--- | :--- |
| **Yêu cầu dữ liệu lịch sử** | Ngắn (chỉ cần 1 - 3 tháng) | Trung bình (cần ít nhất 2 chu kỳ mùa) | Dài (cần đủ dữ liệu về các biến giải thích) |
| **Độ phức tạp tính toán** | Rất thấp, tính toán tức thời | Trung bình, tối ưu tham số $\alpha, \beta, \gamma$ | Khá, cần kiểm định đa cộng tuyến |
| **Khả năng giải thích xu hướng** | Chậm, có độ trễ đáng kể | Nhanh, linh hoạt thích ứng | Rất tốt, tách bạch từng nhân tố |
| **Trường hợp áp dụng tại WinMart** | Mặt hàng tiêu dùng ổn định (muối, đường) | Thực phẩm tươi sống, đồ uống cuối tuần | Đánh giá hiệu quả chương trình kích cầu |

---

## 4. Ứng Dụng Thực Tế Và Phối Hợp Skills Của AI Agent Tại WinCommerce

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tại cụm siêu thị WinMart khu vực Cầu Giấy (Hà Nội), quản lý ngành hàng Đồ uống & Giải khát cần lập kế hoạch dự báo nhu cầu tiêu thụ sữa chua và nước ngọt trong 7 ngày tới (từ thứ Hai đến Chủ Nhật). Dữ liệu lịch sử 60 ngày ghi nhận rõ nét chu kỳ: Doanh số hai ngày cuối tuần luôn cao gấp 1,8 lần ngày thường trong tuần, và có một chương trình khuyến mãi giảm giá 10% được lên lịch vào thứ Bảy.

### 4.2. Quy trình phân tích và phối hợp Skills của AI Agent
1. **Bước 1 - Phân rã chuỗi thời gian (`time_series_decomposer`):** Agent tách dữ liệu 60 ngày thành mức nền xu hướng (bình quân 12.000 chai/ngày) và tính toán bộ chỉ số mùa vụ 7 ngày ($SI_{\text{T2}} = 0.82$, $SI_{\text{T3}} = 0.85$, ..., $SI_{\text{T7}} = 1.45$, $SI_{\text{CN}} = 1.55$).
2. **Bước 2 - Lượng hóa tác động khuyến mãi (`regression_forecaster`):** Dựa trên 4 đợt khuyến mãi tương tự trong quá khứ, Agent chạy hồi quy xác định hệ số co giãn nhu cầu: Mức giảm giá 10% tạo ra mức tăng trưởng sản lượng thêm 22%.
3. **Bước 3 - Tổng hợp dự báo 7 ngày (`forecast_synthesizer`):** Agent kết hợp xu hướng nền, chỉ số mùa vụ và tác động khuyến mãi để tính ra bảng nhu cầu chi tiết cho từng ngày trong tuần kế tiếp.
4. **Bước 4 - Kiểm định Backtesting (`backtest_validator`):** Agent chạy thử nghiệm mô hình trên 14 ngày gần nhất, kết quả đạt sai số phần trăm MAPE = 6,8% (vượt trội hoàn toàn so với mức 21,4% của phương pháp Naive).

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Cửa hàng trưởng chủ động phát hành lệnh điều phối hàng từ Trung tâm Phân phối (DC) về cửa hàng ngay từ chiều thứ Năm: Tăng 40% lượng dự trữ cho thứ Bảy và Chủ Nhật.
- Kết thúc tuần kinh doanh, tỷ lệ đáp ứng hàng hóa đạt 99,2%, không xảy ra tình trạng trống kệ trong giờ cao điểm, và không phát sinh lượng hàng cận hạn phải thanh lý lỗ.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi xây dựng mô hình dự báo chuỗi thời gian, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không được phép đánh giá độ chính xác của mô hình trên cùng tập dữ liệu dùng để ước lượng tham số (In-sample evaluation trap) vì sẽ gây ra hiện tượng quá khớp (Overfitting); tránh áp dụng máy móc phương pháp trung bình trượt đơn giản cho các chuỗi dữ liệu có tính mùa vụ mạnh mẽ; tuyệt đối không bỏ qua các sự kiện bất thường đã biết trong quá khứ khi huấn luyện mô hình.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn thực hiện kiểm định ngoài mẫu (Out-of-sample Backtesting) để đo lường năng lực dự báo trong thực tế; phân rã rõ ràng các thành phần xu hướng và mùa vụ trước khi khớp mô hình; kết hợp nhận định chuyên gia nghiệp vụ của ngành hàng với các chỉ số thống kê toán học để điều chỉnh dự báo kịp thời.</p>
</div>

---

## 6. Tổng kết

<table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px;">
  <thead>
    <tr style="background: #0284C7; color: #FFFFFF; text-align: left;">
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Thành Phần Quy Trình</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Nội Dung Kỹ Thuật Trọng Tâm</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Giá Trị Vận Hành Tại WinCommerce</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">1. Phân rã chuỗi thời gian</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Tách biệt Xu hướng dài hạn (Trend), Tính mùa vụ (Seasonality) và Thành phần nhiễu (Residual).</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Nhận diện chính xác đỉnh nhu cầu mua sắm cuối tuần và các dịp lễ lớn.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">2. Lựa chọn kỹ thuật dự báo</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Áp dụng linh hoạt SMA cho hàng chậm luân chuyển, Seasonal Index cho hàng tươi sống, Hồi quy cho kích cầu.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Tối ưu hóa thời gian tính toán và nâng cao độ chính xác dự báo theo từng nhóm ngành hàng.</td>
    </tr>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">3. Kiểm định Backtesting</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đo lường sai số dự báo trên tập kiểm thử ngoài mẫu độc lập trước khi áp dụng vào thực tế.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Ngăn ngừa hiện tượng quá khớp và bảo đảm độ tin cậy của kế hoạch cung ứng.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">4. Tự động hóa bằng AI Agent</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Tự động nạp dữ liệu POS hàng ngày, tính toán chỉ số mùa vụ và phát sinh đề xuất đặt hàng tự động.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Giảm 80% thời gian tác nghiệp thủ công của cửa hàng trưởng, tăng độ chuẩn xác đơn hàng.</td>
    </tr>
  </tbody>
</table>

---

## 7. Tài liệu tham khảo

1. Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts: Melbourne, Australia.
2. Box, G. E., Jenkins, G. M., Reinsel, G. C., & Ljung, G. M. (2015). *Time Series Analysis: Forecasting and Control* (5th ed.). John Wiley & Sons.
3. Silver, E. A., Pyke, D. F., & Thomas, D. J. (2016). *Inventory and Production Management in Supply Chains* (4th ed.). CRC Press.
4. Chopra, S. (2018). *Supply Chain Management: Strategy, Planning, and Operation* (7th ed.). Pearson Education.

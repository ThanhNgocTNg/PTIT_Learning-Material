# Lesson 3: Thiết kế Decision Support Skills và đánh giá chất lượng dự báo.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững công thức, ý nghĩa kinh tế và điều kiện áp dụng của <strong>bộ 3 chỉ số đo lường sai số dự báo chuẩn</strong> gồm MAE, RMSE và MAPE kết hợp Quy tắc đối chiếu chuẩn cơ sở (Naive Baseline Comparison).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Xây dựng <strong>Ma trận Hỗ trợ Ra quyết định (Decision Trade-off Matrix)</strong> chuyển hóa kết quả dự báo thành các phương án hành động có lượng hóa chi phí rủi ro thiếu hàng và dư hàng.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Đánh giá chất lượng vận hành của hệ thống Predictive Agent và tối ưu hóa chính sách đặt hàng tự động tại chuỗi siêu thị WinCommerce.</li>
  </ul>
</div>

---

## 2. WinCommerce và Bài Toán Lượng Hóa Đánh Đổi Giữa Chi Phí Hủy Hàng Và Đứt Gãy Tồn Kho

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Tại WinCommerce, nhóm hàng thực phẩm chế biến sẵn (Ready-to-Eat) và rau củ thịt cá tươi sống (Fresh Food) mang lại tỷ suất lợi nhuận cao nhưng có thời hạn sử dụng (Shelf-life) cực ngắn, thường chỉ từ 24 đến 48 giờ.
  </p>
</div>

Mỗi quyết định đặt hàng hàng ngày của ngành hàng này là một sự đánh đổi kinh tế gay gắt giữa hai loại chi phí đối nghịch:
- **Chi phí thiếu hàng (Underage Cost - $C_u$):** Khi nhu cầu thực tế cao hơn lượng đặt, cửa hàng mất đi phần lợi nhuận biên trên mỗi sản phẩm bán được và làm giảm mức độ hài lòng của khách hàng trung thành.
- **Chi phí thừa hàng (Overage Cost - $C_o$):** Khi nhu cầu thực tế thấp hơn lượng đặt, sản phẩm hết hạn bắt buộc phải giảm giá xả hàng hoặc tiêu hủy hoàn toàn, gây tổn thất trực tiếp vào vốn hàng hóa.

Trước đây, khi đội ngũ phân tích báo cáo rằng mô hình dự báo đạt "độ chính xác 90%", ban lãnh đạo vẫn rất phân vân vì không rõ 10% sai số còn lại rơi vào việc thừa hàng hay thiếu hàng. Nhằm chuẩn hóa quy trình ra quyết định, WinCommerce đã tích hợp công cụ **Decision Support Skills** trên Google Antigravity. Công cụ không chỉ theo dõi bộ ba chỉ số sai số MAE, RMSE, MAPE mà còn tự động tính toán **Tỷ lệ phục vụ tối ưu (Critical Fractile / Service Level Target)** theo lý thuyết Newsvendor kinh điển:
$$\text{Service Level}^* = \frac{C_u}{C_u + C_o}$$
Dựa trên tỷ lệ này, hệ thống AI Agent đề xuất mức đặt hàng tối ưu về mặt kinh tế, giúp WinCommerce giảm 32% chi phí tiêu hủy hàng tươi sống đồng thời nâng tỷ lệ sẵn có của nhóm thực phẩm tươi lên 98,2%.

---

## 3. Bộ Chỉ Số Đánh Giá Sai Số Dự Báo Chuẩn Và Ma Trận Hỗ Trợ Ra Quyết Định

Để đánh giá một mô hình dự báo có thực sự mang lại giá trị cho doanh nghiệp hay không, nhà phân tích cần phối hợp nhiều thước đo sai số khác nhau và chuyển hóa kết quả thống kê thành bảng phân tích đánh đổi tài chính.

### 3.1. Bộ ba chỉ số đo lường sai số dự báo chuẩn (Forecast Accuracy Metrics)

Gọi $A_t$ là giá trị thực tế (Actual) tại thời điểm $t$, $F_t$ là giá trị dự báo (Forecast), và $n$ là tổng số kỳ quan sát trong tập kiểm định:

1. **Sai số tuyệt đối trung bình (Mean Absolute Error - MAE):**
   $$\text{MAE} = \frac{1}{n} \sum_{t=1}^{n} |A_t - F_t|$$
   - *Ý nghĩa:* Đo lường quy mô sai lệch trung bình giữa số liệu dự báo và thực tế. MAE có cùng đơn vị đo với dữ liệu gốc (ví dụ: kg thịt bò hoặc hộp sữa), giúp nhân viên vận hành dễ dàng hình dung mức độ chênh lệch bình quân mỗi ngày.
2. **Căn bậc hai sai số bình phương trung bình (Root Mean Squared Error - RMSE):**
   $$\text{RMSE} = \sqrt{\frac{1}{n} \sum_{t=1}^{n} (A_t - F_t)^2}$$
   - *Ý nghĩa:* Do lấy bình phương các độ lệch trước khi tính trung bình, RMSE phạt rất nặng các kỳ có sai số đột biến lớn. Nếu RMSE cao vượt trội so với MAE, điều đó cho thấy mô hình thường xuyên có những lần dự báo lệch rất xa so với thực tế.
3. **Sai số phần trăm tuyệt đối trung bình (Mean Absolute Percentage Error - MAPE):**
   $$\text{MAPE} = \frac{100\%}{n} \sum_{t=1}^{n} \left| \frac{A_t - F_t}{A_t} \right|$$
   - *Ý nghĩa:* Biểu diễn sai số dưới dạng tỷ lệ phần trăm tương đối, cho phép so sánh chất lượng dự báo giữa các ngành hàng có quy mô doanh số hoàn toàn khác nhau (ví dụ: so sánh ngành hàng đồ uống doanh thu hàng tỷ đồng với ngành hàng gia vị doanh thu vài chục triệu đồng).
   - *Lưu ý kỹ thuật:* Không áp dụng công thức MAPE khi có các kỳ $A_t = 0$ (vì phép chia cho 0 không xác định).

### 3.2. Quy tắc Đối chiếu chuẩn cơ sở (Naive Baseline Comparison)

Trong quản trị dữ liệu thực chiến, một mô hình dự báo bằng AI Agent chỉ được xem là đạt tiêu chuẩn chấp thuận khi vượt qua bài kiểm tra **Naive Baseline Comparison**:
- **Mô hình Naive chuẩn:** Dự báo kỳ tiếp theo bằng đúng giá trị thực tế của kỳ liền trước ($F_{t+1} = A_t$) hoặc cùng kỳ tuần trước ($F_{t+1} = A_{t-7}$ đối với dữ liệu có tính chu kỳ tuần).
- **Quy tắc nghiệm thu:** Chỉ số $\text{MAPE}_{\text{Model}}$ hoặc $\text{MAE}_{\text{Model}}$ bắt buộc phải thấp hơn tối thiểu 15% - 20% so với $\text{MAPE}_{\text{Naive}}$. Nếu một thuật toán phức tạp không đánh bại được mô hình ngây thơ thì việc triển khai thuật toán đó chỉ làm lãng phí tài nguyên tính toán.

### 3.3. Ma trận Hỗ trợ Ra quyết định (Decision Trade-off Matrix)

Chuyển hóa sai số thống kê thành quyết định kinh doanh thông qua ma trận đánh đổi đa mục tiêu:

| Phương Án Đặt Hàng | Mức Tồn Kho Dự Kiến | Chi Phí Thừa Hàng ($C_o$) | Chi Phí Thiếu Hàng ($C_u$) | Tổng Chi Phí Rủi Ro Kỳ Vọng | Khuyến Nghị Quản Trị |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phương án 1: Đặt bằng Mức Thấp (Min)** | 8.500 đơn vị | Rất thấp (hầu như không hủy hàng) | Rất cao (cháy hàng 35% số ngày) | 48,5 triệu đồng | Bác bỏ (mất uy tín và doanh thu) |
| **Phương án 2: Đặt bằng Mức Trung Bình (Mean)** | 11.200 đơn vị | Trung bình (hủy hàng 4% - 5%) | Trung bình (cháy hàng 8% số ngày) | 24,2 triệu đồng | Xem xét (cho hàng đồ khô) |
| **Phương án 3: Đặt theo Tỷ lệ Phục vụ Tối ưu (Critical Fractile)** | 12.600 đơn vị | Chấp nhận hủy 7% giá trị | Rất thấp (đáp ứng 98% nhu cầu) | 16,8 triệu đồng | **Lựa chọn tối ưu (Khuyến nghị áp dụng)** |
| **Phương án 4: Đặt bằng Mức Cao (Max)** | 15.000 đơn vị | Rất cao (hủy hàng vượt 20%) | Bằng 0 (không bao giờ thiếu hàng) | 52,0 triệu đồng | Bác bỏ (bào mòn lợi nhuận ròng) |

---

## 4. Ứng Dụng Thực Tế Và Phối Hợp Skills Của AI Agent Tại WinCommerce

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tại kho tổng WinMart miền Bắc, chuyên viên quản trị chuỗi cung ứng cần đánh giá hiệu quả của mô hình dự báo nhu cầu thịt lợn mát MEATDeli cho 180 siêu thị trong quý vừa qua. Dữ liệu lịch sử 90 ngày cho thấy chi phí thiệt hại khi thiếu 1 kg thịt là 35.000 đồng (lợi nhuận gộp mất đi), trong khi chi phí thiệt hại khi thừa 1 kg thịt phải xả lỗ vào cuối ngày là 20.000 đồng.

### 4.2. Quy trình phân tích và phối hợp Skills của AI Agent
1. **Bước 1 - Tính toán các chỉ số sai số chuẩn (`accuracy_evaluator`):** Agent nạp chuỗi số liệu thực tế và dự báo của 90 ngày, xuất ra: $\text{MAE} = 145 \text{ kg/ngày}$, $\text{RMSE} = 182 \text{ kg/ngày}$, $\text{MAPE} = 7,4\%$.
2. **Bước 2 - Đối chiếu chuẩn cơ sở (`baseline_comparator`):** Agent tính toán sai số của mô hình Naive (lấy số cùng ngày tuần trước): $\text{MAPE}_{\text{Naive}} = 16,8\%$. Như vậy, mô hình AI Agent đã cải thiện độ chính xác 56% so với phương pháp thủ công cũ, vượt chuẩn nghiệm thu xuất sắc.
3. **Bước 3 - Xác định ngưỡng phục vụ tối ưu (`tradeoff_optimizer`):**
   Agent tính tỷ lệ phục vụ mục tiêu theo công thức Newsvendor:
   $$\text{Service Level}^* = \frac{35.000}{35.000 + 20.000} = \frac{35}{55} \approx 63,6\%$$
   Điều này chỉ ra rằng: Do chi phí thiếu hàng cao hơn chi phí hủy hàng thừa, chính sách đặt hàng nên nghiêng nhẹ về việc chấp nhận dư thừa an toàn ở mức phân vị 63,6% của hàm phân phối nhu cầu để bảo toàn tối đa doanh số.
4. **Bước 4 - Xuất bản khuyến nghị ra quyết định (`decision_advisor`):** Agent tự động cập nhật tham số đặt hàng an toàn vào hệ thống ERP của WinCommerce, điều chỉnh mức tồn kho định mức cho từng cửa hàng.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Ban Giám đốc Khối Cung ứng đồng thuận giữ nguyên mô hình dự báo của AI Agent làm chuẩn vận hành tự động.
- Thiệt hại do xả hàng giảm từ 310 triệu đồng xuống còn 142 triệu đồng/tháng, trong khi tỷ lệ hết hàng vào khung giờ chiều (17:00 - 19:30) giảm từ 12% xuống dưới 1,5%.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Khi thiết kế Decision Support Skills và đánh giá sai số dự báo, cần đặc biệt lưu ý nguy cơ:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Không được phép chỉ dựa vào một chỉ số sai số duy nhất (như chỉ nhìn MAE mà bỏ qua RMSE hoặc MAPE) vì có thể che giấu các sai số cực đoan nguy hiểm; tránh áp dụng mô hình dự báo vào sản xuất thực tế khi chưa vượt qua phép thử so sánh với mô hình ngây thơ (Naive Baseline); không thể đưa ra đề xuất đặt hàng thuần túy dựa trên sai số thống kê mà bỏ qua mối tương quan chi phí giữa rủi ro thiếu hàng và dư hàng.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 22px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Để tối ưu hóa hiệu quả thực thi, doanh nghiệp nên:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bắt buộc kết hợp đồng thời MAE, RMSE và MAPE để có góc nhìn toàn diện về cả quy mô lệch trung bình, mức độ phạt sai số lớn và sai số tương đối; áp dụng lý thuyết Newsvendor để tìm điểm cân bằng chi phí tối ưu kinh tế cho từng nhóm hàng có hạn sử dụng ngắn; luôn kèm theo mức độ tin cậy và giải thích nguyên nhân đằng sau mỗi khuyến nghị của hệ thống hỗ trợ ra quyết định.</p>
</div>

---

## 6. Tổng kết

<table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px;">
  <thead>
    <tr style="background: #0284C7; color: #FFFFFF; text-align: left;">
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Chỉ Số / Công Cụ</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Đặc Trưng Kỹ Thuật Chính</th>
      <th style="padding: 12px 16px; border: 1px solid #CBD5E1;">Ý Nghĩa Thực Tiễn Tại WinCommerce</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">1. MAE (Mean Absolute Error)</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Đo lường sai lệch tuyệt đối trung bình, cùng đơn vị tính với sản lượng sản phẩm.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Biết chính xác mỗi ngày cửa hàng dự báo lệch bao nhiêu kg thịt hoặc hộp sữa.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">2. RMSE (Root Mean Squared Error)</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Bình phương sai số để phạt nặng các trường hợp dự báo sai lệch đột biến.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Cảnh báo các đợt đứt gãy chuỗi cung ứng nghiêm trọng do dự báo lệch đỉnh.</td>
    </tr>
    <tr style="background: #FFFFFF;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">3. MAPE & Đối chiếu Naive</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Sai số phần trăm chuẩn hóa; bắt buộc vượt qua ngưỡng sai số của mô hình ngây thơ.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">So sánh độ chính xác giữa các ngành hàng và nghiệm thu giá trị thực của AI Agent.</td>
    </tr>
    <tr style="background: #F8FAFC;">
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; font-weight: 700; color: #0F172A;">4. Ma trận Quyết định (Decision Matrix)</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Cân đối chi phí thiếu hàng ($C_u$) và chi phí thừa hàng ($C_o$) theo công thức Newsvendor.</td>
      <td style="padding: 12px 16px; border: 1px solid #CBD5E1; color: #334155;">Tối ưu hóa lợi nhuận ròng, giảm tỷ lệ hàng cận hạn phải thanh lý xả lỗ.</td>
    </tr>
  </tbody>
</table>

---

## 7. Tài liệu tham khảo

1. Armstrong, J. S. (2001). *Principles of Forecasting: A Handbook for Researchers and Practitioners*. Springer Science & Business Media.
2. Cachon, G., & Terwiesch, C. (2018). *Matching Supply with Demand: An Introduction to Operations Management* (4th ed.). McGraw-Hill Education.
3. Hyndman, R. J., & Koehler, A. B. (2006). Another look at measures of forecast accuracy. *International Journal of Forecasting*, 22(4), 679-688.
4. Nahmias, S., & Olsen, T. L. (2015). *Production and Operations Analysis* (7th ed.). Waveland Press.

# Lesson 3: Thiết kế Analytics Workflow và chiến lược phối hợp Skills.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Quy trình phân tích dữ liệu đầu cuối 6 chặng (End-to-End Analytics Workflow)</strong> trong môi trường Agentic.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ chiến lược phân chia và phối hợp các Kỹ năng phân tích chuyên biệt (Analytics Skills).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Thiết lập thành thạo các điểm chốt kiểm tra chất lượng (Validation Checkpoints) và quy chuẩn bàn giao dữ liệu tại Thế Giới Di Động.</li>
  </ul>
</div>

---

## 2. Thế Giới Di Động và Sự Cần Thiết Của Quy Trình Phân Tích Dữ Liệu Khép Kín

Tại Thế Giới Di Động, các bài toán phân tích kinh doanh không bao giờ diễn ra đơn lẻ. Khi phân tích biến động tồn kho điện thoại thông minh, hệ thống phải thực hiện liên hoàn từ việc đọc dữ liệu kho, làm sạch mã sản phẩm bị ghi sai, tính toán tốc độ bán hàng (Sell-through Rate), đối chiếu mức tồn kho an toàn và tạo lập báo cáo điều chuyển.

Nếu các bước này được thực hiện rời rạc bởi các công cụ không kết nối hoặc phụ thuộc vào việc chuyển giao thủ công giữa các nhân viên, độ trễ và tỷ lệ lỗi sẽ tích lũy qua từng khâu. Chỉ cần một sai sót trong khâu làm sạch mã SKU, toàn bộ báo cáo phân tích tồn kho phía sau sẽ bị sai lệch hoàn toàn.

Doanh nghiệp đòi hỏi một **Quy trình phân tích dữ liệu đầu cuối (End-to-End Workflow)** được tự động hóa bằng AI Agent, nơi các kỹ năng chuyên biệt phối hợp nhịp nhàng thông qua các điểm chốt kiểm tra dữ liệu nghiêm ngặt.

---

## 3. Khung Lý Thuyết Về Thiết Kế Analytics Workflow & Phối Hợp Kỹ Năng

Nếu thiếu một quy trình phân tích đầu cuối chuẩn mực, hệ thống AI Agent dễ rơi vào tình trạng đứt gãy luồng xử lý: Agent bước sau sử dụng dữ liệu chưa được làm sạch của bước trước, hoặc áp dụng công thức tính toán khi các điều kiện biên chưa được thỏa mãn.

Hậu quả là các phân tích chẩn đoán bị sai lệch căn bản, dẫn đến việc phân bổ hàng tồn kho sai vị trí hoặc đề xuất các chương trình khuyến mãi gây lãng phí ngân sách. Việc chuẩn hóa quy trình 6 chặng và thiết lập các điểm chốt kiểm tra là điều kiện tiên quyết để xây dựng hệ thống phân tích dữ liệu tin cậy.

### 3.1. Quy trình phân tích dữ liệu đầu cuối sáu chặng chuẩn mực

Trong môi trường Agentic Analytics, một quy trình phân tích dữ liệu hoàn chỉnh vận hành qua 6 chặng nối tiếp:

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin: 20px 0;">
  <div style="background: #ffffff; border: 1.5px solid #0284C7; border-top: 4px solid #0284C7; border-radius: 12px; padding: 16px;">
    <h4 style="margin: 0 0 6px 0; color: #0284C7; font-size: 14px;">Chặng 1: Thu nhận dữ liệu</h4>
    <p style="margin: 0; font-size: 12.5px; color: #475569; line-height: 1.5;">Kết nối an toàn tới tệp dữ liệu hoặc cơ sở dữ liệu, đọc cấu trúc lược đồ và kiểm tra tính sẵn sàng.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #10B981; border-top: 4px solid #10B981; border-radius: 12px; padding: 16px;">
    <h4 style="margin: 0 0 6px 0; color: #059669; font-size: 14px;">Chặng 2: Hồ sơ hóa & Làm sạch</h4>
    <p style="margin: 0; font-size: 12.5px; color: #475569; line-height: 1.5;">Khảo sát chất lượng dữ liệu, xử lý giá trị khuyết, khử trùng lặp và cách ly các dòng bất thường.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #F59E0B; border-top: 4px solid #F59E0B; border-radius: 12px; padding: 16px;">
    <h4 style="margin: 0 0 6px 0; color: #D97706; font-size: 14px;">Chặng 3: Khám phá dữ liệu (EDA)</h4>
    <p style="margin: 0; font-size: 12.5px; color: #475569; line-height: 1.5;">Thống kê mô tả phân phối, đo lường độ lệch, kiểm tra tương quan và hình thành các giả thuyết.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #8B5CF6; border-top: 4px solid #8B5CF6; border-radius: 12px; padding: 16px;">
    <h4 style="margin: 0 0 6px 0; color: #7C3AED; font-size: 14px;">Chặng 4: Tính KPI & Chẩn đoán</h4>
    <p style="margin: 0; font-size: 12.5px; color: #475569; line-height: 1.5;">Tính toán chỉ số mục tiêu, khoan sâu đa chiều và phân rã các yếu tố đóng góp vào biến động.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #EC4899; border-top: 4px solid #EC4899; border-radius: 12px; padding: 16px;">
    <h4 style="margin: 0 0 6px 0; color: #DB2777; font-size: 14px;">Chặng 5: Tổng hợp Nhận định</h4>
    <p style="margin: 0; font-size: 12.5px; color: #475569; line-height: 1.5;">Kiểm chứng giả thuyết bằng bằng chứng số liệu và xây dựng nhận định hành động theo khung chuẩn.</p>
  </div>
  <div style="background: #ffffff; border: 1.5px solid #6366F1; border-top: 4px solid #6366F1; border-radius: 12px; padding: 16px;">
    <h4 style="margin: 0 0 6px 0; color: #4F46E5; font-size: 14px;">Chặng 6: Xuất bản Báo cáo</h4>
    <p style="margin: 0; font-size: 12.5px; color: #475569; line-height: 1.5;">Đối soát tổng số liệu, định dạng bảng biểu trực quan và xuất bản tệp Markdown hoàn chỉnh.</p>
  </div>
</div>

### 3.2. Chiến lược phân tách vai trò độc lập giữa các Analytics Skills

Để đảm bảo tính mô-đun và khả năng tái sử dụng, hệ thống phân chia thành các kỹ năng chuyên biệt:
- **`data_profiling`:** Chuyên trách đánh giá 6 chiều chất lượng dữ liệu, phát hiện tỷ lệ khuyết và đếm số bản ghi duy nhất.
- **`data_cleaning`:** Chuyên trách chuẩn hóa định dạng ngày tháng, số tiền và loại bỏ bản ghi trùng mã giao dịch.
- **`kpi_calculation`:** Chuyên trách thực thi các công thức tài chính và bán lẻ trong môi trường tính toán số học cô lập.
- **`diagnostic_analysis`:** Chuyên trách phân tích chênh lệch so với kỳ trước và phân rã yếu tố Giá - Lượng - Cơ cấu.
- **`report_generation`:** Chuyên trách định dạng bảng biểu và xuất bản văn bản báo cáo theo mẫu chuẩn.

### 3.3. Thiết kế Điểm chốt kiểm tra (Validation Checkpoints) giữa các chặng

Mỗi khi dữ liệu được bàn giao giữa hai kỹ năng, hệ thống kích hoạt một điểm chốt kiểm tra:
1. **Chốt kiểm tra dữ liệu đầu vào (Input Schema Check):** Xác nhận tập dữ liệu có đủ các cột bắt buộc và đúng kiểu dữ liệu quy định.
2. **Chốt kiểm tra tính hợp lý (Sanity Check):** Đảm bảo các chỉ số tài chính nằm trong miền giá trị hợp lý (ví dụ: biên lợi nhuận không được vượt quá 100%, tỷ lệ hoàn thành không được âm).
3. **Chốt đối soát tổng kiểm tra (Control Total Check):** Đảm bảo tổng giá trị của các bảng con sau khi phân tách phải bằng đúng tổng giá trị của bảng mẹ ban đầu.

---

## 4. Thiết Kế Quy Trình Phân Tích Tồn Kho Chuỗi Cửa Hàng Thế Giới Di Động

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tại Thế Giới Di Động, giám đốc chuỗi cung ứng cần rà soát lượng hàng tồn kho của 20 dòng điện thoại cao cấp tại các chi nhánh miền Nam nhằm phát hiện các điểm bán có nguy cơ đứt hàng hoặc tồn kho quá mức an toàn (vượt 45 ngày bán hàng).

### 4.2. Quy trình phân tích và phối hợp Kỹ năng của AI Agent
AI Agent thiết lập chuỗi phối hợp 4 kỹ năng:
1. **Khởi động `data_profiling` & `data_cleaning`:** Đọc dữ liệu tồn kho và doanh số 30 ngày qua, lọc bỏ các dòng ghi sai mã cửa hàng và chuẩn hóa số lượng tồn thực tế.
2. **Kích hoạt Chốt kiểm tra 1:** Xác nhận tổng số lượng máy tồn kho trên toàn hệ thống khớp với số liệu kế toán kho trung tâm.
3. **Gọi `kpi_calculation`:** Tính tốc độ bán trung bình ngày (Daily Sales Velocity) và số ngày tồn kho khả dụng (Days of Inventory - DOI) cho từng cửa hàng:
   $$	ext{DOI} = rac{	ext{Current Inventory}}{	ext{Average Daily Sales}}$$
4. **Gọi `diagnostic_analysis` & `report_generation`:** Phân loại các cửa hàng thành 3 nhóm (Nguy cơ đứt hàng khi $	ext{DOI} < 7$, Tồn kho tối ưu khi $7 \le 	ext{DOI} \le 30$, và Tồn đọng quá mức khi $	ext{DOI} > 45$) và xuất bản Báo cáo điều chuyển tồn kho.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Nhận diện chính xác 4 chi nhánh tại TP.HCM có nguy cơ đứt hàng iPhone 15 Pro trong vòng 3 ngày tới, đồng thời phát hiện 6 chi nhánh vùng ven đang tồn đọng quá 60 ngày bán hàng.
- Lập tức đề xuất lệnh điều chuyển nội bộ 250 sản phẩm giữa các cửa hàng, giúp tiết kiệm chi phí nhập thêm hàng mới và tối ưu hóa vòng quay vốn lưu động.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không bỏ qua các điểm chốt kiểm tra dữ liệu giữa các bước phân tích; không gộp chung nhiều nhiệm vụ phức tạp vào một kỹ năng đơn lẻ vì sẽ làm tăng nguy cơ lỗi quy trình; không chuyển tiếp dữ liệu sang bước phân tích chẩn đoán khi bước làm sạch dữ liệu chưa đạt chuẩn.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Thiết lập các điều kiện tiên quyết (Pre-conditions) và điều kiện kết thúc (Post-conditions) rõ ràng cho từng Kỹ năng; áp dụng quy tắc đối soát tổng kiểm tra trước khi phát hành báo cáo; xây dựng cơ chế tự ngắt an toàn khi phát hiện tỷ lệ lỗi vượt ngưỡng cho phép.</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Kỹ năng chuyên biệt</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 35%;">Chức năng cốt lõi</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 40%;">Điểm chốt kiểm tra chất lượng</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">1. data_profiling</td>
        <td style="padding: 12px 16px; color: #475569;">Đánh giá 6 chiều chất lượng dữ liệu nguồn</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Kiểm tra đủ cột bắt buộc và đúng kiểu dữ liệu</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">2. data_cleaning</td>
        <td style="padding: 12px 16px; color: #475569;">Chuẩn hóa định dạng và khử trùng lặp khóa</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Kiểm tra tỷ lệ dòng bị cách ly không vượt trần 5%</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">3. kpi_calculation</td>
        <td style="padding: 12px 16px; color: #475569;">Tính toán số học các chỉ số bán lẻ trong Sandbox</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đối soát tổng kiểm tra Control Totals khớp 100%</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">4. report_generation</td>
        <td style="padding: 12px 16px; color: #475569;">Xuất bản báo cáo quản trị định dạng Markdown</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Kiểm tra cấu trúc báo cáo và tính logic nhận định</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Kimball, R., & Ross, M. (2013). *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling (3rd ed.)*. John Wiley & Sons.
2. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten (2nd ed.)*. Analytics Press.
3. Reis, J., & Housley, M. (2022). *Fundamentals of Data Engineering: Plan and Build Robust Data Systems*. O'Reilly Media.

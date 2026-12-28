# Lesson 1: Kiến trúc Agentic Analytics và các mức độ tự động hóa phân tích dữ liệu.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Phân biệt rõ ràng 4 mức độ tự động hóa phân tích dữ liệu từ phân tích thủ công (Mức 0) đến phân tích tự chủ bằng AI Agent (Mức 3).</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Kiến trúc 5 tầng của Hệ thống Data Analytics Agent</strong> và 3 cơ chế kiểm soát rủi ro vận hành.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Vận dụng kiến trúc Agentic Analytics để giải quyết bài toán tự động hóa báo cáo doanh thu bán lẻ tại Thế Giới Di Động.</li>
  </ul>
</div>

---

## 2. Thế Giới Di Động và Thách Thức Báo Cáo Hiệu Suất Bán Lẻ Đa Kênh

Tại Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG), mạng lưới hơn 3.000 điểm bán trên toàn quốc cùng các kênh thương mại điện tử tạo ra hàng triệu giao dịch mỗi ngày. Mỗi buổi sáng, ban điều hành và các giám đốc ngành hàng cần nắm bắt ngay hiệu suất doanh thu, tốc độ tiêu thụ hàng hóa và tỷ lệ hao hụt của từng phân khúc sản phẩm điện thoại, máy tính bảng và phụ kiện.

Trước khi ứng dụng kiến trúc Agentic Analytics, phòng dữ liệu đối mặt với 3 áp lực vận hành lớn:
1. **Độ trễ tổng hợp số liệu kéo dài:** Chuyên viên dữ liệu mất từ 3 đến 5 giờ mỗi sáng để trích xuất tệp dữ liệu từ hệ thống ERP, xử lý thủ công các dòng lỗi trên bảng tính và ghép nối số liệu. Báo cáo quản trị chỉ đến tay ban giám đốc sau giờ trưa, làm mất đi tính kịp thời trong điều hành giá và khuyến mãi.
2. **Sai lệch số học do thao tác thủ công:** Việc sao chép dữ liệu giữa các bảng tính phân mảnh dẫn đến sai lệch trong tính toán doanh thu thuần và biên lợi nhuận gộp, tạo ra những tranh luận không cần thiết giữa các bộ phận kinh doanh.
3. **Phân tích dừng ở mức mô tả tĩnh:** Báo cáo truyền thống chỉ trả lời câu hỏi chuyện gì đã xảy ra hôm qua mà không thể tự động khoan sâu phân tích nguyên nhân tại sao doanh số một dòng sản phẩm sụt giảm đột biến.

Khủng hoảng vận hành này chứng minh doanh nghiệp cần chuyển đổi từ các bảng tính thủ công sang **Hệ thống Data Analytics Agent tự chủ**, nơi các tác vụ làm sạch, tính toán số học và tạo lập nhận định được điều phối theo một kiến trúc kiểm soát chặt chẽ.

---

## 3. Khung Lý Thuyết Cốt Lõi Về Agentic Analytics & Kiến Trúc Hệ Thống

Nếu thiếu vắng kiến trúc phân tích tự chủ, chuyên viên dữ liệu tại doanh nghiệp bán lẻ liên tục chịu áp lực quá tải: vừa phải đảm bảo tốc độ báo cáo hàng ngày, vừa phải căng mình rà soát hàng nghìn công thức số học phức tạp. Áp lực thời gian khiến tỷ lệ sai sót số liệu tăng cao, làm suy giảm niềm tin của ban lãnh đạo vào các bản báo cáo quản trị.

Hậu quả kinh doanh trực tiếp là các quyết định nhập hàng, điều chuyển kho và hạ giá khuyến mãi bị chậm trễ, dẫn đến tình trạng tồn kho cục bộ ở một số chi nhánh trong khi các chi nhánh khác lại đứt hàng. Việc thấu hiểu các mức độ tự động hóa và thiết kế kiến trúc hệ thống Data Analytics Agent là giải pháp căn bản để tháo gỡ điểm nghẽn này.

### 3.1. Bốn mức độ tự động hóa phân tích dữ liệu trong doanh nghiệp

Quá trình chuyển đổi năng lực phân tích dữ liệu trải qua 4 mức độ rõ rệt:

| Mức độ tự động hóa | Bản chất công nghệ | Vai trò của con người | Khả năng tự chủ của hệ thống |
| :--- | :--- | :--- | :--- |
| **Mức 0: Phân tích thủ công (Manual Analytics)** | Sử dụng bảng tính rời rạc, nhập liệu và viết công thức số học thủ công | Thực hiện 100% các bước từ trích xuất, làm sạch đến vẽ biểu đồ | Hoàn toàn không có, phụ thuộc hoàn toàn vào sức người |
| **Mức 1: Báo cáo hỗ trợ bằng công cụ (Tool-assisted BI)** | Hệ thống Dashboard cố định cập nhật dữ liệu theo lịch trình định sẵn | Đọc biểu đồ, tự nhận diện biến động và tự suy luận nguyên nhân | Tự động hóa khâu hiển thị trực quan, không có khả năng chẩn đoán |
| **Mức 2: Phân tích hỗ trợ bởi AI (AI-assisted / Copilot)** | Mô hình ngôn ngữ hỗ trợ trả lời câu hỏi hoặc gợi ý câu lệnh theo từng lượt | Hỏi từng câu đơn lẻ, cung cấp ngữ cảnh và ghép nối các bước | Hỗ trợ bị động theo từng lượt trao đổi, chưa tự xâu chuỗi quy trình |
| **Mức 3: Phân tích tự chủ bằng AI Agent (Agentic Analytics)** | Hệ thống AI Agent tự lập kế hoạch đa bước, kích hoạt công cụ tính toán và đối soát | Đặt mục tiêu kinh doanh, thiết lập ràng buộc và phê duyệt ở bước then chốt | Tự chủ hoàn toàn trong việc lập kế hoạch, gọi công cụ, kiểm tra và xuất báo cáo |

### 3.2. Kiến trúc 5 tầng của Hệ thống Data Analytics Agent

Hệ thống Data Analytics Agent chuẩn mực được cấu thành từ 5 tầng chức năng phân tách ranh giới rõ ràng:
1. **Tầng 1 - Tiếp nhận & Kết nối dữ liệu (Data Ingestion Layer):** Kết nối an toàn tới cơ sở dữ liệu bán hàng, giao diện API hoặc các tệp bảng tính nguồn.
2. **Tầng 2 - Lập kế hoạch & Điều phối phân tích (Analytical Planner & Orchestrator):** Tiếp nhận câu hỏi kinh doanh, phân rã mục tiêu thành chuỗi tác vụ phân tích logic và xác định thứ tự thực thi.
3. **Tầng 3 - Hệ thống Kỹ năng phân tích chuyên biệt (Specialized Analytics Skills):** Tập hợp các gói kỹ năng độc lập như làm sạch dữ liệu, tính toán chỉ số KPI, phân tích chẩn đoán biến động và tạo lập báo cáo.
4. **Tầng 4 - Môi trường tính toán số học cô lập (Deterministic Calculation Sandbox):** Nơi thực thi các phép tính số học, thống kê và kết nối bảng dữ liệu. Tầng này đảm bảo 100% các con số được tính toán bằng công cụ chuyên dụng chính xác, không để mô hình ngôn ngữ tự tính nhẩm.
5. **Tầng 5 - Lớp Kiểm soát, Đối soát & Phê duyệt (Verification Guardrails & Human-in-the-loop):** Chốt chặn an toàn đối soát tổng số liệu đầu ra với số liệu nguồn và yêu cầu con người phê duyệt trước khi gửi báo cáo cho cấp quản lý.

### 3.3. Ba cơ chế kiểm soát an toàn vận hành Data Analytics Agent

Để ngăn chặn rủi ro sai lệch số liệu và rò rỉ dữ liệu, doanh nghiệp thiết lập 3 cơ chế kiểm soát:
- **Kiểm soát phạm vi truy cập dữ liệu (Read-only Data Guard):** Agent chỉ được cấp quyền đọc dữ liệu, tuyệt đối không có quyền ghi đè hay sửa đổi cơ sở dữ liệu giao dịch gốc.
- **Bắt buộc gọi công cụ tính toán số học (Deterministic Tool Enforcement):** Toàn bộ phép tính số học, tỷ lệ phần trăm và tổng doanh thu bắt buộc phải chạy qua công cụ tính toán, cấm Agent ước lượng bằng trực giác.
- **Cổng phê duyệt của con người (Human-in-the-loop Gate):** Đối với các báo cáo chiến lược gửi Tổng giám đốc hoặc các đề xuất điều chỉnh ngân sách lớn, Agent bắt buộc phải có bước xác nhận của chuyên viên quản trị dữ liệu.

---

## 4. Tự Động Hóa Báo Cáo Hiệu Suất Bán Hàng Tại Thế Giới Di Động

### 4.1. Bài toán kinh doanh và dữ liệu thực tế
Tại Thế Giới Di Động, ban điều hành yêu cầu mỗi sáng 7 giờ phải có bản báo cáo phân tích hiệu suất của 5 ngành hàng chính tại 20 chi nhánh trọng điểm: Doanh thu thực tế so với mục tiêu kế hoạch, tỷ lệ hoàn thành chỉ tiêu và tỷ lệ hao hụt hàng hóa. Nếu làm thủ công, chuyên viên mất 3 giờ và thường nhầm lẫn giữa giá trị chiết khấu và giá trị hàng hoàn trả.

### 4.2. Quy trình phân tích và phối hợp Kỹ năng của AI Agent
AI Agent trên Google Antigravity vận hành quy trình tự chủ 4 bước:
1. **Bước 1 - Tiếp nhận và đọc cấu trúc dữ liệu:** Agent đọc tệp `mwg_manual_reporting_workflow.csv`, kiểm tra sự tồn tại của 8 trường dữ liệu bắt buộc và xác định kích thước tập mẫu 40 dòng.
2. **Bước 2 - Kích hoạt Kỹ năng tính toán chỉ số:** Chuyển toàn bộ dữ liệu vào Sandbox tính toán số học để tính doanh thu thực tế toàn chuỗi, tổng mục tiêu và tỷ lệ hoàn thành của từng ngành hàng.
3. **Bước 3 - Đối soát tính toàn vẹn:** Kiểm tra tổng đối soát (Control Total) đảm bảo tổng doanh thu từng ngành hàng cộng lại khớp đúng 100% với doanh thu tổng toàn công ty.
4. **Bước 4 - Tạo lập báo cáo quản trị:** Tổng hợp bảng phân tích hiệu suất kèm nhận định về các ngành hàng vượt hoặc chưa đạt chỉ tiêu.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Thời gian tổng hợp và xuất bản báo cáo giảm từ 180 phút xuống dưới 45 giây.
- Triệt tiêu hoàn toàn sai lệch số học trong công thức tính tỷ lệ hoàn thành kế hoạch.
- Ban giám đốc nhận báo cáo ngay đầu giờ làm việc để kịp thời điều chuyển nguồn hàng cho các chi nhánh có tỷ lệ hoàn thành kế hoạch thấp.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không để AI Agent tự do tính toán số liệu bằng khả năng sinh văn bản thuần túy của mô hình ngôn ngữ vì sẽ dẫn đến hiện tượng bịa đặt số liệu tài chính; không cấp quyền ghi hoặc sửa đổi trực tiếp cơ sở dữ liệu nguồn; không đưa trực tiếp các tệp dữ liệu thô chưa kiểm tra định dạng vào phân tích mà bỏ qua bước kiểm tra cấu trúc ban đầu.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Bắt buộc phân tách rõ ràng giữa bộ não suy luận và công cụ tính toán số học độc lập trong môi trường Sandbox; thiết lập cơ chế kiểm tra đối soát tổng số liệu trước khi xuất bản kết quả; duy trì nhật ký vận hành có cấu trúc để phục vụ công tác kiểm toán và hậu kiểm dữ liệu.</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Khía cạnh so sánh</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Quy trình phân tích thủ công cũ</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Ứng dụng Agentic Analytics</th>
        <th style="padding: 12px 16px; font-weight: 700; width: 25%;">Hiệu quả cải thiện</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">Thời gian lập báo cáo</td>
        <td style="padding: 12px 16px; color: #475569;">180 - 240 phút/ngày</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">30 - 45 giây/báo cáo</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Rút ngắn hơn 99% thời gian</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">Độ chính xác số học</td>
        <td style="padding: 12px 16px; color: #DC2626;">Dễ sai lệch khi ghép bảng tính</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Chính xác 100% qua Sandbox</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Triệt tiêu sai sót công thức</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">Tính linh hoạt phân tích</td>
        <td style="padding: 12px 16px; color: #475569;">Bị động theo biểu mẫu có sẵn</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Tự lập kế hoạch khoan sâu đa chiều</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Đáp ứng câu hỏi phát sinh tức thì</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 12px 16px; font-weight: 700; color: #0284C7;">Khả năng mở rộng quy mô</td>
        <td style="padding: 12px 16px; color: #475569;">Cần tăng thêm nhân sự phân tích</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Xử lý hàng nghìn điểm bán tự động</td>
        <td style="padding: 12px 16px; color: #059669; font-weight: 700;">Tiết kiệm chi phí vận hành lớn</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Davenport, T. H. (2018). *The AI Advantage: How to Put the Artificial Intelligence Revolution to Work*. MIT Press.
2. Provost, F., & Fawcett, T. (2013). *Data Science for Business: What You Need to Know about Data Mining and Data-Analytic Thinking*. O'Reilly Media.
3. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.

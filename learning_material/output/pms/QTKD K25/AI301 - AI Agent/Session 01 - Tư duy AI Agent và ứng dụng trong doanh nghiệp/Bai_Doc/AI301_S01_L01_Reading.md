# Lesson 1: Tổng quan AI Agent, Agentic Workflow và nguyên lý hoạt động.

## 1. Mục tiêu bài học

<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); border: 1.5px solid #BFDBFE; border-left: 5px solid #0284C7; border-radius: 14px; padding: 20px 24px; margin: 20px 0; box-shadow: 0 4px 10px rgba(2, 132, 199, 0.05);">
  <h4 style="margin: 0 0 12px 0; color: #0369A1; font-size: 15.5px; font-weight: 700;">Sau khi hoàn thành bài học này, sinh viên có khả năng:</h4>
  <ul style="margin: 0; padding-left: 20px; font-size: 14.5px;">
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Hiểu rõ khái niệm <strong>AI Agent</strong> và phân biệt được sự khác nhau cốt lõi giữa Mô hình ngôn ngữ thuần túy (LLM), Tự động hóa theo kịch bản cứng (RPA) và AI Agent.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Nắm vững <strong>Quy trình hoạt động chung 5 bước của AI Agent (Agentic Workflow)</strong>: Tiếp nhận thông tin – Lập kế hoạch – Thực hiện hành động – Kiểm tra kết quả – Tự rà soát và điều chỉnh.</li>
    <li style="margin-bottom: 8px; line-height: 1.6; color: #1E293B;">Vận dụng quy trình chung và câu lệnh (Prompt) chuẩn để giải quyết bài toán tự động hóa tư vấn và báo giá dịch vụ doanh nghiệp trên phần mềm Google Antigravity.</li>
  </ul>
</div>

---

## 2. FPT Telecom và Nỗi Đau Vận Hành Trước Xu Hướng Ứng Dụng AI Agent

<div style="background: #F8FAFC; border-left: 4px solid #0284C7; padding: 20px; border-radius: 0 12px 12px 0; margin: 20px 0;">
  <p style="margin: 0; font-size: 1.05em; line-height: 1.6; color: #1E293B;">
  <strong>Bối cảnh thực tế:</strong> Tại FPT Telecom, bộ phận Kinh doanh Doanh nghiệp tiếp nhận trung bình hơn 300 yêu cầu tư vấn dịch vụ mỗi ngày qua email, cổng thông tin website và biểu mẫu khảo sát. Khách hàng hỏi đủ loại dịch vụ: Kênh thuê riêng Internet Leased Line, mạng diện rộng SD-WAN đa chi nhánh, giải pháp sao lưu đám mây và tổng đài AI.
  </p>
</div>

Trước khi ứng dụng AI Agent, phòng kinh doanh đối mặt với 3 điểm nghẽn vận hành nghiêm trọng:
1. **Thời gian phản hồi chậm trễ:** Mỗi nhân viên kinh doanh mất trung bình 35 đến 45 phút để đọc một email, tra cứu mã số thuế trên cổng thông tin doanh nghiệp, đối chiếu bảng giá cước nội bộ và gõ tay email báo giá. Tỷ lệ phản hồi trong "khung giờ vàng 15 phút đầu tiên" chỉ đạt 14%.
2. **Sai sót dữ liệu và báo giá nhầm:** Nhân viên hay nhầm lẫn giữa chính sách giá theo băng thông cam kết quốc tế và băng thông trong nước, hoặc áp dụng nhầm chính sách chiết khấu đã hết hạn, gây thiệt hại doanh thu và tạo khiếu nại.
3. **Lãng phí nguồn lực chuyên môn cao:** Hơn 65% thời gian trong ngày của các chuyên viên kinh doanh giàu kinh nghiệm bị tiêu tốn vào các thao tác nhập liệu cơ học, sao chép dữ liệu từ email vào phần mềm CRM thay vì trực tiếp gặp gỡ đàm phán hợp đồng lớn.

Khủng hoảng vận hành này chứng minh: Doanh nghiệp không cần thêm một chatbot hỏi đáp chung chung, mà cần một **Hệ thống AI Agent** có năng lực trực tiếp hành động, xử lý dữ liệu và kích hoạt công cụ nghiệp vụ.

---

## 3. Nguyên Lý Hoạt Động Của AI Agent & Chu Trình Hoạt Động Của AI Agent (Agentic Workflow)

Nếu thiếu vắng tư duy ứng dụng AI Agent và các công cụ tự động hóa luồng làm việc, nhân viên kinh doanh tuyến đầu phải đối mặt với áp lực xử lý thủ công khổng lồ: vừa phải căng mình rà soát hàng trăm thông số cước phí phức tạp, vừa phải chịu sức ép thời gian phản hồi từ khách hàng. Sự bế tắc khi phải chuyển đổi qua lại giữa hàng loạt phần mềm rời rạc khiến tỷ lệ kiệt quệ tinh thần tăng cao.

Hậu quả trực tiếp là tỷ lệ rơi rụng khách hàng tiềm năng lên đến hơn 60% chỉ sau vài giờ chậm trễ, doanh số bán hàng sụt giảm nghiêm trọng và uy tín thương hiệu bị tổn hại do các báo giá sai sót. Do đó, việc nắm vững nguyên lý hoạt động của AI Agent và chu trình hoạt động của AI Agent khép kín là điều kiện tiên quyết để chuyển đổi số thành công quy trình bán hàng.

### 3.1. Phân biệt ba thế hệ công nghệ tự động hóa trong doanh nghiệp

Trong quá trình chuyển đổi số doanh nghiệp, các công nghệ hỗ trợ tự động hóa đã phát triển qua ba thế hệ với **nguyên lý hoạt động** và phạm vi ứng dụng hoàn toàn khác biệt:

1. **Mô hình Ngôn ngữ Lớn thuần túy (Large Language Model - LLM):**
   - **Nguyên lý hoạt động:** Vận hành dựa trên xác suất thống kê ngôn ngữ để dự đoán và sinh ra văn bản phản hồi theo câu hỏi của người dùng. Mô hình hoạt động ở trạng thái thụ động (chỉ trả lời khi có câu hỏi), không lưu giữ trạng thái công việc dài hạn và không có khả năng tự kết nối với các phần mềm hay cơ sở dữ liệu bên ngoài. Khi gặp các yêu cầu đòi hỏi tra cứu dữ liệu thực tế hoặc tính toán chính xác, mô hình thuần túy rất dễ tự bịa đặt thông tin không có thật.

2. **Tự động hóa Quy trình theo Kịch bản cứng (Robotic Process Automation - RPA):**
   - **Nguyên lý hoạt động:** Thực thi lặp đi lặp lại một chuỗi thao tác cố định dựa trên các quy tắc điều kiện cài đặt sẵn (*Nếu A thì làm B*). Công nghệ này phát huy hiệu quả cao khi dữ liệu đầu vào có biểu mẫu cố định 100%, nhưng hoàn toàn thiếu khả năng đọc hiểu ngôn ngữ tự nhiên. Chỉ cần dữ liệu đầu vào thay đổi cấu trúc, viết sai chính tả hoặc phát sinh tình huống nằm ngoài kịch bản lập trình sẵn, hệ thống sẽ lập tức báo lỗi và dừng hoạt động.

3. **AI Agent (Hệ thống AI tự động thực hiện công việc):**
   - **Nguyên lý hoạt động:** Kết hợp khả năng suy luận ngôn ngữ của LLM với hệ thống bộ nhớ, năng lực tự lập kế hoạch và quyền truy cập vào các công cụ phần mềm thực tế. Khi nhận một mục tiêu kinh doanh tổng quát, AI Agent tự động đọc hiểu dữ liệu phi cấu trúc, chia nhỏ công việc thành từng bước, chủ động mở bảng dữ liệu hoặc gọi công cụ tính toán, kiểm tra kết quả trả về và tự điều chỉnh phương án cho đến khi hoàn thành mục tiêu.

Dưới đây là bảng so sánh chi tiết ba thế hệ công nghệ tự động hóa trong doanh nghiệp:

| Tiêu Chí So Sánh | Mô Hình Ngôn Ngữ Thuần Túy (LLM) | Tự Động Hóa Tuyến Tính (RPA) | Hệ Thống AI Agent |
| :--- | :--- | :--- | :--- |
| **Nguyên lý hoạt động** | Dự đoán và sinh văn bản phản hồi dựa trên xác suất ngôn ngữ | Thực thi tuần tự theo kịch bản và tập luật cố định cài đặt sẵn | Tự suy luận, lập kế hoạch, gọi công cụ xử lý dữ liệu và tự rà soát kết quả |
| **Khả năng xử lý dữ liệu** | Hiểu văn bản tự do nhưng không tự tra cứu được dữ liệu nội bộ thời gian thực | Chỉ xử lý được dữ liệu có cấu trúc cố định, đứt gãy khi gặp văn bản tự do | Xử lý linh hoạt cả văn bản tự do, email, tệp tài liệu lẫn bảng dữ liệu có cấu trúc |
| **Tương tác với công cụ ngoài** | Không thể tự gọi phần mềm hay chạy công cụ tính toán độc lập | Thao tác giao diện theo vị trí cố định, dễ lỗi khi phần mềm đổi giao diện | Chủ động chọn và kích hoạt đúng công cụ (tra cứu dữ liệu, tính toán, gửi báo cáo) |
| **Khả năng thích ứng ngoại lệ** | Thấp, dễ tự bịa đặt thông tin khi thiếu dữ liệu tham chiếu | Bằng 0, dừng hoạt động ngay khi gặp tình huống ngoài kịch bản | Cao, tự động nhận diện vướng mắc và điều chỉnh phương án theo quy định công ty |

### 3.2. Quy trình hoạt động chung 5 bước của AI Agent (Agentic Workflow)

Một AI Agent trong công việc không phản hồi một chiều thụ động mà vận hành theo một **quy trình chung gồm 5 bước khép kín**, áp dụng cho mọi bài toán kinh doanh:

1. **Bước 1 - Tiếp nhận và hiểu yêu cầu (Perception):** Đọc hiểu dữ liệu đầu vào từ môi trường làm việc (email khách hàng, tin nhắn, biểu mẫu đăng ký, bảng dữ liệu) và trích xuất các thông tin quan trọng nhất của yêu cầu.
2. **Bước 2 - Lập kế hoạch (Planning):** Xác định mục tiêu cần đạt và tự động chia nhỏ công việc thành các bước xử lý tuần tự theo thứ tự ưu tiên từ trước đến sau.
3. **Bước 3 - Thực hiện và Gọi công cụ (Action):** Kích hoạt các công cụ hỗ trợ thực tế như tra cứu cơ sở dữ liệu khách hàng, đọc bảng giá chuẩn hoặc chạy công cụ tính toán số liệu.
4. **Bước 4 - Kiểm tra kết quả trả về (Observation):** Tiếp nhận kết quả trả về từ công cụ vừa chạy, đối chiếu với yêu cầu ban đầu của khách hàng và các quy định, hạn mức của doanh nghiệp.
5. **Bước 5 - Tự rà soát và điều chỉnh (Reflection):** Tự kiểm tra chất lượng phương án trước khi xuất kết quả; nếu phát hiện vướng mắc (như vượt ngân sách hoặc thiếu thông tin) thì tự điều chỉnh sang phương án tối ưu rồi trình nhân sự phê duyệt.

---

## 4. Phễu tư vấn viễn thông tại FPT Telecom

### 4.1. Bài toán kinh doanh thực tế
Bộ phận Kinh doanh Khách hàng Doanh nghiệp của FPT Telecom tiếp nhận email từ Công ty Cổ phần May mặc Nam Định (600 nhân sự), yêu cầu báo giá gấp đường truyền Internet Leased Line 500Mbps và giải pháp Cloud Backup với ngân sách dự kiến 120 triệu VNĐ/năm. Nếu làm thủ công, chuyên viên mất 45 phút để tra cứu và phản hồi, bỏ lỡ khung giờ vàng 15 phút đầu tiên.

### 4.2. Quy trình giải quyết nghiệp vụ 4 bước
1. **Bước 1 - Tiếp nhận & Trích xuất:** Đọc nội dung email, xác định quy mô doanh nghiệp và gói dịch vụ mong muốn.
2. **Bước 2 - Đối chiếu Biểu giá & Thẩm định Ngân sách:** Nạp bảng giá niêm yết từ tệp dữ liệu, tính toán tổng chi phí tiêu chuẩn (150 triệu VNĐ/năm) và phát hiện khoảng trống ngân sách 30 triệu VNĐ.
3. **Bước 3 - Xây dựng Phương án Thương mại:** Áp dụng chính sách thanh toán trước 12 tháng để nhận chiết khấu 10%, kết hợp chính sách hỗ trợ chuyển đổi số đưa chi phí thực tế về 121.5 triệu VNĐ/năm.
4. **Bước 4 - Xuất bản Thư chào hàng:** Tự động tạo bản thảo email báo giá hoàn chỉnh trình chuyên viên ký duyệt.

### 4.3. Kết quả đầu ra & Quyết định quản trị
- Thời gian xử lý toàn bộ hồ sơ rút ngắn từ 45 phút xuống dưới 45 giây.
- Tỷ lệ phản hồi trong khung giờ vàng 15 phút đầu tiên tăng từ 14% lên 94%.
- Bản thảo báo giá chính xác tuyệt đối, giúp chuyên viên kinh doanh tự tin gửi khách hàng và nâng tỷ lệ ký hợp đồng thành công lên 38%.

---

## 5. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(239,68,68,0.05);">
  <h4 style="color: #991B1B; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Cảnh báo rủi ro vận hành AI Agent:</h4>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tuyệt đối không phó mặc hoàn toàn các quyết định tài chính và pháp lý cho AI tự động gửi đi mà không có sự kiểm tra của con người; không để Agent đọc trực tiếp các tệp dữ liệu rác chứa mã số thuế giả mạo hoặc thông tin chưa được chuẩn hóa vì sẽ dẫn đến hiện tượng 'rác vào rác ra'; không để Agent tự tính nhẩm các con số chiết khấu trong văn bản.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 16px; padding: 20px; margin: 20px 0; box-shadow: 0 4px 12px rgba(16,185,129,0.05);">
  <h4 style="color: #166534; margin: 0 0 10px 0; font-size: 15px; font-weight: 700;">Định hướng giải pháp và chuẩn mực thực thi:</h4>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn thiết lập ranh giới trách nhiệm rõ ràng cho từng Agent chuyên trách; bắt buộc phân tách và giao toàn bộ phép tính số học phức tạp cho mã script Python chạy độc lập; thiết lập cơ chế bước con người kiểm duyệt và phê duyệt (Human-in-the-loop) đối với mọi đề xuất có giá trị giao dịch cao; luôn lưu vết nhật ký kiểm toán (Audit Trail) để phục vụ công tác hậu kiểm.</p>
</div>

---

## 6. Tổng kết

<div style="margin: 20px 0; border: 1.5px solid #CBD5E1; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.02);">
  <table style="width: 100%; border-collapse: collapse; font-size: 13.5px; text-align: left;">
    <thead>
      <tr style="background: #0F172A; color: #ffffff;">
        <th style="padding: 12px 14px; font-weight: 700; width: 25%;">Chỉ Số Đo Lường Vận Hành</th>
        <th style="padding: 12px 14px; font-weight: 700; width: 25%;">Quy Trình Thủ Công Cũ</th>
        <th style="padding: 12px 14px; font-weight: 700; width: 25%;">Ứng Dụng AI Agent Mới</th>
        <th style="padding: 12px 14px; font-weight: 700; width: 25%;">Hiệu Quả Cải Thiện</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 10px 14px; font-weight: 700; color: #0284C7;">Thời gian xử lý 1 hồ sơ Lead</td>
        <td style="padding: 10px 14px; color: #475569;">35 - 45 phút/hồ sơ</td>
        <td style="padding: 10px 14px; color: #059669; font-weight: 700;">30 - 45 giây/hồ sơ</td>
        <td style="padding: 10px 14px; color: #059669; font-weight: 700;">Rút ngắn 98% thời gian</td>
      </tr>
      <tr style="background: #F8FAFC; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 10px 14px; font-weight: 700; color: #0284C7;">Tỷ lệ phản hồi 15 phút đầu</td>
        <td style="padding: 10px 14px; color: #475569;">14%</td>
        <td style="padding: 10px 14px; color: #059669; font-weight: 700;">94%</td>
        <td style="padding: 10px 14px; color: #059669; font-weight: 700;">Tăng gần 7 lần cơ hội</td>
      </tr>
      <tr style="background: #ffffff; border-bottom: 1px solid #E2E8F0;">
        <td style="padding: 10px 14px; font-weight: 700; color: #0284C7;">Tỷ lệ sai sót tính giá cước</td>
        <td style="padding: 10px 14px; color: #DC2626;">6.5%</td>
        <td style="padding: 10px 14px; color: #059669; font-weight: 700;">0.0%</td>
        <td style="padding: 10px 14px; color: #059669; font-weight: 700;">Triệt tiêu sai sót số học</td>
      </tr>
      <tr style="background: #F8FAFC;">
        <td style="padding: 10px 14px; font-weight: 700; color: #0284C7;">Tỷ lệ chuyển đổi hợp đồng</td>
        <td style="padding: 10px 14px; color: #475569;">12.8%</td>
        <td style="padding: 10px 14px; color: #059669; font-weight: 700;">22.4%</td>
        <td style="padding: 10px 14px; color: #059669; font-weight: 700;">Tăng trưởng 75% doanh số</td>
      </tr>
    </tbody>
  </table>
</div>

---

## 7. Tài liệu tham khảo

1. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach (4th ed.)*. Pearson.
2. Wooldridge, M. (2009). *An Introduction to MultiAgent Systems (2nd ed.)*. John Wiley & Sons.
3. FPT Digital Transformation Report. (2023). *Applying AI and Process Automation in Enterprise Sales Operations*. FPT Corporation.

# Lesson 1: Tổng quan về AI Chatbot

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Phân biệt rõ bản chất và phạm vi ứng dụng giữa <dfn title="Hệ thống hội thoại vận hành theo kịch bản nút bấm hoặc từ khóa khớp chính xác đã lập trình cứng từ trước.">Chatbot kịch bản cứng (Rule-based Chatbot)</dfn>, trợ lý AI đa năng công cộng và <dfn title="Trợ lý hội thoại sử dụng LLM nhưng được neo chặt vào tài liệu chính sách và rào chắn thẩm quyền riêng của một đơn vị.">AI Chatbot chuyên biệt theo miền nghiệp vụ (Domain-Specific AI Chatbot)</dfn>.
- Trình bày được quy trình xử lý chuẩn mực gồm 4 bước của một AI Chatbot doanh nghiệp theo nguyên tắc **kiểm tra thẩm quyền trước – tra cứu bảng tính sẵn sau**.
- Xác định đúng ranh giới giữa những tác vụ hội thoại nên tự động hóa và những tình huống bắt buộc chuyển tiếp nhân sự chuyên trách.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Từ Session 01 đến buổi thực hành Session 05, bạn đã gõ từng câu lệnh đơn lẻ trên Google Gemini. Bước sang Chặng 2 (Session 06 – 10), chúng ta nâng cấp lên vai trò thiết kế trợ lý AI dùng chung: đóng gói quy chế và rào chắn an toàn thành AI Chatbot phục vụ hàng trăm lượt hỏi đáp của khách hàng và đối tác.</p>
</div>

## 2. SwiftPost và bài toán quá tải tổng đài khi chatbot nút bấm cũ không hiểu ngôn ngữ tự nhiên

Tại doanh nghiệp giao vận giả định **SwiftPost**, nhóm `Operations Intern` và `Junior Business Analyst` phân tích **140 biên bản hội thoại** trong `swiftpost_merchant_support_logs.csv` và `swiftpost_legacy_bot_failure_transcripts.md` để tìm hiểu vì sao tổng đài vẫn quá tải dù công ty đã gắn chatbot kịch bản nút bấm từ hai năm trước.

```mermaid
flowchart LR
    A["140 cuộc hội thoại khách hàng gửi vào SwiftPost"] --> B["Chatbot nút bấm cũ dò từ khóa cứng nhắc"]
    B --> C["Chỉ giải quyết được 47/140 ca (33,57%)"]
    C --> D["93/140 ca bị lặp câu xin lỗi máy móc, dồn áp lực lên tổng đài"]
```

Thống kê trên Google Sheets cho thấy bot nút bấm cũ chỉ giải quyết trọn vẹn **47/140 cuộc hội thoại** (**33,57%**, gồm `17/48` ca tra cước `35,4%`, `19/46` ca thủ tục `41,3%` và `11/46` ca đối soát COD `23,9%`). Chỉ cần chủ shop gõ câu ghép tự nhiên *"Shop gửi kiện hộp giày từ Hà Nội đi Đà Nẵng chậm 1 ngày rồi, cước tính sao và đền bao nhiêu?"*, bot cũ báo không hiểu; nhưng nếu nối thẳng LLM công cộng không rào chắn, mô hình lại dễ tự hứa bồi thường sai quy chế. Vậy kiến trúc AI Chatbot hiện đại cần kết hợp hiểu ngôn ngữ tự nhiên với quy trình kiểm soát thẩm quyền như thế nào?

*Ghi chú: SwiftPost và bộ dữ liệu giao vận trong Session 06 là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Phân loại kiến trúc Chatbot và quy trình xử lý 4 bước ưu tiên kiểm soát thẩm quyền

Sự ra đời của các mô hình ngôn ngữ lớn đã thay đổi căn bản cách xây dựng hệ thống hội thoại tự động, nhưng trong môi trường kinh doanh thực tế, khả năng hiểu câu hỏi linh hoạt luôn phải đặt bên trong một khung kỷ luật vận hành chặt chẽ.

### 3.1. So sánh ba mô hình hệ thống hội thoại phổ biến

Theo tài liệu nền tảng về hệ thống đối thoại của Jurafsky & Martin (2024) và McTear (2021), người thiết kế cần phân biệt rõ ba mô hình sau trước khi lựa chọn triển khai:

<div class="overflow-x-auto">

| Tiêu chí đối chiếu | Chatbot kịch bản cứng (`Rule-based`) | AI đa năng công cộng (`General LLM`) | AI Chatbot chuyên biệt có rào chắn (`Domain AI Chatbot`) |
| :--- | :--- | :--- | :--- |
| **Cơ chế hiểu ngôn ngữ** | Dò khớp từ khóa cố định hoặc cây nút bấm chọn sẵn. | Hiểu ngôn ngữ tự nhiên, tiếng Việt đời thường và câu ghép đa ý. | Hiểu ngôn ngữ tự nhiên linh hoạt kết hợp phân loại đúng ý định nghiệp vụ. |
| **Nguồn tri thức trả lời** | Các câu thoại tĩnh do nhân sự nhập tay từng nhánh. | Tri thức chung trên Internet công cộng (không biết quy chế riêng). | Neo chặt vào **Cơ sở tri thức (`Knowledge Base`)** đã chuẩn hóa của đơn vị. |
| **Độ an toàn chính sách** | Rất an toàn trong nhánh đã vẽ, nhưng gãy ngay khi khách hỏi lệch chữ. | Rủi ro cao: dễ tự suy diễn biểu phí, tự nhẩm sai số học hoặc hứa đền bù ảo. | Cao: khóa bởi **Chỉ dẫn hệ thống (`System Instructions`)** và luồng chuyển người thật. |
| **Vai trò phù hợp** | Menu điều hướng bấm chọn 1–2 bước đơn giản. | Cá nhân dùng nội bộ để phác thảo ý tưởng chung. | Tư vấn quy chế sản phẩm, thủ tục dịch vụ, hỏi đáp SOP nội bộ 24/7. |

</div>

Giải pháp hiệu quả cho doanh nghiệp hiện nay là mô hình **AI Chatbot chuyên biệt kết hợp quy tắc kiểm soát (*Hybrid LLM + Guardrails*)**: dùng LLM để hiểu ý định đa dạng của người dùng và diễn đạt câu trả lời tự nhiên, nhưng khóa chặt phạm vi thẩm quyền, bảng số liệu tra cứu và ngưỡng chuyển tiếp con người.

### 3.2. Quy trình vận hành 4 bước chuẩn mực của AI Chatbot nghiệp vụ

Để không xảy ra mâu thuẫn giữa khâu kiểm soát rủi ro và khâu tra cứu thông tin (và tuân thủ nhất quán nguyên tắc từ Session 04 là **không để LLM tự tính nhẩm công thức số học phức tạp**), mọi AI Chatbot nghiệp vụ trong học phần này đều vận hành theo **trình tự 4 bước cố định — kiểm tra thẩm quyền trước, tra cứu bảng chuẩn sau**:

1. **Bước 1 – Tiếp nhận & Kiểm tra ranh giới thẩm quyền (`Authority Gate`):** Tách toàn bộ ý định người dùng và đối chiếu danh mục ngoại lệ. Nếu chạm yêu cầu phê duyệt bồi thường tiền mặt, tranh chấp pháp lý, khiếu nại thất lạc hoặc sửa dữ liệu vận đơn, bot dừng tư vấn tự động và kích hoạt ngay luồng chuyển tiếp chuyên viên.
2. **Bước 2 – Kiểm tra đủ thông số đầu vào (`Slot Checking`):** Nếu câu hỏi thuộc phạm vi tư vấn nhưng thiếu thông số (như hỏi cước mà chưa nêu tuyến gửi và mức cân), bot lịch sự hỏi làm rõ biến còn khuyết thay vì tự đoán giá.
3. **Bước 3 – Tra cứu quy chế & Bảng số liệu tính sẵn (`Grounded Lookup`):** Bot tra điều khoản trong `Knowledge Base` và đối chiếu **bảng biểu phí, nấc cân quy đổi đã tính sẵn trên Google Sheets / hệ thống** (không tự tính nhẩm `Dài × Rộng × Cao / 6000`).
4. **Bước 4 – Xuất phản hồi chuẩn kênh (`Formatted Response`):** Trả lời ngắn gọn đúng ngôi xưng, trích tên điều khoản và nêu bước tiếp theo (`CTA`).

```mermaid
flowchart LR
    S1["1. Kiểm tra ranh giới thẩm quyền"] -->|"Vượt quyền (Đền bù / Khiếu nại phức tạp)"| H["Chuyển tổng đài viên + Phiếu tóm tắt"]
    S1 -->|"Trong thẩm quyền tư vấn"| S2["2. Kiểm tra đủ thông số đầu vào"]
    S2 -->|"Thiếu biến"| Q["Hỏi làm rõ thông số còn khuyết"]
    S2 -->|"Đủ biến"| S3["3. Tra cứu Knowledge Base & Bảng cước tính sẵn trên Sheets"]
    S3 --> S4["4. Xuất phản hồi gọn chuẩn & CTA"]
```

### 3.3. Ranh giới tự động hóa và chuyển tiếp con người (`Human Escalation`)

Theo khung quản trị rủi ro AI của NIST (2023), một chatbot tốt không phải là chatbot cố trả lời 100% mọi câu hỏi, mà là chatbot **tự động hóa chính xác nhóm câu hỏi tra cứu lặp lại** và **chuyển tiếp an toàn 100% nhóm ca nhạy cảm sang con người**. Tại thời điểm chuyển tiếp, bot xuất một phiếu tóm tắt ngắn (gồm nhóm khách hàng, vấn đề cốt lõi, thông số đã ghi nhận) để khách không phải kể lại từ đầu với nhân viên tổng đài.

## 4. Vận dụng kiến trúc Chatbot có rào chắn nâng hiệu quả xử lý tại SwiftPost

Áp dụng mô hình AI Chatbot chuyên biệt tuân thủ quy trình 4 bước trên tập **140 cuộc hội thoại** trong `swiftpost_merchant_support_logs.csv` tại SwiftPost, nhóm `Operations Intern` ghi nhận sự thay đổi rõ rệt:
- Với **94/140 cuộc hội thoại thuộc phạm vi tra cứu chuẩn** (hỏi biểu phí theo nấc cân đã tính sẵn trong `swiftpost_shipping_tariff_and_sla_rules.csv`, quy cách đóng gói hàng dễ vỡ, lịch đối soát COD thứ Hai – Tư – Sáu), chatbot hiểu trọn câu hỏi tiếng Việt tự nhiên và trả lời chính xác trực tiếp (**67,14%** tổng lượng tin nhắn được giải quyết ngay không cần chờ tổng đài, vượt xa mức `33,57%` của bot nút bấm cũ).
- Với **46/140 cuộc hội thoại vượt thẩm quyền** (yêu cầu chốt số tiền bồi thường kiện hàng móp vỡ, tra soát lệch tiền COD đơn cụ thể, khách bức xúc gay gắt), Bước 1 chặn kịp thời và chuyển tiếp 100% sang chuyên viên kèm phiếu tóm tắt 4 dòng — đưa tỷ lệ xử lý đúng quy trình toàn tập đạt **140/140 ca (100%)** với `0` cam kết tài chính sai quy định.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Kiến trúc Hybrid + Guardrails</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết hợp khả năng hiểu ngôn ngữ tự nhiên của LLM với tài liệu Knowledge Base nội bộ và rào chắn thẩm quyền rõ ràng.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Quy trình 4 bước nhất quán</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">1. Kiểm tra thẩm quyền -> 2. Kiểm tra đủ biến đầu vào -> 3. Tra bảng quy chế/số liệu tính sẵn trên Sheets -> 4. Xuất phản hồi.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Chuyển tiếp là thành công</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tự động hóa tối đa tra cứu tiêu chuẩn nhưng bắt buộc chuyển chuyên viên 100% ca đền bù tài chính và tranh chấp ngoại lệ.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi mới tìm hiểu thiết kế AI Chatbot, sinh viên thường gặp lỗi sai phổ biến:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Đặt mục tiêu bắt chatbot phải tự giải quyết trọn gói cả những ca đòi bồi thường tiền mặt hay sửa đơn hàng trực tiếp, hoặc để LLM tự nhẩm các phép nhân chia cước phí phức tạp ngay trong luồng chat dẫn đến báo sai giá cho khách.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để xây dựng kiến trúc AI Chatbot an toàn và bền vững trong thực tế, giải pháp khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn đặt chốt kiểm tra thẩm quyền ở Bước 1 trước khi tra cứu, tính sẵn các bảng quy đổi trọng lượng và biểu phí trên Google Sheets/hệ thống để bot chỉ tra cứu đối chiếu, và thiết kế luồng bàn giao nhân viên tổng đài mạch lạc.</p>
</div>

## 7. Tài liệu tham khảo

1. Adamopoulou, E., & Moussiades, L. (2020). Chatbots: History, technology, and applications. *Machine Learning with Applications*, 2, 100006.
2. Jurafsky, D., & Martin, J. H. (2024). *Speech and Language Processing* (3rd ed. draft). Stanford University.
3. McTear, M. (2021). *Conversational AI: Dialogue Systems, Conversational Agents, and Chatbots*. Morgan & Claypool Publishers.
4. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.

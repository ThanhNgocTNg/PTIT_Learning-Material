# Lesson 2: Tư duy thiết kế AI Chatbot

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Xác định rõ mục tiêu nghiệp vụ và phân nhóm chân dung người dùng của Chatbot để điều chỉnh giọng văn, thuật ngữ và hướng dẫn hành động phù hợp.
- Thiết lập được bản đồ phạm vi **Trong thẩm quyền (`In-Scope`)** và **Ngoài thẩm quyền (`Out-of-Scope`)** rõ ràng cho từng nhóm tình huống thực tế.
- Phác thảo được luồng hội thoại xử lý câu hỏi đủ dữ kiện, câu hỏi khuyết biến đầu vào và cách kết hợp bảng tra cứu trọng lượng quy đổi đã tính sẵn trên Google Sheets.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Ở Bài 1, bạn đã nắm kiến trúc AI Chatbot chuyên biệt và quy trình 4 bước. Tuy nhiên, nếu viết cấu hình ngay khi chưa làm rõ 'ai chat với bot' và 'bot được trả lời tới đâu', trợ lý sẽ dùng chung một giọng văn cứng nhắc và dễ vượt phạm vi an toàn. Bài 2 trang bị tư duy thiết kế nghiệp vụ trước khi viết cấu hình.</p>
</div>

## 2. SwiftPost và bài toán thiết kế luồng tư vấn cho ba nhóm người dùng khác biệt

Phân tích **140 cuộc hội thoại** trong `swiftpost_merchant_support_logs.csv` và bảng cước `swiftpost_shipping_tariff_and_sla_rules.csv`, nhóm `Business Analyst Intern` tại **SwiftPost** nhận thấy người nhắn tin gồm **ba nhóm người dùng khác nhau**: **`Chủ shop mới`**, **`Đối tác VIP`** và **`Người nhận cuối`**.

```mermaid
flowchart TD
    A["Khung chat hỗ trợ dịch vụ SwiftPost"] --> B["Nhóm 1: Chủ shop mới (Cần giải thích dễ hiểu từng bước)"]
    A --> C["Nhóm 2: Đối tác VIP > 1.000 đơn/tháng (Cần tra nhanh SLA & đối soát)"]
    A --> D["Nhóm 3: Người nhận cuối (Chỉ hỏi hành trình bưu kiện của mình)"]
    B --> E{"Thiết kế phạm vi & luồng hỏi thêm biến ra sao?"}
    C --> E
    D --> E
```

Mỗi nhóm có nhu cầu và ranh giới bảo mật riêng: `Chủ shop mới` gửi thùng xốp cồng kềnh thường chưa quen trọng lượng quy đổi thể tích và hay quên báo kích thước hộp; `Đối tác VIP` cần thông tin súc tích về giờ cắt tuyến và lịch đối soát COD; còn `Người nhận cuối` chỉ được tra hành trình vận đơn chứ không được xem biểu phí chiết khấu hợp đồng của chủ shop. Vậy một `Intern` hay `Junior` cần thiết kế phạm vi và luồng hội thoại ra sao trước khi cấu hình Chatbot?

*Ghi chú: SwiftPost và bộ dữ liệu trong Session 06 là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Ba bước thiết kế nghiệp vụ và luồng hội thoại cho AI Chatbot

Theo phương pháp thiết kế hướng người dùng của Cooper et al. (2014) và Norman (2013), một sản phẩm tương tác đáng tin cậy luôn bắt đầu từ bản đặc tả rõ người dùng, rõ biên giới thẩm quyền và rõ kịch bản xử lý ngoại lệ.

### 3.1. Xác định mục tiêu vận hành và phân hóa theo nhóm người dùng

Mục tiêu của Chatbot cần được đặt cụ thể, đo kiểm được thay vì ghi chung chung *"hỗ trợ mọi thắc mắc của khách"*. Ví dụ tại SwiftPost, mục tiêu giai đoạn 1 là giải đáp tự động chính xác các câu hỏi tra cứu biểu phí tiêu chuẩn, quy định đóng gói và lịch đối soát COD cố định, đồng thời thu thập đủ thông tin ban đầu cho các phiếu chuyển tiếp khiếu nại.

Trên nền mục tiêu đó, ngôn ngữ phản hồi cần thích ứng với từng nhóm người dùng thống nhất:

<div class="overflow-x-auto">

| Nhóm người dùng chuẩn | Đặc điểm & Nhu cầu trọng tâm | Quy tắc thiết kế phản hồi & Bảo mật thông tin |
| :--- | :--- | :--- |
| **1. `Chủ shop mới`** | Lần đầu gửi hàng, chưa quen thuật ngữ cước thể tích hay quy định bọc chống sốc. | Giải thích từng bước ngắn gọn, tránh viết tắt chuyên ngành, hướng dẫn rõ thông số cần chuẩn bị trước khi tạo đơn. |
| **2. `Đối tác VIP`** | Sản lượng lớn, hỏi thẳng về khung thời gian toàn trình (`SLA`) và lịch phiên đối soát COD. | Trình bày súc tích dạng gạch đầu dòng số liệu; khi có yêu cầu đàm phán chiết khấu riêng thì chuyển đầu mối Quản lý tài khoản (`AM`). |
| **3. `Người nhận cuối`** | Người mua hàng tra cứu kiện hàng đang ở đâu hoặc hỏi thủ tục đồng kiểm khi nhận. | Hướng dẫn quy định giao phát tiêu chuẩn; **không tiết lộ hợp đồng chiết khấu hay số dư ví COD của chủ shop gửi hàng**. |

</div>

### 3.2. Thiết lập ranh giới `In-Scope` (Trong phạm vi) và `Out-of-Scope` (Ngoài phạm vi)

Bảng phân định phạm vi là "bản vẽ ranh giới" giúp người viết cấu hình ở Bài học 3 không bỏ sót chốt chặn an toàn:
- **Trong phạm vi tự động hóa (`In-Scope`):** (1) Tra cứu mức cước niêm yết và khoảng thời gian giao hàng dự kiến (`SLA`, ví dụ *Nội vùng `1–2 ngày làm việc`*, *Liên miền `3–4 ngày làm việc`*) từ bảng giá chuẩn; (2) Giải thích quy cách đóng gói hàng dễ vỡ, chất lỏng và danh mục hàng cấm bay; (3) Cung cấp lịch chuyển tiền đối soát COD định kỳ theo quy chế chung.
- **Ngoài phạm vi tự động hóa (`Out-of-Scope` — Bắt buộc chuyển nhân sự):** (1) Phê duyệt hoặc cam kết số tiền bồi thường hư hỏng, thất lạc kiện hàng; (2) Tra cứu số dư tài khoản nội bộ hoặc sửa số điện thoại, địa chỉ người nhận trên vận đơn đang chạy; (3) Đàm phán chính sách giá hợp đồng B2B đặc thù hoặc xử lý tranh chấp gay gắt.

### 3.3. Thiết kế luồng hỏi bù thông số và nguyên tắc tra bảng tính sẵn trên Google Sheets

Một lỗi thiết kế rất phổ biến đã được cảnh báo ở Session 04 là giao cho LLM tự nhẩm phép tính số học `(Dài × Rộng × Cao) / 6000` ngay trong cuộc hội thoại — mô hình ngôn ngữ sinh chữ theo xác suất nên rất dễ nhân nhầm hoặc so sánh lệch giữa cân nặng thực tế với cân nặng thể tích.

Trong kiến trúc thiết kế chuẩn mực tại doanh nghiệp:
- **Phép tính số học do bảng tính / hệ thống đảm nhận:** Công thức `MAX(Cân_nặng_thực, Dài*Rộng*Cao/6000)` được tính sẵn thành cột chuẩn (`Sheets_Chargeable_Weight_Kg` trong `swiftpost_shipping_tariff_and_sla_rules.csv` trên Google Sheets). Chatbot chỉ **hỏi đủ biến để tra đúng dòng nấc cân tính sẵn**, hoặc hướng dẫn chủ shop nhập 3 chiều vào ô tính cước trên ứng dụng khi kích thước lẻ ngoài bảng mẫu.
- **Ba nhánh hội thoại cốt lõi:** (1) *Đủ thông số (`Happy Path`):* Tra dòng bảng giá tính sẵn, báo cước kèm khoảng thời gian dự kiến (*"3–4 ngày làm việc, trừ Chủ nhật/ngày lễ"*, không hứa cứng giờ giao tuyệt đối); (2) *Khuyết thông số (`Missing-Slot`):* Dừng lại hỏi tối đa 2 câu ngắn để thu đủ tuyến gửi và quy cách kiện; (3) *Vượt quyền (`Escalation`):* Chia sẻ sự cố, ghi mã đơn và xuất phiếu chuyển chuyên viên khiếu nại.

```mermaid
flowchart TD
    U["Tin nhắn từ Chủ shop mới / Đối tác VIP / Người nhận cuối"] --> G1{"Thuộc In-Scope hay Out-of-Scope?"}
    G1 -->|"Out-of-Scope (Đền bù, Sửa đơn, Đàm phán giá)"| E["Chuyển chuyên viên + Tóm tắt 4 dòng"]
    G1 -->|"In-Scope (Biểu phí, Quy cách gói, Lịch COD)"| G2{"Đã đủ Tuyến gửi & Nấc cân/Kích thước?"}
    G2 -->|"Chưa đủ"| M["Hỏi làm rõ thông số còn thiếu (không tự đoán)"]
    G2 -->|"Đã đủ"| L["Tra bảng nấc cân & SLA đã tính sẵn trên Sheets/KB"]
```

## 4. Vận dụng bản thiết kế luồng hội thoại cho dịch vụ giao vận tại SwiftPost

Áp dụng bản thiết kế 3 bước lên tệp `swiftpost_merchant_support_logs.csv` và `swiftpost_shipping_tariff_and_sla_rules.csv`, nhóm `Business Analyst Intern` tại SwiftPost tháo gỡ gọn các ca từng làm hỏng trải nghiệm trước đây:
- Với ca **`SWP_LOG_002`** của một `Chủ shop mới` hỏi gửi kiện hộp đèn trang trí nhẹ `1,5 kg` từ TP.HCM đi Hà Nội nhưng đóng trong thùng kích thước chuẩn `50×40×30 cm`, thay vì để AI tự nhân chia nhẩm dễ sai, bot đối chiếu trực tiếp dòng kích thước tiêu chuẩn đã tính sẵn trong bảng quy chiếu (`Sheets_Chargeable_Weight_Kg = 10,0 kg`, thuộc nấc cước Liên miền `10 kg`) và giải thích dễ hiểu quy tắc so sánh giữa cân thực với kích thước hộp kèm khoảng thời gian dự kiến `3–4 ngày làm việc`.
- Với các tin nhắn từ nhóm **`Người nhận cuối`** hỏi vì sao đơn hàng trễ hẹn và yêu cầu xem phí ship chủ shop đã trả, luồng phân vai bảo mật giữ đúng ranh giới: hướng dẫn cách kiểm tra hành trình giao phát và hỗ trợ kết nối tổng đài tra bưu tá, đồng thời bảo mật tuyệt đối thông tin biểu phí hợp đồng của đối tác gửi hàng.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Ba chân dung thống nhất</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Phân hóa rõ giọng văn và quyền xem thông tin cho Chủ shop mới, Đối tác VIP và Người nhận cuối.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Bản đồ In/Out-of-Scope</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tự động hóa tra cứu bảng giá, quy cách đóng gói, lịch COD chung; chuyển người thật mọi ca bồi thường, sửa đơn, đàm phán riêng.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Tra bảng Sheets tính sẵn</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Không để LLM tự tính nhẩm D×R×C/6000; dùng bảng nấc cân đã tính sẵn trên Sheets và hỏi bù biến khi khách cung cấp thiếu.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi thiết kế kịch bản nghiệp vụ cho Chatbot, người mới thường mắc lỗi sai phổ biến:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Đặt hai ba tên gọi khác nhau cho cùng một nhóm khách hàng trong các tài liệu thiết kế làm quy tắc phân nhánh bị lệch, giao công thức nhân chia thể tích cho LLM tự tính nhẩm, hoặc để bot cam kết giờ giao hàng tuyệt đối ('chắc chắn 9h sáng mai nhận được') bất chấp rủi ro thời tiết, kẹt tuyến.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để bản thiết kế Chatbot chặt chẽ và khớp nối mượt với bước cấu hình kỹ thuật, cách khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Chuẩn hóa thống nhất danh mục nhãn nhóm người dùng ngay từ đầu (Chủ shop mới, Đối tác VIP, Người nhận cuối), tiền xử lý mọi công thức số học thành bảng tra cứu chuẩn trên Google Sheets, và luôn diễn đạt thời gian toàn trình dưới dạng khoảng dự kiến kèm điều kiện ngoại cảnh.</p>
</div>

## 7. Tài liệu tham khảo

1. Cooper, A., Reimann, R., Cronin, D., & Noessel, C. (2014). *About Face: The Essentials of Interaction Design* (4th ed.). Wiley.
2. McTear, M. (2021). *Conversational AI: Dialogue Systems, Conversational Agents, and Chatbots*. Morgan & Claypool Publishers.
3. Norman, D. (2013). *The Design of Everyday Things* (Revised & expanded ed.). Basic Books.
4. Shneiderman, B. (2022). *Human-Centered AI*. Oxford University Press.

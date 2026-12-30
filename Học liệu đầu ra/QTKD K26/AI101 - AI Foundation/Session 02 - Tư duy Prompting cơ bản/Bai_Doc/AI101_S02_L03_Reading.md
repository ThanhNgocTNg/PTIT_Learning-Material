# Lesson 3: Tư duy chuyển đổi yêu cầu nghiệp vụ thành Prompt

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Áp dụng <dfn title="Cách tiếp cận bắt đầu từ việc xác định rõ sản phẩm đầu ra cuối cùng, người nhận, lời kêu gọi hành động (CTA) và tiêu chí nghiệm thu trước khi chọn dữ liệu đưa vào câu lệnh.">Tư duy ngược từ kết quả đầu ra (Outcome-Backward Thinking)</dfn> để làm rõ đích đến của một yêu cầu công việc thực tế.
- Bóc tách ba lớp thông tin đầu vào cần nạp cho AI gồm: dữ liệu biến thiên của ca việc, quy tắc nghiệp vụ rẽ nhánh (`Nếu – Thì`) và chuẩn mực kênh giao tiếp.
- Thiết kế và kiểm thử <dfn title="Khung câu lệnh chuẩn hóa giữ cố định phần quy chế và định dạng, đồng thời đặt các thông số thay đổi theo từng ca việc thành biến giữ chỗ như [SỐ_NGÀY_MUA] để tái sử dụng nhanh.">Mẫu câu lệnh tham số hóa (Prompt Template)</dfn> trên cả tình huống chuẩn lẫn tình huống biên.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Ở Bài học 2, bạn đã nắm vững 5 thành phần RCTCO. Tuy nhiên ngoài thực tế thực tập, anh chị hướng dẫn sẽ không giao việc sẵn thành 5 mục mà thường chuyển tiếp một tin nhắn dài của khách kèm lời nhắn 'Em kiểm tra quy định rồi soạn phản hồi giúp anh nhé'. Bài học 3 hướng dẫn bạn chuyển hóa yêu cầu công việc đời thường thành mẫu câu lệnh tham số hóa dùng chung cho cả nhóm.</p>
</div>

## 2. UrbanMate và bài toán đóng gói quy tắc rẽ nhánh thành mẫu câu lệnh dùng chung

Khi áp dụng khung RCTCO cho 120 yêu cầu trong tệp `urbanmate_customer_requests_raw.csv` và sổ tay `urbanmate_messy_ops_policy_notes.md`, nhóm `CSKH Intern` tại **UrbanMate** nhận thấy nếu mỗi đơn hàng lại gõ tay từ đầu cả 5 khối RCTCO thì vẫn mất 8–10 phút/ca, trong khi các yêu cầu lặp lại theo nhóm nhưng rẽ nhánh kết quả rất chặt theo số ngày trên CRM.

```mermaid
flowchart TD
    A["Yêu cầu đổi cỡ / đăng ký hóa đơn GTGT trên CRM UrbanMate"] --> B{"Đối chiếu số ngày với quy định nội bộ giả định"}
    B -->|"Đơn đổi áo 28 ngày (UBM_REQ_021 <= 60 ngày)"| C["Đủ điều kiện đổi mới tận nơi miễn phí 2 chiều"]
    B -->|"Đơn đổi áo 75 ngày (UBM_REQ_016 > 60 ngày)"| D["Quá hạn 60 ngày - Từ chối lịch sự, không hứa voucher ảo"]
    B -->|"Đăng ký hóa đơn GTGT đơn sàn (UBM_REQ_005, 010)"| E["Xét mốc 7 ngày khóa sổ đối soát đơn sàn nội bộ UrbanMate"]
```

Chẳng hạn, cùng hỏi đổi cỡ *Áo Thun ActiveCool* trên `Facebook Inbox`, ca `UBM_REQ_021` (**28 ngày**) đủ điều kiện đổi tận nơi miễn phí, còn ca `UBM_REQ_016` (**75 ngày**) đã quá hạn 60 ngày nên phải từ chối lịch sự. Tương tự, với yêu cầu bổ sung thông tin xuất hóa đơn GTGT cho đơn lẻ mua qua `TikTok Shop`, quy định đối soát kế toán nội bộ giả định của UrbanMate tiếp nhận đăng ký tự động trong **07 ngày kể từ ngày đơn giao thành công** (`UBM_REQ_005` ở ngày thứ 6 hợp lệ, còn `UBM_REQ_010` ở ngày thứ 11 đã khóa kỳ đối soát tự động). Làm thế nào để một `Intern` đóng gói các quy tắc rẽ nhánh này thành một mẫu Prompt dùng lại nhiều lần mà vẫn xử lý chuẩn cả ca hợp lệ lẫn ca sát biên?

*Ghi chú: UrbanMate, hạn đổi trả 60 ngày và mốc 7 ngày đối soát hóa đơn đơn sàn nội bộ trên đây đều là tình huống và dữ liệu giả định phục vụ mục đích học tập (không phải thời hạn kê khai của pháp luật thuế).*

## 3. Phương pháp chuyển đổi yêu cầu thực tế thành mẫu câu lệnh tham số hóa

Trước một yêu cầu công việc chứa nhiều chi tiết rời rạc, người thiết kế câu lệnh hiệu quả không bắt đầu bằng việc gõ ngay chữ *"Bạn là..."*, mà đi ngược từ sản phẩm nghiệm thu cuối cùng quay về nguyên liệu đầu vào.

### 3.1. Xác định mục tiêu đầu ra: Lời kêu gọi hành động (`CTA`) và Tiêu chí nghiệm thu

Bước khởi đầu của **Tư duy ngược từ đầu ra (*Outcome-Backward Thinking*)** là chốt rõ hai yếu tố quyết định tính sử dụng thực tế của văn bản:
- **Người tiếp nhận và <dfn title="Câu hướng dẫn hành động tiếp theo cụ thể, dễ thực hiện đặt ở cuối phản hồi giúp người đọc biết ngay bước kế tiếp cần làm gì.">Lời kêu gọi hành động (CTA - Call to Action)</dfn>:** Mỗi nhánh kết quả đòi hỏi một CTA hoàn toàn khác nhau. Với đơn đủ điều kiện đổi cỡ (`<= 60 ngày`), CTA phải là *"Nhờ bạn nhắn lại chiều cao, cân nặng để chọn size mới và xác nhận địa chỉ để UrbanMate đặt lịch bưu tá thu đổi"*; nhưng với đơn đã quá hạn (`75 ngày`), CTA không được hỏi địa chỉ lấy hàng đổi mà chuyển thành *"Nếu bạn cần gợi ý cách bảo quản vải hoặc chọn phom cho đợt mua tới, bạn nhắn mình hỗ trợ ngay nhé"*.
- **Thiết lập <dfn title="Bộ điều kiện kiểm tra định lượng và định tính về độ chính xác chính sách, tính đầy đủ, giọng văn và độ dài mà sản phẩm phải đạt trước khi gửi đi.">Tiêu chí nghiệm thu (Acceptance Criteria)</dfn>:** Liệt kê trước 3–4 tiêu chí "Đạt" của đầu ra. Ví dụ với kênh chat tại UrbanMate: (1) kết luận đúng nhánh *Đủ điều kiện* hay *Quá hạn* theo số ngày nhận hàng; (2) không hứa tặng voucher hay hoàn tiền ngoài quy chế; (3) có câu CTA khớp đúng nhánh kết luận; và (4) tổng độ dài **không vượt quá 90 từ**. Bộ tiêu chí nghiệm thu này sẽ chuyển thẳng thành khối `Constraints` và `Output Format` của mẫu câu lệnh.

### 3.2. Bóc tách ba lớp thông tin đầu vào cần cung cấp cho AI

Sau khi chốt tiêu chí đầu ra, bạn tách yêu cầu công việc thành ba lớp thông tin có tần suất thay đổi khác nhau:

<div class="overflow-x-auto">

| Lớp thông tin đầu vào | Bản chất & Tần suất biến đổi | Minh họa thực tế tại UrbanMate |
| :--- | :--- | :--- |
| **Lớp 1: Dữ liệu ca việc (`Case Data`)** | Thông số riêng thay đổi theo từng đơn hàng cụ thể (đã khử PII). | Kênh `Facebook Inbox`, mặt hàng `Áo Thun ActiveCool`, tình trạng `Chưa giặt, nguyên tem`, số ngày nhận `28 ngày` (hoặc `75 ngày`). |
| **Lớp 2: Quy tắc nghiệp vụ (`Business Rules`)** | Điều kiện logic `Nếu – Thì` cố định theo quy chế hiện hành của đơn vị. | *Đổi trả:* `<= 60 ngày` (đồ lót phải chưa bóc hộp) -> đổi tận nơi miễn phí; `> 60 ngày` -> từ chối lịch sự. *Đối soát hóa đơn nội bộ:* `<= 7 ngày` từ lúc giao thành công -> gửi biểu mẫu mã số thuế; `> 7 ngày` -> báo đã khóa kỳ đối soát sàn tự động và hướng dẫn liên hệ hộp thư Kế toán. |
| **Lớp 3: Chuẩn thương hiệu & Kênh (`Channel Standards`)** | Quy ước cố định về ngôi xưng, thái độ và trần độ dài từng kênh. | Xưng `UrbanMate – bạn`; 4 kênh chat **tối đa 90 từ** chia 3 đoạn ngắn; kênh `Email CSKH` dài **130 – 170 từ** kèm dòng tiêu đề. |

</div>

### 3.3. Thiết kế Biến giữ chỗ (`Variable Placeholders`) và kiểm thử Tình huống biên (`Edge Cases`)

Vì Lớp 2 và Lớp 3 giữ nguyên qua hàng trăm đơn hàng, người thiết kế tách riêng Lớp 1 thành các **<dfn title="Các nhãn viết in hoa đặt trong ngoặc vuông như [KÊNH_LIÊN_HỆ], [SỐ_NGÀY_NHẬN_HÀNG] đánh dấu vị trí cần điền thông số mới ở mỗi lần tái sử dụng mẫu câu lệnh.">Biến giữ chỗ (Variable Placeholders)</dfn>**:
- **Gom biến lên đầu biểu mẫu:** Đặt toàn bộ biến (`[KÊNH_LIÊN_HỆ]`, `[TÊN_SẢN_PHẨM]`, `[TÌNH_TRẠNG_HÀNG]`, `[SỐ_NGÀY_NHẬN_HÀNG]`, `[TIN_NHẮN_KHÁCH]`) thành một khối `THÔNG TIN CA VIỆC` ngay đầu câu lệnh. Khi tái sử dụng, nhân sự chỉ cần điền 5 dòng đầu và nhấn `Ctrl + F` tìm ký tự `[` để chắc chắn không còn biến nào bỏ sót.
- **Kiểm thử bắt buộc trên <dfn title="Các trường hợp nằm sát ngưỡng giới hạn chính sách như ngày thứ 60, ngày thứ 61, mặt hàng nhạy cảm đã mở hộp hoặc ca việc bị thiếu thông tin ngày mua.">Tình huống biên (Edge Cases)</dfn>:** Trước khi đưa mẫu Prompt vào sổ tay nhóm, cần mở các phiên `+ New chat` độc lập để thử ít nhất ba dạng ca biên: (1) *ca sát ngưỡng thời gian* (`60 ngày` hợp lệ đối chiếu với `61` hoặc `75 ngày` quá hạn); (2) *ca điều kiện loại trừ sản phẩm* (`Quần Lót Nam Modal` mới `10 ngày` nhưng khách ghi *"đã mặc thử"* phải từ chối theo quy định vệ sinh); và (3) *ca khuyết dữ kiện* (`[SỐ_NGÀY_NHẬN_HÀNG] = Chưa rõ` phải hướng dẫn hỏi lại mã đơn hàng thay vì tự đoán còn hạn).

```mermaid
flowchart LR
    A["1. Chốt CTA & Tiêu chí nghiệm thu"] --> B["2. Tách 3 lớp thông tin (Ca việc / Quy tắc / Chuẩn kênh)"]
    B --> C["3. Gom Lớp 1 thành các [BIẾN_GIỮ_CHỖ] đầu mẫu"]
    C --> D["4. Kiểm thử đối xứng Ca chuẩn + Ca biên trên phiên chat mới"]
```

## 4. Đóng gói mẫu Prompt đổi trả & đối soát hóa đơn nội bộ tại UrbanMate

Áp dụng kiến trúc 3 lớp và biến giữ chỗ trên tệp `urbanmate_customer_requests_raw.csv`, bạn `Operations Intern` tại UrbanMate xây dựng hai mẫu câu lệnh chuẩn cho nhóm trực ca:
- **Mẫu đổi trả 60 ngày:** Điền ca **`UBM_REQ_021`** (`Facebook Inbox`, `Áo Thun ActiveCool`, `28 ngày`), Gemini chọn đúng nhánh hợp lệ, xuất tin nhắn **82 từ** (`<= 90 từ`) kèm CTA xin số đo và địa chỉ thu đổi (`8,8/10`). Mở `+ New chat` điền sang ca quá hạn **`UBM_REQ_016`** (`75 ngày`), mẫu tự chuyển sang nhánh từ chối lịch sự, giải thích rõ mốc 60 ngày và không hứa voucher ảo (`9,3/10`).
- **Mẫu tiếp nhận hóa đơn GTGT đơn sàn:** Ghi rõ đây là quy trình khóa sổ đối soát nội bộ 7 ngày của UrbanMate, xử lý chính xác cả ca hợp lệ `UBM_REQ_005` (`6 ngày`, gửi biểu mẫu điền mã số thuế) lẫn ca quá hạn đối soát tự động `UBM_REQ_010` (`11 ngày`, hướng dẫn gửi mã đơn về bộ phận Kế toán hỗ trợ tra cứu riêng).

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Đi ngược từ đầu ra</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chốt rõ đối tượng nhận, lời kêu gọi hành động (CTA) phù hợp từng nhánh và danh sách tiêu chí nghiệm thu trước khi viết lệnh.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Kiến trúc 3 lớp thông tin</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tách riêng Dữ liệu ca việc biến thiên (Lớp 1) khỏi Quy tắc Nếu - Thì (Lớp 2) và Chuẩn giọng văn - độ dài kênh (Lớp 3).</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Tham số hóa & Kiểm thử biên</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Đặt [BIẾN_GIỮ_CHỖ] ở đầu biểu mẫu và luôn kiểm thử đối xứng trên ca chuẩn, ca sát ngưỡng quá hạn và ca thiếu dữ kiện.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi thiết kế mẫu câu lệnh tham số hóa dùng chung cho nhóm, cần tránh lỗi thường gặp:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Đặt các biến [TÊN_SẢN_PHẨM], [SỐ_NGÀY] rải rác khắp đoạn văn dài khiến người dùng sau quên thay thế dẫn tới gửi nhầm thông tin đơn cũ cho khách mới; hoặc diễn đạt quy trình đối soát nội bộ 7 ngày của công ty thành 'quy định của Luật Thuế' gây hiểu sai pháp luật.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để vận hành thư viện Prompt Template an toàn và chuẩn xác, cách khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Gom toàn bộ biến giữ chỗ lên khung thông tin đầu câu lệnh, tập thói quen bấm Ctrl + F tìm dấu ngoặc vuông '[' trước mỗi lần gửi, mở + New chat riêng khi kiểm thử các ca biên đối lập, và luôn ghi rõ nguồn gốc quy định là chính sách vận hành nội bộ của đơn vị.</p>
</div>

## 7. Tài liệu tham khảo

1. Davenport, T. H., & Mittal, N. (2023). *All-in on AI: How Smart Companies Win Big with Artificial Intelligence*. Harvard Business Review Press.
2. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
3. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.

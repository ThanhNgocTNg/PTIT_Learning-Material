# Lesson 2: Cấu trúc của một Prompt hiệu quả

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích được vai trò riêng biệt và sự phối hợp giữa năm thành phần trong khung thiết kế câu lệnh <dfn title="Khung thiết kế câu lệnh gồm 5 thành phần tuần tự: Role (Vai trò), Context (Bối cảnh), Task (Nhiệm vụ), Constraints (Ràng buộc) và Output Format (Định dạng đầu ra).">RCTCO</dfn>.
- Soạn thảo được câu lệnh hoàn chỉnh có Vai trò phù hợp, Bối cảnh bọc bằng dấu phân tách dữ liệu, Nhiệm vụ mở đầu bằng động từ hành động cụ thể, Ràng buộc định lượng và Định dạng đầu ra rõ ràng.
- Thao tác thành thạo kỹ thuật tách khối lệnh (`Shift + Enter`) và chỉnh sửa trực tiếp câu lệnh gốc (`Edit`) trên giao diện Google Gemini.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Bài học 1 đã chỉ ra 5 lỗi giao tiếp khiến điểm phản hồi tự phát tại UrbanMate chỉ đạt 4,20/10. Để một bạn Intern không phải nhớ rời rạc từng lỗi cần tránh trong ca trực bận rộn, Bài học 2 trang bị khung 5 thành phần RCTCO — hoạt động như một bảng kiểm trực quan giúp khóa chặt cả nội dung chính sách lẫn hình thức trình bày ngay từ lượt gửi đầu tiên.</p>
</div>

## 2. UrbanMate và bài toán đồng bộ chất lượng phản hồi giữa các ca trực đa kênh

Sau đợt rà soát tuần đầu tại thương hiệu thời trang giả định **UrbanMate**, nhóm `QA Junior` nhận thấy lời dặn chung chung *"các bạn nhớ viết prompt kỹ hơn"* không giải quyết được sự chênh lệch chất lượng giữa các ca trực. Đội ngũ `CSKH Intern` luân phiên trực trên 5 kênh có quy chuẩn hiển thị khác hẳn nhau: 4 kênh nhắn tin nhanh (`Facebook Inbox`, `Zalo OA`, `Shopee Chat`, `TikTok Shop`) yêu cầu phản hồi **tối đa 90 từ** để khách đọc trọn trên màn hình điện thoại, còn kênh `Email CSKH` lại cần thư đầy đủ **130 – 170 từ** kèm dòng tiêu đề mã đơn.

```mermaid
flowchart LR
    A["Đội ngũ CSKH Intern trực luân phiên 5 kênh"] --> B["Mỗi cá nhân viết câu lệnh theo thói quen riêng"]
    B --> C["Người quên trần 90 từ kênh chat, người quên hạn đổi 60 ngày"]
    C --> D["Phản hồi thiếu đồng bộ và tốn nhiều lượt biên tập lại"]
```

Khi thiếu một cấu trúc chuẩn, người nhớ gán vai trò lại quên đính kèm hạn đổi 60 ngày, người nhớ chính sách lại quên khóa trần 90 từ cho kênh chat. Vậy một câu lệnh nghiệp vụ hiệu quả cần được lắp ghép từ những khối thành phần nào để mọi thành viên trong nhóm đều tạo ra đầu ra chuẩn xác và nhất quán?

*Ghi chú: UrbanMate và bộ dữ liệu thực hành trong Session 02 là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Khung thiết kế câu lệnh 5 thành phần RCTCO và kỹ thuật thao tác trên Gemini

Một câu lệnh tốt không cần lời lẽ cầu kỳ mà cần cung cấp đủ năm mảnh ghép thông tin giúp mô hình xác định rõ góc nhìn giao tiếp, dữ liệu ca việc, hành động cần thực thi, giới hạn chính sách và khuôn mẫu xuất kết quả.

### 3.1. Vai trò (`Role`) và Bối cảnh (`Context`)

- **<dfn title="Thành phần xác định vị trí công việc, lĩnh vực chuyên môn và thái độ giao tiếp mà người dùng muốn mô hình AI thể hiện khi soạn thảo.">Vai trò (Role)</dfn>:** Thiết lập hệ quy chiếu về ngôn từ, ngôi xưng và phong cách phù hợp đối tượng người đọc (ví dụ: *"Bạn là nhân viên hỗ trợ khách hàng của thương hiệu thời trang trực tuyến UrbanMate, giọng văn lịch sự, rõ ràng và cầu thị"*).
- **<dfn title="Thành phần cung cấp thông số tình huống cụ thể, kênh tiếp nhận và dữ liệu đầu vào đã khử PII của ca việc đang xử lý.">Bối cảnh (Context)</dfn>:** Nêu các dữ kiện thực tế của ca việc (kênh liên hệ, tên sản phẩm, số ngày từ lúc nhận hàng, nội dung khách nhắn). Khi dán văn bản thô của khách vào phần Context, bạn nên bọc dữ liệu trong **<dfn title="Cặp ký hiệu đánh dấu ranh giới như thẻ <data>...</data> hoặc cặp ba dấu nháy đơn '''...''' giúp mô hình phân biệt rạch ròi đâu là chỉ dẫn của bạn và đâu là dữ liệu cần xử lý.">Dấu phân tách dữ liệu (Delimiters)</dfn>** như `<data>...</data>`. Thao tác này ngăn mô hình hiểu nhầm các câu cảm thán hoặc yêu cầu bức xúc bên trong tin nhắn của khách thành mệnh lệnh điều khiển hệ thống.

### 3.2. Nhiệm vụ (`Task`)

**<dfn title="Mệnh lệnh cốt lõi chỉ rõ hành động cụ thể mà mô hình AI phải thực hiện trên dữ liệu bối cảnh để tạo ra sản phẩm mong muốn.">Nhiệm vụ (Task)</dfn>** trả lời trực diện câu hỏi *"Cần AI thực hiện hành động gì?"*. Sinh viên nên mở đầu Task bằng các **động từ hành động rõ nghĩa, kiểm đếm được** như: *Soạn thảo*, *Tóm tắt*, *Trích xuất*, *Phân loại*, *Đối chiếu*, *Chuyển đổi*.

Thay vì viết mơ hồ *"Hãy hỗ trợ khách hàng ca này"*, một câu Task chuẩn sẽ tách rõ các ý cần thực hiện: *"Soạn tin nhắn phản hồi khách hàng gồm: (1) xin lỗi về sự cố bung chỉ gấu áo, (2) xác nhận đơn hàng 28 ngày đủ điều kiện đổi mới tận nơi miễn phí hai chiều, và (3) hỏi khung giờ thuận tiện để bưu tá giao áo mới kết hợp thu hồi áo lỗi"*.

### 3.3. Yêu cầu & Ràng buộc (`Constraints`) và Định dạng đầu ra (`Output Format`)

- **<dfn title="Các quy định giới hạn về nguồn dữ liệu được phép dùng, điều khoản chính sách áp dụng, trần số từ và các cam kết bị cấm.">Ràng buộc (Constraints)</dfn>:** Khóa chặt ranh giới an toàn và độ dài định lượng (ví dụ: *Chỉ áp dụng quy chế đổi trả 60 ngày của UrbanMate; không tự hứa tặng mã giảm giá tiền mặt ngoài quy định; độ dài tối đa 90 từ với kênh chat hoặc 130–170 từ với Email CSKH*).
- **<dfn title="Quy định tường minh về cấu trúc bố cục kết quả trả về như bảng Markdown đặt sẵn tên cột, danh sách đánh số hoặc tin nhắn 3 đoạn.">Định dạng đầu ra (Output Format)</dfn>:** Quy định rõ bố cục kết quả để người dùng sao chép gửi ngay hoặc nhấn `Export to Sheets` mà không mất công chỉnh sửa lại hình thức.

<div class="overflow-x-auto">

| Thành phần RCTCO | Câu hỏi tự kiểm tra | Ví dụ áp dụng chuẩn tại UrbanMate |
| :--- | :--- | :--- |
| **1. Role (Vai trò)** | AI giao tiếp ở vị trí nào, giọng điệu gì? | *"Bạn là nhân viên CSKH thương hiệu thời trang trực tuyến UrbanMate, giọng văn lịch sự, cầu thị."* |
| **2. Context (Bối cảnh)** | Kênh nào, mặt hàng gì, mua bao lâu, khách nhắn gì? | *"Khách nhắn Zalo OA về đơn Quần Short Thể Thao đặt 5 ngày trước bị giao trễ 2 ngày, nội dung đặt trong thẻ `<data>`."* |
| **3. Task (Nhiệm vụ)** | Cần thực hiện chính xác những hành động nào? | *"Soạn tin nhắn xin lỗi sự chậm trễ, báo đang giục đối tác vận chuyển phát gấp và đưa 2 phương án hỗ trợ."* |
| **4. Constraints (Ràng buộc)** | Quy chế nào áp dụng, cấm hứa gì, tối đa bao nhiêu từ? | *"Xưng UrbanMate – bạn; không cam kết voucher tiền mặt ngoài quy chế; độ dài tối đa 90 từ."* |
| **5. Output Format (Định dạng)** | Trình bày mấy đoạn hoặc bảng gồm mấy cột? | *"Chia thành 3 đoạn ngắn trên điện thoại: (1) Xin lỗi & hiện trạng - (2) Hướng xử lý - (3) Câu hỏi xác nhận."* |

</div>

```mermaid
flowchart LR
    R["1. Role: Góc nhìn & giọng văn"] --> C["2. Context: Dữ kiện bọc trong thẻ <data>"]
    C --> T["3. Task: Động từ hành động rõ nghĩa"]
    T --> K["4. Constraints: Chính sách & trần số từ"]
    K --> O["5. Output Format: Bố cục dùng được ngay"]
```

### 3.4. Quy trình 3 bước lắp ráp và chỉnh sửa câu lệnh RCTCO trên Google Gemini

1. **Bước 1 – Tách 5 khối nhãn bằng `Shift + Enter`:** Mở `+ New chat`, gõ 5 nhãn `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng đầu ra]` bằng tổ hợp `Shift + Enter` để xuống dòng sạch sẽ mà không bị gửi lệnh sớm.
2. **Bước 2 – Bọc dữ liệu vào `<data>...</data>` và kiểm tra khớp nối:** Đặt văn bản đã khử PII vào thẻ `<data>`, kiểm tra chắc chắn số ý ở `[Nhiệm vụ]` phù hợp với trần số từ ở `[Ràng buộc]`.
3. **Bước 3 – Sửa trực tiếp tại gốc bằng nút `Edit` (biểu tượng cây bút):** Nếu bản nháp đầu thiếu một ràng buộc nhỏ, hãy bấm biểu tượng **cây bút (`Edit`)** ngay trên câu lệnh gốc để bổ sung điều kiện và nhấn **`Update`**. Cách này giữ luồng hội thoại gọn sạch và tạo ra một câu lệnh hoàn chỉnh để lưu vào sổ tay nhóm.

## 4. Vận dụng khung RCTCO nâng điểm chất lượng từ 4,20 lên 8,93 tại UrbanMate

Áp dụng khung 5 thành phần RCTCO trên tệp `urbanmate_customer_requests_raw.csv`, hiệu quả cải thiện thể hiện rõ ngay tại ca **`UBM_REQ_004`** (*kênh `Email CSKH`, khách báo Áo Thun ActiveCool nhận 28 ngày bị bung chỉ gấu áo 3cm*). Với câu lệnh thô ban đầu (*"Viết email trả lời khách phàn nàn áo bung chỉ"*), bản nháp chỉ đạt **3,5/10 điểm** do AI bảo khách tự mang áo ra cửa hàng — trái hẳn mô hình thuần trực tuyến D2C của UrbanMate.

Khi bạn `CSKH Intern` viết lại đầy đủ 5 khối RCTCO — nạp rõ mốc `28 ngày <= 60 ngày` được đổi mới tận nơi miễn phí hai chiều, cấm hứa thẻ quà tặng ngoài quy chế và khóa bố cục Email 4 phần dài **130 – 170 từ** (hoặc khóa trần **tối đa 90 từ** khi xử lý các ca kênh chat như `UBM_REQ_002` trên `Zalo OA`) — điểm chất lượng ca `UBM_REQ_004` tăng vọt lên **8,8/10 điểm**. Trên toàn bộ 120 bản ghi kiểm thử tại UrbanMate, điểm trung bình tăng từ **4,20/10 lên 8,93/10 điểm**.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Khung 5 mảnh ghép RCTCO</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Role định hình giọng văn; Context nạp dữ kiện; Task giao hành động; Constraints khóa chính sách/độ dài; Output Format chốt bố cục.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Tách chỉ dẫn và dữ liệu</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Luôn bọc tin nhắn khách hàng hoặc văn bản thô trong cặp thẻ <data>...</data> để tránh nhiễu mệnh lệnh.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Sửa tại gốc bằng nút Edit</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Dùng Shift + Enter chia 5 khối trực quan và bấm Edit cập nhật câu lệnh gốc để lưu được bản chuẩn dùng lâu dài.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi mới áp dụng khung RCTCO, sinh viên thường gặp lỗi sai phổ biến:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Viết phần Role rất kêu ('Bạn là chuyên gia CSKH 10 năm kinh nghiệm') nhưng lại bỏ trống phần Constraints, lầm tưởng AI gán vai chuyên gia sẽ tự biết chính sách đổi hàng 60 ngày của công ty; hoặc dùng các từ định tính mơ hồ như 'viết ngắn gọn thôi' khiến mỗi lần chạy ra một độ dài khác nhau.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để khung RCTCO phát huy tối đa hiệu lực kiểm soát đầu ra, cách khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Mọi con số thời hạn chính sách và điều cấm cụ thể phải viết tường minh ở Context/Constraints, lượng hóa mọi yêu cầu độ dài bằng con số đếm được (như 'tối đa 90 từ, chia 3 đoạn ngắn'), và linh hoạt rút gọn còn Task + Output Format khi chỉ tra cứu kiến thức tự học đơn giản.</p>
</div>

## 7. Tài liệu tham khảo

1. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
2. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
3. OpenAI. (2024). *Prompt Engineering Guide*. OpenAI Platform Documentation.
4. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.

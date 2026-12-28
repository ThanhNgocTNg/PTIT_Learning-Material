# Lesson 1: Tư duy giao tiếp với AI

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích được cách LLM dựa vào ngữ cảnh tường minh để thu hẹp phân phối xác suất đầu ra và lý do mô hình tự lấp đầy khoảng trống khi câu lệnh thiếu dữ kiện.
- Phân tích được mối quan hệ nhân quả giữa chất lượng chỉ dẫn đầu vào và sản phẩm đầu ra theo nguyên lý tin học cổ điển <dfn title="Nguyên lý khoa học máy tính cổ điển khẳng định khi dữ liệu hoặc chỉ dẫn đầu vào mơ hồ, thiếu sót hay sai lệch thì kết quả đầu ra tất yếu sai lệch theo.">GIGO (Garbage In, Garbage Out)</dfn>.
- Nhận diện năm nhóm lỗi giao tiếp phổ biến khi viết câu lệnh và áp dụng quy trình tự rà soát trước khi gửi yêu cầu cho AI.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Ở Session 01, bạn đã hiểu rằng LLM sinh văn bản bằng cách lấy mẫu từ kế tiếp theo phân phối xác suất và đã làm quen với Google Gemini. Bước sang Session 02 tại thương hiệu thời trang giả định UrbanMate, chúng ta giải bài toán nền tảng của kỹ năng Prompting: vì sao cùng dùng một công cụ Gemini nhưng có bạn Intern nhận được bản nháp chuẩn xác ngay, còn bạn khác lại nhận về câu trả lời chung chung hoặc trái ngược quy định đổi trả.</p>
</div>

## 2. UrbanMate và bài toán điểm chất lượng thấp khi gõ câu lệnh cảm tính

Tại thương hiệu thời trang trực tuyến D2C giả định **UrbanMate** (áp dụng chính sách đổi trả tận nơi miễn phí trong 60 ngày), bộ phận Chăm sóc khách hàng tiếp nhận tin nhắn qua 5 kênh gồm `Facebook Inbox`, `Zalo OA`, `Shopee Chat`, `Email CSKH` và `TikTok Shop`, với thời gian cam kết xử lý (SLA) trung bình **9,20 giờ**. Đầu kỳ thực tập, nhóm `CSKH Intern` được sử dụng Google Gemini để hỗ trợ soạn nhanh nội dung phản hồi.

```mermaid
flowchart LR
    A["Tin nhắn khách hàng từ 5 kênh UrbanMate"] --> B["CSKH Intern gõ câu lệnh cụt 3-4 từ"]
    B --> C["Thiếu số ngày mua & thiếu quy chế đổi trả 60 ngày"]
    C --> D["AI tự suy diễn hướng xử lý (Điểm TB 4,20/10)"]
```

Khi các anh chị `QA Junior` chấm kiểm tra **120 yêu cầu** trong tệp `urbanmate_customer_requests_raw.csv`, điểm chất lượng trung bình của các bản nháp sinh từ câu lệnh tự phát ban đầu (`Raw_Prompt_Score_10`) chỉ đạt **4,20/10 điểm**. Nhiều bạn `Intern` chỉ gõ bốn chữ *"Trả lời hỏi size"* (`UBM_REQ_003`, đạt 4,7 điểm) hoặc *"Xử lý áo bung chỉ"* (`UBM_REQ_004`, đạt 3,5 điểm) mà không nêu kênh liên hệ, số ngày nhận hàng hay quy định đổi trả 60 ngày — khiến AI tự suy diễn bảo khách mang áo ra cửa hàng vật lý và tự chịu phí vận chuyển. Vậy AI giải mã yêu cầu của con người như thế nào, và những lỗi giao tiếp cụ thể nào đang làm giảm chất lượng đầu ra?

*Ghi chú: UrbanMate và tệp `urbanmate_customer_requests_raw.csv` là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Cơ chế giải mã ngữ cảnh của AI, nguyên lý GIGO và năm lỗi giao tiếp thường gặp

Rào cản lớn nhất khi người mới chuyển từ thanh tìm kiếm từ khóa sang làm việc với AI tạo sinh là lầm tưởng rằng hệ thống "tự hiểu ngầm" bối cảnh công việc giống như một người bạn cùng nhóm ngồi cạnh mình.

### 3.1. Ngữ cảnh ngầm định của con người so với ngữ cảnh tường minh cho AI

Khi hai thành viên trong cùng nhóm nói *"Soạn giúp mình tin nhắn trả lời ca đổi áo sáng nay nhé"*, cả hai đã chia sẻ sẵn <dfn title="Những quy định nội bộ, đặc điểm mô hình kinh doanh, đối tượng khách hàng và quy ước độ dài mà các thành viên trong cùng nhóm mặc nhiên hiểu với nhau dù không nhắc lại.">Ngữ cảnh ngầm định (Implicit Context)</dfn>: UrbanMate bán thuần trực tuyến không có cửa hàng trưng bày, thời hạn đổi trả là 60 ngày, và tin nhắn chat trên điện thoại cần gói gọn tối đa 90 từ.

Ngược lại, mỗi khi mở `+ New chat`, LLM không hề biết bạn đang làm bài tập môn nào hay thực tập ở công ty nào nếu thông tin đó chưa được viết thành <dfn title="Toàn bộ thông số tình huống, quy định áp dụng, đối tượng nhận tin và giới hạn độ dài được diễn đạt rõ bằng chữ trực tiếp trong câu lệnh.">Ngữ cảnh tường minh (Explicit Context)</dfn>. Khi đọc một <dfn title="Đoạn văn bản đầu vào do người dùng soạn thảo để cung cấp bối cảnh, giao nhiệm vụ và đặt giới hạn trình bày cho mô hình AI.">Câu lệnh (Prompt)</dfn>, mô hình dùng từng điều kiện bạn nêu ra để thu hẹp phân phối xác suất đầu ra. Mọi khoảng trống thông tin bạn bỏ sót (như quên ghi đơn đã mua 75 ngày hoặc quên quy định đồ lót phải nguyên tem hộp) sẽ bị mô hình tự lấp đầy bằng những mẫu trả lời chung phổ biến nhất trên Internet.

```mermaid
flowchart LR
    A["Yêu cầu công việc trong suy nghĩ người dùng"] --> B["Diễn đạt thành Câu lệnh (Prompt)"]
    B --> C{"Đã chuyển ngữ cảnh ngầm thành tường minh?"}
    C -->|"Đủ thông số & quy chế"| D["Thu hẹp phân phối xác suất đúng chuẩn nghiệp vụ"]
    C -->|"Sơ lược, bỏ trống điều kiện"| E["Mô hình tự điền khoảng trống theo thông lệ chung trên mạng"]
```

### 3.2. Nguyên lý cổ điển GIGO trong thiết kế câu lệnh

Trong lịch sử khoa học máy tính từ cuối thập niên 1950 (gắn với kỹ sư George Fuechsel tại IBM, và xa hơn là tư tưởng về độ chính xác đầu vào của nhà toán học Charles Babbage từ thế kỷ 19), nguyên lý **GIGO (*Garbage In, Garbage Out* — Đầu vào kém chất lượng tất yếu dẫn đến đầu ra sai lệch)** là quy luật nền tảng của mọi hệ thống xử lý thông tin. Với AI tạo sinh, nguyên lý cổ điển này càng cần được lưu tâm vì LLM luôn viết ra câu chữ mượt mà ngay cả khi đầu vào rất mơ hồ.

Theo ẩn dụ sư phạm của Mollick (2024), bạn hãy hình dung AI như một trợ lý mới nhận việc buổi đầu tiên: tốc độ viết rất nhanh và sẵn sàng làm theo chỉ dẫn, nhưng chưa từng đọc nội quy đơn vị bạn và không tự dừng lại hỏi khi đề bài thiếu dữ kiện. Do đó, <dfn title="Phương pháp thiết kế, cấu trúc hóa và tinh chỉnh câu lệnh đầu vào có hệ thống nhằm dẫn dắt mô hình AI tạo ra kết quả chính xác, đúng mục tiêu.">Thiết kế câu lệnh (Prompt Engineering)</dfn> thực chất là kỹ năng giao việc rõ ràng, đủ căn cứ và biết cải thiện sản phẩm qua <dfn title="Quá trình rà soát bản nháp đầu tiên của AI và gửi chỉ dẫn bổ sung cụ thể để hiệu chỉnh độ dài, bố cục hoặc điều kiện còn thiếu.">Đối thoại tinh chỉnh theo vòng lặp (Iterative Refinement)</dfn>.

### 3.3. Năm nhóm lỗi thường gặp khi giao tiếp với AI trong học tập và công việc

Tổng hợp từ thực tế hướng dẫn sinh viên và nhân sự mới sử dụng AI văn phòng (tham chiếu thêm tài liệu thực hành của Google Workspace, 2024), năm nhóm lỗi giao tiếp phổ biến nhất gồm:

<div class="overflow-x-auto">

| Nhóm lỗi giao tiếp | Biểu hiện thường gặp trong câu lệnh | Hệ quả trực tiếp ở kết quả AI sinh ra |
| :--- | :--- | :--- |
| **1. Câu lệnh cụt kiểu từ khóa tìm kiếm** | Chỉ gõ 3–5 chữ rời rạc như *"Trả lời hỏi size"* hoặc *"Viết bài áo polo"*. | Văn bản sáo rỗng, chung chung, không khớp chất liệu sản phẩm hay nhu cầu thực của khách. |
| **2. Thiếu dữ kiện bối cảnh ca việc** | Không ghi rõ kênh liên hệ, tên mặt hàng, tình trạng nguyên tem và số ngày khách đã nhận hàng. | AI hỏi ngược lại thông tin đã có trên đơn hoặc tư vấn sai quy trình của kênh đó. |
| **3. Bỏ sót ràng buộc chính sách và điều cấm** | Quên nêu mốc đổi trả 60 ngày hoặc không dặn cấm tự hứa tặng mã giảm giá ngoài quy định. | AI hứa đổi hàng miễn phí cho cả đơn quá hạn 75 ngày hoặc tự tạo cam kết đền bù ảo. |
| **4. Không quy định định dạng và độ dài** | Không chốt cần tin nhắn chat tối đa 90 từ chia 3 ý hay bảng tổng hợp 4 cột. | Nhận về bức thư dài hơn 300 từ gây ngợp khi khách đọc trên màn hình điện thoại. |
| **5. Đưa các yêu cầu tự mâu thuẫn nhau** | Vừa bắt giải thích đủ 5 bước thủ tục hóa đơn vừa ép gói trọn trong 1 câu dưới 15 từ. | Gây <dfn title="Tình trạng câu lệnh chứa hai hay nhiều điều kiện đối nghịch nhau khiến mô hình buộc phải bỏ sót hoặc làm méo mó thông tin quan trọng.">Xung đột chỉ dẫn (Instruction Conflict)</dfn>, làm cụt nội dung cốt lõi. |

</div>

### 3.4. Quy trình 3 bước tự kiểm tra câu lệnh trước khi nhấn gửi

1. **Bước 1 – Phép thử đồng nghiệp mới:** Đọc lại câu lệnh và tự hỏi một người bạn chưa biết bối cảnh nội bộ đọc đoạn chữ này có đủ thông số để làm đúng hay chưa.
2. **Bước 2 – Rà soát dữ kiện cứng và điều cấm:** Kiểm tra đã có số ngày mua, tên sản phẩm, điều khoản áp dụng và giới hạn số từ của kênh gửi (`<= 90 từ` cho kênh chat; `130–170 từ` cho email) hay chưa.
3. **Bước 3 – Tinh chỉnh chỉ đích danh:** Khi cần AI sửa bản nháp, chỉ rõ phần cần giữ và điểm cần sửa cụ thể thay vì gõ cảm tính *"Viết lại cho hay hơn"*.

## 4. Chẩn đoán 5 nhóm lỗi trên tập 120 ca CSKH tại UrbanMate

Đối chiếu **120 bản ghi** trong tệp `urbanmate_customer_requests_raw.csv`, nhóm `QA Junior` và `CSKH Intern` tại UrbanMate xác định rõ nguyên nhân kéo điểm câu lệnh thô xuống **4,20/10**:
- **Câu lệnh từ khóa cụt:** Ca `UBM_REQ_003` (`Shopee Chat`) chỉ gõ *"Trả lời hỏi size"* nên AI lấy bảng kích cỡ Âu – Mỹ chung thay vì phom châu Á của *Áo Polo Sợi Cà Phê* (`4,7/10`).
- **Thiếu bối cảnh tình trạng hàng:** Ca `UBM_REQ_006` (*Quần Lót Nam Modal* mua 10 ngày, còn nguyên hộp niêm phong) bỏ sót chi tiết nguyên hộp nên AI trả lời lập lờ (`3,2/10`).
- **Thiếu định dạng & độ dài kênh:** Ca `UBM_REQ_002` (`Zalo OA`) không đặt trần `90 từ` nên AI viết thư dài hơn 320 từ.
- **Quên ràng buộc hạn 60 ngày:** Ca `UBM_REQ_014` (đã nhận hàng **75 ngày**) không nêu mốc 60 ngày khiến AI vẫn hứa cử bưu tá tới đổi miễn phí (`3,6/10`).
- **Xung đột chỉ dẫn:** Ca `UBM_REQ_005` (`TikTok Shop`) vừa bắt nêu đủ thủ tục đăng ký thông tin hóa đơn GTGT vừa giới hạn dưới 15 từ.

Khi khắc phục trọn vẹn 5 nhóm lỗi này bằng khung câu lệnh có cấu trúc ở Bài học 2, điểm chất lượng trung bình toàn tập 120 ca đã tăng từ **4,20/10 lên 8,93/10 điểm**.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Ngữ cảnh tường minh</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">LLM không tự biết quy định ngầm của tổ chức; mọi thông số bỏ trống sẽ bị lấp đầy theo xác suất phổ biến trên mạng.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Nguyên lý cổ điển GIGO</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chất lượng câu trả lời của AI tỷ lệ thuận trực tiếp với độ rõ ràng, đầy đủ và nhất quán của chỉ dẫn đầu vào.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Tránh 5 lỗi giao tiếp</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Không gõ từ khóa cụt, không thiếu dữ kiện ca việc, không quên chính sách, không bỏ ngỏ độ dài và không đặt điều kiện tự mâu thuẫn.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi chuyển từ công cụ tìm kiếm sang trò chuyện với AI, người học hay mắc lỗi thường gặp:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Gõ câu lệnh vỏn vẹn vài từ khóa như trên thanh Google Search, hoặc khi thấy bản nháp đầu tiên chưa ưng ý lại gõ tiếp những câu sửa chung chung như 'Sửa lại chuyên nghiệp hơn đi' khiến mô hình đổi văn phong lan man mà vẫn giữ nguyên lỗi sai chính sách.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để giao tiếp với AI hiệu quả và tiết kiệm số lượt chỉnh sửa, giải pháp khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Viết câu giao việc trọn vẹn có đủ thông số ca việc, quy chế áp dụng và trần độ dài tương xứng với khối lượng ý cần truyền tải; khi cần tinh chỉnh, hãy chỉ đích danh lỗi sai cần sửa (ví dụ: 'Đơn đã 75 ngày vượt mốc 60 ngày nên chuyển sang từ chối lịch sự, giữ tối đa 90 từ').</p>
</div>

## 7. Tài liệu tham khảo

1. Google Workspace. (2024). *Prompting Guide 101: A Quick-Start Handbook for Effective Prompts*. Google.
2. Mollick, E. (2024). *Co-Intelligence: Living and Working with AI*. Portfolio/Penguin.
3. Schulhoff, S., et al. (2024). The Prompt Report: A systematic survey of prompting techniques. *arXiv preprint arXiv:2406.06608*.

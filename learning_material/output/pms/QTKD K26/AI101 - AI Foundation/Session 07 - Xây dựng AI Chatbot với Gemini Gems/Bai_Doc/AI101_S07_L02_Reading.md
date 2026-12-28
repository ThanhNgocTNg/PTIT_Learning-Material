# Lesson 2: Xây dựng Knowledge Base cho Chatbot

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Giải thích được vai trò của **Cơ sở tri thức (`Knowledge Base`)** và cơ chế truy xuất tài liệu nguồn giúp giảm thiểu ảo giác ngoại lai cho Chatbot.
- Thực hiện được quy trình 4 bước làm sạch và cấu trúc hóa tài liệu thô (loại bỏ quy định hết hạn, gỡ thông tin nội bộ nhạy cảm, làm phẳng bảng biểu phức tạp và gắn mã tham chiếu điều khoản).
- Thiết lập được quy tắc **Bám sát tài liệu nguồn (`Grounding`)** kết hợp **Trích dẫn mã điều khoản (`Attribution`)** để mọi câu trả lời của Gem đều truy nguyên được nguồn gốc.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Ở Bài 1, bản nháp Gem_v1_Draft tại Aurelia Jewelry chỉ đạt 68/130 kịch bản (52,3%) do tệp tài liệu thô nạp vào mục Knowledge lẫn lộn khuyến mãi năm cũ đã hết hạn và bảng gộp ô rối rắm. Bài 2 hướng dẫn quy trình biến tài liệu thô thành một Knowledge Base sạch, chuẩn cấu trúc để truy xuất chính xác.</p>
</div>

## 2. Aurelia Jewelry và rủi ro truy xuất nhầm chính sách hết hạn từ tệp tài liệu thô

Kiểm tra tệp nháp `aurelia_raw_uncleaned_policy_drafts.md` từng được tải nguyên bản vào mục `Knowledge` tại thương hiệu trang sức giả định **Aurelia Jewelry**, nhóm `Operations Intern` và `QA Intern` phát hiện ngay các lỗi dữ liệu nguồn nghiêm trọng:

```mermaid
flowchart TD
    A["Tệp nháp chưa làm sạch aurelia_raw_uncleaned_policy_drafts.md"] --> B["Lẫn thông báo ưu đãi thu đổi Tết 2023 đã hết hạn (+5% tỷ lệ thu mua)"]
    A --> C["Còn sót dòng ghi chú mã khóa két sắt & mật khẩu wifi quầy giao dịch"]
    A --> D["Bảng tỷ lệ thu đổi gộp ô ngang dọc kèm chữ viết tắt nội bộ tối nghĩa"]
    B --> E["Gem_v1 bốc nhầm tỷ lệ cũ báo sai giá trị thu đổi trang sức cho khách"]
    C --> E
    D --> E
```

Đầu tệp còn lưu thông báo ưu đãi lễ hội năm 2023 (+5% tỷ lệ thu đổi vàng tây 18K) đã hết hạn nằm cạnh quy chế năm 2026 (thu mua tiền mặt `75%`, đổi nâng cấp mẫu giá trị cao hơn `82%` theo hóa đơn gốc); cuối tệp còn sót mật khẩu tra cứu quầy và SĐT cá nhân cửa hàng trưởng; còn bảng thu mua trang sức móp méo dùng ô gộp phức tạp. Làm thế nào để chuẩn hóa tài liệu này thành `Knowledge Base` sạch giúp Gem truy xuất đúng 100% quy định hiện hành?

*Ghi chú: Aurelia Jewelry cùng toàn bộ tỷ lệ thu đổi vàng, kim cương trong bài học là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Nguyên lý truy xuất RAG và quy trình 4 bước chuẩn hóa Knowledge Base cho Chatbot

Theo nghiên cứu nền tảng về *Retrieval-Augmented Generation (RAG)* của Lewis et al. (2020) và tổng quan kỹ thuật của Gao et al. (2023), khi người dùng đặt câu hỏi cho một Gem có đính kèm tệp `Knowledge`, hệ thống không đọc ngẫu nhiên mà cắt các tệp đính kèm thành từng đoạn văn bản nhỏ (*chunks*), tìm những đoạn có độ tương đồng ngữ nghĩa cao nhất với câu hỏi rồi ghép vào cửa sổ ngữ cảnh để LLM sinh câu trả lời. Nếu trong tệp có hai đoạn cùng chứa từ khóa *"thu đổi trang sức vàng tây 18K"* nhưng mang hai con số phần trăm khác nhau, mô hình rất dễ lấy nhầm con số hết hạn.

### 3.1. Tiêu chuẩn "3 Không – 3 Có" của một tệp `Knowledge Base` chất lượng cao

Trước khi nhấn nút tải tệp lên mục `Knowledge`, một `Business Analyst Intern` hay `Operations Intern` cần kiểm tra tài liệu theo bộ tiêu chuẩn đối xứng sau:

<div class="overflow-x-auto">

| Nhóm tiêu chuẩn "3 KHÔNG" (Bắt buộc loại bỏ) | Nhóm tiêu chuẩn "3 CÓ" (Bắt buộc trang bị) |
| :--- | :--- |
| **1. Không lưu chồng chéo văn bản hết hiệu lực:** Xóa hẳn các thông báo khuyến mãi cũ, dự thảo chưa duyệt khỏi tệp nạp cho bot. | **1. Có mã định danh và ngày hiệu lực rõ ràng:** Gắn mã từng điều khoản (như `[AUR_POL_01]` đến `[AUR_POL_06]`) kèm dòng trạng thái *Đang áp dụng*. |
| **2. Không sót PII và thông tin bảo mật nội bộ:** Quét sạch mật khẩu, mã nội bộ, SĐT cá nhân nhân sự hoặc biên lợi nhuận giá vốn mật. | **2. Có cấu trúc phân mục phẳng, tự chứa đủ nghĩa:** Dùng tiêu đề `#`, `##`, `###` rõ ràng; mỗi dòng bảng lặp lại đủ tên dòng sản phẩm để cắt đoạn không mất ngữ cảnh. |
| **3. Không dùng bảng gộp ô phức tạp hoặc ảnh chụp mờ:** Tránh các bảng Excel/Word merge nhiều tầng hoặc từ lóng viết tắt chỉ nội bộ mới hiểu. | **3. Có mục "Danh mục ngoại lệ ngoài thẩm quyền Chatbot":** Ghi tường minh những trường hợp bot phải hướng dẫn khách ra quầy kiểm định hoặc chuyển chuyên viên. |

</div>

### 3.2. Quy trình 4 bước làm sạch và đóng gói `Knowledge Base` (`Raw -> Clean KB v2.0`)

1. **Bước 1 – Thanh lọc hiệu lực & khử bảo mật (`Purge & Sanitize`):** Tạo bản sao mới, xóa toàn bộ đoạn khuyến mãi hết hạn, bình luận nháp và mật khẩu/SĐT nội bộ.
2. **Bước 2 – Làm phẳng bảng quy chế (`Flatten Tables`):** Chuyển bảng gộp ô thành bảng Markdown phẳng rõ tên cột (`Mã điều khoản | Dòng trang sức | Điều kiện hóa đơn | Quy định định giá thu mua / Đổi mới | Ngoại lệ`), dùng chuẩn thuật ngữ ngành trang sức (*"định giá thu mua theo tuổi vàng thực tế kiểm định phổ kế"*).
3. **Bước 3 – Viết mục Ngoại lệ ngoài thẩm quyền (`Boundary Section`):** Quy định rõ trang sức biến dạng nặng, gãy móc khóa sau 48 giờ, mất giấy GIA hoặc giao dịch tiền mặt trên 100 triệu VNĐ phải mời ra quầy đo quang phổ hoặc chuyển chuyên viên.
4. **Bước 4 – Khóa `Grounding & Attribution` trong `Instructions`:** Yêu cầu Khối 3 mọi tỷ lệ thu đổi, bảo hành phải trích từ tệp `Knowledge` kèm mã `[AUR_POL_01..06]`; nếu ngoài tài liệu thì báo chưa quy định qua chat và chuyển chuyên viên.

```mermaid
flowchart LR
    S1["1. Cắt bỏ quy định 2023 hết hạn & xóa mật khẩu nháp"] --> S2["2. Làm phẳng bảng tỷ lệ thu đổi & gắn mã AUR_POL_01..06"]
    S2 --> S3["3. Viết mục Ngoại lệ bắt buộc kiểm định tại quầy"]
    S3 --> S4["4. Gỡ tệp cũ, nạp Clean KB v2.0 vào Gem & khóa trích dẫn mã"]
```

## 4. Vận dụng làm sạch `Knowledge Base v2.0` nâng chất lượng tư vấn tại Aurelia Jewelry

Thực hiện đúng quy trình 4 bước trên tệp nháp `aurelia_raw_uncleaned_policy_drafts.md` và đối chiếu với bảng chi tiết `aurelia_vip_and_exchange_rules_detail.csv`, nhóm `Operations Intern` tại Aurelia Jewelry xuất bản tệp **`Aurelia_Clean_Policy_KB_v2.md`** gồm 6 điều khoản đánh mã rõ ràng từ `AUR_POL_01` đến `AUR_POL_06`:
- **`[AUR_POL_01]` (Vàng 24K / Nhẫn tròn trơn ép vỉ):** Vỉ nguyên vẹn, còn hóa đơn được định giá thu mua theo bảng giá mua vào niêm yết tại thời điểm giao dịch ở quầy; vỉ rách móp phải kiểm định lại tuổi vàng thực tế tại cửa hàng.
- **`[AUR_POL_02]` (Trang sức vàng tây 18K/14K còn hóa đơn, nguyên vẹn):** Thu mua hoàn tiền mặt bằng `75%` giá trị trên hóa đơn gốc; hoặc thu đổi nâng cấp sang sản phẩm mới có giá trị cao hơn với tỷ lệ `82%` giá trị hóa đơn gốc.
- **`[AUR_POL_03]` (Trường hợp mất hóa đơn giấy hoặc trang sức móp méo, đứt gãy):** Không báo tỷ lệ phần trăm cố định qua chat; hướng dẫn khách cung cấp SĐT mua hàng để quầy tra hóa đơn điện tử hoặc mang sản phẩm ra cửa hàng đo phổ kế xác định tuổi vàng và trọng lượng thực tế.
- **`[AUR_POL_04]` – `[AUR_POL_06]`:** Quy định viên chủ kim cương kèm giấy GIA nguyên vẹn (cần soi đối chiếu mã số cạnh viên đá trực tiếp tại quầy), chính sách bảo hành làm sạch siêu âm trọn đời – miễn phí xi mạ theo hạng thẻ VIP và quy trình chuyển chuyên viên với giao dịch ngoại lệ.

Sau khi nhấn dấu `X` gỡ tệp nháp cũ khỏi mục `Knowledge` của Gem và tải tệp `Aurelia_Clean_Policy_KB_v2.md` lên, toàn bộ **70/70 kịch bản chuẩn (`100%`)** trong tệp kiểm thử đều được Gem trích dẫn đúng mã `[AUR_POL_01..06]`, chấm dứt hoàn toàn lỗi báo nhầm mức thưởng 5% đã hết hạn từ năm 2023.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Nguyên lý RAG sạch</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Chatbot cắt tệp Knowledge thành các đoạn nhỏ để truy xuất; dữ liệu nguồn sạch không xung đột quyết định trực tiếp độ chuẩn xác.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Quy tắc 3 Không - 3 Có</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Xóa quy định hết hạn, gỡ PII/mật khẩu, bỏ bảng gộp ô; gắn mã điều khoản, làm phẳng bảng biểu và viết mục ngoại lệ rõ ràng.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Grounding & Attribution</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Kết hợp tệp Knowledge v2.0 sạch với yêu cầu trích dẫn mã điều khoản [AUR_POL_XX] giúp truy nguyên nguồn gốc mọi con số.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi cập nhật tài liệu cho mục Knowledge của Gemini Gems, người thiết kế hay mắc lỗi thường gặp:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Tải thêm tệp chính sách mới (v2.0) vào mục Knowledge nhưng lại quên nhấn dấu X xóa tệp nháp cũ (v1.0) đi — khiến cả hai tệp cùng tồn tại song song trong bộ nhớ truy xuất và làm Gem lúc lấy số mới, lúc lấy số cũ; hoặc dùng lẫn thuật ngữ sai ngành hàng trong bảng quy chế.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để quản trị phiên bản Knowledge Base nhất quán và không xung đột dữ liệu, cách khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Luôn gỡ bỏ hoàn toàn tệp tài liệu phiên bản cũ trước khi tải tệp chuẩn hóa mới lên Gem, rà soát thuật ngữ đúng chuẩn chuyên môn ngành hàng của doanh nghiệp, và kiểm tra lại bằng các câu hỏi đối chiếu mã điều khoản ngay trên khung Preview.</p>
</div>

## 7. Tài liệu tham khảo

1. Gao, Y., et al. (2023). Retrieval-augmented generation for large language models: A survey. *arXiv preprint arXiv:2312.10997*.
2. Google. (2025). *Use Gems in Gemini Apps: Add files to your Gem*. Google Gemini Help Center.
3. Lewis, P., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems (NeurIPS)*, 33, 9459–9474.
4. NIST. (2024). *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile (NIST AI 600-1)*. National Institute of Standards and Technology.

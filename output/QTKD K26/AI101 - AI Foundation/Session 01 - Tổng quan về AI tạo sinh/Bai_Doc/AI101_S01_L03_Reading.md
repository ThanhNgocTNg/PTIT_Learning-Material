# Lesson 3: Làm quen với Google Gemini

## 1. Mục tiêu bài học

Sau khi hoàn thành bài học này, người học có thể:
- Thao tác đúng bốn tính năng cốt lõi trên Google Gemini gồm tách phiên (`+ New chat`), đính kèm tệp, kiểm chứng nguồn (`Double-check response`) và xuất dữ liệu sang Google Sheets / Google Docs.
- Vận dụng khả năng <dfn title="Năng lực của mô hình AI tiếp nhận, liên kết và xử lý đồng thời nhiều định dạng đầu vào như văn bản, ảnh chụp chứng từ và tệp PDF/CSV trong cùng một yêu cầu.">Tương tác đa phương thức (Multimodal Interaction)</dfn> gắn với ràng buộc trung thực thị giác.
- Phân biệt rõ **Giả danh hóa (*Pseudonymization*)** với **Ẩn danh hóa (*Anonymization*)** và tuân thủ bảo vệ <dfn title="Thông tin gắn với một cá nhân cụ thể hoặc giúp xác định danh tính người đó như họ tên kèm số điện thoại, CCCD, địa chỉ, hồ sơ y tế, tài khoản ngân hàng.">Dữ liệu cá nhân (PII)</dfn> theo **Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15**.

<div style="background: #F8FAFC; border-left: 4px solid #2563EB; padding: 14px 18px; margin: 16px 0; border-radius: 0 10px 10px 0;">
  <strong style="color: #1D4ED8; font-size: 13.5px; text-transform: uppercase; letter-spacing: 0.5px;">KẾT NỐI BÀI HỌC:</strong>
  <p style="margin: 6px 0 0 0; color: #334155; line-height: 1.65; font-size: 14px;">Hai bài đầu đã trang bị nền tảng về cơ chế xác suất của LLM và mô hình Human-in-the-Loop. Bài 3 đưa bạn thực hành trực tiếp trên Google Gemini — kết hợp kỹ năng xử lý đồng thời văn bản, ảnh chụp, bảng biểu với tuân thủ pháp luật bảo vệ dữ liệu cá nhân ngay từ thao tác tải tệp đầu tiên.</p>
</div>

## 2. NovaCare Retail và bài toán đọc chứng từ đa định dạng đi đôi với bảo vệ dữ liệu cá nhân

Tuần thực tập thứ hai tại **NovaCare Retail**, một bạn `Operations Intern` rà soát hai nhóm hồ sơ từ `novacare_tickets_pii_drill.csv` và `novacare_supplier_invoices_multimodal_pack.md`: ảnh phiếu giao hàng phụ kiện (`INV_NCR_2026_01`, dòng cáp sạc 100W bị nhòe mực ô đơn giá) và 60 phiếu phản hồi có lẫn số điện thoại, số tài khoản ngân hàng cùng ảnh đơn thuốc huyết áp của khách.

```mermaid
flowchart LR
    A["Hồ sơ đầu vào đa định dạng (Văn bản, Ảnh chụp, PDF/CSV)"] --> B{"Phân loại dữ liệu cá nhân & bí mật nội bộ"}
    B -->|"Không chứa PII (Phiếu giao linh kiện)"| C["Tải lên Google Gemini trích xuất & kiểm toán trên Sheets"]
    B -->|"Chứa PII cơ bản (Tên, SĐT trên tin nhắn)"| D["Khử định danh / Giả danh hóa trên bản sao trước khi tải"]
    B -->|"PII nhạy cảm y tế / Mật khẩu nội bộ"| E["Tuyệt đối không tải lên công cụ AI công cộng"]
```

Bạn `Intern` thấy Gemini đọc ảnh và bảng biểu rất nhanh, nhưng băn khoăn: khi ô số trên ảnh hóa đơn bị nhòe mực thì làm sao ngăn AI tự ước đoán con số, và thao tác thay tên thật khách hàng bằng mã `KH_001` đã được coi là "ẩn danh hoàn toàn" theo pháp luật hiện hành hay chưa?

*Ghi chú: NovaCare Retail và bộ hồ sơ thực hành Session 01 là tình huống và dữ liệu giả định phục vụ mục đích học tập.*

## 3. Khai thác Google Gemini đa phương thức và pháp luật bảo vệ dữ liệu cá nhân

Thế mạnh của thế hệ trợ lý AI hiện đại là kết hợp trực tiếp chỉ dẫn văn bản với hình ảnh và tệp văn phòng. Tuy nhiên, tải tệp lên đám mây càng thuận tiện thì người dùng càng phải nắm vững giới hạn kiểm chứng và ranh giới pháp lý về dữ liệu cá nhân.

### 3.1. Bốn tính năng làm việc cốt lõi trên giao diện Google Gemini

Tại `https://gemini.google.com`, người học cần thành thạo bốn thao tác nền tảng:
1. **Tách phiên độc lập theo chủ đề (`+ New chat`):** Mở `+ New chat` và đổi tên phiên (`Rename`) khi chuyển đầu việc giúp ngăn <dfn title="Tình trạng quy tắc hoặc dữ liệu của chủ đề cũ nằm trong lịch sử trò chuyện làm nhiễu và sai lệch câu trả lời của chủ đề mới.">Nhiễm chéo ngữ cảnh (Context Contamination)</dfn>.
2. **Đính kèm tệp đa định dạng (`+ Add files`):** Tải từ máy tính (`Upload files`) hoặc Google Drive (`Add from Drive`) các tệp ảnh (`.png`, `.jpg`), tài liệu (`.pdf`, `.docx`, `.md`) và bảng (`.csv`, Sheets).
3. **Chỉnh giọng văn và kiểm chứng nguồn công khai (`Double-check response`):** Dùng `Modify response` để rút gọn văn phong; bấm chữ **`G`** để đối chiếu với Google Search (tô xanh lá khi khớp nguồn web công khai, tô cam khi thiếu nguồn hoặc mâu thuẫn cần kiểm tra lại).
4. **Xuất thẳng sang công cụ văn phòng:** Bấm `Export to Sheets` chuyển bảng sang Google Sheets kiểm tra bằng công thức; chọn `Share & export -> Export to Docs` để xuất báo cáo giữ nguyên định dạng.

### 3.2. Tương tác đa phương thức với văn bản, hình ảnh và tệp tài liệu

Kiến trúc <dfn title="Mô hình AI được huấn luyện để biểu diễn và đối chiếu đồng thời chữ viết, bố cục hình ảnh, biểu đồ và tệp tài liệu trong cùng một không gian ngữ nghĩa.">Đa phương thức gốc (Natively Multimodal)</dfn> của họ mô hình Gemini (Gemini Team, Google, 2024) hỗ trợ ba kịch bản làm việc thiết thực cho sinh viên và `Intern`:
- **Văn bản + Hình ảnh (`Text + Image`):** Tải ảnh phiếu kho, sơ đồ bảng trắng hoặc kệ trưng bày để chuyển thành bảng thông số; luôn gắn **ràng buộc trung thực thị giác** yêu cầu ghi `[Chữ mờ - Cần đối chiếu bản gốc]` ở ô nhòe mực thay vì đoán số.
- **Văn bản + Tài liệu dài (`Text + PDF/DOCX/MD`):** Đính kèm quy chế nhiều trang và yêu cầu tóm tắt kèm trích tên mục hoặc số trang để tra ngược.
- **Đối chiếu đa nguồn (`Cross-Modal Verification`):** Đính kèm ảnh biên bản nhận hàng cùng tệp `.csv` đơn đặt hàng để tìm mã lệch số lượng, rồi xuất sang Google Sheets kiểm tra `Số lượng × Đơn giá`.

### 3.3. Pháp luật bảo vệ dữ liệu cá nhân và phân biệt Giả danh hóa với Ẩn danh hóa

Tại Việt Nam, hành lang pháp lý về dữ liệu cá nhân đã nâng từ Nghị định số `13/2023/NĐ-CP` lên cấp đạo luật với **Luật Bảo vệ dữ liệu cá nhân số `91/2025/QH15`** (thông qua ngày 26/06/2025, **hiệu lực từ `01/01/2026`**). Khi dùng AI công cộng, người học cần phân biệt rõ hai khái niệm kỹ thuật:

- **<dfn title="Kỹ thuật thay thế trường định danh trực tiếp như họ tên, SĐT bằng mã tham chiếu như KH_001 trong khi đơn vị vẫn lưu bảng ánh xạ riêng để đối chiếu ngược khi cần.">Giả danh hóa (Pseudonymization)</dfn>:** Thay `"Trần Hoàng Nam - 0900123456"` bằng `"KH_001"` trên bản sao đưa vào AI trong khi CRM nội bộ vẫn giữ bảng ánh xạ `KH_001 = Trần Hoàng Nam`. Dữ liệu giả danh hóa **chưa phải là ẩn danh hoàn toàn** — nếu nội dung chat còn sót địa chỉ riêng hoặc chi tiết đặc thù thì vẫn có nguy cơ suy luận ngược ra cá nhân.
- **<dfn title="Quá trình loại bỏ hoặc khái quát hóa vĩnh viễn mọi yếu tố định danh trực tiếp lẫn gián tiếp và không lưu bảng ánh xạ, khiến không thể truy ngược danh tính gốc.">Ẩn danh hóa (Anonymization)</dfn>:** Cắt bỏ không thể đảo ngược mọi liên kết định danh trực tiếp lẫn gián tiếp để dữ liệu không còn gắn với cá nhân xác định được nữa.

<div class="overflow-x-auto">

| Phân nhóm dữ liệu | Ví dụ trong học tập và công việc | Quy tắc xử lý bắt buộc trước khi dùng AI công cộng |
| :--- | :--- | :--- |
| **1. Dữ liệu định danh cơ bản** | Họ tên kèm SĐT, email cá nhân, địa chỉ nhà riêng, số CCCD. | **Không tải nguyên bản.** Tạo bản sao, xóa cột định danh hoặc **giả danh hóa** (`KH_001`) kèm quét sạch SĐT/địa chỉ trong văn bản. |
| **2. Dữ liệu cá nhân nhạy cảm** | Đơn thuốc, bệnh án, sao kê ngân hàng, tài chính cá nhân (Luật `91/2025/QH15`). | **Nghiêm cấm tải lên AI công cộng** dưới mọi hình thức văn bản hay ảnh chụp. |
| **3. Bí mật kinh doanh nội bộ** | Biên bản chiết khấu mật, chiến lược giá kỳ tới, hợp đồng độc quyền. | Không đưa lên tài khoản cá nhân công cộng; chỉ thực hành trên dữ liệu mô phỏng hoặc môi trường doanh nghiệp cấp phép. |
| **4. Thông tin xác thực kỹ thuật** | Mật khẩu, mã OTP, khóa `API Key`, đường dẫn quản trị nội bộ. | **Tuyệt đối không nhập** vào khung trò chuyện. |

</div>

### 3.4. Quy trình 3 bước làm sạch dữ liệu và kiểm chứng kép trên Gemini – Sheets

1. **Bước 1 – Tạo bản sao sạch (`File -> Make a copy`):** Trên bản sao `_Clean`, xóa cột `Họ tên`, `SĐT`, `Email`, `STK`; dùng `Ctrl + H` (công cụ `Find and replace` thông thường) che SĐT nằm lẫn trong lời nhắn và che đen góc PII trên ảnh chứng từ.
2. **Bước 2 – Mở `+ New chat` đính kèm tệp sạch:** Đặt tên phiên rõ ràng và cài ràng buộc báo nhãn `[Chữ mờ]` khi ảnh không rõ nét.
3. **Bước 3 – Kiểm chứng kép bằng chữ `G` và Sheets:** Dùng nút `G` cho thông tin công khai và `Export to Sheets` kiểm tra lại phép tính số học.

## 4. Vận dụng xử lý hóa đơn nhòe mực và phân loại PII tại NovaCare Retail

Thực hành trên dữ liệu Session 01 tại NovaCare Retail, bạn `Operations Intern` giải quyết gọn cả hai bài toán:
- Trên phiếu **`INV_NCR_2026_01`**, dòng *Cáp sạc bọc dù 100W* có số lượng `200 sợi`, thành tiền trước thuế `17.000.000 VNĐ`, ô đơn giá nhòe giữa `85.000` và `88.000 VNĐ`. Nhờ ràng buộc trung thực thị giác, Gemini xuất `[Chữ mờ: 85.000 hoặc 88.000]`; xuất sang Sheets tính `=17000000 / 200` xác định đúng đơn giá **`85.000 VNĐ`** để đối chiếu kho.
- Với hồ sơ bảo mật: `RAW_PII_01` được xóa STK, địa chỉ và **giả danh hóa** thành `KH_001` trước khi tóm tắt; còn `RAW_PII_02` (đơn thuốc huyết áp kèm CCCD) và `RAW_PII_03` (biên bản chiết khấu mật kèm mật khẩu) được chặn ngay tại Bước 1, không tải lên AI công cộng.

## 5. Tổng kết

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 2px solid #3B82F6; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #2563EB;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="3"></circle></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Không gian Gemini chuẩn</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Tách phiên + New chat theo chủ đề, kết hợp Modify response, nút kiểm chứng G và xuất thẳng sang Google Sheets/Docs.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #F59E0B; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #D97706;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Đa phương thức trung thực</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Xử lý đồng thời văn bản, ảnh chụp và PDF/CSV kèm ràng buộc gắn cờ [Chữ mờ] và kiểm toán lại phép tính trên bảng tính.</p>
  </div>
  <div style="background: #ffffff; border: 2px solid #10B981; border-radius: 20px; padding: 18px;">
    <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 8px; color: #059669;">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
      <h3 style="margin: 0; color: #0F172A; font-size: 15px; font-weight: 700;">Tuân thủ Luật 91/2025/QH15</h3>
    </div>
    <p style="margin: 0; color: #475569; font-size: 13.5px; line-height: 1.6;">Phân biệt Giả danh hóa (KH_001 còn bảng đối chiếu) với Ẩn danh hóa hoàn toàn; cấm tải PII nhạy cảm và mật khẩu lên AI công cộng.</p>
  </div>
</div>

## 6. Lưu ý

<div style="background: #FEF2F2; border: 2px solid #F87171; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #991B1B; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Khi tải bảng dữ liệu hoặc ảnh chụp lên Google Gemini, cần tránh lỗi thường gặp:</h3>
  <p style="color: #7F1D1D; margin: 0; line-height: 1.65; font-size: 14px;">Chỉ xóa cột SĐT ngoài bìa bảng tính mà quên quét cột nội dung tin nhắn tự do (nơi khách hay gõ lại SĐT và số tài khoản), hoặc lầm tưởng nút chữ G kiểm tra được đơn giá hóa đơn nội bộ.</p>
</div>

<div style="background: #F0FDF4; border: 2px solid #34D399; border-radius: 20px; padding: 20px; margin: 18px 0;">
  <h3 style="color: #166534; margin: 0 0 8px 0; font-size: 15px; font-weight: 700;">Để đảm bảo an toàn dữ liệu cá nhân và độ chính xác số liệu, cách khắc phục là:</h3>
  <p style="color: #14532D; margin: 0; line-height: 1.65; font-size: 14px;">Dùng Ctrl + H quét sạch chuỗi số định danh bên trong nội dung văn bản trên bản sao, che kín vùng PII trên ảnh trước khi tải lên, và dùng công thức Google Sheets kiểm chứng mọi phép tính tiền hàng nội bộ.</p>
</div>

## 7. Tài liệu tham khảo

1. Chính phủ. (2023). *Nghị định số 13/2023/NĐ-CP ngày 17/04/2023 về Bảo vệ dữ liệu cá nhân*.
2. Gemini Team, Google. (2024). Gemini: A family of highly capable multimodal models. *arXiv preprint arXiv:2312.11805*.
3. NIST. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. National Institute of Standards and Technology.
4. Quốc hội. (2025). *Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15* (thông qua ngày 26/06/2025, có hiệu lực từ ngày 01/01/2026).

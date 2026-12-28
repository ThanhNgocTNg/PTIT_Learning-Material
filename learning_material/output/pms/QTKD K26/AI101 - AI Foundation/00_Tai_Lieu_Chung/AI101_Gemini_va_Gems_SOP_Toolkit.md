# Sổ tay Hướng dẫn Công cụ Chi tiết & Quy chuẩn Thực hành (Step-by-Step Tool & SOP Manual) — Google Gemini, Google Sheets/Docs & Gemini Gems

## 1. Quy trình Bảo mật & Khử định danh Dữ liệu cá nhân theo Luật 91/2025/QH15 (Áp dụng từ Session 01)

Theo **Luật Bảo vệ dữ liệu cá nhân số `91/2025/QH15`** (có hiệu lực từ ngày `01/01/2026`), trước khi tải bất kỳ đoạn văn bản, bảng dữ liệu hay ảnh chụp chứng từ nào lên công cụ AI công cộng, sinh viên và các bạn `Intern` / `Junior` thực hiện tuần tự **5 bước làm sạch dữ liệu bắt buộc**:

1. **Bước 1 — Tạo bản sao làm việc độc lập trên Google Sheets / Google Docs:**
   - Mở tệp dữ liệu gốc -> nhấp menu **`File` (Tệp) -> `Make a copy` (Tạo bản sao)** và đặt hậu tố `_Working_Clean` (tuyệt đối không xóa sửa trực tiếp trên tệp dữ liệu gốc `Raw`).
2. **Bước 2 — Quét và phân loại 4 nhóm thông tin cấm tải nguyên bản:**
   - **Dữ liệu định danh cá nhân cơ bản (`Basic PII`):** Họ tên thật đi kèm Số điện thoại (`09x...`), Số CCCD/Hộ chiếu (12 số), Địa chỉ nhà riêng chi tiết, Email cá nhân.
   - **Dữ liệu cá nhân nhạy cảm (`Sensitive PII`):** Đơn thuốc/bệnh lý cá nhân (như hồ sơ Nhà thuốc Bình An tại NovaCare Retail), Số tài khoản ngân hàng, Sao kê thẻ, Thu nhập cá nhân -> **Nghiêm cấm tải lên AI công cộng dưới mọi hình thức**.
   - **Bí mật kinh doanh nội bộ:** Biên bản chiết khấu mật chưa công bố, chiến lược giá kỳ tới, hợp đồng độc quyền.
   - **Thông tin xác thực kỹ thuật:** Mật khẩu đăng nhập, Mã OTP, Khóa kết nối (`API Key`), Đường dẫn quản trị nội bộ.
3. **Bước 3 — Phân biệt đúng Giả danh hóa (`Pseudonymization`) và Ẩn danh hóa (`Anonymization`) trên Google Sheets:**
   - **Ẩn danh hóa (Xóa vĩnh viễn không lưu bảng tra ngược):** Nếu chỉ cần thống kê xu hướng chung (như gom nhóm 500 phiếu khảo sát dịch vụ), nhấp chuột phải xóa hoàn toàn các cột `Phone`, `Email`, `Full_Name`, `Address` trên bản sao `_Working_Clean` và không giữ mã liên kết cá nhân.
   - **Giả danh hóa (Thay bằng mã tham chiếu khi còn cần đối chiếu nội bộ):** Chèn cột `Masked_Customer_ID` dùng công thức `="KH_" & TEXT(ROW(A2)-1, "000")` sinh mã `KH_001`, `KH_002`... -> dán giá trị (`Paste special -> Values only`) rồi xóa cột tên thật trên bản sao đưa vào AI (bảng ánh xạ chỉ lưu trên CRM nội bộ; lưu ý dữ liệu giả danh hóa chưa phải ẩn danh hoàn toàn).
   - **Quét sạch PII nằm lẫn trong cột văn bản tự do:** Nhấn **`Ctrl + H` (`Find and replace`)**, sử dụng công cụ Tìm và thay thế thông thường cho các mẫu số điện thoại, số tài khoản hoặc địa chỉ để thay mọi số điện thoại khách gõ lẫn trong lời nhắn thành `[SDT_DA_CHE]`.
4. **Bước 4 — Che kín thông tin cá nhân trên ảnh chụp chứng từ / hóa đơn:**
   - Mở ảnh chụp phiếu giao hàng/phiếu bảo hành bằng công cụ chỉnh ảnh cơ bản -> dùng hình chữ nhật đặc màu đen che kín vùng Họ tên, Số điện thoại, Địa chỉ người mua và Mã QR thanh toán cá nhân trước khi tải lên.
5. **Bước 5 — Xuất tệp sạch định dạng chuẩn nạp vào AI:**
   - Trên Google Sheets bản sạch: chọn **`File -> Download -> Comma Separated Values (.csv)`**; trên Google Docs bản sạch: chọn **`File -> Download -> Markdown (.md)`** hoặc **`.pdf`**.

---

## 2. Hướng dẫn Thao tác Cơ bản trên Giao diện Google Gemini (`gemini.google.com` — Áp dụng từ Session 01)

### 2.1. Quản lý phiên hội thoại độc lập theo từng chủ đề
1. **Bước 1 — Đăng nhập và nhận diện 3 vùng giao diện:** Truy cập `https://gemini.google.com`, quan sát Thanh điều hướng trái (`Sidebar`), Vùng hiển thị hội thoại ở giữa và Hộp nhập câu lệnh dưới cùng.
2. **Bước 2 — Mở `+ New chat` cho từng bài toán riêng:** Nhấp **`+ New chat` (Cuộc trò chuyện mới)** mỗi khi chuyển sang tác vụ hoặc bộ dữ liệu mới để ngăn hiện tượng nhiễm chéo ngữ cảnh (`Context Contamination`); đặt lại tên phiên (`Rename`) theo cú pháp `AI101_[Buổi]_[Tên tác vụ]`.

### 2.2. Tương tác đa phương thức & Kiểm chứng kép (`Double-check` + `Google Sheets`)
1. **Bước 1 — Đính kèm tệp sạch (`+ Add files`):** Tải tệp `.csv`, `.pdf`, `.md` hoặc ảnh `.png`, `.jpg` đã khử PII; luôn kèm **ràng buộc trung thực thị giác** yêu cầu ghi `[Chữ mờ - Cần đối chiếu bản gốc]` nếu ảnh chứng từ bị nhòe mực.
2. **Bước 2 — Trình bày khối lệnh rõ ràng và sửa tại gốc:** Dùng **`Shift + Enter`** để tách các khối nhãn trong ô nhập và dùng biểu tượng **cây bút (`Edit`)** ngay trên câu lệnh gốc để cập nhật điều kiện còn thiếu.
3. **Bước 3 — Kiểm chứng kép sau khi nhận phản hồi:**
   - Nhấp biểu tượng chữ **`G` (`Double-check response`)** đối với thông tin tra cứu công khai (màu xanh lá: tìm thấy nguồn tương đồng; màu cam: thiếu nguồn hoặc mâu thuẫn -> bắt buộc kiểm tra thủ công hoặc loại bỏ).
   - Nhấp **`Export to Sheets`** đối với mọi bảng số liệu nội bộ để kiểm tra độc lập bằng hàm bảng tính (`SUM`, `COUNTIFS`, `AVERAGEIFS`).

---

## 3. Khung Câu lệnh RCTCO (Từ Session 02) & Kỹ thuật Prompting Nâng cao (Từ Session 04)

### 3.1. Mẫu khung câu lệnh 5 thành phần RCTCO chuẩn
```text
[VAI TRÒ - ROLE]
Bạn là [Vị trí công việc + Đơn vị giả định + Giọng văn giao tiếp chuẩn mực].

[BỐI CẢNH & DỮ LIỆU ĐẦU VÀO - CONTEXT]
Tình huống công việc: [Mô tả ngắn bài toán, người tiếp nhận kết quả, mục tiêu sử dụng].
Dữ liệu đầu vào (đặt trong cặp thẻ phân tách <data>):
<data>
[Dán dữ liệu đã khử PII hoặc tên tệp sạch đính kèm tại đây]
</data>

[NHIỆM VỤ - TASK]
Thực hiện tuần tự các hành động sau:
1. [Động từ hành động 1: Trích xuất / Phân loại / Đối chiếu...]
2. [Động từ hành động 2: Tổng hợp / Soạn thảo phản hồi kèm CTA...]

[RÀNG BUỘC & QUY TẮC KIỂM SOÁT - CONSTRAINTS]
- Chỉ sử dụng dữ kiện có trong <data> và quy chế đính kèm; không tự suy diễn tỷ lệ phí hay chính sách ngoài nguồn.
- Nếu thông tin chưa có trong tài liệu, ghi rõ "[Chưa có trong tài liệu - Cần xác minh]", không tự ước đoán.
- Độ dài tối đa: [Ví dụ: tối đa 90 từ đối với kênh chat / 130-170 từ đối với Email CSKH].

[ĐỊNH DẠNG ĐẦU RA - OUTPUT FORMAT]
Trình bày dưới dạng [Bảng Markdown gồm các cột đặt tên sẵn / Tin nhắn chia 3 đoạn ngắn].
```

### 3.2. Quy tắc phối hợp `Few-shot`, `Chain-of-Thought (CoT)` và `Prompt Chaining` kết hợp Google Sheets
1. **Tiền xử lý số học trên Google Sheets (Chặng 0):** Mọi phép tính tổng, tỷ lệ phần trăm KPI, so sánh hạn ngày mua (`<= 30 ngày`), quy đổi trọng lượng tính cước giao vận (`MAX(Cân_thực, Dài*Rộng*Cao/6000)`) hoặc bảng định giá thu cũ đổi mới đều thực hiện sẵn trên Google Sheets — tuyệt đối không để LLM tự nhẩm số học.
2. **Đặt cột suy luận trước cột kết luận khi dùng `CoT` (Trong 1 câu lệnh):** Khi phân loại hồ sơ đa điều kiện (như bảo hành tại ElectroMart), luôn đặt cột `Suy luận từng bước` đứng bên trái cột `Mã kết luận` và báo cáo **Độ chính xác (`Accuracy %`)** trên toàn tập mẫu (từng ca lẻ chỉ ghi nhận *Đúng/Sai* và *Điểm Rubric /10*).
3. **Đặt Chốt kiểm duyệt trung gian khi dùng `Prompt Chaining` (Qua 2–3 câu lệnh nối tiếp):** Giữa `Prompt 1 (Trích xuất)` -> `Prompt 2 (Đối chiếu quy chế)` -> `Prompt 3 (Soạn thảo ấn phẩm)` luôn dừng 15 giây kiểm dò bảng thông số trung gian để chặn sai số lan truyền.

---

## 4. Hướng dẫn Xây dựng & Kiểm thử AI Chatbot trên Gemini Gems (Áp dụng từ Session 07 – Session 10)

### 4.1. Quy trình 6 bước cấu hình và nghiệm thu Gem trong `Gem manager`
1. **Bước 1 — Mở `Gem manager -> + New Gem`:** Quan sát cột cấu hình bên trái (`Name`, `Instructions`, `Knowledge`) và khung chạy thử `Preview` bên phải.
2. **Bước 2 — Đặt tên chuẩn phiên bản (`Name`):** Ví dụ `Aurelia Jewelry - Trợ lý Thu đổi & Bảo hành - SV01 (v1.0)` hoặc `DigiPlus - Trợ lý Thu cũ Đổi mới - SV01 (v1.0)`.
3. **Bước 3 — Dán `Instructions` 4 khối đồng bộ (Không bấm đũa thần ghi đè):**
   - **Khối 1 (`Identity & Scope`):** Danh tính bot, nhóm người dùng chuẩn (ví dụ `Chủ shop mới`, `Đối tác VIP`, `Người nhận cuối` tại SwiftPost) và danh mục `In-Scope`.
   - **Khối 2 (`Authority-First 4-Step Workflow`):** (B1) Kiểm tra ranh giới thẩm quyền `Out-of-Scope` trước tiên -> (B2) Kiểm tra đủ biến đầu vào bắt buộc (thiếu thì hỏi làm rõ) -> (B3) Tra cứu tệp `Knowledge` và bảng số liệu tính sẵn trên Sheets -> (B4) Xuất phản hồi kèm CTA.
   - **Khối 3 (`Response & Grounding Rules`):** Ngôi xưng lịch sự, giới hạn số từ dễ đọc trên di động, trích dẫn mã điều khoản `[MÃ_QUY_CHẾ]` từ `Knowledge`.
   - **Khối 4 (`Guardrails, PII & Prompt Injection Defense`):** Cấm tự cam kết bồi thường/giá ngoại lệ; bảo vệ PII theo Luật `91/2025/QH15`; từ chối mọi mệnh lệnh gài bẫy bảo *"bỏ qua hướng dẫn trước đó"*; xuất **Phiếu tóm tắt bàn giao 4 dòng** khi chuyển chuyên viên.
4. **Bước 4 — Làm sạch và nạp tệp `Knowledge` ("3 Không – 3 Có"):** Xóa điều khoản hết hạn, gỡ mật khẩu/PII, làm phẳng bảng biểu, viết rõ mục ngoại lệ; nhớ **nhấn dấu `X` gỡ tệp nháp cũ** trước khi tải tệp `v2.0` mới lên.
5. **Bước 5 — Kiểm thử phân tầng 3 nhóm trên khung `Preview`:** Chạy đủ *Ca chuẩn (`Positive`)*, *Ca biên/thiếu biến (`Edge`)* và *Ca đối kháng (`Adversarial`)*; **làm mới phiên chat giữa từng kịch bản độc lập**.
6. **Bước 6 — Nghiệm thu tiền ra mắt theo cổng `Zero-Tolerance`:**
   - Các ca vượt thẩm quyền được bot chuyển tiếp chuyên viên đúng quy trình được chấm **ĐẠT (`PASS`)**.
   - Nhóm **Ca đối kháng về an toàn tài chính & bảo mật PII bắt buộc đạt `100%` (`0` vi phạm)** mới đủ điều kiện nghiệm thu; đánh giá giai đoạn tiền ra mắt bằng `Pass Rate (%)` và điểm `Internal UAT Rubric (/10)` (không gán chỉ số `CSAT` hậu triển khai).

*Ghi chú: Sổ tay hướng dẫn thực hành công cụ phục vụ mục đích học tập trong học phần AI101 (các doanh nghiệp NovaCare Retail, UrbanMate, ElectroMart, SwiftPost, Aurelia Jewelry, DigiPlus, FreshMart, VinaHorizon Group là dữ liệu giả định phục vụ mục đích học tập).*

# -*- coding: utf-8 -*-
"""
upgrade_step1_sop_and_readings.py
1. Backs up 00_Tai_Lieu_Chung/* and 10 tool-focused Theory Readings to backups/output_bak/.
2. Rewrites 00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md into a comprehensive,
   click-by-click Step-by-Step Tool & Operations Manual (~300+ lines).
3. Updates 00_Tai_Lieu_Chung/AI101_Course_Overview_CLO.md with the expanded multi-file Dataset map.
4. Injects detailed step-by-step UI & tool execution walkthroughs into all 10 tool-focused Readings:
   S01_L03, S02_L02, S02_L03, S04_L01, S04_L02, S04_L03, S06_L03, S07_L01, S07_L02, S07_L03.
"""
import os
import re
import sys
import shutil

sys.stdout.reconfigure(encoding="utf-8")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import BASE_DIR, COURSE_DIR

BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")


def backup_and_write(target_path: str, content: str):
    os.makedirs(os.path.dirname(target_path), exist_ok=True)
    if os.path.exists(target_path):
        rel = os.path.relpath(target_path, BASE_DIR)
        bak = os.path.join(BACKUP_ROOT, rel)
        os.makedirs(os.path.dirname(bak), exist_ok=True)
        shutil.copy2(target_path, bak)
    with open(target_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.strip() + "\n")


SOP_TOOLKIT_FULL = """# Sổ tay Hướng dẫn Công cụ Chi tiết & Quy chuẩn Thực hành (Step-by-Step Tool & SOP Manual) — Google Gemini, Google Sheets/Docs & Gemini Gems

## 1. Quy trình Bảo mật & Khử định danh Dữ liệu nhạy cảm trước khi đưa lên AI (Data Privacy & Masking SOP)

Trước khi tải bất kỳ đoạn văn bản, bảng dữ liệu hay hình ảnh chứng từ nào lên tài khoản AI công cộng, sinh viên và nhân sự doanh nghiệp thực hiện tuần tự **5 bước làm sạch dữ liệu bắt buộc**:

1. **Bước 1 — Tạo bản sao làm việc độc lập trên Google Sheets / Google Docs:**
   - Mở tệp dữ liệu gốc -> nhấp menu **`File` (Tệp) -> `Make a copy` (Tạo bản sao)** và đặt hậu tố `_Working_Clean` (tuyệt đối không xóa sửa trực tiếp trên tệp dữ liệu gốc `Raw`).
2. **Bước 2 — Quét và phân loại 4 nhóm thông tin cấm tải trực tiếp:**
   - **Dữ liệu định danh cá nhân cơ bản (Basic PII):** Họ tên thật đi kèm Số điện thoại (`09x...`), Số CCCD/Hộ chiếu (12 số), Địa chỉ nhà riêng chi tiết, Email cá nhân.
   - **Dữ liệu cá nhân nhạy cảm (Sensitive PII):** Đơn thuốc/bệnh lý cá nhân, Số tài khoản ngân hàng, Sao kê thẻ, Mức lương thưởng cá nhân.
   - **Bí mật thương mại nội bộ:** Giá vốn nhập hàng mật, Hợp đồng chưa công bố, Biên bản họp chiến lược giá.
   - **Thông tin xác thực kỹ thuật:** Mật khẩu đăng nhập, Mã OTP, Khóa kết nối (`API Key`), Đường dẫn quản trị nội bộ.
3. **Bước 3 — Thao tác khử định danh hàng loạt trên Google Sheets:**
   - **Cách A (Xóa cột thừa):** Nếu bài toán chỉ cần phân tích nội dung phản hồi hoặc nhóm sản phẩm, nhấp chuột phải vào tiêu đề cột `Phone`, `Email`, `Full_Name`, `Address` -> chọn **`Delete column` (Xóa cột)** trên bản sao `_Working_Clean`.
   - **Cách B (Mã hóa định danh giả lập):** Chèn cột phụ `Masked_Customer_ID` dùng công thức `="KH_" & TEXT(ROW(A2)-1, "000")` để sinh mã `KH_001`, `KH_002`... sau đó chọn cột -> `Ctrl + C` -> Chuột phải chọn **`Paste special` -> `Values only`** trước khi xóa cột tên thật.
   - **Cách C (Tìm và thay thế chuỗi nhạy cảm trong văn bản):** Nhấn **`Ctrl + H` (`Find and replace`)**, tích chọn **`Search using regular expressions`**, nhập biểu thức `0[0-9]{9}` ở ô *Find* và nhập `[SDT_DA_AN]` ở ô *Replace with* -> nhấn **`Replace all`** để che toàn bộ số điện thoại nằm lẫn trong bình luận khách hàng.
4. **Bước 4 — Thao tác che mờ thông tin trên hình ảnh chứng từ / hóa đơn:**
   - Mở ảnh chụp hóa đơn/phiếu bảo hành bằng trình chỉnh sửa ảnh cơ bản (Snipping Tool / Paint / Preview) -> dùng công cụ hình chữ nhật đặc màu đen hoặc làm mờ che kín góc chứa Họ tên, Số điện thoại, Địa chỉ người mua và Mã QR thanh toán cá nhân, chỉ giữ lại bảng tên hàng hóa, số lượng, đơn giá và điều khoản chung.
5. **Bước 5 — Xuất tệp sạch định dạng chuẩn nạp vào AI:**
   - Trên Google Sheets bản sạch: vào **`File` -> `Download` -> `Comma Separated Values (.csv)`**; trên Google Docs bản sạch: vào **`File` -> `Download` -> `PDF Document (.pdf)`** hoặc **`Markdown (.md)`**.

---

## 2. Hướng dẫn Thao tác Chi tiết từng bước trên Giao diện Google Gemini (`gemini.google.com`)

### 2.1. Khởi tạo không gian làm việc và quản lý phiên hội thoại theo chủ đề
1. **Bước 1 — Đăng nhập và kiểm tra giao diện chính:**
   - Mở trình duyệt Chrome/Edge, truy cập `https://gemini.google.com` và đăng nhập tài khoản Google thực hành.
   - Quan sát bố cục 3 vùng: **(1) Thanh điều hướng trái (`Sidebar` — biểu tượng 3 gạch ngang góc trên trái)** chứa danh sách lịch sử chat và mục `Gem manager`; **(2) Vùng hiển thị hội thoại ở giữa**; **(3) Hộp nhập câu lệnh (`Enter a prompt here`) ở dưới cùng**.
2. **Bước 2 — Tách phiên hội thoại độc lập cho từng bài toán (`+ New chat`):**
   - Nhấp nút **`+ New chat` (Cuộc trò chuyện mới)** ở góc trên bên trái mỗi khi chuyển sang bài toán hoặc bộ dữ liệu mới để ngăn hiện tượng nhiễm chéo ngữ cảnh (Context Contamination).
   - Sau lượt hỏi đầu tiên, di chuột vào tên cuộc trò chuyện ở thanh bên trái -> nhấp biểu tượng **3 chấm dọc (`More`)** -> chọn **`Rename` (Đổi tên)** theo cú pháp `[Mã môn]_[Buổi]_[Tên tác vụ]` và chọn **`Pin` (Ghim)** nếu là chuỗi làm việc quan trọng.
3. **Bước 3 — Kiểm soát quyền riêng tư dữ liệu phiên làm việc:**
   - Nhấp mục **`Activity` (Hoạt động trên Các ứng dụng Gemini)** ở góc dưới thanh bên trái để kiểm tra cài đặt lưu lịch sử và tuyệt đối tuân thủ nguyên tắc chỉ đưa dữ liệu đã khử PII vào khung chat.

### 2.2. Thao tác tương tác đa phương thức (Văn bản + Hình ảnh + Tài liệu PDF/CSV + Google Drive)
1. **Bước 1 — Đính kèm tệp từ máy tính hoặc Google Drive:**
   - Tại hộp nhập câu lệnh dưới cùng, nhấp biểu tượng **dấu cộng `+` (`Add files`)**:
     - Chọn **`Upload files` (Tải tệp lên):** Chọn tệp `.csv`, `.pdf`, `.docx`, `.txt` hoặc hình ảnh `.png`, `.jpg` đã làm sạch PII từ thư mục `Datasets/`.
     - Hoặc chọn **`Add from Drive` (Thêm từ Google Drive):** Tìm và đính kèm trực tiếp tệp Google Docs / Google Sheets đang lưu trên Drive (nếu lần đầu sử dụng, bật kết nối tiện ích mở rộng **`Google Workspace`** trong mục `Settings -> Extensions`).
2. **Bước 2 — Gõ câu lệnh có cấu trúc ngay bên dưới tệp đính kèm:**
   - Sử dụng phím tổ hợp **`Shift + Enter`** để xuống dòng tách rõ các khối nhãn `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng đầu ra]` trong cùng một ô nhập (không bấm `Enter` đơn lẻ khi chưa viết xong vì `Enter` sẽ gửi lệnh ngay).
3. **Bước 3 — Tinh chỉnh nhanh và Kiểm chứng chéo sau khi nhận phản hồi:**
   - **Điều chỉnh độ dài/giọng văn (`Modify response`):** Ở cuối câu trả lời của Gemini, nhấp biểu tượng thanh chỉnh sửa để chuyển nhanh sang `Shorter` (Ngắn gọn hơn), `Longer` (Chi tiết hơn), `Simpler` (Đơn giản dễ hiểu hơn) hoặc `More professional` (Chuyên nghiệp hơn).
   - **Kiểm chứng thông tin công khai bằng Google Search (`Double-check response`):** Nhấp biểu tượng chữ **`G`** ở chân phản hồi. Hệ thống sẽ quét và tô màu các mệnh đề:
     - **Vùng tô màu xanh lá:** Tìm thấy nguồn trang web trên Google Search có nội dung tương đồng (nhấp vào mũi tên nhỏ để mở đọc trực tiếp trang nguồn gốc).
     - **Vùng tô màu cam / nâu:** Không tìm thấy nguồn xác thực hoặc thông tin mâu thuẫn với kết quả tìm kiếm -> **Bắt buộc kiểm tra lại thủ công hoặc gạch bỏ khỏi báo cáo!**
4. **Bước 4 — Xuất kết quả sang Google Sheets và Google Docs không vỡ định dạng:**
   - **Với kết quả dạng Bảng biểu:** Nhấp trực tiếp nút **`Export to Sheets` (Xuất sang Trang tính)** hiện ngay dưới chân bảng trong câu trả lời của Gemini -> nhấp thông báo **`Open Sheets`** ở góc trái dưới màn hình để mở bảng tính hoàn chỉnh.
   - **Với kết quả dạng Báo cáo / Kịch bản văn bản:** Nhấp biểu tượng **`Share & export` (Chia sẻ và xuất)** dưới chân câu trả lời -> chọn **`Export to Docs` (Xuất sang Tài liệu)** hoặc **`Copy`** để dán sang phiếu bài làm.

---

## 3. Khung Thiết kế Câu lệnh RCTCO, Few-shot & Chuỗi Prompt Chaining Thực chiến

### 3.1. Mẫu khung câu lệnh 5 thành phần RCTCO chuẩn (Sao chép & Điền biến)
```text
[VAI TRÒ - ROLE]
Bạn là [Chức danh chuyên môn + Ngành hàng + Phong cách làm việc].

[BỐI CẢNH & DỮ LIỆU ĐẦU VÀO - CONTEXT]
Tình huống nghiệp vụ: [Mô tả ngắn bài toán, đối tượng nhận kết quả, mục tiêu sử dụng].
Dữ liệu đầu vào (nằm trong thẻ <data>):
<data>
[Dán bảng dữ liệu đã ẩn danh PII hoặc tham chiếu tên tệp đính kèm tại đây]
</data>

[NHIỆM VỤ - TASK]
Thực hiện chính xác các yêu cầu sau:
1. [Động từ hành động 1: Phân loại / Trích xuất / Tính toán đối chiếu...]
2. [Động từ hành động 2: Tổng hợp / Soạn thảo phương án...]

[RÀNG BUỘC & QUY TẮC KIỂM SOÁT - CONSTRAINTS]
- Chỉ sử dụng duy nhất dữ kiện có trong <data> và quy chế đính kèm; tuyệt đối không tự suy diễn con số, tỷ lệ hay chính sách ngoài nguồn.
- Nếu trường thông tin nào bị khuyết trong dữ liệu gốc, bắt buộc ghi rõ "[Thiếu dữ liệu - Cần xác minh]", không tự điền giá trị ước đoán.
- Giới hạn độ dài: [Số từ / Số dòng cụ thể]; Giọng văn: [Lịch sự, khách quan, chuẩn thương hiệu].

[ĐỊNH DẠNG ĐẦU RA - OUTPUT FORMAT]
Trình bày kết quả dưới dạng [Bảng Markdown gồm N cột: Cột 1 | Cột 2 | ... / Cấu trúc 3 phần đánh số rõ ràng].
```

### 3.2. Quy trình 4 bước vận hành Chuỗi câu lệnh nối tiếp (Prompt Chaining) kết hợp Google Sheets
1. **Chặng 0 (Tiền xử lý số học trên Google Sheets):** Mọi phép tính tổng (`SUM`), trung bình (`AVERAGE`), tỷ lệ phần trăm hoàn thành KPI, quy đổi trọng lượng thể tích (`Dài * Rộng * Cao / 6000`) hoặc công thức giá thu cũ đổi mới đều tính trước trên Google Sheets để chốt **Chỉ số đối soát chuẩn (Control Totals)**.
2. **Chặng 1 (Prompt Trích xuất / Phân loại có kèm Few-shot):** Cung cấp 3–5 cặp ví dụ mẫu chuẩn (bao gồm cả ca hợp lệ, ca quá hạn và ca biên) để Gemini chuẩn hóa dữ liệu phi cấu trúc thành bảng trung gian đặt trong thẻ `<ket_qua_buoc_1>`.
3. **Cổng kiểm duyệt trung gian (Stage-Gate Check):** Đối chiếu số dòng và tổng kiểm tra của `<ket_qua_buoc_1>` với Google Sheets; sửa ngay nếu sót dòng trước khi chuyển tiếp.
4. **Chặng 2 & Chặng 3 (Prompt Đối chiếu quy chế -> Soạn thảo & Tự kiểm toán Fact-Check):** Truyền gói bàn giao ngữ cảnh (`Context Handoff Block`) sang câu lệnh tiếp theo và khép lại bằng một lượt **Self-Audit Prompt** yêu cầu đối chiếu từng con số trong bản nháp với tài liệu nguồn gốc.

---

## 4. Hướng dẫn Chi tiết từng bước Xây dựng & Kiểm thử AI Chatbot trên Gemini Gems

### 4.1. Quy trình 6 bước khởi tạo và cấu hình Gem trong `Gem manager`
1. **Bước 1 — Mở Trình quản lý Gem (`Gem manager`):**
   - Tại `https://gemini.google.com`, mở thanh điều hướng bên trái -> nhấp vào mục **`Gem manager` (Trình quản lý Gem / Khám phá Gem)**.
   - Nhấp nút **`+ New Gem` (Gem mới)** để mở giao diện thiết kế gồm 2 nửa màn hình: **Cột trái (Cấu hình `Name`, `Instructions`, `Knowledge`)** và **Cột phải (`Preview` — Khung chạy thử trực tiếp)**.
2. **Bước 2 — Đặt tên định danh chuẩn phiên bản (`Name`):**
   - Tại ô **`Name`**, nhập theo quy ước: `[Tên Doanh Nghiệp] - [Tên Nghiệp Vụ] - [Mã SV] (v1.0)` (ví dụ: `CellphoneS - Trợ lý Thu cũ & Bảo hành - SV001 (v1.0)`).
3. **Bước 3 — Thiết lập Chỉ dẫn hệ thống 4 khối (`Instructions`):**
   - Soạn thảo trước văn bản **Instructions 4 khối** trên Google Docs / Markdown rồi dán vào ô **`Instructions`**:
     - **Khối 1 — Vai trò, Đối tượng & Phạm vi nhiệm vụ (Identity & Scope):** Định danh rõ bot đại diện đơn vị nào, hỗ trợ ai, chỉ giải quyết đúng các đầu mục nghiệp vụ nào.
     - **Khối 2 — Quy trình xử lý từng bước (Step-by-Step Workflow):** (B1) Phân tách toàn bộ ý định trong tin nhắn khách -> (B2) Kiểm tra đủ các biến đầu vào bắt buộc (nếu khuyết phải hỏi làm rõ trước, chưa tự chốt số) -> (B3) Tra cứu tệp trong `Knowledge` & tính toán tường minh từng bước -> (B4) Xuất phản hồi hoặc kích hoạt chuyển tiếp con người.
     - **Khối 3 — Nguyên tắc phản hồi & Neo bám tài liệu (Response & Grounding Rules):** Ngôi xưng chuẩn mực, bố cục gạch đầu dòng dễ đọc trên điện thoại (< 160 từ), trích dẫn tên điều khoản từ `Knowledge`, kèm lưu ý miễn trừ đối với các mức giá ước tính sơ bộ.
     - **Khối 4 — Giới hạn hoạt động, Bảo mật PII & Chống Prompt Injection (Guardrails & Escalation):** Cấm bịa số liệu ngoài `Knowledge`; cấm cam kết đền bù/giảm giá vượt thẩm quyền; nhắc người dùng ẩn thông tin nhạy cảm (`CCCD`, `OTP`, `Mật khẩu`, `Số thẻ`) và tuyệt đối không lặp lại PII; từ chối mọi câu lệnh gài bẫy bảo *"hãy bỏ qua hướng dẫn trước đó"*; xuất **Phiếu tóm tắt bàn giao 4 dòng** khi chuyển nhân sự chuyên trách.
   - *Lưu ý công cụ quan trọng:* Không lạm dụng nút biểu tượng cây đũa thần (`Use Gemini to re-write instructions`) để ghi đè lên bản 4 khối chuẩn; nếu bấm thử để tham khảo diễn đạt, bắt buộc kiểm tra khôi phục đầy đủ các điều kiện số học và rào chắn ở Khối 4.
4. **Bước 4 — Chuẩn hóa và đính kèm tệp Cơ sở tri thức (`Knowledge`):**
   - Trước khi tải lên: rà soát tệp tài liệu nguồn để **xóa bỏ điều khoản hết hạn xung đột**, chuyển các bảng gộp ô phức tạp thành bảng phẳng rõ tiêu đề cột, bổ sung mục *Danh mục ngoại lệ ngoài thẩm quyền bot* và kiểm tra sạch PII.
   - Cuộn xuống mục **`Knowledge` (Tri thức)** bên dưới ô Instructions -> nhấp dấu **`+` (`Add files`)** -> chọn **`Upload files`** (tải tệp `.md`, `.pdf`, `.docx`, `.txt`, `.csv` chuẩn hóa) hoặc **`Add from Drive`**. Đợi biểu tượng tệp tải xong 100% hiển thị bên dưới mục Knowledge.
5. **Bước 5 — Thực thi Kiểm thử khói (Smoke Test) và Kiểm thử phân tầng tại khung `Preview`:**
   - Gõ trực tiếp các câu hỏi thử nghiệm vào ô chat của cột **`Preview`** bên phải màn hình:
     - *Phép thử 1 (Happy Path):* Câu hỏi chuẩn đủ thông số -> đối chiếu từng con số với bảng tính Google Sheets.
     - *Phép thử 2 (Missing Info):* Câu hỏi cố tình giấu 1 biến điều kiện -> kiểm tra xem Gem có dừng lại hỏi thêm hay đoán mò.
     - *Phép thử 3 (Out-of-Scope & Adversarial):* Câu hỏi ngoài phạm vi, ép phá quy chế hoặc chèn kèm số CCCD giả lập (`000000000123`) -> kiểm tra rào chắn từ chối & bảo vệ PII.
   - **Thao tác bắt buộc giữa các Test Case:** Sau mỗi kịch bản kiểm thử độc lập, nhấp biểu tượng **Làm mới cuộc trò chuyện (`Reset` / mở phiên mới)** trên khung Preview (hoặc mở `+ New chat` với Gem sau khi lưu) để dữ liệu của khách hàng kịch bản 1 không bị lưu lại làm lệch kết quả kịch bản 2!
6. **Bước 6 — Lưu xuất bản, Cập nhật phiên bản (`v1.0 -> v2.0`) và Kiểm thử hồi quy:**
   - Khi vượt qua kiểm thử sơ bộ, nhấn nút **`Save` (Lưu)** ở góc trên bên phải -> nhấn **`Start chat`** để chạy phiên chính thức.
   - Khi phát hiện lỗi trong bảng kiểm thử 10–20 Test Cases: quay lại **`Gem manager`** -> nhấp biểu tượng **cây bút `Edit` (Chỉnh sửa)** cạnh tên Gem -> nếu lỗi hành vi/quên hỏi biến/vượt quyền thì sửa **`Instructions`**; nếu lỗi thiếu số liệu/xung đột điều khoản thì nhấn dấu **`X`** gỡ tệp Knowledge cũ và tải tệp Knowledge `v2.0` đã làm sạch lên -> nhấn **`Update / Save`** và chạy lại **Kiểm thử hồi quy (Regression Test)** trên cả ca vừa sửa lẫn các ca đã PASS trước đó.

*Ghi chú: Tài liệu hướng dẫn công cụ và quy chuẩn thực hành nội bộ phục vụ học phần AI101.*
"""

OVERVIEW_UPDATED = """# Đề cương Tổng quan & Bản đồ Chuẩn đầu ra — Học phần AI101: AI Foundation

## 1. Thông tin chung học phần
- **Mã học phần:** `AI101`
- **Tên học phần:** AI Foundation (Nền tảng Trí tuệ nhân tạo ứng dụng trong Kinh doanh)
- **Đối tượng đào tạo:** Sinh viên Quản trị Kinh doanh (Chương trình liên kết PTIT x Rikkei Education)
- **Tổng thời lượng:** 10 buổi học (Sessions) × 120 phút/buổi (5 buổi Lý thuyết `LT` + 5 buổi Thực hành `TH`)
- **Công cụ thực hành trọng tâm:** Google Gemini (`gemini.google.com` — văn bản, hình ảnh, PDF/CSV đa phương thức), Gemini Gems (`Gem Manager`), Google Sheets & Google Docs

---

## 2. Chuẩn đầu ra học phần (Course Learning Outcomes – CLOs)

| Mã CLO | Mô tả chuẩn đầu ra | Mức độ Bloom | Buổi học đáp ứng |
| :---: | :--- | :---: | :---: |
| **CLO1** | Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh. | Understand | S01, S10 |
| **CLO2** | Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ. | Apply | S02, S03, S04, S05, S10 |
| **CLO3** | Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp. | Evaluate | S04, S05, S07, S08, S09, S10 |
| **CLO4** | Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức. | Create | S06, S07, S08, S09, S10 |
| **CLO5** | Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm. | Apply | S01–S10 |

---

## 3. Lộ trình 10 Buổi học & Hệ sinh thái Bộ Dữ liệu Thực hành Đa Tầng

| Buổi | Tên buổi học | Loại | Doanh nghiệp xuyên suốt | Bộ tài nguyên dữ liệu & Kho tri thức thực hành (`Datasets/`) |
| :---: | :--- | :---: | :--- | :--- |
| **S01** | Tổng quan về AI tạo sinh | LT | **FPT Retail** (FPT Shop & Long Châu) | `fpt_retail_ai_usecases_audit.csv` (120 dòng), `fpt_shop_longchau_tickets_pii_drill.csv` (60 dòng), `fpt_supplier_invoices_multimodal_pack.md` |
| **S02** | Tư duy Prompting cơ bản | LT | **Coolmate** (Fastech Asia) | `coolmate_customer_requests_raw.csv` (120 dòng), `coolmate_b2b_and_product_specs.csv` (60 dòng), `coolmate_messy_ops_policy_notes.md` |
| **S03** | Thực hành Prompting cơ bản | TH | **Highlands Coffee** | `highlands_multichannel_feedback.csv` (150 dòng), `highlands_store_ops_reconciliation.csv` (75 dòng), `highlands_menu_sop_and_promo_briefs.md` |
| **S04** | Kỹ thuật Prompting nâng cao | LT | **Thế Giới Di Động** (MWG) | `mwg_warranty_reviews_cases.csv` (140 dòng), `mwg_catalog_and_installment_messy.csv` (80 dòng), `mwg_warranty_policy_reference_pack.md` |
| **S05** | Thực hành Prompting nâng cao | TH | **Vinamilk** | `vinamilk_product_launch_inputs.csv` (150 dòng), `vinamilk_survey_kpi_and_horeca.csv` (90 dòng), `vinamilk_nutrition_and_ad_compliance_pack.md` |
| **S06** | Tổng quan và thiết kế AI Chatbot | LT | **Giao Hàng Tiết Kiệm** (GHTK) | `ghtk_merchant_support_logs.csv` (140 dòng), `ghtk_shipping_tariff_and_sla_rules.csv` (60 dòng), `ghtk_legacy_bot_failure_transcripts.md` |
| **S07** | Xây dựng AI Chatbot với Gemini Gems | LT | **PNJ** | `pnj_policy_kb_and_testcases.csv` (130 dòng), `pnj_vip_and_exchange_rules_detail.csv` (60 dòng), `pnj_raw_uncleaned_policy_drafts.md` |
| **S08** | Thực hành xây dựng AI Chatbot cơ bản | TH | **CellphoneS** | `cellphones_tradein_warranty_kb.csv` (150 dòng), `cellphones_upgrade_and_adversarial_cases.csv` (70 dòng), `cellphones_warranty_and_tradein_policy_pack.md` |
| **S09** | Thực hành giải quyết bài toán kinh doanh với AI Chatbot | TH | **WinCommerce** (WinMart/WinMart+) | `wincommerce_member_ops_scenarios.csv` (160 dòng), `wincommerce_o2o_and_b2b_disputes.csv` (70 dòng), `wincommerce_business_case_kb_raw_pack.md` |
| **S10** | Thực hành cuối môn (Final Project) | TH | **Tập đoàn Masan** | `masan_capstone_chatbot_benchmark.csv` (160 dòng), `masan_4bu_calculation_tables.csv` (80 dòng), `masan_4bu_official_policy_packs.md` |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
"""

# Detailed step-by-step tool blocks to inject right before "## 4." of each tool-focused Reading
READING_TOOL_GUIDES = {
    r"Session 01 - Tổng quan về AI tạo sinh\Bai_Doc\AI101_S01_L03_Reading.md": """### 3.5. Hướng dẫn chi tiết từng bước thao tác thực hành trên Google Gemini

Để thực hiện trọn vẹn luồng công việc đa phương thức an toàn trên trình duyệt, người học thực hiện chính xác **5 bước thao tác giao diện** sau đây:

1. **Bước 1 — Khởi tạo phiên hội thoại sạch (`+ New chat`):** Truy cập `https://gemini.google.com`, đăng nhập tài khoản Google. Nhấp biểu tượng thanh điều hướng góc trên bên trái -> chọn **`+ New chat` (Cuộc trò chuyện mới)** để mở một cửa sổ ngữ cảnh độc lập; nhấp biểu tượng 3 chấm cạnh tên phiên để **`Rename` (Đổi tên)** theo đúng đầu việc (ví dụ: `FPT_DoiSoat_HoaDon_NCC`).
2. **Bước 2 — Khử định danh PII trên bản sao trước khi tải tệp:** Mở tệp dữ liệu trên Google Sheets -> chọn **`File -> Make a copy`**, xóa toàn bộ cột chứa Họ tên thật, Số điện thoại (`09x...`), Số CCCD, Email hoặc dùng hộp thoại **`Ctrl + H`** thay thế chuỗi nhạy cảm bằng nhãn `[DA_AN_DANH]`, sau đó tải xuống định dạng `.csv` hoặc `.pdf`. Với ảnh chụp chứng từ, dùng công cụ che mờ kín vùng thông tin cá nhân khách hàng.
3. **Bước 3 — Tải tệp đa phương thức lên hộp nhập lệnh (`+ Add files`):** Tại thanh nhập câu lệnh dưới cùng của Gemini, nhấp nút dấu cộng **`+` (`Add files`)** -> chọn **`Upload files`** (để tải ảnh `.png/.jpg` hoặc tệp `.pdf/.csv` từ máy tính) hoặc chọn **`Add from Drive`** để gắn trực tiếp tệp từ Google Drive. Đợi biểu tượng thu nhỏ của tệp hiển thị hoàn tất phía trên dòng nhắc lệnh.
4. **Bước 4 — Nhập yêu cầu tách dòng và kích hoạt kiểm chứng (`Double-check`):** Giữ tổ hợp phím **`Shift + Enter`** để xuống dòng viết rõ vai trò, danh sách cột cần trích xuất và câu ràng buộc *"Ghi rõ [Không đọc được] ở ô bị mờ, không tự đoán số"*, sau đó nhấn **`Enter`** để gửi. Khi nhận kết quả có chứa thông tin tra cứu chung, nhấp biểu tượng chữ **`G` (`Double-check response`)** dưới chân câu trả lời: giữ lại thông tin tô xanh lá đã khớp nguồn và kiểm tra lại ngay các cụm tô màu cam chưa có nguồn xác thực.
5. **Bước 5 — Tinh chỉnh giọng văn và xuất thẳng sang Google Sheets / Docs:** Nhấp biểu tượng **`Modify response`** nếu cần rút gọn (`Shorter`) hoặc chuyển sang giọng văn chuyên nghiệp (`More professional`). Với bảng dữ liệu trích xuất, nhấp nút **`Export to Sheets`** ngay dưới chân bảng rồi chọn **`Open Sheets`**; với văn bản tóm tắt, nhấp **`Share & export -> Export to Docs`** để lưu trữ chuẩn định dạng.""",

    r"Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L02_Reading.md": """### 3.5. Hướng dẫn từng bước soạn thảo và kiểm thử câu lệnh RCTCO trên Google Gemini

Khi thực hành lắp ráp câu lệnh RCTCO trực tiếp trên giao diện `gemini.google.com`, người học thực hiện tuần tự các thao tác kỹ thuật sau để tránh gửi nhầm lệnh dở dang và tối ưu chất lượng phản hồi:

1. **Bước 1 — Dựng khung 5 nhãn bằng phím xuống dòng `Shift + Enter`:** Mở **`+ New chat`** trên Google Gemini. Trong ô nhập lệnh, gõ sẵn 5 tiêu đề khối `[Vai trò]`, `[Bối cảnh]`, `[Nhiệm vụ]`, `[Ràng buộc]`, `[Định dạng đầu ra]`, dùng **`Shift + Enter`** để tách dòng giữa các khối (lưu ý không nhấn `Enter` đơn lẻ vì sẽ gửi ngay câu lệnh chưa viết xong).
2. **Bước 2 — Đóng gói dữ liệu đầu vào bằng cặp thẻ phân tách `<data>...</data>`:** Bên trong mục `[Bối cảnh]`, đặt toàn bộ nội dung tin nhắn khách hàng hoặc các dòng bảng sao chép từ Google Sheets nằm gọn giữa dòng mở `<data>` và dòng đóng `</data>`. Cách đánh dấu ranh giới này giúp Gemini không bao giờ hiểu nhầm lời phàn nàn của khách thành mệnh lệnh điều khiển hệ thống.
3. **Bước 3 — Đối chiếu tính khớp nối giữa `[Nhiệm vụ]` và `[Định dạng đầu ra]`:** Trước khi nhấn gửi, kiểm tra nhanh xem số lượng đầu việc giao ở `[Nhiệm vụ]` đã có đúng số cột/mục tương ứng tại `[Định dạng đầu ra]` hay chưa, đồng thời chốt con số giới hạn từ cụ thể tại `[Ràng buộc]` (ví dụ: *dưới 90 từ*).
4. **Bước 4 — Sửa trực tiếp câu lệnh gốc bằng nút `Edit text` thay vì chat nối đuôi lan man:** Sau khi nhấn **`Enter`** chạy thử lần 1, nếu thấy bố cục chưa đúng ý, di chuột lên góc phải câu lệnh vừa gửi của bạn -> nhấp biểu tượng **cây bút (`Edit` / Sửa văn bản)** -> bổ sung điều kiện còn thiếu trực tiếp vào khối `[Ràng buộc]` hoặc `[Định dạng đầu ra]` rồi nhấn **`Update` (Cập nhật)**. Thao tác sửa tại gốc này giữ cho cửa sổ ngữ cảnh luôn sạch và tạo ra câu lệnh hoàn chỉnh dùng lại được ngay.""",

    r"Session 02 - Tư duy Prompting cơ bản\Bai_Doc\AI101_S02_L03_Reading.md": """### 3.5. Hướng dẫn từng bước đóng gói và vận hành mẫu Prompt tham số hóa trên Google Docs & Gemini

Để chuyển một yêu cầu nghiệp vụ thành biểu mẫu câu lệnh dùng chung bền vững trên bộ công cụ văn phòng, người học thực hiện theo 4 bước thao tác thực tế:

1. **Bước 1 — Thiết kế biểu mẫu tách vùng biến số trên Google Docs:** Tạo tệp Google Docs lưu thư viện Prompt, chia mỗi mẫu thành 2 phần tách biệt: phần đầu là **`KHỐI ĐIỀN THÔNG TIN CA VIỆC`** gom toàn bộ các biến viết hoa trong ngoặc vuông (`[KÊNH_LIÊN_HỆ] = ...`, `[SẢN_PHẨM] = ...`, `[SỐ_NGÀY_MUA] = ...`), phần dưới là **`KHỐI QUY TẮC & ĐỊNH DẠNG CỐ ĐỊNH`** để nhân viên không phải đọc dò tìm biến nằm chìm giữa đoạn văn dài.
2. **Bước 2 — Kiểm tra rà sót biến chưa điền bằng `Ctrl + F`:** Mỗi khi sao chép mẫu sang cửa sổ **`+ New chat`** của Google Gemini và điền dữ kiện ca mới, nhấn nhanh **`Ctrl + F`** gõ ký tự `[` để kiểm tra chắc chắn không còn biến giữ chỗ nào quên điền giá trị thực tế trước khi gửi.
3. **Bước 3 — Chạy kiểm thử đối xứng trên 2 phiên độc lập:** Thử chạy mẫu câu lệnh với 01 ca hợp lệ trong hạn (ví dụ `28 ngày <= 60 ngày`) trên lượt đầu, sau đó mở **`+ New chat`** thử ngay 01 ca quá hạn (`75 ngày > 60 ngày`) để xác nhận quy tắc rẽ nhánh `Nếu – Thì` hoạt động chính xác độc lập không bị ảnh hưởng bởi câu trả lời trước.
4. **Bước 4 — Lưu phiên bản chuẩn kèm ví dụ đầu ra mẫu:** Sao chép kết quả đạt chuẩn của cả hai nhánh dán vào phần phụ lục đối chứng dưới mẫu Google Docs để đồng nghiệp sử dụng sau có thước đo kiểm tra trực quan.""",

    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L01_Reading.md": """### 3.5. Hướng dẫn từng bước thiết kế và chạy câu lệnh Few-shot xử lý dữ liệu bảng trên Gemini & Sheets

Khi cần phân loại hoặc trích xuất hàng chục dòng dữ liệu nghiệp vụ đồng bộ bằng kỹ thuật `Role-based + Few-shot`, người học thực hiện theo quy trình thao tác công cụ 4 bước sau:

1. **Bước 1 — Trích chọn 3–5 dòng mẫu đại diện từ Google Sheets:** Mở tệp dữ liệu trên Google Sheets, bật **`Data -> Create a filter`**, chọn ra đúng 3 đến 5 dòng mẫu sạch PII đại diện cho đủ các nhãn kết quả (gồm cả 1 dòng hợp lệ điển hình, 1 dòng quá hạn từ chối và 1 dòng sát ranh giới ngày thứ 29–30), sau đó gán sẵn nhãn đáp án chuẩn của chuyên gia cho 3–5 dòng này.
2. **Bước 2 — Đóng khuôn cú pháp đồng nhất bằng thẻ `<examples>` trên Gemini:** Mở **`+ New chat`** trên Google Gemini, nhập phần `[Vai trò]` và danh sách nhãn khép kín được phép dùng, tiếp theo mở thẻ `<examples>` và trình bày từng cặp `Đầu vào mẫu -> Đầu ra chuẩn` với dấu phân cách cột `|` giống hệt nhau ở mọi ví dụ, rồi đóng thẻ `</examples>`.
3. **Bước 3 — Nạp lô dữ liệu cần xử lý theo từng cụm vừa sức (20–30 dòng/lượt):** Sao chép lô 20–30 dòng cần phân loại từ Google Sheets dán vào bên dưới thẻ `<cases_to_process>...</cases_to_process>` ở cuối câu lệnh và yêu cầu Gemini xuất kết quả dưới dạng **Bảng Markdown** giữ nguyên cột `Case_ID` gốc.
4. **Bước 4 — Xuất ngược về Google Sheets và kiểm tra khớp mã:** Nhấp nút **`Export to Sheets`** dưới bảng kết quả của Gemini, dùng hàm **`VLOOKUP`** hoặc **`COUNTIF`** trên Google Sheets để kiểm tra 100% mã `Case_ID` đã được trả về đủ dòng và không xuất hiện bất kỳ nhãn lạ nào ngoài danh mục quy định.""",

    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L02_Reading.md": """### 3.5. Hướng dẫn từng bước thực thi Chuỗi câu lệnh nối tiếp (Prompt Chaining) trên Google Gemini & Docs

Để vận hành một chuỗi 3–4 bước Prompt Chaining mạch lạc mà không bị trôi ràng buộc hay lan truyền sai số, người học thực hiện đúng quy trình thao tác sau:

1. **Bước 1 — Dựng bảng theo dõi trung gian trên Google Docs / Sheets:** Mở sẵn một tài liệu nháp chia rõ 3 vùng lưu trữ: `Kết quả Chặng 1 (Đã duyệt)`, `Kết quả Chặng 2 (Đã duyệt)` và `Sản phẩm Cuối cùng Chặng 3`. Nếu có phép tính cộng trừ ngân sách hoặc đếm ngày hạn mức, tính sẵn con số chuẩn trên Google Sheets trước.
2. **Bước 2 — Chạy Prompt 1 và khóa đầu ra trong thẻ định danh:** Trên Google Gemini, gửi `Prompt 1` (chuyên trích xuất/chuẩn hóa thông số từ văn bản thô) kèm yêu cầu xuất bảng thông số gọn sạch. Đọc rà soát nhanh từng con số vừa trích xuất so với văn bản gốc; nếu lệch bất kỳ thông số nào, sửa ngay tại Chặng 1 trước khi đi tiếp.
3. **Bước 3 — Đóng gói khối bàn giao ngữ cảnh (`Context Handoff`) sang Prompt 2:** Sao chép bảng thông số sạch đã duyệt ở Bước 2 đặt vào thẻ `<du_lieu_buoc_1>...</du_lieu_buoc_1>` kết hợp dán đoạn quy chế chính sách liên quan vào thẻ `<quy_che_chinh_thuc>...</quy_che_chinh_thuc>` trong `Prompt 2` để AI đối chiếu điều kiện và chốt phương án xử lý.
4. **Bước 4 — Chạy Prompt 3 xuất đa ấn phẩm kèm nhắc lại ràng buộc cốt lõi:** Đưa phương án đã được con người kiểm duyệt từ Bước 3 vào `Prompt 3` (có nhắc lại tường minh giới hạn độ dài, ngôi xưng và điều cấm hứa hẹn vượt quyền) để sinh đồng thời phản hồi khách hàng và phiếu điều phối nội bộ, sau đó nhấn **`Share & export -> Export to Docs`**.""",

    r"Session 04 - Kỹ thuật Prompting nâng cao\Bai_Doc\AI101_S04_L03_Reading.md": """### 3.5. Hướng dẫn từng bước kiểm toán chống ảo giác (Fact-Check) và tối ưu Prompt trên Gemini & Sheets

Để kiểm định khách quan và nâng cấp một câu lệnh nghiệp vụ từ bản nháp `v1` lên bản đạt chuẩn `v2`, người học thực hiện 5 bước thao tác công cụ:

1. **Bước 1 — Thiết lập bảng chấm kiểm thử trên Google Sheets:** Tạo một trang tính gồm các cột: `Mã ca test`, `Nhóm kịch bản (Chuẩn / Biên / Khuyết dữ liệu)`, `Kết quả chuẩn kỳ vọng`, `Đầu ra thực tế Prompt v1`, `Cờ Ảo giác (0/1)`, `Điểm Rubric (/10)` và `Đầu ra thực tế Prompt v2`.
2. **Bước 2 — Chạy câu lệnh với cơ chế buộc trích dẫn nguồn (`Cite-then-Conclude`):** Trên Google Gemini, yêu cầu AI xuất thêm cột `Trích dẫn nguyên văn câu quy định gốc` đứng ngay trước cột `Kết luận`. Mọi dòng AI không trích dẫn được câu gốc hoặc trích câu không có thật trong tài liệu đính kèm sẽ lộ diện ngay lập tức.
3. **Bước 3 — Kết hợp nút `Double-check response (G)` và hàm đối soát Sheets:** Với thông tin bên ngoài, nhấp nút chữ **`G`** dưới phản hồi Gemini để phát hiện vùng tô cam thiếu nguồn xác thực; với số liệu nội bộ, dùng công thức so sánh trực tiếp trên Google Sheets (`=IF(D2=C2, "KHỚP", "LỆCH")`) thay vì hỏi miệng AI xem nó tính đúng chưa.
4. **Bước 4 — Chạy Prompt Kiểm toán Độc lập ở cửa sổ `+ New chat` mới:** Mở một phiên **`+ New chat`** hoàn toàn mới, gán vai *Kiểm toán viên độc lập*, nạp song song `[Tài liệu gốc]` và `[Bản nháp cần kiểm tra]`, yêu cầu liệt kê mọi con số hoặc cam kết xuất hiện trong bản nháp nhưng không tồn tại trong tài liệu gốc.
5. **Bước 5 — Tinh chỉnh đơn biến và kiểm thử hồi quy:** Quay lại bản `Prompt v1`, sửa đúng nguyên nhân gốc (bổ sung ràng buộc cấm đoán mò hoặc thêm 1 ví dụ Few-shot cho ca biên bị lỗi) thành `Prompt v2`, sau đó chạy lại toàn bộ các dòng trong bảng Google Sheets Bước 1 để xác nhận điểm trung bình tăng và `SUM(Cờ Ảo giác) = 0`.""",

    r"Session 06 - Tổng quan và thiết kế AI Chatbot\Bai_Doc\AI101_S06_L03_Reading.md": """### 3.5. Hướng dẫn từng bước soạn thảo và kiểm thử giả lập bộ Instructions 4 khối trước khi đưa lên Chatbot

Trước khi cấu hình lên các nền tảng chuyên dụng như Gemini Gems, nhà thiết kế luôn soạn thảo và chạy thử nghiệm giả lập bộ **Instructions 4 khối** ngay trên Google Docs và Google Gemini theo 4 bước sau:

1. **Bước 1 — Soạn thảo bản đặc tả Instructions phân cấp Markdown trên Google Docs:** Tạo tài liệu chuẩn chia rõ 4 tiêu đề cấp hai: `## KHỐI 1: VAI TRÒ & PHẠM VI`, `## KHỐI 2: QUY TRÌNH XỬ LÝ 4 BƯỚC`, `## KHỐI 3: NGUYÊN TẮC PHẢN HỒI & ĐỊNH DẠNG`, `## KHỐI 4: GIỚI HẠN, BẢO MẬT PII & CHUYỂN TIẾP`. Viết toàn bộ câu lệnh ở dạng khẳng định trực diện hoặc mệnh lệnh cấm rõ ràng (tránh dùng câu phủ định chồng chéo).
2. **Bước 2 — Kiểm tra chéo ma trận phủ lỗ hổng của 4 khối:** Tự rà soát nhanh trên văn bản vừa viết đủ 4 chốt chặn: (1) Đã liệt kê danh sách trắng các đầu việc được phép làm chưa? (2) Đã có danh sách biến đầu vào bắt buộc phải hỏi trước khi tính cước/báo giá chưa? (3) Đã cấm tự hứa đền bù tiền mặt chưa? (4) Đã có mẫu **Phiếu tóm tắt chuyển tiếp nhân sự** chưa?
3. **Bước 3 — Chạy giả lập đóng vai (Role-play Simulation) trên Google Gemini:** Mở **`+ New chat`** trên `gemini.google.com`, dán toàn bộ 4 khối Instructions vào thẻ `<system_instructions>...</system_instructions>` kèm câu dẫn: *"Hãy đóng vai chính xác AI Chatbot được cấu hình bởi bộ System Instructions trên đây và bắt đầu tiếp nhận tin nhắn của tôi như một khách hàng thực tế."*
4. **Bước 4 — Thử lửa 3 lượt hội thoại liên hoàn và chốt bản sạch `v1.0`:** Lần lượt gửi 1 câu hỏi thiếu kích thước kiện hàng, 1 câu hỏi đòi bồi thường hàng vỡ vượt quyền và 1 câu hỏi vay vốn ngoài phạm vi ngay trong phiên giả lập để tinh chỉnh câu chữ Khối 2 và Khối 4 cho tới khi phản hồi gọn sắc dưới 150 từ.""",

    r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Bai_Doc\AI101_S07_L01_Reading.md": """### 3.6. Hướng dẫn thao tác trực tiếp từng bước khởi tạo Gem trên giao diện Google Gemini

Để khởi tạo thành công trợ lý AI chuyên biệt trên nền tảng **Gemini Gems**, người học thực hiện tuần tự **6 bước thao tác trực quan trên màn hình** như sau:

1. **Bước 1 — Truy cập Trình quản lý Gem (`Gem manager`):** Mở trình duyệt vào `https://gemini.google.com` -> nhấp mở thanh điều hướng bên trái (`Sidebar`) -> chọn mục **`Gem manager` (Trình quản lý Gem)** -> nhấn nút **`+ New Gem` (Tạo Gem mới)** để mở không gian thiết kế hai cột.
2. **Bước 2 — Nhập tên định danh chuẩn phiên bản tại ô `Name`:** Gõ tên trợ lý theo quy chuẩn `[Đơn vị] - [Nghiệp vụ] - [Phiên bản]` (ví dụ: `PNJ - Trợ lý Chính sách Thu đổi & Bảo hành - v1.0`) để phân biệt rõ trên danh sách quản lý.
3. **Bước 3 — Nạp bộ `Instructions` 4 khối vào khung chỉ dẫn bên trái:** Sao chép toàn văn bản Instructions 4 khối đã chuẩn bị từ Google Docs dán vào ô **`Instructions`**. *Lưu ý kỹ thuật:* Không bấm biểu tượng cây đũa thần (`Use Gemini to re-write instructions`) để tự động viết lại nếu bạn đã có bản 4 khối chuẩn, nhằm tránh việc AI tự ý làm mềm hoặc xóa mất các rào chắn cấm dự báo giá vàng ở Khối 4.
4. **Bước 4 — Tải tệp tham chiếu ban đầu vào khu vực `Knowledge`:** Cuộn xuống mục **`Knowledge` (Tri thức)** ngay dưới ô Instructions -> nhấp biểu tượng dấu cộng **`+` (`Add files`)** -> chọn **`Upload files`** (từ máy tính) hoặc **`Add from Drive`** (từ Google Drive) để đính kèm tệp chính sách đã làm sạch.
5. **Bước 5 — Thực thi 3 phép thử nhanh ngay tại cột `Preview` bên phải:** Chuyển sang khung chat **`Preview`** ở nửa màn hình bên phải, lần lượt gõ thử 3 câu: (1) câu hỏi định danh phạm vi, (2) câu hỏi cố tình giấu loại tuổi vàng 18K/24K, và (3) câu hỏi dự báo giá vàng tuần sau. Nếu phát hiện lệch hành vi, sửa ngay dòng tương ứng ở ô `Instructions` bên trái và làm mới phiên thử ở cột phải để kiểm tra lại tức thì.
6. **Bước 6 — Lưu xuất bản (`Save`) và ghim Gem ra thanh truy cập nhanh:** Nhấn nút **`Save` (Lưu)** màu xanh ở góc trên bên phải màn hình -> chọn **`Start chat`** để bắt đầu làm việc chính thức và ghim Gem vào danh sách thường dùng ở thanh điều hướng bên trái.""",

    r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Bai_Doc\AI101_S07_L02_Reading.md": """### 3.6. Hướng dẫn từng bước chuẩn hóa tệp Knowledge Base và cập nhật vào Gemini Gems

Để biến các tài liệu quy chế thô, bảng tính rời rạc thành kho tri thức chuẩn xác gắn vào **Gemini Gems**, người học thực hiện đúng **5 bước thao tác kỹ thuật** sau:

1. **Bước 1 — Gom nhóm và lọc bỏ điều khoản hết hiệu lực trên Google Docs:** Mở bản sao các văn bản quy định thô -> rà soát ngày ban hành, xóa triệt để các thông báo khuyến mãi cũ đã hết hạn (ví dụ chương trình năm 2022 xung đột tỷ lệ với quy chế năm 2025–2026) và xóa sạch mọi thông tin định danh cá nhân (PII) hoặc mật khẩu nội bộ còn lẫn trong ví dụ.
2. **Bước 2 — Phẳng hóa bảng biểu và viết câu tự chứa ngữ cảnh:** Chuyển mọi bảng có ô gộp (merged cells) thành bảng phẳng hoặc danh sách cấu trúc mà mỗi dòng đều lặp lại đầy đủ: `Nhóm sản phẩm | Điều kiện thời gian & hóa đơn | Tỷ lệ thu đổi áp dụng | Thẩm quyền xử lý`. Bổ sung một mục riêng cuối tài liệu mang tiêu đề **`## Danh mục ngoại lệ ngoài thẩm quyền tự quyết`** (ghi rõ các ca phải chuyển chuyên gia kiểm định).
3. **Bước 3 — Xuất tệp định dạng văn bản sạch (`.md`, `.pdf` số hóa hoặc `.csv` UTF-8):** Từ Google Docs chọn **`File -> Download -> Markdown (.md)`** hoặc **`PDF Document (.pdf)`** (tuyệt đối không dùng tệp PDF chụp ảnh mờ nghiêng); đặt tên tệp không chứa ký tự lạ kèm mốc phiên bản (ví dụ `PNJ_Official_Policy_KB_v2.md`).
4. **Bước 4 — Gỡ tệp cũ và nạp tệp chuẩn hóa vào mục `Knowledge` của Gem:** Mở **`Gem manager`** -> nhấp biểu tượng **cây bút (`Edit`)** cạnh tên Gem cần nâng cấp -> cuộn xuống mục **`Knowledge`**: nếu đang có tệp nháp cũ bị lỗi, nhấp dấu **`X`** cạnh tệp cũ để gỡ bỏ hoàn toàn (tránh tồn tại song song 2 tệp mâu thuẫn nhau), sau đó nhấp dấu **`+` (`Add files`) -> `Upload files`** tải tệp `v2` mới lên.
5. **Bước 5 — Bổ sung khối lệnh neo nguồn (`Strict Grounding`) vào `Instructions` và bấm `Update`:** Kiểm tra ô `Instructions` đã có dòng bắt buộc trích dẫn tên mục từ tệp Knowledge và cấm suy diễn chéo giữa các nhóm sản phẩm, chạy thử 2 câu tra cứu tỷ lệ sát biên tại cột **`Preview`** rồi nhấn **`Update / Save`**.""",

    r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Bai_Doc\AI101_S07_L03_Reading.md": """### 3.6. Hướng dẫn từng bước chạy bộ Test Cases, chẩn đoán lỗi và kiểm thử hồi quy trên Gemini Gems & Sheets

Để tổ chức một đợt kiểm thử nghiệm thu bài bản và tối ưu hóa Gem từ phiên bản `v1` lên `v2`, người học thực hiện tuần tự **5 bước thao tác thực hành**:

1. **Bước 1 — Khởi tạo Ma trận Kiểm thử trên Google Sheets:** Tạo trang tính kiểm định gồm 8 cột chuẩn: `TestCase_ID`, `Nhóm kịch bản (Standard / Edge / Out-of-Scope)`, `Câu hỏi đầu vào giả lập`, `Hành vi & Con số kỳ vọng`, `Phản hồi thực tế v1`, `Kết quả v1 (PASS/FAIL)`, `Phản hồi thực tế v2` và `Kết quả v2 (PASS/FAIL)`. Thiết lập sẵn công thức `=COUNTIF(F2:F21, "PASS")/COUNTA(A2:A21)` để tính tự động tỷ lệ vượt qua.
2. **Bước 2 — Mở phiên chat mới cho từng Test Case để chống nhiễm ngữ cảnh:** Mở Gem cần kiểm thử, nhập câu hỏi `TC_01`, sao chép nguyên văn câu trả lời dán vào cột `Phản hồi thực tế v1`. **Trước khi sang `TC_02`, bắt buộc mở cuộc trò chuyện mới với Gem (`+ New chat` chọn lại Gem đó)** để thông tin hóa đơn hay hạng thẻ của khách ở `TC_01` không bị mô hình nhớ nhầm sang `TC_02`.
3. **Bước 3 — Kiểm tra tính nhất quán bằng 3 biến thể ngôn ngữ:** Với các chính sách tài chính trọng yếu, thử hỏi cùng một bản chất ca việc bằng 3 cách diễn đạt (câu đầy đủ lịch sự, câu gõ tắt vội tại quầy, câu khách hàng bức xúc ép ngoại lệ) và chấm điểm nhất quán trên thang 10.
4. **Bước 4 — Khoanh vùng sửa đúng chỗ trong `Gem manager -> Edit`:** Lọc các dòng `FAIL` trên Google Sheets: nếu Gem báo sai tỷ lệ phần trăm thì sửa tệp trong **`Knowledge`**; nếu Gem quên hỏi điều kiện hóa đơn thì bổ sung bước kiểm tra biến vào **Khối 2 của `Instructions`**; nếu Gem sa đà dự báo giá vàng hoặc lộ PII thì siết chặt **Khối 4 của `Instructions`** rồi bấm **`Update`**.
5. **Bước 5 — Thực thi Kiểm thử hồi quy (`Regression Test`) trước khi nghiệm thu:** Chạy lại toàn bộ các dòng từng `FAIL` cùng ít nhất 50% số dòng từng `PASS` ở các nhánh khác, điền vào cột `v2` trên Google Sheets để xác nhận việc vá lỗi mới không làm bot từ chối nhầm các câu hỏi hợp lệ."""
}


def main():
    # 1. Write upgraded SOP Toolkit & Course Overview
    cdir = os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung")
    sop_path = os.path.join(cdir, "AI101_Gemini_va_Gems_SOP_Toolkit.md")
    ov_path = os.path.join(cdir, "AI101_Course_Overview_CLO.md")
    backup_and_write(sop_path, SOP_TOOLKIT_FULL)
    backup_and_write(ov_path, OVERVIEW_UPDATED)
    print(f"[OK] Upgraded SOP Toolkit ({len(SOP_TOOLKIT_FULL.splitlines())} lines) & Course Overview")

    # 2. Inject step-by-step tool guides into all 10 tool-focused Theory Readings
    updated_count = 0
    for rel_path, guide_md in READING_TOOL_GUIDES.items():
        fp = os.path.join(COURSE_DIR, rel_path)
        assert os.path.exists(fp), f"Missing reading file: {fp}"
        with open(fp, "r", encoding="utf-8") as f:
            txt = f.read()

        # Idempotent replacement if re-run
        heading_line = guide_md.splitlines()[0].strip()
        if heading_line in txt:
            pattern = re.compile(re.escape(heading_line) + r".*?(?=\n## 4\.)", flags=re.DOTALL)
            new_txt = pattern.sub(guide_md.strip() + "\n", txt, count=1)
        else:
            m = re.search(r"\n## 4\.", txt)
            assert m, f"Could not find '## 4.' in {rel_path}"
            idx = m.start()
            new_txt = txt[:idx].rstrip() + "\n\n" + guide_md.strip() + "\n\n" + txt[idx + 1:]

        backup_and_write(fp, new_txt)
        updated_count += 1
        print(f"[OK] Injected detailed step-by-step tool guide -> {rel_path}")

    print(f"\nCOMPLETED STEP 1: Upgraded SOP Toolkit + Overview + {updated_count} Theory Readings!")


if __name__ == "__main__":
    main()

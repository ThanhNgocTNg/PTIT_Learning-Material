# Quy Chuẩn Trình Bày & Thiết Kế Tài Liệu Word (`.docx` OOXML) — Chuẩn `PRJ301/PRJ303`

> Tài liệu này đặc tả chính xác 100% thông số thiết kế OOXML (`python-docx` / `word/styles.xml` / `word/document.xml`) được giải mã trực tiếp từ bộ học liệu Dự án Cuối Học kỳ 3 K25 (`PRJ301 / PRJ303`). Khi sinh mới bất kỳ bộ đề dự án nào (`PRJ101`, `PRJ202`, `PRJ303`, `PRJ404`), bắt buộc tuân thủ hệ thống Design Tokens và cấu trúc 4 mẫu tài liệu dưới đây.

---

## 1. Hệ thống Design Tokens (`OOXML` / `python-docx`)

### 1.1. Khổ giấy & Căn lề (Phân biệt Tài liệu Đọc vs. Biểu mẫu Điền)
| Nhóm tài liệu | Hướng giấy | Kích thước (`dxa` / `inch`) | Lề Trên / Dưới | Lề Trái / Phải | Chiều rộng bảng chuẩn (`w:tblW`) | Lý do thiết kế |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Bộ Giảng viên (`01..03.docx`)**<br>**2. Hồ sơ Mời Tư vấn (`01_RFP.docx`)**<br>**3. Hướng dẫn 10 buổi (`Buoi_01..10.docx`)** | **Dọc (`Portrait`)** | `12240 × 15840 dxa`<br>(`8.5" × 11.0"` Letter) | `1020 dxa`<br>(`~1,80 cm`) | `1134 dxa`<br>(`~2,00 cm`) | **`9970 – 9971 dxa`**<br>(Full-width nội dung) | Tối ưu nhịp đọc văn bản tư vấn dài, in ấn và xem PDF dọc trên màn hình. |
| **4. Mẫu Báo cáo Tiến độ (`Phien_01..10.docx`)** | **Ngang (`Landscape`)** | `15840 × 12240 dxa`<br>(`11.0" × 8.5"`, `orient="landscape"`) | `1020 dxa`<br>(`~1,80 cm`) | `1134 dxa`<br>(`~2,00 cm`) | **`13570 dxa`**<br>(Full-width khổ ngang) | Chứa các bảng log 6–8 cột (`Data Cleaning Log`, `Prompt Log`, `Agent Design Canvas`, `Test Cases`) rộng rãi để SV điền trực tiếp không bị tràn/gãy chữ. |

*(Header / Footer distance cố định: `header = 720 dxa`, `footer = 720 dxa` = `0.5 inch`).*

### 1.2. Hệ Font chữ, Cỡ chữ & Bảng màu Thương hiệu Học thuật
- **Font chủ đạo toàn tài liệu:** **`Arial`** (khai báo đồng bộ cả 4 thuộc tính `ascii`, `hAnsi`, `eastAsia`, `cs` để hiển thị tiếng Việt tuyệt đối không lỗi dấu).
- **Font mã lệnh / tên bảng / tên cột / đường dẫn file inline:** **`Consolas`**, cỡ **`9.5 pt`** (`w:sz val="19"`), màu đỏ đô **`#8B1A1A`** (ví dụ: `orders`, `shipments.delivered_date`, `datasets/data_dictionary.md`, `generators/gen_01_shopee.py`).

<div class="overflow-x-auto">

| Thành phần (`pStyle` / Element) | Font | Cỡ chữ (`pt` / `half-pt`) | Màu chữ (`HEX`) | Định dạng đoạn (`Spacing` & `Alignment`) | Điểm nhấn thị giác |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`Title`** (Tên DN / Tiêu đề tài liệu) | `Arial` Bold | `20 pt` (`sz=40`) | `#1F3A68` (Navy đậm) | Căn trái (`left`), `line=240` (1.0x), `after=300` (`15 pt`) | Kẻ đường viền dưới (`bottom single`, `sz=8` = `1 pt`, màu `#4F81BD`, `space=4`) |
| **`Heading 1`** | `Arial` Bold | `16 pt` (`sz=32`) | `#1F3A68` | Căn trái, `keepNext`, `keepLines`, `before=240` (`12 pt`), `after=80` (`4 pt`) | Dùng cho phân phần lớn (nếu có) |
| **`Heading 2`** (Mục chính `1.`, `2.`, `A.`, `B.`) | `Arial` Bold | `13.5 pt` (`sz=27`) | `#1F3A68` | Căn trái, `keepNext`, `keepLines`, `before=240` (`12 pt`), `after=80` (`4 pt`) | Cấp mục xương sống chủ đạo trong toàn bộ tài liệu |
| **`Heading 3`** (Tiểu mục / `SP1..SP9`) | `Arial` Bold | `12 pt` (`sz=24`) | `#1F3A68` | Căn trái, `keepNext`, `keepLines`, `before=160` (`8 pt`), `after=80` (`4 pt`) | Phân tách rõ các khối yêu cầu con |
| **`Normal`** (Văn bản thân bài) | `Arial` Regular | `11 pt` (`sz=22`) | Mặc định (`#000000`) | Căn đều 2 bên (`jc="both"`), `line=360` (**giãn dòng 1.5x**), `after=80` (`4 pt`) | Thoáng mắt, nhấn **in đậm (`Bold`)** cụm từ khóa cốt lõi giữa câu |
| **Khối Callout / Cảnh báo / Phát biểu** | `Arial` Regular/Bold | `11 pt` (`sz=22`) | `#333355` ( Xám lam đậm) | Thụt lề trái `left=454 dxa` (`0,8 cm`), phải `right=227 dxa` (`0,4 cm`) | Mở đầu bằng nhãn cảnh báo hoặc tên nhân vật in đậm |
| **Checklist tự kiểm tra cuối buổi** | `Arial` Regular | `11 pt` (`sz=22`) | Mặc định | Thụt lề trái `left=340 dxa` (`0,6 cm`), ký hiệu `☐  ` | Giúp nhóm tự rà soát trước khi nộp báo cáo |
| **Header Bảng (`Row 0`)** | `Arial` **Bold** | `9.5 pt` (`sz=19`) | Mặc định | Căn trái, `vAlign="center"`, `before=20`, `after=20`, `line=276` (`1.15x`) | Nền xanh lam nhạt **`#D9E2F3`** (`w:shd fill="D9E2F3"`) |
| **Ô Dữ liệu Bảng (`Row 1..N`)** | `Arial` Regular | `9.5 pt` (`sz=19`) | Mặc định | Căn trái, `vAlign="center"`, `before=20`, `after=20`, `line=276`, padding ngang `108 dxa` | Lưới viền mảnh 6 cạnh (`single`, `sz=4` = `0.5 pt`, màu **`#8EA0BF`**) |
| **Footer trang (`footer1.xml`)** | `Arial` Regular | `9 pt` (`sz=18`) | Xám trung tính | Căn giữa hoặc phải kèm trường `PAGE` tự động | GV: `PRJ303 · Tài liệu giảng viên – không phát cho sinh viên  ·  Trang X`<br>SV: `PRJ303 · [Tên Doanh Nghiệp]  ·  Trang X` |

</div>

---

## 2. Khung Cấu Trúc Chuẩn Của 4 Loại Tài Liệu

### Loại 1: Hồ sơ Mời Tư vấn (`01_Ho_so_moi_tu_van_RFP.docx` — Portrait, 10–14 trang)
Trình bày đúng phong cách một văn bản mời thầu tư vấn chuyên nghiệp từ doanh nghiệp gửi Đội tư vấn:
1. ** Cụm Tiêu đề & Disclaimer:**
   - `Title`: Tên Doanh nghiệp IN HOA (ví dụ: `SHOPEE VIỆT NAM`, `KATINAT SAIGON KAFE`).
   - `Heading 2`: `HỒ SƠ MỜI TƯ VẤN (RFP)` + `Dự án Chuyển đổi số và Phân tích dữ liệu kinh doanh`.
   - Đoạn in nghiêng *Disclaimer học thuật*: *"Tình huống học tập giả định. Tên doanh nghiệp là thật; phạm vi dự án, nhân vật và toàn bộ dữ liệu đi kèm là giả định do giảng viên xây dựng..."*
   - **Bảng Thông tin hồ sơ (2 cột):** Số hiệu (`RFP-01/2026`), Đơn vị phát hành, Ngành, Người liên hệ (nhân vật giả định), Ngày phát hành, Thời gian thực hiện (`10 phiên làm việc`), Ngân sách GĐ 1 (ví dụ `2,5 tỷ đồng / 12 tháng`), Mức độ bảo mật (`Nội bộ – Không phát tán`).
2. **12 Mục Nội dung Chính của RFP:**
   - `1. Thư mời` (Thư ngỏ của Giám đốc khối/ban dự án nêu nỗi đau dữ liệu phân tán & kết quả kinh doanh suy giảm chưa rõ nguyên nhân, chữ ký cuối thư).
   - `2. Giới thiệu công ty` (Bảng tóm tắt quy mô phạm vi thí điểm + Bối cảnh hiện tại + Các quy trình cốt lõi + Hiện trạng hệ thống & dữ liệu phân mảnh Excel + Thị trường & đối thủ thật cần đội tư vấn nghiên cứu bổ sung).
   - `3. Vấn đề chúng tôi đang gặp` (**5–6 câu trích dẫn trực tiếp** của Giám đốc khối, GĐ Marketing, Trưởng Vận hành, Trưởng CSKH, Product/Store Manager — cài khéo các nhận định cảm tính/ngộ nhận để SV dùng dữ liệu phản biện hoặc chứng minh + **6 Câu hỏi lớn của Ban Giám đốc**).
   - `4. Mục tiêu dự án` (9 đầu mục kỳ vọng sau 10 tuần từ AS-IS, Thị trường, Trưởng thành số, Dữ liệu sạch, `>= 3` Nguyên nhân gốc rễ định lượng bằng tiền, Dashboard 2 cấp, AI Agent chạy thật, Luồng vận hành giải pháp đến Lộ trình & Business Case).
   - `5. Dữ liệu công ty cung cấp` (Bảng tổng hợp `8–13` bảng CSV với số dòng chính xác đến từng đơn vị, số cột, mô tả + Lưu ý của bộ phận IT: dữ liệu thô chưa làm sạch, tự chọn công cụ xử lý trọn vẹn nhưng phải giải thích được phương pháp khi nghiệm thu).
   - `6. Phạm vi công việc` (Bảng hạng mục `A → H` + 3 ràng buộc thực tế: trần ngân sách GĐ 1, không tuyển đội IT lớn — ưu tiên low-code/no-code, cần thấy *Quick Wins* trong 3–6 tháng đầu).
   - `7. Hạng mục bàn giao` (Bảng tổng quan `SP1 → SP9` kèm hạn nộp + Yêu cầu chi tiết tối thiểu từng thành phần của `SP1..SP9`).
   - `8. Yêu cầu về đội tư vấn` (Bảng 5 vai trò chuyên môn × sản phẩm chủ trì + quy định mỗi thành viên có ít nhất 1 insight tự phân tích & nắm toàn bộ giải pháp).
   - `9. Quy định bảo mật dữ liệu và sử dụng AI` (5 nguyên tắc: Hiểu nguyên lý, Minh bạch Prompt Log, Tái lập số liệu — cấm số AI bịa, Bảo mật/ẩn danh PII, Guardrails cho AI Agent).
   - `10. Lịch trình dự án và các mốc làm việc` (Bảng 10 phiên × Kết quả cần có).
   - `11. Cách chúng tôi đánh giá đề xuất` (6 trụ cột nghiệm thu của Ban Giám đốc).
   - `12. Tài liệu kèm theo hồ sơ` (Bảng chỉ dẫn 4 thành phần trong gói bàn giao).
3. **Phụ lục cuối file — `Ghi chú dành cho sinh viên (PRJ303)`:** Tách bạch rõ phần này nằm ngoài hồ sơ doanh nghiệp; hướng dẫn cách kết hợp số liệu công khai thật (cho nghiên cứu thị trường, kèm gợi ý các nguồn báo cáo ngành uy tín riêng cho từng ngành như VECOM/Metric/e-Conomy SEA cho TMĐT, iPOS/Virac cho F&B...) với dữ liệu CSV giả định (cho phân tích nội bộ); tóm tắt cơ cấu điểm `70/30` và **Ma trận Hạng mục `SP1–SP9` × 7 nhóm năng lực** (`●` trọng tâm, `○` có vận dụng).

---

### Loại 2: Tài liệu Hướng dẫn Từng buổi (`02_Hướng dẫn từng buổi/Buoi_01..10.docx` — Portrait, 2–4 trang/buổi)
Mỗi file được **cá thể hóa theo đúng doanh nghiệp của bộ đề** (tên công ty, danh sách 11 bảng, gợi ý 3 hướng AI Agent đặc thù của doanh nghiệp đó), giữ khung 4 phần thống nhất:
- **Banner đầu trang:**
  - `Title`: `BUỔI [X] – [TÊN CHỦ ĐỀ IN HOA]` (thêm `· CHECKPOINT 1` ở Buổi 4, `· CHECKPOINT 2` ở Buổi 7).
  - Dòng phụ đề: `Hướng dẫn thực hiện · PRJ303 · [Tên Doanh Nghiệp] · Ngành [Tên Ngành]`.
  - Dòng định vị: `Trọng tâm: [Năng lực cốt lõi] · Mẫu báo cáo nộp cuối buổi: 03_Mau_bao_cao_tien_do/Phien_0X_...docx`.
- **`1. Mục tiêu`**: 3–4 gạch đầu dòng ngắn gọn, hướng đầu ra.
- **`2. Yêu cầu`**: Bảng 3 cột (`#` | `Yêu cầu` | `Tiêu chí đạt` định lượng rõ số lượng tối thiểu `>= 8 loại lỗi`, `>= 5 insight`, `>= 15 test case`...).
- **`3. Hướng dẫn thực hiện`**: Chia thành `Bước 1`, `Bước 2`... ghi rõ **vai trò nào dẫn dắt & thời lượng gợi ý** (ví dụ: *Bước 1 – Vẽ TO-BE (BA dẫn dắt, 40 phút)*), kèm bảng khung tư duy nguyên lý (không trói buộc công cụ) và khối cảnh báo `⚠️` nhắc lỗi hay gặp với AI.
- **`4. Đầu ra` & `Tự kiểm tra trước khi nộp`**:
  - Bảng 4 cột (`Đầu ra` | `Hình thức — trỏ thẳng vào Phần A/B/C của Mẫu báo cáo` | `Người chủ trì` | `Hạn nộp`).
  - `4–6` dòng checkbox `☐  ...` để nhóm tự nghiệm thu chất lượng trước khi gửi bài.

---

### Loại 3: Mẫu Báo cáo Tiến độ (`03_Mẫu báo cáo tiến độ/Phien_01..10.docx` — **Landscape**, 3–5 trang/phiên)
Thiết kế dạng **Biểu mẫu Điền sẵn Khung (Pre-populated Consulting Worksheet)** khớp 1-1 với tài liệu hướng dẫn buổi tương ứng:
1. **Header & Bảng Định danh Báo cáo:**
   - `Title`: `BÁO CÁO TIẾN ĐỘ DỰ ÁN – PHIÊN LÀM VIỆC [X]`
   - Dòng phụ đề chủ đề phiên + `Dự án Chuyển đổi số & Phân tích dữ liệu · Kính gửi: Ban Giám đốc [Tên Doanh Nghiệp]`.
   - Bảng 4 cột định danh: `Đội tư vấn (lớp – nhóm số)` | `Ngày báo cáo` / `Người lập báo cáo` | `Thành viên tham gia` / `Vắng (lý do)` | `Mã tài liệu` (`01-BC01` .. `09-BC10`).
   - Dòng hướng dẫn quy ước đặt tên file nộp: `PRJ303_<Lớp>_Nhom<số>_<MãCase>_Buoi<XX>`.
2. **Các Phần Nội dung Chuyên môn của Phiên (`A, B, C, D...`):**
   - **Điền sẵn dữ liệu nền của đúng doanh nghiệp đó** để SV không tốn thời gian gõ lại khung (ví dụ: Phiên 4 Phần A đã điền sẵn tên 11 bảng & số dòng gốc của Shopee; Phiên 7 Phần C đã điền sẵn 3 phương án Use Case AI Agent gợi ý của Shopee; Phiên 8 Phần E đã điền sẵn trần ngân sách GĐ 1 của doanh nghiệp đó).
3. **5 Khối Quản trị Dự án & Minh bạch AI Cố định ở Cuối MỌI Phiên (`Phiên 01 → Phiên 10`):**
   - **Khối 1 — `Tiến độ & phân công`:** `Công việc | Người thực hiện | Trạng thái (Xong/Đang làm/Chưa) | Minh chứng (link file/ảnh)` (làm bằng chứng tính hệ số đóng góp cuối kỳ!).
   - **Khối 2 — `Nhật ký sử dụng AI trong buổi`:** `Công cụ AI | Mục đích | Prompt chính (tóm tắt) | Kết quả có dùng không? Đã kiểm chứng thế nào?`.
   - **Khối 3 — `Khó khăn & câu hỏi cho giảng viên`:** `Khó khăn/câu hỏi | Nhóm đã thử gì | Cần hỗ trợ gì` (buộc SV tự thử trước khi hỏi!).
   - **Khối 4 — `Kế hoạch đến buổi sau`:** `Việc cần làm | Người phụ trách | Hạn` *(lược bỏ ở Phiên 9–10)*.
   - **Khối 5 — `Nhận xét của Ban Giám đốc / giảng viên hướng dẫn`:** `Điểm tốt | Cần cải thiện | Điểm tiến độ (0–10)`.

---

### Loại 4: Bộ 3 Tài liệu Giảng viên (`Giảng viên/01..03.docx` — Portrait)
- `01_Đáp án vấn đề ẩn.docx`: Khối cảnh báo đỏ/xám lam `⛔ KHÔNG PHÁT CHO SINH VIÊN` + quy ước chấm `SP4` (`>= 4` vấn đề ẩn = Xuất sắc; `3` = Tốt; `1–2` = Đạt) + bảng ánh xạ 9 Case + bảng **11 lỗi Data Quality chung** + **9 bảng Vấn đề ẩn chi tiết cho từng Case** (`# | Vấn đề ẩn | Bằng chứng liên bảng trong dữ liệu | Độ lớn hiệu ứng theo seed mặc định` + gợi ý `AI Agent "đúng bài"`) + **Bộ câu hỏi gợi hướng Socratic** cuối tài liệu.
- `02_Kế hoạch giảng dạy 10 buổi.docx`: Nguyên tắc điều phối 3 nhịp/buổi, bảng Tổng quan lộ trình 10 buổi × Học phần tích hợp × Đầu ra, kịch bản chia phút từng buổi (`Buổi 1 → Buổi 10`) và Lịch nộp bài tổng hợp.
- `03_Rubric và vai trò.docx`: Bảng 5 vai trò × học phần gắn kết, cấu trúc điểm `70% Nhóm / 30% Cá nhân`, công thức hệ số đóng góp `clip(% đóng góp TB ÷ 20%, 0,7, 1,1)`, Rubric 4 mức chi tiết cho `SP1–SP7`, `SP8`, cá nhân `B1–B4`, mẫu phiếu đánh giá đồng đẳng, phiếu chấm Checkpoint và bảng **6 lỗi bị trừ điểm**.

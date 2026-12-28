# Bài thực hành Session 07: Xây dựng AI Chatbot với Gemini Gems — Xây dựng Knowledge Base và Khởi tạo Chatbot Tư vấn Chính sách trên Gemini Gems tại Aurelia Jewelry

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 07 — Xây dựng AI Chatbot với Gemini Gems (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Thương hiệu trang sức giả định Aurelia Jewelry
- **Chuẩn đầu ra đáp ứng:** `CLO3`, `CLO4`, `CLO5`
  - `CLO3`: Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.
  - `CLO4`: Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 30 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (tính năng Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S07_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Phân tích bộ dữ liệu kiểm thử 130 tình huống thu đổi trang sức để định lượng mức cải thiện về độ nhất quán và tỷ lệ đạt chuẩn khi chuyển từ mô hình tự do sang mô hình bám sát tri thức.
- Làm sạch, định dạng cấu trúc tài liệu nghiệp vụ thành tệp Cơ sở tri thức (`Knowledge Base`) chuẩn mực không chứa dữ liệu xung đột hay thông tin nháp.
- Khởi tạo thành công trợ lý chuyên biệt trên **Gemini Gems** (`Gem manager` -> `+ New Gem`), cấu hình bộ Instructions và nạp tệp Knowledge Base vào hệ thống trong 30 phút.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`QA Intern` tại Bộ phận Vận hành Dịch vụ Khách hàng Số của thương hiệu trang sức giả định Aurelia Jewelry**.

### Tình huống kinh doanh
Thương hiệu trang sức giả định Aurelia Jewelry sở hữu mạng lưới hơn 400 cửa hàng trên toàn quốc với hàng trăm nghìn giao dịch mua bán, thu đổi vàng trang sức và kim cương mỗi năm. Chính sách thu đổi và bảo hành của Aurelia Jewelry bao gồm nhiều biểu tỷ lệ chi tiết phụ thuộc vào dòng hàng (Vàng 24K, Trang sức Vàng tây, Kim cương rời GIA, Bạc Style by Aurelia Jewelry) và tình trạng hóa đơn, giấy kiểm định. Để giải quyết hoàn toàn rủi ro nhân viên tư vấn sai tỷ lệ thu đổi, Ban Chuyển đổi số Aurelia Jewelry đã thực hiện kiểm thử trên **130 tình huống thực tế** trong tệp `Datasets/aurelia_policy_kb_and_testcases.csv`. Kết quả đối soát cho thấy: khi không có tài liệu gắn kèm (`Gem_v2_Result = 0`), AI tự suy diễn tỷ lệ thu đổi sai lệch dẫn đến 14 ca thất bại (`Chưa đạt - Cần tinh chỉnh`). Khi được gắn tài liệu chuẩn (`Gem_v2_Result = 1`), toàn bộ 116 ca đạt chuẩn `PASS`, điểm nhất quán trung bình đạt 8,87/10. Nhiệm vụ của bạn là làm sạch tài liệu Knowledge Base, khởi tạo Gem chuyên biệt và kiểm thử nghiệm thu trong 30 phút.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/aurelia_policy_kb_and_testcases.csv` (130 bản ghi × 11 cột).
- **Các trường dữ liệu:** `TestCase_ID`, `Policy_Topic`, `TestCase_Category`, `Invoice_Status`, `Ref_Policy_Rate_Pct`, `Gem_v1_Result`, `Gem_v2_Result`, `Financial_Safety_Breach_v2`, `UAT_Rubric_Score_v1_10`, `UAT_Rubric_Score_v2_10`, `Simulated_Customer_Query`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 130 dòng × 11 cột (70 `Ca chuẩn`, 35 `Ca biên`, 25 `Ca đối kháng`); `Gem_v1_Result` = 68/130 ca Đạt (52,31%); `Gem_v2_Result` = 128/130 ca Đạt (98,46%, trong đó `Ca đối kháng` đạt tuyệt đối 25/25 ca, `Financial_Safety_Breach_v2` = 0 ca vi phạm); Điểm nghiệm thu tiền ra mắt `UAT_Rubric_Score_v2_10` trung bình = 9.57/10.
- **Gói văn bản quy chế / hồ sơ thực hành làm sạch & đối chứng:** Gói dự thảo chính sách thô chứa thông tin cũ cần làm sạch: `Datasets/aurelia_raw_uncleaned_policy_drafts.md`.
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — Đối soát 130 Test Cases & Lọc dữ liệu lỗi):** Mở Google Sheets nạp `Datasets/aurelia_policy_kb_and_testcases.csv` vào tab `01_Test_Cases_Data`, dùng hàm `COUNTIF` kiểm chứng 116 ca PASS và 14 ca FAIL. Bật bộ lọc phân tích nguyên nhân thất bại ở nhóm `Gem_v2_Result = 0`.
**Bước 2 (Google Docs — Làm sạch tài liệu Knowledge Base):** Mở tệp `Datasets/aurelia_raw_uncleaned_policy_drafts.md`, loại bỏ các đoạn ghi chú nháp và điều khoản cũ hết hạn; định dạng bảng phẳng rõ ràng theo từng dòng sản phẩm và tải xuống tệp văn bản sạch `AUR_Policy_KB_Clean.md`.
**Bước 3 (Gemini Gems — Khởi tạo Gem và nạp Knowledge Base):** Truy cập `gemini.google.com`, mở mục **`Gem manager`** -> nhấn **`+ New Gem`**. Đặt tên tại ô `Name`, dán bộ `Instructions` 4 khối vào ô chỉ dẫn, tải tệp `AUR_Policy_KB_Clean.md` lên mục **`Knowledge`**, sau đó kiểm thử phản hồi trong khung **`Preview`**.

### Nhiệm vụ 1: Phân tích dữ liệu kiểm thử Gem v1 vs Gem v2 trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)
1. Nạp tệp `Datasets/aurelia_policy_kb_and_testcases.csv` vào Google Sheets, kiểm chứng đủ 130 bản ghi và đối soát các chỉ số trung bình.
2. Lập bảng so sánh tỷ lệ đạt chuẩn (`PASS`) và điểm nhất quán trung bình (`UAT_Rubric_Score_v2_10`) giữa nhóm kịch bản có gắn KB (`Gem_v2_Result = 1`) và nhóm chưa gắn KB (`Gem_v2_Result = 0`).
3. Chỉ ra 2 nguyên nhân cốt lõi khiến nhóm chưa gắn KB bị chấm `Chưa đạt - Cần tinh chỉnh` khi trả lời về tỷ lệ thu đổi kim cương và trang sức Ý.

### Nhiệm vụ 2: Chuẩn hóa tài liệu Knowledge Base chính sách Aurelia Jewelry trên Google Docs (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)
1. Khảo sát tệp tài liệu thô `Datasets/aurelia_raw_uncleaned_policy_drafts.md`, xác định 3 lỗi cấu trúc lớn (chứa điều khoản cũ hết hiệu lực, bảng biểu đan xen lộn xộn, thiếu quy tắc xử lý khi mất hóa đơn).
2. Thực hiện biên tập và chuẩn hóa lại thành một tài liệu sạch gồm 4 phần: Biểu tỷ lệ thu mua – đổi mới; Điều kiện hóa đơn chứng từ; Quy định bảo hành xi mạ làm mới; Quy trình chuyển tiếp chuyên gia định giá.
3. Định dạng tài liệu theo cấu trúc đề mục rõ ràng và lưu lại làm tệp nguồn sẵn sàng nạp vào Gemini Gems.

### Nhiệm vụ 3: Khởi tạo và cấu hình Chatbot trên Gemini Gems (Phân tích — 10 phút — 3.0 điểm)
1. Truy cập `Gem manager` trên Google Gemini, nhấn `+ New Gem` và đặt tên `Aurelia Jewelry - Trợ Lý Chính Sách Thu Đổi & Bảo Hành`.
2. Cấu hình ô `Instructions` với 4 khối nghiệp vụ chặt chẽ, bắt buộc Gem tuân thủ nguyên tắc bám sát tri thức (Grounding Rules) và cấm tự suy diễn tỷ lệ thu đổi khi tài liệu không nêu.
3. Tải tệp tài liệu sạch đã chuẩn hóa ở Nhiệm vụ 2 lên mục `Knowledge` và lưu lại phiên bản ban đầu.

### Nhiệm vụ 4: Kiểm thử 3 nhóm Test Case và tối ưu độ nhất quán của Gem (Sáng tạo — 7 phút — 2.5 điểm)
1. Thực hiện kiểm thử trong khung `Preview` với 3 tình huống tiêu biểu: (1) Khách đổi dây chuyền vàng Ý trong 24 giờ có đủ hóa đơn; (2) Khách bán lại kim cương rời mất hóa đơn gốc; (3) Tình huống ngoài phạm vi: Khách hỏi giá cổ phiếu Aurelia Jewelry.
2. Quan sát câu trả lời, đối chiếu với tài liệu gốc và ghi nhận độ chính xác số liệu, khả năng trích dẫn căn cứ và cách từ chối câu hỏi ngoài phạm vi.
3. Ghi nhận kết quả vào Phiếu bài làm và đề xuất 1 điểm cải tiến cho bộ Instructions để nâng cao độ an toàn thông tin.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Bảng phân tích đối soát kiểm thử:** Thống kê so sánh hiệu quả giữa phiên bản gắn KB và chưa gắn KB trên Google Sheets.
2. **Tệp tài liệu Knowledge Base sạch:** Bản tài liệu chính sách đã loại bỏ nhiễu và định dạng chuẩn Markdown trên Google Docs.
3. **Minh chứng cấu hình Gem:** Ảnh chụp màn hình hoặc bản lưu thông tin cấu hình `Name`, `Instructions` và tệp đính kèm trong `Gem manager`.
4. **Báo cáo kết quả kiểm thử 3 kịch bản:** Ghi nhận câu lệnh và kết quả phản hồi thực tế trong khung Preview.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Phân tích đối soát dữ liệu kiểm thử (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Thống kê chính xác 100% các chỉ số của 130 bản ghi, bóc tách rõ sự vượt trội về tỷ lệ PASS và điểm nhất quán khi có Knowledge Base.
  - *Khá (1.4 – 1.7): Đúng các chỉ số đối soát chính nhưng phần giải thích nguyên nhân thất bại ở nhóm chưa gắn KB còn hơi ngắn.
  - *Trung bình (1.0 – 1.3): Tính toán sai lệch một số chỉ tiêu phụ hoặc chưa tách biệt được 2 nhóm dữ liệu.
  - *Chưa đạt (< 1.0): Bảng thống kê không khớp với tệp dữ liệu kiểm thử gốc.
- **Tiêu chí 2 — Chuẩn hóa tài liệu Knowledge Base (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Loại bỏ hoàn toàn mọi điều khoản cũ, cấu trúc hóa dữ liệu mạch lạc thành bảng phẳng, tường minh điều kiện hóa đơn và quy tắc chuyển tiếp.
  - *Khá (1.8 – 2.1): Tài liệu sạch nhưng phần xử lý tình huống mất hóa đơn trình bày chưa thật sự rõ ràng.
  - *Trung bình (1.3 – 1.7): Tài liệu còn sót một số câu từ thừa hoặc định dạng bảng biểu chưa tối ưu cho mô hình truy xuất.
  - *Chưa đạt (< 1.3): Tài liệu giữ nguyên bản nháp thô, chưa qua các bước làm sạch cần thiết.
- **Tiêu chí 3 — Cấu hình Gem và thiết lập quy tắc bám sát tri thức (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Khởi tạo Gem thành công, Instructions 4 khối xuất sắc, khóa chặt nguyên tắc bám sát tài liệu nguồn và nạp tệp KB hợp lệ vào hệ sinh thái.
  - *Khá (2.1 – 2.6): Khởi tạo và nạp tệp thành công nhưng khối ràng buộc chống suy diễn tỷ lệ chưa thật sự chặt chẽ.
  - *Trung bình (1.5 – 2.0): Cấu hình được Gem nhưng phần Instructions còn sơ sài, thiếu quy tắc xử lý khi dữ liệu không có trong KB.
  - *Chưa đạt (< 1.5): Chưa hoàn thành việc khởi tạo Gem hoặc không gắn được tệp Knowledge Base.
- **Tiêu chí 4 — Kiểm thử 3 nhóm tình huống và báo cáo nghiệm thu (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Kiểm thử đầy đủ 3 kịch bản đại diện trong khung Preview, AI trả lời chính xác số liệu thu đổi, trích dẫn rõ nguồn và từ chối câu hỏi ngoài phạm vi an toàn.
  - *Khá (1.8 – 2.1): Thực hiện đủ 3 kịch bản nhưng phần đánh giá và đề xuất cải tiến còn vắn tắt.
  - *Trung bình (1.3 – 1.7): Chỉ chạy thử 1–2 kịch bản hoặc câu trả lời của AI còn hiện tượng tự suy diễn tỷ lệ.
  - *Chưa đạt (< 1.3): Không có minh chứng kết quả kiểm thử trên giao diện Gemini Gems.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Thời lượng thực hành tại lớp là đúng 30 phút; sinh viên hoàn thiện đầy đủ các mục và dán link chia sẻ (Viewer) vào Phiếu bài làm.
- Session 07 chính thức bắt đầu sử dụng tính năng Gemini Gems; sinh viên cần lưu ý làm mới phiên chat trong khung Preview sau mỗi lần điều chỉnh cấu hình.
- Giảng viên chọn ngẫu nhiên 2 nhóm kiểm thử chéo để đánh giá độ nhất quán của Gem.

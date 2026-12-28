# Bài thực hành Session 01: Tổng quan về AI tạo sinh — Kiểm toán Danh mục Tác vụ AI và Phân định Trách nhiệm Con người tại NovaCare Retail

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 01 — Tổng quan về AI tạo sinh (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Công ty Bán lẻ NovaCare Retail (Hệ thống thiết bị số NovaTech & Chuỗi Nhà thuốc Bình An)
- **Chuẩn đầu ra đáp ứng:** `CLO1`, `CLO5`
  - `CLO1`: Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 30 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (`gemini.google.com`), Google Sheets cơ bản và Phiếu trình bày bài làm (`AI101_S01_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Nhận diện rõ nguyên lý dự đoán xác suất ngôn ngữ, khả năng hỗ trợ và giới hạn tự suy diễn thông tin không có thật (`Hallucination`) của Mô hình Ngôn ngữ Lớn (`LLM`) trên danh mục tác vụ thực tế tại doanh nghiệp bán lẻ.
- Thiết lập ma trận phân định trách nhiệm giữa Con người và AI dựa trên mức độ rủi ro suy diễn sai (`Hallucination_Risk`) và độ nhạy cảm dữ liệu cá nhân (`PII_Sensitivity`).
- Thực hành thao tác ẩn danh hóa thông tin cá nhân bằng công cụ Tìm & Thay thế thông thường kết hợp tương tác văn bản, bảng biểu an toàn trên **Google Gemini** và **Google Sheets** cơ bản trong 30 phút.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`Business Analyst Intern` tại Bộ phận Chuyển đổi Số & Vận hành Bán lẻ của doanh nghiệp giả định NovaCare Retail (Hệ thống thiết bị số NovaTech & Chuỗi Nhà thuốc Bình An)**.

### Tình huống kinh doanh
Trong giai đoạn đầu triển khai chương trình nâng cao năng suất văn phòng và điểm bán, Ban Chuyển đổi Số của **NovaCare Retail** đã khảo sát **120 tác vụ nghiệp vụ** từ 6 bộ phận (`CSKH NovaTech`, `Dược sĩ Tư vấn Bình An`, `Marketing Bán lẻ`, `Nhân sự Đào tạo`, `Kế toán Nội bộ`, `Vận hành Cửa hàng`). Kết quả ghi nhận tiềm năng rút ngắn đáng kể thời gian xử lý hành chính lặp lại nếu ứng dụng AI tạo sinh đúng phương pháp.

Tuy nhiên, Bộ phận Pháp chế và Kiểm soát Nội bộ cảnh báo hai rủi ro trọng yếu nếu sử dụng AI thiếu quy trình kiểm soát: (1) nhiều tác vụ có chứa thông tin định danh cá nhân của khách hàng hoặc người bệnh (`Có PII - Cần giả danh hóa`), và (2) các tác vụ thuộc ngưỡng rủi ro cao (`Cao - Y tế` liên quan tư vấn liều dùng thuốc kê đơn tại Nhà thuốc Bình An và `Cao - Tài chính` liên quan phê duyệt hoàn tiền ngoài chính sách bảo hành laptop tại NovaTech) tuyệt đối không được để AI tự động quyết định. Trong **30 phút** thực hành trên lớp, bạn cần đối soát nhanh tệp dữ liệu chính trên Google Sheets, thực nghiệm tương tác an toàn trên Google Gemini và đề xuất quy tắc kiểm soát điền trực tiếp vào Phiếu trình bày bài làm.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/novacare_ai_usecases_audit.csv` (120 bản ghi × 12 cột).
- **Các trường dữ liệu:** `Task_ID`, `Department`, `Business_Task`, `Input_Modality`, `PII_Sensitivity`, `Hallucination_Risk`, `Recommended_Governance`, `Manual_Time_Min`, `AI_Assisted_Time_Min`, `Time_Saved_Min`, `Store_Or_Unit`, `Sample_Operational_Case`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 120 dòng × 12 cột; Tổng `Manual_Time_Min` = 5.300 phút; Tổng `AI_Assisted_Time_Min` = 3.040 phút; Tổng `Time_Saved_Min` = 2.260 phút (tiết kiệm trung bình 18.83 phút/tác vụ; các tác vụ Cấp 3 `Con người quyết định 100%` có thời gian AI tiết kiệm = 0 phút).
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets cơ bản — Đối soát & Lọc nhanh):** Mở Google Sheets, vào `File -> Import -> Upload` tải tệp `novacare_ai_usecases_audit.csv`, tạo tab bản sao làm việc, cố định dòng tiêu đề (`View -> Freeze -> 1 row`), bật bộ lọc (`Data -> Create a filter`) và sử dụng các hàm cơ bản `COUNTA`, `SUM`, `AVERAGE` để kiểm tra quy mô dữ liệu và tổng thời gian.
**Bước 2 (Khử định danh PII thông thường trước khi dùng AI):** Khi xử lý văn bản mẫu có chứa tên riêng hoặc số điện thoại giả lập, nhấn `Ctrl + H` (`Find and replace` thông thường), nhập trực tiếp cụm tên hoặc dãy số mẫu cần che và thay bằng nhãn `[KHACH_HANG_01]`, `[SDT_DA_AN]`.
**Bước 3 (Google Gemini cơ bản — Tách phiên & Kiểm chứng phản hồi):** Truy cập `https://gemini.google.com`, nhấp **`+ New chat`** để mở phiên hội thoại mới, dán văn bản đã ẩn danh hoặc tải bảng dữ liệu không chứa PII lên để yêu cầu tổng hợp, sau đó nhấp biểu tượng chữ **`G` (`Double-check response`)** và đối chiếu lại với bảng dữ liệu gốc.

### Nhiệm vụ 1: Đối soát nhanh danh mục tác vụ AI bằng hàm cơ bản và bộ lọc trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)
1. Trên tab bản sao làm việc của Google Sheets, sử dụng các hàm cơ bản `COUNTA`, `SUM`, `AVERAGE` để tính tổng số dòng tác vụ (`Task_ID`), tổng thời gian và thời gian trung bình của 3 cột `Manual_Time_Min`, `AI_Assisted_Time_Min`, `Time_Saved_Min`.
2. Bật công cụ `Filter` trên tiêu đề bảng để lọc kiểm tra nhanh các nhóm giá trị tại cột `Input_Modality`, `PII_Sensitivity` (`Không PII`, `Có PII - Cần giả danh hóa`) và `Hallucination_Risk`, ghi nhận kết quả đối soát vào Phiếu trình bày bài làm.

### Nhiệm vụ 2: Phân định ranh giới trách nhiệm giữa Con người và AI trên nhóm dòng tiêu biểu (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)
1. Dùng bộ lọc chọn ra **16 dòng tiêu biểu** đại diện đều cho 4 cơ chế tại cột `Recommended_Governance` (`AI tạo bản nháp`, `AI trích xuất + Người kiểm duyệt`, `AI tổng hợp + Người đánh giá`, `Con người quyết định 100%`), kết hợp đọc tình huống thực tế tại cột `Store_Or_Unit` và `Sample_Operational_Case`.
2. Giải thích dựa trên nguyên lý dự đoán xác suất từ vựng của `LLM` vì sao tác vụ `Tư vấn liều dùng thuốc kê đơn cho người bệnh cao tuổi` (`Cao - Y tế`) và `Phê duyệt hoàn tiền ngoài chính sách bảo hành laptop` (`Cao - Tài chính`) bắt buộc gắn cơ chế `Con người quyết định 100%`, đồng thời chọn ra 01 nhóm tác vụ an toàn (`Không PII`, rủi ro `Thap`) có mức tiết kiệm thời gian cao để đề xuất triển khai trước.

### Nhiệm vụ 3: Thực hành ẩn danh hóa PII thông thường và tương tác đa phương thức trên Google Gemini (Phân tích — 10 phút — 3.0 điểm)
1. Chọn 01 mã tác vụ có nhãn `Có PII - Cần giả danh hóa`, viết một câu ghi chú giả lập ngắn (2–3 câu có tên khách hàng giả định `Trần Minh Quân` và số điện thoại giả định `0909123456`), thực hiện thay thế thông thường (`Find & Replace`) sang nhãn `[KHACH_HANG_01]` và `[SDT_DA_AN]` rồi đưa vào phiên **`+ New chat`** trên **Google Gemini** yêu cầu tóm tắt ý chính.
2. Mở một phiên **`+ New chat`** thứ hai trên Google Gemini, trích xuất bảng 15 dòng dữ liệu sạch (`Không PII`) từ tệp CSV tải lên hoặc dán vào khung chat để yêu cầu tổng hợp 3 nhận xét về tiềm năng tiết kiệm thời gian theo phòng ban; sử dụng tính năng `Double-check response` và đối chiếu trực tiếp từng con số AI nêu với kết quả hàm `SUM`/`AVERAGE` trên Google Sheets.

### Nhiệm vụ 4: Đề xuất 03 quy tắc sử dụng AI có trách nhiệm cho nhân viên tuyến đầu (Sáng tạo — 7 phút — 2.5 điểm)
1. Từ kết quả đối soát và thực nghiệm trên Google Gemini, soạn thảo trực tiếp vào Phiếu trình bày bài làm **03 quy tắc vận hành an toàn (AI Usage Guardrails)** áp dụng ngay cho nhân viên CSKH NovaTech và Dược sĩ tư vấn Bình An trong điều kiện giữ nguyên định biên nhân sự hiện tại.
2. Mỗi quy tắc cần chỉ rõ: (1) loại dữ liệu hoặc tình huống áp dụng, (2) thao tác bắt buộc của nhân viên trước và sau khi tương tác với Google Gemini, và (3) cá nhân chịu trách nhiệm phê duyệt cuối cùng trước khi phản hồi khách hàng.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Bảng đối soát dữ liệu trên Google Sheets:** Chứa bản sao làm việc của tệp `novacare_ai_usecases_audit.csv` kèm các ô công thức cơ bản `COUNTA`, `SUM`, `AVERAGE` kiểm tra tổng và trung bình thời gian (chia sẻ quyền xem `Viewer`).
2. **Báo cáo phân tích ranh giới trách nhiệm Con người – AI:** Trình bày lập luận chuyên môn cho nhóm rủi ro cao Y tế / Tài chính và đề xuất tác vụ ưu tiên tại Mục Nhiệm vụ 2 của Phiếu bài làm.
3. **Minh chứng khử định danh PII & tương tác đa phương thức trên Google Gemini:** Ghi lại cặp văn bản trước – sau ẩn danh hóa và nhận xét đối chiếu độ chính xác số liệu tại Mục Nhiệm vụ 3 của Phiếu bài làm.
4. **Bộ 03 quy tắc sử dụng AI có trách nhiệm tại điểm bán:** Hoàn thiện đầy đủ tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S01_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Thống kê và đối soát danh mục tác vụ bằng công cụ Google Sheets cơ bản (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Tạo đúng tab bản sao làm việc, áp dụng chính xác các hàm cơ bản `COUNTA`, `SUM`, `AVERAGE` trên toàn bộ các cột thời gian và sử dụng bộ lọc nhận diện đúng cơ cấu dữ liệu nhạy cảm.
  - *Khá (1.4 – 1.7): Áp dụng đúng công thức tính tổng và trung bình chính nhưng thiếu nhận xét ngắn hoặc định dạng số thập phân chưa đồng nhất.
  - *Trung bình (1.0 – 1.3): Nhập tay giá trị thay vì sử dụng hàm cơ bản hoặc thao tác trực tiếp làm xáo trộn bảng dữ liệu gốc.
  - *Chưa đạt (< 1.0): Nhập sai tệp dữ liệu hoặc không thực hiện bước đối soát cơ bản trên bảng tính.
- **Tiêu chí 2 — Lập luận phân định trách nhiệm giữa Con người và AI (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Giải thích thuyết phục bản chất giới hạn xác suất của `LLM` đối với các tác vụ tư vấn thuốc kê đơn và phê duyệt hoàn tiền ngoại lệ; lựa chọn hợp lý nhóm tác vụ ưu tiên có dẫn chứng từ dữ liệu.
  - *Khá (1.8 – 2.1): Phân biệt đúng 4 mức độ kiểm soát nhưng phần giải thích nguyên nhân rủi ro chuyên môn còn khái quát.
  - *Trung bình (1.3 – 1.7): Chỉ chép lại nhãn phân loại có sẵn trong cột dữ liệu mà chưa phân tích vai trò kiểm duyệt của con người.
  - *Chưa đạt (< 1.3): Đề xuất giao quyền tự động phản hồi trực tiếp cho AI ở các tác vụ y tế hoặc tài chính rủi ro cao.
- **Tiêu chí 3 — Thực hành ẩn danh hóa PII và kiểm chứng phản hồi trên Google Gemini (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Thay thế hoàn toàn 100% thông tin định danh cá nhân giả lập trước khi đưa lên Google Gemini; thực hiện đầy đủ cả lượt văn bản lẫn lượt bảng dữ liệu sạch và đối chiếu rõ ràng kết quả của AI với bảng gốc.
  - *Khá (2.1 – 2.6): Đảm bảo ẩn danh hóa PII và thực hiện đủ 2 lượt tương tác nhưng phần nhận xét đối chiếu độ chính xác còn ngắn gọn.
  - *Trung bình (1.5 – 2.0): Chỉ thực hiện 1 lượt tương tác hoặc còn sót thông tin định danh giả lập chưa thay thế hết.
  - *Chưa đạt (< 1.5): Không có minh chứng tương tác trên Google Gemini hoặc đưa nguyên văn thông tin định danh chưa xử lý vào khung hội thoại.
- **Tiêu chí 4 — Thiết kế bộ 03 quy tắc sử dụng AI an toàn tại điểm bán (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Đủ 3 quy tắc rõ ràng, sát đặc thù vận hành của NovaTech và Nhà thuốc Bình An, xác định cụ thể thao tác kiểm soát trước – sau và đầu mối phê duyệt mà không tăng định biên nhân sự.
  - *Khá (1.8 – 2.1): Đủ 3 quy tắc hợp lý và khả thi nhưng chưa tách rõ người chịu trách nhiệm kiểm duyệt cuối cùng ở từng tình huống.
  - *Trung bình (1.3 – 1.7): Quy tắc diễn đạt chung chung dạng khẩu hiệu, thiếu các bước hành động cụ thể cho nhân viên cửa hàng.
  - *Chưa đạt (< 1.3): Thiếu phần đề xuất quy tắc hoặc nội dung không bám sát nguyên tắc bảo mật và an toàn thông tin.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Hoàn thiện trực tiếp các nội dung báo cáo vào Phiếu trình bày bài làm trong 30 phút thực hành tại lớp và mở quyền **Anyone with the link — Viewer** cho tệp Google Sheets đính kèm.
- Tuyệt đối không sử dụng thông tin cá nhân thật (họ tên kèm số điện thoại thật, số căn cước, đơn thuốc thật) trong suốt quá trình thực hành.
- Cuối giờ, giảng viên mời đại diện 1–2 nhóm chia sẻ nhanh kết quả đối chiếu phản hồi của Google Gemini với bảng số liệu gốc.

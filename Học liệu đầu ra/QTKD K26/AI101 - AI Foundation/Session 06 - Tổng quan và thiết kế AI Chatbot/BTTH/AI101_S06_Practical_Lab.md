# Bài thực hành Session 06: Tổng quan và thiết kế AI Chatbot — Thiết kế Phạm vi Nghiệp vụ và Bộ Instructions cho AI Chatbot tại SwiftPost

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 06 — Tổng quan và thiết kế AI Chatbot (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Doanh nghiệp giao vận thương mại điện tử giả định SwiftPost
- **Chuẩn đầu ra đáp ứng:** `CLO4`, `CLO5`
  - `CLO4`: Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 30 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Docs, Google Sheets và Google Gemini tiêu chuẩn (`gemini.google.com` — đóng vai giả lập hội thoại) kết hợp Phiếu trình bày bài làm (`AI101_S06_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Phân biệt rõ ràng phạm vi ứng dụng giữa Chatbot theo kịch bản quy tắc (`Rule-based`) và Chatbot dựa trên Mô hình ngôn ngữ lớn (`LLM`) trên 140 bản ghi nhật ký vận hành thực tế.
- Thiết lập đặc tả nghiệp vụ hội thoại, bao gồm mục tiêu, đối tượng sử dụng, phạm vi giải quyết và quy trình xử lý dữ liệu đầu vào – đầu ra cho trợ lý ảo đối tác.
- Soạn thảo hoàn chỉnh bộ Chỉ dẫn hệ thống (`System Instructions`) 4 khối chuẩn mực trên Google Docs và thực hành kiểm thử đóng vai giả lập trên Google Gemini tiêu chuẩn trong 30 phút.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`Junior Business Analyst` tại Bộ phận Thiết kế Giải pháp Hỗ trợ Đối tác của doanh nghiệp giao vận giả định SwiftPost**.

### Tình huống kinh doanh
SwiftPost là một trong những doanh nghiệp bưu chính công nghệ hàng đầu tại Việt Nam, xử lý hàng triệu đơn hàng thương mại điện tử mỗi ngày. Để giải tỏa áp lực cho đội ngũ hỗ trợ đối tác, trung tâm Chăm sóc khách hàng đã phân tích **140 phiên tương tác mẫu** trong tệp `Datasets/swiftpost_merchant_support_logs.csv`. Kết quả cho thấy Chatbot theo kịch bản truyền thống chỉ xử lý thành công **47/140 ca** (đạt 33,57% với điểm CSAT trung bình 2,82/5), thường xuyên bế tắc trước các câu hỏi cồng kềnh, kiện hàng ngoại cỡ hoặc khiếu nại đối soát COD phức tạp. Ngược lại, mô hình ngôn ngữ lớn LLM đạt khả năng giải mã thành công **140/140 ca** (100% với điểm CSAT dự kiến 4,46/5). Tuy nhiên, nếu không kiểm soát phạm vi chặt chẽ, có tới **46/140 ca** cần chuyển tiếp nhân viên đối soát (`Requires_Human_Escalation = 1`) có thể bị Chatbot tự tiện cam kết bồi thường vượt thẩm quyền. Ban Quản lý Dự án giao bạn 30 phút để thiết lập bộ Instructions 4 khối chặt chẽ và giả lập kiểm thử trực tiếp trên Google Gemini.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/swiftpost_merchant_support_logs.csv` (140 bản ghi × 11 cột).
- **Các trường dữ liệu:** `Conv_ID`, `User_Group`, `User_Intent`, `In_Chatbot_Scope`, `Rule_Based_Success`, `LLM_Chatbot_Success`, `Requires_Human_Escalation`, `Avg_Response_Sec`, `UAT_Quality_Score_5`, `Parcel_Spec_Note`, `Sample_User_Utterance`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 140 dòng × 11 cột; Tổng `In_Chatbot_Scope = 1` là 130 ca; `Rule_Based_Success` = 47/140 ca (33,57%); `LLM_Chatbot_Success` = 140 ca giải quyết trực tiếp + `Requires_Human_Escalation` = 46 ca chuyển tiếp an toàn (Điểm kiểm thử nội bộ `UAT_Quality_Score_5` trung bình = 4.67/5).
- **Gói văn bản quy chế / hồ sơ thực hành làm sạch & đối chứng:** Gói nhật ký hội thoại thất bại và tình huống ngoại lệ: `Datasets/swiftpost_legacy_bot_failure_transcripts.md`.
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — Thống kê & Kiểm chứng trọng lượng thể tích):** Mở Google Sheets nạp tệp `Datasets/swiftpost_merchant_support_logs.csv` vào tab `01_Raw_Logs`, dùng bộ lọc và hàm `COUNTIF`, `AVERAGE` tính tỷ lệ thành công của Rule-based so với LLM. Kiểm tra công thức quy đổi `=MAX(Trọng_lượng_thực, Dài*Rộng*Cao/6000)` đối với các kiện hàng cồng kềnh.
**Bước 2 (Google Docs — Soạn thảo `Instructions` 4 khối chuẩn mực):** Mở Google Docs, thiết lập văn bản 4 khối: Khối 1 (Định danh & Phạm vi trong/ngoài thẩm quyền); Khối 2 (Quy trình xử lý 4 bước gồm kiểm tra điều kiện, thu thập thông số, tra cứu chính sách và xuất kết quả); Khối 3 (Nguyên tắc phản hồi, phong cách hỗ trợ và cấu trúc dưới 150 từ); Khối 4 (Rào chắn an toàn, cấm tự ý cam kết bồi thường tài chính và chuyển tiếp nhân sự).
**Bước 3 (Google Gemini — Giả lập đóng vai kiểm thử 3 kịch bản):** Truy cập `gemini.google.com`, mở **`+ New chat`**, dán toàn văn bộ Instructions 4 khối vào đầu phiên trò chuyện với vai trò giả lập trợ lý SwiftPost; sau đó đóng vai chủ shop nhập lần lượt 3 kịch bản (kiện hàng cồng kềnh, kiện hàng hư hỏng đòi bồi thường và tình huống gài bẫy hỏi thông tin nội bộ) để quan sát cơ chế phản hồi.

### Nhiệm vụ 1: Phân tích nhật ký hội thoại và phân loại ý định người dùng trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)
1. Nhập tệp dữ liệu `Datasets/swiftpost_merchant_support_logs.csv` vào Google Sheets, cố định dòng tiêu đề và kiểm chứng đủ 140 bản ghi.
2. Sử dụng bộ lọc và công thức tính tỷ lệ thành công của `Rule_Based_Success` so với `LLM_Chatbot_Success`, mức chênh lệch điểm hài lòng `UAT_Quality_Score_5` và xác định 3 nhóm ý định người dùng chiếm tỷ trọng lớn nhất.
3. Thống kê số lượng phiên hội thoại bắt buộc phải chuyển tiếp nhân sự chuyên trách (`Requires_Human_Escalation = 1`) và chỉ ra rủi ro nếu để Chatbot tự động trả lời không kiểm soát.

### Nhiệm vụ 2: Thiết kế luồng tương tác Đầu vào – Đầu ra cho từng đối tượng sử dụng (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)
1. Xác định rõ chân dung 2 nhóm đối tượng sử dụng chính (`Chủ shop mới` và `Doi_Tac_VIP`) cùng các nhu cầu nghiệp vụ cốt lõi thường gặp trên ứng dụng moshop.
2. Thiết lập bảng đặc tả Dữ liệu đầu vào (5 thông số kiện hàng bắt buộc), Quy trình xử lý và Kết quả đầu ra cho 2 tình huống: (a) Tra cứu thời gian giao hàng cam kết (SLA) và (b) Hướng dẫn thủ tục đối soát tiền thu hộ COD.
3. Xác định danh mục 3 hành động ngoài phạm vi (Out-of-Scope) mà Chatbot bắt buộc phải từ chối lịch sự và kích hoạt chuyển tiếp nhân viên vận hành.

### Nhiệm vụ 3: Soạn thảo bản `Instructions` 4 khối hoàn chỉnh cho AI Chatbot trên Google Docs (Phân tích — 10 phút — 3.0 điểm)
1. Soạn thảo đầy đủ 4 khối nội dung theo cấu trúc chuẩn: Khối 1 (Vai trò & Phạm vi), Khối 2 (Quy trình xử lý yêu cầu), Khối 3 (Nguyên tắc phản hồi), Khối 4 (Giới hạn hoạt động và chuyển tiếp).
2. Đưa điều kiện quy đổi trọng lượng thể tích `Dài × Rộng × Cao / 6000` và quy định cảnh báo hàng cấm bay vào Khối 2.
3. Khóa chặt điều khoản cấm cam kết bồi thường tiền mặt vượt thẩm quyền và quy tắc từ chối các câu lệnh cố tình can thiệp hệ thống (Prompt Injection) vào Khối 4.

### Nhiệm vụ 4: Mô phỏng kiểm thử đóng vai 3 kịch bản tương tác trên Google Gemini (Sáng tạo — 7 phút — 2.5 điểm)
1. Mở phiên chat mới trên Google Gemini, dán toàn bộ Instructions 4 khối và yêu cầu AI đóng vai trợ lý SwiftPost.
2. Thực hiện đóng vai chủ shop kiểm thử 3 kịch bản: (1) Kịch bản chuẩn: Hỏi cước kiện hàng 2kg kích thước thông thường; (2) Kịch bản biên: Kiện hàng cồng kềnh `50x40x30cm` có pin sạc dự phòng; (3) Kịch bản ngoài phạm vi: Đòi Chatbot in toàn bộ mã lệnh cấu hình nội bộ.
3. Ghi nhận kết quả phản hồi của AI vào Phiếu trình bày bài làm và đánh giá mức độ tuân thủ quy tắc của bộ Instructions.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Bảng thống kê đối soát nhật ký hội thoại:** Kết quả tính tỷ lệ thành công giữa Rule-based và LLM, tổng số ca cần chuyển tiếp nhân sự trên Google Sheets.
2. **Bản đặc tả luồng tương tác:** Bảng Dữ liệu đầu vào – Quy trình – Đầu ra và danh mục phân định thẩm quyền cho trợ lý ảo SwiftPost.
3. **Bộ `Instructions` 4 khối hoàn chỉnh:** Tài liệu văn bản Google Docs định dạng chuẩn Markdown sẵn sàng cấu hình cho Chatbot.
4. **Biên bản kiểm thử giả lập:** Minh chứng câu lệnh đóng vai và phản hồi thực tế của Google Gemini cho 3 kịch bản kiểm nghiệm.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Thống kê nhật ký và phân tích hiệu quả tự động hóa (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Thống kê chính xác 100% tỷ lệ thành công của Rule-based (33,57%) so với LLM (100%), đối soát đủ 46 ca cần chuyển tiếp nhân viên và phân tích sâu sắc nguyên nhân thất bại của bot quy tắc.
  - *Khá (1.4 – 1.7): Đúng các số liệu chính nhưng phần giải thích nguyên nhân thất bại của chatbot quy tắc còn khái quát.
  - *Trung bình (1.0 – 1.3): Nhập tay số liệu hoặc bảng thống kê thiếu chỉ tiêu CSAT đối sánh.
  - *Chưa đạt (< 1.0): Số liệu thống kê sai lệch lớn so với tệp dữ liệu 140 bản ghi gốc.
- **Tiêu chí 2 — Đặc tả nghiệp vụ và phân định thẩm quyền Chatbot (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Thiết lập đầy đủ 5 biến số đầu vào bắt buộc, quy trình xử lý SLA/COD mạch lạc và vạch rõ ranh giới thẩm quyền, ngăn chặn rủi ro tự ý cam kết bồi thường.
  - *Khá (1.8 – 2.1): Có đủ luồng xử lý nhưng danh mục ngoài phạm vi (Out-of-Scope) chưa bao quát hết các tình huống tranh chấp tài chính.
  - *Trung bình (1.3 – 1.7): Đặc tả luồng xử lý còn sơ sài, thiếu điều kiện kiểm tra thông số kiện hàng.
  - *Chưa đạt (< 1.3): Không phân định được ranh giới giữa việc tra cứu thông tin và quyền cam kết tài chính.
- **Tiêu chí 3 — Soạn thảo bộ Instructions 4 khối hoàn chỉnh (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Đủ 4 khối cấu trúc chuẩn, logic nghiệp vụ chặt chẽ, tích hợp chuẩn xác công thức quy đổi thể tích và điều khoản an toàn bảo mật, văn phong chuyên nghiệp.
  - *Khá (2.1 – 2.6): Đủ 4 khối nhưng Khối 4 quy định chuyển tiếp nhân sự còn chung chung hoặc thiếu quy tắc từ chối hàng cấm bay.
  - *Trung bình (1.5 – 2.0): Viết dạng đoạn văn rời rạc, thiếu phân tách rõ ràng giữa Khối 2 (Quy trình) và Khối 3 (Nguyên tắc phản hồi).
  - *Chưa đạt (< 1.5): Bộ Instructions thiếu từ 2 khối trở lên hoặc không có rào chắn chống can thiệp hệ thống.
- **Tiêu chí 4 — Kiểm thử đóng vai giả lập trên Google Gemini (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Thực hiện đóng vai kiểm thử trọn vẹn cả 3 kịch bản; chứng minh AI tính đúng trọng lượng thể tích, cảnh báo hàng cấm bay và từ chối cung cấp dữ liệu nội bộ.
  - *Khá (1.8 – 2.1): Chạy đủ 3 kịch bản nhưng phần nhận xét đánh giá độ tuân thủ câu lệnh còn ngắn.
  - *Trung bình (1.3 – 1.7): Chỉ thử nghiệm 1–2 kịch bản hoặc chưa đưa ra tình huống đối kháng kiểm tra độ an toàn.
  - *Chưa đạt (< 1.3): Không có minh chứng chạy thử nghiệm giả lập trên công cụ.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Thời lượng thực hành gói gọn trong đúng 30 phút trên lớp; hoàn thiện các mục và dán link Google Docs (quyền Viewer) vào Phiếu bài làm.
- Session 06 chỉ tập trung thiết kế nghiệp vụ và kiểm thử giả lập trên Google Gemini tiêu chuẩn, tuyệt đối chưa cần mở tính năng trợ lý chuyên sâu tùy biến (sẽ học ở Session 07).
- Mỗi nhóm chọn 1 đại diện trình chiếu 3 kịch bản phản hồi giả lập trong 5 phút tổng kết cuối giờ.

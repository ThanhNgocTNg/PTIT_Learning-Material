# Bài tập về nhà: Phân loại tác vụ AI hỗ trợ nháp và con người quyết định tại trung tâm CSKH NovaTech

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S01_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 01 - Tổng quan về AI tạo sinh
- **Nội dung trọng tâm:** Lesson 2: Ứng dụng AI trong doanh nghiệp
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (cửa sổ chat tiêu chuẩn tại `gemini.google.com`), Google Docs và Google Sheets cơ bản (`Filter`, `SUM`, `AVERAGE`, `COUNTA`)

## 2. Bối cảnh
Giai đoạn 2024 - 2026, Doanh nghiệp bán lẻ giả định NovaCare Retail vận hành hơn 630 cửa hàng NovaTech trên toàn quốc, tiếp nhận hàng chục nghìn lượt liên hệ mỗi tuần về tư vấn cấu hình laptop, tra cứu lịch hẹn bảo hành và yêu cầu hoàn tiền đơn hàng. Ban Chuyển đổi số bắt đầu triển khai Google Gemini để rút ngắn thời gian xử lý văn bản, song yêu cầu phân tách rõ ràng giữa việc tạo bản nháp và quyền phê duyệt tài chính.

## 3. Tình huống
Bạn đảm nhận vai trò Thực tập sinh Vận hành Dịch vụ Khách hàng tại Trung tâm CSKH NovaTech khu vực phía Bắc. Một số nhân viên mới đang giao phó toàn bộ việc phản hồi khách hàng cho AI, kể cả các ca đòi bồi thường ngoài chính sách, gây rủi ro sai lệch cam kết tài chính. Trưởng ca yêu cầu bạn rà soát 7 tác vụ thực tế trong ngày để phân định ranh giới giữa AI tạo sinh và con người.

## 4. Dữ liệu / Thông tin đầu vào
Bảng trích xuất 7 tác vụ nghiệp vụ điển hình tại Trung tâm CSKH NovaTech (đối chiếu cấu trúc với tệp dữ liệu `Datasets/novacare_ai_usecases_audit.csv`):

<div class="overflow-x-auto">

| Ma_Tac_Vu | Bo_Phan | Mo_Ta_Cong_Viec | Dau_Vao | Rui_Ro_Sai_Lech | Thoi_Gian_Thu_Cong_Phut |
| :--- | :--- | :--- | :--- | :--- | :--- |
| NCR_CS_01 | CSKH Online | Tóm tắt chuỗi 8 email trao đổi lịch hẹn sửa laptop đã che tên khách | Văn bản | Thấp | 25 |
| NCR_CS_02 | CSKH Online | Soạn khung tin nhắn cảm ơn khách mua phụ kiện sau 3 ngày | Văn bản | Thấp | 20 |
| NCR_CS_03 | Khiếu nại | Phê duyệt hoàn tiền mặt 4.500.000 VND cho máy lỗi ngoại quan sau 20 ngày | Biên bản | Cao - Tài chính | 35 |
| NCR_CS_04 | Tổng đài | Chuyển văn phong email từ chối bảo hành rơi nước sang lịch sự, trung tính | Văn bản | Trung bình | 30 |
| NCR_CS_05 | Khiếu nại | Quyết định tặng phiếu mua hàng 1.000.000 VND để giữ chân khách VIP | Hồ sơ đơn | Cao - Tài chính | 25 |
| NCR_CS_06 | Hỗ trợ kỹ thuật | Tổng hợp danh sách câu hỏi thường gặp về cài đặt Windows 11 bản quyền | Tài liệu | Thấp | 45 |
| NCR_CS_07 | Pháp chế CSKH | Ký xác nhận văn bản giải trình tranh chấp bảo hành gửi cơ quan bảo vệ người tiêu dùng | Hồ sơ pháp lý | Cao - Pháp lý | 60 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/novacare_ai_usecases_audit.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân loại toàn bộ 7 tác vụ trong bảng vào đúng 3 nhóm quản trị: (a) AI hỗ trợ tạo bản nháp nhanh, (b) AI tổng hợp kèm nhân sự kiểm duyệt nội dung, và (c) Con người ra quyết định 100%, đồng thời giải thích lý do dựa trên bản chất xác suất của mô hình ngôn ngữ lớn (LLM).
2. Chọn 2 tác vụ thuộc nhóm (a) hoặc (b) (`NCR_CS_01` và `NCR_CS_04`), thực hành nhập yêu cầu lên Google Gemini để tạo bản nháp mẫu và ghi nhận lại kết quả phản hồi thực tế.
3. Xác định 2 hậu quả vận hành cụ thể nếu nhân viên để Google Gemini tự động trả lời khách hàng ở tác vụ `NCR_CS_03` và `NCR_CS_07` mà không qua bước phê duyệt của cấp quản lý.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Rà soát an toàn thông tin và thống kê cơ bản:** Kiểm tra bảng dữ liệu tại Mục 4 (có thể kết hợp bộ lọc `Filter` và các hàm cơ bản `SUM`, `AVERAGE`, `COUNTA` trên Google Sheets nếu cần tính toán), đồng thời ẩn danh hóa hoàn toàn mọi thông tin định danh cá nhân (PII) hoặc dữ liệu mật trước khi đưa lên AI.
2. **Bước 2 — Thực hành tương tác trực tiếp trên Google Gemini:** Truy cập `https://gemini.google.com`, mở cuộc trò chuyện mới, nhập yêu cầu rõ ràng kèm dữ liệu sạch (văn bản hoặc hình ảnh/tài liệu hợp lệ) và thu thập phản hồi thực tế của mô hình.
3. **Bước 3 — Đối chiếu kiểm chứng kết quả (Human-in-the-Loop):** Rà soát từng con số, thông tin trong phản hồi của Google Gemini đối chiếu ngược với bảng dữ liệu gốc ở Mục 4 nhằm phát hiện chi tiết tự suy diễn thiếu căn cứ và hoàn thiện báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bảng phân loại 7 tác vụ CSKH NovaTech kèm lập luận phân định trách nhiệm giữa con người và AI.
  - (2) Minh chứng câu lệnh đã nhập và bản nháp phản hồi thu được từ Google Gemini cho 2 tác vụ `NCR_CS_01` và `NCR_CS_04`.
  - (3) Phân tích 2 rủi ro vận hành - tài chính đối với nhóm tác vụ yêu cầu con người quyết định 100%.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân loại toàn bộ 7 tác vụ trong bảng vào đúng 3 nhóm quản trị (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chọn 2 tác vụ thuộc nhóm (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xác định 2 hậu quả vận hành cụ thể nếu nhân viên để Google (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 450 - 600 từ, tách rõ 3 phần tương ứng với 3 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.

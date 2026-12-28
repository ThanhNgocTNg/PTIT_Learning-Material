# Bài tập về nhà: Thiết kế đặc tả mục tiêu, phạm vi và luồng dữ liệu đầu vào - đầu ra cho trợ lý AI hỗ trợ đối soát COD tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Thiết kế phạm vi, I/O và quy trình xử lý cho AI Chatbot
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Sau giai đoạn khảo sát, SwiftPost quyết định xây dựng trợ lý AI chuyên biệt mang tên `moshop COD Assistant` tích hợp trực tiếp trong màn hình Ví tiền của ứng dụng moshop. Trợ lý này kỳ vọng giải quyết tối thiểu 75% thắc mắc về dòng tiền thu hộ, cách tính cước cấn trừ và tra cứu lịch chuyển khoản mà không xâm phạm nguyên tắc an toàn tài chính.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Thiết kế Sản phẩm AI (AI Product Designer) phụ trách tính năng moshop COD Assistant tại SwiftPost**. Đội ngũ kỹ thuật yêu cầu một bản đặc tả thiết kế chatbot hoàn chỉnh trước khi cấu hình mô hình LLM. Hiện tại, các yêu cầu của chủ shop có độ phức tạp khác nhau: có câu chỉ cần đọc công thức cấn trừ, có câu đòi hỏi kiểm tra trạng thái phiên chuyển tiền ngân hàng, và có câu yêu cầu thay đổi thông tin thụ hưởng nhạy cảm. Bạn cần chuyển hóa tập dữ liệu thực tế thành bản thiết kế hệ thống bài bản.

## 4. Dữ liệu / Thông tin đầu vào
Bảng phân tích 8 nhóm truy vấn trọng tâm trên màn hình Ví moshop tổng hợp từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Ma_Nhom | User_Intent | Tan_Suat_Ngay | Du_Lieu_Can_Doi_Chieu | In_Chatbot_Scope | Requires_Human_Escalation | Avg_Response_Sec | CSAT_Muc_Tieu |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| COD_01 | Giai thich cong thuc Tien COD thuc nhan | 1850 | Tong COD - Cuoc van chuyen - Phi dich vu - Cuoc hoan | 1 | 0 | 2.8 | 4.8 |
| COD_02 | Tra cuu trang thai phien chuyen khoan | 1420 | Ma phien doi soat, Trang thai ngan hang (Pending/Success) | 1 | 0 | 3.1 | 4.8 |
| COD_03 | Kiem tra chi tiet cac don bi tru cuoc hoan | 960 | Danh sach ma don hoan trong ky doi soat | 1 | 0 | 3.5 | 4.7 |
| COD_04 | Huong dan bat tinh nang Ung tien COD nhanh | 740 | Dieu kien shop hoat dong >= 30 ngay, phi ung 0.5% | 1 | 0 | 3.0 | 4.7 |
| COD_05 | Khieu nai sai lech tien thu ho thuc te | 310 | Anh bien lai thu tien, Ma van don, So tien lech | 1 | 1 | 4.0 | 4.5 |
| COD_06 | Yeu cau doi so tai khoan ngan hang nhan COD | 280 | Xac thuc eKYC, OTP chu shop (cam doi qua chat) | 0 | 1 | 2.9 | 4.6 |
| COD_07 | Tra soat lenh chuyen tien thanh cong nhung chua nhan | 190 | Ma giao dich Napas/CITAD, Sao ke ngan hang | 1 | 1 | 4.2 | 4.5 |
| COD_08 | Tu van vay von tin chap kinh doanh ngan hang | 95 | Ngoai nghiep vu giao nhan va doi soat SwiftPost | 0 | 0 | 2.2 | 4.3 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Tính tổng lượng truy vấn/ngày trên toàn bộ 8 nhóm và tỷ trọng % khối lượng truy vấn mà `moshop COD Assistant` có thể **giải quyết tự động hoàn toàn** (`In_Chatbot_Scope = 1` và `Requires_Human_Escalation = 0`), đối chiếu với mục tiêu 75% của dự án.
2. Thiết lập **Mục tiêu định lượng, Phạm vi trong thẩm quyền (In-scope) và Ngoài thẩm quyền (Out-of-scope)** cho `moshop COD Assistant`, giải thích rõ lý do an toàn bảo mật khiến nhóm `COD_06` tuyệt đối không được thực hiện qua cửa sổ chat.
3. Thiết kế đặc tả `Input - Quy trình xử lý 4 bước - Output` cho 3 tình huống đại diện (tra cứu công thức, khiếu nại lệch tiền, yêu cầu đổi tài khoản ngân hàng), sau đó soạn khối Quy trình xử lý & Nguyên tắc phản hồi trong bản `Instructions 4 khối` trên Google Docs và giả lập thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bảng tính tổng lượng truy vấn ngày và tỷ trọng giải quyết tự động hoàn toàn của trợ lý đối soát COD.
  - (2) Đặc tả mục tiêu định lượng, phạm vi trong thẩm quyền (In-scope) và ngoài thẩm quyền (Out-of-scope) bảo mật tài khoản.
  - (3) Đặc tả luồng Input - Output cho 3 tình huống đại diện kèm bản thiết kế khối Instructions và kết quả đóng vai thử nghiệm trên Google Gemini tiêu chuẩn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Tính tổng lượng truy vấn/ngày trên toàn bộ 8 nhóm và tỷ trọng % (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết lập **Mục tiêu định lượng, Phạm vi trong thẩm quyền (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế đặc tả `Input - Quy trình xử lý 4 bước - Output` (25% - 2.5 điểm):**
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

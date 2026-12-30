# Bài tập về nhà: Xác định đối tượng người dùng, ý định giao tiếp và ranh giới phạm vi của chatbot tra cứu vận đơn người nhận tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 2: Tư duy thiết kế AI Chatbot
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Bên cạnh nhóm chủ shop, SwiftPost tiếp nhận hàng chục nghìn lượt truy vấn mỗi ngày từ người mua hàng cuối (`Nguoi Nhan Hang Cuoi`) qua Zalo OA và trang tra cứu vận đơn. Người nhận thường hỏi giờ bưu tá giao hàng, xin đổi địa chỉ nhận sang cơ quan hoặc phản ánh thái độ phục vụ. Nếu không xác định rõ phạm vi ngay từ khâu thiết kế, chatbot dễ hứa hẹn thay đổi lộ trình vận đơn vượt thẩm quyền của chủ shop.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Thiết kế Trải nghiệm Hội thoại (Conversation Designer) phụ trách kênh Người nhận tại SwiftPost**. Đội dự án chuẩn bị xây dựng trợ lý AI phục vụ riêng nhóm `Nguoi Nhan Hang Cuoi`, nhưng bản phác thảo ban đầu đang trộn lẫn quyền của người nhận hàng với quyền của người gửi hàng (chủ shop). Bạn cần bóc tách nhật ký truy vấn thực tế để định nghĩa rõ chân dung người dùng, phạm vi trong/ngoài thẩm quyền của chatbot và cặp dữ liệu đầu vào - đầu ra chuẩn.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tổng hợp 8 mẫu yêu cầu thực tế từ nhóm `Nguoi Nhan Hang Cuoi` trích xuất từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Conv_ID | User_Group | User_Intent | Mo_Ta_Yeu_Cau_Nguoi_Nhan | In_Chatbot_Scope | Requires_Human_Escalation | Avg_Response_Sec | CSAT_Score_5 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SWP_BOT_001 | Nguoi Nhan Hang Cuoi | Tra cuu trang thai don hang | Kiem tra ma van don S21048921 hien dang o kho nao | 1 | 0 | 2.9 | 5 |
| SWP_BOT_004 | Nguoi Nhan Hang Cuoi | Bao cao hu hong kien hang | Hop my pham nhan luc sang bi vo chai thuy tinh ben trong | 1 | 1 | 2.9 | 5 |
| SWP_BOT_015 | Nguoi Nhan Hang Cuoi | Hen giao khung gio hanh chinh | Nhan buu ta giao sau 14h chieu vi sang toi di hop | 1 | 0 | 3.3 | 5 |
| SWP_BOT_022 | Nguoi Nhan Hang Cuoi | Yeu cau sua gia tien COD | Shop nhan giam cho toi 50.000d, nho bot sua luon tien thu ho tren don | 0 | 1 | 3.8 | 3 |
| SWP_BOT_029 | Nguoi Nhan Hang Cuoi | Doi dia chi nhan khac quan | Chuyen don tu quan Cau Giay sang quan Ha Dong giup toi | 0 | 1 | 4.1 | 4 |
| SWP_BOT_036 | Nguoi Nhan Hang Cuoi | Tra cuu quy dinh dong kiem | Don hang thoi trang SwiftPost co cho xem thu hang truoc khi thanh toan khong? | 1 | 0 | 2.6 | 5 |
| SWP_BOT_048 | Nguoi Nhan Hang Cuoi | Khieu nai buu ta tu y huy don | Toi khong nhan duoc cuoc goi nao ma trang thai bao khach hen giao lai | 1 | 1 | 3.5 | 4 |
| SWP_BOT_057 | Nguoi Nhan Hang Cuoi | Hoi cuoc van chuyen noi bo | Cho hoi bang gia chiet khau hop dong rieng cua shop ABC voi SwiftPost | 0 | 0 | 2.4 | 4 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích đặc điểm hành vi của nhóm `Nguoi Nhan Hang Cuoi` và lập danh mục phân tách rõ 5 yêu cầu thuộc phạm vi xử lý của chatbot (`In_Chatbot_Scope = 1`) với 3 yêu cầu ngoài phạm vi (`In_Chatbot_Scope = 0`), giải thích lý do nghiệp vụ cho từng trường hợp ngoài phạm vi.
2. Đối với các yêu cầu nằm trong phạm vi (`SWP_BOT_001`, `004`, `015`, `036`, `048`), xác định cụ thể **dữ liệu đầu vào bắt buộc** mà chatbot cần thu thập từ người nhận và **kết quả đầu ra mong đợi** ở từng tình huống.
3. Đề xuất quy tắc ứng xử an toàn cho chatbot đối với 2 tình huống nhạy cảm là `SWP_BOT_022` (yêu cầu sửa tiền COD) và `SWP_BOT_057` (hỏi thông tin hợp đồng riêng của chủ shop) để bảo vệ quyền lợi đối tác và bảo mật thông tin.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Chân dung người nhận hàng và phân tích ranh giới trong/ngoài phạm vi trên 8 mẫu.
  - (2) Đặc tả Input - Output cho 5 tình huống trong phạm vi.
  - (3) Quy tắc phản hồi từ chối/hướng dẫn đúng thẩm quyền cho 2 tình huống nhạy cảm.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích đặc điểm hành vi của nhóm `Nguoi Nhan Hang Cuoi` và lập (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Đối với các yêu cầu nằm trong phạm vi (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đề xuất quy tắc ứng xử an toàn cho chatbot đối với 2 tình (25% - 2.5 điểm):**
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

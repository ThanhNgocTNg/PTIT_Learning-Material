# Bài tập về nhà: Phân tích nguyên nhân thất bại của chatbot quy tắc khi xử lý câu hỏi cước phí liên tỉnh đa điều kiện tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 1 & Lesson 2: Phân tích hiệu năng Chatbot và thiết kế luồng tương tác
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Biểu phí vận chuyển của SwiftPost phụ thuộc đồng thời vào nhiều biến số: tuyến nội tỉnh/nội miền/liên miền, trọng lượng thực tế so với trọng lượng quy đổi theo kích thước thùng hàng, hình thức vận chuyển (đường bộ hay đường bay) và phụ phí vùng xa. Nhiều chủ shop mới kinh doanh hàng gia dụng cồng kềnh thường đặt câu hỏi tính cước bằng ngôn ngữ đời thường kèm kích thước dài - rộng - cao cụ thể.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Vận hành Số (Digital Operations Analyst) tại SwiftPost**. Thống kê từ hệ thống cho thấy nhóm câu hỏi `Hoi bang cuoc lien tinh` có tỷ lệ giải quyết thành công bằng chatbot quy tắc rất thấp, khiến hàng nghìn phiên chat bị dồn sang tổng đài viên mỗi ngày. Bạn cần phân tích dữ liệu đối chiếu dưới đây để chỉ ra nguyên nhân kỹ thuật - nghiệp vụ khiến chatbot quy tắc thất bại và xác định cấu trúc thông tin đầu vào/đầu ra chuẩn cho chatbot LLM mới.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu đối chiếu 8 phiên hỏi cước phí của chủ shop trích xuất từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Conv_ID | Tuyen_Van_Chuyen | Thong_So_Kien_Hang_Shop_Gui | Rule_Based_Success | LLM_Chatbot_Success | Avg_Response_Sec | CSAT_Rule_5 | CSAT_LLM_5 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SWP_BOT_005 | Ha Noi - Da Nang | Hop giay 1.2kg, kich thuoc 25x15x12cm, di duong bo | 0 | 1 | 3.5 | 2 | 5 |
| SWP_BOT_062 | TP.HCM - Binh Duong | Tui quan ao 0.5kg, hoi gia cuoc co ban | 1 | 1 | 2.4 | 5 | 5 |
| SWP_BOT_068 | Ha Noi - TP.HCM | Noi chien khong dau nang 4kg nhung thung to 45x40x40cm, di bay | 0 | 1 | 3.9 | 2 | 5 |
| SWP_BOT_074 | TP.HCM - Phu Quoc | Kien hang my pham 2kg co pin dung dich, giao ra dao | 0 | 1 | 4.1 | 1 | 4 |
| SWP_BOT_081 | Da Nang - Hue | Don sach 0.8kg kich thuoc nho gon | 1 | 1 | 2.6 | 4 | 5 |
| SWP_BOT_089 | Ha Noi - Can Tho | Vali keo nang 3kg, kich thuoc 60x40x25cm, hoi sao tinh cuoc 10kg? | 0 | 1 | 3.8 | 2 | 5 |
| SWP_BOT_095 | TP.HCM - Ha Noi | Shop gui 30 don/ngay mặt hang phu kien 0.3kg, xin uoc tinh cuoc | 0 | 1 | 3.6 | 3 | 5 |
| SWP_BOT_102 | Ha Noi - Hai Phong | Hop banh keo 1.5kg goi tieu chuan | 1 | 1 | 2.7 | 4 | 5 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Đưa bảng dữ liệu vào Google Sheets (hoặc tính toán trực tiếp) để so sánh tỷ lệ xử lý thành công và điểm hài lòng trung bình (`CSAT_Rule_5` so với `CSAT_LLM_5`) giữa hai mô hình, đặc biệt bóc tách riêng nhóm **5 kiện hàng phức tạp/cồng kềnh** (`005`, `068`, `074`, `089`, `095`).
2. Phân tích 3 nguyên nhân cốt lõi khiến chatbot kịch bản quy tắc thất bại hoàn toàn ở 5 mã phức tạp trên (gợi ý: bài toán quy đổi trọng lượng thể tích `Dài x Rộng x Cao / 6000`, điều kiện hàng đặc thù đi đảo/đường bay, và cách diễn đạt phi cấu trúc của chủ shop).
3. Thiết kế **Danh sách kiểm tra dữ liệu đầu vào (Input Checklist)** gồm 5 biến số bắt buộc mà AI Chatbot LLM phải hỏi đủ trước khi ước tính cước phí liên tỉnh cho chủ shop để tránh báo sai cước.
4. Giả lập thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn bằng cách dán `Input Checklist` 5 biến số vừa thiết kế làm chỉ dẫn đóng vai để xử lý 01 câu hỏi thiếu kích thước kiện hàng đi đảo, qua đó đánh giá khả năng ngăn chặn báo sai cước quy đổi thể tích.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Thống kê đối chiếu tỷ lệ thành công và mức tăng CSAT giữa Rule-based và LLM.
  - (2) Phân tích 3 nguyên nhân thất bại của chatbot quy tắc trên các ca cước phí đa điều kiện.
  - (3) Bộ Input Checklist 5 biến số cho AI Chatbot.
  - (4) Minh chứng đóng vai thử nghiệm `Input Checklist` trên cửa sổ chat Google Gemini tiêu chuẩn và đánh giá hiệu quả chặn lỗi báo sai cước.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Đưa bảng dữ liệu vào Google Sheets (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Phân tích 3 nguyên nhân cốt lõi khiến chatbot kịch bản quy tắc thất (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế **Danh sách kiểm tra dữ liệu đầu vào (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Giả lập thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn bằng cách (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 600 - 750 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.

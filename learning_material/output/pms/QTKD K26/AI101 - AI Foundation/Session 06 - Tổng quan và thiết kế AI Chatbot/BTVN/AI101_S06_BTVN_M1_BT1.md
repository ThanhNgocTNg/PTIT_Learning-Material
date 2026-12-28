# Bài tập về nhà: Phân loại yêu cầu đối soát tiền thu hộ COD phù hợp với chatbot quy tắc và chatbot LLM tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 1: Tổng quan về AI Chatbot
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Giai đoạn 2024 - 2026, Doanh nghiệp giao vận thương mại điện tử giả định SwiftPost phục vụ hàng trăm nghìn nhà bán hàng trực tuyến thông qua ứng dụng moshop với lịch đối soát tiền thu hộ (COD) linh hoạt theo tuần hoặc theo ngày. Vào các ngày thứ Ba và thứ Sáu hàng tuần, lượng tin nhắn từ chủ shop nhỏ lẻ hỏi về lịch chuyển khoản COD và phí dịch vụ tăng cao trên kênh chat trực tuyến. Bộ phận Chăm sóc Đối tác đang rà soát lại hệ thống tự động để tách bạch các câu hỏi tra cứu cố định với các câu hỏi diễn đạt tự nhiên nhiều ý.

## 3. Tình huống
Bạn đảm nhận vai trò **Thực tập sinh Phân tích Nghiệp vụ Chăm sóc Đối tác (Merchant Support BA Intern) tại SwiftPost**. Hệ thống nút bấm tự động hiện tại chỉ nhận diện được từ khóa cứng nên thường trả lời sai khi chủ shop gộp nhiều câu hỏi về phí chuyển khoản, cước hoàn và lịch đối soát trong cùng một tin nhắn. Trưởng nhóm giao bạn phân loại tập nhật ký hội thoại mẫu để xác định yêu cầu nào xử lý tốt bằng chatbot kịch bản quy tắc (Rule-based), yêu cầu nào cần chatbot sử dụng mô hình ngôn ngữ lớn (LLM) và yêu cầu nào phải chuyển nhân viên.

## 4. Dữ liệu / Thông tin đầu vào
Trích đoạn 8 phiên hội thoại của nhóm `Shop Online Nho le` từ bộ dữ liệu `Datasets/swiftpost_merchant_support_logs.csv` kèm nội dung tin nhắn thực tế:

<div class="overflow-x-auto">

| Conv_ID | User_Intent | Noi_Dung_Tin_Nhan_Shop | Rule_Based_Success | LLM_Chatbot_Success | Requires_Human_Escalation | Avg_Response_Sec | CSAT_Score_5 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SWP_BOT_002 | Doi soat tien COD | Shop muon xem lich doi soat COD dinh ky trong tuan nay | 1 | 1 | 0 | 2.8 | 5 |
| SWP_BOT_011 | Doi soat tien COD | Sao don 8492 giao xong hom qua ma ky doi soat sang nay chua thay cong tien? | 0 | 1 | 0 | 3.4 | 5 |
| SWP_BOT_018 | Hoi phi chuyen khoan | Phi chuyen khoan doi soat qua ngan hang Vietcombank tinh bao nhieu mot lan? | 1 | 1 | 0 | 2.5 | 5 |
| SWP_BOT_024 | Giai thich khau tru COD | Ky nay shop bi tru 65.000d cuoc hoan 2 don nhung 1 don khach bao chua ai goi | 0 | 1 | 1 | 4.2 | 4 |
| SWP_BOT_031 | Doi lich doi soat | Huong dan shop doi lich nhan tien COD tu thu 2-4-6 sang nhan hang ngay tren app | 0 | 1 | 0 | 3.2 | 5 |
| SWP_BOT_039 | Loi tai khoan ngan hang | Lenh chuyen COD bao sai ten chu tai khoan, shop can cap nhat gấp trong chieu nay | 0 | 0 | 1 | 4.8 | 3 |
| SWP_BOT_045 | Tra cuu bieu phi COD | Don thu ho 4.500.000d di noi tinh Ha Noi co mat them phi bao hiem khong? | 0 | 1 | 0 | 3.1 | 5 |
| SWP_BOT_052 | Xac nhan trang thai lenh | Kiem tra giup ma phien doi soat DS9921 da chuyen sang ngan hang chua? | 1 | 1 | 0 | 2.7 | 5 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Sao chép bảng dữ liệu vào tài liệu làm việc và phân loại toàn bộ 8 phiên hội thoại thành 3 nhóm xử lý: (a) Chatbot kịch bản quy tắc xử lý hiệu quả, (b) Cần Chatbot LLM chuyên biệt giải thích ngữ cảnh, và (c) Bắt buộc chuyển tiếp nhân viên đối soát (`Requires_Human_Escalation = 1`).
2. Tính tỷ lệ xử lý thành công của `Rule_Based_Success` so với `LLM_Chatbot_Success` trên 8 mẫu trên, đồng thời giải thích cụ thể vì sao các mã `SWP_BOT_011`, `SWP_BOT_031` và `SWP_BOT_045` khiến chatbot quy tắc thất bại nhưng chatbot LLM lại giải quyết được.
3. Xác định 4 thành phần cơ bản cần có nếu SwiftPost triển khai một AI Chatbot chuyên biệt hỗ trợ tra cứu chính sách đối soát COD trên ứng dụng moshop (phân biệt rõ với một công cụ AI đa mục đích thông thường).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Danh mục phân loại 8 phiên hội thoại theo 3 cơ chế xử lý.
  - (2) So sánh định lượng tỷ lệ thành công Rule-based và LLM kèm giải thích nguyên nhân ngôn ngữ tự nhiên.
  - (3) Mô tả 4 thành phần cốt lõi của AI Chatbot chuyên biệt đối soát COD.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Sao chép bảng dữ liệu vào tài liệu làm việc và phân loại toàn (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Tính tỷ lệ xử lý thành công của `Rule_Based_Success` so với `LLM_Chatbot_Success` trên 8 mẫu trên (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xác định 4 thành phần cơ bản cần có nếu SwiftPost triển khai một (25% - 2.5 điểm):**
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

# Bài tập về nhà: Đánh giá hiệu suất phản hồi và mức độ hài lòng giữa chatbot truyền thống và chatbot LLM cho người nhận hàng tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 1 & Lesson 2: Đánh giá hiệu suất và phân luồng tình huống tương tác
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Trong các đợt cao điểm mua sắm trực tuyến (Sale đôi 11/11, 12/12 và cận Tết), lưu lượng người nhận hàng tra cứu trên kênh hỗ trợ SwiftPost tăng gấp 3 lần ngày thường. Ban Giám đốc Dịch vụ Khách hàng muốn đánh giá xem việc nâng cấp lên chatbot LLM có giúp cải thiện đồng thời tỷ lệ tự phục vụ và điểm hài lòng CSAT mà vẫn giữ được tốc độ phản hồi dưới ngưỡng 4,5 giây hay không.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Kiểm soát Chất lượng Dịch vụ Số (Digital CX Quality Analyst) tại SwiftPost**. Báo cáo thử nghiệm trên 8 nhóm ý định phổ biến của người nhận hàng cho thấy một số nhóm ý định đạt điểm CSAT cao vượt trội khi chuyển sang LLM, nhưng vẫn có những ý định có tỷ lệ chuyển tiếp nhân sự cao. Bạn cần phân tích bảng số liệu tổng hợp theo ý định để tư vấn Ban Giám đốc nên ưu tiên tự động hóa hoàn toàn nhóm nào và giữ cơ chế kết hợp con người (Human-in-the-loop) cho nhóm nào.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thống kê hiệu suất thử nghiệm theo 8 nhóm ý định người nhận trích hợp từ `Datasets/swiftpost_merchant_support_logs.csv` (quy mô 20 phiên/nhóm):

<div class="overflow-x-auto">

| Nhom_ID | User_Intent | So_Phien | Rule_Success_Pct | LLM_Success_Pct | Escalation_Rate_Pct | Avg_Response_Sec | CSAT_LLM_Avg |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| INT_01 | Tra cuu trang thai don hang | 20 | 90 | 100 | 5 | 2.6 | 4.9 |
| INT_02 | Hoi thong tin lien he buu ta | 20 | 75 | 95 | 10 | 2.8 | 4.7 |
| INT_03 | Hen giao khung gio trong ngay | 20 | 25 | 95 | 15 | 3.2 | 4.8 |
| INT_04 | Giai thich quy dinh dong kiem | 20 | 35 | 100 | 5 | 2.9 | 4.8 |
| INT_05 | Yeu cau giao lai lan 2 | 20 | 30 | 90 | 20 | 3.6 | 4.6 |
| INT_06 | Bao cao hu hong kien hang | 20 | 15 | 85 | 95 | 3.9 | 4.4 |
| INT_07 | Phan anh thai do phuc vu buu ta | 20 | 10 | 80 | 100 | 4.1 | 4.2 |
| INT_08 | Khieu nai that lac hang hoa | 20 | 5 | 85 | 100 | 4.3 | 4.3 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Tính toán mức chênh lệch hiệu quả (`LLM_Success_Pct - Rule_Success_Pct`) cho từng nhóm ý định, xác định 3 nhóm ý định hưởng lợi lớn nhất từ việc chuyển đổi sang LLM mà không cần bàn giao nhiều cho nhân sự (`Escalation_Rate_Pct <= 20%`).
2. Phân tích mối quan hệ giữa `Escalation_Rate_Pct`, `Avg_Response_Sec` và `CSAT_LLM_Avg` ở 3 nhóm cuối (`INT_06`, `INT_07`, `INT_08`), giải thích vì sao dù `LLM_Success_Pct` đạt 80% - 85% nhưng tỷ lệ chuyển nhân viên vẫn ở mức 95% - 100%.
3. Đề xuất ma trận phân tầng vận hành 3 cấp độ (Tự động hóa khép kín bằng AI; AI thu thập thông tin sơ bộ rồi chuyển phiếu; Cảnh báo khẩn cấp sang tổng đài viên) áp dụng cho 8 nhóm ý định trên.
4. Phân tích giá trị kinh tế và trải nghiệm khách hàng của mô hình phối hợp `LLM Chatbot thu thập đủ mã đơn - bằng chứng rồi mới chuyển phiếu cho tổng đài viên` ở nhóm khiếu nại đền bù so với việc chuyển thẳng cuộc gọi thô ngay từ giây đầu tiên.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bảng/danh sách độ chênh lệch hiệu suất và Top 3 ý định tối ưu tự động hóa.
  - (2) Phân tích bản chất vai trò của LLM trong các ca tỷ lệ chuyển tiếp 95% - 100%.
  - (3) Đề xuất phân tầng vận hành 3 cấp độ cho 8 nhóm ý định.
  - (4) Phân tích hiệu quả rút ngắn thời gian xử lý trung bình của nhân sự khi có bước tiền sàng lọc thông tin bằng `LLM Chatbot`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Tính toán mức chênh lệch hiệu quả (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Phân tích mối quan hệ giữa `Escalation_Rate_Pct`, `Avg_Response_Sec` và `CSAT_LLM_Avg` ở 3 nhóm cuối (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Đề xuất ma trận phân tầng vận hành 3 cấp độ (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Phân tích giá trị kinh tế và trải nghiệm khách hàng của mô hình (20% - 2.0 điểm):**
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

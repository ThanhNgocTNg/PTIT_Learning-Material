# Bài tập về nhà: Chẩn đoán lỗi câu lệnh mơ hồ và viết lại Prompt tư vấn đổi size áo thun theo cấu trúc RCTCO tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 1 & Lesson 2: Lỗi giao tiếp AI và cấu trúc RCTCO
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
UrbanMate vận hành mô hình thời trang nam trực tiếp đến người tiêu dùng (D2C) giai đoạn 2024 - 2026 với cam kết nổi bật đổi trả miễn phí trong 60 ngày vì bất kỳ lý do gì. Tại bộ phận CSKH Facebook Inbox, nhân viên thường dùng Google Gemini để soạn nhanh tin nhắn hướng dẫn khách đổi size, nhưng câu lệnh quá ngắn khiến AI trả lời dài dòng như email hoặc nêu sai thời hạn đổi trả thành 7 ngày.

## 3. Tình huống
Bạn là Nhân viên Chăm sóc Khách hàng kênh Mạng xã hội tại UrbanMate. Trưởng ca chuyển cho bạn 6 câu lệnh thô mà nhân viên ca sáng vừa gõ vào AI để bạn chỉ ra lỗi giao tiếp và viết lại câu lệnh chuẩn 5 thành phần Role - Context - Task - Constraints - Output Format (RCTCO) cho tình huống khách xin đổi size áo thun Excool.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 6 câu lệnh thô và hiện tượng phản hồi lỗi ghi nhận tại CSKH UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Yeu_Cau | Kenh_Tiep_Nhan | Tinh_Huong_Khach_Hang | Cau_Lenh_Tho_Nhan_Vien_Go | Loi_Ket_Qua_AI_Sinh_Ra | Diem_Cau_Lenh_Tho_10 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| UBM_R01 | Facebook Inbox | Khách mặc áo thun Excool size L bị chật vai, mua cách đây 12 ngày | Trả lời khách đổi size áo | AI tự suy diễn thiếu căn cứ quy định chỉ nhận đổi trong vòng 7 ngày và khách tự trả phí ship | 3.5 |
| UBM_R02 | Zalo OA | Khách cao 1m72 nặng 68kg hỏi nên chọn size M hay L dòng Polo Cafe | Tư vấn size áo polo | AI đưa bảng size chuẩn Âu Mỹ khiến khách chọn rộng quá 2 cỡ | 4.0 |
| UBM_R03 | Shopee Chat | Khách hỏi đơn đặt 3 đôi tất khử mùi hôm qua bao giờ giao tới Quận 7 | Viết tin nhắn báo giao hàng | AI viết thư trang trọng dài 350 từ không hợp khung chat Shopee | 4.2 |
| UBM_R04 | Email CSKH | Khách báo quần short thể thao bị tuột chỉ gấu quần sau lần giặt đầu | Xin lỗi khách quần lỗi | Thiếu bước hướng dẫn gửi ảnh sản phẩm và đề xuất gửi bù sản phẩm mới | 3.8 |
| UBM_R05 | TikTok Shop | Khách hỏi chất liệu đồ lót nam Modal có bị xù lông khi giặt máy không | Giải thích vải Modal | AI giải thích quy trình hóa học sản xuất sợi gỗ dài dòng, khó hiểu | 4.5 |
| UBM_R06 | Facebook Inbox | Khách đã mua 75 ngày muốn đổi áo khoác gió chưa cắt tem mác | Từ chối đổi hàng quá hạn | Ngôn ngữ cứng nhắc, làm mất thiện cảm dù đơn đã quá mốc 60 ngày | 3.6 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chẩn đoán lỗi giao tiếp cốt lõi của từng câu lệnh thô từ `UBM_R01` đến `UBM_R06` theo các nhóm lỗi điển hình (thiếu vai trò, thiếu bối cảnh chính sách UrbanMate, nhiệm vụ mơ hồ, thiếu giới hạn độ dài/ràng buộc, không quy định định dạng đầu ra).
2. Chọn tình huống `UBM_R01` (khách mua áo thun Excool 12 ngày, còn nguyên tem mác, muốn đổi từ size L lên XL qua Facebook Inbox) và thiết kế 01 câu lệnh hoàn chỉnh tách bạch rõ 5 thành phần: Role, Context, Task, Constraints và Output Format.
3. Chạy thử cả câu lệnh thô 5 từ (`Trả lời khách đổi size áo`) lẫn câu lệnh RCTCO vừa viết trên Google Gemini, sau đó đặt 2 kết quả cạnh nhau để chứng minh sự cải thiện về độ chính xác chính sách 60 ngày miễn phí vận chuyển hai chiều của UrbanMate.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bảng chẩn đoán lỗi giao tiếp AI cụ thể cho cả 6 mã yêu cầu `UBM_R01..UBM_R06`.
  - (2) Bản thiết kế câu lệnh chuẩn 5 thành phần RCTCO cho tình huống đổi size `UBM_R01`.
  - (3) Minh chứng kết quả chạy trên Google Gemini của hai phiên bản câu lệnh kèm nhận xét đối chiếu.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chẩn đoán lỗi giao tiếp cốt lõi của từng câu lệnh thô từ `UBM_R01` (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chọn tình huống `UBM_R01` (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy thử cả câu lệnh thô 5 từ (25% - 2.5 điểm):**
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

# Bài tập về nhà: Chuyển đổi yêu cầu thông báo trễ đơn giao hàng trên Zalo OA thành Prompt chuẩn tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 3: Tư duy chuyển đổi yêu cầu nghiệp vụ thành Prompt
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Trong các đợt cao điểm mua sắm cuối năm giai đoạn 2024 - 2026, lượng đơn hàng đặt qua website urbanmate.me tăng đột biến khiến một số tuyến giao hàng liên tỉnh phát sinh chậm trễ từ 24 đến 36 giờ so với dự kiến. UrbanMate duy trì chính sách chủ động nhắn tin xin lỗi khách trước khi khách phàn nàn qua kênh Zalo Official Account (Zalo OA) kèm mã giảm giá đền bù thiện chí.

## 3. Tình huống
Bạn là Nhân viên Điều phối Giao vận & CSKH Chủ động tại UrbanMate. Quản lý vận hành vừa gửi một tin nhắn giao việc vội vã qua nhóm chat nội bộ: 'Em nhờ AI soạn gấp cái tin Zalo báo mấy đơn đi Đà Nẵng bị trễ 1 ngày do mưa lớn ở miền Trung nhé, tặng voucher 30k cho đơn sau, viết ngắn thôi kẻo khách ngại đọc'. Bạn cần chuyển hóa lời dặn miệng này thành Prompt có cấu trúc chuẩn mực.

## 4. Dữ liệu / Thông tin đầu vào
Bảng bóc tách thông tin nghiệp vụ từ yêu cầu thực tế của Quản lý vận hành UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Thong_So | Nhom_Thong_Tin | Du_Lieu_Nghiep_Vu_Can_Chuyen_Hoa | Ghi_Chu_Rang_Buoc |
| :--- | :--- | :--- | :--- |
| ZL_01 | Kênh gửi tin | Tin nhắn chăm sóc chủ động trên Zalo Official Account (Zalo OA) của UrbanMate | Hiển thị trên màn hình điện thoại nhỏ |
| ZL_02 | Nhóm đơn ảnh hưởng | Các đơn hàng xuất kho TP.HCM đi khu vực Đà Nẵng trong hai ngày 15 - 16/11 | Không nêu tên riêng từng khách trong mẫu khung |
| ZL_03 | Nguyên nhân chậm trễ | Ảnh hưởng mưa lớn làm gián đoạn trung chuyển đường bộ khu vực miền Trung | Trình bày trung thực, nhận trách nhiệm, không đổ lỗi |
| ZL_04 | Thời gian giao mới | Dự kiến giao chậm hơn lịch hẹn ban đầu từ 24 đến 36 giờ | Nêu khung giờ cụ thể để khách chủ động |
| ZL_05 | Chính sách bù đắp | Gửi tặng mã ưu đãi trị giá 30.000 VND áp dụng cho đơn hàng tiếp theo trong 30 ngày | Dùng biến giữ chỗ `[MA_UU_DAI_30K]` |
| ZL_06 | Kênh liên hệ hỗ trợ | Tổng đài miễn phí 1900 272737 (08:30 - 22:00) nếu khách cần đổi địa chỉ nhận | Ghi chính xác số hotline chính thức |
| ZL_07 | Giới hạn hình thức | Tối đa 90 - 110 từ, chia đoạn thoáng mắt, dùng biến `[TEN_KHACH]` và `[MA_DON]` | Không dùng chữ viết hoa toàn bộ gây phản cảm |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thực hiện quy trình chuyển đổi yêu cầu nghiệp vụ 3 bước: (1) Xác định mục tiêu giao tiếp và cảm xúc người nhận mong muốn, (2) Lọc các dữ kiện bắt buộc phải đưa vào đầu vào từ bảng `ZL_01..ZL_07`, và (3) Xác định các biến giữ chỗ động cần thiết.
2. Xây dựng câu lệnh Prompt hoàn chỉnh từ yêu cầu miệng của quản lý, đảm bảo tích hợp đầy đủ vai trò thương hiệu UrbanMate, lý do trễ 24 - 36 giờ, mã ưu đãi `[MA_UU_DAI_30K]`, số tổng đài `1900 272737` và giới hạn 90 - 110 từ.
3. Chạy câu lệnh trên Google Gemini và đánh giá bản tin nhắn Zalo OA thu được: kiểm tra xem tin nhắn có giữ được thái độ chân thành, rõ thông tin mới và giữ nguyên đúng 3 biến `[TEN_KHACH]`, `[MA_DON]`, `[MA_UU_DAI_30K]` để hệ thống CRM trộn thư tự động hay không.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bản phân tích 3 bước chuyển đổi từ lời giao việc tự nhiên của quản lý sang đặc tả đầu vào cho AI.
  - (2) Câu lệnh Prompt hoàn chỉnh đã chuẩn hóa cho tác vụ soạn tin nhắn Zalo OA tại UrbanMate.
  - (3) Kết quả tin nhắn mẫu sinh ra từ Google Gemini kèm kiểm tra độ dài và tính toàn vẹn của các biến giữ chỗ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thực hiện quy trình chuyển đổi yêu cầu nghiệp vụ 3 bước (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xây dựng câu lệnh Prompt hoàn chỉnh từ yêu cầu miệng của quản lý (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy câu lệnh trên Google Gemini và đánh giá bản tin nhắn Zalo OA thu được (25% - 2.5 điểm):**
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

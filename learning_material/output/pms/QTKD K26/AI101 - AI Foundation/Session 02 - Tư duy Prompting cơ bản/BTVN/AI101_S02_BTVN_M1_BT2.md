# Bài tập về nhà: Xác định 5 thành phần RCTCO để thiết kế Prompt viết bài giới thiệu dòng áo Polo Cafe tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 2: Cấu trúc của một Prompt hiệu quả (RCTCO)
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Dòng sản phẩm Áo Polo vải sợi Cà phê (Polo Cafe) là một trong những sản phẩm chủ lực gắn với định hướng thời trang bền vững của UrbanMate giai đoạn 2024 - 2026, nổi bật với đặc tính kiểm soát mùi cơ thể, nhanh khô và chống tia UV. Đội ngũ Content Marketing cần tạo nhanh các bản nháp bài đăng mạng xã hội hướng đến nam giới văn phòng trẻ mà không làm sai lệch thông số chất liệu.

## 3. Tình huống
Bạn là `CSKH Intern` phụ trách mảng Content Marketing tại UrbanMate. Quản lý thương hiệu cung cấp cho bạn bảng thông tin gốc của sản phẩm Áo Polo Cafe và yêu cầu bạn lắp ghép đầy đủ 5 mảnh ghép RCTCO để điều khiển Google Gemini tạo ra một bài đăng Facebook thu hút, đúng tinh thần thực tế và tinh gọn của UrbanMate.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông tin sản phẩm và yêu cầu truyền thông dòng Áo Polo Cafe tại UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Thong_Tin | Hang_Muc_Du_Lieu | Noi_Dung_Chi_Tiet_Chuan_UrbanMate | Thanh_Phan_RCTCO_Tuong_Ung |
| :--- | :--- | :--- | :--- |
| PC_01 | Chân dung người viết | Chuyên viên nội dung thương hiệu thời trang nam UrbanMate, phong cách gần gũi, thực tế | Gợi ý cho Role |
| PC_02 | Thành phần chất liệu | 50% sợi S.Café tái chế từ bã cà phê kết hợp 50% sợi PET tái chế | Gợi ý cho Context |
| PC_03 | Tính năng cốt lõi | Kiểm soát mùi mồ hôi tự nhiên, khô nhanh gấp 1,8 lần vải cotton thường, chống nắng UPF 50+ | Gợi ý cho Context |
| PC_04 | Khách hàng mục tiêu | Nam nhân viên văn phòng 24 - 34 tuổi tại Hà Nội và TP.HCM hay di chuyển ngoài trời giờ trưa | Gợi ý cho Context |
| PC_05 | Yêu cầu thực hiện | Viết 01 bài giới thiệu ứng dụng thực tế của áo trong ngày đi làm bận rộn | Gợi ý cho Task |
| PC_06 | Giới hạn bắt buộc | Độ dài 130 - 160 từ; cấm dùng từ phóng đại vô căn cứ; không tự suy diễn thiếu căn cứ mức giá khuyến mãi | Gợi ý cho Constraints |
| PC_07 | Cấu trúc trình bày | Gồm 1 dòng tiêu đề thu hút, 1 đoạn dẫn ngắn, 3 gạch đầu dòng lợi ích và 1 lời kêu gọi hành động cuối bài | Gợi ý cho Output Format |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Từ bảng 7 dòng thông tin đầu vào, phân tích vai trò riêng biệt của từng thành phần trong mô hình 5 mảnh ghép `Role - Context - Task - Constraints - Output Format` và giải thích chuyện gì sẽ xảy ra nếu bỏ trống thành phần `Constraints`.
2. Viết hoàn chỉnh 01 câu lệnh Prompt theo đúng cấu trúc RCTCO rõ ràng từng mục, tích hợp đầy đủ thông số chất liệu 50% S.Café + 50% PET tái chế và chỉ số UPF 50+ từ bảng dữ liệu.
3. Nhập câu lệnh vừa thiết kế vào Google Gemini, thu thập bài viết đầu ra và thực hiện kiểm đếm thực tế xem kết quả của Gemini có tuân thủ đúng giới hạn số từ (130 - 160 từ) và bố cục 4 phần trong `Output Format` hay không.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Giải thích chức năng của 5 thành phần RCTCO gắn với dữ liệu sản phẩm Áo Polo Cafe và tác động khi thiếu `Constraints`.
  - (2) Toàn văn câu lệnh Prompt RCTCO hoàn chỉnh sẵn sàng sao chép sử dụng.
  - (3) Bài đăng thu được từ Google Gemini kèm phần đối soát độ dài từ và kiểm tra độ khớp thông số chất liệu.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Từ bảng 7 dòng thông tin đầu vào (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Viết hoàn chỉnh 01 câu lệnh Prompt theo đúng cấu trúc RCTCO rõ ràng từng mục (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Nhập câu lệnh vừa thiết kế vào Google Gemini (25% - 2.5 điểm):**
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

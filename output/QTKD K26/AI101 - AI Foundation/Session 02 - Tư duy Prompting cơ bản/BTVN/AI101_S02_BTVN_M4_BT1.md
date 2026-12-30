# Bài tập về nhà: Sáng tạo bộ câu lệnh RCTCO đa biến thể cho chiến dịch ra mắt bộ sưu tập thu đông trên kênh D2C tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Thiết kế bộ câu lệnh RCTCO đa biến thể kênh D2C
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Khi ra mắt Bộ sưu tập Thu Đông Giữ Nhiệt nhẹ (Thermal & Áo khoác trượt nước) trên hệ sinh thái D2C giai đoạn 2024 - 2026, đội ngũ Marketing UrbanMate phải triển khai cùng một thông điệp sản phẩm gốc sang 3 điểm chạm hoàn toàn khác nhau: Banner đầu trang website `urbanmate.me`, Email gửi tệp khách hàng cũ và Kịch bản mở đầu video ngắn 30 giây.

## 3. Tình huống
Bạn là Chuyên viên Sáng tạo Nội dung Đa kênh (Omnichannel Copywriter) tại UrbanMate. Thay vì viết chung một câu lệnh khiến cả 3 kênh có giọng điệu giống hệt nhau, Trưởng phòng Marketing yêu cầu bạn giữ cố định phần dữ liệu sản phẩm chuẩn nhưng sáng tạo 3 biến thể cấu trúc RCTCO thích ứng sắc nét với hành vi người xem từng kênh.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số chiến dịch và đặc thù 3 điểm chạm D2C của Bộ sưu tập Thu Đông UrbanMate (tham chiếu phương pháp thiết kế RCTCO trong `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Kenh | Diem_Cham_D2C | Hanh_Vi_Nguoi_Xem | San_Pham_Tam_Diem | Uu_Dai_Chien_Dich_Chuan | Gioi_Han_Ky_Thuat_Kenh |
| :--- | :--- | :--- | :--- | :--- | :--- |
| D2C_WEB | Hero Banner & Sub-headline trên trang chủ urbanmate.me | Quyết định lướt tiếp hay bấm xem chỉ trong 3 giây đầu | Áo giữ nhiệt nam Heattech nội địa & Áo khoác gió 2 lớp trượt nước | Mua combo tiết kiệm 15% + Miễn phí vận chuyển đơn từ 200.000 VND | Tiêu đề chính tối đa 8 từ, dòng phụ tối đa 18 từ, nút bấm CTA 3 - 4 từ |
| D2C_CRM | Email Newsletter gửi khách hàng đã mua đồ hè | Đọc trên điện thoại buổi sáng, quan tâm tính ứng dụng phối đồ đi làm | Combo mặc lót trong sơ mi và khoác ngoài chống gió sương sớm | Tặng kèm 1 đôi tất cổ cao ấm áp cho đơn đặt sớm trong 72 giờ đầu | Tiêu đề email < 50 ký tự, nội dung thân thư 140 - 170 từ |
| D2C_VID | Kịch bản Hook & Thoại video ngắn 30 giây (Reels/TikTok) | Cần hình ảnh trực quan test độ trượt nước và độ mỏng gọn ngay 3 giây đầu | Áo khoác gió 2 lớp chống thấm nhẹ gập gọn trong túi áo | Gắn giỏ hàng chính hãng kèm cam kết đổi trả 60 ngày | Chia cột Giây (0-3s, 3-15s, 15-25s, 25-30s) gồm Cảnh quay & Lời thoại đọc < 75 từ |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích cách điều chỉnh 3 thành phần `Role`, `Constraints` và `Output Format` trong khung RCTCO khi chuyển từ kênh hiển thị tức thời (`D2C_WEB`) sang kênh đọc chiều sâu vừa phải (`D2C_CRM`) và kênh nghe nhìn chuyển động (`D2C_VID`), trong khi vẫn giữ đồng nhất thông tin ưu đãi thật ở `Context`.
2. Sáng tạo trọn bộ 03 câu lệnh Prompt RCTCO độc lập tương ứng với 3 điểm chạm `D2C_WEB`, `D2C_CRM` và `D2C_VID` dựa trên bảng thông số chiến dịch.
3. Thực thi cả 3 câu lệnh trên Google Gemini để thu thập bộ sản phẩm nội dung đa kênh và thực hiện đo đếm nghiêm ngặt các giới hạn kỹ thuật (số từ tiêu đề Banner, số ký tự tiêu đề Email, số từ lời thoại đọc trong 30 giây).
4. Đánh giá mức độ nhất quán bản sắc thương hiệu UrbanMate (gọn gàng, nam tính, tập trung công năng thật) xuyên suốt cả 3 sản phẩm đầu ra và chỉnh sửa lại ít nhất 1 chi tiết nếu AI viết hơi sáo rỗng.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích nguyên tắc biến thiên `Role`, `Constraints` và `Output Format` trên 3 điểm chạm D2C.
  - (2) Bộ 03 câu lệnh Prompt RCTCO hoàn chỉnh cho Website Banner, Email CRM và Video 30 giây.
  - (3) Kết quả thực tế thu được từ Google Gemini cho cả 3 kênh kèm bảng kiểm đếm giới hạn số từ/ký tự.
  - (4) Nhận xét tính nhất quán thương hiệu và minh chứng chỉnh sửa tinh gọn câu chữ của con người.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích cách điều chỉnh 3 thành phần `Role` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Sáng tạo trọn bộ 03 câu lệnh Prompt RCTCO độc lập tương ứng với (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực thi cả 3 câu lệnh trên Google Gemini để thu thập bộ sản (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá mức độ nhất quán bản sắc thương hiệu UrbanMate (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 600 - 800 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.

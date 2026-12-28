# Bài tập về nhà: Đề xuất bộ câu lệnh RCTCO hỗ trợ xây dựng tiêu chí sàng lọc và soạn thư mời phỏng vấn khối vận hành tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M4_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Ứng dụng RCTCO trong tuyển dụng và văn hóa doanh nghiệp
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Với tốc độ tăng trưởng đơn hàng thương mại điện tử giai đoạn 2024 - 2026, bộ phận Nhân sự (People Team) của UrbanMate thường xuyên tuyển dụng các vị trí Chuyên viên CSKH Đa kênh và Giám sát Ca Kho Hoàn tất Đơn hàng. UrbanMate đề cao văn hóa thẳng thắn, tốc độ và tận tâm phục vụ khách hàng, nên các thông báo tuyển dụng và thư mời phỏng vấn đều cần phản ánh đúng tinh thần trẻ trung nhưng chuyên nghiệp đó.

## 3. Tình huống
Bạn là Chuyên viên Thu hút Nhân tài (Talent Acquisition Specialist) tại UrbanMate. Để chuẩn hóa khâu chuẩn bị tuyển dụng mà vẫn tuân thủ tuyệt đối nguyên tắc không tải CV ứng viên thật lên AI công cộng, Trưởng phòng Nhân sự giao bạn xây dựng bộ đôi câu lệnh RCTCO giúp chuyển hóa yêu cầu tuyển dụng thô của trưởng bộ phận thành Bảng tiêu chí đánh giá ứng viên và Mẫu thư mời phỏng vấn chuẩn văn hóa UrbanMate.

## 4. Dữ liệu / Thông tin đầu vào
Bảng yêu cầu tuyển dụng thực tế từ 2 bộ phận vận hành tại UrbanMate (tham chiếu phương pháp chuẩn hóa yêu cầu trong `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Hang_Muc | Thong_Tin_Tuyen_Dung | Chi_Tiet_Yeu_Cau_Tu_Truong_Bo_Phan | Nguyen_Tac_Tuan_Thu_Va_Van_Hoa |
| :--- | :--- | :--- | :--- |
| TA_01 | Vị trí tuyển dụng | Chuyên viên Chăm sóc Khách hàng Đa kênh (Full-time tại văn phòng Quận 7, TP.HCM) | Ghi rõ địa điểm và hình thức làm việc |
| TA_02 | Yêu cầu năng lực cốt lõi | Gõ phím nhanh, diễn đạt tiếng Việt gãy gọn, bình tĩnh khi khách hàng bức xúc, biết dùng cơ bản Google Sheets | Đánh giá qua bài test tình huống thực tế, không phân biệt trường đại học |
| TA_03 | Ca làm việc đặc thù | Xoay ca linh hoạt (Ca sáng 08:00 - 17:00; Ca chiều tối 13:30 - 22:00), nghỉ 1 ngày/tuần | Bắt buộc thông báo minh bạch ngay trong thư mời phỏng vấn |
| TA_04 | Chế độ đãi ngộ công bố | Thu nhập 9.000.000 - 12.000.000 VND/tháng theo năng lực + phụ cấp ăn trưa + ưu đãi mua sản phẩm nội bộ | Không hứa hẹn mức thưởng vượt khung chưa phê duyệt |
| TA_05 | Cấu trúc buổi phỏng vấn | Vòng 1 trực tiếp 45 phút: 15 phút làm bài xử lý 3 tin nhắn khách đổi size + 30 phút trao đổi cùng Trưởng nhóm CSKH | Giúp ứng viên chuẩn bị tâm thế thoải mái, minh bạch |
| TA_06 | Biến thông tin ứng viên | Sử dụng `[TEN_UNG_VIEN]`, `[NGAY_GIO_PHONG_VAN]`, `[NGUOI_LIEN_HE_HR]` | Tuyệt đối không nhập tên, SĐT hay CV thật của ứng viên lên Gemini |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích cách chuyển hóa các yêu cầu định tính của trưởng bộ phận (`bình tĩnh khi khách bức xúc`, `diễn đạt gãy gọn`) thành đầu vào rõ ràng trong câu lệnh để AI tạo ra tiêu chí quan sát đo lường được thay vì những lời nhận xét cảm tính.
2. Thiết kế Câu lệnh RCTCO số 1 yêu cầu Google Gemini tạo Bảng tiêu chí chấm bài test 15 phút và câu hỏi phỏng vấn hành vi cho vị trí Chuyên viên CSKH Đa kênh dựa trên `TA_01..TA_05`, có ràng buộc loại bỏ mọi tiêu chí thiên kiến ngoại hình/vùng miền/trường lớp.
3. Thiết kế Câu lệnh RCTCO số 2 yêu cầu Google Gemini soạn Mẫu Email mời phỏng vấn Vòng 1 mang đậm văn hóa minh bạch, thân thiện của UrbanMate, tích hợp đầy đủ thông tin ca làm việc `TA_03`, cấu trúc buổi phỏng vấn `TA_05` và các biến giữ chỗ `TA_06`.
4. Thực thi cả 2 câu lệnh trên Google Gemini, thu thập kết quả đầu ra và kiểm tra chéo tính minh bạch thông tin cũng như an toàn bảo mật dữ liệu ứng viên.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích phương pháp lượng hóa yêu cầu năng lực mềm khi thiết kế đầu vào cho AI.
  - (2) Toàn văn 02 câu lệnh Prompt RCTCO (xây dựng tiêu chí phỏng vấn và soạn thư mời phỏng vấn).
  - (3) Kết quả thực tế từ Google Gemini cho cả 2 câu lệnh.
  - (4) Bản rà soát tính công bằng tuyển dụng, tính minh bạch thông tin xoay ca và bảo mật PII ứng viên.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích cách chuyển hóa các yêu cầu định tính của trưởng bộ phận (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế Câu lệnh RCTCO số 1 yêu cầu Google Gemini tạo Bảng tiêu (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế Câu lệnh RCTCO số 2 yêu cầu Google Gemini soạn Mẫu Email (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực thi cả 2 câu lệnh trên Google Gemini (20% - 2.0 điểm):**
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

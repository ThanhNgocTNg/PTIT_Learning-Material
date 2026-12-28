# Bài tập về nhà: Thiết kế quy trình thực nghiệm đối sánh phiên bản Prompt phân loại phản hồi đa kênh tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M5_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 03: Thiết kế quy trình thực nghiệm đối sánh phiên bản Prompt (Prompt A/B Testing)
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Trung tâm Lắng nghe Khách hàng (Voice of Customer Hub) của AromaBean Café giai đoạn 2024 - 2026 xử lý hàng vạn phản hồi mỗi quý từ 5 kênh trực tuyến và tại quầy. Trước khi đưa bất kỳ câu lệnh phân loại nào vào quy trình báo cáo tuần chính thức của tập đoàn, đội ngũ phân tích bắt buộc phải chạy thử nghiệm đối sánh phiên bản (Prompt Benchmarking) dựa trên một bộ dữ liệu chuẩn đã được chuyên gia gán nhãn tay (Gold Standard Set).

## 3. Tình huống
Bạn là Trưởng nhóm Phân tích Trải nghiệm Khách hàng tại AromaBean Café. Hai chuyên viên trong nhóm đang đề xuất hai cách viết câu lệnh phân loại khác nhau. Bạn cần thiết kế Quy trình Thực nghiệm Đối sánh Phiên bản Prompt chuẩn mực kèm bộ 8 mẫu kiểm thử chuẩn vàng (Gold Standard) để chấm điểm khách quan xem câu lệnh nào xứng đáng được ban hành toàn hệ thống.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 mẫu phản hồi chuẩn vàng (Gold Standard) đã được chuyên gia QA AromaBean Café thống nhất nhãn đúng (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Gold | Kenh | Binh_Luan_Mau_Kiem_Thu | Khia_Canh_Chuan_QA | Cam_Xuc_Chuan_QA | Do_Kho_Ngon_Ngu |
| :--- | :--- | :--- | :--- | :--- | :--- |
| GD_01 | Google Maps | Trà Ô Long Hạt Sen ngon xuất sắc nhưng chờ lấy nước buổi trưa mất 18 phút. | Thoi_Gian_Cho_Mon | Trung_Tinh | Câu ghép khen món - chê chờ lâu |
| GD_02 | ShopeeFood | Tuyệt vời quá cơ, đặt 2 ly đá xay giao tới nơi tan thành 2 ly nước lọc luôn! | Dong_Goi_Giao_Hang | Tieu_Cuc | Câu nói mỉa mai ngược nghĩa |
| GD_03 | GrabFood | Nhân viên chi nhánh Cầu Giấy ghi lời chúc nhỏ trên giấy nhớ dán túi rất ấm áp. | Thai_Do_Nhan_Vien | Tich_Cuc | Rõ ràng, tích cực |
| GD_04 | QR Survey | Mình chỉ ghé đổi tiền lẻ gửi xe nhưng bạn thu ngân vẫn tươi cười hỗ trợ nhiệt tình. | Thai_Do_Nhan_Vien | Tich_Cuc | Không mua món nhưng khen phục vụ |
| GD_05 | Fanpage | Bánh mì que hôm nay vỏ hơi ỉu không giòn như mọi hôm mình vẫn ăn sáng ở quán. | Chat_Luong_Do_Uong | Tieu_Cuc | So sánh giảm sút chất lượng sản phẩm |
| GD_06 | Google Maps | Quán nằm ngay tầng trệt tòa nhà văn phòng, có chỗ ngồi trong nhà và ngoài trời. | Khong_Gian_Ve_Sinh_Wifi | Trung_Tinh | Mô tả thông tin thuần túy |
| GD_07 | GrabFood | Đặt không đường vì bị tiểu đường mà quán vẫn pha sữa đặc ngọt lịm, rất nguy hiểm. | Chat_Luong_Do_Uong | Tieu_Cuc | Sai ghi chú sức khỏe nghiêm trọng |
| GD_08 | QR Survey | Nhạc nhẹ dễ chịu, wifi mạnh, giá cả không đổi so với tháng trước. | Khong_Gian_Ve_Sinh_Wifi | Tich_Cuc | Đánh giá hài lòng đa yếu tố |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế Quy trình 4 bước Thực nghiệm Đối sánh Prompt (Prompt A/B Benchmarking Protocol): (1) Chuẩn bị tập kiểm thử có bẫy ngôn ngữ (mỉa mai, câu ghép, mô tả trung lập), (2) Chạy độc lập các phiên bản trong phiên chat sạch (phiên trò chuyện mới độc lập không lưu lịch sử cũ), (3) Chấm độ khớp từng ô so với nhãn chuẩn QA theo công thức `Ty_Le_Chinh_Xac (%) = (So_Dong_Khop_Hoan_Toan / 8) * 100`, và (4) Phân tích lỗi sai để nâng cấp phiên bản thắng cuộc.
2. Soạn hai phiên bản câu lệnh thực tế để đưa vào cuộc thi: Phiên bản V1 (câu lệnh cơ bản 3 dòng không giải thích cách xử lý câu mỉa mai hay câu ghép) và Phiên bản V2 (câu lệnh RCTCO nâng cao có quy tắc nhận diện giọng điệu mỉa mai như `GD_02` và quy tắc ưu tiên điểm nghẽn vận hành ở câu ghép `GD_01`).
3. Chạy thực tế cả V1 và V2 trên Google Gemini với đúng 8 dòng `GD_01..GD_08`, sau đó tính toán chính xác `Ty_Le_Chinh_Xac (%)` của V1 và V2 đối chiếu với hai cột `Khia_Canh_Chuan_QA` và `Cam_Xuc_Chuan_QA`.
4. Đề xuất ngưỡng nghiệm thu tối thiểu (Acceptance Threshold, ví dụ đạt `>= 87,5%` tức tối thiểu 7/8 câu chuẩn và 0 lỗi ở câu mỉa mai/an toàn sức khỏe `GD_02`, `GD_07`) trước khi cho phép áp dụng câu lệnh vào báo cáo toàn chuỗi.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Đặc tả Quy trình 4 bước Thực nghiệm Đối sánh Phiên bản Prompt chuẩn doanh nghiệp.
  - (2) Toàn văn Phiên bản V1 và Phiên bản V2 đã chạy trên Google Gemini.
  - (3) Bảng đối soát từng dòng `GD_01..GD_08` và phép tính `Ty_Le_Chinh_Xac (%)` của V1 so với V2.
  - (4) Tiêu chuẩn nghiệm thu ban hành Prompt chính thức tại Trung tâm Lắng nghe Khách hàng AromaBean Café.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế Quy trình 4 bước Thực nghiệm Đối sánh Prompt (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn hai phiên bản câu lệnh thực tế để đưa vào cuộc thi (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy thực tế cả V1 và V2 trên Google Gemini với đúng 8 dòng `GD_01..GD_08` (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đề xuất ngưỡng nghiệm thu tối thiểu (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 650 - 800 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.

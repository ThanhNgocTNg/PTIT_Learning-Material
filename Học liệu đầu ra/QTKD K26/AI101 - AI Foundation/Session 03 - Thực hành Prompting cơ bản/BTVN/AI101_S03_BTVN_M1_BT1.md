# Bài tập về nhà: Thiết kế Prompt soạn thảo thông báo điều chỉnh lịch phân ca và vệ sinh quầy pha chế tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Thiết kế Prompt soạn thảo văn bản vận hành
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Chuỗi cửa hàng AromaBean Café giai đoạn 2024 - 2026 vận hành ba ca làm việc liên tục (Ca sáng 07:00 - 11:00, Ca trưa 11:00 - 14:00, Ca chiều tối 14:00 - 22:00) tại các tòa nhà văn phòng và khu phố trung tâm. Cửa hàng trưởng thường phải gửi thông báo nội bộ hàng tuần lên bảng tin nhân viên để nhắc nhở lịch tăng cường giờ cao điểm trưa và tiêu chuẩn vệ sinh máy pha cà phê.

## 3. Tình huống
Bạn là Trợ lý Cửa hàng trưởng tại chi nhánh AromaBean Café Cầu Giấy (Hà Nội). Cửa hàng trưởng đưa cho bạn 6 gạch đầu dòng ghi chú vội sau cuộc họp đầu tuần và yêu cầu bạn thiết kế câu lệnh Prompt để Google Gemini soạn thành một bản thông báo nội bộ mạch lạc, khích lệ tinh thần làm việc nhưng vẫn nghiêm túc về kỷ luật vệ sinh an toàn thực phẩm.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 6 nội dung vận hành cần đưa vào thông báo tuần tại chi nhánh AromaBean Café Cầu Giấy (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Muc | Hang_Muc_Van_Hanh | Thong_Tin_Chi_Tiet_Can_Thong_Bao | Doi_Tuong_Ap_Dung |
| :--- | :--- | :--- | :--- |
| HC_N01 | Thời gian áp dụng | Bắt đầu từ thứ Hai tuần tới (ngày 18/11 đến hết ngày 24/11) | Toàn bộ 18 nhân viên chi nhánh Cầu Giấy |
| HC_N02 | Tăng cường Ca trưa | Bổ sung thêm 01 Barista phụ trách riêng đơn giao hàng App khung 11:30 - 13:30 | Nhóm Pha chế Ca trưa |
| HC_N03 | Chuẩn đóng gói giao hàng | Kiểm tra đủ nắp chống tràn, màng bọc nhiệt và ống hút giấy trước khi giao tài xế | Nhân viên Đóng gói & Thu ngân |
| HC_N04 | Vệ sinh quầy và bàn khách | Lau dọn mặt bàn khách rời đi trong vòng 3 phút; xả rửa vòi đánh sữa sau mỗi mẻ pha | Nhân viên Phục vụ sàn & Barista |
| HC_N05 | Ghi nhận tích cực tuần qua | Điểm đánh giá thái độ nhân viên trên GrabFood chi nhánh đạt 4,9/5 sao | Tuyên dương tập thể chi nhánh |
| HC_N06 | Xác nhận đã đọc | Nhân viên ký tên xác nhận tại sổ giao ca trước 21:00 Chủ nhật | Toàn bộ nhân viên part-time & full-time |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích yêu cầu nghiệp vụ của bản thông báo nội bộ: xác định rõ mục tiêu truyền thông, giọng điệu phù hợp với đội ngũ nhân viên trẻ (phần lớn là sinh viên làm bán thời gian) và những thông tin định lượng không được phép sai lệch.
2. Thiết kế 01 câu lệnh Prompt hoàn chỉnh yêu cầu Google Gemini soạn thảo Bản thông báo vận hành tuần 47 cho chi nhánh AromaBean Café Cầu Giấy từ 6 mục `HC_N01..HC_N06`, có chia mục rõ ràng và độ dài giới hạn 160 - 200 từ.
3. Thực hành chạy câu lệnh trên Google Gemini, sau đó thử điều chỉnh nhẹ phần yêu cầu giọng điệu (từ hành chính khô khan sang tích cực - khích lệ mở đầu bằng thành tích 4,9/5 sao) và so sánh xem phiên bản nào dễ thúc đẩy nhân viên tự giác tuân thủ hơn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích yêu cầu nghiệp vụ và các thông số bắt buộc của bản thông báo nội bộ cửa hàng.
  - (2) Câu lệnh Prompt thiết kế chuẩn cho tác vụ soạn thảo thông báo và phiên bản tinh chỉnh giọng điệu.
  - (3) Minh chứng 2 bản thông báo sinh ra từ Google Gemini kèm nhận xét so sánh tính hiệu quả quản trị.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích yêu cầu nghiệp vụ của bản thông báo nội bộ (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế 01 câu lệnh Prompt hoàn chỉnh yêu cầu Google Gemini soạn thảo (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực hành chạy câu lệnh trên Google Gemini (25% - 2.5 điểm):**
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

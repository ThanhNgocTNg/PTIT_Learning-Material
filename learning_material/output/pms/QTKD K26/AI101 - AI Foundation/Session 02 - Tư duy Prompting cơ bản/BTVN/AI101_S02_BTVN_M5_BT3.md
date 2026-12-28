# Bài tập về nhà: Thiết kế tài liệu hướng dẫn khắc phục 5 nhóm lỗi giao tiếp AI phổ biến dành cho nhân sự mới tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 02: Thiết kế tài liệu khắc phục 5 nhóm lỗi giao tiếp AI phổ biến
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Qua phân tích 120 bản ghi thực tế tại UrbanMate giai đoạn 2024 - 2026, toàn bộ các phản hồi AI kém chất lượng của nhân sự mới đều xoay quanh đúng 5 nhóm lỗi giao tiếp lặp đi lặp lại: câu lệnh quá mơ hồ 3 - 4 từ, thiếu bối cảnh đơn hàng, thiếu ràng buộc chính sách 60 ngày, đặt nhiều yêu cầu mâu thuẫn và không nêu định dạng đầu ra.

## 3. Tình huống
Bạn là Chuyên viên Phát triển Năng lực Số (Digital Capability Lead) tại UrbanMate. Ban Nhân sự và Ban Vận hành phối hợp giao cho bạn biên soạn Tài liệu Hướng dẫn Chẩn đoán & Khắc phục 5 Nhóm Lỗi Prompting (Prompt Troubleshooting Guide) để phát cho mọi nhân sự mới thuộc khối CSKH, Marketing và Vận hành TMĐT.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tổng hợp dữ liệu thực nghiệm của 5 nhóm lỗi giao tiếp AI ghi nhận trong hệ thống UrbanMate (đối chiếu trực tiếp `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Nhom_Loi | Ten_Nhom_Loi_Giao_Tiep | Vi_Du_Cau_Lenh_Loi_Thuc_Te | He_Qua_Tren_Ket_Qua_AI | Thanh_Phan_RCTCO_Can_Bo_Sung |
| :--- | :--- | :--- | :--- | :--- |
| FL_01 | Câu lệnh quá mơ hồ 3 - 4 từ | Tư vấn size áo polo | AI trả lời chung chung theo cỡ quốc tế, không hỏi chiều cao cân nặng khách | Task cụ thể + Context form dáng nam Việt |
| FL_02 | Thiếu bối cảnh đơn hàng | Viết tin nhắn báo đổi áo cho khách | Không phân biệt được đơn 12 ngày (còn hạn) hay đơn 75 ngày (quá hạn) | Context trạng thái đơn, số ngày mua & kênh chat |
| FL_03 | Thiếu ràng buộc chính sách 60 ngày | Trả lời khiếu nại bung chỉ quần short | AI yêu cầu khách chịu phí ship hoặc từ chối đổi sau 7 ngày | Constraints chính sách 60 ngày & thẩm quyền hỗ trợ |
| FL_04 | Đặt nhiều yêu cầu mâu thuẫn | Viết thật ngắn 2 câu nhưng phải giải thích kỹ 6 bước xuất VAT và bảng giá | AI cắt cụt thông tin quan trọng hoặc phớt lờ giới hạn độ dài | Đồng bộ nhất quán giữa Task, Constraints & Output Format |
| FL_05 | Không nêu định dạng đầu ra | Xử lý yêu cầu hoàn tiền đơn Zalo giao chậm | AI xuất bài văn dài 400 từ thay vì tin nhắn chia ý ngắn kèm khung điền | Output Format quy định rõ cấu trúc, số từ và biến giữ chỗ |
| FL_06 | Quên ẩn danh thông tin khách | Dán nguyên tin nhắn có SĐT 0908xxxxxx và địa chỉ nhà khách vào AI | Rủi ro rò rỉ dữ liệu cá nhân khách hàng D2C lên nền tảng ngoài | Quy tắc tiền xử lý ẩn danh PII bắt buộc trước khi Prompt |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế cấu trúc Bảng chẩn đoán nhanh Triệu chứng - Nguyên nhân - Thuốc đặc trị cho cả 5 nhóm lỗi giao tiếp (`FL_01..FL_05`) kèm quy tắc tiền xử lý an toàn thông tin (`FL_06`), giúp nhân sự mới nhìn vào kết quả lỗi của AI là biết ngay cần sửa thành phần nào trong RCTCO.
2. Xây dựng Công thức kiểm tra ngược 5 câu hỏi tự vấn (5-Question Self-Check) tương ứng với R - C - T - C - O để nhân viên đọc nhẩm trong 15 giây trước khi gửi yêu cầu cho Google Gemini.
3. Chọn 1 ca kết hợp từ 2 lỗi trở lên (ví dụ vừa mơ hồ 4 từ `FL_01`, vừa thiếu định dạng đầu ra `FL_05` trên kênh Shopee Chat tư vấn chọn size đồ lót Modal hoặc áo Polo), chạy thực nghiệm cặp Trước sửa - Sau sửa trên Google Gemini để đưa làm minh chứng trực quan trong tài liệu.
4. Đề xuất lộ trình áp dụng tài liệu trong 2 tuần thử việc đầu tiên kèm chỉ số mục tiêu nâng điểm câu lệnh nội bộ từ mức nền ~4,25/10 lên >= 8,5/10.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Cẩm nang chẩn đoán Triệu chứng - Nguyên nhân - Cách khắc phục cho `FL_01..FL_06`.
  - (2) Bộ 5 câu hỏi tự kiểm tra 15 giây theo khung RCTCO.
  - (3) Minh chứng thực nghiệm cặp câu lệnh Trước sửa - Sau sửa trên Google Gemini.
  - (4) Lộ trình huấn luyện 2 tuần đầu thử việc và chỉ tiêu đo lường năng lực Prompting nhân sự mới.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế cấu trúc Bảng chẩn đoán nhanh Triệu chứng - Nguyên nhân - (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xây dựng Công thức kiểm tra ngược 5 câu hỏi tự vấn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chọn 1 ca kết hợp từ 2 lỗi trở lên (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đề xuất lộ trình áp dụng tài liệu trong 2 tuần thử việc đầu (20% - 2.0 điểm):**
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

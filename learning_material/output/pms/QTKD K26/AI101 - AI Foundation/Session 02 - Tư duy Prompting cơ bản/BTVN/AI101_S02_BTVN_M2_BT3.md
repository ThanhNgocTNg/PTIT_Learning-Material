# Bài tập về nhà: Xây dựng Prompt RCTCO tổng hợp thông số kỹ thuật dòng quần short thể thao phục vụ đào tạo đội ngũ tư vấn tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Chuyển đổi thông số R&D sản phẩm thành tài liệu tư vấn
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Bộ phận Nghiên cứu và Phát triển sản phẩm (R&D) tại UrbanMate giai đoạn 2024 - 2026 thường xuất bản đặc tả kỹ thuật may mặc (Tech Pack) chứa nhiều thuật ngữ dệt nhuộm chuyên sâu như định lượng GSM, kiểu dệt Woven 4-Way Stretch hay xử lý hoàn tất Quick-Dry. Tuy nhiên, nhân viên tư vấn trên Shopee Chat và Facebook Inbox lại lúng túng khi chuyển các thuật ngữ đó thành lợi ích dễ hiểu để giải đáp câu hỏi chọn quần chạy bộ hay tập gym của khách hàng.

## 3. Tình huống
Bạn là Chuyên viên Đào tạo Sản phẩm (Product Trainer) tại UrbanMate. Trước ngày mở bán mẫu Quần Short Chạy Bộ Mới 5 Inch, bộ phận R&D gửi cho bạn bảng thông số kỹ thuật gốc gồm 7 hạng mục. Bạn cần thiết kế câu lệnh RCTCO để Google Gemini chuyển ngữ kỹ thuật dệt may thành Cẩm nang Lợi ích & Tư vấn Nhanh (Sales Battlecard) cho đội ngũ tư vấn viên.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 thông số kỹ thuật gốc từ bộ phận R&D UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Spec | Thuoc_Tinh_Ky_Thuat | Thong_So_Tech_Pack_R_and_D | Cau_Hoi_Thuc_Te_Khach_Hay_Hoi_Tu_Van_Vien |
| :--- | :--- | :--- | :--- |
| SP_01 | Thành phần sợi vải chính | 86% Recycled Polyester + 14% Spandex co giãn 4 chiều | Quần này tập squat hoặc sải bước dài khi chạy có bị căng cứng đùi không? |
| SP_02 | Định lượng vải (Fabric Weight) | Siêu nhẹ 95 GSM, dệt lỗ thoáng khí vi điểm ở hai bên hông | Chạy bộ 10km trời nóng mồ hôi nhiều quần có bị bết dính nặng trĩu không? |
| SP_03 | Chiều dài dọc quần (Inseam) | Thiết kế chuẩn 5 inch (cao trên đầu gối khoảng 7 - 9 cm với chiều cao 1m70) | Mặc quần 5 inch đi chạy ngoài công viên có bị ngắn quá không? |
| SP_04 | Lớp quần lót trong (Inner Liner) | Tích hợp sẵn lớp lót lưới Brief mềm hạn chế ma sát vùng đùi trong | Mặc quần này đi chạy có cần mặc thêm quần lót bên trong nữa không? |
| SP_05 | Hệ thống túi chứa đồ | 01 túi khóa kéo YKK ẩn phía sau lưng đựng vừa điện thoại 6.7 inch không nảy + 02 túi hông | Đút điện thoại chạy nhanh có bị rơi hoặc lắc đập vào người không? |
| SP_06 | Chi tiết an toàn ánh sáng yếu | Dải logo phản quang in nhiệt ở gấu quần trước và sau | Chạy bộ lúc 5 giờ sáng hoặc tối muộn ngoài đường có dễ nhận diện không? |
| SP_07 | Khuyến nghị giặt bảo quản | Giặt nước lạnh dưới 30 độ C, không dùng nước xả vải làm bít sợi thoát ẩm, phơi bóng râm | Giặt chung với nước xả vải thơm đậm đặc hàng ngày có sao không? |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích khoảng cách ngôn ngữ giữa bảng Tech Pack của R&D (tập trung vào thông số sản xuất: 95 GSM, 14% Spandex, khóa YKK, không dùng nước xả) với mối quan tâm thực sự của người mua khi vận động thể thao.
2. Thiết kế câu lệnh Prompt 5 thành phần RCTCO yêu cầu Google Gemini đóng vai Chuyên gia Đào tạo Sản phẩm Thời trang Thể thao UrbanMate để chuyển hóa toàn bộ 7 dòng `SP_01..SP_07` thành Cẩm nang tư vấn theo công thức Tính năng kỹ thuật -> Lợi ích cảm nhận thực tế -> Câu trả lời mẫu 2 câu cho tư vấn viên.
3. Thực thi câu lệnh trên Google Gemini, rà soát độ chính xác của các thông số kỹ thuật (`5 inch`, `95 GSM`, `6.7 inch` và lý do không dùng nước xả vải), sau đó dùng nút `Edit` cập nhật `Output Format` để yêu cầu xuất kèm 3 câu hỏi kiểm tra nhanh đầu ca cho nhân viên trực chat.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích khoảng cách giữa ngôn ngữ kỹ thuật R&D và ngôn ngữ lợi ích khách hàng thể thao.
  - (2) Câu lệnh Prompt RCTCO hoàn chỉnh cho tác vụ biên soạn Sales Battlecard sản phẩm Quần Short 5 Inch.
  - (3) Cẩm nang tư vấn sản phẩm kèm 3 câu hỏi kiểm tra nhanh đầu ca thu được từ Google Gemini sau khi tinh chỉnh và đối soát thông số kỹ thuật.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích khoảng cách ngôn ngữ giữa bảng Tech Pack của R&D (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế câu lệnh Prompt 5 thành phần RCTCO yêu cầu Google Gemini đóng (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực thi câu lệnh trên Google Gemini (25% - 2.5 điểm):**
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

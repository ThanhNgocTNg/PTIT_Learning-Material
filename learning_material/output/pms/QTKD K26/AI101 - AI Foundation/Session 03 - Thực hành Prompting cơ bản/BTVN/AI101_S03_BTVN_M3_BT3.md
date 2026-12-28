# Bài tập về nhà: Phân tích và cải tiến Prompt soạn kịch bản giới thiệu combo Trà Ô Long Hạt Sen và bánh mì que khung giờ sáng tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Thiết kế và cải tiến Prompt soạn kịch bản bán hàng tại quầy
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Để gia tăng giá trị hóa đơn trung bình (Average Order Value - AOV) vào Ca sáng (07:00 - 10:30) giai đoạn 2024 - 2026, AromaBean Café triển khai chương trình gợi ý mua kèm (Upselling/Cross-selling) Bánh Mì Que Pate nóng giòn khi khách hàng gọi đồ uống lẻ tại quầy thu ngân.

## 3. Tình huống
Bạn là Chuyên viên Huấn luyện Dịch vụ Quầy (Counter Service Trainer) tại AromaBean Café. Khi bạn thử nhờ AI viết lời thoại gợi ý bán kèm bằng một câu lệnh đơn giản, AI lại tạo ra đoạn chào mời dài 4 - 5 câu quá hoa mỹ khiến hàng chờ thu ngân buổi sáng bị ứ đọng. Bạn cần phân tích nhược điểm của câu lệnh đầu tiên và cải tiến thành Prompt phiên bản 2 sát thực tế quầy thu ngân 10 giây.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số chương trình combo sáng và bối cảnh vận hành quầy thu ngân tại AromaBean Café (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Thong_So | Yeu_To_Thuc_Te | Chi_Tiet_Nghiep_Vu_Tai_Quay_Highlands_Coffee |
| :--- | :--- | :--- |
| UP_01 | Sản phẩm khách vừa gọi | 01 ly Trà Ô Long Hạt Sen hoặc Cà Phê Cà Phê Cà Phê Cà Phê Phin Sữa Đá Aroma Aroma Aroma Aroma cỡ vừa (Size M) |
| UP_02 | Sản phẩm gợi ý mua kèm | 01 Bánh Mì Que Pate hoặc Bánh Mì Que Gà Phô Mai nướng nóng tại quầy |
| UP_03 | Lợi ích giá combo sáng | Mua kèm trong khung 07:00 - 10:30 chỉ thêm 15.000 VND (tiết kiệm 4.000 VND so với giá lẻ 19.000 VND) |
| UP_04 | Áp lực thời gian tại quầy | Khách văn phòng đang vội chấm công, phía sau còn 4 - 5 người xếp hàng chờ gọi món |
| UP_05 | Giới hạn độ dài câu nói | Thu ngân chỉ có tối đa 8 - 10 giây (tương đương 1 câu nói tự nhiên từ 18 đến 25 từ) |
| UP_06 | Nguyên tắc thái độ | Gợi ý nhẹ nhàng dưới dạng câu hỏi lựa chọn lịch sự, tôn trọng ngay nếu khách lắc đầu từ chối |
| UP_07 | Tình huống cần bộ kịch bản | Cần 3 biến thể lời thoại ngắn cho: (1) Khách mua mang đi vội, (2) Khách ngồi lại làm việc, (3) Cách đáp lại vui vẻ khi khách từ chối |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chạy thử một câu lệnh sơ sài ban đầu trên Google Gemini (`Viết kịch bản nhân viên AromaBean Café mời khách mua thêm bánh mì que buổi sáng`) và chỉ ra ít nhất 3 điểm bất cập của lời thoại AI sinh ra khi đặt vào bối cảnh hàng chờ `UP_04` và giới hạn 8 - 10 giây `UP_05`.
2. Thiết kế lại câu lệnh Prompt Phiên bản 2 hoàn chỉnh tích hợp toàn bộ ràng buộc `UP_01..UP_07`, đặc biệt khóa chặt số lượng từ mỗi câu thoại (18 - 25 từ) và yêu cầu đúng 3 tình huống giao tiếp thực tế.
3. Chạy Prompt Phiên bản 2 trên Google Gemini, đọc thành tiếng bấm giờ kiểm tra từng câu thoại thu được và đánh giá sự thay đổi về tính tự nhiên, độ rõ mức ưu đãi thêm 15.000 VND và tốc độ giải phóng hàng chờ thu ngân.
4. Phân tích sự đánh đổi giữa mục tiêu gia tăng doanh thu bán kèm (Upselling) và chỉ số thời gian phục vụ trung bình mỗi khách tại quầy thu ngân giờ cao điểm sáng, từ đó xác định điều kiện ngữ cảnh nào nhân viên thu ngân AromaBean Café cần tạm ngưng đọc kịch bản mời mua combo.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Kết quả lời thoại từ câu lệnh sơ sài ban đầu và phân tích 3 nhược điểm thực tế tại quầy thu ngân giờ cao điểm.
  - (2) Toàn văn câu lệnh Prompt Phiên bản 2 đã được tối ưu hóa ràng buộc độ dài và bối cảnh.
  - (3) Bộ 3 lời thoại thu được từ Google Gemini kèm kiểm đếm số từ/thời gian đọc thực tế của từng câu.
  - (4) Phân tích điểm cân bằng giữa hiệu quả bán kèm với tốc độ giải phóng hàng chờ và quy tắc ngắt kịch bản linh hoạt giờ cao điểm.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chạy thử một câu lệnh sơ sài ban đầu trên Google Gemini (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế lại câu lệnh Prompt Phiên bản 2 hoàn chỉnh tích hợp toàn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy Prompt Phiên bản 2 trên Google Gemini (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Phân tích sự đánh đổi giữa mục tiêu gia tăng doanh thu bán kèm (20% - 2.0 điểm):**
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

# Bài tập về nhà: Sáng tạo và thực nghiệm cặp Prompt đối chứng khai thác ý kiến khách hàng về độ ngọt đồ uống tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Sáng tạo và thực nghiệm cặp Prompt đối chứng khai thác ý kiến sản phẩm
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Xu hướng tiêu dùng đồ uống ít đường, tốt cho sức khỏe tại các đô thị lớn Việt Nam giai đoạn 2024 - 2026 tăng nhanh rõ rệt. Bộ phận Nghiên cứu Thực đơn (Menu R&D) của AromaBean Café muốn phân tích các bình luận nhắc tới độ ngọt/đậm của đồ uống để quyết định xem có nên chuẩn hóa thang tùy chọn mức đường (100% - 70% - 50% - 30%) trên ứng dụng đặt hàng hay không.

## 3. Tình huống
Bạn là Chuyên viên Nghiên cứu Thị hiếu Khách hàng tại AromaBean Café. Nếu viết câu lệnh thiên lệch kiểu 'Hãy tìm bằng chứng cho thấy đồ uống AromaBean quá ngọt', AI sẽ chỉ nhặt các ý chê ngọt và bỏ qua nhóm khách hàng truyền thống thích vị đậm đà. Bạn cần thiết kế thực nghiệm đối sánh giữa Câu lệnh dẫn dắt thiên kiến (Biased Prompt) và Câu lệnh trung lập khách quan (Neutral Analytical Prompt).

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 bình luận thực tế đề cập tới khẩu vị và độ ngọt các dòng đồ uống tại AromaBean Café (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Taste | Dong_Mon | Khu_Vuc | Noi_Dung_Nhan_Xet_Ve_Khau_Vi |
| :--- | :--- | :--- | :--- |
| TS_01 | Đá Xay Trà Xanh Matcha | Hà Nội | Lớp kem và đá xay hơi ngọt so với người đang ăn kiêng, giá như trên App có nút chọn mức 50% đường thì mình sẽ đặt mỗi ngày. |
| TS_02 | Cà Phê Cà Phê Cà Phê Cà Phê Phin Sữa Đá Aroma Aroma Aroma Aroma | TP.HCM | Uống bao năm vẫn mê vị đậm cà phê quyện sữa đặc vừa vặn đúng gu Sài Gòn buổi sáng, xin đừng giảm bớt sữa làm nhạt vị truyền thống. |
| TS_03 | Trà Ô Long Hạt Sen | Đà Nẵng | Vị trà thanh nhưng lớp kem mặn ngọt phía trên khi khuấy đều vào thì hơi ngọt nếu đá chưa tan bớt. |
| TS_04 | PhinDi Hạnh Nhân | Hà Nội | Mình dặn nhân viên giảm ngọt nhưng bạn báo cốt sữa hạnh nhân pha sẵn theo định lượng nên khó giảm sâu xuống 30%. |
| TS_05 | Trà Thạch Đào | TP.HCM | Miếng đào ngâm giòn, độ chua ngọt rất hài hòa giải khát buổi trưa nắng, đồng nghiệp phòng mình ai cũng khen vừa miệng. |
| TS_06 | Freeze Sô-cô-la | Hà Nội | Đậm vị ca cao nhưng hậu vị ngọt kéo dài, uống nửa ly cỡ lớn là hơi ngấy. |
| TS_07 | Phin Đen Đá | Đà Nẵng | Cà phê rang đậm mạnh mẽ, mình luôn gọi không đường để cảm nhận rõ hậu vị nguyên bản. |
| TS_08 | Trà Quả Mọng Anh Đào | TP.HCM | Khi dặn 70% đường tại quầy thì vị chua thanh của quả mọng nổi lên rất ngon, tiếc là đặt qua ShopeeFood lại chỉ có ô ghi chú tay dễ bị sót. |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế Cặp câu lệnh đối chứng để chạy trên cùng tập 8 nhận xét `TS_01..TS_08`: Câu lệnh 1 cố tình mắc lỗi dẫn dắt thiên kiến (`Hãy tổng hợp các phàn nàn chứng minh thực đơn AromaBean Café đang quá ngọt cần cắt giảm công thức gốc`) và Câu lệnh 2 thiết kế chuẩn RCTCO trung lập (`Phân tích cân bằng toàn bộ các luồng ý kiến về khẩu vị theo từng dòng đồ uống để đề xuất giải pháp tùy chỉnh mức đường mà không làm mất tệp khách quen truyền thống`).
2. Thực thi độc lập cả 2 câu lệnh trên Google Gemini và thu thập trọn vẹn kết quả phân tích của mỗi câu lệnh.
3. So sánh hai báo cáo đầu ra: chỉ rõ Câu lệnh 1 đã bóp méo bức tranh thị hiếu hoặc đánh rơi thông tin cốt lõi của `TS_02`, `TS_05`, `TS_07` như thế nào, và vì sao điều đó nguy hiểm nếu Ban Giám đốc dùng để đổi công thức Cà Phê Cà Phê Cà Phê Cà Phê Phin Sữa Đá Aroma Aroma Aroma Aroma toàn chuỗi.
4. Dựa trên kết quả khách quan từ Câu lệnh 2, trình bày 3 đề xuất cải tiến thực đơn & giao diện đặt món trên App (tách nhóm giữ nguyên gu truyền thống vs nhóm bổ sung nút chọn mức đường cấu trúc hóa 100% - 70% - 50%).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Nội dung Câu lệnh 1 (dẫn dắt thiên kiến) và Câu lệnh 2 (phân tích khách quan chuẩn RCTCO).
  - (2) Minh chứng kết quả thực tế từ Google Gemini cho cả hai câu lệnh.
  - (3) Phân tích hiện tượng thiên kiến xác nhận (Confirmation Bias) trong giao tiếp với LLM qua trường hợp `TS_02`, `TS_05`, `TS_07`.
  - (4) Ba khuyến nghị sản phẩm & giao diện đặt hàng cân bằng cho bộ phận Menu R&D AromaBean Café.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế Cặp câu lệnh đối chứng để chạy trên cùng tập 8 nhận xét `TS_01..TS_08` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thực thi độc lập cả 2 câu lệnh trên Google Gemini và thu thập (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — So sánh hai báo cáo đầu ra (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Dựa trên kết quả khách quan từ Câu lệnh 2 (20% - 2.0 điểm):**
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

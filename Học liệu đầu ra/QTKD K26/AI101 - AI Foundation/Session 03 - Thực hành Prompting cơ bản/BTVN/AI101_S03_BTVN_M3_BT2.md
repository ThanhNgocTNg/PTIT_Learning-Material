# Bài tập về nhà: So sánh hiệu quả hai phiên bản Prompt trích xuất nguyên nhân giao hàng chậm trên GrabFood và ShopeeFood tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: So sánh kết quả giữa các cách viết Prompt
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Kênh giao đồ uống qua ứng dụng (GrabFood, ShopeeFood) đóng góp tỷ trọng doanh thu quan trọng cho AromaBean Café giai đoạn 2024 - 2026, nhưng cũng là nguồn phát sinh nhiều đánh giá 1 - 2 sao nhất liên quan đến thời gian giao nhận. Vấn đề quản trị cốt lõi là phải bóc tách được lỗi chậm trễ xuất phát từ khâu pha chế tại cửa hàng hay từ khâu tìm tài xế/di chuyển trên đường để có giải pháp cải tiến đúng chỗ.

## 3. Tình huống
Bạn là Chuyên viên Vận hành Kênh Giao hàng (Delivery Operations Analyst) tại AromaBean Café. Để thuyết phục đội ngũ chuyển từ cách đặt câu lệnh tự do sang câu lệnh có khung phân loại nguyên nhân gốc, bạn thực hiện một thí nghiệm đối sánh trực tiếp hai phiên bản Prompt (Phiên bản A tự do vs Phiên bản B chuẩn hóa) trên cùng tập 7 phản hồi khách hàng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 phản hồi đơn hàng giao chậm trên GrabFood và ShopeeFood tại AromaBean Café (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Don_FB | Ung_Dung | Chi_Nhanh | Binh_Luan_Chi_Tiet_Khach_Hang |
| :--- | :--- | :--- | :--- |
| DL_01 | GrabFood | Hà Nội - Cầu Giấy | App báo tài xế đã đứng ở quán chờ nhận món suốt 22 phút buổi trưa mới lấy được 2 ly Trà Ô Long Hạt Sen. |
| DL_02 | ShopeeFood | TP.HCM - Bình Thạnh | Quán báo làm xong nước từ 14h05 mà hệ thống quay vòng tìm tài xế mãi tới 14h35 mới có người nhận đơn. |
| DL_03 | GrabFood | TP.HCM - Quận 1 | Tài xế ghép 3 đơn đi vòng qua quận khác nên khi giao tới văn phòng mình ly Đá Xay Trà Xanh Matcha đã tan thành nước. |
| DL_04 | ShopeeFood | Hà Nội - Hoàn Kiếm | Nhân viên quầy giao nhầm túi đơn của khách khác cho shipper, shipper phải quay ngược lại quán đổi mất thêm 25 phút. |
| DL_05 | GrabFood | Đà Nẵng - Hải Châu | Đặt 6 ly cà phê cho phòng họp lúc trời mưa lớn, đường ngập kẹt xe nên giao trễ 20 phút nhưng bọc giữ nhiệt vẫn kỹ. |
| DL_06 | ShopeeFood | Hà Nội - Đống Đa | Quán quên bấm xác nhận hoàn tất món trên máy POS khiến tài xế đứng đợi ở cửa mà không được gọi số lấy hàng. |
| DL_07 | GrabFood | TP.HCM - Quận 3 | Giờ cao điểm sáng thứ Hai quán quá tải khách xếp hàng tại chỗ nên đơn đặt qua App bị đẩy lùi pha chế sau gần nửa tiếng. |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế hai phiên bản câu lệnh khác biệt rõ rệt để chạy trên cùng 7 bình luận `DL_01..DL_07`: Phiên bản A (câu lệnh ngắn thông thường: `Tìm nguyên nhân giao hàng chậm của 7 đơn sau`) và Phiên bản B (câu lệnh chuẩn hóa yêu cầu xuất bảng Markdown tách rõ `Ma_Don_FB`, `Khau_Phat_Sinh_Tre` gồm 3 nhãn chuẩn `[Tai_Cua_Hang | Thuat_Toan_Tai_Xe_App | Ngoai_Canh_Thoi_Tiet]`, `Hanh_Dong_Chi_Tiet_Gay_Tre` và `Bo_Phan_Chiu_Trach_Nhiem_Cai_Tien`).
2. Chạy độc lập cả Phiên bản A và Phiên bản B trên Google Gemini (mở 2 cuộc trò chuyện mới để không nhiễu ngữ cảnh) và lưu lại trọn vẹn kết quả của cả hai lần chạy.
3. So sánh định lượng và định tính hai kết quả theo 3 tiêu chí: (1) Khả năng thống kê ngay tỷ lệ lỗi thuộc trách nhiệm vận hành nội bộ tại quầy của cửa hàng AromaBean Café, (2) Tính đồng nhất thuật ngữ để đưa thẳng vào báo cáo tuần, và (3) Tốc độ đọc hiểu của Quản lý khu vực.
4. Dựa trên bảng kết quả phân loại chuẩn của Phiên bản B, phân tích hai hướng giải pháp cải tiến vận hành hoàn toàn khác nhau mà Quản lý khu vực AromaBean Café cần áp dụng cho nhóm lỗi phát sinh tại quầy pha chế/đóng gói so với nhóm lỗi do điều phối tài xế ứng dụng giao hàng.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Nội dung đầy đủ của Prompt Phiên bản A và Prompt Phiên bản B.
  - (2) Minh chứng kết quả phản hồi thực tế từ Google Gemini cho cả hai phiên bản trên 7 dòng dữ liệu.
  - (3) Báo cáo đối sánh theo 3 tiêu chí kèm kết luận tỷ lệ phần trăm ca trễ thuộc trách nhiệm vận hành nội bộ cửa hàng.
  - (4) Đề xuất phân tách giải pháp cải tiến vận hành tại cửa hàng và giải pháp phối hợp đối tác giao hàng dựa trên kết quả bóc tách của Phiên bản B.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế hai phiên bản câu lệnh khác biệt rõ rệt để chạy trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chạy độc lập cả Phiên bản A và Phiên bản B trên Google Gemini (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — So sánh định lượng và định tính hai kết quả theo 3 tiêu chí (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Dựa trên bảng kết quả phân loại chuẩn của Phiên bản B (20% - 2.0 điểm):**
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

# Bài tập về nhà: Xây dựng Prompt soạn thảo thư phản hồi cá nhân hóa cho nhóm khách hàng đánh giá 1 - 2 sao tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Thiết kế Prompt soạn phản hồi khôi phục thiện cảm khách hàng
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Trên Google Maps và Fanpage AromaBean Café giai đoạn 2024 - 2026, những khách hàng để lại đánh giá 1 - 2 sao rất ghét nhận được câu trả lời tự động rập khuôn kiểu sao chép dán giống hệt nhau cho mọi bình luận. Ban Dịch vụ Khách hàng yêu cầu mỗi phản hồi phải nhắc đúng chi tiết sự việc mà vị khách đó vừa trải qua, thể hiện hành động chấn chỉnh thực chất tại chi nhánh và mời khách kết nối qua kênh bảo mật để nhận hỗ trợ bù đắp phù hợp.

## 3. Tình huống
Bạn là Chuyên viên Xử lý Phản hồi Khẩn cấp (Service Recovery Executive) tại AromaBean Café. Trước mắt bạn là 6 đánh giá 1 - 2 sao với nội dung bức xúc rất khác nhau. Bạn cần thiết kế và so sánh hiệu quả giữa câu lệnh chung chung với câu lệnh cấu trúc hóa cao để tạo ra các phản hồi khôi phục niềm tin tự nhiên, không máy móc.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 6 đánh giá 1 - 2 sao cần soạn phản hồi công khai và tin nhắn hỗ trợ tại AromaBean Café (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_Case | Chi_Nhanh | Kenh | Sao | Noi_Dung_Danh_Gia_Cua_Khach | Huong_Khac_Phuc_Noi_Bo_Da_Xac_Minh |
| :--- | :--- | :--- | :--- | :--- | :--- |
| SR_01 | TP.HCM - Quận 1 | ShopeeFood | 1 | Đặt 2 ly Cà Phê Cà Phê Cà Phê Cà Phê Phin Sữa Đá Aroma Aroma Aroma Aroma giao văn phòng mà không ép kỹ miệng ly, đổ ướt hết cả bánh mì mua kèm. | Đã nhắc nhở ca sáng kiểm tra nhiệt độ máy ép màng seal; sẵn sàng hoàn voucher giá trị tương đương đơn lỗi |
| SR_02 | Hà Nội - Cầu Giấy | Google Maps | 2 | Vào quán lúc 21h15 tối vẫn trong giờ mở cửa đến 22h mà nhân viên đã gác ghế lên bàn quét dọn bụi dưới chân khách. | Cửa hàng trưởng đã chấn chỉnh quy định chỉ dọn gác ghế sau khi vị khách cuối cùng rời quán sau 22:00 |
| SR_03 | Đà Nẵng - Hải Châu | Google Maps | 1 | Gọi Trà Thạch Đào mang đi cho con nhỏ mà uống thấy vị trà hơi chua lạ như để lâu quá ca. | Đã kiểm tra hủy ngay bình cốt trà mở quá 4 giờ và rà soát tem giờ pha chế tại quầy |
| SR_04 | TP.HCM - Bình Thạnh | GrabFood | 2 | Đơn đặt 4 ly nước đồng nghiệp chờ họp, quán giao thiếu mất 1 ly Trà Ô Long Hạt Sen nhưng bấm đủ món trên hóa đơn. | Camera quầy xác nhận đóng thiếu 1 ly lúc đông khách; hỗ trợ hoàn tiền/gửi mã bù ngay 1 ly cỡ lớn |
| SR_05 | Hà Nội - Hoàn Kiếm | Fanpage | 2 | Xin mật khẩu wifi trên hóa đơn bị mờ không đọc được, quay lại hỏi bạn thu ngân thì mặt cau có chỉ tay ra bảng. | Đã thay ruy-băng mực máy in hóa đơn và làm việc trực tiếp về thái độ giao tiếp với nhân viên thu ngân ca chiều |
| SR_06 | TP.HCM - Phú Nhuận | Google Maps | 2 | Mua bình giữ nhiệt chính hãng tại quầy mà nhân viên không kiểm tra hộp, về nhà mở ra thấy nắp bình bị trầy xước. | Hướng dẫn khách mang bình kèm hóa đơn ghé bất kỳ cửa hàng thuận tiện hoặc chi nhánh Phú Nhuận để đổi bình mới nguyên hộp |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích vì sao việc dùng chung 1 đoạn văn mẫu duy nhất ('Cảm ơn quý khách đã góp ý, AromaBean sẽ rút kinh nghiệm...') cho cả 6 ca `SR_01..SR_06` lại gây phản tác dụng truyền thông, đặc biệt ở ca liên quan chất lượng cảm quan đồ uống (`SR_03`) và giao thiếu món (`SR_04`).
2. Thiết kế Khung câu lệnh Prompt chuẩn hóa theo công thức 4 nhịp khôi phục dịch vụ (Ghi nhận đích danh trải nghiệm cụ thể của khách -> Xin lỗi chân thành không biện minh -> Nêu ngắn gọn hành động chấn chỉnh thực tế tại chi nhánh -> Mời nhắn mã đơn qua hộp thư chính thức kèm biến `[KENH_LIEN_HE_RIENG]`, tuyệt đối không yêu cầu khách bình luận công khai SĐT trên Google Maps).
3. Chọn 3 ca có tính chất khác biệt trong bảng dữ liệu để chạy khung câu lệnh trên Google Gemini sinh 3 phản hồi cá nhân hóa (80 - 110 từ/phản hồi), sau đó kiểm tra chéo theo 4 tiêu chuẩn: không lặp cấu trúc mở đầu, bảo vệ PII trên bình luận công khai, đúng thẩm quyền và giữ thái độ cầu thị.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích hạn chế của phản hồi rập khuôn và vai trò của cá nhân hóa trong xử lý đánh giá 1 - 2 sao.
  - (2) Khung câu lệnh Prompt 4 nhịp khôi phục dịch vụ tích hợp quy tắc bảo vệ PII khách hàng trên không gian mạng.
  - (3) Minh chứng 3 bản phản hồi cá nhân hóa từ Google Gemini kèm bảng kiểm định theo 4 tiêu chuẩn chất lượng truyền thông dịch vụ AromaBean Café.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích vì sao việc dùng chung 1 đoạn văn mẫu duy nhất (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế Khung câu lệnh Prompt chuẩn hóa theo công thức 4 nhịp khôi (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chọn 3 ca có tính chất khác biệt trong bảng dữ liệu để chạy (25% - 2.5 điểm):**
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

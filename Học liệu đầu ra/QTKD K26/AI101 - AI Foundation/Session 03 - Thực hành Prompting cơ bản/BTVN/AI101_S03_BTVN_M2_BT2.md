# Bài tập về nhà: Thực hành viết Prompt tổng hợp lỗi pha chế Đá Xay Trà Xanh Matcha và soạn bản nhắc việc chuẩn hóa định lượng tại AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Kết hợp tổng hợp nguyên nhân lỗi và soạn thảo bản nhắc việc
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Dòng thức uống đá xay Đá Xay Trà Xanh Matcha kèm thạch trà là món có biên lợi nhuận tốt và lượng đặt cao tại AromaBean Café giai đoạn 2024 - 2026, nhưng đòi hỏi tỷ lệ đá viên, bột trà xanh, sữa đặc, thời gian xay máy công suất lớn và quy cách xịt kem tươi rất nghiêm ngặt để không bị tách nước hoặc tan nhanh.

## 3. Tình huống
Bạn là Chuyên viên Kiểm soát Chất lượng Đồ uống (Beverage QC Specialist) tại AromaBean Café. Trong tháng vừa qua, tỷ lệ phàn nàn về món Đá Xay Trà Xanh Matcha tăng nhẹ ở một số nhân viên pha chế mới. Bạn thu thập được 7 biên bản kiểm tra chất lượng ngẫu nhiên tại quầy kết hợp phản hồi khách hàng và cần dùng Google Gemini để vừa tổng hợp nhóm lỗi kỹ thuật, vừa soạn Thẻ nhắc thao tác chuẩn (Barista Quick Card) dán ngay cạnh máy xay.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 7 ghi nhận kiểm tra chất lượng thực tế món Đá Xay Trà Xanh Matcha tại quầy pha chế AromaBean Café (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_QC | Nguon_Ghi_Nhan | Mo_Ta_Hien_Tuong_Loi | Nguyen_Nhan_Thao_Tac_Tai_Quay | Anh_Huong_Trai_Nghiem |
| :--- | :--- | :--- | :--- | :--- |
| FZ_01 | Kiểm tra đột xuất | Hỗn hợp đá xay bị lợn cợn đá to chưa nhuyễn mịn | Barista bấm nhầm nút xay số 1 (12 giây) thay vì chế độ chuẩn số 3 (22 giây) | Khách hút bị tắc ống hút |
| FZ_02 | GrabFood Review | Giao tới nơi cách 2km lớp đá xay đã tách thành 2 tầng nước - bọt | Xay sẵn để chờ trên mặt bàn quầy hơn 8 phút mới đóng nắp giao tài xế | Mất độ sánh mịn đặc trưng |
| FZ_03 | QR Survey tại quán | Vị ngọt gắt và thiếu mùi thơm trà xanh đặc trưng | Đong bột trà xanh gạt thiếu muỗng nhưng bơm thừa 10ml sốt sữa nền | Lệch hương vị công thức chuẩn |
| FZ_04 | ShopeeFood Comment | Mở nắp cầu ra thấy lớp kem tươi (Whipping Cream) xẹp lép chảy loãng | Bình xịt kem không được ủ lạnh đủ nhiệt độ quy định trong ngăn mát giữa các lần dùng | Mất thẩm mỹ bề mặt ly |
| FZ_05 | Kiểm tra đột xuất | Lượng thạch trà xanh dưới đáy ly ít hơn định mức chuẩn 1/3 | Múc thạch bằng muỗng thường ước lượng thay vì dùng muỗng định lượng chuyên dụng | Khách quen phản ánh thiếu topping |
| FZ_06 | ShopeeFood Comment | Đặt Freeze mà quán bỏ ống hút nhỏ của cà phê sữa nên không hút được thạch | Nhân viên đóng gói lấy nhầm ống hút phi 6 thay vì ống hút to phi 12 | Khách không ăn được thạch |
| FZ_07 | GrabFood Review | Nắp cầu bị bung làm đổ kem ra túi nilon khi treo xe | Dùng nắp cầu cho đơn giao xa thay vì đóng nắp phẳng ép màng seal theo quy định giao hàng | Bẩn túi hàng, đánh giá 1 sao |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích bảng dữ liệu `FZ_01..FZ_07` để xác định cấu trúc 3 công đoạn phát sinh lỗi dọc theo quy trình làm ra một ly Freeze giao tới tay khách: (1) Định lượng nguyên liệu đầu vào, (2) Thao tác vận hành máy xay & bảo quản kem lạnh, và (3) Quy cách đóng nắp & phụ kiện theo kênh phục vụ (Tại chỗ vs Giao hàng App).
2. Thiết kế Câu lệnh Prompt số 1 yêu cầu Google Gemini tổng hợp 7 mã `FZ_01..FZ_07` thành Báo cáo chẩn đoán chất lượng món Đá Xay Trà Xanh Matcha gửi Quản lý đào tạo, nhóm gọn theo 3 công đoạn trên kèm tác động tới đánh giá sao của khách.
3. Thiết kế Câu lệnh số 2 chuyển hóa các nguyên nhân lỗi thành Thẻ nhắc thao tác nhanh 6 gạch đầu dòng (tối đa 18 từ/dòng) dán cạnh trạm máy xay, chạy thực nghiệm cả 2 câu lệnh trên Google Gemini và đối soát mức độ bảo toàn đầy đủ thông số định lượng pha chế - đóng gói.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích chuỗi 3 công đoạn phát sinh lỗi chất lượng món Đá Xay Trà Xanh Matcha.
  - (2) Toàn văn 02 câu lệnh Prompt (tổng hợp báo cáo QC và soạn Thẻ nhắc thao tác trạm máy xay).
  - (3) Toàn văn Câu lệnh số 2, kết quả chạy thực tế cả 2 câu lệnh trên Google Gemini và biên bản đối soát thông số kỹ thuật trên Thẻ nhắc thao tác.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích bảng dữ liệu `FZ_01..FZ_07` để xác định cấu trúc 3 công đoạn (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế Câu lệnh Prompt số 1 yêu cầu Google Gemini tổng hợp 7 (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế Câu lệnh số 2 chuyển hóa các nguyên nhân lỗi thành Thẻ (25% - 2.5 điểm):**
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

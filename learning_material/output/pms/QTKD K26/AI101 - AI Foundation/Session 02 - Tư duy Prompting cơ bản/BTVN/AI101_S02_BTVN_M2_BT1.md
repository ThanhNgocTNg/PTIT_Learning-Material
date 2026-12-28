# Bài tập về nhà: Chuyển đổi bộ yêu cầu xử lý khiếu nại đường may từ Email CSKH thành các câu lệnh RCTCO chuẩn hóa tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Chuẩn hóa chuyển đổi yêu cầu khiếu nại chất lượng thành RCTCO
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
UrbanMate xây dựng lòng trung thành khách hàng giai đoạn 2024 - 2026 nhờ thái độ cầu thị khi xử lý sản phẩm lỗi kỹ thuật may mặc hiếm gặp (bung chỉ gấu áo, lệch cổ áo, kẹt khóa kéo). Kênh Email CSKH thường tiếp nhận những phản ánh chi tiết kèm tâm lý thất vọng của khách hàng lâu năm, đòi hỏi phản hồi vừa thấu cảm cá nhân hóa, vừa tuân thủ quy trình gửi sản phẩm thay thế và chuyển thông tin lỗi về bộ phận Kiểm soát Chất lượng sản xuất (QC).

## 3. Tình huống
Bạn là Trưởng nhóm Chăm sóc Khách hàng Kênh Email tại UrbanMate. Trong tuần có 6 email khiếu nại chất lượng đường may với bối cảnh và mức độ khẩn cấp khác nhau. Bạn cần phân tích nhu cầu ẩn sau từng trường hợp, thiết kế khung câu lệnh RCTCO chuẩn hóa và thực nghiệm trên Google Gemini để nâng điểm chất lượng phản hồi từ dưới 4,0 lên trên 9,0/10.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 6 email khiếu nại chất lượng sản phẩm gửi về hộp thư CSKH UrbanMate (tham chiếu `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Email | San_Pham_Phan_Anh | Ngay_Mua_Truoc | Mo_Ta_Van_De_Cua_Khach | Yeu_Cau_Khach_Mong_Muon | SLA_Phan_Hoi_Gio |
| :--- | :--- | :--- | :--- | :--- | :--- |
| EM_01 | Áo thun Excool đen size XL | 14 | Vừa mở túi thấy đường chỉ sườn trái bị bỏ mũi dài 3cm, cần mặc đi công tác thứ Sáu | Đổi gấp áo mới kịp lịch đi công tác | 2 |
| EM_02 | Quần short thể thao ProMax | 28 | Giặt máy túi giặt nhẹ lần đầu nhưng dây rút lưng quần bị tuột đầu bọc nhựa | Hỏi có được bảo hành đổi quần mới không | 4 |
| EM_03 | Áo Polo Cafe xanh navy | 42 | Cổ áo hơi vênh nhẹ sau 3 lần mặc, khách góp ý chất lượng lô mới không bằng năm ngoái | Góp ý cải tiến sản phẩm và muốn đổi chiếc khác | 8 |
| EM_04 | Combo 3 đôi tất chạy bộ | 7 | Một chiếc trong combo bị lỗi dệt thủng mũi nhỏ, 2 đôi còn lại bình thường | Hỏi có phải gửi trả lại cả 3 đôi mới được bù không | 4 |
| EM_05 | Áo sơ mi Nano trắng | 19 | Đơm thiếu 1 cúc dự phòng ở vạt trong dù áo chính vẫn đủ cúc để mặc | Chỉ báo cho hãng biết, không cần đổi áo phức tạp | 12 |
| EM_06 | Quần dài Kaki Excool | 68 | Dùng hơn 2 tháng bị kẹt khóa kéo do vướng vải lót túi | Hỏi hãng còn hỗ trợ đổi mới hay sửa khóa giúp không | 8 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích mục tiêu xử lý và phân nhóm 6 email `EM_01..EM_06` theo chính sách hậu mãi của UrbanMate (nhóm đổi mới hỏa tốc trong hạn 60 ngày, nhóm gửi bù lẻ linh hoạt không bắt khách hoàn trả rườm rà, nhóm ghi nhận góp ý tri ân, và nhóm quá mốc 60 ngày chuyển hướng hỗ trợ thiện chí).
2. Chọn 2 trường hợp có sắc thái khác biệt rõ rệt (`EM_01` - khách cần gấp đi công tác với SLA 2 giờ, và `EM_03` hoặc `EM_06` - khách lâu năm góp ý chất lượng / đơn quá 60 ngày), chuyển đổi từng yêu cầu thành câu lệnh Prompt 5 thành phần RCTCO chi tiết.
3. Nhập cả 2 câu lệnh `RCTCO` (sử dụng biến giữ chỗ `[TEN_KHACH_HANG]`, `[MA_DON_HANG]` và cặp thẻ `<data>`) lên Google Gemini để tạo 2 bản nháp email phản hồi, sau đó kiểm định chất lượng đầu ra theo 4 tiêu chuẩn nghiệp vụ (thái độ nhận trách nhiệm, thời hạn xử lý, xin mã lô báo bộ phận QC và giữ đúng thẩm quyền).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Bảng phân nhóm hướng xử lý nghiệp vụ cho cả 6 email khiếu nại `EM_01..EM_06`.
  - (2) Hai bản thiết kế câu lệnh RCTCO hoàn chỉnh cho 2 tình huống đối lập đã chọn.
  - (3) Minh chứng 2 bản nháp email sinh ra từ Google Gemini (bảo đảm an toàn PII) kèm bản đánh giá kiểm định chất lượng theo 4 tiêu chuẩn CSKH UrbanMate.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích mục tiêu xử lý và phân nhóm 6 email `EM_01..EM_06` theo chính (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chọn 2 trường hợp có sắc thái khác biệt rõ rệt (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Nhập cả 2 câu lệnh `RCTCO` (25% - 2.5 điểm):**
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

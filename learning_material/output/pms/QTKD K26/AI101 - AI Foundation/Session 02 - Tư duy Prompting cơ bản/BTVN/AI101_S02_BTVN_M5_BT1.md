# Bài tập về nhà: Thiết kế quy chuẩn chuyển đổi yêu cầu nghiệp vụ thành Prompt RCTCO giảm thời gian phản hồi SLA cho đội ngũ CSKH tại UrbanMate

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S02_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 02 - Tư duy Prompting cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 02: Thiết kế quy chuẩn chuyển đổi yêu cầu thành Prompt RCTCO
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Dữ liệu vận hành của bộ phận CSKH UrbanMate giai đoạn 2024 - 2026 cho thấy điểm chất lượng câu lệnh thô trung bình chỉ đạt 4,25/10, khiến nhân viên phải gõ đi gõ lại 3 - 4 lần mới lấy được tin nhắn tạm ổn, làm kéo dài thời gian xử lý cam kết (Resolution SLA). Khi thử nghiệm chuẩn hóa theo mô hình RCTCO, điểm chất lượng vọt lên mức trung bình 8,96/10.

## 3. Tình huống
Bạn là `Operations Intern` hỗ trợ đội ngũ chuyên môn. Để nhân rộng kết quả này cho toàn bộ 35 nhân viên trực đa kênh (Facebook, Zalo OA, Shopee, TikTok Shop, Email), bạn cần thiết kế Bản Quy chuẩn Chuyển đổi Yêu cầu Nghiệp vụ sang Prompt RCTCO (RCTCO Conversion SOP) dựa trên phân tích dữ liệu tổng hợp của 5 nhóm ý định khách hàng lớn nhất.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thống kê hiệu suất câu lệnh theo 5 nhóm ý định khách hàng phổ biến nhất tại UrbanMate (trích xuất tổng hợp từ `Datasets/urbanmate_customer_requests_raw.csv`):

<div class="overflow-x-auto">

| Ma_Nhom | Y_Dinh_Khach_Hang | Kenh_Chinh | Loi_Prompt_Pho_Bien_Nhat | Diem_Prompt_Tho_TB | Diem_RCTCO_TB | SLA_Muc_Tieu_Gio |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| INT_01 | Đổi size áo thun / quần short | Facebook Inbox | Thiếu bối cảnh số ngày mua & điều kiện tem mác | 4.1 | 8.9 | 4 |
| INT_02 | Hoàn tiền đơn giao chậm quá hẹn | Zalo OA | Không nêu định dạng đầu ra ngắn gọn & bước đối soát | 4.8 | 9.1 | 4 |
| INT_03 | Hỏi chất liệu vải và bảng chọn size | Shopee Chat | Câu lệnh quá mơ hồ 3 - 4 từ, thiếu chiều cao cân nặng | 4.2 | 8.8 | 2 |
| INT_04 | Khiếu nại lỗi đường may / phụ liệu | Email CSKH | Thiếu ràng buộc chính sách đổi trả 60 ngày miễn phí ship | 3.7 | 8.9 | 8 |
| INT_05 | Xin xuất hóa đơn VAT điện tử | TikTok Shop | Đặt nhiều yêu cầu mâu thuẫn & nhầm hạn 07 ngày | 4.0 | 9.0 | 12 |
| INT_06 | Đơn hàng quá mốc 60 ngày xin đổi | Facebook & Email | Thiếu giới hạn thẩm quyền & hướng từ chối giữ thiện cảm | 3.6 | 8.7 | 8 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/urbanmate_customer_requests_raw.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích dữ liệu bảng thống kê: tính mức chênh lệch điểm chất lượng trung bình giữa Prompt RCTCO và Prompt thô trên 6 nhóm ý định, đồng thời xác định 2 nhóm ý định nào đang có điểm câu lệnh thô thấp nhất cần ưu tiên chuẩn hóa khẩn cấp.
2. Thiết kế Quy trình 4 bước chuyển đổi yêu cầu khách hàng thành Prompt RCTCO trong vòng 60 giây dành cho nhân viên trực ca (Bước 1: Đọc ý định & kiểm tra mốc ngày mua -> Bước 2: Gọi đúng khối Context chính sách -> Bước 3: Khóa Constraints thẩm quyền & PII -> Bước 4: Chọn Output Format theo kênh chat/email).
3. Thiết kế 01 Khung mẫu RCTCO tổng quát (Universal CSKH Prompt Template) có các ô điền biến động `[KENH_GIAO_TIEP]`, `[Y_DINH_KHACH]`, `[SO_NGAY_MUA]`, `[CHINH_SACH_AP_DUNG]`, `[DO_DAI_TOI_DA]` và chạy kiểm thử thực tế trên Google Gemini với 1 ca phức tạp kết hợp (`INT_04` hoặc `INT_06`).
4. Xây dựng bộ tiêu chuẩn kiểm tra chất lượng câu lệnh đầu vào (Prompt QA Checklist) giúp tổ trưởng CSKH đánh giá định kỳ kỹ năng sử dụng AI của nhân viên.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích định lượng khoảng cách điểm số (`Raw` vs `RCTCO`) và xác định thứ tự ưu tiên chuẩn hóa từ bảng dữ liệu.
  - (2) Quy trình thao tác 4 bước chuyển đổi yêu cầu sang Prompt RCTCO trong 60 giây.
  - (3) Khung mẫu Universal CSKH Prompt Template kèm minh chứng chạy thử nghiệm thành công trên Google Gemini.
  - (4) Bộ tiêu chuẩn Prompt QA Checklist dành cho cấp quản lý đội ngũ CSKH UrbanMate.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích dữ liệu bảng thống kê (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế Quy trình 4 bước chuyển đổi yêu cầu khách hàng thành Prompt (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế 01 Khung mẫu RCTCO tổng quát (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Xây dựng bộ tiêu chuẩn kiểm tra chất lượng câu lệnh đầu vào (20% - 2.0 điểm):**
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

# Bài tập về nhà: Kết hợp trích xuất thông tin và tổng hợp báo cáo tuần từ khảo sát QR tại bàn cho cụm cửa hàng AromaBean Café

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S03_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 03 - Thực hành Prompting cơ bản
- **Nội dung trọng tâm:** Thực hành: Kết hợp trích xuất, phân loại và tổng hợp báo cáo cụm cửa hàng
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com` — áp dụng khung câu lệnh 5 thành phần `RCTCO`, cặp thẻ `<data>` và nút chỉnh sửa `Edit` câu lệnh) kết hợp Google Docs / Google Sheets cơ bản

## 2. Bối cảnh
Tại mỗi bàn của hệ thống AromaBean Café TP.HCM giai đoạn 2024 - 2026 đều dán mã QR khảo sát nhanh giúp khách hàng vừa thưởng thức đồ uống vừa chấm điểm và để lại nhận xét ngắn. Cuối mỗi tuần, Quản lý Cụm (District Manager) cần biến các dòng phản hồi thô từ nhiều cửa hàng thành bản báo cáo điều hành ngắn gọn chỉ ra điểm sáng cần nhân rộng và điểm yếu cần khắc phục ngay.

## 3. Tình huống
Bạn là Chuyên viên Hỗ trợ Vận hành Cụm TP.HCM tại AromaBean Café. Bạn nhận được tệp mẫu 8 phản hồi khảo sát QR tiêu biểu trong tuần của 3 cửa hàng thuộc cụm (Quận 1, Bình Thạnh, Quận 3). Bạn cần thiết kế giải pháp Prompting trên Google Gemini để thực hiện trọn vẹn từ bước trích xuất - phân loại chuẩn hóa đến bước tổng hợp Bản tin điều hành tuần cho Quản lý Cụm.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 phiếu khảo sát QR tại bàn của cụm 3 cửa hàng AromaBean Café TP.HCM (tham chiếu `Datasets/aromabean_multichannel_feedback.csv`):

<div class="overflow-x-auto">

| Ma_QR | Cua_Hang | Ca_Lam_Viec | Gia_Tri_Don_VND | Sao | Nhan_Xet_Tu_Do_Khach_Quet_QR |
| :--- | :--- | :--- | :--- | :--- | :--- |
| QR_01 | TP.HCM - Quận 1 | Ca Sáng (07-11h) | 98000 | 5 | Cà phê Cà Phê Cà Phê Cà Phê Cà Phê Phin Sữa Đá Aroma Aroma Aroma Aroma pha chuẩn vị, bạn bảo vệ dắt xe dưới nắng rất nhiệt tình vui vẻ. |
| QR_02 | TP.HCM - Bình Thạnh | Ca Trưa (11-14h) | 165000 | 2 | Gọi 3 ly nước ngồi họp nhóm mà chờ 20 phút mới báo hết thạch đào, phải đổi món lại từ đầu. |
| QR_03 | TP.HCM - Quận 3 | Ca Tối (18-22h) | 110000 | 4 | Bánh ngọt Phô Mai Trà Xanh mềm ngon, nhưng đèn khu vực góc đọc sách hơi tối. |
| QR_04 | TP.HCM - Bình Thạnh | Ca Trưa (11-14h) | 78000 | 2 | Quầy nhận đồ uống giờ nghỉ trưa gọi số thứ tự quá nhỏ, khách đứng chen chúc dễ lấy nhầm khay. |
| QR_05 | TP.HCM - Quận 1 | Ca Chiều (14-18h) | 135000 | 5 | Không gian sạch thoáng, nhân viên phục vụ sàn chủ động châm thêm trà đá miễn phí cho khách ngồi làm việc. |
| QR_06 | TP.HCM - Quận 3 | Ca Sáng (07-11h) | 55000 | 3 | Đồ uống ổn định, tuy nhiên ổ cắm điện dãy ghế dài tường trái có 2 ổ bị lỏng không vào điện. |
| QR_07 | TP.HCM - Bình Thạnh | Ca Tối (18-22h) | 145000 | 5 | Bạn Barista ca tối tư vấn món Trà Quả Mọng rất dễ thương, pha ít ngọt đúng ý mình. |
| QR_08 | TP.HCM - Quận 3 | Ca Trưa (11-14h) | 89000 | 2 | Bàn ngoài hiên vương tàn thuốc và ly rỗng lâu chưa dọn dù bên trong có 3 bạn nhân viên đứng quầy. |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aromabean_multichannel_feedback.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế Câu lệnh số 1 (Trích xuất & Phân loại) yêu cầu Google Gemini chuẩn hóa 8 dòng `QR_01..QR_08` thành bảng có cấu trúc gồm: `Ma_QR`, `Cua_Hang`, `Ca_Lam_Viec`, `Khia_Canh_Chinh`, `Cam_Xuc` và `Tom_Tat_Van_De_5_Tu`, đồng thời tính điểm sao trung bình và tổng giá trị hóa đơn của từng cửa hàng để kiểm tra khả năng tổng hợp số học của AI.
2. Kiểm tra độc lập bằng phép tính tay đối với điểm sao trung bình và tổng `Gia_Tri_Don_VND` của cả 8 dòng (và theo từng cửa hàng Quận 1, Bình Thạnh, Quận 3) để phát hiện xem Google Gemini tính đúng hay lệch.
3. Thiết kế Câu lệnh số 2 (Tổng hợp báo cáo điều hành) sử dụng bảng dữ liệu đã kiểm chứng để yêu cầu Google Gemini soạn Bản tin Điều hành Tuần dài 200 - 250 từ gửi Quản lý Cụm, nêu bật: cửa hàng dẫn đầu chất lượng phục vụ, điểm nóng vận hành ca trưa tại Bình Thạnh và danh mục sửa chữa bảo trì - vệ sinh tại Quận 3.
4. Rút ra bài học kinh nghiệm khi kết hợp xử lý văn bản phi cấu trúc với số liệu định lượng trong cùng một phiên làm việc với LLM.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Bóc tách yêu cầu nghiệp vụ và đóng gói thẻ `<data>`:** Rà soát bảng dữ liệu Mục 4, khử hoàn toàn thông tin định danh cá nhân (PII), xác định rõ mục tiêu đầu ra và đặt khối dữ liệu đầu vào trong cặp thẻ phân tách `<data>...</data>`.
2. **Bước 2 — Thiết kế và chạy câu lệnh `RCTCO` trên Google Gemini:** Truy cập `https://gemini.google.com` trong phiên trò chuyện mới độc lập, nhập câu lệnh tách bạch đủ 5 thành phần (`Role`, `Context`, `Task`, `Constraints`, `Output Format`) kèm khối `<data>`.
3. **Bước 3 — Tinh chỉnh bằng nút `Edit` câu lệnh và đối soát đầu ra:** Sử dụng nút `Edit` trên Google Gemini để điều chỉnh ràng buộc hoặc định dạng khi cần so sánh phiên bản, kiểm tra độ chính xác số liệu so với bảng gốc và trình bày vào báo cáo.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Toàn văn 02 câu lệnh Prompt (Trích xuất phân loại và Tổng hợp báo cáo điều hành).
  - (2) Bảng chuẩn hóa 8 dòng từ Google Gemini kèm bảng đối soát phép tính tay điểm sao trung bình và tổng doanh thu từng cửa hàng.
  - (3) Bản tin Điều hành Tuần (200 - 250 từ) hoàn chỉnh dành cho Quản lý Cụm TP.HCM.
  - (4) Đúc kết nguyên tắc kết hợp phân tích chữ và kiểm chứng số khi dùng AI tạo sinh.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế Câu lệnh số 1 (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Kiểm tra độc lập bằng phép tính tay đối với điểm sao trung bình (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế Câu lệnh số 2 (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Rút ra bài học kinh nghiệm khi kết hợp xử lý văn bản phi (20% - 2.0 điểm):**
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

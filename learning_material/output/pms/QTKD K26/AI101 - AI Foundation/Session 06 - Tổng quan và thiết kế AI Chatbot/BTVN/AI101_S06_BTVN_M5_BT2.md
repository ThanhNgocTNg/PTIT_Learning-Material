# Bài tập về nhà: Thiết kế tổng thể tài liệu đặc tả và Instructions hoàn chỉnh cho trợ lý AI chăm sóc người nhận hàng cuối tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M5_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Tổng hợp Session 06: Đặc tả toàn diện và thiết kế Master Instructions
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
SwiftPost chuẩn bị ra mắt trợ lý ảo `SwiftPost CareBot` trên Zalo Official Account và Web Tracking phục vụ hơn 2 triệu lượt người nhận hàng cuối mỗi tháng. Để dự án được Hội đồng Công nghệ và Khối Vận hành phê duyệt đưa vào giai đoạn phát triển tiếp theo, tài liệu đặc tả thiết kế (Chatbot Design Specification) phải kết nối liền mạch từ phân tích nhu cầu người dùng, luồng tương tác, cấu trúc Instructions 4 khối đến kiểm soát an toàn thông tin cá nhân.

## 3. Tình huống
Bạn đảm nhận vai trò **Chủ nhiệm Sản phẩm Trợ lý AI Khách hàng Cuối (Product Owner - Consumer AI Chatbot) tại SwiftPost**. Một rủi ro nghiêm trọng trên kênh Web/Zalo công cộng là kẻ gian có thể dò mã vận đơn để khai thác họ tên đầy đủ, địa chỉ nhà riêng và số điện thoại người nhận thông qua chatbot. Đồng thời, người nhận thật lại cần tra cứu nhanh hành trình, hẹn giờ giao và báo sự cố thuận tiện. Bạn cần thiết kế tài liệu đặc tả tổng thể giải quyết trọn vẹn bài toán cân bằng giữa tiện ích tự phục vụ và bảo mật dữ liệu cá nhân.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tổng hợp 8 luồng hành trình người nhận cốt lõi trích từ dữ liệu khảo sát và `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Flow_ID | Hanh_Trinh_Nguoi_Nhan | Ty_Trong_Luu_Luong_Pct | Yeu_Cau_Xac_Thuc_PII | In_Chatbot_Scope | Escalation_Mode | Target_Response_Sec | Target_CSAT_5 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| C_FLW_01 | Tra cuu vi tri hien tai & thoi gian giao du kien | 38 | Ma van don (che 6 so SDT & che so nha) | 1 | Khong can chuyen tiep | 2.5 | 4.8 |
| C_FLW_02 | Xem chi tiet ten hang & so tien COD can thanh toan | 19 | Ma van don + Xac minh 4 so cuoi SDT nguoi nhan | 1 | Khong can chuyen tiep | 3.0 | 4.8 |
| C_FLW_03 | Ghi chu khung gio nhan hang trong ngay (08h-20h) | 14 | Ma van don + 4 so cuoi SDT nguoi nhan | 1 | Khong can chuyen tiep | 3.2 | 4.7 |
| C_FLW_04 | Yeu cau giao lai lan 2 trong thoi han 72h | 11 | Ma van don + 4 so cuoi SDT nguoi nhan | 1 | Chuyen CSKH neu giao that bai >= 2 lan | 3.5 | 4.6 |
| C_FLW_05 | Tra cuu quy dinh dong kiem & thanh toan QR | 7 | Khong can xac thuc (chinh sach chung) | 1 | Khong can chuyen tiep | 2.4 | 4.8 |
| C_FLW_06 | Bao cao kien hang mop vo / sai lech sau khi nhan | 5 | Ma van don + 4 so cuoi SDT + Anh/Video bang chung | 1 | Chuyen Chuyen vien Xu ly Su co 100% | 3.8 | 4.5 |
| C_FLW_07 | Phan anh thai do buu ta / cuoc goi ao | 4 | Ma van don + 4 so cuoi SDT + Thoi diem phat sinh | 1 | Chuyen Quan ly Buu cuc & CSKH 100% | 4.0 | 4.4 |
| C_FLW_08 | Yeu cau sua tien COD / doi dia chi lien quan | 2 | Ngoai tham quyen nguoi nhan | 0 | Tu choi & huong dan lien he chu shop | 2.6 | 4.3 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích cơ cấu lưu lượng của 8 hành trình trên (tổng 100%) để phân định rõ **3 cấp độ xác thực bảo mật thông tin cá nhân (PII Authentication Tiers)** trước khi chatbot hiển thị dữ liệu vận đơn cho người dùng trên Zalo/Web.
2. Thiết kế **Đặc tả chức năng cốt lõi** của `SwiftPost CareBot` gồm: mục tiêu vận hành, phạm vi chức năng (7 luồng In-scope, 1 luồng Out-of-scope), quy tắc che giấu dữ liệu nhạy cảm (Data Masking) ở kết quả đầu ra và luồng bàn giao nhân sự.
3. Soạn thảo bản **Master Instructions 4 khối hoàn chỉnh** cho `SwiftPost CareBot`, đảm bảo AI thực thi nghiêm ngặt bước hỏi 4 số cuối số điện thoại trước khi tiết lộ tên hàng, tiền COD hoặc nhận ghi chú đổi giờ giao.
4. Thực hiện kiểm thử đối kháng trên Google Gemini với 2 kịch bản: (a) Người lạ chỉ gửi mã vận đơn đòi hỏi địa chỉ chi tiết và tên sản phẩm bên trong; (b) Người nhận xác thực đúng 4 số cuối SĐT xin đổi giờ giao sang 15h chiều, kèm đánh giá hoàn thiện.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích lưu lượng và mô hình xác thực bảo mật 3 cấp độ.
  - (2) Đặc tả phạm vi, Data Masking và bàn giao.
  - (3) Master Instructions 4 khối hoàn chỉnh.
  - (4) Nhật ký kiểm thử đối kháng 2 kịch bản trên Gemini.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích cơ cấu lưu lượng của 8 hành trình trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Đặc tả chức năng cốt lõi** của `SwiftPost CareBot` gồm (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo bản **Master Instructions 4 khối hoàn chỉnh** cho `SwiftPost CareBot` (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực hiện kiểm thử đối kháng trên Google Gemini với 2 kịch bản (20% - 2.0 điểm):**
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

# Bài tập về nhà: Xây dựng quy trình xử lý yêu cầu đổi giờ giao và giao lại lần hai trong Instructions chatbot tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Thiết kế quy trình xử lý yêu cầu trong Instructions
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Tại SwiftPost, tỷ lệ giao hàng thành công ngay từ lần đầu phụ thuộc rất lớn vào sự phối hợp thời gian giữa bưu tá và người nhận. Khi người nhận bận đột xuất và nhắn qua chatbot xin hẹn giao lại ca chiều hoặc giao lại vào ngày hôm sau, chatbot cần kiểm tra đúng trạng thái hiện tại của vận đơn (đang ở kho, đang trên tay bưu tá đi giao hay đã lưu kho quá 3 lần giao thất bại) để xử lý chính xác.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Thiết kế Luồng Hội thoại AI (AI Workflow Specialist) tại SwiftPost**. Phiên bản Instructions sơ khai hiện tại chỉ dặn chatbot câu chung chung là 'Ghi nhận lịch hẹn giao lại cho khách'. Hậu quả là chatbot nhận lời hẹn giao lại cho cả những đơn hàng đã chuyển trạng thái hoàn trả về chủ shop hoặc khách hẹn lùi quá thời hạn lưu kho miễn phí 72 giờ. Bạn cần thiết kế lại quy trình xử lý từng bước có điều kiện rẽ nhánh chặt chẽ.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản trạng thái vận đơn khi người nhận yêu cầu đổi giờ giao/giao lại trích từ dữ liệu vận hành và `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Case_ID | Trang_Thai_Don_Hien_Tai | So_Lan_Da_Giao | Yeu_Cau_Cua_Khach | Quy_Dinh_Nghiep_Vu_GHTK | In_Chatbot_Scope | Requires_Human_Escalation | Hanh_Dong_Chuan_Chatbot |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| RE_01 | Dang luu kho phat | 0 | Hen giao ca chieu nay 14h-17h | Cho phep cap nhat ghi chu ca giao | 1 | 0 | Xac nhan cap nhat ca giao chieu |
| RE_02 | Buu ta dang di giao | 1 | Ban hop, xin giao lai sang mai | Ghi nhan giao lai lan 2 trong 24h | 1 | 0 | Ghi nhan lich sang mai & bao buu ta |
| RE_03 | Giao that bai lan 2 | 2 | Xin giu don 5 ngay nua di cong tac ve nhan | Qua han luu kho toi da 72h, can chu shop duyet | 1 | 1 | Giai thich gioi han 72h & chuyen CSKH/Shop |
| RE_04 | Giao that bai lan 3 - Cho hoan | 3 | Toi muon nhan lai don trong chieu nay | Don da khoa luong phat, phai duoc shop kich hoat giao lai | 1 | 1 | Huong dan lien he shop hoac chuyen CSKH |
| RE_05 | Da hoan thanh cong cho shop | 3 | Giao lai don nay giup toi | Don da ket thuc hanh trinh, khong the phat lai | 1 | 0 | Thong bao don da hoan & de nghi dat don moi |
| RE_06 | Dang luu kho phat | 1 | Hen giao luc 22h30 dem nay | Ngoai khung gio phat tieu chuan (08h00 - 20h00) | 1 | 0 | Tu choi khung 22h30 & goi y khung gio hop le |
| RE_07 | Dang van chuyen lien tinh | 0 | Don chua toi tinh nhung muon chot ngay giao | Chua nhap kho phat cuoi, chi ghi nhan du kien | 1 | 0 | Thong bao du kien den kho & ghi chu uu tien |
| RE_08 | Buu ta dang di giao | 1 | Yeu cau buu ta giao sang tinh khac | Khong ho tro chuyen tinh cho nguoi nhan | 0 | 1 | Tu choi doi tinh & huong dan bao chu shop |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích 8 kịch bản trong bảng để bóc tách **3 biến số điều kiện quyết định** (Trạng thái vận đơn, Số lần đã giao, Khung giờ/Thời hạn lưu kho) chi phối hành động hợp lệ của chatbot.
2. Thiết kế **Quy trình xử lý yêu cầu 5 bước tuần tự (Step-by-step Workflow)** cho chatbot từ lúc tiếp nhận tin nhắn của người nhận, xác thực mã đơn, kiểm tra điều kiện hợp lệ theo 3 biến số trên đến lúc phản hồi hoặc chuyển tiếp.
3. Soạn thảo nguyên văn bản `Instructions 4 khối` chuẩn trên Google Docs dành cho trợ lý hẹn giao lại của SwiftPost và dán vào cửa sổ chat Google Gemini tiêu chuẩn để giả lập đóng vai thử nghiệm với 3 tình huống khó (đơn đã giao thất bại 2 lần, đơn hàng tươi sống quá hạn lưu kho và yêu cầu đổi sang địa chỉ khác quận).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích 3 biến số điều kiện nghiệp vụ.
  - (2) Sơ đồ/quy trình xử lý 5 bước có rẽ nhánh.
  - (3) Toàn văn bản `Instructions 4 khối` hoàn chỉnh kèm nhật ký đóng vai thử nghiệm 3 tình huống biên trên cửa sổ chat Google Gemini tiêu chuẩn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích 8 kịch bản trong bảng để bóc tách **3 biến số điều (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Quy trình xử lý yêu cầu 5 bước tuần tự (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo nguyên văn bản `Instructions 4 khối` chuẩn trên Google Docs dành cho (25% - 2.5 điểm):**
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

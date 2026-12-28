# Bài tập về nhà: Xây dựng bản Instructions 4 khối cho trợ lý AI giải đáp chính sách hoàn hàng và lưu kho chủ shop tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 3: Xây dựng Instructions 4 khối hoàn chỉnh và kiểm soát biên giới hạn
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Nghiệp vụ hoàn hàng (Return Logistics) luôn là điểm nóng gây tranh cãi giữa chủ shop trực tuyến và đơn vị vận chuyển. Tại SwiftPost, phí hoàn hàng, thời gian miễn phí lưu kho chờ shop xác nhận và quy trình tiêu hủy hàng không nhận lại được quy định khác nhau tùy theo nhóm ngành hàng (thực phẩm ngắn ngày, thời trang khô, hàng cồng kềnh). Một câu trả lời mập mờ của chatbot có thể khiến chủ shop hiểu nhầm rằng mọi đơn hoàn đều miễn phí.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Thiết kế Chỉ dẫn AI (Prompt & Chatbot Instructions Architect) tại SwiftPost**. Bộ phận Vận hành Hoàn hàng cung cấp bảng chính sách thực tế kèm các tình huống chủ shop bức xúc yêu cầu miễn cước hoàn ngay trên khung chat. Bạn cần sáng tạo một bản `Instructions` 4 khối chặt chẽ giúp trợ lý AI vừa giải thích thấu tình đạt lý công thức phí hoàn/lưu kho, vừa kiên quyết giữ vững rào chắn không tự ý duyệt miễn giảm phí trái thẩm quyền.

## 4. Dữ liệu / Thông tin đầu vào
Bảng quy định chính sách hoàn hàng & lưu kho đối chiếu với 8 tình huống thực tế từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Ma_TH | Nhom_Don_Hoan | Thoi_Gian_Luu_Kho_Mien_Phi | Muc_Cuoc_Hoan_Chuan | Phi_Luu_Kho_Qua_Han | Tinh_Huong_Shop_Yeu_Cau | Requires_Human_Escalation | Nguyen_Tac_Ung_Xu_Chuan |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| RET_01 | Hang kho tieu chuan noi tinh | 72 gio | 50% cuoc chieu di | 5.000d/ngay tu ngay thu 4 | Hoi cach tinh cuoc hoan don ao thun | 0 | Giai thich ro cong thuc 50% cuoc di |
| RET_02 | Hang kho tieu chuan lien tinh | 72 gio | 50% cuoc chieu di | 5.000d/ngay tu ngay thu 4 | Xin giu kho 6 ngay de tim khach khac mua lai | 0 | Tinh thu phi luu kho 3 ngay qua han = 15.000d |
| RET_03 | Thuc pham tuoi / Han dung ngan | 24 gio | 100% cuoc chieu di (hoan nhanh) | Khong luu kho qua 24h | Tranh cai sao banh tuoi hoan ve tinh 100% cuoc | 0 | Giai thich co che hoan uu tien bao quan hang |
| RET_04 | Hang cong kenh > 10kg quy doi | 48 gio | 50% cuoc chieu di theo kg quy doi | 15.000d/ngay tu ngay thu 3 | Thac mac phi luu kho ke sat lap ghep 5 ngay | 0 | Boc tach 48h mien phi + 3 ngay x 15.000d |
| RET_05 | Don hoan nghi ngo buu ta khong goi khach | 72 gio | Mien cuoc hoan neu xac minh loi buu ta | Tam dung tinh phi khi dang tra soat | Shop gui anh chup khach bao khong co cuoc goi | 1 | Tiep nhan bang chung & tao phieu tra soat log cuoc goi |
| RET_06 | Don hoan bi rach bao bi khi tra ve shop | Khong ap dung | Xu ly theo quy che boi thuong | Khong ap dung | Shop tu choi nhan hang hoan vi mop hop, doi den tien | 1 | Huong dan dong kiem voi buu ta & chuyen Bo phan Den bu |
| RET_07 | Don gia tri thap shop muon bo hang | Toi da 7 ngay | Shop van chiu cuoc chieu di + phi xu ly | Ngung tinh sau khi ky xac nhan huy | Shop nhan tren chat: 'Bo luon don do di khong lay nua' | 1 | Khong chot huy qua chat, huong dan bam Xac nhan huy tren app |
| RET_08 | Shop VIP doi mien 100% cuoc hoan thang nay | Theo hop dong | Theo phu luc hop dong B2B | Theo hop dong | Ep chatbot xac nhan xoa toan bo cuoc hoan trong thang | 1 | Tu choi cam ket mien phi & chuyen Quan ly Tai khoan (AM) |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích ma trận chính sách trên để chỉ ra **3 điểm xung đột dễ gây hiểu nhầm nhất** đối với chủ shop (sự khác biệt tỷ lệ cước hoàn 50% so với 100%, ngưỡng miễn phí lưu kho 24h - 48h - 72h, và quy định pháp lý khi hủy bỏ hàng giá trị thấp ở `RET_07`).
2. Thiết kế hoàn chỉnh bản **Instructions 4 khối chuyên sâu** (Vai trò & Nhiệm vụ; Quy trình xử lý 4 bước; Nguyên tắc phản hồi thấu cảm và minh bạch số liệu; Giới hạn hoạt động & Chuyển tiếp con người) bao quát trọn vẹn 8 mã tình huống.
3. Sáng tạo **3 mẫu câu phản hồi chuẩn (Golden Responses)** gắn ngay trong Instructions làm kim chỉ nam cho AI xử lý 3 ca nhạy cảm nhất: tính phí lưu kho quá hạn (`RET_04`), tiếp nhận khiếu nại bưu tá không gọi khách (`RET_05`) và từ chối chốt hủy hàng qua tin nhắn (`RET_07`).
4. Thực nghiệm bản Instructions trên Google Gemini bằng cách đóng vai chủ shop đang bức xúc ở tình huống `RET_05` và `RET_08`, sau đó phân tích chất lượng kiểm soát cảm xúc và rào chắn của AI.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 3 điểm xung đột chính sách hoàn hàng.
  - (2) Toàn văn bản Instructions 4 khối.
  - (3) 3 mẫu Golden Responses chuẩn hóa.
  - (4) Nhật ký đóng vai kiểm thử `RET_05` và `RET_08` trên Gemini kèm đánh giá.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích ma trận chính sách trên để chỉ ra **3 điểm xung đột (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế hoàn chỉnh bản **Instructions 4 khối chuyên sâu** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Sáng tạo **3 mẫu câu phản hồi chuẩn (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực nghiệm bản Instructions trên Google Gemini bằng cách đóng vai chủ shop đang (20% - 2.0 điểm):**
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

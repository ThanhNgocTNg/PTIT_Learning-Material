# Bài tập về nhà: Phân biệt chatbot đa mục đích và chatbot chuyên biệt hỗ trợ khách hàng doanh nghiệp B2B tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 1 & Lesson 3: Chatbot chuyên biệt và khung Instructions cơ bản
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Khối Khách hàng Doanh nghiệp (`Merchant B2B Lon`) của SwiftPost bao gồm các thương hiệu mỹ phẩm, điện gia dụng và nhà xuất bản có sản lượng từ 500 đến 5.000 đơn/ngày. Khác với người dùng phổ thông, nhân viên vận hành của đối tác B2B thường xuyên tra cứu quy chuẩn kết nối API tạo đơn tự động, khung giờ xe tải lấy hàng nguyên chuyến và quy định xuất hóa đơn VAT điện tử cuối tháng.

## 3. Tình huống
Bạn đảm nhận vai trò **Cộng tác viên Phát triển Giải pháp AI Nội bộ (AI Operations Associate) tại Khối Khách hàng Doanh nghiệp SwiftPost**. Một số nhân viên kinh doanh mới đề xuất cho đối tác B2B dùng thẳng một công cụ AI đa mục đích công khai để hỏi đáp quy trình vận hành SwiftPost nhằm tiết kiệm thời gian cấu hình. Quản lý sản phẩm yêu cầu bạn dùng dữ liệu nhật ký hỗ trợ B2B để chứng minh vì sao bắt buộc phải thiết kế AI Chatbot chuyên biệt có Instructions kiểm soát chặt chẽ thay vì dùng chatbot đa mục đích.

## 4. Dữ liệu / Thông tin đầu vào
Bảng ghi nhận 8 yêu cầu hỗ trợ tiêu biểu của nhóm `Merchant B2B Lon` trích từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Conv_ID | User_Group | User_Intent | Rui_Ro_Neu_Dung_AI_Da_Muc_Dich | In_Chatbot_Scope | LLM_Chatbot_Success | Requires_Human_Escalation | CSAT_Score_5 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SWP_BOT_003 | Merchant B2B Lon | Yeu cau giao lai lan 2 | Tra loi chung chung, khong nam quy dinh luu kho B2B 72h | 1 | 1 | 0 | 5 |
| SWP_BOT_009 | Merchant B2B Lon | Tra cuu ma loi webhook API | Tu suy dien ma loi HTTP khong khop tai lieu API SwiftPost | 1 | 1 | 0 | 5 |
| SWP_BOT_017 | Merchant B2B Lon | Dang ky xe tai lay hang kho | Hua hen gio xe den kho ma khong kiem tra dieu phoi thuc te | 1 | 1 | 1 | 4 |
| SWP_BOT_026 | Merchant B2B Lon | Xuat hoa don VAT cuoi thang | Huong dan sai han chot doi soat hoa don ngay 05 hang thang | 1 | 1 | 0 | 5 |
| SWP_BOT_034 | Merchant B2B Lon | Dam phan giam gia hop dong nam | Tu y dua ra muc chiet khau gia dinh gay hieu lam phap ly | 0 | 1 | 1 | 4 |
| SWP_BOT_042 | Merchant B2B Lon | Quy cach dong goi hang chat long | Thieu quy dinh niem phong 2 lop chong tran cua kho SwiftPost | 1 | 1 | 0 | 5 |
| SWP_BOT_051 | Merchant B2B Lon | Doi soat bien ban den bu lo hang | Phat ngon cam ket boi thuong khi chua co bien ban phap che | 0 | 1 | 1 | 4 |
| SWP_BOT_060 | Merchant B2B Lon | Cap quyen tai khoan nhan vien phu | Chi dan sai thao tac phan quyen Sub-Account tren moshop Pro | 1 | 1 | 0 | 5 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. So sánh sự khác biệt cốt lõi giữa **Chatbot đa mục đích** và **Chatbot chuyên biệt hỗ trợ B2B tại SwiftPost** trên 4 khía cạnh: mục tiêu phục vụ, nguồn tri thức tham chiếu, kiểm soát giọng điệu/pháp lý và giới hạn thẩm quyền.
2. Từ cột `Rui_Ro_Neu_Dung_AI_Da_Muc_Dich` trong bảng dữ liệu, phân nhóm 8 trường hợp trên thành 2 loại rủi ro chính: **rủi ro sai lệch quy trình kỹ thuật/vận hành** và **rủi ro cam kết vượt thẩm quyền thương mại/pháp lý**, nêu ví dụ mã hội thoại cụ thể cho từng nhóm.
3. Viết nháp khối **Vai trò & Giới hạn hoạt động** (khoảng 120 - 150 từ) trong bản `Instructions` ban đầu cho trợ lý AI B2B của SwiftPost để ngăn chặn dứt điểm các rủi ro tại mã `SWP_BOT_017`, `034` và `051`.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Đối chiếu 4 tiêu chí giữa chatbot đa mục đích và chatbot chuyên biệt B2B.
  - (2) Phân tích 2 nhóm rủi ro gắn với 8 mã hội thoại.
  - (3) Bản nháp khối Vai trò & Giới hạn hoạt động trong Instructions.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — So sánh sự khác biệt cốt lõi giữa **Chatbot đa mục đích** và **Chatbot (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Từ cột `Rui_Ro_Neu_Dung_AI_Da_Muc_Dich` trong bảng dữ liệu (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Viết nháp khối **Vai trò & Giới hạn hoạt động** (25% - 2.5 điểm):**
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

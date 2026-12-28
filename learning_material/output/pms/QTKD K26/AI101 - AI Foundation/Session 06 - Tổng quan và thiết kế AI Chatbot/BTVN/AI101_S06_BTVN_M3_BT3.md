# Bài tập về nhà: Phân tích danh mục yêu cầu cần chuyển tiếp con người trong vận hành đơn hàng B2B sản lượng lớn tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Xác định giới hạn hoạt động và cơ chế Escalation
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Đối với các đối tác `Merchant B2B Lon` tại SwiftPost, mỗi sự cố vận hành lô hàng sỉ hoặc nghẽn đồng bộ đơn hàng đều ảnh hưởng đến hàng trăm người mua cuối. Do đó, bài toán quan trọng nhất khi thiết kế chatbot hỗ trợ B2B không phải là cố gắng trả lời mọi câu hỏi, mà là nhận diện chính xác ngưỡng giới hạn để chuyển tiếp (Escalation) đúng bộ phận chuyên trách trong thời gian cam kết (SLA).

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Nghiệp vụ Vận hành B2B (B2B Operations Analyst) tại SwiftPost**. Trong đợt chạy thử nghiệm nội bộ, chatbot thử nghiệm đã giữ khách hàng B2B trò chuyện quá lâu ở các sự cố khẩn cấp (như kẹt xe tải lấy hàng tại kho hoặc lỗi API hàng loạt) thay vì chuyển ngay cho Điều phối viên. Bạn cần phân tích tập 8 tình huống thực tế dưới đây để xây dựng tiêu chí phân loại chuyển tiếp và luồng điều hướng đúng phòng ban.

## 4. Dữ liệu / Thông tin đầu vào
Bảng nhật ký 8 tình huống tương tác B2B trích xuất và mở rộng từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Conv_ID | User_Intent | Gia_Tri_Lo_Hang_TrVND | Muc_Do_Khan_Cap | Requires_Human_Escalation | Bo_Phan_Tiep_Nhan_Chuan | Thoi_Gian_Cho_Toi_Da_Phut | Hau_Qua_Neu_Bot_Giu_Lai |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SWP_BOT_105 | Tra cuu quy dinh kich thuoc pallet | 15 | Thap | 0 | Tu dong tren Chatbot | 0 | Khong phat sinh rui ro |
| SWP_BOT_109 | Loi API 500 ngung tao 800 don Flash Sale | 420 | Rat cao | 1 | Ky thuat Tich hop API | 5 | Tre cam ket xuat kho san TMĐT |
| SWP_BOT_114 | Xe tai 2.5 tan chua den kho lay hang | 310 | Cao | 1 | Dieu phoi Xe tai B2B | 10 | Un u kho xuat hang cuoi ngay |
| SWP_BOT_118 | Hoi mau file Excel import 200 don le | 45 | Thap | 0 | Tu dong tren Chatbot | 0 | Khong phat sinh rui ro |
| SWP_BOT_123 | Yeu cau phong toa khẩn 15 don nghi gian lan | 185 | Rat cao | 1 | An ninh & Kiem soat Rui ro | 5 | Giao nham hang gia tri cao |
| SWP_BOT_127 | Tra cuu lich nghi le kho trung chuyen | 60 | Thap | 0 | Tu dong tren Chatbot | 0 | Khong phat sinh rui ro |
| SWP_BOT_132 | Khieu nai uot 12 thung hang thuc pham kho | 95 | Cao | 1 | Phap che & Boi thuong B2B | 15 | Mat bang chung hien truong |
| SWP_BOT_138 | Xin mo han muc cong no thu ho tam thoi | 550 | Trung binh | 1 | Ke toan Cong no & AM | 30 | Gian doan dong tien doi tac |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích sự khác biệt định lượng và định tính giữa nhóm 3 tình huống tự động hóa (`Requires_Human_Escalation = 0`) và nhóm 5 tình huống bắt buộc chuyển tiếp con người (`Requires_Human_Escalation = 1`) theo giá trị lô hàng trung bình và tính chất tác động vận hành.
2. Rút ra **4 dấu hiệu kích hoạt chuyển tiếp (Escalation Triggers)** tổng quát để đưa vào khối Giới hạn hoạt động của chatbot B2B (bao quát khía cạnh kỹ thuật hệ thống, điều phối hiện trường, rủi ro an ninh/hư hỏng và thẩm quyền tài chính).
3. Thiết kế cấu trúc **Phiếu tóm tắt bàn giao tự động (Handover Summary)** gồm 5 trường thông tin cốt lõi mà chatbot phải trích xuất sẵn từ cuộc hội thoại trước khi chuyển sang bộ phận chuyên trách nhằm đảm bảo SLA 5 - 30 phút.
4. Soạn đoạn chỉ dẫn khối `Giới hạn hoạt động & Chuyển tiếp` trên Google Docs tích hợp 4 `Escalation Triggers` và mẫu `Phiếu tóm tắt bàn giao 5 trường`, sau đó dán vào cửa sổ chat Google Gemini tiêu chuẩn đóng vai thử nghiệm với 01 yêu cầu sự cố kho vận B2B khẩn cấp.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) So sánh định lượng giá trị lô hàng và đặc điểm 2 nhóm xử lý.
  - (2) 4 quy tắc Escalation Triggers chuẩn hóa.
  - (3) Cấu trúc 5 trường của Phiếu tóm tắt bàn giao tự động.
  - (4) Đoạn chỉ dẫn khối Giới hạn & Chuyển tiếp kèm minh chứng đóng vai xuất Phiếu bàn giao tự động trên cửa sổ chat Google Gemini tiêu chuẩn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích sự khác biệt định lượng và định tính giữa nhóm 3 tình (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Rút ra **4 dấu hiệu kích hoạt chuyển tiếp (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế cấu trúc **Phiếu tóm tắt bàn giao tự động (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Soạn đoạn chỉ dẫn khối `Giới hạn hoạt động & Chuyển tiếp` trên Google (20% - 2.0 điểm):**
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

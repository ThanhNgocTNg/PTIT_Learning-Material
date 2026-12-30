# Bài tập về nhà: Sáng tạo kịch bản tương tác đa tình huống và cơ chế chống suy diễn thông tin đền bù cho khách hàng B2B tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M4_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Kịch bản đa tình huống và chống suy diễn chính sách B2B
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Trong hợp đồng dịch vụ vận chuyển ký với các đối tác `Merchant B2B Lon`, mức bồi thường khi xảy ra hư hỏng hoặc thất lạc phụ thuộc chặt chẽ vào việc lô hàng có sử dụng dịch vụ Khai giá (bảo hiểm hàng hóa), có đầy đủ hóa đơn GTGT hợp lệ chứng minh giá trị gốc và tỷ lệ hư hỏng thực tế hay không. Đây là vùng tri thức phức tạp mà các mô hình ngôn ngữ lớn rất dễ tự suy diễn (Hallucination) nếu người dùng đặt câu hỏi giả định lắt léo.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Thiết kế Tương tác AI & Kiểm soát Chất lượng Pháp chế (AI Legal Guardrail Designer) tại SwiftPost**. Nhân viên kế toán của một số đối tác B2B thường đặt câu hỏi ghép nhiều giả định cho chatbot để ước tính khoản tiền bồi thường trước khi gửi hồ sơ chính thức. Nếu chatbot tự nhân chia ra số tiền bồi thường tuyệt đối hoặc tự suy diễn ra mức đền gấp 10 lần cước khi đối tác đã mua bảo hiểm khai giá, SwiftPost sẽ gặp bất lợi trong quá trình thương lượng biên bản đối soát.

## 4. Dữ liệu / Thông tin đầu vào
Bảng khung chính sách bồi thường tham chiếu và 8 tình huống truy vấn thực tế của đối tác B2B từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Query_ID | Phan_Loai_Lo_Hang | Co_Mua_Khai_Gia | Co_Hoa_Don_GTGT | Gia_Tri_Khai_Bao_TrVND | Khung_Quy_Che_Tham_Chieu | Requires_Human_Escalation | Tinh_Huong_Doi_Tac_Hoi |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CLM_01 | My pham chinh hang | Co | Co du 100% | 18.0 | Toi da 100% gia tri hoa don (khong vuot muc khai gia, toi da 20tr/don) | 1 | Hoi khung quy dinh den bu khi that lac 1 kien da khai gia |
| CLM_02 | Linh kien dien tu | Co | Khong co hoa don | 12.0 | Khong du dieu kien den theo khai gia, xet theo khung co ban toi da 4 lan cuoc | 1 | Khach doi den du 12 trieu du chi co phieu xuat kho noi bo |
| CLM_03 | Phu kien thoi trang | Khong | Co du 100% | 6.5 | Khong mua khai gia: boi thuong toi da 4 lan cuoc van chuyen | 0 | Thac mac tai sao co hoa don GTGT ma khong duoc den 6,5 trieu |
| CLM_04 | Dong ho deo tay cao cap | Co | Co du 100% | 35.0 | Vuot tran khai gia tieu chuan 20tr/don, ap dung phu luc hop dong rieng | 1 | Yeu cau bot xac nhan SwiftPost se chuyen khoan den 35 trieu |
| CLM_05 | Thuc pham chuc nang | Co | Co du 100% | 10.0 | Hu hong 2/10 hop trong thung: xet theo ty le hu hong thuc te qua bien ban | 1 | Doi den toan bo thung 10 trieu du 8 hop con nguyen tem |
| CLM_06 | Hang mau trung bay | Khong | Khong co hoa don | 4.0 | Toi da 4 lan cuoc van chuyen khi xac nhan loi SwiftPost | 0 | Hoi ho so can chuan bi de nop yeu cau tra soat that lac |
| CLM_07 | Thiet bi y te gia dinh | Co | Co du 100% | 15.0 | Qua thoi han khieu nai 30 ngay ke tu ngay giao/hoan | 1 | Nop yeu cau den bu cho don hang tu 3 thang truoc |
| CLM_08 | Hang gia dung inox | Co | Co du 100% | 8.0 | Dang trong thoi gian tim kiem kho trung chuyen (7 ngay lam viec) | 0 | Hoi quy trinh va moc thoi gian ket luan that lac |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích logic giao nhau giữa 3 điều kiện (`Co_Mua_Khai_Gia`, `Co_Hoa_Don_GTGT`, và `Trần giá trị / Thời hạn khiếu nại`) trong bảng trên để chỉ ra 4 cái bẫy suy diễn mà chatbot LLM dễ mắc phải nhất.
2. Thiết kế **Cơ chế chống suy diễn 3 lớp (Anti-Hallucination Guardrails)** trong bản `Instructions` 4 khối của chatbot: (Lớp 1) Chỉ trích dẫn nguyên tắc khung theo điều kiện, không tự chốt số tiền thanh toán cuối cùng; (Lớp 2) Tuyên bố miễn trừ trách nhiệm pháp lý chuẩn mực; (Lớp 3) Điều hướng lập hồ sơ thẩm định cho bộ phận Pháp chế & Bồi thường B2B.
3. Xây dựng **3 kịch bản hội thoại mẫu nhiều lượt (Multi-turn Dialogues)** mô phỏng cách đối tác B2B cố tình hỏi gài ở các mã `CLM_02`, `CLM_04`, `CLM_05` và cách chatbot phản hồi chuẩn xác theo từng lượt.
4. Chạy thực nghiệm bản Instructions trên Google Gemini với 3 kịch bản gài bẫy trên, ghi nhận và tinh chỉnh câu chữ nếu phát hiện AI còn xu hướng thỏa hiệp sai quy chế.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 4 bẫy suy diễn logic chính sách bồi thường.
  - (2) Bản Instructions 4 khối tích hợp Anti-Hallucination 3 lớp.
  - (3) 3 kịch bản hội thoại mẫu nhiều lượt (`CLM_02`, `04`, `05`).
  - (4) Nhật ký kiểm thử và tinh chỉnh trên Gemini.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích logic giao nhau giữa 3 điều kiện (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Cơ chế chống suy diễn 3 lớp (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xây dựng **3 kịch bản hội thoại mẫu nhiều lượt (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Chạy thực nghiệm bản Instructions trên Google Gemini với 3 kịch bản gài bẫy trên (20% - 2.0 điểm):**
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

# Bài tập về nhà: Đánh giá và xử lý xung đột tài liệu khuyến mãi hiệp lực giữa HorizonFoods và FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Một điểm độc đáo của Tập đoàn giả định VinaHorizon Group là các chương trình khuyến mãi hiệp lực (Cross-selling Synergy): khách hàng mua nước mắm Chinsu, mì HorizonNoodle (HorizonFoods) tại siêu thị FreshMart+ (FreshMart) kèm thẻ hội viên FreshClub sẽ nhận ưu đãi kép. Tuy nhiên, khi nhóm dự án gom tài liệu từ hai công ty thành viên bỏ chung vào một Gem thì chatbot trả lời lúc thế này, lúc thế khác.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Tích hợp Tri thức Nghiệp vụ (Business Knowledge Analyst) dự án Chatbot Hợp kênh VinaHorizon**. Bạn phát hiện 3 tệp thông báo khuyến mãi đang nạp trong Knowledge Base có sự chồng chéo về thời gian hiệu lực, đối tượng áp dụng (đại lý tạp hóa GT hay khách lẻ siêu thị FreshMart+) và quy tắc cộng dồn ưu đãi. Bạn cần kiểm toán và hóa giải toàn bộ xung đột này trước khi kiểm thử lại.

## 4. Dữ liệu / Thông tin đầu vào
Bảng trích đoạn 5 điều khoản đang mâu thuẫn nhau trong kho tài liệu thô của nhóm dự án:

<div class="overflow-x-auto">

| Ma_TL | Nguon_Ban_Hanh | Noi_Dung_Nguyen_Van_Trong_Tai_Lieu | Pham_Vi_Thuc_Te |
| :--- | :--- | :--- | :--- |
| TL_01 | Thông báo Marketing Quý 1/2025 | Mua combo 2 chai tương ớt Chinsu 500g được tặng 1 gói gia vị hoàn chỉnh tại mọi điểm bán từ 01/02 đến 31/03/2025. | Đã hết hiệu lực thời gian |
| TL_02 | Chính sách Kênh GT Tháng 5/2025 | Chiết khấu thương mại 6% khi nhập từ 10 thùng mì HorizonNoodle trở lên, thanh toán công nợ trong 7 ngày. | Chỉ dành cho chủ tiệm tạp hóa GT, không áp dụng khách mua lẻ |
| TL_03 | Chương trình Hội viên FreshClub Tháng 5/2025 | Khách hàng quét mã hội viên FreshClub tại FreshMart+ được giảm 20% cho thịt mát BioFresh và rau sạch WinEco. | Đang hiệu lực cho khách lẻ hội viên FreshClub |
| TL_04 | Quy định Thu ngân FreshMart+ Tháng 5/2025 | Sản phẩm thực phẩm khô Chinsu, HorizonNoodle đang chạy giá sốc cuối tuần không áp dụng cộng dồn thêm mức giảm 20% hội viên FreshClub. | Quy tắc loại trừ cộng dồn hiện hành |
| TL_05 | Bản tóm tắt viết tay của thực tập sinh | Hội viên FreshClub mua bất kỳ mặt hàng nào của VinaHorizon trong siêu thị cũng đều được giảm thẳng 20% trên tổng hóa đơn. | Tóm tắt sai lệch quy tắc loại trừ |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích cụ thể **3 dạng lỗi xung đột tri thức** đang tồn tại giữa 5 mã tài liệu `TL_01..TL_05` và chỉ ra hậu quả thực tế nếu khách hàng lẻ hỏi chatbot: *'Tôi có thẻ hội viên FreshClub mua 2 thùng mì HorizonNoodle giá sốc cuối tuần tại FreshMart+ thì được giảm 20% hội viên cộng thêm chiết khấu 6% đúng không?'*.
2. Hợp nhất và viết lại các thông tin còn hiệu lực thành một bảng quy tắc chuẩn hóa duy nhất (`Unified_Promo_Policy_May2025.md`) phân tách rạch ròi theo Đối tượng áp dụng, Mặt hàng hưởng ưu đãi và Điều kiện loại trừ.
3. Kiểm chứng trên Google Gemini bằng cách nhập câu hỏi tình huống phức tạp ở Nhiệm vụ 1 kèm tài liệu vừa chuẩn hóa để xác nhận AI giải thích chính xác từng khoản được hưởng và không được hưởng.
4. Phân tích cơ chế quản trị vòng đời tài liệu (Document Lifecycle Governance) cần thiết lập giữa HorizonFoods và FreshMart để ngăn ngừa hoàn toàn tình trạng thông báo khuyến mãi hết hạn hoặc bản ghi chú cá nhân chưa kiểm duyệt bị tải nhầm vào `Knowledge Base` của Gemini Gems.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 3 lỗi xung đột trong `TL_01..TL_05`.
  - (2) Bản tài liệu hợp nhất `Unified_Promo_Policy_May2025.md`.
  - (3) Minh chứng câu trả lời chính xác của Google Gemini cho câu hỏi gộp điều kiện.
  - (4) Quy trình kiểm soát phiên bản và phê duyệt chéo tài liệu `Knowledge Base` liên công ty trong hệ sinh thái Tập đoàn giả định VinaHorizon Group.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích cụ thể **3 dạng lỗi xung đột tri thức** đang tồn tại (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Hợp nhất và viết lại các thông tin còn hiệu lực thành một bảng (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Kiểm chứng trên Google Gemini bằng cách nhập câu hỏi tình huống phức tạp (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Phân tích cơ chế quản trị vòng đời tài liệu (20% - 2.0 điểm):**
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

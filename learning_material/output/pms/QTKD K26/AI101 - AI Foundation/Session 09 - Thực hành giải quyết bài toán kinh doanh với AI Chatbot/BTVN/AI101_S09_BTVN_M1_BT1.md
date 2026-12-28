# Bài tập về nhà: Tiếp nhận bài toán kinh doanh và xác định phạm vi xử lý đa tình huống hội viên FreshClub cho AI Chatbot tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Tiếp nhận bài toán & xác định phạm vi hội viên FreshClub
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Công ty Cổ phần Dịch vụ Thương mại Tổng hợp FreshMart vận hành hơn 3.600 siêu thị FreshMart và cửa hàng tiện lợi FreshMart+ trên toàn quốc, phục vụ hơn 10 triệu khách hàng tham gia chương trình Hội viên FreshClub. Hàng ngày, tổng đài và kênh Zalo OA tiếp nhận lượng lớn thắc mắc về quyền lợi tiết kiệm 20% cho rau sạch WinEco và thịt mát BioFresh, quy tắc tích điểm đổi điểm và cập nhật số điện thoại hội viên.

## 3. Tình huống
Bạn đảm nhận vai trò **Thực tập sinh Phân tích Giải pháp AI Bán lẻ (Retail AI Business Analyst Intern) tại FreshMart**. Ban Quản lý Chương trình Khách hàng Thân thiết WIN muốn triển khai một trợ lý AI giải quyết đồng thời nhiều tình huống nghiệp vụ hội viên trong cùng một cửa sổ hội thoại để giảm 60% cuộc gọi lặp lại về tổng đài. Trước khi cấu hình trên Gemini Gems, bạn cần bóc tách Business Case thực tế để phân định rõ tình huống nào chatbot xử lý tự động khép kín, tình huống nào phải kích hoạt bàn giao nhân sự (`Human_Handover_Triggered = 1`).

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản vận hành hội viên FreshClub trích xuất từ bộ dữ liệu `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Scenario_ID | Store_Format | Business_Scenario | Member_Tier | Invoice_Value_VND | Policy_Lookup_Accuracy_Pct | Human_Handover_Triggered | Rubric_Eval_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_SC_001 | Siêu thị FreshMart | Tra cuu danh muc san pham uu dai 20% hoi vien WIN | WIN_Standard | 320000 | 98.0 | 0 | 9.3 |
| WUBM_SC_003 | FreshMart+ Khu dân cư | Khach vang lai hoi cach dang ky hoi vien WIN tai quay | Khach_Vang_Lai | 185000 | 97.5 | 0 | 9.2 |
| WUBM_SC_012 | Siêu thị FreshMart | Giai thich quy tac tich diem va thoi han su dung diem WIN | FreshClub_VIP | 640000 | 96.8 | 0 | 9.1 |
| WUBM_SC_019 | FreshMart+ Khu dân cư | Quen doc SDT hoi vien luc thanh toan, xin tich diem bu sau 2 ngay | WIN_Standard | 410000 | 95.2 | 0 | 8.9 |
| WUBM_SC_028 | Siêu thị FreshMart | Khieu nai bill 850k mua BioFresh nhung he thong POS khong giam 20% | FreshClub_VIP | 850000 | 94.5 | 1 | 8.8 |
| WUBM_SC_035 | FreshMart+ Khu dân cư | Yeu cau gop diem tu 2 so dien thoai cu va moi cua cung 1 khach | FreshClub_VIP | 0 | 93.0 | 1 | 8.7 |
| WUBM_SC_044 | Siêu thị FreshMart | Phat hien tai khoan WIN bi tru 150.000 diem nghi ngo giao dich la | FreshClub_VIP | 1200000 | 96.0 | 1 | 9.0 |
| WUBM_SC_052 | FreshMart+ Khu dân cư | Hoi uu dai ket hop thanh toan Techcombank tren app WIN | WIN_Standard | 290000 | 95.8 | 0 | 9.0 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích Business Case trên 8 kịch bản mẫu: tách bạch nhóm **5 kịch bản tự động giải đáp hoàn toàn (`Human_Handover_Triggered = 0`)** và nhóm **3 kịch bản bắt buộc chuyển giao nhân sự (`Human_Handover_Triggered = 1`)**, giải thích lý do nghiệp vụ & an toàn hệ thống khiến 3 kịch bản đó không thể xử lý khép kín trên chatbot.
2. Xác định **Mục tiêu kinh doanh, Đối tượng người dùng (3 phân nhóm `Khach_Vang_Lai`, `WIN_Standard`, `FreshClub_VIP`) và Cấu trúc thông tin đầu vào cần thu thập** cho từng nhóm tình huống trước khi khởi tạo chatbot.
3. Phác thảo bản **Instructions khung 4 phần** cho Gem `FreshMart WIN Member Assistant` đảm bảo xử lý liền mạch cả câu hỏi tư vấn đăng ký mới, giải thích quyền lợi 20% BioFresh/WinEco lẫn thu thập mã hóa đơn khi khách báo lỗi POS không giảm giá (`WUBM_SC_028`).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích phạm vi 5 kịch bản tự động hóa và 3 kịch bản bàn giao nhân sự.
  - (2) Đặc tả đối tượng, mục tiêu và dữ liệu đầu vào theo hạng hội viên.
  - (3) Bản phác thảo Instructions 4 phần cho Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích Business Case trên 8 kịch bản mẫu (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xác định **Mục tiêu kinh doanh, Đối tượng người dùng (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Phác thảo bản **Instructions khung 4 phần** cho Gem `FreshMart WIN Member Assistant` đảm (25% - 2.5 điểm):**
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

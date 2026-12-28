# Bài tập về nhà: Chuẩn hóa tài liệu Knowledge Base và thiết lập nguyên tắc phản hồi bám sát nguồn tri thức thu đổi trang sức tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 1 & Lesson 2: Chuẩn hóa Knowledge Base và Grounding Instructions
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Danh mục sản phẩm tại hệ thống cửa hàng Aurelia Jewelry bao phủ nhiều dòng chất liệu khác nhau từ vàng miếng 24K, trang sức vàng ta 24K (999.9), trang sức vàng 18K/14K/10K, trang sức kim cương đến trang sức bạc và hợp kim cao cấp. Mỗi dòng có công thức tính giá trị thu mua và đổi mới hoàn toàn khác nhau (có dòng tính theo % giá trị hóa đơn ban đầu, có dòng tính theo trọng lượng vàng nhân đơn giá niêm yết thời điểm giao dịch trừ tiền công chế tác).

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Kiến trúc Tri thức Bán lẻ (Retail Knowledge Base Architect) tại Aurelia Jewelry**. Khách hàng thường hỏi gộp một giỏ gồm 2 - 3 món trang sức khác dòng trong cùng một lần đổi sang bộ trang sức mới. Nếu tài liệu Knowledge Base không tách bạch rõ cơ sở tính (`Theo % hóa đơn` so với `Theo trọng lượng x giá niêm yết thời điểm`) và Instructions không hướng dẫn cách trình bày tách khoản, Gemini Gems rất dễ cộng gộp sai quy tắc.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tổng hợp quy tắc thu đổi 8 dòng sản phẩm cốt lõi chuẩn hóa từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| KB_Code | Dong_San_Pham_PNJ | Co_So_Tinh_Gia_Thu_Doi | Doi_Sang_Mau_Gia_Tri_Cao_Hon | Thu_Mua_Lai_Tien_Mat | Xu_Ly_Tien_Cong_Che_Tac | Dieu_Kien_Kiem_Dinh | Grounded_In_KB |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| AUR_KB_01 | Trang suc vang 18K/14K/10K (khong kim cuong) <= 48h | Theo % gia tri hoa don goc | 100% gia tri hoa don | 85% (18K) / 80% (10K-14K) | Da bao gom trong % hoa don | Con nguyen tem/ngoai quan, co hoa don dien tu | 1 |
| AUR_KB_02 | Trang suc vang 18K (khong kim cuong) > 48h den 12 thang | Theo % gia tri hoa don goc | 90% gia tri hoa don | 80% gia tri hoa don | Da bao gom trong % hoa don | Kiem tra ngoai quan khong mop gay, du trong luong | 1 |
| AUR_KB_03 | Trang suc vang 10K / 14K > 48h | Theo % gia tri hoa don goc | 85% gia tri hoa don | 75% gia tri hoa don | Da bao gom trong % hoa don | Tra cuu hoa don dien tu tren ERP | 1 |
| AUR_KB_04 | Trang suc vang ta 24K (999.9) Aurelia Jewelry | Theo trong luong vang x Gia mua vao 24K niem yet tai thoi diem | 100% gia tri vang theo gia thoi diem (cong bu chenh lech) | 100% gia tri vang theo gia mua niem yet | Khong hoan lai tien cong che tac ban dau | Can kiem dinh trong luong thuc te tai quay | 1 |
| AUR_KB_05 | Vang mieng / Nhan tron 24K Aurelia Jewelry nguyen vi | Theo bang gia mua vao Vang mieng/Nhan tron niem yet | 100% theo gia mua vao thoi diem | 100% theo gia mua vao thoi diem | Vi bao bi con nguyen ven, khong bong rach | Kiem tra tem chong gia va bao bi ép vỉ | 1 |
| AUR_KB_06 | Trang suc Kim cuong co giay GIA (vien chu 4.5 - < 5.0 ly) | Tach rieng Vo trang suc (theo % vo) + Vien chu GIA (theo % vien) | Vien chu 90% + Vo trang suc 85% | Vien chu 85% + Vo trang suc 80% | Da tinh trong % vo trang suc | Doi chieu ma so laser canh vien trung giay GIA | 1 |
| AUR_KB_07 | Trang suc Bac PNJSilver | Khong ap dung thu mua/doi sang dòng vang | Chi ho tro doi size cung mau trong 48h (100%) | Khong nhan thu mua lai tien mat | Khong ap dung | San pham chua qua su dung, con nguyen nhan mac | 1 |
| AUR_KB_08 | Qua tang my nghe ma vang Aurelia Jewelry Art | San pham qua tang trung bay, khong thu mua theo tuoi vang | Ho tro doi mau cung gia hoac cao hon trong 48h neu con nguyen hop | Khong nhan thu mua lai tien mat | Khong ap dung | Con nguyen hop qua tang, chung nhan va hoa don | 1 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích bảng dữ liệu để chỉ ra **3 cơ chế định giá thu đổi hoàn toàn khác biệt** đang tồn tại song song tại Aurelia Jewelry (Nhóm tính theo % hóa đơn gốc; Nhóm tính theo trọng lượng nhân giá vàng niêm yết thời điểm và trừ tiền công; Nhóm tách đôi Vỏ trang sức + Viên chủ GIA hoặc không thu mua tiền mặt).
2. Soạn thảo một **Tệp tài liệu Knowledge Base chuẩn hóa** (`AUR_Exchange_Policy_2026.md`) tổ chức khoa học theo cấu trúc phân mục, có bảng/danh sách điều kiện rõ ràng và phần *Lưu ý phân biệt cơ sở tính* để nạp vào Gemini Gems.
3. Soạn bản `Instructions 4 khối` tuân thủ nguyên tắc bám sát tài liệu nguồn nguồn (tách bạch từng món khi khách hỏi gộp, không tự suy diễn giá vàng 24K thời điểm), sau đó cấu hình cùng tệp `Knowledge Base` trên `Gem manager` và chạy kiểm thử tình huống giỏ hàng gộp 2 món trang sức trong khung `Preview`.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích 3 cơ chế định giá thu đổi.
  - (2) Nội dung tệp `AUR_Exchange_Policy_2026.md`.
  - (3) Bản `Instructions 4 khối` chuẩn Grounding và nhật ký chạy kiểm thử tình huống giỏ hàng gộp 2 món trên khung `Preview` của Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích bảng dữ liệu để chỉ ra **3 cơ chế định giá thu (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo một **Tệp tài liệu Knowledge Base chuẩn hóa** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn bản `Instructions 4 khối` tuân thủ nguyên tắc bám sát tài liệu nguồn nguồn (25% - 2.5 điểm):**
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

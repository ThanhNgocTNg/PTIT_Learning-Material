# Bài tập về nhà: Khởi tạo cấu hình Gemini Gems và thiết lập chỉ dẫn cơ bản tư vấn thu đổi trang sức vàng 18K tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 1: Xây dựng chatbot với Gemini Gems
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Thương hiệu trang sức giả định Aurelia Jewelry vận hành hơn 400 cửa hàng bán lẻ trang sức trên toàn quốc cùng tổng đài tư vấn đa kênh. Hàng ngày, tư vấn viên tiếp nhận lượng lớn câu hỏi của khách hàng về tỷ lệ thu mua lại và đổi sang mẫu mới đối với nhẫn, dây chuyền, lắc tay vàng 18K trong vòng 48 giờ đầu hoặc sau 48 giờ. Aurelia Jewelry triển khai thử nghiệm trợ lý nội bộ trên nền tảng Google Gemini Gems để chuẩn hóa thông tin tư vấn.

## 3. Tình huống
Bạn đảm nhận vai trò **Thực tập sinh Chuyển đổi Số Bán lẻ (Retail Digital Transformation Intern) tại Aurelia Jewelry**. Nhiều tư vấn viên mới tại cửa hàng chưa quen thao tác khởi tạo một Gem chuyên biệt trên Google Gemini, dẫn đến việc đặt tên Gem mơ hồ, viết Instructions thiếu cấu trúc và quên kiểm thử phản hồi ban đầu trước khi sử dụng. Quản lý đào tạo giao bạn khởi tạo Gem mẫu đầu tiên phục vụ nghiệp vụ tư vấn thu đổi trang sức vàng 18K và kiểm tra phản hồi cơ bản.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số quy định thu đổi trang sức vàng 18K mẫu và dữ liệu kiểm thử tham chiếu từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| TestCase_ID | Dong_San_Pham | Moc_Thoi_Gian_Tu_Ngay_Mua | Ty_Le_Doi_Mau_Moi_Gia_Tri_Cao_Hon_Pct | Ty_Le_Thu_Mua_Lai_Tien_Mat_Pct | Yeu_Cau_Giay_To | Test_Result_Muc_Tieu | Consistency_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| AUR_TC_001 | Trang suc vang 18K khong dinh kim cuong | Trong vong 48 gio | 100 | 85 | Hoa don dien tu Aurelia Jewelry + san pham nguyen ven | PASS | 9.2 |
| AUR_TC_012 | Trang suc vang 18K khong dinh kim cuong | Tu ngay thu 3 den 12 thang | 90 | 80 | Hoa don dien tu Aurelia Jewelry hoac tra cuu SDT he thong | PASS | 9.1 |
| AUR_TC_019 | Trang suc vang 18K khong dinh kim cuong | Tren 12 thang | 85 | 78 | Hoa don dien tu Aurelia Jewelry hoac lich su mua hang | PASS | 9.0 |
| AUR_TC_027 | Trang suc vang Ý 18K che tac tinh xao | Trong vong 48 gio | 100 | 82 | Hoa don dien tu Aurelia Jewelry + khong mop meo, đứt gãy | PASS | 9.3 |
| AUR_TC_034 | Trang suc vang Ý 18K che tac tinh xao | Sau 48 gio | 88 | 76 | Hoa don dien tu Aurelia Jewelry + kiem dinh trong luong tai quay | PASS | 8.9 |
| AUR_TC_041 | Nhan cuoi vang 18K co khac ten rieng | Trong vong 48 gio | 90 | 80 | Da ca nhan hoa khac laser nen khong ap muc 100% | PASS | 9.4 |
| AUR_TC_049 | Trang suc vang 18K mua tai thuong hieu khac | Bat ky thoi diem nao | Khong ap dung | Theo gia vang nguyen lieu thoi diem do | Can do pho quang xac dinh tuoi vang tai cua hang | PASS | 9.1 |
| AUR_TC_056 | Phu kien khoa chot roi bang vang 18K | Bat ky thoi diem nao | 85 | 75 | Kiem tra ky thuat thuc te tai cua hang Aurelia Jewelry | PASS | 8.8 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thực hiện quy trình khởi tạo một trợ lý mới trong trình quản lý **Gemini Gems** (đặt tên Gem chuẩn nghiệp vụ, mô tả mục đích ngắn gọn) và xác định rõ vai trò, giọng điệu thanh lịch - chuẩn xác đặc trưng ngành trang sức cao cấp của Aurelia Jewelry.
2. Soạn thảo bản **Instructions cơ bản gồm 4 phần** (Vai trò & Mục tiêu; Quy trình hỏi làm rõ 3 thông tin gồm dòng vàng 18K, thời điểm mua và nhu cầu đổi mới hay bán lại tiền mặt; Nguyên tắc trích dẫn tỷ lệ % theo bảng quy định; Giới hạn không tự định giá cuối cùng khi chưa kiểm tra ngoại quan tại quầy) và nạp vào ô Instructions của Gem.
3. Chạy kiểm thử phản hồi ban đầu trực tiếp trong khung Preview của Gemini Gems với **3 câu hỏi khách hàng** tương ứng các mã `AUR_TC_001` (đổi mẫu giá trị cao hơn trong 48h), `AUR_TC_041` (nhẫn cưới đã khắc tên riêng muốn đổi trong 48h) và `AUR_TC_049` (vàng 18K mua ngoài thương hiệu Aurelia Jewelry).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Thông tin khởi tạo Tên Gem và Mô tả.
  - (2) Toàn văn bản Instructions nạp vào Gem.
  - (3) Log phản hồi thực tế của Gem trên 3 ca kiểm thử `AUR_TC_001`, `041`, `049` và nhận xét.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thực hiện quy trình khởi tạo một trợ lý mới trong trình quản lý **Gemini Gems** (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo bản **Instructions cơ bản gồm 4 phần** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Chạy kiểm thử phản hồi ban đầu trực tiếp trong khung Preview của Gemini (25% - 2.5 điểm):**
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

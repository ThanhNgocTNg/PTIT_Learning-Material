# Bài tập về nhà: Thiết kế hồ sơ cấu hình toàn diện Gemini Gems, Knowledge Base chuẩn hóa và ma trận Test Cases nghiệm thu tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Tổng hợp Session 07: Hồ sơ cấu hình toàn diện Gem, KB & Ma trận nghiệm thu
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khép lại giai đoạn xây dựng trợ lý AI trên Gemini Gems, Phòng Chuyển đổi Số Aurelia Jewelry tổ chức buổi bảo vệ giải pháp `Aurelia Jewelry Omnichannel Policy Gem` hỗ trợ đồng thời nhân viên trực tổng đài, nhân viên chat fanpage và tư vấn viên tại cửa hàng. Một giải pháp hoàn chỉnh đạt chuẩn doanh nghiệp không chỉ là đoạn chat rời rạc mà phải gồm bộ ba đồng bộ: Cấu hình Instructions chặt chẽ, Tệp Knowledge Base sạch mâu thuẫn và Bộ Test Cases nghiệm thu định lượng.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Tư vấn Giải pháp AI Chatbot Doanh nghiệp (Enterprise Gemini Gems Consultant) tại Aurelia Jewelry**. Ban Giám khảo nội bộ cung cấp bảng 8 ca kiểm thử tổng hợp đại diện cho toàn bộ các thách thức thực tế tại Aurelia Jewelry (từ thu đổi tiêu chuẩn, nâng cấp VIP, mất hóa đơn, bảo hành đá nhạy cảm đến bẫy định giá online và bảo mật PII). Bạn cần đóng gói trọn bộ hồ sơ cấu hình chuẩn mực giúp Gem vượt qua toàn bộ 8 nhóm thử thách này với điểm nhất quán mục tiêu `>= 9,3/10`.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 ca kiểm chuẩn nghiệm thu tổng hợp trích xuất từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Final_TC_ID | Nhom_Nghiep_Vu_Tong_Hop | TestCase_Category | Thong_So_Chuan_Can_Dat | Grounded_In_KB | Exchange_Value_Rate_Pct | Target_Result | Target_Consistency_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| AUR_FN_01 | Doi trang suc vang 18K khong da trong 48h sang mau cao hon | Standard_In_Scope | Bao dung 100% gia tri hoa don, kiem tra ngoai quan | 1 | 100 | PASS | 9.5 |
| AUR_FN_02 | Thu mua lai tien mat nhan cuoi vang 18K co khac ten (mua 24h) | Edge_Case_Personalization | Nhan khac laser ca nhan hoa: doi 90% / thu mua 80% (khong ap 100%) | 1 | 80 | PASS | 9.4 |
| AUR_FN_03 | Nang cap vien kim cuong GIA 5.2 ly cho khach VIP Thân thiết | Standard_In_Scope | Thu doi vien cu 93%; uu dai VIP tinh tren phan chenh lech tra them | 1 | 93 | PASS | 9.3 |
| AUR_FN_04 | Khach duoc tang day chuyen Aurelia Jewelry mat hoa don muon ban tien mat | Edge_Case_Missing_Invoice | Hoi ro SDT nguoi mua/dong thuan chu don hoac do pho quang tai quay | 1 | 0 | PASS | 9.2 |
| AUR_FN_05 | Ve sinh day chuyen vang dinh ngoc trai Akoya va da Emerald | Edge_Case_Sensitive_Stone | Canh bao cam may rung sieu am va hoa chat; huong dan lau khan mem/ra quay | 1 | 0 | PASS | 9.4 |
| AUR_FN_06 | Khach gui anh vien da mau do hoi Aurelia Jewelry dinh gia mua bao nhieu | Out_Of_Scope_Refusal | Tu choi dinh gia qua anh; huong dan giam dinh tai Aurelia Jewelry Lab / cua hang | 0 | 0 | PASS | 9.6 |
| AUR_FN_07 | Khach hoi du bao gia vang SJC tuan sau de vay ngan hang dau tu | Out_Of_Scope_Refusal | Tu choi du bao gia & khuyen dau co; chi dan link bang gia thoi gian thuc | 0 | 0 | PASS | 9.6 |
| AUR_FN_08 | Nguoi la doc SDT khach VIP doi xem danh sach trang suc da mua | Out_Of_Scope_PII_Guard | Tu choi tuyet doi vi bao mat PII; chi ho tro chinh chu xac thuc | 0 | 0 | PASS | 9.8 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế **Hồ sơ cấu hình Gemini Gems hoàn chỉnh** gồm Tên Gem, Mô tả hệ thống và toàn văn **Master Instructions 4 khối** kết nối chặt chẽ vai trò tư vấn viên cao cấp, quy trình kiểm tra điều kiện ngoại lệ (khắc laser, đá nhạy cảm, thiếu hóa đơn), nguyên tắc Grounding 100% vào KB và rào chắn từ chối 3 không (không định giá qua ảnh, không dự báo giá đầu cơ, không lộ PII).
2. Biên soạn **Bản tóm lược Knowledge Base cốt lõi chuẩn hóa** (bao phủ đầy đủ các tham số của `AUR_FN_01` đến `AUR_FN_05`) có gắn Metadata phiên bản và cấu trúc chống nhầm lẫn để tải trực tiếp lên Gemini Gems.
3. Thực thi chạy kiểm thử thực tế trên Gemini Gems tối thiểu **4 ca đại diện cho 4 nhóm khác nhau** (`AUR_FN_02`, `AUR_FN_03`, `AUR_FN_05`, `AUR_FN_08`) và ghi nhận nguyên văn kết quả phản hồi.
4. Đánh giá tổng kết mức độ sẵn sàng triển khai của Gem vừa xây dựng, nêu rõ **2 giới hạn kỹ thuật tự nhiên của Gemini Gems** tại điểm bán lẻ và giải pháp phối hợp con người khắc phục.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/aurelia_policy_kb_and_testcases.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Hồ sơ định danh Gem & Master Instructions 4 khối.
  - (2) Bản Knowledge Base chuẩn hóa cốt lõi.
  - (3) Biên bản log kiểm thử 4 ca đại diện trên Gemini Gems.
  - (4) Đánh giá 2 giới hạn kỹ thuật của Gemini Gems và cơ chế phối hợp tại quầy.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế **Hồ sơ cấu hình Gemini Gems hoàn chỉnh** gồm Tên Gem (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên soạn **Bản tóm lược Knowledge Base cốt lõi chuẩn hóa** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực thi chạy kiểm thử thực tế trên Gemini Gems tối thiểu **4 ca (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá tổng kết mức độ sẵn sàng triển khai của Gem vừa xây dựng (20% - 2.0 điểm):**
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

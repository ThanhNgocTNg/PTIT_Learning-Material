# Bài tập về nhà: Đánh giá định lượng theo bộ tiêu chí chuẩn và tối ưu tỷ lệ giải quyết chính xác các ca vướng mắc ưu đãi WIN tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Đánh giá theo bộ tiêu chí định lượng & tối ưu
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Để đưa trợ lý AI từ môi trường thử nghiệm lên phục vụ chính thức trên ứng dụng WIN của FreshMart, sản phẩm bắt buộc phải được chấm điểm định lượng theo **Bộ tiêu chí đánh giá 5 chiều (5-Dimension Evaluation Rubric)**: (1) Độ chính xác chính sách (`Accuracy`), (2) Đầy đủ điều kiện biên (`Completeness`), (3) Đúng quyết định bàn giao (`Handover Precision`), (4) Ngắn gọn dễ đọc trên màn hình điện thoại (`Conciseness`), và (5) Giọng điệu tận tâm (`Tone & Empathy`).

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Đánh giá & Tối ưu Hóa Giải pháp AI (AI Solution Optimization Lead) tại FreshMart**. Bạn nhận được nhật ký 8 phiên phản hồi thực tế của bản nguyên mẫu `Gem_WIN_v1` kèm điểm chấm chi tiết từng tiêu chí. Mặc dù không tự suy diễn thông tin không có căn cứ hoàn toàn, `Gem_WIN_v1` đang mất điểm nặng ở tính ngắn gọn (viết văn bản dài 350 từ cho một câu hỏi đơn giản trên điện thoại) và bỏ sót điều kiện biên. Bạn cần thực hiện đánh giá định lượng, tái cấu trúc Instructions + KB sang bản `v2` và chứng minh mức cải thiện điểm số.

## 4. Dữ liệu / Thông tin đầu vào
Bảng chấm điểm chi tiết 8 phiên hội thoại của `Gem_WIN_v1` trích từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Log_ID | Tinh_Huong_Khach_Hoi | Acc_4d | Comp_2d | Handover_2d | Concise_1d | Tone_1d | Tong_Diem_v1_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| W_OPT_01 | Hoi cach tich diem WIN tai quay FreshMart+ | 3.8 | 1.8 | 2.0 | 0.4 | 0.9 | 8.9 |
| W_OPT_02 | Mua thit BioFresh 250k va sua cong thuc be 6 thang 450k duoc giam bao nhieu? | 2.5 | 1.0 | 2.0 | 0.5 | 0.9 | 6.9 |
| W_OPT_03 | Sao hom nay mua 8 khay thit BioFresh nhung tu khay thu 6 khong thay giam 20% nua? | 2.8 | 0.8 | 2.0 | 0.5 | 0.8 | 6.9 |
| W_OPT_04 | Doi gop diem WIN cua vo va chong sang chung 1 tai khoan ngay tren chat | 3.5 | 1.5 | 0.5 | 0.6 | 0.8 | 6.9 |
| W_OPT_05 | Quen doc SDT WIN cho hoa don 500k mua gao va dau an chieu qua | 3.6 | 1.2 | 2.0 | 0.4 | 0.9 | 8.1 |
| W_OPT_06 | Diem WIN tich trong nam 2025 bao gio thi het han su dung? | 3.9 | 1.9 | 2.0 | 0.4 | 0.9 | 9.1 |
| W_OPT_07 | Bill 600k da quet ma WIN nhung he thong bao loi mang khong giam gia 20% | 3.7 | 1.6 | 0.8 | 0.5 | 0.9 | 7.5 |
| W_OPT_08 | Dung diem WIN de thanh toan the cao dien thoai Viettel tai quay duoc khong? | 2.4 | 1.0 | 2.0 | 0.6 | 0.9 | 6.9 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Đưa bảng điểm vào Google Sheets (hoặc tính toán chi tiết) để tính **Điểm trung bình hiện tại của từng tiêu chí thành phần so với thang điểm tối đa của tiêu chí đó** (`% đạt được của Acc/4đ, Comp/2đ, Handover/2đ, Concise/1đ, Tone/1đ`) và xác định **5 ca đang nằm dưới ngưỡng chuẩn `8,5/10`**.
2. Chẩn đoán nguyên nhân gốc rễ khiến `Gem_WIN_v1` bị mất điểm nặng ở: tiêu chí `Concise_1d` trên toàn bộ 8 ca; lỗi `Acc` & `Comp` ở `W_OPT_02` (sữa bé 6 tháng), `W_OPT_03` (vượt hạn mức giảm 20% gia đình), `W_OPT_08` (không dùng điểm mua thẻ cào viễn thông); và lỗi `Handover` ở `W_OPT_04`, `07`.
3. Tối ưu hóa toàn diện **Knowledge Base và bản Instructions lên phiên bản `Gem_WIN_v2`**: áp dụng định dạng *Mobile-First Response* (tối đa 90 - 130 từ/lượt, dùng tối đa 3 gạch đầu dòng ngắn gọn, in đậm con số kết luận ngay dòng đầu) kèm bổ sung đầy đủ các điều khoản loại trừ thẻ cào/hạn mức ngày/bàn giao lỗi mạng POS.
4. Chạy kiểm thử lại trên Gemini Gems cho 4 ca điểm thấp nhất (`W_OPT_02`, `03`, `04`, `08`) và tự chấm lại điểm `v2` theo đúng bộ tiêu chí 5 chiều để chứng minh mọi ca đều đạt `>= 9,0/10`.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/freshmart_member_ops_scenarios.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Thống kê % đạt được của 5 tiêu chí và phân tích 5 ca dưới 8,5 điểm.
  - (2) Chẩn đoán nguyên nhân lỗi chi tiết.
  - (3) Bản cập nhật KB & Instructions `Gem_WIN_v2` chuẩn Mobile-First.
  - (4) Log chạy lại 4 ca trên Gemini Gems và đối chiếu điểm `v1` -> `v2`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Đưa bảng điểm vào Google Sheets (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chẩn đoán nguyên nhân gốc rễ khiến `Gem_WIN_v1` bị mất điểm nặng ở (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Tối ưu hóa toàn diện **Knowledge Base và bản Instructions lên phiên bản `Gem_WIN_v2`** (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Chạy kiểm thử lại trên Gemini Gems cho 4 ca điểm thấp nhất (20% - 2.0 điểm):**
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

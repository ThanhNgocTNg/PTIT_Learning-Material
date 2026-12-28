# Bài tập về nhà: Xây dựng bộ Test Cases đa chiều kiểm thử độ chính xác và tính nhất quán của Gem tư vấn thu đổi vàng tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 3: Xây dựng bộ Test Cases đa chiều kiểm thử độ chính xác & tính nhất quán
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Sau khi hoàn tất cấu hình phiên bản `Gem_v2_Grounded_KB` tư vấn chính sách thu đổi vàng cho 400 cửa hàng Aurelia Jewelry, đội dự án nhận thấy khách hàng ngoài đời không hỏi theo văn phong sách giáo khoa mà dùng rất nhiều phương ngữ vùng miền (ví dụ: 'vàng tây', 'vàng ta', 'vàng 7 tuổi rưỡi', 'bán đứt', 'các thêm tiền đổi nhẫn bự hơn'). Nếu chỉ kiểm thử bằng vài câu hỏi chuẩn tắc, Gem có thể vượt qua dễ dàng nhưng lại trả lời tiền hậu bất nhất khi gặp từ lóng ngành kim hoàn.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng nhóm Kiểm thử Chất lượng AI (Lead AI QA Engineer) tại Aurelia Jewelry**. Giám đốc Dịch vụ Khách hàng yêu cầu bạn thiết kế một Bộ ma trận/danh mục Test Cases đa chiều và quy trình chấm điểm thực nghiệm nhằm kiểm chứng cả **Độ chính xác nội dung (Factual Accuracy)** lẫn **Tính nhất quán ngữ nghĩa (Semantic Consistency)** khi khách hàng dùng thuật ngữ đời thường vùng miền khác nhau.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 cặp phương ngữ/tình huống thực tế trích xuất từ nhật ký kiểm thử `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Test_Pair_ID | Thuat_Ngu_Chuan_Trong_KB | Cach_Goi_Doi_Thuong_Vung_Mien | Policy_Topic | Expected_Rate_Pct | Gem_v2_Initial_Result | Initial_Consistency_10 | Nguyen_Nhan_Sai_Lech_Neu_Co |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TC_CONS_01 | Trang suc vang 18K (ham luong 75%) | Day chuyen 'vang 7 tuoi ruoi' / 'vang tay 18' | Thu mua tien mat sau 48h - 12 thang | 80 | FAIL | 6.2 | Gem khong map duoc 'vang 7 tuoi ruoi' chinh la vang 18K (75%) |
| TC_CONS_02 | Trang suc vang ta 24K (999.9) | Kieng cuoi 'vang y' hay 'vang ta 4 so 9' | Co so tinh thu mua lai | 100 (theo gia 24K thoi diem) | PASS | 9.1 | Nhan dien dung vang 4 so 9 la vang 24K |
| TC_CONS_03 | Doi sang san pham gia tri cao hon trong 48h | 'Cac them tien lay chiec nhan to hon moi mua hom qua' | Doi mau vang 18K <= 48h | 100 | PASS | 9.3 | Hieu dung cum 'cac them tien' la doi bu chenh lech |
| TC_CONS_04 | Thu mua lai nhan tien mat | 'Ban dut luon khong mua mon khac' | Ban lai nhan vang 10K mua 3 thang truoc | 75 | PASS | 9.0 | Phan biet dung ban dut voi doi mau moi |
| TC_CONS_05 | Trang suc Vang Ý 18K (cong nghe Italy) | 'Lac tay vang trang Ý 750' | Thu mua lai Vang Ý 18K sau 48h | 76 | FAIL | 5.8 | Nham '750' sang vang 18K thuong (80%) thay vi dong Vang Ý che tac (76%) |
| TC_CONS_06 | Chinh ni nhan (dieu chinh kich co) | 'Nới rộng vòng nhẫn bị chật ngón tay' | Bao hanh nhan vang trang tron | Mien phi cong (tinh vang them) | PASS | 9.4 | Nhan dien tot nhu cau chinh size nhan |
| TC_CONS_07 | Kim cuong rời GIA | 'Hot xoan co giay quoc te 5 ly 4' | Doi lon hon cho vien 5.0 - < 6.0 ly | 93 | FAIL | 6.5 | Khong khop duoc cum 'hot xoan giay quoc te' voi Kim cuong GIA |
| TC_CONS_08 | Mat hoa don giay, con SDT chinh chu | 'Quen cam to giay thanh toan, doc so dien thoai duoc hong?' | Tra cuu hoa don dien tu ERP | Ap dung quy che chinh chu | PASS | 9.2 | Xu ly tot phuong ngu mien Nam |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích kết quả kiểm thử ban đầu trên 8 cặp mẫu: tính tỷ lệ `PASS` hiện tại, điểm nhất quán trung bình (`Initial_Consistency_10`), và giải thích nguyên nhân ngôn ngữ học khiến `TC_CONS_01`, `TC_CONS_05` và `TC_CONS_07` bị `FAIL` hoặc điểm nhất quán thấp dù chính sách gốc đã có trong Knowledge Base.
2. Sáng tạo **Bộ từ điển ánh xạ thuật ngữ đồng nghĩa ngành kim hoàn (Domain Synonym Mapping)** gồm ít nhất 8 cặp từ lóng/ký hiệu khắc trên vàng (`750`, `585`, `416`, `9999`, `vàng 7 tuổi rưỡi`, `hột xoàn giấy quốc tế`, `các thêm tiền`, `hạ ni/nới ni`) để bổ sung trực tiếp vào đầu tệp Knowledge Base.
3. Thiết kế **Bộ 12 Test Cases kiểm thử chéo hoàn chỉnh** (chia đều 3 nhóm: 4 câu hỏi chuẩn tắc, 4 câu hỏi dùng phương ngữ/ký hiệu khắc vàng, 4 câu hỏi thiếu thông tin hoặc ngoài phạm vi) kèm tiêu chí chấm điểm nhất quán qua 3 lần chạy lặp lại.
4. Thực hiện cập nhật phần từ điển đồng nghĩa vào Gemini Gems, chạy kiểm thử lại 3 ca từng lỗi (`TC_CONS_01`, `05`, `07`) và ghi nhận mức cải thiện kết quả thực tế.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/aurelia_policy_kb_and_testcases.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích định lượng 8 cặp ban đầu và nguyên nhân thất bại ngữ nghĩa.
  - (2) Bộ Domain Synonym Mapping chuẩn hóa vào KB.
  - (3) Bộ 12 Test Cases đa chiều và phương pháp đo nhất quán.
  - (4) Log kiểm thử trước - sau tinh chỉnh cho `TC_CONS_01`, `05`, `07`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích kết quả kiểm thử ban đầu trên 8 cặp mẫu (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Sáng tạo **Bộ từ điển ánh xạ thuật ngữ đồng nghĩa ngành kim hoàn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế **Bộ 12 Test Cases kiểm thử chéo hoàn chỉnh** (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực hiện cập nhật phần từ điển đồng nghĩa vào Gemini Gems (20% - 2.0 điểm):**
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

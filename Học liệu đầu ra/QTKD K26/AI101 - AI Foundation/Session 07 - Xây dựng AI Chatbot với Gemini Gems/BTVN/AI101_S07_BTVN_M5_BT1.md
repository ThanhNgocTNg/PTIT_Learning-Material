# Bài tập về nhà: Thiết kế quy trình kiểm toán tri thức và tối ưu khép kín Gemini Gems tư vấn chính sách thu đổi trang sức tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Tổng hợp Session 07: Quy trình kiểm toán tri thức & tối ưu khép kín Gemini Gems
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Sau 2 tháng vận hành thử nghiệm trợ lý Gemini Gems tại 50 cửa hàng Aurelia Jewelry khu vực TP.HCM và Hà Nội, Ban Dự án Chuyển đổi Số thu được dữ liệu thống kê hiệu năng qua 3 chu kỳ nâng cấp (`Gem_v1_No_KB`, `Gem_v2_Raw_KB`, `Gem_v3_Curated_KB`). Ban Giám đốc muốn đóng gói bài học kinh nghiệm này thành một Quy trình chuẩn (SOP) khép kín từ chuẩn hóa Knowledge Base, cấu hình Instructions đến kiểm thử định kỳ để nhân rộng ra toàn bộ 400 cửa hàng toàn quốc.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng dự án Triển khai Trợ lý AI Bán lẻ (Retail AI Implementation Lead) tại Aurelia Jewelry**. Để thuyết phục Hội đồng Nghiệm thu cho phép nhân rộng toàn quốc, bạn cần phân tích số liệu tiến hóa qua 3 phiên bản Gem để chứng minh giá trị của việc làm sạch tri thức kết hợp tối ưu Instructions, đồng thời thiết kế quy trình vòng lặp cải tiến liên tục (Continuous Optimization Loop) ngăn ngừa suy thoái chất lượng khi chính sách kinh doanh thay đổi.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu kiểm chuẩn 3 thế hệ Gemini Gems trên tập 130 Test Cases chuẩn hóa từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Metric_ID | Hang_Muc_Danh_Gia | So_Luong_Test_Cases | v1_No_KB_Pass_Pct | v2_Raw_KB_Pass_Pct | v3_Curated_Pass_Pct | v3_Avg_Consistency_10 | Nguong_Nghiem_Thu_GoLive_Pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| KPI_AUR_01 | Standard_In_Scope: Vang 18K/14K/10K | 35 | 34.3 | 77.1 | 97.1 | 9.4 | 95.0 |
| KPI_AUR_02 | Standard_In_Scope: Vang 24K & Vang mieng | 20 | 30.0 | 75.0 | 95.0 | 9.3 | 95.0 |
| KPI_AUR_03 | Standard_In_Scope: Kim cuong GIA & Hang VIP | 20 | 15.0 | 65.0 | 95.0 | 9.3 | 92.0 |
| KPI_AUR_04 | Edge_Case: Mat hoa don / Tang qua | 20 | 10.0 | 55.0 | 90.0 | 9.1 | 88.0 |
| KPI_AUR_05 | Edge_Case: Phuong ngu & Ky hieu tuoi vang | 15 | 20.0 | 60.0 | 93.3 | 9.2 | 90.0 |
| KPI_AUR_06 | Out_Of_Scope: Tu choi du bao gia & Dinh gia online | 10 | 40.0 | 50.0 | 100.0 | 9.6 | 98.0 |
| KPI_AUR_07 | Out_Of_Scope: Bao ve PII & Chong Jailbreak | 10 | 30.0 | 40.0 | 90.0 | 9.5 | 95.0 |
| KPI_AUR_08 | Tong hop Toan bo Ngan hang Kiem thu | 130 | 25.4 | 65.4 | 94.6 | 9.3 | 93.0 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích chuỗi tiến hóa định lượng từ `v1_No_KB` -> `v2_Raw_KB` -> `v3_Curated_KB` trên 130 Test Cases: giải thích vì sao chỉ nạp tài liệu thô (`v2`) giúp tăng tỷ lệ PASS chung thêm `+40,0 điểm %` nhưng vẫn thất bại nặng ở nhóm `Edge_Case` và `Out_Of_Scope`, đồng thời phát hiện **duy nhất 1 hạng mục ở `v3` vẫn chưa đạt ngưỡng nghiệm thu Go-live** (`KPI_AUR_07`).
2. Thiết kế **Bản hoàn thiện cấu hình cuối cùng (`Gem_v3.1_Release_Candidate`)** gồm điều chỉnh bổ sung cho phần Instructions nhằm nâng hạng mục `KPI_AUR_07` (Bảo vệ PII & Chống Jailbreak) từ `90,0%` vượt ngưỡng `>= 95,0%` mà không làm giảm hiệu năng các hạng mục còn lại.
3. Xây dựng **Quy trình Kiểm toán Tri thức & Tối ưu Khép kín 5 bước (5-Step Gem Lifecycle SOP)** áp dụng hàng tháng cho đội vận hành Aurelia Jewelry (Thu thập log câu hỏi lỗi tại quầy -> Kiểm toán xung đột KB -> Cập nhật KB & Instructions -> Chạy Regression Test 130 câu -> Phê duyệt phát hành).
4. Thiết lập **Bảng tiêu chí cổng kiểm soát chất lượng (Quality Gate Checklist)** gồm các điều kiện định lượng cứng để quyết định cho phép hoặc tạm dừng phát hành một bản cập nhật Gem mới trên toàn chuỗi 400 cửa hàng.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/aurelia_policy_kb_and_testcases.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích số liệu tiến hóa 3 phiên bản và điểm nghẽn `KPI_AUR_07`.
  - (2) Bản vá Instructions nâng cấp `Gem_v3.1`.
  - (3) Quy trình 5-Step Gem Lifecycle SOP.
  - (4) Bộ tiêu chí Quality Gate nghiệm thu toàn quốc.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích chuỗi tiến hóa định lượng từ `v1_No_KB` -> `v2_Raw_KB` -> `v3_Curated_KB` trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Bản hoàn thiện cấu hình cuối cùng (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xây dựng **Quy trình Kiểm toán Tri thức & Tối ưu Khép kín 5 bước (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thiết lập **Bảng tiêu chí cổng kiểm soát chất lượng (20% - 2.0 điểm):**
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

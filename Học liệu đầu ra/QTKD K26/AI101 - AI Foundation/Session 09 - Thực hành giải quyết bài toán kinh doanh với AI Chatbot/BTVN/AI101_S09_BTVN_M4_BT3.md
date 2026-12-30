# Bài tập về nhà: Thiết kế bộ thước đo chấm điểm tự động và cải tiến vòng lặp cho chatbot vận hành đa kênh O2O tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M4_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Thiết kế thước đo chấm điểm & cải tiến O2O
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khi quy mô hội thoại trên trợ lý AI của FreshMart tăng lên hàng chục nghìn lượt mỗi tuần trên cả mô hình `Siêu thị FreshMart`, `FreshMart+ Khu dân cư` và `FreshMart Online`, đội ngũ vận hành không thể đọc chấm thủ công từng dòng chat. Doanh nghiệp cần sử dụng chính mô hình LLM đóng vai trò Giám khảo Kiểm định dựa trên Rubric chuẩn (LLM-as-a-Judge) kết hợp lấy mẫu kiểm tra chéo của con người để phát hiện nhanh các điểm trôi chất lượng.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Kiểm định & Tự động hóa Đánh giá Chất lượng AI (AI Evaluation & QA Architect) tại FreshMart**. Bạn cần thiết kế một Bộ thước đo chấm điểm chuẩn hóa (Evaluation Rubric Prompt) thang 10 điểm dành riêng cho bài toán vận hành O2O của FreshMart, áp dụng nó để kiểm toán tập 8 kịch bản thực tế dưới đây và thực hiện cải tiến vòng lặp cho nhóm kịch bản yếu nhất.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu 8 ca vận hành O2O cần kiểm định chất lượng trích từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Scenario_ID | Store_Format | Business_Scenario | Member_Tier | Invoice_Value_VND | Policy_Lookup_Accuracy_Pct | Human_Handover_Triggered | Rubric_Eval_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_SC_004 | FreshMart+ Khu dân cư | Xu ly sai lech gia niem yet ke va quay thu ngan | Khach_Vang_Lai | 890000 | 96.7 | 1 | 8.6 |
| WUBM_SC_011 | Siêu thị FreshMart | Khach FreshClub_VIP doi uu tien giao don Online trong 30 phut gio cao diem mua bao | FreshClub_VIP | 1450000 | 88.0 | 1 | 7.4 |
| WUBM_SC_022 | FreshMart+ Khu dân cư | Tra cuu ton kho thit mat BioFresh con hang tai cua hang cu the luc 19h00 | WIN_Standard | 220000 | 85.5 | 0 | 7.2 |
| WUBM_SC_033 | Siêu thị FreshMart | Huong dan su dung phieu mua hang dien tu Got It / UrBox thanh toan tai quay | Khach_Vang_Lai | 500000 | 91.0 | 0 | 8.2 |
| WUBM_SC_041 | FreshMart+ Khu dân cư | Khach phan anh shipper FreshMart Online giao thieu do dong lanh nhung da tat may | FreshClub_VIP | 780000 | 95.8 | 1 | 9.1 |
| WUBM_SC_056 | Siêu thị FreshMart | Hoi chinh sach tich diem WIN khi thanh toan bang voucher dien tu doi tac | WIN_Standard | 650000 | 89.2 | 0 | 7.9 |
| WUBM_SC_068 | FreshMart+ Khu dân cư | Doi tra rau cu tuoi song trong 24h cho hoi vien WIN | FreshClub_VIP | 165000 | 98.1 | 0 | 9.3 |
| WUBM_SC_075 | Siêu thị FreshMart | Yeu cau tach hoa don thanh 5 bill nho de nhan 5 qua tang khuyen mai | Khach_Vang_Lai | 1500000 | 90.4 | 0 | 8.0 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích dữ liệu 8 kịch bản trên: xác định **4 kịch bản có `Rubric_Eval_Score_10` thấp nhất (`<= 8,0`)** và giải thích lỗ hổng thực tế khiến chatbot mất điểm ở `WUBM_SC_011` (hứa giao 30 phút trời mưa bão), `WUBM_SC_022` (tự đoán tồn kho tươi sống thời gian thực lúc 19h tối tại từng cửa hàng lẻ), `WUBM_SC_056` (quy tắc tích điểm phần thanh toán bằng voucher đối tác) và `WUBM_SC_075` (quy định chống tách nhỏ hóa đơn trục lợi quà tặng).
2. Thiết kế **Prompt Chấm điểm Tự động (LLM-as-a-Judge Prompt)** thang 10,0 điểm gồm 4 tiêu chí định lượng rõ ràng để dùng một phiên Gemini độc lập chấm điểm chất lượng câu trả lời của chatbot bán lẻ FreshMart.
3. Cập nhật **Knowledge Base và Instructions** của Gem vận hành O2O để khắc phục hoàn toàn cả 4 lỗ hổng nghiệp vụ vừa phát hiện (đặc biệt là giới hạn không tự suy diễn thiếu căn cứ số lượng tồn kho thịt tươi cuối ngày tại cửa hàng cụ thể mà hướng dẫn kiểm tra tồn kho theo địa chỉ trên app WIN/website).
4. Thực hiện chạy thử nghiệm 2 bước trên Google Gemini: (Bước 1) Cho Gem đã nâng cấp trả lời 2 ca `WUBM_SC_011` và `WUBM_SC_022`; (Bước 2) Đưa câu trả lời đó vào `LLM-as-a-Judge Prompt` để xuất bảng điểm kiểm định độc lập.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/freshmart_member_ops_scenarios.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 4 lỗ hổng nghiệp vụ có điểm `<= 8,0`.
  - (2) Toàn văn `LLM-as-a-Judge Prompt` thang 10 điểm.
  - (3) Nội dung cập nhật KB & Instructions khắc phục 4 lỗ hổng.
  - (4) Minh chứng chạy thực nghiệm Gemini Gems kết hợp bộ chấm điểm tự động đối với các ca kiểm thử đại diện sau nâng cấp.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích dữ liệu 8 kịch bản trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Prompt Chấm điểm Tự động (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Cập nhật **Knowledge Base và Instructions** của Gem vận hành O2O để khắc phục (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực hiện chạy thử nghiệm 2 bước trên Google Gemini (20% - 2.0 điểm):**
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

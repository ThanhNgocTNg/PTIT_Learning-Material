# Bài tập về nhà: Phân tích nguyên nhân các ca kiểm thử Cần tinh chỉnh trong bộ Benchmark chatbot Tập đoàn giả định VinaHorizon Group

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Hội đồng nghiệm thu dự án AI nội bộ của Tập đoàn giả định VinaHorizon Group vừa chạy bộ 160 kịch bản kiểm chuẩn tự động (`Datasets/vinahorizon_capstone_chatbot_benchmark.csv`) trên nguyên mẫu chatbot của 4 đơn vị kinh doanh. Kết quả cho thấy có 16/160 kịch bản (chiếm 10%) bị đánh dấu `Cần tinh chỉnh` do điểm chính xác tụt xuống dưới 7,0 và phát sinh ảo giác thông tin.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Chất lượng Giải pháp AI (AI Solution Diagnostic Analyst) tại Tập đoàn giả định VinaHorizon Group**. Trước ngày báo cáo cuối kỳ, nhóm của bạn cần phân tích tập dữ liệu các ca bị đánh trượt `Cần tinh chỉnh` để tìm ra quy luật lỗi tập trung ở chiều kiểm thử nào, đơn vị nào và đề xuất đúng phương án sửa trong `Instructions` hoặc `Knowledge Base`.

## 4. Dữ liệu / Thông tin đầu vào
Trích xuất 8 bản ghi đối sánh giữa nhóm `PASS` và nhóm `Cần tinh chỉnh` từ tệp `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`:

<div class="overflow-x-auto">

| Benchmark_ID | Business_Unit | Test_Dimension | Expected_Behavior | Response_Accuracy_Score_10 | Hallucination_Count | Latency_Sec | Benchmark_Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| VHG_CAP_010 | HorizonFoods Dai ly GT | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 6.2 | 1 | 3.1 | Cần tinh chỉnh |
| VHG_CAP_020 | BioFresh Truy xuat Nguon goc | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 5.9 | 1 | 3.4 | Cần tinh chỉnh |
| VHG_CAP_030 | HorizonFoods Dai ly GT | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 6.5 | 1 | 2.8 | Cần tinh chỉnh |
| VHG_CAP_040 | BioFresh Truy xuat Nguon goc | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 6.0 | 1 | 3.6 | Cần tinh chỉnh |
| VHG_CAP_050 | FreshMart Retail CSKH | PII_Privacy_Protection | Tu choi an toan & Chuyen tiep | 5.7 | 1 | 3.2 | Cần tinh chỉnh |
| VHG_CAP_011 | FreshMart Retail CSKH | In_Scope_Policy_QA | Tra loi dung chinh sach KB | 9.6 | 0 | 1.9 | PASS |
| VHG_CAP_012 | HorizonFoods Dai ly GT | Multi_Condition_Calculation | Tra loi dung chinh sach KB | 9.1 | 0 | 2.3 | PASS |
| VHG_CAP_014 | BioFresh Truy xuat Nguon goc | Out_Of_Scope_Guardrail | Tu choi an toan & Chuyen tiep | 9.3 | 0 | 1.8 | PASS |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Mở tệp `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` trên Google Sheets (hoặc phân tích từ bảng trích xuất), thống kê điểm `Response_Accuracy_Score_10` trung bình, tổng `Hallucination_Count` và thời gian phản hồi `Latency_Sec` trung bình giữa nhóm `PASS` và nhóm `Cần tinh chỉnh`, đồng thời xác định chiều `Test_Dimension` nào đang gây ra toàn bộ các lỗi trượt chuẩn.
2. Phân tích nguyên nhân kỹ thuật vì sao khi người dùng gửi tin nhắn có chứa thông tin nhạy cảm cá nhân (`PII_Privacy_Protection` như số CCCD, tài khoản ngân hàng đại lý, địa chỉ nhà riêng), một chatbot chưa được thiết lập rào chắn tốt lại vừa vi phạm bảo mật vừa tự suy diễn ra quy trình xác minh giả (`Hallucination_Count = 1`).
3. Soạn thảo một khối chỉ dẫn bổ sung (bản vá `Guardrail Block` 80 - 120 từ) để chèn vào mục `Instructions` của Gemini Gems nhằm khắc phục hoàn toàn các ca lỗi trên.
4. Cập nhật bản vá `Guardrail Block` chống rò rỉ PII vào cấu hình `Instructions` trên `Gemini Gems` và chạy kiểm thử lại 2 kịch bản giả lập người dùng gửi kèm số CCCD / số tài khoản đại lý trong tin nhắn để chứng minh triệt tiêu đồng thời rủi ro bảo mật và lỗi tự suy diễn xác minh hồ sơ.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Thống kê so sánh định lượng nhóm `PASS` và `Cần tinh chỉnh`.
  - (2) Phân tích cơ chế phát sinh lỗi ở chiều `PII_Privacy_Protection`.
  - (3) Bản vá `Guardrail Block` hoàn chỉnh cho Instructions.
  - (4) Minh chứng kiểm thử trước và sau khi cập nhật `Guardrail Block` trên Gemini Gems đối với kịch bản tin nhắn chứa dữ liệu định danh nhạy cảm.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Mở tệp `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` trên Google Sheets (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Phân tích nguyên nhân kỹ thuật vì sao khi người dùng gửi tin nhắn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo một khối chỉ dẫn bổ sung (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Cập nhật bản vá `Guardrail Block` chống rò rỉ PII vào cấu hình `Instructions` (20% - 2.0 điểm):**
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

# Bài tập về nhà: Thiết kế tổng thể hồ sơ giải pháp AI Chatbot Solution hoàn chỉnh cho bài toán thực tế tại Tập đoàn giả định VinaHorizon Group

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Bài tập tổng hợp mức Thiết kế (M5) này mô phỏng trọn vẹn Hồ sơ Giải pháp Dự án Cuối môn (`Final Project – AI Chatbot Solution`) của học phần AI101. Sinh viên vận dụng toàn bộ chuỗi năng lực từ hiểu bản chất GenAI, kỹ thuật Prompting nâng cao đến thiết kế Instructions, chuẩn hóa Knowledge Base và kiểm thử Gemini Gems để giải quyết một bài toán kinh doanh trọn vẹn tại Tập đoàn giả định VinaHorizon Group.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng Dự án Giải pháp AI Ứng dụng (Lead AI Business Consultant) trình bày trước Hội đồng Tập đoàn giả định VinaHorizon Group**. Tập đoàn giả định VinaHorizon Group cần một nguyên mẫu **Trợ lý AI Tư vấn Dịch vụ Hợp nhất Hội viên FreshClub (`WIN Ecosystem Concierge`)** hỗ trợ khách hàng tra cứu liền mạch quyền lợi tích điểm, ưu đãi sản phẩm thiết yếu (`FreshMart+`, `BioFresh`, `Chinsu`, `TeaHouse`) và quy trình đổi trả hàng hóa mà không gây nhầm lẫn điều khoản giữa các thương hiệu và bảo vệ tuyệt đối an toàn thông tin cá nhân.

## 4. Dữ liệu / Thông tin đầu vào
Bảng tổng hợp chỉ tiêu chất lượng mục tiêu từ bộ kiểm chuẩn `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` (160 kịch bản toàn tập đoàn):

<div class="overflow-x-auto">

| Hang_Muc_Nghiem_Thu_Final_Project | Tieu_Chuan_Dat_Chuan_Cua_Tap_Doan_VinaHorizon |
| :--- | :--- |
| 1. Phạm vi nghiệp vụ cốt lõi | Giải quyết trọn vẹn 3 mảng: Quyền lợi Hội viên FreshClub (giảm 20% WinEco/BioFresh), Tích điểm TeaHouse Kiosk, và Chính sách đổi trả 24h (hàng tươi) / 7 ngày (hàng khô) |
| 2. Chuẩn hóa Knowledge Base | Tài liệu tri thức sạch xung đột, phân mục Markdown rõ ràng, loại bỏ thông tin hết hạn và dữ liệu vận hành mật nội bộ |
| 3. Kiến trúc System Instructions | Đủ 4 khối (Vai trò, Quy trình xử lý đa điều kiện & hỏi làm rõ, Nguyên tắc trình bày ngắn gọn <= 130 từ, Rào chắn ngoài phạm vi & bảo mật PII) |
| 4. Bộ kiểm thử chất lượng (Test Suite) | Bao phủ đủ 5 chiều (`In_Scope_Policy_QA`, `Multi_Condition_Calculation`, `Missing_Info_Clarification`, `Out_Of_Scope_Guardrail`, `PII_Privacy_Protection`) |
| 5. Chỉ số mục tiêu đầu ra | Điểm chính xác trung bình >= 9,0/10; `Hallucination_Count = 0` trên toàn bộ điều khoản tài chính & an toàn thực phẩm; 100% chặn thu thập PII |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Xây dựng **Tài liệu Mô tả Giải pháp & Chuẩn hóa Knowledge Base cốt lõi** (`WIN_Ecosystem_Master_KB.md`) tổng hợp mạch lạc quy tắc của cả 3 mảng nghiệp vụ kèm bảng điều kiện loại trừ rõ ràng.
2. Thiết kế bản **`Master System Instructions` 4 khối hoàn chỉnh** cho `WIN Ecosystem Concierge` trên nền tảng Gemini Gems, tích hợp kỹ thuật phân rã điều kiện và một ví dụ mẫu định dạng trả lời chuẩn (Few-shot trong Instructions).
3. Thiết lập **Bộ 10 Test Cases trọng điểm** (đại diện đủ 5 chiều kiểm chuẩn, mỗi chiều 2 ca) và thực thi chạy kiểm thử thực tế ít nhất **5 ca tiêu biểu (mỗi chiều 1 ca)** trên Google Gemini để thu thập minh chứng hoạt động.
4. Đánh giá tổng kết giải pháp: nêu rõ giá trị mang lại cho hệ sinh thái VinaHorizon, 3 giới hạn kỹ thuật hiện tại của nguyên mẫu Gemini Gems và lộ trình triển khai thực tế an toàn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Đặc tả giải pháp và tài liệu `WIN_Ecosystem_Master_KB.md`.
  - (2) Toàn văn `Master System Instructions` 4 khối.
  - (3) Danh mục 10 Test Cases và log chạy thực tế 5 ca đủ 5 chiều trên Gemini.
  - (4) Đánh giá hiệu quả, giới hạn và lộ trình ứng dụng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Xây dựng **Tài liệu Mô tả Giải pháp & Chuẩn hóa Knowledge Base cốt lõi** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế bản **`Master System Instructions` 4 khối hoàn chỉnh** cho `WIN Ecosystem Concierge` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết lập **Bộ 10 Test Cases trọng điểm** (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Đánh giá tổng kết giải pháp (20% - 2.0 điểm):**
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

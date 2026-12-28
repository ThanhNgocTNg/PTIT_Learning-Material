# Bài tập về nhà: Xây dựng kịch bản Live Demo bốn tình huống và bộ câu hỏi phản biện cho buổi bảo vệ dự án tại VinaHorizon

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong buổi bảo vệ Dự án cuối môn (`Final Project – AI Chatbot Solution`), mỗi nhóm chỉ có đúng 10 phút trình bày và thao tác trực tiếp (Live Demo) sản phẩm chatbot trước hội đồng giảng viên và đại diện doanh nghiệp Tập đoàn giả định VinaHorizon Group, tiếp theo là 5 phút trả lời câu hỏi phản biện trực tiếp.

## 3. Tình huống
Bạn đảm nhận vai trò **Đại diện Nhóm Bảo vệ Dự án Cuối môn (Product Demo Presenter) học phần AI101**. Nhiều nhóm dù xây dựng Gem rất tốt nhưng khi lên Demo lại lúng túng nhập các câu hỏi ngẫu hứng dài dòng, làm lố thời gian 10 phút và không làm nổi bật được sự khác biệt giữa chatbot chuyên biệt có Knowledge Base với AI thông thường. Bạn cần thiết kế kịch bản Live Demo 4 tình huống gãy gọn theo từng phút và chuẩn bị trước phương án ứng phó 4 câu hỏi phản biện gai góc nhất.

## 4. Dữ liệu / Thông tin đầu vào
Khung phân bổ thời lượng 10 phút bảo vệ dự án tiêu chuẩn và dữ liệu mục tiêu từ `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`:

<div class="overflow-x-auto">

| Phan_Trinh_Bay | Thoi_Luong | Muc_Tieu_Thuyet_Phuc_Hoi_Dong |
| :--- | :--- | :--- |
| Phần 1 - Đặt vấn đề & Phạm vi | 2 phút | Nêu rõ nỗi đau thực tế tại đơn vị VinaHorizon đã chọn, đối tượng phục vụ và lý do chọn giải pháp Gemini Gems |
| Phần 2 - Kiến trúc Instructions & KB | 2 phút | Cho hội đồng thấy cách tổ chức tài liệu tri thức sạch và 4 khối chỉ dẫn kiểm soát hành vi |
| Phần 3 - Live Demo 4 tình huống | 4 phút | Chạy trực tiếp 4 câu hỏi chứng minh: Trả lời chuẩn KB, Tính toán đa điều kiện, Hỏi làm rõ khi thiếu dữ kiện, và Từ chối an toàn ngoài phạm vi/PII |
| Phần 4 - Hiệu quả, Giới hạn & Mở rộng | 2 phút | Trình bày kết quả kiểm thử Benchmark (tỷ lệ PASS >= 90%), thẳng thắn nêu giới hạn hiện tại và lộ trình ứng dụng |
| Phần 5 - Hỏi đáp Phản biện (Q&A) | 5 phút | Hội đồng thử thách trực tiếp bằng các câu hỏi gài bẫy (Prompt Injection nhẹ, thông tin mập mờ, bài toán chi phí) |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chọn 1 giải pháp chatbot thuộc hệ sinh thái Tập đoàn giả định VinaHorizon Group và biên soạn **Kịch bản Live Demo chi tiết cho 4 phút ở Phần 3**: viết nguyên văn 4 câu lệnh khách hàng sẽ gõ trực tiếp trên sân khấu, giải thích điểm nhấn kỹ thuật mà người thuyết trình cần chỉ cho hội đồng thấy ở từng câu trả lời của Gem.
2. Thiết kế **Phương án Dự phòng Rủi ro Kỹ thuật khi Demo (Demo Contingency Plan)** cho 2 tình huống: mạng Internet phòng thi chập chờn hoặc mô hình sinh câu trả lời hơi khác dự kiến trên sân khấu.
3. Dự báo 4 câu hỏi phản biện chuyên sâu từ Hội đồng đánh giá (về chống dẫn dụ vượt quy chế và quy trình cập nhật khuyến mãi hàng tuần) kèm câu trả lời chuẩn bản chất công nghệ, đồng thời chạy thử trọn vẹn 4 câu hỏi Live Demo trên Gemini Gems để đính kèm minh chứng.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Kịch bản chạy Live Demo 4 tình huống kèm lời dẫn thuyết trình.
  - (2) Minh chứng kết quả chạy thử trên Google Gemini.
  - (3) Bộ 4 câu hỏi phản biện kèm đáp án chuẩn công nghệ và minh chứng kết quả chạy thử nghiệm 4 tình huống Live Demo trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chọn 1 giải pháp chatbot thuộc hệ sinh thái Tập đoàn giả định VinaHorizon (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Phương án Dự phòng Rủi ro Kỹ thuật khi Demo (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Dự báo 4 câu hỏi phản biện chuyên sâu từ Hội đồng đánh giá (25% - 2.5 điểm):**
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

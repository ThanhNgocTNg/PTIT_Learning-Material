# Bài tập về nhà: Xây dựng trọn gói Instructions và Knowledge Base cho trợ lý đại lý tạp hóa HorizonFoods

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Đơn vị `HorizonFoods Dai ly GT` phục vụ hơn 300.000 điểm bán lẻ tạp hóa truyền thống kinh doanh các mặt hàng thiết yếu như nước mắm Chinsu, HorizonFishSauce, mì HorizonNoodle, Kokomi và cà phê Wake-up 247. Chủ tiệm tạp hóa thường nhắn tin hỏi nhanh về mức chiết khấu theo bậc doanh số, quy định đổi hàng móp thùng do vận chuyển và lịch giao hàng của nhà phân phối.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Thiết kế Giải pháp AI Kênh Phân phối (GT Chatbot Designer) tại HorizonFoods**. Bạn cần xây dựng một nguyên mẫu trợ lý AI hoàn chỉnh trên Gemini Gems dành riêng cho chủ tiệm tạp hóa và nhân viên tiếp thị thị trường, đảm bảo tính toán đúng bậc chiết khấu nhiều điều kiện (`Multi_Condition_Calculation`) mà không nhầm lẫn sang chính sách của siêu thị hiện đại.

## 4. Dữ liệu / Thông tin đầu vào
Bảng quy chế chính sách đại lý tạp hóa Kênh GT Quý 2/2025 của HorizonFoods (tham chiếu `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`):

<div class="overflow-x-auto">

| Nhom_Chinh_Sach | Quy_Dinh_Chi_Tiet_Ap_Dung_Kenh_Tap_Hoa_GT |
| :--- | :--- |
| Bậc chiết khấu doanh số tháng | Hạng Đồng (từ 10 đến dưới 25 triệu/tháng): chiết khấu 3,5% | Hạng Bạc (từ 25 đến dưới 60 triệu/tháng): chiết khấu 5,0% | Hạng Vàng (từ 60 triệu/tháng trở lên): chiết khấu 6,5% |
| Thưởng trưng bày kệ chuẩn | Tặng thêm 300.000 VND/tháng nếu tiệm duy trì kệ trưng bày Chinsu - HorizonNoodle ở mặt tiền tối thiểu 25 ngày và gửi đủ 2 ảnh chụp nghiệm thu trên ứng dụng |
| Điều kiện đổi trả hàng lỗi vận chuyển | Chỉ nhận đổi 1-1 đối với thùng hàng bị móp ướt, rách bao bì phát hiện ngay lúc nhận hàng hoặc báo trong vòng 24 giờ kèm ảnh biên bản giao nhận |
| Hàng cận hạn sử dụng do bán chậm | Không tự động thu hồi đổi ngang; tiệm cần liên hệ Nhân viên Giám sát Bán hàng khu vực trước tối thiểu 45 ngày trước ngày hết hạn để được hỗ trợ chương trình đẩy bán |
| Giới hạn bảo mật & Thẩm quyền | Chatbot chỉ tính mức chiết khấu ước tính tham khảo theo bảng bậc thang; không tiếp nhận số tài khoản ngân hàng/CCCD và không phê duyệt công nợ trả chậm |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Chuẩn hóa bảng chính sách trên thành tệp tài liệu `VinaHorizonConsumer_GT_Policy_KB.md` có cấu trúc phân mục, bảng bậc thang rõ ràng và phần giải thích công thức tính tổng quyền lợi tháng.
2. Soạn thảo bản `System Instructions` 4 khối hoàn chỉnh (Vai trò & Đối tượng chủ tiệm tạp hóa; Quy trình hỏi đủ doanh số & điều kiện trưng bày trước khi tính; Nguyên tắc ngôn ngữ bình dị, rõ con số; Rào chắn từ chối phê duyệt công nợ & chặn PII).
3. Khởi tạo Gem trên `Gem manager` với `System Instructions` 4 khối và tệp `VinaHorizonConsumer_GT_Policy_KB.md`, sau đó chạy kiểm thử 4 tình huống đại diện (đạt chuẩn chiết khấu trưng bày, báo rách bao bì quá hạn, xin công nợ 30 ngày, câu hỏi thiếu điều kiện ảnh kệ) và đối chiếu với chuẩn `PASS` của Tập đoàn giả định VinaHorizon Group.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Tài liệu `VinaHorizonConsumer_GT_Policy_KB.md`.
  - (2) Toàn văn `System Instructions` 4 khối.
  - (3) Nhật ký kiểm thử thực tế 4 tình huống đại diện trên Gemini Gems kèm bảng đối chiếu mức độ đạt chuẩn Benchmark Tập đoàn giả định VinaHorizon Group.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Chuẩn hóa bảng chính sách trên thành tệp tài liệu `VinaHorizonConsumer_GT_Policy_KB.md` có cấu trúc phân mục (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo bản `System Instructions` 4 khối hoàn chỉnh (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Khởi tạo Gem trên `Gem manager` với `System Instructions` 4 khối và tệp `VinaHorizonConsumer_GT_Policy_KB.md` (25% - 2.5 điểm):**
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

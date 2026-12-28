# Bài tập về nhà: Xây dựng khung đánh giá hiệu quả kinh tế và tính khả dụng thực tế cho dự án AI Chatbot tại VinaHorizon

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S10_BTVN_M4_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO1 (Trình bày được các khái niệm, nguyên lý hoạt động cơ bản, khả năng và giới hạn của AI tạo sinh.), CLO2 (Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.), CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 10 - Thực hành cuối môn
- **Nội dung trọng tâm:** Final Project – AI Chatbot Solution
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Một dự án cuối môn xuất sắc của sinh viên Quản trị Kinh doanh không dừng lại ở việc cấu hình xong công cụ kỹ thuật, mà phải thuyết phục được Ban Giám đốc Tập đoàn giả định VinaHorizon Group bằng bài toán hiệu quả vận hành thực tế: chatbot tiết kiệm được bao nhiêu giờ công, giảm tải bao nhiêu phần trăm câu hỏi lặp lại và cần những điều kiện gì để áp dụng thật tại điểm bán.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Hiệu quả Đầu tư Chuyển đổi số (AI Business Value Analyst) tại Tập đoàn giả định VinaHorizon Group**. Nhóm bạn vừa chạy thử nghiệm trợ lý AI hỗ trợ tra cứu quy trình vận hành nội bộ cho nhân viên mới tại cụm 50 cửa hàng FreshMart+ trong 2 tuần. Từ bảng số liệu đo lường trước và sau thử nghiệm, bạn cần tính toán hiệu quả thực tế, nhận diện các rào cản áp dụng tại cửa hàng và lập báo cáo đánh giá toàn diện cho phần kết của Final Project.

## 4. Dữ liệu / Thông tin đầu vào
Số liệu ghi nhận thử nghiệm thực tế 2 tuần tại cụm 50 cửa hàng FreshMart+ (kết hợp chuẩn đánh giá `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`):

<div class="overflow-x-auto">

| Chi_So_Do_Luong | Truoc_Khi_Co_Chatbot_Gem | Sau_Khi_Thu_Nghiem_Chatbot_Gem | Ghi_Chu_Thuc_Te |
| :--- | :--- | :--- | :--- |
| Số lượt nhân viên cửa hàng gọi hỏi Giám sát khu vực/tuần | 600 lượt/tuần (trung bình 12 lượt/cửa hàng) | 210 lượt/tuần (giảm các câu hỏi tra cứu quy trình cơ bản) | 390 lượt được giải đáp ngay trên Gem |
| Thời gian trung bình tra cứu 1 quy trình nghiệp vụ | 8,5 phút (tìm trong file PDF dài hoặc chờ Giám sát nghe máy) | 1,5 phút (hỏi trực tiếp Gem trên điện thoại ca trực) | Tiết kiệm 7,0 phút/lượt tra cứu |
| Tỷ lệ trả lời đúng chính sách trên bộ Benchmark (160 câu) | Không áp dụng | 92,5% (148/160 ca đạt PASS; 12 ca biên cần rà soát thêm) | 0 ca tự suy diễn thông tin không có căn cứ mức phạt tài chính |
| Tỷ lệ nhân viên ca tối sử dụng thường xuyên | Không áp dụng | 64% sử dụng tích cực; 36% còn ngại dùng do thói quen hỏi miệng đồng nghiệp | Rào cản thói quen người dùng |
| Tần suất thay đổi thông báo khuyến mãi ngắn hạn tại siêu thị | 2 lần/tuần theo đợt hàng tươi sống | Phát sinh độ trễ nếu Quản trị viên quên cập nhật tệp KB vào sáng thứ Tư và thứ Bảy | Rủi ro vận hành tri thức |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/vinahorizon_capstone_chatbot_benchmark.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Tính toán cụ thể các chỉ số hiệu quả vận hành từ bảng dữ liệu: (a) Tỷ lệ phần trăm giảm tải cuộc gọi hỏi Giám sát khu vực mỗi tuần, (b) Tổng số giờ công lao động tiết kiệm được mỗi tháng (4 tuần) cho cụm 50 cửa hàng từ 390 lượt tự tra cứu qua Gem/tuần, và (c) Ước tính quy mô giờ công tiết kiệm nếu nhân rộng ra 500 cửa hàng.
2. Phân tích thẳng thắn **3 giới hạn và rào cản thực tiễn** đang bộc lộ qua đợt thử nghiệm (7,5% ca biên chưa PASS, 36% nhân sự ca tối chưa quen sử dụng, và rủi ro độ trễ cập nhật khuyến mãi 2 lần/tuần).
3. Thiết kế **Kế hoạch Triển khai & Quản trị Thay đổi 3 điểm** (đào tạo ngắn tại ca trực, lịch chốt cập nhật Knowledge Base cố định thứ Tư - thứ Bảy, và quy tắc những việc nhân viên vẫn bắt buộc phải gọi Giám sát).
4. Tổng hợp thành Mục 'Đánh giá Hiệu quả, Giới hạn & Khả năng Ứng dụng Thực tế' chuẩn mực cho báo cáo Final Project.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/vinahorizon_capstone_chatbot_benchmark.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Bảng tính toán định lượng hiệu quả giờ công tiết kiệm.
  - (2) Phân tích 3 giới hạn thực tiễn.
  - (3) Kế hoạch quản trị thay đổi & vận hành KB định kỳ.
  - (4) Đoạn tổng kết chuẩn cho báo cáo bảo vệ cuối môn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Tính toán cụ thể các chỉ số hiệu quả vận hành từ bảng dữ liệu (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Phân tích thẳng thắn **3 giới hạn và rào cản thực tiễn** đang bộc (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế **Kế hoạch Triển khai & Quản trị Thay đổi 3 điểm** (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Tổng hợp thành Mục 'Đánh giá Hiệu quả (20% - 2.0 điểm):**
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

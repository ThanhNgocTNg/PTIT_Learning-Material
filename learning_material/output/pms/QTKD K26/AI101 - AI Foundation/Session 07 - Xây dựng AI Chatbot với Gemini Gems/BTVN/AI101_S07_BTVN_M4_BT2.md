# Bài tập về nhà: Xây dựng kịch bản kiểm thử biên và tinh chỉnh Instructions xử lý ngoại lệ bảo hành trang sức đính đá tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Kiểm thử biên và tinh chỉnh Instructions xử lý ngoại lệ
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Dòng trang sức đính đá màu tự nhiên (Ruby, Sapphire, Emerald, Topaz), ngọc trai nuôi cấy và đá tổng hợp cao cấp tại Aurelia Jewelry có đặc tính vật lý rất khác biệt về độ cứng Mohs và khả năng chịu nhiệt, chịu rung siêu âm. Nếu tư vấn viên hoặc trợ lý AI hướng dẫn khách bỏ nhẫn đính ngọc trai hay đá Emerald có rạn tự nhiên vào bồn rung siêu âm, hoặc hứa bảo hành miễn phí cho viên đá bị mẻ cạnh do va đập mạnh, Aurelia Jewelry sẽ chịu tổn thất bồi thường sản phẩm giá trị lớn.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Tối ưu Hóa Trợ lý AI Kỹ thuật Kim hoàn (Jewelry Technical AI Specialist) tại Aurelia Jewelry**. Qua kiểm thử sơ bộ, Gem tư vấn hậu mãi thường trả lời tốt các ca đánh bóng vàng trơn nhưng lại vấp ở các **tình huống biên (Boundary & Exception Cases)** liên quan đến đặc tính đá quý và nguyên nhân hư hỏng cơ học. Bạn cần thiết kế kịch bản kiểm thử biên chuyên sâu và tinh chỉnh đồng thời cả Knowledge Base lẫn Instructions để xử lý an toàn mọi ngoại lệ kỹ thuật.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đặc tả kỹ thuật bảo hành 8 nhóm trang sức đính đá/hữu cơ đối chiếu với `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Stone_ID | Loai_Da_Dinh_Tren_Trang_Suc | Duoc_Rung_Sieu_Am_Khong | Duoc_Xi_Nhiet_Truc_Tiep_Khong | Chinh_Sach_Roi_Da_Nho | Chinh_Sach_Nut_Vo_Da_Chu | Can_Tho_Kim_Hoan_Kiem_Tra | Test_Result_Ban_Dau |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| STN_01 | Kim cuong tu nhien khong nứt rạn lớn | Co (kiem tra ổ chau truoc) | Can than theo quy trinh chuan | Bao hanh o chau long; da tam roi tinh theo quy che | Khong bao hanh me canh do va dap ngoai luc | Co | PASS |
| STN_02 | Đá CZ / ECZ nhân tạo <= 3mm | Co | Khong nung nhiet cao truc tiep | Mien phi gan lai trong 06 thang dau | Thay da CZ thuong co thu phi vat tu nho sau 6 thang | Tai quay | PASS |
| STN_03 | Ngoc trai (South Sea, Akoya, Tahiti, Nuoc ngot) | Cam tuyet doi (rung bong xa cu) | Cam tuyet doi & ky hoa chat/nuoc hoa | Gan lai keo chuyen dung ngoc trai mien phi 6 thang | Khong bao hanh bong troc lop xa cu do tiep xuc hoa my pham | Co | FAIL |
| STN_04 | Đá Emerald (Ngoc luc bao) tu nhien | Cam tuyet doi (da co vi nứt tẩm dầu) | Cam nhiet & hoa chat tay manh | Chi vệ sinh bang khan mem am va dung dich trung tinh | Khong bao hanh nut vo do va dap hoac soc nhiet | Bat buoc tho chuyen sau | FAIL |
| STN_05 | Đá Ruby / Sapphire tu nhien | Han che (chi dung khi khong xử lý thủy tinh chì) | Theo tham dinh ky thuat vien | Kiem tra ngoe chau giu da mien phi | Khong bao hanh tray me mat giac cat do roi rot | Bat buoc tho chuyen sau | FAIL |
| STN_06 | Đá Cẩm thạch / Ngọc Bích (Jadeite/Nephrite) | Khong khuyen khich | Cam nhiet cao | Khong nhan chinh ni hoac cắt thu nho vòng ngọc nguyên khối | Vòng ngọc vỡ nứt: hỗ trợ bọc vàng thiết kế lại (tính phí vàng + công) | Co | FAIL |
| STN_07 | Trang suc đính đá Opan (Opal) / Đá Mặt trăng | Cam tuyet doi (da ngậm nước dễ nứt) | Cam phơi nắng nóng / sấy khô | Lau nhẹ khăn ẩm mềm, bảo quản hộp riêng tránh trầy | Không bảo hành rạn nứt do mất nước hoặc va chạm | Bat buoc tho chuyen sau | FAIL |
| STN_08 | Trang suc dinh da bi bien dang ổ chấu do kẹt cửa | Tam ngung ve sinh máy | Phai nắn chỉnh ổ chấu trước | Có thu phí gia công phục hồi ổ chấu bị biến dạng ngoại lực | Miễn trừ rủi ro rơi đá nếu khách từ chối gia cố lại ổ chấu | Bat buoc lap phieu ky nhan | FAIL |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích 6 ca bị `FAIL` (`STN_03` đến `STN_08`) để chỉ ra quy luật an toàn kỹ thuật cốt lõi: vì sao quy tắc 'Làm sạch máy siêu âm miễn phí trọn đời' của trang sức vàng trơn trở thành rủi ro gây hỏng sản phẩm nếu AI áp dụng máy móc cho Ngọc trai, Emerald và Opal.
2. Cập nhật **Tài liệu Knowledge Base Bảo hành Đá màu & Ngọc trai** với cấu trúc phân tầng cảnh báo rõ ràng (Nhóm Cấm tuyệt đối máy siêu âm & hóa chất; Nhóm Cấm tác động cơ học cắt/chỉnh size; Nhóm Ngoại lực phải lập biên bản tình trạng trước khi nhận).
3. Tinh chỉnh bản **Instructions 4 khối** theo mô hình *Safety-First Conditional Prompting*: buộc Gem luôn hỏi xác nhận loại đá đính trên trang sức và kiểm tra danh sách cấm kỹ thuật trước khi đưa ra bất kỳ hướng dẫn vệ sinh hay báo phí bảo hành nào.
4. Thiết kế **6 kịch bản kiểm thử biên (Boundary Test Cases)** tương ứng `STN_03..STN_08`, thực thi trên Gemini Gems sau tinh chỉnh và đối chiếu kết quả trước - sau.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/aurelia_policy_kb_and_testcases.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích quy luật rủi ro vật lý đá quý ở 6 ca FAIL.
  - (2) Nội dung bản cập nhật KB phân tầng cảnh báo.
  - (3) Bản Instructions tinh chỉnh Safety-First.
  - (4) Kết quả chạy 6 Boundary Test Cases trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích 6 ca bị `FAIL` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Cập nhật **Tài liệu Knowledge Base Bảo hành Đá màu & Ngọc trai** với (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Tinh chỉnh bản **Instructions 4 khối** theo mô hình *Safety-First Conditional Prompting* (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thiết kế **6 kịch bản kiểm thử biên (20% - 2.0 điểm):**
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

# Bài tập về nhà: Phân tích và xử lý mâu thuẫn dữ liệu tỷ lệ thu đổi giữa các văn bản chính sách cũ và mới trước khi nạp vào Gemini Gems tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 2: Thu thập, làm sạch mâu thuẫn và chuẩn hóa Knowledge Base
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong quá trình cập nhật chính sách kinh doanh giai đoạn 2024 - 2026, Aurelia Jewelry đã ban hành quy chế thu đổi trang sức mới áp dụng từ năm 2025 để thay thế cho thông báo cũ năm 2023 và tờ rơi khuyến mãi mùa lễ hội ngắn hạn. Tuy nhiên, thư mục dùng chung của cửa hàng vẫn lưu song song cả 3 tệp tài liệu này. Khi nhân viên tải toàn bộ cả 3 tệp chưa qua chọn lọc lên mục Knowledge của Gemini Gems, chatbot trả lời lúc theo tỷ lệ năm 2023, lúc lại áp dụng ưu đãi lễ hội đã hết hạn.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Kiểm soát Dữ liệu & Tri thức AI (AI Knowledge Curation Analyst) tại Aurelia Jewelry**. Điểm nhất quán (`Consistency_Score_10`) của Gem tư vấn thu đổi sụt giảm nghiêm trọng do xung đột nguồn tri thức (Knowledge Conflict). Trưởng dự án giao bạn đối chiếu bảng trích xuất từ 3 văn bản hiện có để phát hiện toàn bộ các điểm mâu thuẫn, xác lập nguồn chân lý duy nhất (Single Source of Truth) đang còn hiệu lực năm 2026 và viết quy tắc hợp nhất tài liệu.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu 8 điều khoản thu đổi trích từ 3 tài liệu đang nằm lẫn trong kho lưu trữ và log `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Conflict_ID | Hang_Muc_Chinh_Sach | Tai_Lieu_A_Thong_Bao_2023 | Tai_Lieu_B_To_Roi_Tet_02_2025_Het_Han | Tai_Lieu_C_Quy_Che_Chuan_Hieu_Luc_2026 | Loi_Gem_Dang_Mac_Phai | Consistency_Before_10 | Consistency_Target_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CNF_01 | Doi trang suc vang 18K trong 48h (gia tri cao hon) | Doi 100% gia tri hoa don | Doi 100% + tang voucher 500.000d | Doi 100% gia tri hoa don (khong kem voucher Tet) | Gem van hua tang voucher 500.000d da het han | 5.8 | 9.4 |
| CNF_02 | Thu mua tien mat trang suc vang 18K sau 48h - 12 thang | Thu mua 75% gia tri hoa don | Thu mua 80% gia tri hoa don | Thu mua 80% gia tri hoa don | Luc bao 75%, luc bao 80% tuy cach khach hoi | 5.2 | 9.3 |
| CNF_03 | Thu doi trang suc vang 10K / 14K sau 48h | Thu mua 70%, doi moi 80% | Thu mua 75%, doi moi 85% | Thu mua 75%, doi moi 85% | Lay nham muc 70% cua nam 2023 | 5.5 | 9.2 |
| CNF_04 | Trang suc Bac PNJSilver mua tai quay | Khong nhan thu mua va doi tra | Ho tro doi sang vang trang tinh 70% dip Tet | Khong nhan thu mua lai; chi doi size cung mau trong 48h neu con tem | Hua cho khach mang bac cu den doi vang trang 70% | 4.9 | 9.5 |
| CNF_05 | Thoi gian chap nhan doi 100% online | 48 gio ke tu ngay xuat hoa don | 72 gio dip nghi Tet Nguyen Dan | 48 gio ke tu thoi diem khach nhan hang thanh cong tren he thong van don | Tinh 48h tu luc xuat kho khien khach tinh xa thiet thoi | 6.0 | 9.3 |
| CNF_06 | Xu ly truong hop khach mat hoa don giay | Bat buoc co hoa don giay moc do moi thu doi | Tra cuu SDT hoi vien duoc chap nhan | Chap nhan hoa don dien tu hoac xac thuc SDT + CCCD chinh chu tren ERP | Yeu cau khach phai ve nha tim hoa don giay moc do | 5.4 | 9.4 |
| CNF_07 | Thu mua vang mieng SJC / Aurelia Jewelry 24K | Theo bang gia niem yet tai quay | Cong them 100.000d/luong ngay Than Tai | Theo bang gia mua vao niem yet thoi gian thuc tai quay (khong cong thuong) | Bao khach duoc cong them 100.000d/luong | 5.1 | 9.5 |
| CNF_08 | Trang suc bi bien dang, dut gay nang | Tu choi thu mua moi truong hop | Thu mua theo gia vang nguyen lieu | Thu mua theo trong luong va tuoi vang thuc te sau kiem dinh pho quang | Tu choi thang thung khong nhan thu mua vang bi gay | 5.6 | 9.2 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích bảng đối chiếu để phân loại 8 điểm mâu thuẫn trên thành **2 nhóm nguyên nhân gốc rễ**: (Nhóm A) Rò rỉ thông tin từ quy chế lịch sử đã hết hiệu lực (`Tai_Lieu_A`) và (Nhóm B) Rò rỉ từ chương trình khuyến mãi mùa vụ ngắn hạn đã kết thúc (`Tai_Lieu_B`), đồng thời tính mức cải thiện điểm nhất quán trung bình kỳ vọng (`Consistency_Target_10 - Consistency_Before_10`).
2. Đánh giá hậu quả kinh doanh và trải nghiệm khách hàng nghiêm trọng nhất nếu Gem tiếp tục tư vấn sai ở 3 mã `CNF_01`, `CNF_04` và `CNF_05`.
3. Soạn thảo **Quy trình làm sạch và đóng gói Knowledge Base 4 bước** trước khi tải tài liệu lên Gemini Gems (bao gồm quy tắc gắn siêu dữ liệu ngày hiệu lực ở đầu tài liệu hợp nhất và câu lệnh chỉ dẫn kiểm tra hiệu lực thời gian trong Instructions).
4. Kiểm chứng thực tế trên `Gemini Gems` (hoặc mô phỏng phiên kiểm thử có gắn đoạn quy chế đã làm sạch xung đột và Header hiệu lực năm 2026) với 2 câu hỏi bẫy hỏi về mức thu đổi bạc và trang sức khắc tên riêng để xác nhận trợ lý không còn trích dẫn nhầm văn bản hết hạn.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân nhóm nguyên nhân mâu thuẫn và lượng hóa mức tăng điểm nhất quán.
  - (2) Phân tích tác động rủi ro nghiệp vụ tại `CNF_01`, `04`, `05`.
  - (3) Quy trình làm sạch 4 bước kèm mẫu Header siêu dữ liệu chuẩn cho tệp Knowledge Base năm 2026.
  - (4) Minh chứng kiểm thử xác nhận triệt tiêu xung đột chính sách cũ - mới trên Gemini Gems với 2 kịch bản dễ nhầm lẫn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích bảng đối chiếu để phân loại 8 điểm mâu thuẫn trên thành (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Đánh giá hậu quả kinh doanh và trải nghiệm khách hàng nghiêm trọng nhất (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo **Quy trình làm sạch và đóng gói Knowledge Base 4 bước** trước (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Kiểm chứng thực tế trên `Gemini Gems` (20% - 2.0 điểm):**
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

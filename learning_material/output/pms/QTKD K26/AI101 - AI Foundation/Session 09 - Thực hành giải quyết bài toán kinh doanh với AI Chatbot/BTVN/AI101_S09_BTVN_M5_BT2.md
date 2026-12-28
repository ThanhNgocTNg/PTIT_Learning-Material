# Bài tập về nhà: Thiết kế khung giải pháp Business Case và bộ chỉ số đo lường hiệu quả AI Chatbot hậu mãi ngành hàng tươi sống tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M5_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Tổng hợp Session 09: Thiết kế khung giải pháp & KPI hậu mãi hàng tươi sống
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Ngành hàng thực phẩm tươi sống (Fresh Food) chiếm tỷ trọng doanh thu chiến lược và quyết định tần suất ghé thăm hàng ngày của các gia đình tại FreshMart và FreshMart+. Tuy nhiên, đây cũng là ngành hàng nhạy cảm nhất trong khâu hậu mãi vì ranh giới mong manh giữa bảo vệ quyền lợi người tiêu dùng, ngăn ngừa rủi ro an toàn thực phẩm và kiểm soát tỷ lệ hao hụt hủy hàng (Shrinkage) tại điểm bán.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng dự án Chuyển đổi Số Dịch vụ Hậu mãi Bán lẻ (Fresh Retail After-Sales AI Lead) tại FreshMart**. Giám đốc Vận hành Chuỗi giao bạn thiết kế giải pháp toàn diện `FreshMart Fresh Care Bot` trên Gemini Gems để chuẩn hóa 100% quy trình tiếp nhận đổi trả và phản ánh chất lượng thực phẩm tươi sống trên toàn bộ 3.600 điểm bán, đi kèm bộ chỉ số đo lường hiệu quả vận hành và kiểm soát rủi ro rõ ràng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu vận hành hậu mãi ngành hàng tươi sống theo 8 phân nhóm trích hợp từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Fresh_ID | Phan_Nhom_Tinh_Huong_Tuoi_Song | Ty_Trong_Ca_Pct | Moc_Thoi_Han_Chuan | Quyen_Quyet_Dinh_Chatbot | SLA_Xu_Ly_Tai_Diem_Ban_Phut | Rubric_Current_10 | Rubric_Target_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FRS_01 | Phan anh mui vi / mau sac bat thuong thit ca trong 24h (co bill/app WIN) | 24 | <= 24 gio | Tiep nhan + Chuyen Cua hang truong kiem tra lo & doi/hoan 100% | 15 | 8.8 | 9.5 |
| FRS_02 | Trai cay nhap khau hop kin bi hu ruot ben trong trong 24h | 18 | <= 24 gio | Huong dan chup anh + bill ra diem mua doi moi nhanh | 20 | 8.9 | 9.4 |
| FRS_03 | Thac mac hien tuong tu nhien (thit hut chan khong sam mau nhe, rau co lo sau nho) | 19 | Khong gioi han | Giai thich khoa hoc tu dong + dan kiem tra mui/do nhot | 0 (Tu dong) | 7.5 | 9.3 |
| FRS_04 | Yeu cau doi tra hang tuoi song / dong lanh do khach doi y hoac bao quan sai nhiet do | 15 | Vi pham chuoi lanh | Tu choi doi tra lich su + giai thich quy dinh an toan chuoi lanh | 0 (Tu dong) | 8.1 | 9.3 |
| FRS_05 | Yeu cau doi tra hang tuoi song da qua moc 24 gio (36h - 72h) | 10 | > 24 gio | Tu choi doi tra tieu chuan (tru khi nghi ngo loi an toan lo hang nghiem trong) | 0 (Tu dong) | 8.4 | 9.3 |
| FRS_06 | Don giao FreshMart Online bi dap trung / thieu rau tuoi khi nhan | 8 | <= 2 gio sau nhan | Thu thap ma WMO + anh chup chuyen Dieu phoi giao bu/hoan tien tai nha | 30 | 8.7 | 9.4 |
| FRS_07 | Phat hien san pham het han su dung trung bay tren ke sieu thi | 3 | Tuc thoi | Canh bao do khan cap ve Cua hang truong & QA Vung thu hoi ke | 10 | 9.1 | 9.7 |
| FRS_08 | Khach phan anh trieu chung dau bung / di ung sau khi su dung thuc pham | 3 | Tuc thoi | Hoi tham y te + Huong dan giu mau + Chuyen khan Ban An toan Thuc pham | 10 | 9.0 | 9.8 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích cơ cấu 100% lưu lượng của 8 phân nhóm trên: tính tổng tỷ trọng % lưu lượng mà `FreshMart Fresh Care Bot` **giải quyết tự động hoàn toàn không phát sinh phiếu xuống cửa hàng** (`FRS_03 + FRS_04 + FRS_05`) so với tỷ trọng % cần phối hợp điểm bán/điều phối (`FRS_01, 02, 06, 07, 08`), làm rõ giá trị kép vừa giảm tải cửa hàng vừa bảo vệ an toàn thực phẩm.
2. Thiết kế **Hồ sơ Knowledge Base Chuẩn hóa & Master Instructions 4 khối** cho `FreshMart Fresh Care Bot` trên Gemini Gems, tích hợp cây phân loại 3 tầng (Cấp cứu ATTP 10 phút -> Đổi trả hợp lệ trong 24h tại quầy/Online -> Giải thích khoa học hoặc từ chối lịch sự bảo vệ chuỗi lạnh).
3. Xây dựng **Hệ thống 5 Chỉ số Đo lường Hiệu quả & Kiểm soát Rủi ro (KPIs & Safety Metrics)** có công thức tính tường minh để đánh giá Business Case sau triển khai.
4. Khởi tạo Gem thực tế và chạy kiểm thử 2 kịch bản đối lập (`FRS_03` khách lo lắng hộp thịt bò Úc hút chân không có màu đỏ sẫm hơn thịt ngoài chợ, và `FRS_07` khách chụp ảnh khay nấm kim châm hết hạn sử dụng nằm trên kệ mát FreshMart+).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/freshmart_member_ops_scenarios.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích cơ cấu lưu lượng tự động hóa so với bàn giao điểm bán.
  - (2) Nội dung KB cốt lõi & Master Instructions 4 khối.
  - (3) Hệ thống 5 chỉ số KPIs & Safety Metrics kèm công thức.
  - (4) Log kiểm thử `FRS_03` và `FRS_07` trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích cơ cấu 100% lưu lượng của 8 phân nhóm trên (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Hồ sơ Knowledge Base Chuẩn hóa & Master Instructions 4 khối** cho (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xây dựng **Hệ thống 5 Chỉ số Đo lường Hiệu quả & Kiểm soát Rủi ro (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Khởi tạo Gem thực tế và chạy kiểm thử 2 kịch bản đối lập (20% - 2.0 điểm):**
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

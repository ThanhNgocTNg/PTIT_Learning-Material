# Bài tập về nhà: Xây dựng và kiểm thử Gemini Gems tư vấn quyền lợi gói bảo hành mở rộng theo phân khúc giá thiết bị tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Xây dựng và kiểm thử Gemini Gems tư vấn gói bảo hành mở rộng
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Tại DigiPlus, biểu phí mua gói bảo hành mở rộng `S-Warranty VIP 1 đổi 1 (12 tháng)` và `Gói Rơi vỡ - Ngấm nước (12 tháng)` được chia thành các bậc dựa trên giá niêm yết của thiết bị mới (dưới 10 triệu, từ 10 - 20 triệu, từ 20 - 30 triệu và trên 30 triệu đồng), đi kèm ưu đãi giảm phí gói bảo hành khi khách hàng thực hiện Thu cũ lên đời.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Giải pháp Trợ lý Tư vấn Phụ kiện & Dịch vụ (Service Attach-Rate AI Specialist) tại DigiPlus**. Nhân viên bán hàng và khách mua online thường lúng túng khi tra cứu đúng bậc phí gói bảo hành cho điện thoại, laptop theo phân khúc giá cũng như mức ưu đãi giảm giá gói S-Warranty cho hội viên D-Member. Bạn cần xây dựng trọn gói một trợ lý Gemini Gems giúp tư vấn đúng gói phù hợp nhu cầu sử dụng của khách, báo chính xác mức phí gói và kiểm thử các tình huống biên.

## 4. Dữ liệu / Thông tin đầu vào
Bảng biểu phí và quyền lợi gói bảo hành mở rộng theo phân khúc giá máy trích mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Pkg_ID | Phan_Khuc_Gia_Thiet_Bi_Moi | Phi_Goi_VIP_1Doi1_12T_VND | Phi_Goi_RoiVo_NgamNuoc_12T_VND | Uu_Dai_Mua_Kem_TradeIn_Pct | Dong_Chi_Tra_Sua_RoiVo_Pct | Dong_Chi_Tra_Doi_May_Nat_Pct | Escalation_Required |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SWP_01 | Dien thoai / Tablet duoi 10.000.000d | 490000 | 690000 | 20 | 10 | 25 | Gem tư vấn sơ bộ |
| SWP_02 | Dien thoai / Tablet tu 10.000.000d - duoi 20.000.000d | 890000 | 1290000 | 20 | 10 | 25 | Gem tư vấn sơ bộ |
| SWP_03 | Dien thoai / Tablet tu 20.000.000d - duoi 30.000.000d | 1390000 | 1990000 | 15 | 15 | 25 | Gem tư vấn sơ bộ |
| SWP_04 | Dien thoai / Tablet tu 30.000.000d tro len | 1790000 | 2590000 | 15 | 15 | 25 | Gem tư vấn sơ bộ |
| SWP_05 | Dien thoai man hinh gap (Fold / Flip) moi muc gia | 2190000 | 3490000 | 10 | 20 | 30 | Gem tư vấn sơ bộ |
| SWP_06 | Laptop tieu chuan duoi 25.000.000d (Mo rong BH nam thu 2) | 990000 | 1590000 | 15 | 15 | 25 | Gem tư vấn sơ bộ |
| SWP_07 | MacBook / Laptop cao cap tu 25.000.000d tro len | 1690000 | 2690000 | 15 | 15 | 25 | Gem tư vấn sơ bộ |
| SWP_08 | May cu 99% (Bao hanh VIP 1 doi 1 mở rộng 12 thang) | 790000 | Khong ban goi Roi vo cho may cu | 10 | Khong ap dung | Khong ap dung | Chuyển kỹ thuật viên kiểm định |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích đặc thù phân loại trong bảng dữ liệu để chỉ ra **2 quy tắc ưu tiên ngoại lệ** dễ bị tra nhầm nếu chỉ nhìn giá tiền: (1) Điện thoại màn hình gập (`SWP_05` áp khung riêng bất kể giá dưới hay trên 30 triệu) và (2) Máy cũ đã qua sử dụng 99% (`SWP_08` không bán gói Rơi vỡ - Ngấm nước).
2. Biên soạn tệp **Knowledge Base chuẩn hóa** (`DGP_SWarranty_Pricing_2026.md`) bao gồm bảng phí 8 phân khúc, công thức tính phí ưu đãi khi mua kèm Trade-in và hướng dẫn tư vấn theo nhu cầu khách hàng (hay đi công trường/có con nhỏ so với làm văn phòng).
3. Thiết kế bản `Instructions 4 khối` (xác định đúng dòng máy Thường / Màn gập / Laptop / Máy cũ trước khi tra bậc giá, không gây áp lực mua hàng mà phân tích lợi ích minh bạch), sau đó khởi tạo Gem kèm `Knowledge Base` và chạy kiểm thử 3 `Test Cases` đại diện trong khung `Preview`.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích 2 ngoại lệ phân loại thiết bị.
  - (2) Nội dung tệp `DGP_SWarranty_Pricing_2026.md`.
  - (3) Bản `Instructions 4 khối` hoàn chỉnh và nhật ký chạy 3 `Test Cases` kiểm thử thực tế trên Gemini Gems kèm nhận xét.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích đặc thù phân loại trong bảng dữ liệu để chỉ ra **2 (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên soạn tệp **Knowledge Base chuẩn hóa** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế bản `Instructions 4 khối` (25% - 2.5 điểm):**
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

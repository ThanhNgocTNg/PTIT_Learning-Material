# Bài tập về nhà: Xây dựng Gemini Gems tư vấn công thức ước tính mức trợ giá thu cũ lên đời và điều kiện kiểm định kỹ thuật tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Xây dựng trọn quy trình Gemini Gems tư vấn công thức Trade-in
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khi khách hàng muốn nâng cấp từ điện thoại hoặc laptop đời cũ lên thế hệ mới tại DigiPlus, số tiền khách cần bù thêm phụ thuộc vào: Giá bán thực tế của máy mới, Giá thu mua máy cũ sau trừ hao ngoại quan, Mức trợ giá lên đời của hãng tài trợ và Khoản thưởng thêm theo hạng thẻ D-Member (có trần tối đa). Đây là bài toán thực tế rất phổ biến mà khách hàng cần chatbot tính nháp minh bạch ngay trong 30 giây.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phát triển Trợ lý Bán hàng Số (Digital Sales AI Builder) tại DigiPlus**. Bạn được giao thực hành trọn vẹn quy trình 4 bước từ phân tích công thức nghiệp vụ, biên soạn tệp Knowledge Base, cấu hình Instructions trên Gemini Gems đến chạy kiểm thử thực nghiệm cho trợ lý `DigiPlus Upgrade Calculator` nhằm tính chính xác khoản bù chênh lệch lên đời.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu 8 mẫu máy thu cũ và hạn mức trợ giá lên đời trích từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| KB_Item_ID | Old_Device_Model | Condition_Grade | Base_Buyback_VND | Condition_Deduction_VND | Brand_TradeIn_Subsidy_VND | D-Member_Bonus_5Pct_Max300K | Escalation_Required |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DGP_UP_01 | iPhone 13 Pro Max 128GB | Loai 1 - Dep khong tray, pin >= 90% | 13500000 | 0 | 2000000 | Ap dung (tran 300.000d cho S-Mem) | Gem tư vấn sơ bộ |
| DGP_UP_02 | iPhone 13 Pro Max 128GB | Loai 2 - Tray nhe vien, pin 88% | 13500000 | 1200000 | 2000000 | Ap dung (tran 300.000d cho S-Mem) | Gem tư vấn sơ bộ |
| DGP_UP_03 | iPhone 13 Pro Max 128GB | Loai 3 - Can mop nhe, pin 81% | 13500000 | 2500000 | 1000000 | Ap dung (tran 300.000d cho S-Mem) | Gem tư vấn sơ bộ |
| DGP_UP_04 | Samsung S22 Ultra 256GB | Loai 1 - Dep khong tray, pin >= 90% | 11200000 | 0 | 2500000 | Ap dung (tran 500.000d cho S-VIP) | Gem tư vấn sơ bộ |
| DGP_UP_05 | Samsung S22 Ultra 256GB | Loai 2 - Xuoc nhe lung, chuc nang 100% | 11200000 | 1100000 | 2500000 | Ap dung (tran 500.000d cho S-VIP) | Gem tư vấn sơ bộ |
| DGP_UP_06 | Samsung S22 Ultra 256GB | Loai 4 - Đốm mực màn hình / hỏng bút S-Pen | 11200000 | 5200000 | 0 | Khong ap dung cho may Loai 4 | Chuyển kỹ thuật viên kiểm định |
| DGP_UP_07 | MacBook Air M1 8GB | Loai 1 - Dep 99%, sac < 100 lan | 12000000 | 0 | 1500000 | Ap dung (tran 300.000d cho S-Mem) | Gem tư vấn sơ bộ |
| DGP_UP_08 | iPhone 12 64GB | Loai 4 - Mat FaceID / Thay man linh kien | 6200000 | 3100000 | 0 | Khong ap dung cho may Loai 4 | Chuyển kỹ thuật viên kiểm định |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết lập hệ công thức 4 bước chuẩn xác để tính **Số tiền khách cần bù thêm dự kiến** khi lên đời máy mới: (1) `Giá thu ròng máy cũ = Base_Buyback - Condition_Deduction`; (2) `Thưởng thêm D-Member = MIN(Giá thu ròng x 5%, Trần hạng thẻ)` (chỉ áp cho Loại 1 - 3); (3) `Tổng giá trị hỗ trợ thu cũ = Giá thu ròng + Brand_Subsidy + Thưởng D-Member`; (4) `Số tiền bù dự kiến = Giá máy mới - Tổng giá trị hỗ trợ thu cũ`.
2. Soạn thảo tệp **Knowledge Base hoàn chỉnh** (`DGP_TradeIn_Calculator_KB.md`) chứa bảng dữ liệu, quy tắc 4 phân hạng ngoại quan, điều kiện tài khoản iCloud/Samsung Account chính chủ đã thoát sạch và công thức tính mẫu.
3. Thiết kế bản `Instructions 4 khối` (quy định rõ chữ 'giá dự kiến tham khảo' và nhắc khách sao lưu dữ liệu, thoát tài khoản bảo mật trước khi ra quầy), sau đó khởi tạo Gem nạp tệp `Knowledge Base` trên `Gem manager` và kiểm thử 2 kịch bản (máy trầy nhẹ đủ điều kiện lên đời và máy bị đốm mực màn hình).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Công thức 4 bước và lời giải chuẩn cho kịch bản (a).
  - (2) Tệp `DGP_TradeIn_Calculator_KB.md`.
  - (3) Bản `Instructions 4 khối` nạp trên Gemini Gems kèm nhật ký kiểm thử thực tế 2 kịch bản phân hạng máy cũ và đánh giá độ chính xác.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết lập hệ công thức 4 bước chuẩn xác để tính **Số tiền khách (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo tệp **Knowledge Base hoàn chỉnh** (35% - 3.5 điểm):**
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

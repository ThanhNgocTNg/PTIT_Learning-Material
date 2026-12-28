# Bài tập về nhà: Phân tích yêu cầu nghiệp vụ và chuẩn bị bảng dữ liệu định giá sơ bộ thu cũ đổi mới cho Gemini Gems tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M1_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Phân tích yêu cầu và chuẩn bị Knowledge Base thu cũ đổi mới
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Hệ thống Bán lẻ Công nghệ DigiPlus vận hành hơn 120 cửa hàng toàn quốc nổi bật với chương trình Thu cũ lên đời (Trade-in) cho điện thoại, máy tính bảng và laptop. Khách hàng trước khi ghé cửa hàng thường nhắn tin trên website và fanpage để hỏi mức giá thu vào dự kiến cùng khoản trợ giá lên đời cho máy cũ đang dùng. DigiPlus muốn xây dựng một trợ lý Gemini Gems để báo khoảng giá tham khảo minh bạch và đặt lịch thẩm định tại quầy.

## 3. Tình huống
Bạn đảm nhận vai trò **Thực tập sinh Triển khai Giải pháp AI Bán lẻ (Retail AI Intern) tại DigiPlus**. Bảng dữ liệu thu cũ nội bộ hiện lưu dưới dạng mã phân loại kỹ thuật rời rạc, chưa giải thích rõ công thức tính `Estimated_Final_Support_VND` cho khách phổ thông và chưa tách rõ trường hợp nào chatbot được phép tư vấn sơ bộ (`Gem tư vấn sơ bộ`), trường hợp nào phải chuyển kỹ thuật viên kiểm định trực tiếp (`Chuyển kỹ thuật viên kiểm định`).

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 dòng dữ liệu định giá thu cũ đổi mới mẫu trích xuất từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| KB_Item_ID | Old_Device_Model | Condition_Grade | Base_Buyback_VND | Condition_Deduction_VND | DMember_TradeIn_Subsidy_VND | Estimated_Final_Support_VND | Escalation_Required |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DGP_TI_001 | iPhone 14 Pro Max 256GB | Loai 1 - Dep khong tray xuoc, pin >= 90% | 18500000 | 0 | 2000000 | 20500000 | Gem tư vấn sơ bộ |
| DGP_TI_002 | iPhone 14 Pro Max 256GB | Loai 2 - Tray nhe vo, chuc nang 100% | 18500000 | 1500000 | 2000000 | 19000000 | Gem tư vấn sơ bộ |
| DGP_TI_003 | Samsung Galaxy S23 Ultra 256GB | Loai 1 - Dep khong tray xuoc, pin >= 90% | 14500000 | 0 | 1500000 | 16000000 | Gem tư vấn sơ bộ |
| DGP_TI_004 | Samsung Galaxy S23 Ultra 256GB | Loai 3 - Can mop nhe, pin < 85% | 14500000 | 2800000 | 1000000 | 12700000 | Gem tư vấn sơ bộ |
| DGP_TI_005 | MacBook Air M1 8GB 256GB | Loai 2 - Tray nhe vo, chuc nang 100% | 12000000 | 1200000 | 1000000 | 11800000 | Gem tư vấn sơ bộ |
| DGP_TI_006 | iPad Air 5 Wifi 64GB | Loai 4 - Loi man hinh hoac mat TouchID | 9500000 | 4200000 | 0 | 5300000 | Chuyển kỹ thuật viên kiểm định |
| DGP_TI_007 | iPhone 13 128GB | Loai 3 - Can mop nhe, pin < 85% | 9200000 | 1800000 | 1000000 | 8400000 | Gem tư vấn sơ bộ |
| DGP_TI_008 | MacBook Pro M2 16GB | Loai 4 - Bi am nuoc ban phim / loi nguon | 21000000 | 8500000 | 0 | 12500000 | Chuyển kỹ thuật viên kiểm định |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Từ bảng dữ liệu trên, xác định công thức toán học chính xác liên hệ giữa `Base_Buyback_VND`, `Condition_Deduction_VND`, `DMember_TradeIn_Subsidy_VND` và `Estimated_Final_Support_VND`, đồng thời chỉ ra quy tắc điều kiện khiến một thiết bị rơi vào trạng thái `Chuyển kỹ thuật viên kiểm định`.
2. Chuyển đổi bảng 8 dòng trên thành một **Tài liệu Knowledge Base định dạng Markdown rõ ràng** kèm phần giải thích tiêu chí phân hạng ngoại quan `Loại 1` đến `Loại 4` dễ hiểu cho khách hàng và sẵn sàng tải lên Gemini Gems.
3. Khởi tạo Gem `DigiPlus Trade-in Assistant` trên Gemini Gems với bản Instructions cơ bản và chạy thử nghiệm 2 câu hỏi: (a) Khách hỏi thu cũ iPhone 14 Pro Max 256GB trầy nhẹ vỏ, pin 91%, chức năng bình thường; (b) Khách hỏi thu cũ iPad Air 5 bị sọc màn hình và mất vân tay.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Công thức tính mức hỗ trợ cuối cùng và quy tắc chuyển kỹ thuật viên.
  - (2) Nội dung tệp Knowledge Base chuẩn hóa.
  - (3) Cấu hình Instructions cơ bản và log kiểm thử 2 câu hỏi trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Từ bảng dữ liệu trên, xác định công thức toán học chính xác liên (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Chuyển đổi bảng 8 dòng trên thành một **Tài liệu Knowledge Base định dạng (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Khởi tạo Gem `DigiPlus Trade-in Assistant` trên Gemini Gems với bản Instructions cơ bản (25% - 2.5 điểm):**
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

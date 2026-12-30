# Bài tập về nhà: Phân tích sai số báo giá thu cũ đổi mới của chatbot khi thiếu phân loại ngoại quan máy Loại 1 đến Loại 4 tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M3_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Phân tích lỗi báo giá chatbot Trade-in và tinh chỉnh
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong chương trình Thu cũ lên đời tại DigiPlus, khoảng chênh lệch giá thu mua giữa một chiếc điện thoại `Loại 1` (đẹp không trầy xước, pin >= 90%) với `Loại 3` (cấn móp nhẹ, pin < 85%) hoặc `Loại 4` (ám màn hình, lỗi FaceID) có thể lên tới 3 - 8 triệu đồng. Nhiều khách hàng khi chat chỉ hỏi ngắn gọn 'iPhone 13 Pro Max bên mình thu lại bao nhiêu?' và kỳ vọng mức giá cao nhất trên banner quảng cáo.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Trải nghiệm O2O (Omnichannel CX Analyst) tại DigiPlus**. Báo cáo từ các cửa hàng DigiPlus cho biết 38% khách đặt lịch Trade-in qua chatbot tỏ ra thất vọng khi ra đến quầy vì phiên bản `Gem_Beta` luôn đọc ngay mức giá `Loại 1` cộng tối đa trợ giá mà không hỏi tình trạng pin và vết trầy xước của máy khách. Bạn cần phân tích tập 8 ca chênh lệch thực tế để tìm nguyên nhân sai số và thiết kế lại quy trình hỏi phân loại ngoại quan.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu giá `Gem_Beta` đã báo trên chat với giá thẩm định thực tế tại cửa hàng trích từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Audit_ID | Old_Device_Model | Tinh_Trang_Thuc_Te_Tai_Quay | Gia_Gem_Beta_Bao_VND | Gia_Thuc_Te_Tham_Dinh_VND | Do_Lech_Tuyet_Doi_VND | Khach_Dong_Y_Chot_Don | Loi_Cua_Gem_Beta |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TI_ERR_01 | iPhone 14 Pro Max 256GB | Loai 1 - Dep 99%, pin 92% | 20500000 | 20500000 | 0 | 1 | Khong loi do tinh co trung may Loai 1 |
| TI_ERR_02 | iPhone 14 Pro Max 256GB | Loai 3 - Mop 2 goc vien, pin 81% | 20500000 | 16700000 | 3800000 | 0 | Khong hoi tinh trang vien va % pin, bao nham gia Loai 1 |
| TI_ERR_03 | Samsung S23 Ultra 256GB | Loai 2 - Xuoc dam lung, pin 89% | 16000000 | 14800000 | 1200000 | 1 | Bao gia Loai 1 ma khong kem khoang dao dong Loai 2 |
| TI_ERR_04 | iPad Air 5 Wifi | Loai 4 - Loi mat TouchID, nut kinh goc | 10500000 | 5300000 | 5200000 | 0 | Bo qua cau hoi chuc nang sinh trac hoc & nut kinh |
| TI_ERR_05 | MacBook Air M1 8GB | Loai 3 - Mop goc vo nhom, pin 79% | 13000000 | 10200000 | 2800000 | 0 | Mac dinh cong tro gia cao nhat va gia Loai 1 |
| TI_ERR_06 | Xiaomi 13T Pro | Loai 1 - Dep khong tray, pin 95% | 13500000 | 13500000 | 0 | 1 | Khong loi do may thuc te dat Loai 1 |
| TI_ERR_07 | iPhone 13 128GB | Loai 4 - Man hinh bi am hong nhe | 11200000 | 6100000 | 5100000 | 0 | Khong hoi tinh trang hien thi am o/soc man hinh |
| TI_ERR_08 | Samsung Z Flip5 256GB | Loai 2 - Xuoc nhe ban le, man gập tốt | 12500000 | 11100000 | 1400000 | 1 | Khong canh bao tieu chi kiem tra ban le may man hinh gap |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Đưa dữ liệu vào bảng tính hoặc tính toán trực tiếp: tính **Độ lệch báo giá trung bình** trên toàn bộ 8 ca và riêng trên nhóm **4 ca khách hủy giao dịch tại quầy (`Khach_Dong_Y_Chot_Don = 0`)**, từ đó chỉ ra ngưỡng chênh lệch tâm lý khiến khách hàng rời bỏ giao dịch.
2. Phân tích 3 thiếu sót nghiêm trọng trong thiết kế Instructions của `Gem_Beta` khiến chatbot liên tục tạo kỳ vọng ảo cho khách hàng ở `TI_ERR_02`, `04`, `05`, `07`.
3. Thiết kế **Quy trình Khảo sát Ngoại quan Nhanh 3 câu hỏi (3-Step Quick Grading)** trong Instructions để chatbot phân loại sơ bộ đúng hạng `Loại 1 - 4` và luôn báo giá theo **khoảng ước tính kèm tuyên bố miễn trừ kiểm định phần cứng**.
4. Cập nhật quy trình `3-Step Quick Grading` và nguyên tắc báo khoảng giá tham khảo vào `Instructions` trên `Gemini Gems`, sau đó chạy kiểm thử đối chứng 2 kịch bản máy cũ có trầy xước/pin dưới 85% để chứng minh giảm thiểu độ lệch kỳ vọng giá tại quầy DigiPlus.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Thống kê độ lệch báo giá trung bình và tương quan với tỷ lệ chốt đơn.
  - (2) Phân tích 3 lỗ hổng thiết kế của `Gem_Beta`.
  - (3) Bộ câu hỏi 3-Step Quick Grading và quy tắc trình bày khoảng giá cho Gem mới.
  - (4) Minh chứng kiểm thử quy trình `3-Step Quick Grading` trên Gemini Gems và phân tích tác động cải thiện tỷ lệ đồng thuận chốt đơn tại quầy.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Đưa dữ liệu vào bảng tính hoặc tính toán trực tiếp (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Phân tích 3 thiếu sót nghiêm trọng trong thiết kế Instructions của `Gem_Beta` khiến (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế **Quy trình Khảo sát Ngoại quan Nhanh 3 câu hỏi (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Cập nhật quy trình `3-Step Quick Grading` và nguyên tắc báo khoảng giá tham (20% - 2.0 điểm):**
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

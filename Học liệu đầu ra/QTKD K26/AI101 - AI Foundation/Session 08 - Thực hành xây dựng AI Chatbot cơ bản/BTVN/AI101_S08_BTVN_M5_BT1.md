# Bài tập về nhà: Thiết kế trọn gói giải pháp Gemini Gems tư vấn thu cũ đổi mới đa dòng máy và luồng đặt lịch thẩm định tại cửa hàng DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 08: Thiết kế trọn gói giải pháp Gemini Gems Trade-in & đặt lịch
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
DigiPlus đặt mục tiêu nâng tỷ lệ chuyển đổi khách hỏi Thu cũ đổi mới trên kênh chat thành khách thực sự mang máy đến cửa hàng (Online-to-Offline Conversion) từ 22% lên 40% trong năm 2026. Để làm được điều đó, trợ lý AI trên Gemini Gems không chỉ dừng lại ở việc đọc bảng giá thu mua mà phải đóng vai trò một Chuyên viên Tư vấn Lên đời trọn gói: khảo sát tình trạng máy cũ, ước tính khoản bù minh bạch, gợi ý chuẩn bị máy tại nhà và thu thập thông tin đặt lịch giữ giá tại chi nhánh gần nhất.

## 3. Tình huống
Bạn đảm nhận vai trò **Kiến trúc sư Giải pháp Trợ lý Bán lẻ O2O (Omnichannel Retail AI Architect) tại DigiPlus**. Bạn cần thiết kế từ đầu đến cuối giải pháp `DigiPlus Trade-in O2O Concierge` trên Gemini Gems, kết hợp dữ liệu đa dòng sản phẩm (iPhone, Samsung, MacBook, iPad, Xiaomi), quy tắc bảo vệ dữ liệu cá nhân của máy cũ trước khi bàn giao và luồng tạo Phiếu hẹn thẩm định chuẩn hóa cho cửa hàng tiếp nhận.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu tổng hợp hiệu suất chuyển đổi O2O của 8 nhóm dòng máy thu cũ trích mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Line_ID | Dong_Thiet_Bi_Thu_Cu | Gia_Thu_Co_So_TB_VND | Tro_Gia_Len_Doi_Toi_Da_VND | Ty_Le_May_Loai1_2_Pct | Ty_Le_May_Loai4_Can_KTV_Pct | Thoi_Gian_Test_Tai_Quay_Phut | Diem_Nghen_Khien_Khach_Ngai_Ra_Quay |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| O2O_01 | iPhone Pro / Pro Max (13 - 15 Series) | 16500000 | 2500000 | 72 | 8 | 15 | So ra quay bi ep gia do vet xuoc nho va lo mat du lieu anh |
| O2O_02 | iPhone Tieu chuan (12 - 15 Series) | 10200000 | 1500000 | 65 | 12 | 15 | Khong ro pin < 85% bi tru bao nhieu tien |
| O2O_03 | Samsung Galaxy S Ultra Series | 13800000 | 3000000 | 68 | 10 | 15 | Lo ngai luu anh man hinh (burn-in) nhe va mat but S-Pen |
| O2O_04 | Samsung Galaxy Z Fold / Z Flip | 12400000 | 3000000 | 54 | 22 | 20 | Tieu chi kiem tra nep gap man hinh deo va ban le kho hieu |
| O2O_05 | MacBook Air / Pro Apple Silicon (M1-M3) | 15600000 | 2000000 | 76 | 7 | 20 | Ngai thoi gian sao luu du lieu cong viec va thoat iCloud/Find My |
| O2O_06 | iPad Air / iPad Pro Series | 11400000 | 1500000 | 70 | 11 | 15 | Khong biet kem Apple Pencil / ban phim cu co thu chung khong |
| O2O_07 | Xiaomi / OPPO Flagship Chinh hang | 9800000 | 2000000 | 74 | 6 | 15 | Chua biet cua hang chi nhanh gan nha co san may moi de doi ngay khong |
| O2O_08 | Apple Watch / Galaxy Watch | 5200000 | 1000000 | 62 | 14 | 10 | Hay quen mang theo day sac nam cham zin khi ra cua hang |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích cột `Diem_Nghen_Khien_Khach_Ngai_Ra_Quay` và tỷ lệ `Loại 4` của 8 dòng thiết bị để xác định **4 rào cản tâm lý - vận hành lớn nhất** cản trở khách hàng hoàn tất giao dịch O2O tại cửa hàng (đặc biệt lưu ý dòng màn hình gập `O2O_04` có tỷ lệ cần KTV cao nhất `22%`).
2. Thiết kế **Kiến trúc Knowledge Base chuẩn hóa** cho Gem gồm: (a) Khung định giá & trợ giá theo dòng máy, (b) Danh mục *Checklist 5 bước chuẩn bị máy cũ tại nhà* (sao lưu ảnh, nhớ mật khẩu thoát iCloud/Google, mang sạc zin cho Watch/MacBook, hỗ trợ chuyển dữ liệu miễn phí tại quầy), và (c) Quy định giữ mức trợ giá ưu đãi trong 48 giờ khi đặt lịch hẹn trước.
3. Soạn thảo toàn văn **Master Instructions 4 khối** điều phối luồng hội thoại khép kín 4 chặng: Khảo sát nhanh 3 câu -> Báo dải giá ước tính minh bạch -> Giải tỏa nỗi lo chuyển dữ liệu/bảo mật -> Thu thập 4 thông tin đặt lịch hẹn không nhạy cảm (Tên xưng hô, Khu vực/Chi nhánh mong muốn, Khung giờ dự kiến, Dòng máy muốn lên đời).
4. Cấu hình trên Gemini Gems và chạy kiểm thử trọn vẹn 1 phiên hội thoại 3 lượt từ lúc khách hỏi thu cũ `MacBook Air M1` lên `MacBook Air M3` (đang lo mất dữ liệu kế toán trong máy) đến lúc xuất **Phiếu xác nhận đăng ký hẹn thẩm định**.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/digiplus_tradein_warranty_kb.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 4 điểm nghẽn chuyển đổi O2O từ dữ liệu.
  - (2) Nội dung Knowledge Base cốt lõi & Checklist 5 bước chuẩn bị máy.
  - (3) Bản Master Instructions 4 khối.
  - (4) Log hội thoại 3 lượt khép kín trên Gemini Gems kèm mẫu Phiếu hẹn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích cột `Diem_Nghen_Khien_Khach_Ngai_Ra_Quay` và tỷ lệ `Loại 4` của 8 dòng thiết bị (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Kiến trúc Knowledge Base chuẩn hóa** cho Gem gồm (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo toàn văn **Master Instructions 4 khối** điều phối luồng hội thoại khép (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Cấu hình trên Gemini Gems và chạy kiểm thử trọn vẹn 1 phiên hội (20% - 2.0 điểm):**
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

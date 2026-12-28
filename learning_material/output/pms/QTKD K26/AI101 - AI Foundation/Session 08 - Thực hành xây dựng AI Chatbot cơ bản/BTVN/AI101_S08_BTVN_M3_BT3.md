# Bài tập về nhà: Phân tích lỗi cộng dồn sai quy định giữa trợ giá D-Member, voucher thanh toán và chương trình trả góp tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Phân tích quy tắc kết hợp khuyến mãi, D-Member & trả góp
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khi chốt đơn một chiếc flagship trị giá 25 - 35 triệu đồng tại DigiPlus, khách hàng thường muốn áp dụng cùng lúc mọi ưu đãi hiện có: chiết khấu hạng thẻ D-Member, đặc quyền S-Student, trợ giá Thu cũ lên đời, giảm thêm qua cổng thanh toán QR/thẻ tín dụng ngân hàng và trả góp 0% lãi suất. Trong bán lẻ công nghệ biên lợi nhuận mỏng, quy tắc 'Ưu đãi nào được cộng dồn, ưu đãi nào loại trừ nhau' được kiểm soát cực kỳ nghiêm ngặt.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Chính sách Giá & Khuyến mãi Số (Pricing & Promo AI Analyst) tại DigiPlus**. Kiểm tra nhật ký trò chuyện tuần qua cho thấy chatbot thử nghiệm đã tự ý cộng tất cả các khoản giảm giá lại với nhau ở 5/8 phiên tư vấn, làm tổng mức giảm vượt trần cho phép tới hơn 1,5 triệu đồng/đơn và dẫn đến khiếu nại gay gắt tại quầy thu ngân. Bạn cần phân tích nhật ký lỗi cộng dồn này để xây dựng bảng ma trận tương thích khuyến mãi chuẩn cho Gemini Gems.

## 4. Dữ liệu / Thông tin đầu vào
Bảng nhật ký 8 phiên tính tổ hợp ưu đãi trên chatbot đối chiếu quy định thu ngân DigiPlus (mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`):

<div class="overflow-x-auto">

| Combo_ID | To_Hop_Khach_Yeu_Cau_Ap_Dung | Quy_Tac_Thu_Ngan_Chuan_DigiPlus | Muc_Giam_Bot_Tu_Cong_VND | Muc_Giam_Hop_Le_Thuc_Te_VND | Sai_So_Cong_Don_VND | Ket_Qua_Kiem_Toan | Nguyen_Nhan_Loi_Logic |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CMB_01 | Gia niem yet + Chiet khau S-VIP (tran 500k) + Thu cu len doi | Duoc cong don S-VIP va Tro gia Trade-in | 2500000 | 2500000 | 0 | PASS | Cong don hop le giua D-Member va Trade-in |
| CMB_02 | Chiet khau S-VIP (1.5%) + Uu dai S-Student (3% toi da 500k) | Khong cong don S-VIP va S-Student; chi chon 1 muc cao hon | 950000 | 500000 | 450000 | FAIL | Cong ca hai che do dinh danh khach hang tren 1 san pham |
| CMB_03 | San pham dang chạy Deal Flash Sale cuoi tuan + Chiet khau D-Member | Deal Flash Sale giá sốc khong ap dung dong thoi D-Member & S-Student | 800000 | 0 (ngoai gia Flash Sale) | 800000 | FAIL | Khong kiem tra co loai tru cua chuong trinh Flash Sale |
| CMB_04 | Mua thang The tin dung giam 1.000.000d + Tra gop 0% qua Cong ty tai chinh | Phuong thuc thanh contradictory: The tin dung khac Vay cong ty tai chinh | 1000000 | 0 | 1000000 | FAIL | Ghep ưu đãi thẻ ngân hàng vào hồ sơ vay công ty tài chính |
| CMB_05 | Tra gop 0% qua The tin dung (Kredivo/POS) + Tro gia Trade-in | Duoc ap dung Trade-in, khoan con lai quet tra gop the tin dung (co the mat phi chuyen doi ky han tuy ngan hang) | 2000000 | 2000000 | 0 | PASS | Giai thich dung phan bu chenh lech quet tra gop |
| CMB_06 | 2 Voucher thanh toan cua 2 ngan hang khac nhau tren cung 1 hoa don | Moi hoa don chi ap dung toi da 01 uu dai cong thanh toan/ngan hang | 2000000 | 1000000 | 1000000 | FAIL | Cho phep ghep 2 uu dai thanh toan ngan hang cung luc |
| CMB_07 | Phieu mua hang Sinh nhat S-VIP (500k) + Deal Xa kho may trung bay | Phieu sinh nhat chi ap dung hang moi nguyen seal gia thuong, khong ap hang xa kho | 500000 | 0 | 500000 | FAIL | Quen dieu kien loai tru hang trung bay/xa kho cua PMH sinh nhat |
| CMB_08 | Chiet khau S-Mem (tran 300k) + Uu dai thanh toan VNPAY-QR 200k (hang gia thuong) | Duoc cong don D-Member voi 01 uu dai cong thanh toan | 500000 | 500000 | 0 | PASS | Cong don hop le hang gia thuong |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thống kê tổng sai số cộng dồn trên 5 ca `FAIL` (`CMB_02`, `03`, `04`, `06`, `07`), tính sai số trung bình mỗi đơn lỗi và chỉ ra thiệt hại biên lợi nhuận nếu mỗi ngày có 50 đơn hàng tại quầy bị khách yêu cầu bù giá theo lời hứa sai của chatbot.
2. Từ 8 trường hợp trên, đúc kết **4 quy tắc loại trừ & cộng dồn bất biến (Stacking & Exclusion Rules)** trong chính sách bán lẻ của DigiPlus để chuẩn hóa vào Knowledge Base.
3. Thiết kế **Thuật toán kiểm tra tính hợp lệ ưu đãi 4 bước** viết bằng ngôn ngữ tự nhiên rõ ràng trong Instructions để Gemini Gems tự động lọc bỏ các cặp ưu đãi xung đột trước khi báo tổng tiền tạm tính cho khách.
4. Cấu hình tệp quy tắc `Stacking & Exclusion` cùng quy trình kiểm tra 4 bước lên `Gemini Gems`, sau đó chạy kiểm thử 2 giỏ hàng phức hợp có đồng thời chiết khấu hạng thẻ thành viên, mã giảm giá thanh toán và yêu cầu trả góp 0% để xác minh trợ lý lọc bỏ đúng ưu đãi xung đột.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Lượng hóa sai số cộng dồn và ước tính rủi ro tài chính.
  - (2) 4 quy tắc Stacking & Exclusion chuẩn hóa vào KB.
  - (3) Quy trình kiểm tra 4 bước trong Instructions của Gemini Gems.
  - (4) Minh chứng kiểm thử thực tế 2 bài toán giỏ hàng gộp ưu đãi trên Gemini Gems đảm bảo không phát sinh sai số cộng dồn vượt trần.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thống kê tổng sai số cộng dồn trên 5 ca `FAIL` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Từ 8 trường hợp trên, đúc kết **4 quy tắc loại trừ & cộng (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế **Thuật toán kiểm tra tính hợp lệ ưu đãi 4 bước** viết (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Cấu hình tệp quy tắc `Stacking & Exclusion` cùng quy trình kiểm tra 4 (20% - 2.0 điểm):**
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

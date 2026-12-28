# Bài tập về nhà: Thiết kế kiến trúc Knowledge Base phân lớp và bộ tiêu chuẩn nghiệm thu Gem tư vấn dịch vụ hậu mãi tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M5_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Tổng hợp Session 07: Kiến trúc Knowledge Base phân lớp & nghiệm thu Gem hậu mãi
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Dịch vụ hậu mãi tại Aurelia Jewelry bao gồm gần 40 nghiệp vụ chi tiết trải rộng trên 4 thương hiệu con trong hệ sinh thái: `Aurelia Jewelry Gold` (vàng trang sức), `PNJSilver` (trang sức bạc), `CAO Fine Jewellery` (trang sức cao cấp thượng lưu) và `Aurelia Jewelry Watch` (đồng hồ chính hãng). Nếu tích hợp quá tải thông tin toàn bộ 40 quy trình của cả 4 thương hiệu vào một tệp văn bản dài hàng chục trang không phân lớp, Gemini Gems dễ bị nhiễu ngữ cảnh (Context Confusion) và trích xuất nhầm chế độ bảo hành VIP của `CAO` sang `PNJSilver`.

## 3. Tình huống
Bạn đảm nhận vai trò **Kiến trúc sư Giải pháp Quản trị Tri thức AI (AI Knowledge Architecture Lead) tại Aurelia Jewelry**. Giám đốc Khối Dịch vụ Hậu mãi giao bạn thiết kế lại Kiến trúc Knowledge Base phân lớp gồm các tệp tri thức độc lập nhưng liên kết logic trên Gemini Gems (giới hạn tối đa số tệp tối ưu trên mỗi Gem), kết hợp với cơ chế định tuyến thương hiệu trong Instructions và bộ tiêu chuẩn nghiệm thu chất lượng đầu ra.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đặc tả 8 khối tài liệu hậu mãi thuộc 4 thương hiệu con tại Aurelia Jewelry tổng hợp từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Doc_Code | Thuong_Hieu_Con | Noi_Dung_Tai_Lieu_Goc | So_Trang_Tho | Muc_Trung_Lap_Thuat_Ngu | Thoi_Gian_Cam_Ket_Xu_Ly | Dac_Thu_Phan_Biet_Quan_Trong | Consistency_Current_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DOC_AF_01 | Aurelia Jewelry Gold | Lam sach, xi ma, han noi & chinh ni vang 10K/14K/18K/24K | 18 | Cao (cung dung tu 'xi ma', 'lam sach') | Tai quay 30p hoac Xuong 05-07 ngay | Mien phi lam sach tron doi; xi ma free 6 thang dau cho vang trang | 7.4 |
| DOC_AF_02 | Aurelia Jewelry Gold | Bao hanh trang suc dinh kim cuong, da mau & ngoc trai | 14 | Trung binh | Xuong kim hoan 05-10 ngay | Phan loai nghiem ngat da cam rung sieu am (Ngoc trai, Emerald, Opal) | 7.1 |
| DOC_AF_03 | PNJSilver | Quy dinh danh bong, xi ma va sua chua trang suc bac | 10 | Rat cao voi Aurelia Jewelry Gold | Tai quay 30p hoac Xuong 05-07 ngay | Danh bong mien phi 3 thang (VIP 12 thang); xi ma bac thu phi tu dau | 6.5 |
| DOC_AF_04 | CAO Fine Jewellery | Che do cham soc dac quyen trang suc thuong luu CAO | 12 | Cao voi Aurelia Jewelry Gold | Uu tien VIP 03-05 ngay | Bao hanh lam moi, xi ma mien phi 24 thang va dich vu giao nhan tan noi | 6.8 |
| DOC_AF_05 | Aurelia Jewelry Watch | Bao hanh may dong ho, thay pin & danh bong vo day kim loai | 16 | Thap - Trung binh | Trung tam BH 07-14 ngay | Thay pin mien phi tron doi (dong ho mua tai Aurelia Jewelry); khong bao hanh vo kinh vo | 7.8 |
| DOC_AF_06 | Dung chung toan he thong | Quy trinh tra cuu ERP khi mat hoa don & xac thuc chinh chu | 8 | Dung chung 4 thuong hieu | Tai quay 5-10 phut | Xac thuc SDT + CCCD chinh chu hoac OTP chu don hang tang qua | 8.2 |
| DOC_AF_07 | Dung chung toan he thong | Bieu gia dich vu sua chua ngoai bao hanh nam 2026 | 11 | Cao (nhieu dong gia chi tiet) | Cap nhat theo nam | Bang phi han laser, gan da CZ roi, xi ma het han mien phi | 7.0 |
| DOC_AF_08 | Dung chung toan he thong | Quy tac tu choi hang gia, hang ngoai he thong & an toan PII | 6 | Thap | Tuc thoi tren chat | Rao chan phap ly, bao mat PII va chuyen tiep Cua hang truong | 8.5 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích nguyên nhân khiến điểm nhất quán hiện tại (`Consistency_Current_10`, trung bình `7,41/10`) bị kéo tụt mạnh nhất ở `DOC_AF_03` (`6,5`) và `DOC_AF_04` (`6,8`) do hiện tượng **trùng lặp thuật ngữ chéo thương hiệu** ('đánh bóng', 'xi mạ' có thời hạn miễn phí khác hẳn nhau giữa `PNJSilver`, `Aurelia Jewelry Gold` và `CAO`).
2. Thiết kế **Kiến trúc đóng gói Knowledge Base tối ưu gồm đúng 5 tệp chuẩn Markdown** để đính kèm vào Gemini Gems (hợp nhất logic từ 8 tài liệu thô 95 trang xuống 5 tệp tinh gọn, gắn thẻ tiền tố thương hiệu `[AUR_GOLD]`, `[PNJSILVER]`, `[CAO]`, `[AUR_WATCH]`, `[CORE_SOP]` trong từng tiêu đề mục để triệt tiêu nhầm lẫn truy xuất).
3. Soạn thảo bản **Master Instructions 4 khối** sử dụng kỹ thuật *Brand-Tag Routing*: buộc Gem xác định chính xác thương hiệu con trước khi tra cứu thẻ `[BRAND_TAG]` tương ứng trong Knowledge Base và báo rõ thời gian xử lý tại quầy so với gửi xưởng.
4. Xây dựng **Bộ tiêu chuẩn nghiệm thu 4 chiều (Acceptance Rubric)** và chạy kiểm thử 1 câu hỏi đối chiếu trực tiếp quyền lợi xi mạ giữa nhẫn `PNJSilver`, nhẫn vàng trắng `Aurelia Jewelry Gold` và nhẫn `CAO Fine Jewellery` trên Gemini Gems.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/aurelia_policy_kb_and_testcases.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Chẩn đoán hiện tượng nhiễu ngữ cảnh chéo thương hiệu.
  - (2) Thiết kế cấu trúc 5 tệp Knowledge Base gắn thẻ `[BRAND_TAG]`.
  - (3) Bản Master Instructions 4 khối.
  - (4) Bộ tiêu chuẩn nghiệm thu và log kiểm thử so sánh 3 thương hiệu trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích nguyên nhân khiến điểm nhất quán hiện tại (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Kiến trúc đóng gói Knowledge Base tối ưu gồm đúng 5 tệp (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo bản **Master Instructions 4 khối** sử dụng kỹ thuật *Brand-Tag Routing* (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Xây dựng **Bộ tiêu chuẩn nghiệm thu 4 chiều (20% - 2.0 điểm):**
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

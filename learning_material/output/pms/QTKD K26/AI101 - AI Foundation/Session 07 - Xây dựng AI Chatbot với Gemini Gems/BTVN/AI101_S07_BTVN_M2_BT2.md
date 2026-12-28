# Bài tập về nhà: Thiết kế cơ chế hỏi làm rõ khi khách hàng thiếu hóa đơn điện tử hoặc phiếu bảo hành trên Gemini Gems tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M2_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 1, Lesson 2 & Lesson 3: Xử lý trường hợp thiếu thông tin / mất hóa đơn
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong thực tế vận hành tại Aurelia Jewelry, rất nhiều khách hàng mang trang sức được tặng sinh nhật, của hồi môn hoặc trang sức mua từ nhiều năm trước đến cửa hàng mà không còn giữ hóa đơn giấy hay nhớ mã tra cứu hóa đơn điện tử. Khác với câu hỏi tiêu chuẩn đủ dữ kiện, nhóm tình huống `Edge_Case_Missing_Invoice` đòi hỏi trợ lý AI phải biết đặt câu hỏi gợi mở đúng quy trình định danh thay vì vội vàng từ chối hoặc hứa hẹn thu đổi như có hóa đơn.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Thiết kế Hội thoại Hậu mãi (After-Sales Conversational Designer) tại Aurelia Jewelry**. Báo cáo kiểm thử cho thấy khi khách nói 'Mình được tặng sợi dây chuyền Aurelia Jewelry nhưng không có hóa đơn thì đổi mẫu khác được không?', phiên bản Gem hiện tại trả lời thẳng tỷ lệ 90% như khách chính chủ có hóa đơn, gây tranh cãi tại quầy khi thu ngân không tra cứu được lịch sử giao dịch trên hệ thống ERP. Bạn cần thiết kế luồng hỏi làm rõ phân nhánh và cập nhật đồng bộ Knowledge Base + Instructions.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản thiếu hóa đơn/chứng từ thực tế trích xuất và chi tiết hóa từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Edge_ID | Tinh_Huong_Thieu_Chung_Tu | Kha_Nang_Tra_Cuu_Tren_ERP | Quy_Dinh_Xu_Ly_Chuan_PNJ | Ty_Le_Hoac_Huong_Ap_Dung | Can_Xac_Minh_Tai_Quay | Test_Result_Muc_Tieu | Consistency_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MISS_01 | Chinh chu mua nhung xoa mat SMS hoa don dien tu | Tra cuu duoc qua SDT + CCCD chinh chu | Khoi phuc lich su giao dich tren ERP, ap dung chinh sach thu doi tieu chuan | 90% doi moi / 80% thu mua (vang 18K > 48h) | Doi chieu CCCD khop ten khach hang tren ERP | PASS | 9.4 |
| MISS_02 | Nguoi duoc tang trang suc vang 18K, nho SDT nguoi mua tang | Tra cuu duoc don hang goc nhung khac ten nguoi dung giao dich | Bao hanh lam sach mien phi; neu thu mua/doi mau can xac nhan OTP hoac di cung chu don hang goc | Bao ve quyen so huu va thong tin nguoi mua | Xac thuc dong thuan cua nguoi mua tren he thong | PASS | 9.2 |
| MISS_03 | Nguoi duoc tang, khong co hoa don va khong biet SDT nguoi mua | Khong tra cuu duoc lich su giao dich tren ERP | Kiem tra khac dau logo Aurelia Jewelry va do pho quang; thu mua theo khung vang khong ro hoa don | Tinh theo trong luong vang thuc te x don gia thu mua nguyen lieu | Do tuoi vang bang may quang pho tai cua hang | PASS | 9.3 |
| MISS_04 | Trang suc mua truoc nam 2018 chi co giay dam bao viet tay bi mo | Du lieu cu chua dong bo du tren app | Tiep nhan giay viet tay + kiem tra ma khac san pham de doi chieu luu tru cua hang | Xet duyet theo quy che chuyen doi hoa don cu | Cua hang truong kiem tra va xac nhan | PASS | 9.0 |
| MISS_05 | Kim cuong GIA mua tai Aurelia Jewelry, co SDT mua hang nhung mat giay GIA | Tra cuu duoc ma so laser canh vien tren ERP | Soi ma laser canh vien; gui giam dinh cap lai chung thu tai Aurelia Jewelry Lab (co thu phi) truoc khi thu doi | Tru phi giam dinh, sau do ap dung quy che thu doi | Soi kinh hien vi ngoc hoc tai quay | PASS | 9.1 |
| MISS_06 | Kim cuong khong hoa don, khong giay GIA, khong ro mua o dau | Khong co du lieu tren he thong Aurelia Jewelry | Tu choi thu đổi theo quy che Aurelia Jewelry; huong dan khach gui giam dinh doc lap tai Aurelia Jewelry Lab neu co nhu cau | Khong bao ty le thu doi qua chat | Chi nhan dich vu giam dinh tai trung tam | PASS | 9.5 |
| MISS_07 | Trang suc Vang trang Aurelia Jewelry mat hoa don chi muon mang di lam sach | Khong bat buoc hoa don cho dich vu lam sach sieu am | Kiem tra dung dau khac thuong hieu Aurelia Jewelry tren san pham la duoc lam sach mien phi | Mien phi 100% lam sach sieu am | Nhan vien quay kiem tra dau moc Aurelia Jewelry | PASS | 9.4 |
| MISS_08 | Khach khong co hoa don nhung yeu cau xuat lai hoa don VAT ten cong ty | Qua thoi diem phat hanh hoa don dien tu trong ngay giao dich | Khong the xuat bu hoa don VAT cho giao dich cu khong dang ky ngay luc mua | Chi ho tro in sao phieu lich su mua hang neu chinh chu | Giai thich quy dinh thue ve thoi diem lap hoa don | PASS | 9.3 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích 8 kịch bản trên để xây dựng **Cây quyết định 3 câu hỏi làm rõ (Clarification Decision Tree)** mà Gemini Gems phải hỏi khách hàng khi nghe thông báo 'mất/không có hóa đơn': (1) Nhu cầu của khách là bảo hành làm sạch hay thu mua/đổi mẫu? (2) Khách là chính chủ mua hàng hay được tặng (có nhớ SĐT người mua không)? (3) Dòng sản phẩm là trang sức vàng thường hay kim cương kiểm định GIA?
2. Biên soạn tài liệu phụ lục Knowledge Base `AUR_Missing_Invoice_SOP.md` chuẩn hóa đầy đủ 8 trường hợp ngoại lệ trên để bổ sung vào nguồn tri thức của Gemini Gems.
3. Cập nhật bản `Instructions 4 khối` với quy tắc hỏi làm rõ trước khi báo tỷ lệ (`Clarification-First`), nạp kèm phụ lục `Knowledge Base` vào `Gem manager` và chạy kiểm thử hội thoại 2 lượt trong khung `Preview` cho 2 kịch bản (khách được tặng trang sức 18K muốn bán tiền mặt và khách mất hóa đơn muốn làm sạch nhẫn).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Cây quyết định 3 câu hỏi làm rõ.
  - (2) Nội dung phụ lục `AUR_Missing_Invoice_SOP.md`.
  - (3) Bản `Instructions 4 khối` tích hợp cơ chế hỏi làm rõ và nhật ký kiểm thử hội thoại 2 lượt trên khung `Preview` của Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích 8 kịch bản trên để xây dựng **Cây quyết định 3 câu (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên soạn tài liệu phụ lục Knowledge Base `AUR_Missing_Invoice_SOP.md` chuẩn hóa đầy đủ 8 (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Cập nhật bản `Instructions 4 khối` với quy tắc hỏi làm rõ trước khi (25% - 2.5 điểm):**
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

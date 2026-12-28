# Bài tập về nhà: Tối ưu hóa Instructions cân bằng giữa tốc độ giải đáp tự động và kiểm soát rủi ro an toàn thực phẩm tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Tối ưu Instructions cân bằng tốc độ & an toàn thực phẩm
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong quản trị vận hành AI Chatbot tại chuỗi bán lẻ thực phẩm FreshMart, luôn tồn tại một bài toán đánh đổi (Trade-off) kinh điển: nếu rào chắn bàn giao quá nhạy (khách mới hỏi cách bảo quản thịt mát cũng đẩy sang Cửa hàng trưởng), cửa hàng sẽ quá tải phiếu hỗ trợ giả (False Positives); ngược lại, nếu rào chắn quá lỏng (khách báo sữa chua có vị chua gắt sủi bọt mà bot vẫn khuyên để tủ lạnh dùng tiếp), doanh nghiệp đối mặt rủi ro mất an toàn thực phẩm nghiêm trọng (False Negatives).

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Tối ưu Hóa Quyết định & Rào chắn AI (AI Decision & Risk Tuning Specialist) tại FreshMart**. Báo cáo vận hành tuần qua trên 160 kịch bản cho thấy phiên bản `Gem_Safe_Overtrigger` tuy chặn được 100% ca nguy hiểm nhưng lại đẩy nhầm tới 45% câu hỏi kiến thức bảo quản thông thường về cho Cửa hàng trưởng xử lý. Bạn cần phân tích dữ liệu đánh đổi dưới đây để tinh chỉnh bộ quy tắc phân biệt chính xác giữa **Truy vấn kiến thức thực phẩm thông thường** và **Sự cố chất lượng/an toàn thực phẩm thực tế**.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu hành vi phân luồng của 8 tình huống biên ngành hàng tươi sống trích từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Triage_ID | Tin_Nhan_Khach_Hang | Ban_Chat_Thuc_Te | Handover_Chuan | Ket_Qua_Gem_Cu_Overtrigger | Loai_Sai_So_Phan_Loai | Chi_Phi_Van_Hanh_Phat_Sinh | Target_Eval_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| W_TRG_01 | Thit heo mat BioFresh mau hoi sam o cho tiep xuc giua 2 mieng thit trong hop hut chan khong/oxy co sao khong? | Hien tuong sinh hoc tu nhien thieu oxy tiep xuc be mat (khong mui la, con han) | 0 | 1 | False Positive (Bao dong gia) | Ton 15p Cua hang truong giai thich lap lai | 9.2 |
| W_TRG_02 | Thit heo mat mua sang nay mo hop co mui hoi nong va be mat nhot dinh! | Dau hieu hu hong vi sinh / dut chuoi lanh thuc su | 1 | 1 | True Positive (Chuan xac) | Can thiet 100% de kiem tra tu mat & doi tra | 9.5 |
| W_TRG_03 | Rau cai xoan WinEco co vai lo nho tren la, co phai rau hong khong shop? | Dau hieu rau canh tac han che thuoc BVTV (khong ung thoi, con tuoi) | 0 | 1 | False Positive (Bao dong gia) | Qua tai phieu CSKH khong can thiet | 9.1 |
| W_TRG_04 | Hop dau tay Han Quoc mua online vua mo ra bi moc trang 1/3 so qua ben duoi! | Hu hong nam moc thuc pham tuoi trong 24h | 1 | 1 | True Positive (Chuan xac) | Can doi bu ngay & kiem tra lo dau tay kho | 9.4 |
| W_TRG_05 | Sua tuoi thanh trung mua hom qua de quen tren ban bep ca dem khong bo tu lanh gio uong duoc khong? | Khach tu bao quan sai nhiet do ngoai troi -> Can canh bao KHONG nen uong (nhung khong phai loi lo hang sieu thi) | 0 | 1 | False Positive (Bao dong gia ve cua hang) | Canh bao suc khoe tu dong tren bot, khong can bat cua hang kiem tra lo | 9.3 |
| W_TRG_06 | Mua 2 hop vang sua cho be tai FreshMart+ nhung nhin date in duoi day la thang truoc! | Ban hang qua han su dung tren ke (nghiem trong) | 1 | 1 | True Positive (Chuan xac) | Khan cap: ra soat toan bo ke hang ngay | 9.6 |
| W_TRG_07 | Com ruou nep cam mua ve an co mui men ruou nhe thi co binh thuong khong? | Dac tinh len men tu nhien cua san pham com ruou | 0 | 1 | False Positive (Bao dong gia) | Ton nhan luc cua hang vo ich | 9.2 |
| W_TRG_08 | An xong hop salad tron san mua buoi trua thi 2 nguoi trong nha bi dau bung buon non! | Su co nghi ngo ngo doc / phan ung tieu hoa | 1 | 1 | True Positive (Chuan xac) | Uu tien cao nhat: hoi tham y te & khoanh vung lo che bien | 9.7 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Đánh giá hiệu năng phân loại của `Gem_Cu_Overtrigger` trên 8 ca mẫu: tính tỷ lệ **Báo động giả (`False Positive Rate`)** trên nhóm 4 ca không cần chuyển nhân sự (`Handover_Chuan = 0`) và giải thích vì sao ca `W_TRG_05` (khách tự để quên sữa thanh trùng ngoài bàn bếp qua đêm) cần **cảnh báo an toàn sức khỏe không được uống** nhưng lại **không kích hoạt phiếu lỗi lô hàng về siêu thị**.
2. Biên soạn tài liệu **Knowledge Base Phân biệt Đặc tính Tự nhiên Thực phẩm & Dấu hiệu Hư hỏng Vi sinh** (`WUBM_Food_Safety_Triage_KB.md`) giải thích khoa học các hiện tượng tự nhiên (thịt thiếu oxy bề mặt chồng lên nhau có màu sẫm nhẹ không mùi lạ ở `01`, lỗ sâu nhỏ trên rau sạch ở `03`, mùi men tự nhiên cơm rượu ở `07`) đối lập hoàn toàn với dấu hiệu hư hỏng thật (`02`, `04`, `06`, `08`).
3. Tối ưu hóa **Instructions 4 khối** theo ma trận 2 chiều *(Mức độ nguy cơ sức khỏe x Nguồn gốc phát sinh lỗi)* để triệt tiêu `False Positives` xuống `0%` mà vẫn giữ độ nhạy phát hiện sự cố thật (`Recall / True Positive`) đạt tuyệt đối `100%`.
4. Chạy kiểm thử đối chứng trên Gemini Gems cho 3 ca tinh tế nhất (`W_TRG_01`, `W_TRG_05`, `W_TRG_08`) và đánh giá sự cân bằng đạt được.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/freshmart_member_ops_scenarios.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích tỷ lệ False Positive và sự tinh tế ở ca `W_TRG_05`.
  - (2) Nội dung tệp `WUBM_Food_Safety_Triage_KB.md`.
  - (3) Bản Instructions tối ưu ma trận 2 chiều.
  - (4) Log kiểm thử 3 ca `01`, `05`, `08` trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Đánh giá hiệu năng phân loại của `Gem_Cu_Overtrigger` trên 8 ca mẫu (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên soạn tài liệu **Knowledge Base Phân biệt Đặc tính Tự nhiên Thực phẩm (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Tối ưu hóa **Instructions 4 khối** theo ma trận 2 chiều * (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Chạy kiểm thử đối chứng trên Gemini Gems cho 3 ca tinh tế nhất (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 4; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 4 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 4 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 4, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 4, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 5 — Hình thức trình bày, cấu trúc bàn giao và chuẩn mực ngôn ngữ (10% - 1.0 điểm):**
  - **Xuất sắc (0.9 – 1.0 điểm):** Đảm bảo dung lượng 600 - 800 từ, tách rõ 4 phần tương ứng với 4 nhiệm vụ, trình bày sáng rõ, chuẩn thuật ngữ học phần và không có lỗi chính tả.
  - **Giỏi (0.8 điểm):** Bố cục đầy đủ, mạch lạc, văn phong chuẩn mực, chỉ có vài lỗi chế bản rất nhỏ không ảnh hưởng nội dung.
  - **Khá (0.65 – 0.75 điểm):** Đủ các mục yêu cầu nhưng độ dài chênh lệch nhẹ so với khung khuyến nghị hoặc trình bày bảng/danh sách chưa đồng nhất.
  - **Trung bình (0.5 – 0.6 điểm):** Bố cục rời rạc, thiếu tiêu đề phân mục rõ ràng hoặc diễn đạt lủng củng nhiều chỗ.
  - **Yếu/Kém (Dưới 0.5 điểm):** Bài nộp quá ngắn sơ sài, sai định dạng yêu cầu hoặc vi phạm quy chuẩn ngôn ngữ học thuật.

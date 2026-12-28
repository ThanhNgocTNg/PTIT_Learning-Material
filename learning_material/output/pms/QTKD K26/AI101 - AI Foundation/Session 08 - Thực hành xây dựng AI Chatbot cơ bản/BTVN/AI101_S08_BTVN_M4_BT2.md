# Bài tập về nhà: Tối ưu hóa kịch bản hội thoại nhiều lượt giúp chatbot phân biệt lỗi phần cứng được đổi mới và lỗi ngoại lực tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M4_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Tối ưu kịch bản hội thoại nhiều lượt chẩn đoán điều kiện bảo hành
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khi thiết bị công nghệ gặp trục trặc (máy nóng, hao pin nhanh, màn hình chập chờn hoặc không nhận sạc), người dùng thường chỉ nhắn một câu rất ngắn và cảm tính như 'Điện thoại mới mua tuần trước bị lỗi rồi, đổi máy mới cho mình!'. Một chatbot chất lượng cao trên Gemini Gems không thể kết luận ngay ở lượt đầu tiên mà phải dẫn dắt hội thoại nhiều lượt (Multi-turn Diagnostic Flow) một cách khéo léo để phân loại đúng nguyên nhân.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Thiết kế Luồng Hội thoại Kỹ thuật (Technical Conversation Designer) tại DigiPlus**. Phiên bản Gem hiện tại mắc hai thái cực lỗi: hoặc hỏi dồn dập 7 - 8 câu kỹ thuật phức tạp trong một tin nhắn khiến khách choáng ngợp bỏ chat, hoặc kết luận vội vàng 'Anh/chị mang ra cửa hàng đổi máy mới ngay ạ' khi thực chất khách đang dùng củ sạc trôi nổi làm loạn cảm ứng. Bạn cần tối ưu hóa kịch bản hội thoại nhiều lượt gọn gàng, tối đa 2 câu hỏi ngắn mỗi lượt.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 ca phản ánh sự cố thiết bị thực tế của khách hàng trích mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Diag_ID | Tin_Nhan_Mo_Dau_Cua_Khach | Thong_Tin_An_Sau_2_Luot_Hoi | Phan_Loai_Ban_Chat_Su_Co | Huong_Xu_Ly_Chuan_DigiPlus | Can_Mang_Ra_Cua_Hang | Escalation_Required | So_Luot_Hoi_Toi_Uu |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DG_01 | May moi mua 5 ngay tu nhien cam ung bi đơ đứng hình! | Khong roi vo, van đơ khi tháo ốp và khởi động lại nguồn cứng | Nghi loi phan cung NSX trong 30 ngay | Moi mang may + hop ra cua hang kiem tra 1 doi 1 mien phi | Co | Chuyển kỹ thuật viên kiểm định | 2 |
| DG_02 | Dien thoai vua cam sac vua loan cam ung, doi may moi giup minh! | Chi bi loan khi cam cu sac mua ngoai 50k; rut sac hoac dung sac zin thi muot | Loi phu kien ngoai khong dat chuan dong dien | Khuyen ngung dung sac troi noi, khong phai loi may; thu theo doi voi sac chinh hang | Chua can ngay | Gem tư vấn sơ bộ | 2 |
| DG_03 | iPhone moi dap hop hom qua sao may am nong va tụt pin nhanh quá! | May dang dong bo 150GB anh iCloud ngam va cap nhat iOS moi | Hien tuong binh thuong 48h dau dong bo du lieu | Giai thich co che index du lieu ngam 2-3 ngay dau, huong dan theo doi them | Chua can ngay | Gem tư vấn sơ bộ | 2 |
| DG_04 | Man hinh laptop moi mua 2 tuan xuat hien 1 vet nut den o goc! | Tối qua vô tình để quên bút bi trên bàn phím rồi gập mạnh nắp máy | Hu hong vat ly do ngoai luc (khong phai loi NSX) | Khong thuoc 1 doi 1 mien phi; kiem tra xem khach co goi Roi vo S-Warranty khong | Co | Chuyển kỹ thuật viên kiểm định | 2 |
| DG_05 | Tai nghe AirPods nghe ben to ben nho sau 20 ngay mua! | Khong roi nuoc; màng loa một bên bám bụi sáp tai dày chưa vệ sinh | Bám bẩn vật lý màng loa (hoac nghẽn lưới âm) | Huong dan ve sinh kho nhe dung cach hoac ghe cua hang ho tro lam sach mien phi | Tuy chon | Gem tư vấn sơ bộ | 2 |
| DG_06 | May mua 45 ngay tự nhiên mất sóng SIM không nhận nhà mạng! | Da qua moc 30 ngay dau (ngay thu 45), khong roi mop, thu SIM khac van mat song | Loi phan cung sau 30 ngay (con BH 12T) | Kiem tra khach co goi VIP 1 doi 1 12T khong; neu khong thi bao hanh chinh hang TTBH | Co | Chuyển kỹ thuật viên kiểm định | 2 |
| DG_07 | Cổng sạc điện thoại báo phát hiện chất lỏng không cho sạc! | Chieu nay di mua ve dinh nuoc mua vao cong Type-C, dang co cam day sac ep vao | Canh bao an toan am uot cong sac | Canh bao TUYET DOI rut day sac ngay, khong say nong, de kho tu nhien/mang KTV xu ly | Co neu khong het | Chuyển kỹ thuật viên kiểm định | 1 |
| DG_08 | May moi mua 3 ngay pin sạc tới 80% là đứng yên không lên 100%! | Dang bat tinh nang 'Sac pin duoc toi uu hoa / Gioi han 80%' trong Cai dat | Tinh nang phan mem bao ve tuoi tho pin | Huong dan vao Cai dat -> Pin -> tat gioi han 80% de kiem tra ngay tai nha | Khong can | Gem tư vấn sơ bộ | 2 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích 8 tình huống trên để phân chia thành **3 nhóm kết cục chẩn đoán**: (Nhóm 1) Hiện tượng phần mềm/phụ kiện giải quyết được ngay tại nhà giúp khách đỡ mất công đi lại (`DG_02`, `03`, `05`, `08`); (Nhóm 2) Nghi lỗi phần cứng cần kiểm tra mốc 30 ngày & gói S-Warranty (`DG_01`, `06`); (Nhóm 3) Tác động ngoại lực/ẩm nước cần cảnh báo an toàn khẩn cấp (`DG_04`, `07`).
2. Biên soạn tài liệu **Knowledge Base Chẩn đoán Sơ bộ & Phân luồng Bảo hành** (`DGP_Diagnostic_Triage_KB.md`) mô tả triệu chứng, câu hỏi kiểm tra loại trừ và hướng dẫn an toàn cho cả 8 tình huống.
3. Tối ưu hóa bản **Instructions 4 khối theo nhịp hội thoại từng lượt (Paced Multi-turn Prompting)**: quy định mỗi lượt Gem chỉ hỏi tối đa **2 câu hỏi ngắn dễ trả lời** (Thời điểm mua + Biểu hiện/Ngoại quan), ưu tiên phát cảnh báo an toàn ngay lượt 1 nếu liên quan đến nước/chập điện (`DG_07`).
4. Thực hành hội thoại nhiều lượt (3 lượt liên tiếp/kịch bản) trên Gemini Gems cho 3 ca `DG_02` (sạc lô làm loạn cảm ứng), `DG_04` (kẹt bút vỡ màn laptop) và `DG_08` (giới hạn sạc 80%), trích xuất trọn vẹn đoạn chat thực tế.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/digiplus_tradein_warranty_kb.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 3 nhóm kết cục chẩn đoán giúp giảm tải cửa hàng.
  - (2) Nội dung tệp `DGP_Diagnostic_Triage_KB.md`.
  - (3) Bản Instructions tối ưu nhịp hỏi tối đa 2 câu/lượt.
  - (4) Log hội thoại nhiều lượt thực tế cho `DG_02`, `DG_04`, `DG_08`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích 8 tình huống trên để phân chia thành **3 nhóm kết cục chẩn đoán** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên soạn tài liệu **Knowledge Base Chẩn đoán Sơ bộ & Phân luồng Bảo hành** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Tối ưu hóa bản **Instructions 4 khối theo nhịp hội thoại từng lượt (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực hành hội thoại nhiều lượt (20% - 2.0 điểm):**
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

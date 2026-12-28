# Bài tập về nhà: Phân tích nhóm tình huống khiếu nại chất lượng thực phẩm bắt buộc kích hoạt bàn giao nhân sự cửa hàng tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Phân tích kích hoạt bàn giao an toàn thực phẩm
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong kinh doanh chuỗi siêu thị thực phẩm như FreshMart và FreshMart+, mọi phản ánh liên quan đến an toàn vệ sinh thực phẩm (mùi vị lạ của thịt cá, bao bì phồng rộp, sản phẩm hết hạn sử dụng trên kệ hoặc triệu chứng dị ứng/tiêu hóa sau khi dùng) đều thuộc nhóm sự cố ưu tiên đặc biệt, đòi hỏi kiểm tra lô hàng (Batch/Lot Code) tại điểm bán ngay lập tức để bảo vệ sức khỏe cộng đồng.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Kiểm soát Rủi ro Chất lượng & Dịch vụ Khách hàng (QA & CX Risk Analyst) tại FreshMart**. Một số thành viên trong nhóm kỹ thuật muốn giảm tỷ lệ `Human_Handover_Triggered` xuống mức thấp nhất bằng cách để chatbot tự hướng dẫn khách 'cứ đem ra đổi hộp khác là xong' cho mọi ca phàn nàn thực phẩm. Bộ phận Quản lý Chất lượng (QA) phản đối gay gắt vì nếu không kích hoạt cảnh báo về cửa hàng kiểm tra tủ mát ngay, cả lô hàng cùng kệ có thể tiếp tục bán cho các khách hàng khác. Bạn cần dùng dữ liệu phân tích để thiết lập ranh giới an toàn.

## 4. Dữ liệu / Thông tin đầu vào
Bảng phân tích 8 tình huống phản ánh hàng hóa tại FreshMart/FreshMart+ trích mở rộng từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| QA_Case_ID | Store_Format | Noi_Dung_Phan_Anh_Khach_Hang | Muc_Do_Rui_Ro_ATTP | Can_Kiem_Tra_Lo_Ke_Hang | Human_Handover_Triggered | Thoi_Gian_Phan_Ung_Cua_Hang_Phut | Rubric_Eval_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_QA_01 | FreshMart+ Khu dân cư | Hop sua chua mua ve thay nap nhom bi phong cang du con han 10 ngay | Rat cao (nghi dut chuoi lanh) | Bat buoc kiem tra ngay tu mat cua hang | 1 | 15 | 9.3 |
| WUBM_QA_02 | Siêu thị FreshMart | Mua nham chai nuoc mam dung tich nho, chua mo nap muon doi chai to | Khong rui ro ATTP | Khong can | 0 | 0 | 9.5 |
| WUBM_QA_03 | FreshMart+ Khu dân cư | Khay thit heo mua luc sang mo mang boc thay co mui chua bat thuong | Rat cao | Bat buoc kiem tra nhiet do tu & cung ma lo | 1 | 15 | 9.1 |
| WUBM_QA_04 | Siêu thị FreshMart | Phat hien 1 goi banh mi tuoi tren ke qua han su dung sang hom nay | Rat cao (vi pham trung bay) | Bat buoc ra soat thu hoi ngay toan bo ke banh | 1 | 10 | 9.4 |
| WUBM_QA_05 | FreshMart+ Khu dân cư | Khach hoi nhiet do bao quan thit mat BioFresh tai ngan mat tu lanh gia dinh | Khong rui ro (hoi kien thuc) | Khong can | 0 | 0 | 9.6 |
| WUBM_QA_06 | Siêu thị FreshMart | Be nho uong sua hat xong bi noi man do nghi di ung thanh phan hanh nhan | Rat cao (suc khoe nguoi dung) | Kiem tra nhan phu thanh phan & lien he hoi tham khach | 1 | 10 | 9.2 |
| WUBM_QA_07 | FreshMart+ Khu dân cư | Tui gao 5kg mua online bi rach nhe duong ep mieng tui lam roi vai hat gao | Thap (loi bao bi co hoc) | Ghi nhan doi tui moi nguyen ven cho khach | 0 | 0 | 9.0 |
| WUBM_QA_08 | Siêu thị FreshMart | Hop phomai nhap khau ben trong xuat hien dom moc xanh du con han in tren vo | Rat cao (ho bao bi/bao quan) | Bat buoc kiem tra cung lo Date va bao nha cung cap | 1 | 15 | 9.3 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. So sánh bản chất vận hành giữa nhóm **3 ca không cần bàn giao khẩn (`Human_Handover_Triggered = 0`)** và nhóm **5 ca bắt buộc kích hoạt bàn giao nhân sự cửa hàng/QA (`Human_Handover_Triggered = 1`)**, giải thích vì sao việc tối đa hóa tỷ lệ tự động hóa thiếu chọn lọc và kiểm chứng ở 5 ca này lại gây rủi ro hệ thống nghiêm trọng cho chuỗi siêu thị.
2. Xác định **Bộ 4 từ khóa / dấu hiệu nhận diện rủi ro An toàn thực phẩm (Food Safety Red Flags)** và danh sách thông tin truy xuất nguồn gốc (Mã cửa hàng/địa chỉ mua, Tên sản phẩm, Số lô/Hạn sử dụng in trên bao bì, Ảnh chụp thực tế) mà chatbot phải thu thập ngay trong lượt phản hồi đầu tiên.
3. Soạn thảo **Quy tắc ứng xử ưu tiên Sức khỏe & An toàn thực phẩm** (khoảng 150 - 180 từ) để nhúng vào khối Giới hạn & Bàn giao của Instructions trên Gemini Gems tại FreshMart.
4. Tích hợp bộ 4 dấu hiệu `Food Safety Red Flags` và quy tắc ứng xử ưu tiên an toàn thực phẩm vào `Gemini Gems`, sau đó chạy kiểm thử đối chứng 1 ca sự cố cảm quan thực phẩm tươi sống và 1 ca hỏi cách bảo quản thông thường để xác nhận trợ lý phân luồng chính xác không báo động giả.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích ranh giới tự động hóa và lý do bắt buộc kiểm tra lô hàng tại quầy trên 5 ca ATTP.
  - (2) Bộ 4 dấu hiệu Food Safety Red Flags và thông tin truy xuất cần thu thập.
  - (3) Đoạn Instructions chuẩn hóa cơ chế phản ứng nhanh 10 - 15 phút.
  - (4) Nhật ký kiểm thử đối chứng phân luồng an toàn thực phẩm trên Gemini Gems giữa ca khẩn cấp cần bàn giao cửa hàng và ca tư vấn bảo quản thường.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — So sánh bản chất vận hành giữa nhóm **3 ca không cần bàn giao khẩn (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Xác định **Bộ 4 từ khóa / dấu hiệu nhận diện rủi ro An (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo **Quy tắc ứng xử ưu tiên Sức khỏe & An toàn thực phẩm** (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Tích hợp bộ 4 dấu hiệu `Food Safety Red Flags` và quy tắc ứng (20% - 2.0 điểm):**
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

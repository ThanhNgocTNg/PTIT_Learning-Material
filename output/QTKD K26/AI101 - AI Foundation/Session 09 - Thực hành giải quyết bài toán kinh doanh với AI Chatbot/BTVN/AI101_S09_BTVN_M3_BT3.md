# Bài tập về nhà: Phân tích dữ liệu vận hành các ca sai lệch giá niêm yết trên kệ và giá quầy thu ngân tại chuỗi cửa hàng FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M3_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Phân tích dữ liệu sai lệch giá kệ và quầy thu ngân
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Với hơn 10.000 mã hàng hóa (SKU) và hàng trăm chương trình khuyến mãi đảo chiều mỗi kỳ cẩm nang mua sắm 15 ngày tại FreshMart/FreshMart+, đôi khi phát sinh tình huống khách hàng nhìn thấy bảng giá khuyến mãi màu đỏ trên kệ trưng bày thấp hơn số tiền máy POS quét mã vạch tại quầy thu ngân (`Xu ly sai lech gia niem yet ke va quay thu ngan`).

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phân tích Vận hành Bán lẻ (Store Operations Analyst) tại FreshMart**. Khi khách hàng vừa rời quầy thu ngân kiểm tra lại hóa đơn và nhắn lên chatbot phản ánh bị tính đắt hơn giá ghi trên kệ, chatbot hiện tại trả lời lúng túng khiến điểm đánh giá chỉ đạt mức trung bình. Bạn cần phân tích 8 nguyên nhân thực tế gây sai lệch giá kệ - thu ngân từ dữ liệu vận hành để giúp chatbot phân biệt đúng trường hợp nào khách đọc nhầm điều kiện tem giá, trường hợp nào lỗi cửa hàng chưa gỡ tem khuyến mãi hết hạn cần hoàn tiền chênh lệch.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu phân tích 8 ca phản ánh sai lệch giá kệ và quầy thu ngân trích mở rộng từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Price_Case_ID | Store_Format | Mo_Ta_Tinh_Huong_Tai_Quay | Nguyen_Nhan_Goc_Re_Xac_Minh | Invoice_Value_VND | Khoan_Lech_VND | Human_Handover_Triggered | Huong_Giai_Quyet_Chuan_FreshMart |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WUBM_PR_01 | FreshMart+ Khu dân cư | Tem ke ghi giam con 45.000d nhung quet POS ra 58.000d (tem KM het han tu hom qua chua thao) | Loi van hanh cua hang quen go tem KM cu | 240000 | 13000 | 1 | Xin loi khach, xac minh anh tem ke & hoan tra khoan chenh lech 13.000d theo cam ket minh bach |
| WUBM_PR_02 | Siêu thị FreshMart | Tem vang ghi 'Gia Hoi vien WIN 79.000d', gia thuong 99.000d; khach vang lai khong doc SDT WIN bi tinh 99k | Khach vang lai nhin nham gia danh rieng cho Hoi vien WIN | 560000 | 20000 | 0 | Giai thich ro tem 2 muc gia (Gia thuong vs Gia WIN) & huong dan dang ky WIN mien phi |
| WUBM_PR_03 | Siêu thị FreshMart | Bang ghi 'Mua 2 tang 1' sua chua uong, khach chi nhat 2 loc len quay nen khong duoc tru 1 loc | Khach nhat thieu so luong san pham khuyen mai (phai mang 3 loc len quay POS moi tru 1) | 310000 | 28000 | 0 | Giai thich co che quet du 3 san pham tren POS; huong dan quay lai quay DVKH nhan bu neu cung ngay |
| WUBM_PR_04 | FreshMart+ Khu dân cư | Khach nhat chai dau goi 650ml dat nham tren o ke ghi gia cua chai 450ml cung nhan hieu | Khach khac de lon vi tri san pham, ma vach tren tem ke la loai 450ml | 420000 | 45000 | 0 | Huong dan khach doi chieu 4 so cuoi ma vach/dung tich tren tem ke; ho tro doi sang chai 450ml neu chua dung |
| WUBM_PR_05 | Siêu thị FreshMart | Tem ke ghi giam 30% khi mua hoa don tu 300.000d (Mua kem gia soc), hoa don khach moi dat 210.000d | Chua dat gia tri hoa don toi thieu cua chuong trinh Mua kem gia soc | 210000 | 35000 | 0 | Giai thich dieu kien hoa don >= 300.000d in tren tem khuyen mai co dieu kien |
| WUBM_PR_06 | FreshMart+ Khu dân cư | Chuong trinh KM he thong bat dau tu 08h00 sang nay nhung cua hang chua dong bo du lieu gia POS dau ca | Loi ky thuat chua dong bo gia POS tai cua hang | 890000 | 64000 | 1 | Thu thap ma hoa don + cua hang, chuyen Cua hang truong dong bo POS va hoan tien chenh lech |
| WUBM_PR_07 | Siêu thị FreshMart | Tem ke cam giam 50% hang can date chi ap dung cho lot date 28/11, khach nhat hop phia trong date moi 15/12 | Gia thanh ly can date chi gan theo ma phu/tem phu tren hop can date | 380000 | 42000 | 0 | Giai thich tem giam 50% dan truc tiep tren tung san pham can date, hang date moi tinh gia thuong |
| WUBM_PR_08 | Siêu thị FreshMart | Nhan vien thu ngan bam nham so luong 3 chai nuoc giat thay vi 2 chai thuc mua | Sai sot thao tac nhap so luong cua thu ngan | 750000 | 165000 | 1 | Tiep nhan anh hoa don + hang thuc nhan, chuyen sieu thi doi chieu camera quay thu ngan hoan tien ngay |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích 8 ca trên để chia thành **2 nhóm nguyên nhân lớn**: (Nhóm 1) Lỗi vận hành/kỹ thuật/thao tác từ phía siêu thị bắt buộc hoàn tiền chênh lệch và chuyển nhân sự (`Human_Handover_Triggered = 1`); (Nhóm 2) Khách hàng hiểu nhầm cấu trúc tem giá/điều kiện khuyến mãi có thể giải thích tự động (`Human_Handover_Triggered = 0`), tính tổng và trung bình `Khoan_Lech_VND` của mỗi nhóm.
2. Rút ra **Hướng dẫn đọc hiểu 5 loại tem giá tại siêu thị FreshMart/FreshMart+** (Tem 2 mức giá Hội viên FreshClub; Tem Mua N tặng M phải nhặt đủ N+M món; Tem đúng dung tích/4 số cuối mã vạch; Tem Mua kèm hóa đơn tối thiểu; Tem dán riêng hàng cận date) để đưa vào Knowledge Base của chatbot.
3. Thiết kế **Quy trình chẩn đoán sai lệch giá 3 bước** trong Instructions giúp Gemini Gems xác minh nhanh qua ảnh hóa đơn & ảnh tem kệ mà không làm khách cảm thấy bị đổ lỗi.
4. Nạp cẩm nang phân biệt 5 loại tem giá và quy trình chẩn đoán 3 bước vào `Gemini Gems`, chạy kiểm thử 2 kịch bản khiếu nại chênh lệch giá kệ - thu ngân (1 ca khách chưa quét mã hội viên FreshClub và 1 ca cửa hàng gỡ sót tem khuyến mãi cũ) để đánh giá sự thấu cảm và chuẩn xác.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 2 nhóm nguyên nhân và thống kê khoản lệch trung bình mỗi nhóm.
  - (2) Cẩm nang phân biệt 5 loại tem giá chuẩn hóa vào KB.
  - (3) Quy trình chẩn đoán 3 bước thấu cảm trong Instructions.
  - (4) Minh chứng kiểm thử 2 kịch bản xử lý chênh lệch giá kệ - quầy thu ngân trên Gemini Gems kèm đánh giá hiệu quả giải tỏa bức xúc khách hàng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích 8 ca trên để chia thành **2 nhóm nguyên nhân lớn** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Rút ra **Hướng dẫn đọc hiểu 5 loại tem giá tại siêu thị FreshMart/FreshMart+** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế **Quy trình chẩn đoán sai lệch giá 3 bước** trong Instructions giúp (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Nạp cẩm nang phân biệt 5 loại tem giá và quy trình chẩn đoán (20% - 2.0 điểm):**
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

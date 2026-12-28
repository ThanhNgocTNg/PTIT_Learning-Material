# Bài tập về nhà: Xây dựng Gemini Gems giải quyết đồng thời tra cứu tích điểm, nâng hạng hội viên và ưu đãi 20% sản phẩm tươi sống tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M2_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Thực hành Business Case: Xây dựng Gemini Gems xử lý đa tình huống hội viên FreshClub
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Chương trình Hội viên FreshClub của FreshMart kết hợp 3 trụ cột giá trị trong một tài khoản số điện thoại duy nhất: (1) Tiết kiệm 20% quanh năm cho các sản phẩm rau sạch WinEco và thịt mát BioFresh (có hạn mức mua tiêu dùng gia đình), (2) Tích điểm thưởng theo tỷ lệ % giá trị hóa đơn tùy hạng hội viên để trừ tiền cho lần mua sau, và (3) Đặc quyền thanh toán không tiền mặt kết hợp đối tác chiến lược Techcombank.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phát triển Trợ lý AI Khách hàng Thân thiết (Loyalty AI Solution Builder) tại FreshMart**. Khách hàng đi siêu thị thường đặt câu hỏi lồng ghép cả ưu đãi giảm giá trực tiếp 20%, số điểm tích lũy nhận thêm và điều kiện duy trì hạng `FreshClub_VIP` trong cùng một hóa đơn giỏ hàng hỗn hợp. Bạn cần thiết kế Knowledge Base, xây dựng Gemini Gems và kiểm thử khả năng xử lý đa tình huống chính xác trên một giỏ hàng nhiều mặt hàng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số quy chế Hội viên FreshClub đa tầng chuẩn hóa từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| Rule_WIN | Hang_Muc_Quy_Che | Khach_Vang_Lai | Hoi_Vien_WIN_Standard | Hoi_Vien_FreshClub_VIP | Gioi_Han_Va_Loai_Tru | Human_Handover_Triggered | Target_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WIN_R01 | Dieu kien chi tieu xet hang | Chua dang ky SDT | Dang ky SDT mien phi (chi tieu < 4.000.000d/thang) | Chi tieu tich luy >= 4.000.000d/thang (hoac theo chuong trinh nang hang) | Xet hang dinh ky dau moi thang | 0 | 9.5 |
| WIN_R02 | Uu dai giam truc tiep BioFresh & WinEco | 0% (mua gia niem yet) | Giam 20% tren gia niem yet | Giam 20% tren gia niem yet | Toi da giam khong vuot han muc tieu dung gia dinh 500.000d tien giam/thang | 0 | 9.4 |
| WIN_R03 | Tich diem thuong tren hang hoa tieu chuan (ngoai BioFresh/WinEco da giam 20%) | 0 diem | Tich 1.0% gia tri thuc tra | Tich 2.0% gia tri thuc tra | 1 diem = 1 VND; khong tich diem trung len mon da huong giam 20% WIN | 0 | 9.3 |
| WIN_R04 | Danh muc phap luat cam khuyen mai & tich diem | Khong ap dung | Sua cong thuc tre < 24 thang, ruou >= 15 do, thuoc la, the cao viễn thông | Tuong tu WIN_Standard (0% giam, 0 diem) | Bat buoc tuan thu Nghi dinh khuyen mai thuong mai | 0 | 9.5 |
| WIN_R05 | Quy doi diem WIN thanh toan tai quay | Khong ap dung | Su dung toi thieu tu 10.000 diem/lan | Su dung toi thieu tu 10.000 diem/lan | Can doc ma OTP / quet ma vach tren app WIN chinh chu, khong doc SDT chay de tru diem | 0 | 9.4 |
| WIN_R06 | Uu dai thanh toan mot cham Techcombank tren app WIN | Khong ap dung | Hoan/giam them 2% (toi da 50.000d/thang) cho hoa don du dieu kien | Hoan/giam them 3% (toi da 100.000d/thang) | Phai thanh toan qua phuong thuc lien ket Techcombank tren ung dung WIN | 0 | 9.2 |
| WIN_R07 | Tich diem bu khi quen doc SDT tai quay | Dang ky trong 24h | Cho phep yeu cau tich bu trong 48h neu giu hoa don giay nguyen ven (toi da 2 lan/thang) | Cho phep tich bu trong 72h (toi da 3 lan/thang) | Chi tich bu diem thuong, KHONG hoan lui tien giam 20% cua hoa don da chot | 0 | 9.1 |
| WIN_R08 | Khieu nai khoa tai khoan nghi gian lan gom hang si | Khong ap dung | He thong tam khoa uu dai 20% khi phat hien tach nhieu bill bat thuong | Tuong tu | Thu thap SDT + anh bill va chuyen Bo phan Kiem soat Gian lan Loyalty | 1 | 9.0 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Từ bảng quy chế trên, tính tay kết quả chuẩn cho **Bài toán Giỏ hàng Hỗn hợp**: *Khách hàng hạng `FreshClub_VIP` đi siêu thị FreshMart mua một giỏ hàng gồm: (a) Thịt mát BioFresh & rau WinEco tổng giá niêm yết `400.000 VND`, (b) Gạo, dầu ăn và nước giặt tiêu chuẩn tổng giá `600.000 VND`, và (c) 01 hộp sữa công thức cho bé 12 tháng tuổi giá `550.000 VND`. Khách đọc SĐT hội viên FreshClub (thanh toán tiền mặt thường)*. Hãy tính: Tổng tiền được giảm trực tiếp, Tổng tiền thực trả tại quầy và Số điểm WIN tích lũy nhận được.
2. Soạn thảo tệp **Knowledge Base Hội viên FreshClub Toàn diện** (`WUBM_WIN_Loyalty_MasterKB.md`) diễn đạt tường minh cả 8 quy tắc `WIN_R01..R08` để nạp vào Gemini Gems.
3. Thiết kế bản `Instructions 4 khối` yêu cầu tách giỏ hàng thành 3 nhóm rõ ràng khi giải thích ưu đãi, sau đó khởi tạo Gem nạp `Knowledge Base` trên `Gem manager` và kiểm thử 2 kịch bản (giỏ hàng hỗn hợp có hàng loại trừ pháp lý và khách quên tích điểm ngày hôm trước đòi cộng bù).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Lời giải tính tay Bài toán Giỏ hàng Hỗn hợp.
  - (2) Tệp `WUBM_WIN_Loyalty_MasterKB.md`.
  - (3) Bản `Instructions 4 khối` chuẩn hóa và nhật ký kiểm thử 2 kịch bản giỏ hàng hỗn hợp & khiếu nại tích điểm lùi ngày trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Từ bảng quy chế trên, tính tay kết quả chuẩn cho **Bài toán Giỏ (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo tệp **Knowledge Base Hội viên FreshClub Toàn diện** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế bản `Instructions 4 khối` yêu cầu tách giỏ hàng thành 3 nhóm (25% - 2.5 điểm):**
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

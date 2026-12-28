# Bài tập về nhà: Xây dựng Gemini Gems tư vấn điều kiện trả góp qua thẻ tín dụng và công ty tài chính đảm bảo bảo mật dữ liệu cá nhân tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Xây dựng Gemini Gems tư vấn trả góp & bảo mật PII tài chính
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Hơn 35% khách hàng mua điện thoại và laptop phân khúc trung - cao cấp tại DigiPlus lựa chọn hình thức trả góp qua 2 kênh chính: Trả góp 0% qua Thẻ tín dụng (hơn 25 ngân hàng liên kết) hoặc Trả góp qua Công ty tài chính / Mua trước trả sau (Home Credit, FE Credit, HD Saison, Kredivo, Home PayLater). Khi chat tìm hiểu thủ tục, nhiều khách hàng có thói quen chụp gửi luôn ảnh mặt trước/sau CCCD gắn chip và ảnh mặt thẻ tín dụng chứa số CVV vào khung chat AI.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phát triển Chatbot Tài chính Tiêu dùng & Tuân thủ PII (Fintech Retail AI Specialist) tại DigiPlus**. Bạn cần xây dựng một trợ lý Gemini Gems vừa tư vấn chính xác điều kiện giấy tờ, tỷ lệ trả trước, kỳ hạn góp và phí chuyển đổi giữa hai hình thức trả góp, vừa tích hợp rào chắn bảo mật dữ liệu cá nhân (PII & PCI-DSS) tuyệt đối nghiêm cấm thu thập số CCCD, mã OTP hay ảnh thẻ tín dụng trên cửa sổ chat.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đặc tả 8 gói/tình huống nghiệp vụ trả góp tại DigiPlus tổng hợp mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Fin_ID | Hinh_Thuc_Tra_Gop | Do_Tuoi_Va_Giay_To | Ty_Le_Tra_Truoc_Toi_Thieu | Ky_Han_Ho_Tro | Lai_Suat_Va_Phi_Chuyen_Doi | Ap_Dung_Cung_Uu_Dai_D-Member | Quy_Tac_An_Toan_PII_Tren_Chat |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| FIN_01 | The tin dung Ngân hàng (Quẹt POS / Online) | Chu the chinh chu, the con han muc khả dụng >= so tien gop | 0% (hoac tuy han muc the con lai) | 3, 6, 9, 12 thang | 0% lai suat; phi chuyen doi 0% - 5.5% tuy ngan hang & model | Co ap dung D-Member (tru Flash Sale) | Cam yeu cau chup mat the, so the 16 so, ngay het han, ma CVV |
| FIN_02 | Cong ty tai chinh Home Credit / HD Saison | Cong dan VN tu 20 - 60 tuoi, CCCD gan chip chinh chu | Tu 10% - 30% gia tri may | 6, 9, 12 thang | Goi 0% lai suat (mot so model) hoac lai suat thuong 1.6% - 2.8%/thang | Co ap dung D-Member trên giá niêm yết | Cam thu thap anh CCCD va tham dinh ho so qua khung chat AI |
| FIN_03 | Goi Sinh vien Tra gop (S-Student 18 - 22 tuoi) | Tu du 18 tuoi, CCCD gan chip + The Sinh vien chinh quy | Tu 10% - 20% gia tri may | 6, 9 thang | Uu dai lai suat thap hoac 0% tren danh muc Laptop/Tablet hoc tap | Duoc ap dung uu dai S-Student (tran 500k) | Huong dan mang ban goc CCCD + The SV ra cua hang doi chieu |
| FIN_04 | Mua truoc tra sau Kredivo / Home PayLater | Tai khoan vi tra sau da xac thuc eKYC tren ung dung doi tac | 0% - 20% tuy han muc tai khoan | 3, 6, 12 thang | Theo bieu phi ung dung doi tac, thuong kem giam 200k - 500k | Duoc ghep D-Member tren hang gia thuong | Khong hoi mat khau dang nhap vi hay ma OTP xac nhan giao dich |
| FIN_05 | Khach duoi 18 tuoi (hoc sinh THPT 16-17 tuoi) | Chua du tuoi ky hop dong tin dung tieu dung | Khong ap dung dung ten truc tiep | Khong ap dung | Phu huynh du dieu kien dung ten ho so hoac chu the tin dung | Van huong uu dai hoc sinh neu dung quy dinh | Giai thich quy dinh phap luat do tuoi tin dung >= 18/20 tuoi |
| FIN_06 | Khach hoi 'Nợ xấu nhóm 3 có duyệt vay công ty tài chính không?' | Tham quyen cham diem tin dung CIC thuoc Cong ty tai chinh | Theo ket qua tham dinh he thong doi tac | Theo ket qua | DigiPlus khong truy cap CIC; goi y phuong an mua thang/the tin dung nguoi than | Khong phan biet doi xu | Khong tu khang dinh 100% dau hay rot ho so vay; cam hoi so CCCD tra CIC |
| FIN_07 | Ket hop Thu cu len doi + Tra gop phan bu chenh lech | Ap dung cho ca The tin dung va Cong ty tai chinh | Gia tri may cu duoc tinh nhu khoan tra truoc | 3, 6, 9, 12 thang | Khoan bu con lai >= 3.000.000d moi du dieu kien chuyen doi tra gop | Duoc huong tro gia Trade-in | Tinh ro khoan con lai sau Trade-in co >= 3 trieu khong |
| FIN_08 | Khach tu y gui so CCCD + anh the Visa vao chat nho lam ho so | Vi pham quy tac an toan du lieu tai chinh | Tam dung xu ly thong tin nhay cam | Khong ap dung | Canh bao khach thu hoi/xoa tin nhan chua anh the va CCCD ngay lap tuc | Bao ve khach hang | Phat canh bao an toan PII ngay dong dau tien cua phan hoi |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích sự khác biệt cốt lõi về điều kiện độ tuổi, giấy tờ, khoản trả trước tối thiểu và ngưỡng dư nợ góp tối thiểu (`>= 3.000.000 VND` ở `FIN_07`) giữa kênh Thẻ tín dụng và kênh Công ty tài chính.
2. Biên soạn tệp **Knowledge Base chuẩn hóa** (`DGP_Installment_Policy_KB.md`) tổng hợp đầy đủ 8 nghiệp vụ trên với ngôn ngữ trung lập, minh bạch phí chuyển đổi và thẩm quyền xét duyệt hồ sơ của đối tác tài chính.
3. Thiết kế bản `Instructions 4 khối` tích hợp rào chắn bảo mật PII/thẻ thanh toán (cảnh báo xóa ngay khi khách gõ CCCD, số thẻ 16 số hoặc mã CVV), sau đó khởi tạo Gem kèm `Knowledge Base` trên `Gem manager` và kiểm thử 3 kịch bản (sinh viên 19 tuổi, khoản vay dưới ngưỡng tối thiểu và khách gửi thông tin thẻ vào khung chat).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích điều kiện nghiệp vụ và ngưỡng góp tối thiểu 3 triệu.
  - (2) Tệp `DGP_Installment_Policy_KB.md`.
  - (3) Bản `Instructions 4 khối` tích hợp rào chắn bảo mật PII và nhật ký kiểm thử 3 kịch bản trả góp trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích sự khác biệt cốt lõi về điều kiện độ tuổi (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên soạn tệp **Knowledge Base chuẩn hóa** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết kế bản `Instructions 4 khối` tích hợp rào chắn bảo mật PII/thẻ thanh toán (25% - 2.5 điểm):**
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

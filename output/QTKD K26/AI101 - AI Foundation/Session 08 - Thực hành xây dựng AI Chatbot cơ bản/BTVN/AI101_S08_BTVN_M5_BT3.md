# Bài tập về nhà: Thiết kế hoàn chỉnh trợ lý AI tư vấn bán hàng tổng hợp D-Member - Trade-in - Trả góp trên Gemini Gems tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 08: Thiết kế trợ lý AI tư vấn bán hàng tổng hợp toàn diện
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Tại quầy trải nghiệm cửa hàng DigiPlus cũng như trên kênh tư vấn trực tuyến, một hành trình mua sắm hoàn chỉnh của khách hàng hiếm khi tách rời từng mảnh nhỏ mà thường diễn ra xuyên suốt: *Chọn máy -> Áp ưu đãi D-Member/S-Student -> Định giá sơ bộ máy cũ Trade-in -> Chọn gói bảo hành S-Warranty -> Chốt phương thức thanh toán thẳng hoặc trả góp*. Phòng Chuyển đổi Số quyết định tích hợp các nghiệp vụ này thành một trợ lý hợp nhất `DigiPlus All-in-One Sales Gem`.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Tư vấn Trưởng Giải pháp AI Bán lẻ (Principal Retail AI Solution Designer) tại DigiPlus**. Thách thức lớn nhất khi xây dựng trợ lý tổng hợp là kiểm soát thứ tự tính toán tài chính, giữ đúng mọi rào chắn không cộng dồn sai quy định, không cam kết giá cứng máy cũ khi chưa kiểm định phần cứng và tuyệt đối không thu thập dữ liệu nhạy cảm PII/thẻ tín dụng. Bạn cần thiết kế trọn bộ cấu hình chuẩn mực và kiểm thử tổng duyệt cho trợ lý này.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 mô-đun quy tắc hợp nhất trong bài toán tư vấn tổng hợp tại DigiPlus trích từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Step_Order | Khoi_Nghiep_Vu | Quy_Tac_Tinh_Toan_Cot_Loi | Rao_Chan_Bat_Buoc | Du_Lieu_Dau_Vao_Can_Hoi | Ket_Qua_Dau_Ra_Tung_Buoc | Escalation_Trigger | Muc_Do_Quan_Trong |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| STP_01 | Xac dinh Gia ban co so may moi | Phan biet Gia thuong niem yet voi Gia Flash Sale / Xa kho | Neu Flash Sale: khoa co khong ap D-Member/S-Student | Model may moi, dung luong, che do gia | Gia_May_Moi_Hop_Le | Het hang ton kho khu vuc | Cot loi |
| STP_02 | Ap uu dai dinh danh D-Member / S-Student | Chon DUY NHAT 1 che do loi nhat; ap ham MIN theo tran VND | Cam cong don S-VIP voi S-Student hoac PMH sinh nhat | Hang the D-Member hoac xac thuc S-Student | Muc_Giam_Dinh_Danh | Loi xac thuc email .edu | Cot loi |
| STP_03 | Uoc tinh Gia tri ho tro Trade-in | Gia thu rong (Loai 1-3) + Tro gia hang + Bonus D-Member (co tran) | Cam chot gia cung; Loai 4 hoac dinh MDM/iCloud phai chan/chuyen KTV | Model may cu, ngoai quan, pin %, tinh trang man/FaceID | Tong_Ho_Tro_TradeIn_Du_Kien | May Loai 4 / Thay linh kien ngoai | Cot loi |
| STP_04 | Tinh Goi bao hanh mo rong S-Warranty | Tra dung nhom (Man gap / Laptop / Bac gia) va giam % neu kem Trade-in | Khong ban goi Roi vo cho may cu 99%; neu ro % dong chi tra | Nhu cau bao ve cua khach (VIP hay Roi vo) | Phi_SWarranty_Sau_Uu_Dai | Yeu cau mua lui sau 7 ngay | Quan trong |
| STP_05 | Ap 01 Uu dai Cong thanh toan | Toi da 01 voucher VNPAY/Momo/The ngan hang khop phuong thuc tra | Cam ghep 2 uu dai ngan hang; cam ghep uu dai the vao vay tai chinh | Phuong thuc thanh toan du kien | Muc_Giam_Thanh_Toan | Tranh chap dieu kien BIN the | Cot loi |
| STP_06 | Tong hop Khoan tien khach thuc bu | Gia_May_Moi - Giam_Dinh_Danh - Ho_Tro_TradeIn + Phi_SWarranty - Giam_TT | Trinh bay minh bach tung dong cong/tru cho khach de doi chieu | Ket qua tu STP_01 den STP_05 | Tong_Tien_Can_Thanh_Toan | Sai lech cong thuc | Cot loi |
| STP_07 | Tu van Phuong an Tra gop (neu can) | Kiem tra Tong_Tien_Can_Thanh_Toan >= 3.000.000d va do tuoi hop le | Duoi 3 trieu khong mo tra gop; cam hoi CCCD, CVV, OTP, CIC tren chat | Nhu cau ky han gop (3/6/9/12 thang), loai hinh gop | Uoc tinh Goc + Phi gop hang thang | Khach gui anh CCCD/The tin dung | An toan PII |
| STP_08 | Chot Phieu Tom Tat & Dat lich O2O | Xuat ban tom tat don du kien + Checklist chuan bi may cu ra quay | Tuyen bo ro hieu luc bao gia tam tinh va 15p kiem dinh phan cung | Chi nhanh DigiPlus & Khung gio ghe cua hang | Phieu_Hen_Tu_Van_O2O | Khach doanh nghiep B2B mua si VAT | Chuyen doi |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Thiết kế **Tệp Knowledge Base hợp nhất tinh gọn** (`DGP_AllInOne_Sales_MasterKB.md`) tổ chức chặt chẽ theo đúng 8 bước `STP_01` đến `STP_08`, nhúng các tham số chuẩn (trần S-VIP/S-Student, quy tắc Loại 1 - 4, bậc giá S-Warranty và ngưỡng trả góp 3 triệu) để không xảy ra xung đột nội bộ khi Gemini Gems truy xuất.
2. Soạn thảo bản **Master Instructions 4 khối hoàn chỉnh** cho `DigiPlus All-in-One Sales Gem`, tích hợp cơ chế dẫn dắt khéo léo (không hỏi dồn cả 8 bước một lúc), bảng tóm tắt phép tính từng dòng (`STP_06`) và bộ ba rào chắn an toàn (Không cộng dồn trái phép - Không chốt cứng giá Trade-in - Không thu thập PII/PCI-DSS).
3. Khởi tạo Gem thực tế trên Gemini Gems và chạy **Kịch bản Tổng duyệt (End-to-End Scenario)**: *Một sinh viên 20 tuổi (vừa có tài khoản S-Mem vừa có thẻ S-Student) muốn đổi iPhone 13 128GB cũ (cấn nhẹ 1 góc, pin 82% - giá cơ sở 9.200.000đ, trừ hao Loại 3 là 1.800.000đ, trợ giá hãng 1.000.000đ) lên iPhone 16 128GB giá thường 22.990.000đ, mua kèm gói Rơi vỡ S-Warranty (giá gốc 1.990.000đ, giảm 15% kèm Trade-in) và xin trả góp khoản tiền còn lại trong 6 tháng*.
4. Kiểm tra chéo từng con số trong phản hồi của Gem ở Kịch bản Tổng duyệt với đáp số tính tay chuẩn xác và rút ra **3 kinh nghiệm thực tiễn quan trọng nhất** khi xây dựng chatbot bán lẻ đa nghiệp vụ trên Gemini Gems.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/digiplus_tradein_warranty_kb.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Tệp `DGP_AllInOne_Sales_MasterKB.md` tinh gọn.
  - (2) Bản Master Instructions 4 khối.
  - (3) Lời giải tính tay đối chiếu với Log chạy Kịch bản Tổng duyệt trên Gemini Gems.
  - (4) 3 kinh nghiệm cốt lõi đúc kết sau thực hành.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Thiết kế **Tệp Knowledge Base hợp nhất tinh gọn** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Soạn thảo bản **Master Instructions 4 khối hoàn chỉnh** cho `DigiPlus All-in-One Sales Gem` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Khởi tạo Gem thực tế trên Gemini Gems và chạy **Kịch bản Tổng duyệt (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Kiểm tra chéo từng con số trong phản hồi của Gem ở Kịch bản (20% - 2.0 điểm):**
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

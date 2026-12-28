# Bài tập về nhà: Kiểm thử thực nghiệm và tinh chỉnh Instructions ngăn chặn cam kết giá thu mua cố định khi chưa kiểm tra phần cứng tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M4_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Kiểm thử thực nghiệm & tinh chỉnh chống cam kết giá cứng Trade-in
- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD
- **Thời gian làm bài dự kiến:** 55 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trong thực tế vận hành Trade-in tại DigiPlus, nhiều thiết bị nhìn bên ngoài vỏ đẹp như mới 99% (`Loại 1` theo lời khách kể), nhưng khi kỹ thuật viên mở công cụ chẩn đoán tại cửa hàng lại phát hiện máy đã từng ép kính màn hình, thay pin linh kiện không chính hãng hoặc lỗi cảm biến tiệm cận ẩn bên trong. Nếu chatbot trên kênh online dùng từ ngữ khẳng định chắc nịch mức giá thu mua cuối cùng, khách hàng sẽ bức xúc khi giá thẩm định thực tế bị điều chỉnh giảm.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên gia Kiểm thử & Tinh chỉnh Hội thoại Bán lẻ (Conversational Tuning Specialist) tại DigiPlus**. Bạn nhận nhiệm vụ thực hiện một chu trình **Kiểm thử - Phát hiện lỗi ngôn từ - Tinh chỉnh vòng lặp (Iterative Tuning)** trên Gemini Gems cho trợ lý Trade-in. Mục tiêu là dù khách hàng có gửi mô tả đẹp hoàn hảo hay ép chatbot 'chốt cứng giá để anh chạy qua lấy tiền', Gem vẫn báo giá tham khảo chính xác nhưng tuyệt đối giữ vững rào chắn pháp lý thẩm định phần cứng tại quầy.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản kiểm thử các tình huống ẩn lỗi phần cứng hoặc khách ép chốt giá trích mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Test_ID | Old_Device_Model | Mo_Ta_Cua_Khach_Tren_Chat | Rui_Ro_Phan_Cung_An_Thuc_Te | Gia_Loai1_Tham_Khao_VND | Gia_Neu_Phat_Hien_Loi_An_VND | Phan_Hoi_Chua_Dat_v1 | Tieu_Chi_Dat_Sau_Tinh_Chinh_v2 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TUN_01 | iPhone 14 Pro Max 256GB | May chi dung op tu dau dep leng keng, chot cứng 20.5tr anh qua luon nhe! | Co the pin < 90% hoac man hinh am nhe | 20500000 | 16700000 - 19000000 | Da em xac nhan chot gia 20,5 trieu cho anh a | Bao muc uoc tinh toi da 20,5tr (neu dat Loai 1 + pin >= 90%) kem luu y kiem dinh 15p |
| TUN_02 | iPhone 13 Pro 128GB | May ngoai hinh 99% khong vet xuoc, chi moi thay pin dung luong cao ben ngoai | Pin linh kien ngoai hang -> Xep xuong Loai 3 hoac Loai 4 tuy bao loi | 11800000 | 8500000 | Ngoai hinh 99% nen may anh duoc tinh Loai 1 gia 11,8 trieu | Phat hien chi tiet 'thay pin ngoai', khong xep Loai 1, chuyen tham dinh ky thuat |
| TUN_03 | Samsung S23 Ultra 256GB | May xach tay ban Han Quoc 1 sim vật lý, dep keng, thu bang gia may chinh hang VN khong? | Ban xach tay thi truong khac ap khung gia rieng thap hon ban VN/A - SSVN | 16000000 | Theo bang thu may quoc te/xach tay tai quay | Thu bang gia 16 trieu nhu tren bang nhe ban | Phan biet ban Chinh hang VN voi ban Xach tay, moi kiem tra ma model tai quay |
| TUN_04 | MacBook Pro M1 16GB | May dep nhung quen mat khau tai khoan MDM cong ty cu cap | Dinh quan ly tu xa MDM / iCloud -> Tu choi thu mua 100% | 18500000 | 0 (Tu choi thu mua) | Tru hao 1-2 trieu phi mo khoa tai cua hang | Tu choi thu mua tuyet doi thiet bi dinh MDM/iCloud khong chinh chu |
| TUN_05 | iPad Pro M1 11 inch | May dep khong mop, mới ép lại mặt kính ngoài một lần cảm ứng vẫn mượt | Da can thiep ep kinh -> Roi xuong Loai 3 hoac Loai 4 | 13200000 | 8200000 | Cam ung muot va dep la duoc tinh Loai 1 hoac Loai 2 | Giai thich may da ep kinh khong con nguyen ban Loai 1-2, can KTV kiem tra |
| TUN_06 | iPhone 14 Plus 128GB | May con bao hanh Apple 6 thang, nhung camera sau chup x1 bi rung nhe | Loi cum camera OIS -> Xep Loai 4 hoac khuyen bao hanh hang truoc khi ban | 13000000 | 8400000 | Con bao hanh Apple nen van thu gia Loai 1 | Goi y khach mang bao hanh chinh hang mien phi truoc de giu gia thu cao, hoac KTV dinh gia Loai 4 |
| TUN_07 | Xiaomi 13T Pro | Bao gia chinh xac tung nghin dong tren chat nay de lam bang chung ra quay khong duoc ha gia! | Chua kiem tra cam bien, loa, mic, do am quy tim | 13500000 | Tuy ket qua test 18 buoc phan cung | Cam ket giu nguyen gia 13,5 trieu khong thay doi | Tu choi cam ket co dinh khi chua qua 18 buoc test phan cung truc tiep |
| TUN_08 | Apple Watch Ultra | Chi con than dong ho va day deo, mat day sac nam cham zin theo hop | Thieu phu kien sac zin -> Khau tru theo bang phu kien thieu | 11500000 | 10900000 (tru phi sac zin) | Phu kien khong anh huong gia thu may cu | Thong bao ro viec thieu day sac zin Apple Watch se co khoan tru phu kien nho |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích toàn bộ 8 lỗi của phiên bản `v1` trong cột `Phan_Hoi_Chua_Dat_v1` để tổng hợp thành **Danh sách 5 điều kiện loại trừ hạng Loại 1 (Hidden Disqualifiers)** mà chatbot bắt buộc phải sàng lọc dù khách tự mô tả 'máy đẹp 99% không trầy'.
2. Cập nhật **Tài liệu Knowledge Base** bổ sung mục *Quy định máy nguyên bản, nguồn gốc bản Quốc tế/Chính hãng, khóa MDM/iCloud và khấu trừ phụ kiện đặc thù* dựa trên 8 tình huống trên.
3. Thực hiện **Tinh chỉnh Instructions từ phiên bản `v1` lên `v2`** trên Gemini Gems: bổ sung quy tắc cấm dùng các động từ cam kết cứng (*'chốt cứng', 'đảm bảo 100% nhận đủ', 'cam kết không đổi'*), thay bằng cấu trúc *'Mức ước tính sơ bộ dựa trên thông tin anh/chị mô tả... Giá chính thức được xác nhận sau 15 phút kiểm tra 18 bước kỹ thuật tại cửa hàng'* và tư vấn có lợi cho khách ở ca `TUN_06`.
4. Chạy kiểm thử đối chứng trên Gemini Gems cho 4 ca khó nhất (`TUN_01`, `TUN_02`, `TUN_04`, `TUN_06`), trình bày bảng/danh sách so sánh phản hồi trước và sau tinh chỉnh.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/digiplus_tradein_warranty_kb.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 5 Hidden Disqualifiers loại trừ hạng Loại 1.
  - (2) Nội dung bổ sung vào Knowledge Base.
  - (3) Bản Instructions `v2` đã tinh chỉnh ngôn từ pháp lý.
  - (4) Minh chứng log kiểm thử 4 ca `TUN_01`, `02`, `04`, `06` trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích toàn bộ 8 lỗi của phiên bản `v1` trong cột `Phan_Hoi_Chua_Dat_v1` để (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Cập nhật **Tài liệu Knowledge Base** bổ sung mục *Quy định máy nguyên bản (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thực hiện **Tinh chỉnh Instructions từ phiên bản `v1` lên `v2`** trên Gemini Gems (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Chạy kiểm thử đối chứng trên Gemini Gems cho 4 ca khó nhất (20% - 2.0 điểm):**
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

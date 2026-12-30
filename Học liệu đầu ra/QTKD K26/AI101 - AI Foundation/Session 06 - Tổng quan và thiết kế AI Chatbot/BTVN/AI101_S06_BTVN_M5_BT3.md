# Bài tập về nhà: Thiết kế khung quản trị Instructions và ma trận bàn giao SLA cho hệ thống AI Chatbot đối tác B2B tại SwiftPost

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S06_BTVN_M5_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 06 - Tổng quan và thiết kế AI Chatbot
- **Nội dung trọng tâm:** Tổng hợp Session 06: Quản trị Instructions và ma trận SLA B2B
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Docs (soạn thảo đặc tả luồng hội thoại & bộ `Instructions 4 khối`), Google Sheets cơ bản và cửa sổ chat Google Gemini tiêu chuẩn (`gemini.google.com` — giả lập đóng vai thử nghiệm)

## 2. Bối cảnh
Khi triển khai trợ lý AI cho hơn 2.500 doanh nghiệp `Merchant B2B Lon` tại SwiftPost, chính sách vận hành, biểu phí phụ thu nhiên liệu và tài liệu kỹ thuật API thay đổi định kỳ hàng quý. Nếu bản Instructions viết thành một khối văn bản rối rắm không phân mô-đun và thiếu quy trình quản trị phiên bản, mỗi lần cập nhật một quy tắc nhỏ có thể vô tình làm hỏng rào chắn an toàn của các nghiệp vụ khác.

## 3. Tình huống
Bạn đảm nhận vai trò **Quản lý Chương trình Ứng dụng AI Doanh nghiệp (Enterprise AI Governance Lead) tại SwiftPost**. Giám đốc Khối B2B yêu cầu bạn thiết kế một Khung quản trị Instructions theo cấu trúc mô-đun hóa (Modular Instructions Framework) kết hợp Ma trận bàn giao SLA đa phòng ban cho trợ lý AI B2B. Giải pháp phải đảm bảo tính nhất quán khi mở rộng sang nhiều nhóm ngành hàng B2B (thời trang, điện tử, mỹ phẩm, sách) và kiểm soát chặt chẽ độ trễ phản hồi.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu kiểm toán 8 mô-đun nghiệp vụ B2B trên hệ thống hỗ trợ trích hợp từ `Datasets/swiftpost_merchant_support_logs.csv`:

<div class="overflow-x-auto">

| Module_ID | Ten_Module_Nghiep_Vu | Chu_So_Huu_Quy_Trinh | Tan_Suat_Cap_Nhat | Ty_Le_Tu_Dong_Muc_Tieu_Pct | SLA_Bot_Giay | SLA_Nhan_Su_Phut | Rui_Ro_Quan_Tri_Cao_Nhat |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MOD_B2B_01 | Tich hop API & Webhook trang thai | Khoi Cong nghe (IT API) | Hang thang | 85 | 3.5 | 10 | Huong dan tham so API phien ban cu da ngung ho tro |
| MOD_B2B_02 | Dieu phoi xe tai & lich lay hang kho si | Khoi Van hanh Kho & Xe | Theo mua cao diem | 60 | 3.0 | 10 | Xac nhan sai khung gio cat chuyen (Cut-off time) tai kho |
| MOD_B2B_03 | Quy cach dong goi & hang cam bay B2B | Bo phan An toan Mang luoi | Hang quy | 90 | 3.2 | 20 | Bo sot danh muc hang nguy hiem moi cua hang hang khong |
| MOD_B2B_04 | Doi soat COD & Xuat hoa don VAT B2B | Phong Ke toan Doanh nghiep | Hang quy | 85 | 3.0 | 30 | Sai moc ngay chot bang ke hoa don dien tu hang thang |
| MOD_B2B_05 | Khieu nai hu hong, that lac & khai gia | Ban Phap che & Boi thuong | 6 thang/lan | 35 | 3.8 | 15 | Cam ket so tien den bu truoc khi co bien ban tham dinh |
| MOD_B2B_06 | Quan ly phan quyen Sub-Account moshop Pro | Nhom San pham moshop | Hang thang | 92 | 2.8 | 20 | Huong dan lo quyen rut tien COD cho nhan vien kho phu |
| MOD_B2B_07 | Chinh sach chiet khau & gia han hop dong | Khoi Kinh doanh B2B (AM) | Hang nam | 15 | 2.5 | 30 | Tiet lo khung chiet khau noi bo giua cac bac san luong |
| MOD_B2B_08 | Phong toa khan cap don hang nghi gian lan | Ban An ninh Mang luoi | Co dinh | 10 | 2.2 | 5 | Cham tre chuyen tiep khien kien hang da giao cho ke gian |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/swiftpost_merchant_support_logs.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích bảng 8 mô-đun trên để phân nhóm theo **tỷ lệ tự động hóa mục tiêu và mức độ nhạy cảm SLA** (Nhóm tự động hóa cao >= 85%; Nhóm phối hợp điều phối trung bình 35% - 60%; Nhóm kiểm soát rủi ro/thương mại ưu tiên chuyển tiếp ngay <= 15%), tính trung bình `SLA_Bot_Giay` toàn hệ thống.
2. Thiết kế **Kiến trúc Instructions Mô-đun hóa 4 khối chuẩn** (Core Identity & Tone; Dynamic Intent Routing Workflow; Standardized Response & Security Rules; Hard Guardrails & SLA Escalation Matrix) sao cho khi một phòng ban cập nhật quy định riêng không phá vỡ cấu trúc lõi.
3. Xây dựng **Quy trình quản trị thay đổi Instructions 4 bước (Change Management SOP)** giữa các phòng ban sở hữu nghiệp vụ (`Chu_So_Huu_Quy_Trinh`) và đội AI trước mỗi lần cập nhật chính sách lên hệ thống sản xuất.
4. Soạn bản Instructions lõi tích hợp định tuyến 8 mô-đun và kiểm thử trên Google Gemini với 1 yêu cầu ghép phức tạp: đối tác vừa hỏi phân quyền tài khoản phụ cho nhân viên kho (`MOD_B2B_06` - không cho quyền rút tiền) vừa yêu cầu phong tỏa gấp 5 đơn nghi lừa đảo (`MOD_B2B_08`).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Phân tích dữ liệu hội thoại và khoanh vùng phạm vi:** Khảo sát bảng dữ liệu Mục 4 (kết hợp Google Sheets tính nhanh tỷ lệ xử lý thành công, độ trễ hoặc tỷ lệ chuyển tiếp), phân định rõ ranh giới giữa `Rule-based Chatbot`, `LLM Chatbot` và con người.
2. **Bước 2 — Soạn thảo bộ `Instructions 4 khối` trên Google Docs:** Thiết kế bản chỉ dẫn hệ thống gồm 4 khối chuẩn (Vai trò & Mục tiêu; Quy trình xử lý yêu cầu; Nguyên tắc phản hồi; Giới hạn hoạt động & Chuyển tiếp nhân sự) đảm bảo an toàn thông tin.
3. **Bước 3 — Giả lập đóng vai thử nghiệm trên cửa sổ chat Google Gemini tiêu chuẩn:** Mở cửa sổ chat tiêu chuẩn tại `https://gemini.google.com`, dán bản `Instructions 4 khối` làm ngữ cảnh đóng vai mở đầu rồi nhập các câu hỏi tình huống giả lập của người dùng để kiểm tra phản hồi.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân nhóm chiến lược 8 mô-đun theo tỷ lệ tự động hóa và SLA.
  - (2) Bản thiết kế Modular Instructions 4 khối.
  - (3) Quy trình quản trị thay đổi Instructions 4 bước liên phòng ban.
  - (4) Kết quả kiểm thử yêu cầu ghép phức tạp trên Gemini.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích bảng 8 mô-đun trên để phân nhóm theo **tỷ lệ tự động (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Kiến trúc Instructions Mô-đun hóa 4 khối chuẩn** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xây dựng **Quy trình quản trị thay đổi Instructions 4 bước (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Soạn bản Instructions lõi tích hợp định tuyến 8 mô-đun và kiểm thử trên (20% - 2.0 điểm):**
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

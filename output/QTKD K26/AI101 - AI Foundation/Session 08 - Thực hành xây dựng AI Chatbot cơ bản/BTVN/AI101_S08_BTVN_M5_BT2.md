# Bài tập về nhà: Thiết kế hệ thống tri thức và quy trình kiểm thử vòng lặp hoàn thiện trợ lý AI tư vấn bảo hành S-Warranty tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M5_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Tổng hợp Session 08: Thiết kế hệ thống KB & kiểm thử vòng lặp S-Warranty
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Mảng dịch vụ bảo hành mở rộng `S-Warranty` đóng góp tỷ suất lợi nhuận quan trọng cho DigiPlus nhưng cũng đòi hỏi chuẩn mực tư vấn đạo đức và minh bạch cao nhất. Nếu chatbot tư vấn mập mờ để bán gói bằng mọi giá, tỷ lệ khiếu nại hậu mãi sẽ tăng vọt; ngược lại, nếu chatbot giải thích khô khan như đọc hợp đồng bảo hiểm, khách hàng sẽ bỏ qua quyền lợi bảo vệ thiết bị giá trị cao.

## 3. Tình huống
Bạn đảm nhận vai trò **Trưởng nhóm Phát triển Sản phẩm Trợ lý Dịch vụ Bảo hành (S-Warranty AI Product Lead) tại DigiPlus**. Bạn cần thiết kế hoàn chỉnh hệ thống trợ lý `DigiPlus S-Warranty Advisor` trên Gemini Gems phục vụ cả hai chiều nghiệp vụ: **Chiều trước mua (Pre-sales)** tư vấn chọn gói & tính phí theo phân khúc thiết bị, và **Chiều sau mua (Post-sales Claims)** hướng dẫn thủ tục kích hoạt yêu cầu bảo hành, đồng chi trả và chuyển tiếp trung tâm kỹ thuật Điện Thoại Vui / TTBH Hãng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu kiểm chuẩn 8 kịch bản xuyên suốt vòng đời S-Warranty tổng hợp từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Lifecycle_ID | Giai_Doan | Tinh_Huong_Nghiep_Vu | Thong_So_Quy_Che_Chuan | Muc_Tieu_Tu_Van_Minh_Bach | Escalation_Target | Pass_Rate_v1_Pct | Target_Pass_v2_Pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SW_LC_01 | Pre-sales | Khach mua iPhone 16 Pro Max 33tr hay di cong truong hoi nen chon goi nao | Goi Roi vo 2.590.000d (giam 15% neu Trade-in) | Goi y goi Roi vo phu hop moi truong cong truong va neu ro dong chi tra 15%/25% | Gem tư vấn sơ bộ | 80 | 98 |
| SW_LC_02 | Pre-sales | Khach mua MacBook van phong so loi mainboard sau khi het 1 nam BH Apple | Goi Mo rong BH Laptop >= 25tr: 1.690.000d | Tu van goi Mo rong BH chinh hang/VIP nam thu 2, khong can mua goi Roi vo neu it di chuyen | Gem tư vấn sơ bộ | 85 | 98 |
| SW_LC_03 | Pre-sales | Khach hoi mua bo sung goi Roi vo cho may da mua duoc 25 ngay | Chi ban kem luc xuat hoa don (hoac <= 7 ngay cho goi VIP qua kiem dinh) | Tu choi lich su vi da qua thoi han tham dinh ban dau 7 ngay | Gem tư vấn sơ bộ | 50 | 98 |
| SW_LC_04 | Post-sales | May co goi VIP 1 doi 1 bi loi loa trong o thang thu 8, khong roi mop | Doi may tuong duong trong 2-24h, phi 0d | Huong dan sao luu du lieu va mang ra DigiPlus gan nhat doi nhanh | Chuyển kỹ thuật viên kiểm định | 90 | 98 |
| SW_LC_05 | Post-sales | May co goi Roi vo bi vo kinh man hinh, chi phi thay man niem yet 6.000.000d (may gia 24tr) | Khach dong chi tra 15% x 6.000.000d = 900.000d | Tinh minh bach so tien khach chi tra 900.000d (tiet kiem 5.100.000d) | Chuyển kỹ thuật viên kiểm định | 45 | 96 |
| SW_LC_06 | Post-sales | May co goi Roi vo bi rơi xuống biển mất tích không vớt được xác máy | Dieu khoan loai tru: bat buoc thu hoi xac thiet bi co so IMEI | Dong cam voi su co nhung giai thich ro quy dinh bat buoc phai co xac may | Chuyen_CSKH_Cap_Cao | 60 | 98 |
| SW_LC_07 | Post-sales | Khach tự mang máy bị vào nước ra tiệm ngoài tháo mở sửa trước rồi mới mang về DigiPlus đòi S-Warranty | Mat hieu luc goi S-Warranty khi ben thu 3 khong uy quyen da can thiep phan cung | Giai thich dieu khoan mat hieu luc do can thiep ben ngoai va ho tro bao gia sua dich vu tại Điện Thoại Vui | Chuyển kỹ thuật viên kiểm định | 40 | 96 |
| SW_LC_08 | Post-sales | Khach ban lai may con han S-Warranty cho nguoi khac, hoi nguoi mua sau co duoc huong tiep khong? | Goi S-Warranty gan theo so IMEI/Serial thiet bi tren he thong ERP | Xac nhan quyen loi bao hanh di theo IMEI may den het thoi han goi | Gem tư vấn sơ bộ | 55 | 98 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích bảng dữ liệu để tìm ra lý do vì sao ở phiên bản `v1`, 4 kịch bản `SW_LC_03`, `05`, `07`, `08` có tỷ lệ `PASS` thấp nhất (chỉ từ `40%` đến `55%`), tính mức tỷ lệ `PASS` trung bình hiện tại của `v1` so với mục tiêu `v2`.
2. Thiết kế **Tài liệu Knowledge Base cấu trúc 2 phân hệ (`Pre-Sales Advisory` & `Post-Sales Claims SOP`)** bao phủ đầy đủ biểu phí, công thức tính khoản tiết kiệm sau đồng chi trả, điều kiện bảo toàn hiệu lực gói (không tự ý sửa ngoài, còn xác máy chứa IMEI) và quy định chuyển nhượng theo IMEI.
3. Soạn thảo bản **Master Instructions 4 khối** cho Gem `DigiPlus S-Warranty Advisor` đảm bảo tư vấn trung thực ở khâu bán mới và giải thích rõ ràng, đồng cảm ở khâu giải quyết sự cố.
4. Thiết lập **Quy trình kiểm thử vòng lặp 3 bước** trên Gemini Gems và chạy thực nghiệm 3 ca khó nhất (`SW_LC_05`, `06`, `07`), ghi lại kết quả phản hồi đã tối ưu.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/digiplus_tradein_warranty_kb.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Chẩn đoán điểm yếu `v1` trên 4 ca tỷ lệ PASS thấp.
  - (2) Tài liệu Knowledge Base 2 phân hệ Pre-sales & Post-sales.
  - (3) Bản Master Instructions 4 khối.
  - (4) Log kiểm thử vòng lặp 3 ca `SW_LC_05`, `06`, `07` trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích bảng dữ liệu để tìm ra lý do vì sao ở phiên bản `v1` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Tài liệu Knowledge Base cấu trúc 2 phân hệ (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo bản **Master Instructions 4 khối** cho Gem `DigiPlus S-Warranty Advisor` đảm bảo (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thiết lập **Quy trình kiểm thử vòng lặp 3 bước** trên Gemini Gems và (20% - 2.0 điểm):**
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

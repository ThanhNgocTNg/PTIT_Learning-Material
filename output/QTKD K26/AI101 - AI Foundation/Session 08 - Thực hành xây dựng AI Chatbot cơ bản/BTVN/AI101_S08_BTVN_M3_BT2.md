# Bài tập về nhà: Đối chiếu và làm sạch chồng chéo điều khoản giữa bảo hành tiêu chuẩn và gói bảo hành rơi vỡ S-Warranty tại DigiPlus

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S08_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Nội dung trọng tâm:** Thực hành: Làm sạch chồng chéo tài liệu Knowledge Base bảo hành
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khi mua điện thoại và máy tính bảng tại DigiPlus, ngoài chế độ Bảo hành chính hãng 12 tháng tiêu chuẩn, khách hàng có thể mua thêm gói bảo hành mở rộng `S-Warranty VIP 1 đổi 1` hoặc `Gói Bảo hành Rơi vỡ - Ngấm nước 12 tháng`. Do các thuật ngữ kỹ thuật khá giống nhau, nhiều khách hàng và cả chatbot thử nghiệm thường nhầm lẫn phạm vi chi trả cũng như mức phí đồng chi trả (Deductible Fee) giữa 3 gói này.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Chuẩn hóa Tri thức Dịch vụ Kỹ thuật (Technical Warranty KB Analyst) tại DigiPlus**. Tài liệu bán hàng nội bộ hiện có nhiều câu mô tả quảng cáo ngắn gọn dễ gây hiểu nhầm chồng chéo (ví dụ: khách mua gói `VIP 1 đổi 1` tưởng làm rơi vỡ màn hình cũng được đổi máy miễn phí, hoặc khách mua gói `Rơi vỡ - Ngấm nước` tưởng không mất đồng phí đồng chi trả nào khi máy nát hoàn toàn). Bạn cần phân tích ma trận 8 điều khoản dưới đây để làm sạch ranh giới trước khi nạp vào Gemini Gems.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu 8 tình huống quyền lợi giữa 3 chế độ bảo hành trích mở rộng từ `Datasets/digiplus_tradein_warranty_kb.csv`:

<div class="overflow-x-auto">

| Clause_ID | Tinh_Huong_Su_Co_Thiet_Bi | BH_Chinh_Hang_12T_Co_Ban | Goi_VIP_1_Doi_1_12T | Goi_Roi_Vo_Ngam_Nuoc_12T | Phi_Dong_Chi_Tra_Khach_Dong | Thoi_Gian_Xu_Ly_Du_Kien | Diem_De_Gay_Nham_Lan_Tren_Bot |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SW_01 | Loi mainboard NSX o thang thu 5 (khong roi mop) | Sua chua thay linh kien tai TTBH Hang | Doi ngay may tuong duong tai DigiPlus | Xu ly theo BH chinh hang | 0% | VIP: 2-24h; Hang: 7-14 ngay | Khach tuong BH co ban thang thu 5 van duoc 1 doi 1 |
| SW_02 | Vo kinh man hinh do truot tay roi xuong san | Tu choi bao hanh (sua dich vu 100% phi) | Tu choi (goi VIP chi bao ve loi NSX) | Ho tro chi tra chi phi sua chua thay man hinh | 10% - 15% chi phi sua chua | 03 - 07 ngay lam viec | Gem hay bao nham goi VIP 1 doi 1 cung bao hanh roi vo |
| SW_03 | May roi xuong ho boi bi ngam nuoc mat nguon nhe | Tu choi bao hanh mien phi | Tu choi bao hanh mien phi | Ho tro sua chua linh kien bi am nuoc | 15% chi phi sua chua | 05 - 10 ngay lam viec | Khach nghi may chong nuoc IP68 thi BH hang phai den mien phi |
| SW_04 | May bi xe can hong nang khong the sua chua | Tu choi bao hanh | Tu choi bao hanh | Doi may tuong duong theo gia tri bao hiem con lai | 25% gia tri hoa don may ban dau | 05 - 07 ngay tham dinh | Bot bao mien phi 100% quen nhac khoan dong chi tra 25% |
| SW_05 | Pin chai duoi 80% dung luong trong 12 thang dau | Thay pin mien phi theo tieu chuan Hang | Doi may hoac thay pin zin nhanh | Khong thuoc pham vi tai nan bat ngo | 0% | 01 - 05 ngay | Nham goi Roi vo cung dung de thay pin chai hao mon |
| SW_06 | Tray xuoc nhe ngoai quan nhung may hoat dong 100% | Khong bao hanh tham my | Khong ap dung doi may vi ly do tham my | Khong chi tra cho hao mon tham my nhe | Khong ap dung | Khong tiep nhan | Khach doi thay vo moi mien phi khi chi xuoc ram nhe |
| SW_07 | May bi mat cap hoac thất lạc không còn xác máy | Khong bao hanh | Khong bao hanh | Khong thuoc pham vi bao hiem roi vo (phai co xac may) | Khong ap dung | Tu choi boi thuong | Nham bao hiem roi vo voi bao hiem mat cap tai san |
| SW_08 | Thoi diem duoc phep mua goi bao hanh mo rong | Tu dong kich hoat khi mua may | Mua kem luc xuat hoa don may (hoac trong 7 ngay kem kiem dinh) | Mua kem ngay tren hoa don mua may moi | Theo bang phi goi | Kich hoat ngay tren ERP | Khach lam vo may roi moi hoi mua bo sung goi Roi vo |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/digiplus_tradein_warranty_kb.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích cột `Diem_De_Gay_Nham_Lan_Tren_Bot` để hệ thống hóa **4 ranh giới phân biệt thiết yếu** giữa 3 gói bảo hành (Lỗi nhà sản xuất so với Tai nạn bất ngờ ngoại lực; Chống nước tiêu chuẩn IP68 so với Từ chối bảo hành vào nước của hãng; Mức phí đồng chi trả `10% - 25%`; và Điều kiện bắt buộc còn xác máy + mua ngay từ đầu).
2. Biên tập lại ma trận trên thành **Tài liệu Knowledge Base chuẩn hóa không chồng chéo** (`DGP_SWarranty_Comparison_KB.md`), sử dụng cấu trúc *Được bảo vệ / Không được bảo vệ / Mức đồng chi trả* rõ ràng cho từng gói.
3. Soạn thảo **4 quy tắc kiểm tra chéo trong Instructions** để ngăn Gemini Gems tư vấn nhầm quyền lợi giữa gói `VIP 1 đổi 1` và gói `Rơi vỡ - Ngấm nước`, đặc biệt khi khách hàng hỏi mua bổ sung gói bảo hành sau khi máy đã bị rơi vỡ (`SW_08`).
4. Nạp tệp `DGP_SWarranty_Comparison_KB.md` và 4 quy tắc kiểm tra chéo vào `Gemini Gems`, chạy kiểm thử 2 tình huống khách dễ hiểu nhầm nhất (máy kháng nước IP68 bị ngấm nước bể bơi và khách hỏi mua gói bảo hành rơi vỡ sau khi máy đã nứt kính) để đánh giá độ chặt chẽ.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Phân tích 4 ranh giới phân biệt cốt lõi giữa 3 gói.
  - (2) Tài liệu `DGP_SWarranty_Comparison_KB.md` đã làm sạch chồng chéo.
  - (3) 4 quy tắc kiểm tra chéo dành cho Gemini Gems.
  - (4) Nhật ký kiểm thử 2 kịch bản bẫy điều khoản bảo hành trên Gemini Gems kèm đánh giá khả năng ngăn ngừa tranh chấp hậu mãi.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích cột `Diem_De_Gay_Nham_Lan_Tren_Bot` để hệ thống hóa **4 ranh giới phân biệt thiết (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên tập lại ma trận trên thành **Tài liệu Knowledge Base chuẩn hóa không chồng chéo** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo **4 quy tắc kiểm tra chéo trong Instructions** để ngăn Gemini Gems (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Nạp tệp `DGP_SWarranty_Comparison_KB.md` và 4 quy tắc kiểm tra chéo vào `Gemini Gems` (20% - 2.0 điểm):**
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

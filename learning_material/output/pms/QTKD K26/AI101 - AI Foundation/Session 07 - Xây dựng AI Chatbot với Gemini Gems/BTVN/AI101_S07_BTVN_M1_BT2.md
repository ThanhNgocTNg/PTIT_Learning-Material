# Bài tập về nhà: Chuẩn hóa bảng quy định bảo hành và làm sạch trang sức bạc, vàng trắng để làm nguồn tri thức cho Gemini Gems tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M1_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 2: Xây dựng Knowledge Base cho Chatbot
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khách hàng sở hữu trang sức bạc cao cấp PNJSilver và trang sức vàng trắng tại Aurelia Jewelry thường xuyên liên hệ hỏi về chi phí làm sạch bằng máy siêu âm, phí xi mạ làm mới định kỳ, gắn lại đá CZ bị rơi và điều chỉnh kích cỡ nhẫn (ni nhẫn). Tuy nhiên, tài liệu nội bộ hiện đang nằm rải rác dưới dạng ghi chú rời rạc của quầy thu ngân, viết tắt nhiều ký hiệu khó hiểu đối với mô hình AI.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Quản trị Tri thức Dịch vụ Khách hàng (Knowledge Base Specialist) tại Aurelia Jewelry**. Khi thử tải trực tiếp bản ghi chú thô đầy từ viết tắt (`MP tđ`, `xi 1l free VIP`, `ko BH đứt dây bạc`) lên mục Knowledge của Gemini Gems, chatbot liên tục giải thích sai phạm vi miễn phí giữa trang sức bạc và trang sức vàng trắng. Bạn được giao nhiệm vụ làm sạch, gỡ bỏ ký hiệu tối nghĩa và chuẩn hóa lại thành một tài liệu Knowledge Base cấu trúc rõ ràng cho Gem.

## 4. Dữ liệu / Thông tin đầu vào
Bảng đối chiếu 8 dòng ghi chú nghiệp vụ thô tại quầy và tham số chuẩn từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Rule_ID | Dong_Trang_Suc | Hang_Muc_Dich_Vu | Ghi_Chu_Tho_Tai_Quay_Chua_Chuan | Muc_Phi_Chuan_Hoa | Thoi_Han_Ap_Dung | Dieu_Kien_Bat_Buoc | Grounded_In_KB |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| KB_BH_01 | Trang suc Vang trang Aurelia Jewelry | Lam sach sieu am & danh bong | MP tđ ko gioi han so lan | Mien phi 100% | Tron doi san pham | San pham mang thuong hieu Aurelia Jewelry | 1 |
| KB_BH_02 | Trang suc Vang trang Aurelia Jewelry | Xi ma Rhodium lam moi | Free 6th dau, sau do tinh phi bang gia quay | Mien phi trong 06 thang dau; tinh phi theo bieu gia tu thang thu 7 | 06 thang dau mien phi | Co hoa don hoac lich su mua hang tren he thong | 1 |
| KB_BH_03 | Trang suc Bac PNJSilver | Danh bong & lam sach | MP 3th dau, VIP duoc MP 12th | Khach thuong mien phi 03 thang dau; Khach hang the VIP mien phi 12 thang | 03 - 12 thang theo hang the | Xac thuc SDT hoi vien MyPNJ | 1 |
| KB_BH_04 | Trang suc Bac PNJSilver | Xi ma trang suc bac | Tinh phi tu dau, ko free (tru loi SX 7 ngay) | Thu phi theo bieu gia dich vu (mien phi neu loi xi ma nha san xuat trong 07 ngay dau) | 07 ngay dau cho loi NSX | Kiem tra ky thuat xac nhan khong do hoa chat | 1 |
| KB_BH_05 | Nhan Vang trang khong dinh da | Chinh ni nhan (+/- 1 den 2 so) | Chinh free neu ko them vang; them vang tinh tien vang | Mien phi cong chinh ni; neu phai them vang tinh theo trong luong vang bo sung | Tron doi san pham | Kieu dang nhan cho phep chinh ni ky thuat | 1 |
| KB_BH_06 | Trang suc dinh da CZ / ECZ | Gan lai da phu <= 3mm bi roi | Free da CZ thuong trong 6th, mat da chinh tinh tien | Mien phi gan da CZ phu <= 3mm trong 06 thang dau; da chu > 3mm tinh phi vat tu | 06 thang dau cho da phu | Ổ chau gan da chua bi bien dang nang | 1 |
| KB_BH_07 | Day chuyen Bac manh PNJSilver | Han noi day bi dut do keo giat | Ko BH free dut do khach, nhan sua co phi 30k-50k | Khong thuoc dien bao hanh mien phi; ho tro han laser co thu phi 30.000 - 50.000 VND/moi han | Theo tinh trang thuc te | Day chua bi nat hoac thieu doan dai | 1 |
| KB_BH_08 | Trang suc thuong hieu ngoai Aurelia Jewelry | Lam sach & xi ma | Chi nhan lam sach nuoc rua nhe, ko nhan xi ma/chinh ni | Ho tro lam sach co ban tai quay; tu choi xi ma, han noi va chinh ni ky thuat | Khong ap dung bao hanh | Mien tru trach nhiem hao hut ngoai quan cu | 1 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Nhận diện ít nhất **4 vấn đề chất lượng dữ liệu** trong cột `Ghi_Chu_Tho_Tai_Quay_Chua_Chuan` (từ viết tắt đa nghĩa, trộn lẫn hai ngôn ngữ Việt - Anh lộn xộn, thiếu chủ ngữ đối tượng áp dụng, gộp điều kiện ngoại lệ trong ngoặc) có nguy cơ làm Gemini Gems trả lời sai.
2. Biên tập toàn bộ 8 quy định trên thành một **Tài liệu Knowledge Base chuẩn Markdown** phân chia thành các mục rõ ràng theo dòng trang sức, câu văn tường minh 100%, không dùng từ viết tắt nội bộ để sẵn sàng đính kèm vào mục `Knowledge` của Gemini Gems.
3. Thiết lập **3 nguyên tắc phản hồi bám sát tài liệu (Grounding Rules)** trong phần Instructions của Gem để đảm bảo chatbot luôn phân biệt rạch ròi quyền lợi giữa Vàng trắng Aurelia Jewelry, Bạc PNJSilver và Trang sức ngoài thương hiệu Aurelia Jewelry.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Phân tích 4 lỗi dữ liệu thô gây nhầm lẫn cho AI.
  - (2) Toàn văn tài liệu Knowledge Base chuẩn hóa cho 8 quy định bảo hành.
  - (3) 3 nguyên tắc Grounding Rules trong Instructions và kết quả hỏi thử trên Gem.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Nhận diện ít nhất **4 vấn đề chất lượng dữ liệu** trong cột `Ghi_Chu_Tho_Tai_Quay_Chua_Chuan` (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Biên tập toàn bộ 8 quy định trên thành một **Tài liệu Knowledge Base (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Thiết lập **3 nguyên tắc phản hồi bám sát tài liệu (25% - 2.5 điểm):**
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

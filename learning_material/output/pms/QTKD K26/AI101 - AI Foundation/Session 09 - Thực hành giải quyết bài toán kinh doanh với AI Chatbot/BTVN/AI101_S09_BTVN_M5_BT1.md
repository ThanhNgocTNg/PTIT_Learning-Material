# Bài tập về nhà: Thiết kế giải pháp AI Chatbot đa kịch bản tối ưu trải nghiệm hội viên FreshClub trên toàn chuỗi siêu thị tại FreshMart

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S09_BTVN_M5_BT1`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Nội dung trọng tâm:** Tổng hợp Session 09: Thiết kế giải pháp Business Case hội viên FreshClub toàn chuỗi
- **Mức độ:** Mức 5: Thiết kế (TK) - EXCELLENT
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Hướng tới cột mốc 15 triệu Hội viên FreshClub vào năm 2026, Ban Điều hành FreshMart phê duyệt dự án xây dựng trợ lý số `WIN Smart Companion` tích hợp ngay trên trang chủ ứng dụng WIN. Trợ lý này phải giải quyết trọn vẹn bài toán kinh doanh kép: vừa giải đáp tức thì 85% câu hỏi chính sách hội viên để giảm chi phí tổng đài, vừa nâng cao mức độ gắn kết sử dụng quyền lợi tiết kiệm 20% hàng tươi sống và thanh toán không tiền mặt của hội viên.

## 3. Tình huống
Bạn đảm nhận vai trò **Chủ nhiệm Giải pháp AI Khách hàng Thân thiết (Loyalty AI Solution Lead) tại FreshMart**. Bạn cần trình bày trước Ban Điều hành một Đề án Giải pháp Business Case hoàn chỉnh (kèm nguyên mẫu chạy thật trên Gemini Gems), kết nối từ bài toán tài chính vận hành, thiết kế kiến trúc đa kịch bản trên Gemini Gems, bộ tiêu chí đánh giá nghiệm thu đến phương án kiểm soát rủi ro trục lợi chính sách hội viên.

## 4. Dữ liệu / Thông tin đầu vào
Bảng dữ liệu Business Case theo tháng của các nhóm yêu cầu Hội viên FreshClub trên toàn chuỗi trích hợp từ `Datasets/freshmart_member_ops_scenarios.csv`:

<div class="overflow-x-auto">

| BC_Code | Nhom_Kich_Ban_Hoi_Vien_WIN | San_Luong_Yeu_Cau_Thang | Ty_Le_Tu_Dong_Muc_Tieu_Pct | Human_Handover_Pct | Accuracy_Hien_Tai_Pct | Rubric_Score_Muc_Tieu_10 | Tac_Dong_Kinh_Doanh_Chinh |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| WIN_BC_01 | Tra cuu danh muc & muc giam 20% BioFresh / WinEco | 68000 | 95 | 5 | 97.0 | 9.4 | Thuc day tan suat mua thuc pham tuoi song hang ngay |
| WIN_BC_02 | Huong dan dang ky moi & kich hoat tren app WIN | 45000 | 96 | 4 | 98.0 | 9.5 | Tang ty le chuyen doi Khach vang lai thanh Hoi vien WIN |
| WIN_BC_03 | Giai thich danh muc loai tru & han muc tieu dung gia dinh | 32000 | 90 | 10 | 86.5 | 9.2 | Giam tranh cai tai quay thu ngan va ngan gom hang si |
| WIN_BC_04 | Tra cuu quy tac tich diem, doi diem & han su dung diem | 38000 | 94 | 6 | 95.5 | 9.3 | Tang ty le quay lai tieu diem tren hoa don lan sau |
| WIN_BC_05 | Tu van uu dai lien ket thanh toan mot cham Techcombank | 27000 | 88 | 12 | 88.0 | 9.1 | Tang ty trong thanh toan khong tien mat chi phi thap |
| WIN_BC_06 | Huong dan tich diem bu hoa don quen doc SDT | 18000 | 85 | 15 | 94.2 | 9.1 | Giu chan trai nghiem tich cuc khi khach quen doc SDT |
| WIN_BC_07 | Tiep nhan sai lech gia/uu dai tren bill POS tai sieu thi | 14000 | 0 | 100 | 95.0 | 9.0 | Rut ngan thoi gian doi soat va hoan chenh lech minh bach |
| WIN_BC_08 | Canh bao giao dich tru diem la & yeu cau gop/doi SDT | 8000 | 0 | 100 | 96.0 | 9.4 | Bao ve an toan tai san diem thuong va du lieu PII |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/freshmart_member_ops_scenarios.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân tích quy mô Business Case: tính tổng sản lượng yêu cầu/tháng trên toàn bộ 8 nhóm kịch bản và tổng số lượt yêu cầu mà `WIN Smart Companion` **giải quyết tự động hoàn toàn mỗi tháng** theo `Ty_Le_Tu_Dong_Muc_Tieu_Pct`, đối chiếu với mục tiêu giải tải 85% tổng đài của Ban Điều hành.
2. Thiết kế **Bản đặc tả Knowledge Base & Master Instructions 4 khối hoàn chỉnh** cho `WIN Smart Companion` trên Gemini Gems, giải quyết đồng thời 3 bài toán: trả lời súc tích chuẩn Mobile-First, bóc tách chính xác giỏ hàng có mặt hàng loại trừ/chạm hạn mức (`WIN_BC_03`) và đóng gói phiếu bàn giao chuẩn cho `WIN_BC_07`, `08`.
3. Xây dựng **Ma trận Kiểm thử Nghiệm thu 8 kịch bản** kèm tiêu chí chấm điểm định lượng để đảm bảo mọi nhóm đều đạt `Rubric_Score_Muc_Tieu_10 >= 9,0`.
4. Thực hành khởi tạo nguyên mẫu trên Gemini Gems và chạy demo 2 kịch bản phức tạp kết hợp (`WIN_BC_01 + 03 + 05` trong một câu hỏi giỏ hàng thanh toán Techcombank, và `WIN_BC_08` khách báo mất điện thoại sợ kẻ gian quét hết điểm WIN).

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4 (có thể đối chiếu thêm ngữ cảnh quy chế trong `Datasets/freshmart_member_ops_scenarios.csv`), dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **650 - 800 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Lượng hóa quy mô tự động hóa theo tháng so với KPI 85%.
  - (2) Thiết kế KB cốt lõi & Master Instructions 4 khối.
  - (3) Ma trận kiểm thử nghiệm thu 8 nhóm.
  - (4) Log chạy demo 2 kịch bản trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân tích quy mô Business Case (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Bản đặc tả Knowledge Base & Master Instructions 4 khối hoàn chỉnh** (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Xây dựng **Ma trận Kiểm thử Nghiệm thu 8 kịch bản** kèm tiêu chí (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Thực hành khởi tạo nguyên mẫu trên Gemini Gems và chạy demo 2 kịch (20% - 2.0 điểm):**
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

# Bài tập về nhà: Thiết kế Knowledge Base tích hợp chính sách tích điểm hạng thẻ VIP và quy chế thu đổi kim cương GIA tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M2_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Tích hợp đa tài liệu KB và kiểm thử nhất quán
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Nhóm khách hàng sở hữu thẻ thành viên cao cấp tại Aurelia Jewelry (Hạng Kết nối, Thành viên, Đồng hành, Thân thiết) thường thực hiện các giao dịch nâng cấp (Upgrade) trang sức kim cương GIA đồng thời sử dụng ưu đãi chiết khấu sinh nhật hoặc điểm tích lũy MyPNJ. Tư vấn viên tại cửa hàng Flagship Aurelia Jewelry Next cần một trợ lý Gemini Gems có khả năng kết nối chính xác cả hai nguồn tài liệu: Quy chế thu đổi kim cương GIA và Chính sách hạng thẻ VIP mà không nhầm lẫn điều kiện áp dụng đồng thời.

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Phát triển Giải pháp Tư vấn Khách hàng Cao cấp (VIP Clienteling AI Specialist) tại Aurelia Jewelry**. Điểm khó nhất trong chính sách kết hợp là: ưu đãi giảm giá hạng thẻ VIP khi nâng cấp kim cương chỉ tính trên **phần giá trị chênh lệch trả thêm**, không tính trên tổng giá trị viên kim cương mới, và không cộng dồn cùng lúc với các chương trình giảm giá sâu Flash Sale. Khi hai tệp văn bản viết rời nhau, Gemini Gems thường tính chiết khấu VIP trên toàn bộ giá viên mới gây sai lệch hàng chục triệu đồng.

## 4. Dữ liệu / Thông tin đầu vào
Bảng thông số quy chế thu đổi kim cương GIA và quyền lợi hạng thẻ VIP trích hợp từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| Policy_ID | Nhom_Chinh_Sach | Phan_Khuc_Ap_Dung | Ty_Le_Doi_Lon_Hon_Hoac_Uu_Dai | Ty_Le_Thu_Mua_Lai | Quy_Tac_Ket_Hop_Uu_Dai_VIP | Dieu_Kien_Ranh_Gioi | Consistency_Target_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| VIP_DIA_01 | Kim cuong rời GIA | Tu 3.6 ly den duoi 4.5 ly | Doi lon hon: 90% | Thu mua: 85% | Uu dai VIP tinh tren phan chenh lech tra them | Vien moi phai co gia tri cao hon gia tri thu doi vien cu | 9.3 |
| VIP_DIA_02 | Kim cuong rời GIA | Tu 4.5 ly den duoi 5.0 ly | Doi lon hon: 91% | Thu mua: 86% | Uu dai VIP tinh tren phan chenh lech tra them | Con nguyen giay GIA khong rach nhoè, khop ma laser | 9.3 |
| VIP_DIA_03 | Kim cuong rời GIA | Tu 5.0 ly den duoi 6.0 ly | Doi lon hon: 93% | Thu mua: 88% | Uu dai VIP tinh tren phan chenh lech tra them | Con nguyen giay GIA khong rach nhoè, khop ma laser | 9.4 |
| VIP_DIA_04 | Kim cuong rời GIA | Tu 6.0 ly tro len | Doi lon hon: 95% | Thu mua: 90% | Uu dai VIP tinh tren phan chenh lech tra them (co tran giam) | Tham dinh ngoc hoc chuyen sau tai trung tam Aurelia Jewelry | 9.4 |
| VIP_DIA_05 | Hang the Kết nối / Thành viên | Doanh so tich luy < 50 trieu | Uu dai mua moi kim cuong rời: 0% - 1% | Khong anh huong ty le thu mua | Tich diem co ban theo doanh thu thuc tra | Xac thuc SDT tren ung dung MyPNJ | 9.2 |
| VIP_DIA_06 | Hang the Đồng hành | Doanh so tich luy 50 - < 150 trieu | Uu dai kim cuong rời: 1.5% (sinh nhat 2.5%) | Khong anh huong ty le thu mua | Chi giam tren Khoan_Chenh_Lech = Gia_Vien_Moi - Gia_Thu_Doi_Vien_Cu | Khong cong don chuong trinh Flash Sale / Gia dac biet | 9.3 |
| VIP_DIA_07 | Hang the Thân thiết (VIP cao nhat) | Doanh so tich luy >= 150 trieu | Uu dai kim cuong rời: 2.5% (sinh nhat 4.0%) | Tang them 1 ngay xu ly uu tien giam dinh | Chi giam tren Khoan_Chenh_Lech, toi da khong vuot tran uu dai sinh nhat | Chi ap dung chinh chu the VIP trong thang sinh nhat | 9.5 |
| VIP_DIA_08 | Vo trang suc dinh kim cuong | Tat ca hang the VIP | Doi vo moi cao hon: 85% | Thu mua vo: 80% | Uu dai VIP cho Vo trang suc tinh rieng voi Vien chu GIA | Tach hoa don hoac dong san pham Vien chu va Vo ro rang | 9.2 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Xây dựng **Công thức toán học tường minh** tính số tiền khách hàng VIP thực trả khi đổi nâng cấp viên kim cương GIA cũ lên viên kim cương GIA mới lớn hơn trong tháng sinh nhật, và tính tay kết quả chuẩn cho bài toán mẫu: *Khách hạng Thân thiết (`VIP_DIA_07`) trong tháng sinh nhật đem viên GIA 4.6 ly (giá hóa đơn cũ 80.000.000đ, còn nguyên giấy GIA) đổi lên viên GIA 5.4 ly (giá niêm yết mới 150.000.000đ)*.
2. Thiết kế **Tài liệu Knowledge Base tích hợp** (`AUR_VIP_Diamond_Upgrade_KB.md`) trình bày cả bảng bậc kích thước kim cương GIA, bảng quyền lợi thẻ VIP và khối công thức kết hợp kèm ví dụ minh họa mẫu để Gemini Gems học chính xác logic tính chênh lệch.
3. Soạn thảo bản `Instructions 4 khối` cho Gem tư vấn nâng cấp kim cương GIA (quy định rõ trình tự 4 bước tính chênh lệch và không cộng dồn giá đặc biệt), sau đó cấu hình trên `Gem manager` kèm tệp `Knowledge Base` và chạy kiểm thử bài toán chuẩn cùng câu hỏi bẫy đòi giảm giá sinh nhật trên toàn bộ giá trị viên mới.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Công thức chuẩn và đáp số tính tay bài toán nâng cấp kim cương.
  - (2) Tài liệu `AUR_VIP_Diamond_Upgrade_KB.md`.
  - (3) Bản `Instructions 4 khối` hoàn chỉnh và nhật ký kiểm thử thực tế cả kịch bản chuẩn lẫn kịch bản bẫy điều kiện trên Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Xây dựng **Công thức toán học tường minh** tính số tiền khách hàng VIP (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Thiết kế **Tài liệu Knowledge Base tích hợp** (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Soạn thảo bản `Instructions 4 khối` cho Gem tư vấn nâng cấp kim cương GIA (25% - 2.5 điểm):**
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

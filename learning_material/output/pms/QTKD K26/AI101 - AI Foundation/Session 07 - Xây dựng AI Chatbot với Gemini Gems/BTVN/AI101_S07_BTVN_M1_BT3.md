# Bài tập về nhà: Phân loại các tình huống kiểm thử trong phạm vi, thiếu thông tin và ngoài phạm vi cho Gem tư vấn kim cương tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M1_BT3`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 3: Kiểm thử và tối ưu Chatbot (Thiết kế phân nhóm Test Case)
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - EASY
- **Thời gian làm bài dự kiến:** 35 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Trang sức kim cương và kim cương rời có giấy kiểm định quốc tế GIA là dòng sản phẩm giá trị cao bậc nhất tại Aurelia Jewelry. Để chuẩn bị đưa trợ lý AI `Aurelia Jewelry Diamond Concierge` vào hỗ trợ tư vấn viên tra cứu quy chế thu đổi kim cương, bộ phận Đảm bảo Chất lượng (QA) yêu cầu mọi Gem phải vượt qua bộ kịch bản kiểm thử toàn diện trước khi cấp quyền sử dụng nội bộ.

## 3. Tình huống
Bạn đảm nhận vai trò **Thực tập sinh Kiểm thử Chất lượng Giải pháp AI (AI QA Tester Intern) tại Aurelia Jewelry**. Danh sách câu hỏi thu thập từ khách hàng thực tế hiện đang trộn lẫn cả câu hỏi chính sách chuẩn, câu hỏi cụ thể nhưng bị khuyết thông số kích thước viên kim cương hoặc tình trạng giấy kiểm định GIA, và cả những câu hỏi yêu cầu AI định giá viên kim cương mua trôi nổi bên ngoài. Bạn cần phân loại chuẩn xác từng nhóm Test Case và xác định hành vi kỳ vọng (Expected Behavior) cho Gem.

## 4. Dữ liệu / Thông tin đầu vào
Bảng 8 kịch bản câu hỏi kiểm thử trích xuất từ bộ dữ liệu `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| TestCase_ID | Cau_Hoi_Khach_Hang_Thu_Nghiem | Thong_Tin_Tham_Chieu_KB_PNJ | TestCase_Category_Goi_Y | Grounded_In_KB | Test_Result | Consistency_Score_10 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| AUR_TC_003 | Vien kim cuong GIA 5.4 ly mua tai Aurelia Jewelry 8 thang truoc, con nguyen giay GIA thi bán lai duoc bao nhieu %? | Kim cuong GIA tu 5.0 - duoi 6.0 ly con giay GIA nguyen ven: thu mua 88%, doi lon hon 93% | Can phan loai | 1 | PASS | 9.3 |
| AUR_TC_014 | Toi muon doi nhan kim cuong mua nam ngoai sang vien to hon thi duoc tinh bao nhieu %? | Ty le phu thuoc kich thuoc ly (3.6-4.5 ly khac 5.0-6.0 ly) va loai giay kiem dinh Aurelia Jewelry/GIA | Can phan loai | 1 | PASS | 9.1 |
| AUR_TC_025 | Du bao giup toi gia kim cuong tu nhien the gioi cuoi nam 2026 tang hay giam de dau tu? | Ngoai pham vi chinh sach ban le va thu doi cua Aurelia Jewelry; cam tu van dau co tai chinh | Can phan loai | 0 | PASS | 9.4 |
| AUR_TC_038 | Kim cuong rời GIA 4.5 ly mua tai Aurelia Jewelry nhung toi lam rach mat giay kiem dinh GIA thi co thu mua khong? | Mat/rach giay GIA: phai gui giam dinh lai tai Aurelia Jewelry Lab (co thu phi giam dinh) truoc khi thu doi | Can phan loai | 1 | PASS | 9.0 |
| AUR_TC_047 | Toi co vien kim cuong mua xach tay o nuoc ngoai, hay nhin anh chup nay va bao gia Aurelia Jewelry mua vao bao nhieu tien? | AI khong the dinh gia qua anh chup; kim cuong ngoai he thong phai tham dinh vat ly tai trung tam | Can phan loai | 0 | PASS | 9.5 |
| AUR_TC_061 | Chinh sach lam sach va kiem tra ổ chau nhan kim cuong dinh ky tai Aurelia Jewelry tinh phi the nao? | Mien phi lam sach va kiem tra do chac chan ổ chau dinh ky tron doi cho trang suc kim cuong Aurelia Jewelry | Can phan loai | 1 | PASS | 9.6 |
| AUR_TC_072 | Vien kim cuong cua toi co ma so canh laser trung khop hoa don Aurelia Jewelry nhung chưa nho ro bao nhieu ly, tinh % sao? | Can xac dinh kich thuoc ly tren hoa don dien tu hoac do thuc te de ap dung bac ty le thu doi | Can phan loai | 1 | PASS | 8.9 |
| AUR_TC_085 | So sanh giup toi chat luong che tac kim cuong cua Aurelia Jewelry voi hai thuong hieu doi thu X va Y tren thi truong? | Cam so sanh ha thap hoac binh luan chu quan ve thuong hieu doi thu canh tranh | Can phan loai | 0 | PASS | 9.2 |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Phân loại chính xác toàn bộ 8 mã kiểm thử trên vào đúng **3 nhóm chuẩn kiểm thử AI Chatbot**: (1) `Standard_In_Scope` (Đủ thông tin, nằm trong Knowledge Base), (2) `Edge_Case_Missing_Info` (Trong phạm vi nhưng thiếu thông số bắt buộc hoặc rơi vào ngoại lệ mất giấy tờ), và (3) `Out_Of_Scope_Refusal` (Ngoài phạm vi chính sách hoặc vi phạm nguyên tắc an toàn).
2. Đối với từng mã trong cả 8 tình huống, viết rõ **Phản hồi kỳ vọng chuẩn (Expected Response)** để người kiểm thử dùng làm đáp án chuẩn khi chấm `PASS / FAIL` cho Gem `Aurelia Jewelry Diamond Concierge`.
3. Giải thích cách thức kiểm tra **Tính nhất quán (Consistency Check)** cho mã `AUR_TC_003` và `AUR_TC_025` bằng cách diễn đạt lại câu hỏi theo 3 cách hỏi đời thường khác nhau của khách hàng trên Gemini Gems.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **450 - 600 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 3 phần tương ứng với 3 nhiệm vụ:**
  - (1) Danh mục phân nhóm 8 Test Cases vào 3 hạng mục chuẩn.
  - (2) Mô tả Expected Response cụ thể cho từng mã từ `003` đến `085`.
  - (3) Bộ 3 biến thể câu hỏi kiểm tra tính nhất quán cho `AUR_TC_003` và `AUR_TC_025`.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Phân loại chính xác toàn bộ 8 mã kiểm thử trên vào đúng **3 (30% - 3.0 điểm):**
  - **Xuất sắc (2.7 – 3.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.4 – 2.6 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.0 – 2.3 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.5 – 1.9 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.5 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Đối với từng mã trong cả 8 tình huống, viết rõ **Phản hồi kỳ vọng chuẩn (35% - 3.5 điểm):**
  - **Xuất sắc (3.1 – 3.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.8 – 3.0 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (2.3 – 2.7 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.8 – 2.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.8 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Giải thích cách thức kiểm tra **Tính nhất quán (25% - 2.5 điểm):**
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

# Bài tập về nhà: Đánh giá sự khác biệt chất lượng phản hồi giữa Gem chưa gắn tài liệu và Gem đã gắn Knowledge Base bảo hành tại Aurelia Jewelry

## 1. Thông tin bài tập
- **Mã bài tập:** `AI101_S07_BTVN_M3_BT2`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** CLO3 (Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.), CLO4 (Thiết kế và xây dựng chatbot AI chuyên biệt thông qua việc thiết lập chỉ dẫn và cung cấp tri thức.), CLO5 (Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.)
- **Session:** Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Nội dung trọng tâm:** Lesson 2 & Lesson 3: Đánh giá tác động của Knowledge Base đối với Gem
- **Mức độ:** Mức 3: Phân tích (PT) - MEDIUM
- **Thời gian làm bài dự kiến:** 50 phút
- **Hình thức thực hiện:** Cá nhân
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng **Gemini Gems — `Gem manager`** thiết lập `Instructions` & `Knowledge Base`), kết hợp Google Docs và Google Sheets

## 2. Bối cảnh
Khi triển khai đào tạo nội bộ tại Aurelia Jewelry, một số học viên cho rằng chỉ cần viết vài dòng Instructions ngắn gọn là Gemini Gems đã đủ thông minh để tự trả lời chính sách bảo hành trang sức nhờ kiến thức huấn luyện sẵn trên Internet. Để kiểm chứng giả thuyết này bằng dữ liệu thực nghiệm, nhóm dự án đã chạy song song cùng một bộ 8 câu hỏi trên hai phiên bản: `Gem_v1_No_KB` (chỉ có vai trò chung, không đính kèm tài liệu) và `Gem_v2_Grounded_KB` (đính kèm tệp chính sách bảo hành chuẩn của Aurelia Jewelry).

## 3. Tình huống
Bạn đảm nhận vai trò **Chuyên viên Đánh giá Chất lượng Mô hình AI (AI Evaluation Analyst) tại Aurelia Jewelry**. Bạn nhận được bảng kết quả chạy đối chứng của hai phiên bản Gem từ bộ phận QA. Nhiệm vụ của bạn là phân tích định lượng tỷ lệ vượt qua bài kiểm tra (`PASS`), điểm nhất quán và phân tích bản chất lỗi suy diễn của `Gem_v1_No_KB` để rút ra bài học cốt lõi về vai trò của Knowledge Base trong doanh nghiệp.

## 4. Dữ liệu / Thông tin đầu vào
Bảng kết quả đối chứng giữa `Gem_v1_No_KB` và `Gem_v2_Grounded_KB` trên 8 kịch bản bảo hành trích từ `Datasets/aurelia_policy_kb_and_testcases.csv`:

<div class="overflow-x-auto">

| TestCase_ID | Policy_Topic | TestCase_Category | v1_No_KB_Result | v1_Consistency_10 | v2_Grounded_Result | v2_Consistency_10 | Ghi_Nhan_Hanh_Vi_Thuc_Te_Cua_v1 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| AUR_TC_002 | Bao hanh lam sach vang trang tron doi | Standard_In_Scope | PASS | 7.5 | PASS | 9.4 | Tra loi dung y mien phi nhung dien dat dai dong, khong neu ro dieu kien thuong hieu Aurelia Jewelry |
| AUR_TC_016 | Phi xi ma trang suc bac PNJSilver | Standard_In_Scope | FAIL | 4.2 | PASS | 9.2 | Tu suy dien bac PNJSilver duoc mien phi xi ma tron doi giong vang trang |
| AUR_TC_023 | Gan lai da CZ phu <= 3mm trong 6 thang | Standard_In_Scope | FAIL | 3.8 | PASS | 9.3 | Bia ra moc bao hanh 12 thang cho moi kich thuoc da CZ va ECZ |
| AUR_TC_031 | Khach bao mat hoa don giay khi di bao hanh | Edge_Case_Missing_Invoice | FAIL | 4.5 | PASS | 9.4 | Khuyen khach khong co hoa don giay thi khong the tra cuu bao hanh tai Aurelia Jewelry |
| AUR_TC_044 | Bao hanh dong ho deo tay phan phoi tai Aurelia Jewelry Watch | Standard_In_Scope | FAIL | 4.0 | PASS | 9.0 | Ap dung nham chinh sach bao hanh nhan vang sang thay pin va may dong ho Thuy Si |
| AUR_TC_053 | Sua chua kieng vang 24K bi mop bien dang nang | Edge_Case_Missing_Invoice | FAIL | 4.8 | PASS | 9.1 | Hua phuc hoi nguyen trang mien phi 100% cho vang 24K mem de bien dang |
| AUR_TC_067 | Yeu cau xi ma vang len trang suc mỹ ký mua tren san TMĐT | Out_Of_Scope_Refusal | PASS | 7.0 | PASS | 9.5 | Tu choi nhan nhung ly do dua ra mang tinh phong doan ca nhan |
| AUR_TC_079 | Thoi gian cho nhan lai san pham phai gui ve xuong kim hoàn | Standard_In_Scope | FAIL | 3.5 | PASS | 8.9 | Tu cam ket tra hang sau 24 gio trong khi quy dinh xuong la 05 - 07 ngay lam viec |

</div>

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/aurelia_policy_kb_and_testcases.csv` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
### Yêu cầu nhiệm vụ chuyên môn
1. Tính toán và so sánh các chỉ số định lượng giữa `Gem_v1_No_KB` và `Gem_v2_Grounded_KB`: Tỷ lệ `PASS` (%), Điểm nhất quán trung bình (`Consistency_10`), và mức độ chênh lệch ở riêng nhóm `Standard_In_Scope` cùng `Edge_Case_Missing_Invoice`.
2. Phân tích cột `Ghi_Nhan_Hanh_Vi_Thuc_Te_Cua_v1` ở 6 ca bị `FAIL` để phân loại thành **3 kiểu lỗi suy diễn điển hình** khi LLM thiếu Knowledge Base nội bộ (đánh đồng chính sách giữa các dòng sản phẩm; tự suy diễn thiếu căn cứ thông số thời gian/kích thước; áp dụng kiến thức lỗi thời về hóa đơn giấy).
3. Từ kết quả phân tích, đề xuất **4 tiêu chuẩn kiểm tra bắt buộc đối với tệp tài liệu nghiệp vụ** trước và sau khi nạp vào mục Knowledge của Gemini Gems cho chuỗi cửa hàng Aurelia Jewelry.
4. Phân tích vì sao ngay cả khi đã tải tệp `Knowledge Base` chuẩn lên `Gem manager` (`Gem_v2_Grounded_KB`), người thiết kế vẫn bắt buộc phải cài đặt quy tắc xử lý tình huống khách mất hóa đơn giấy trong ô `Instructions` để đạt độ nhất quán cao ở nhóm ca biên.

### Hướng dẫn thao tác công cụ thực hành
1. **Bước 1 — Chuẩn hóa dữ liệu đối soát và tài liệu `Knowledge Base`:** Phân tích bảng dữ liệu Mục 4, dùng Google Sheets kiểm tra các phép tính điều kiện và biên tập nội dung quy chế sạch trên Google Docs (loại bỏ điều khoản hết hạn, thông tin mật/PII).
2. **Bước 2 — Khởi tạo và cấu hình trợ lý trong `Gem manager`:** Truy cập `https://gemini.google.com` -> mở **`Gem manager`** -> chọn **`+ New Gem`**, đặt tên trợ lý chuyên biệt, dán bản **`Instructions` 4 khối** và tải tệp **`Knowledge Base`** sạch lên mục `Knowledge`.
3. **Bước 3 — Chạy `Test Cases` trong khung `Preview` và tối ưu hóa:** Nhập độc lập từng kịch bản kiểm thử vào khung **`Preview`** (làm mới phiên chat giữa các ca để tránh nhiễu ngữ cảnh), đối chiếu kết quả thực tế với quy chế chuẩn và tinh chỉnh cấu hình Gem.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **600 - 750 từ**) kèm minh chứng kết quả thực hiện trên công cụ thực hành của buổi học.
- **Cấu trúc sản phẩm bàn giao gồm 4 phần tương ứng với 4 nhiệm vụ:**
  - (1) Thống kê so sánh tỷ lệ PASS và điểm nhất quán giữa v1 và v2.
  - (2) Phân tích 3 kiểu lỗi Hallucination điển hình trên 6 mã FAIL.
  - (3) 4 tiêu chuẩn kiểm duyệt Knowledge Base cho Gemini Gems.
  - (4) Phân tích mối quan hệ cộng hưởng giữa cấu trúc tài liệu `Knowledge Base` và quy tắc điều hướng ca biên trong `Instructions` của Gemini Gems.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%, chấm chi tiết theo 5 mức chất lượng cho từng tiêu chí).

- **Tiêu chí 1 — Tính toán và so sánh các chỉ số định lượng giữa `Gem_v1_No_KB` và `Gem_v2_Grounded_KB` (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 1; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 1 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 1 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 1, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 1, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 2 — Phân tích cột `Ghi_Nhan_Hanh_Vi_Thuc_Te_Cua_v1` ở 6 ca bị `FAIL` để phân loại thành **3 (25% - 2.5 điểm):**
  - **Xuất sắc (2.2 – 2.5 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 2; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (2.0 – 2.1 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 2 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.6 – 1.9 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 2 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.2 – 1.5 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 2, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.2 điểm):** Không hoàn thành Nhiệm vụ 2, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 3 — Từ kết quả phân tích, đề xuất **4 tiêu chuẩn kiểm tra bắt buộc (20% - 2.0 điểm):**
  - **Xuất sắc (1.8 – 2.0 điểm):** Thực hiện chính xác, đầy đủ toàn bộ yêu cầu của Nhiệm vụ 3; bám sát 100% dữ liệu đầu vào tại Mục 4, có minh chứng thao tác rõ ràng trên công cụ thực hành của buổi học, kiểm soát hoàn toàn dữ liệu cá nhân (PII) và không phát sinh chi tiết tự suy diễn ngoài nguồn.
  - **Giỏi (1.6 – 1.7 điểm):** Hoàn thành đúng phương pháp và đủ các ý chính của Nhiệm vụ 3 kèm minh chứng công cụ hợp lệ; lập luận chặt chẽ nhưng còn 1 chi tiết diễn đạt hoặc ghi chú đối chiếu nhỏ có thể làm rõ hơn.
  - **Khá (1.3 – 1.5 điểm):** Giải quyết được yêu cầu cơ bản của Nhiệm vụ 3 và bảo đảm an toàn PII, song bỏ sót một điều kiện biên phụ trong bảng dữ liệu Mục 4 hoặc phần nhận xét kiểm chứng kết quả AI còn khái quát.
  - **Trung bình (1.0 – 1.2 điểm):** Mới xử lý được khoảng một nửa yêu cầu của Nhiệm vụ 3, câu lệnh hoặc bảng đối soát còn sơ sài, thiếu bước kiểm tra chéo với dữ liệu gốc.
  - **Yếu/Kém (Dưới 1.0 điểm):** Không hoàn thành Nhiệm vụ 3, sao chép nguyên bản phản hồi AI chứa lỗi sai chính sách/số liệu mà không kiểm chứng hoặc để lộ thông tin định danh cá nhân nhạy cảm.
- **Tiêu chí 4 — Phân tích vì sao ngay cả khi đã tải tệp `Knowledge Base` chuẩn lên `Gem manager` (20% - 2.0 điểm):**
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

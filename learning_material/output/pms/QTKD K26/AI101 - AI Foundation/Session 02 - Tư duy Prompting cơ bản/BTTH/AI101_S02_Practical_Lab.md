# Bài thực hành Session 02: Tư duy Prompting cơ bản — Chuyển đổi Yêu cầu CSKH Đa kênh thành Câu lệnh Chuẩn RCTCO tại UrbanMate

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 02 — Tư duy Prompting cơ bản (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Thương hiệu thời trang thương mại điện tử D2C giả định UrbanMate
- **Chuẩn đầu ra đáp ứng:** `CLO2`, `CLO5`
  - `CLO2`: Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 30 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (`gemini.google.com`), Google Sheets và Phiếu trình bày bài làm (`AI101_S02_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Nhận diện 5 lỗi giao tiếp phổ biến khiến câu trả lời của AI bị sai lệch chính sách hoặc thiếu phù hợp ngữ cảnh trên tập dữ liệu 120 yêu cầu khách hàng của UrbanMate.
- Chuyển đổi yêu cầu nghiệp vụ bán lẻ trực tuyến thành danh mục thông tin đầu vào đầy đủ trước khi soạn câu lệnh.
- Thiết kế và tinh chỉnh câu lệnh chuẩn 5 thành phần **`RCTCO`** (`Role` – `Context` – `Task` – `Constraints` – `Output Format`) kết hợp cặp thẻ `<data>...</data>` trực tiếp trên **Google Gemini**.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`CSKH Intern` tại Trung tâm Trải nghiệm Khách hàng Đa kênh của thương hiệu thời trang trực tuyến giả định UrbanMate**.

### Tình huống kinh doanh
Trung tâm CSKH của **UrbanMate** xử lý tin nhắn khách hàng qua 5 kênh (`Facebook Inbox`, `Zalo OA`, `Shopee Chat`, `TikTok Shop`, `Email CSKH`) cho 5 dòng sản phẩm (`Ao Thun Excool`, `Ao Polo Cafe`, `Do Lot Nam Modal`, `Quan Short The Thao`, `Tat Khu Mui`). Khảo sát **120 yêu cầu thực tế** cho thấy khi nhân viên mới đặt câu lệnh sơ lược thiếu bối cảnh, phản hồi nháp của AI thường hứa đổi trả nhầm cho cả các đơn hàng đã nhận vượt quá thời hạn 60 ngày hoặc bỏ qua điều kiện tem niêm phong của nhóm đồ lót.

Ngược lại, khi áp dụng khung cấu trúc **5 thành phần `RCTCO`**, chất lượng phản hồi cải thiện rõ rệt và bám sát cam kết thời gian xử lý (`Resolution_SLA_Hours`). Trong **30 phút** thực hành tại lớp, bạn cần lọc nhanh dữ liệu trên Google Sheets, bóc tách 02 ca đối lập và trực tiếp thiết kế – hiệu chỉnh câu lệnh `RCTCO` trên Google Gemini.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/urbanmate_customer_requests_raw.csv` (120 bản ghi × 11 cột).
- **Các trường dữ liệu:** `Request_ID`, `Channel`, `Product_Line`, `Customer_Intent`, `Order_Days_Ago`, `Common_Prompt_Flaw`, `Raw_Prompt_Score_10`, `Structured_RCTCO_Score_10`, `Resolution_SLA_Hours`, `Order_Value_VND`, `Customer_Raw_Message`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 120 dòng × 11 cột; Tổng `Order_Value_VND` = 55.380.000 VNĐ; Điểm `Raw_Prompt_Score_10` trung bình = 4.20/10; Điểm `Structured_RCTCO_Score_10` trung bình = 8.93/10 (trần kênh chat tối đa 90 từ).
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — Đối soát điểm số & Lọc ca biên 60 ngày):** Tải `urbanmate_customer_requests_raw.csv` lên Google Sheets, tạo bản sao làm việc, tính trung bình `Raw_Prompt_Score_10`, `Structured_RCTCO_Score_10` và bật `Filter` lọc nhanh các dòng có `Order_Days_Ago > 60`.
**Bước 2 (Google Gemini — Dựng khung 5 thành phần `RCTCO` & thẻ `<data>`):** Mở **`+ New chat`** trên `gemini.google.com`, dùng `Shift + Enter` tách rõ 5 khối `[Role]`, `[Context]`, `[Task]`, `[Constraints]`, `[Output Format]` và đặt nguyên văn `Customer_Raw_Message` vào trong cặp thẻ `<data>...</data>`.
**Bước 3 (Tinh chỉnh trực tiếp bằng nút `Edit`):** Sau khi kiểm tra phản hồi đầu tiên của Google Gemini, nhấp biểu tượng cây bút **`Edit`** cạnh câu lệnh vừa gửi để bổ sung điều kiện ràng buộc phủ định vào khối `[Constraints]` rồi nhấn **`Update`**.

### Nhiệm vụ 1: Đối soát điểm chất lượng câu lệnh và lọc nhóm đơn quá hạn 60 ngày trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)
1. Trên tab bản sao làm việc của Google Sheets, dùng các hàm `AVERAGE`, `COUNTIF` để tính điểm trung bình của `Raw_Prompt_Score_10`, `Structured_RCTCO_Score_10` và đếm số lượng ca theo 5 nhóm lỗi tại cột `Common_Prompt_Flaw`.
2. Dùng bộ lọc (`Filter`) xác định tổng số yêu cầu có `Order_Days_Ago > 60` để nhận diện nhóm đơn hàng cần quy trình từ chối khéo léo đúng chính sách.

### Nhiệm vụ 2: Chuyển đổi 02 yêu cầu khách hàng đối lập thành đặc tả thông tin đầu vào (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)
1. Chọn **02 bản ghi đối lập** từ tệp CSV: **Tình huống A** là đơn hàng trong hạn chính sách (`Order_Days_Ago <= 60`) và **Tình huống B** là đơn hàng đã quá hạn đổi trả (`Order_Days_Ago > 60`) hoặc thuộc nhóm sản phẩm nhạy cảm niêm phong (`Do Lot Nam Modal`).
2. Điền vào Phiếu trình bày bài làm bảng xác định rõ cho từng tình huống: mục tiêu giao tiếp cần đạt, các thông số đầu vào bắt buộc trích từ CSV (`Channel`, `Product_Line`, `Order_Days_Ago`, `Resolution_SLA_Hours`, `Order_Value_VND`, `Customer_Raw_Message`) và định dạng văn bản đầu ra phù hợp với kênh tương tác.

### Nhiệm vụ 3: Thiết kế và thực nghiệm câu lệnh chuẩn 5 thành phần RCTCO trên Google Gemini (Phân tích — 10 phút — 3.0 điểm)
1. Trên phiên **`+ New chat`** thứ nhất của Google Gemini, nhập thử một câu lệnh sơ lược thiếu ngữ cảnh (4–6 từ) cho Tình huống B và ghi nhận những điểm sai lệch chính sách trong câu trả lời của AI.
2. Mở phiên **`+ New chat`** thứ hai độc lập, soạn thảo và thực thi câu lệnh hoàn chỉnh theo đúng **5 thành phần `RCTCO`** (`[Role]`, `[Context]`, `[Task]`, `[Constraints]`, `[Output Format]`) có bọc dữ liệu khách hàng trong cặp thẻ `<data>...</data>` cho cả Tình huống A và Tình huống B; đối sánh cụ thể sự thay đổi chất lượng phản hồi.

### Nhiệm vụ 4: Tinh chỉnh ràng buộc bằng nút `Edit` và chuẩn hóa mẫu câu lệnh cho đội CSKH (Sáng tạo — 7 phút — 2.5 điểm)
1. Rà soát phản hồi của Google Gemini ở Tình huống B xem AI có tự suy diễn thông tin không có thật (như mã ưu đãi đền bù không tồn tại, số điện thoại tổng đài giả định hoặc lời hứa ngoại lệ sai quy chế) hay không, sau đó dùng nút **`Edit`** bổ sung tối thiểu **02 ràng buộc phủ định rõ ràng** vào khối `[Constraints]`.
2. Đóng gói 01 mẫu khung câu lệnh `RCTCO` chuẩn (có đánh dấu các vị trí điền thông tin `[Kênh]`, `[Dòng sản phẩm]`, `[Số ngày từ lúc nhận hàng]`, `[Tin nhắn khách hàng]`) ngay trong Phiếu trình bày bài làm để nhân viên mới sử dụng thống nhất mà không phát sinh chi phí đào tạo lại.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Bảng chẩn đoán lỗi câu lệnh trên Google Sheets:** Chứa bảng thống kê theo `Common_Prompt_Flaw` và bộ lọc các ca `Order_Days_Ago > 60` (chia sẻ quyền xem `Viewer`).
2. **Bảng đặc tả thông tin đầu vào – đầu ra cho 02 tình huống đối lập:** Trình bày đầy đủ tại Mục Nhiệm vụ 2 của Phiếu bài làm.
3. **Bản thiết kế câu lệnh 5 thành phần `RCTCO` & kết quả đối sánh với câu lệnh sơ lược:** Trình bày tại Mục Nhiệm vụ 3 của Phiếu bài làm.
4. **Các ràng buộc phủ định sau tinh chỉnh `Edit` & khung câu lệnh mẫu cho đội CSKH:** Hoàn thiện tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S02_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Thống kê chẩn đoán lỗi câu lệnh và lọc điều kiện biên trên Google Sheets (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Sử dụng đúng công thức tính điểm trung bình trước – sau cấu trúc hóa, phân loại đầy đủ 5 nhóm lỗi tại `Common_Prompt_Flaw` và lọc chính xác toàn bộ các đơn hàng vượt mốc 60 ngày.
  - *Khá (1.4 – 1.7): Lập đúng bảng thống kê chính bằng công thức nhưng trình bày phần nhận xét độ chênh lệch điểm còn ngắn.
  - *Trung bình (1.0 – 1.3): Đếm thủ công thay vì dùng hàm thống kê hoặc lọc sót điều kiện thời hạn đơn hàng.
  - *Chưa đạt (< 1.0): Không thực hiện thống kê dữ liệu đầu vào trên Google Sheets.
- **Tiêu chí 2 — Chuyển đổi yêu cầu nghiệp vụ sang đặc tả thông tin đầu vào (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Lựa chọn đúng 2 tình huống đối lập về điều kiện chính sách, trích xuất đầy đủ các trường thông tin cần thiết từ CSV và xác định rõ tiêu chuẩn đầu ra theo đặc thù kênh liên lạc.
  - *Khá (1.8 – 2.1): Bóc tách rõ mục tiêu và dữ liệu chính nhưng thiếu thông số cam kết thời gian phản hồi `Resolution_SLA_Hours`.
  - *Trung bình (1.3 – 1.7): Chọn 2 bản ghi trùng lặp điều kiện nên không kiểm chứng được ranh giới chính sách đổi trả.
  - *Chưa đạt (< 1.3): Không thực hiện bước xác định thông tin đầu vào trước khi viết câu lệnh.
- **Tiêu chí 3 — Thiết kế câu lệnh chuẩn 5 thành phần RCTCO và đối sánh thực nghiệm (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Câu lệnh phân tách rành mạch đủ 5 thành phần `Role`, `Context`, `Task`, `Constraints`, `Output Format`, sử dụng chuẩn cặp thẻ `<data>...</data>` và phân tích thuyết phục sự vượt trội so với câu lệnh sơ lược trên hai phiên chat độc lập.
  - *Khá (2.1 – 2.6): Đủ 5 thành phần `RCTCO` và có kết quả chạy trên Google Gemini nhưng khối `Output Format` quy định bố cục còn khái quát.
  - *Trung bình (1.5 – 2.0): Khuyết 1–2 thành phần trong khung `RCTCO` hoặc chưa thực hiện đối chiếu với câu lệnh sơ lược.
  - *Chưa đạt (< 1.5): Câu lệnh viết tự do thiếu cấu trúc, không áp dụng khung `RCTCO` đã học.
- **Tiêu chí 4 — Tinh chỉnh ràng buộc chống sai lệch chính sách và chuẩn hóa mẫu câu lệnh (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Phát hiện chính xác nguy cơ AI tự suy diễn thông tin không có thật ở ca quá hạn 60 ngày; bổ sung tối thiểu 2 ràng buộc phủ định chặt chẽ và đóng gói được khung câu lệnh rõ ràng cho nhân viên CSKH.
  - *Khá (1.8 – 2.1): Bổ sung được ràng buộc kiểm soát chính sách hợp lý nhưng khung câu lệnh dùng chung chưa giới hạn độ dài theo kênh nhắn tin.
  - *Trung bình (1.3 – 1.7): Chỉ nhận xét cảm tính về kết quả của Google Gemini mà chưa cập nhật lại khối `Constraints`.
  - *Chưa đạt (< 1.3): Phản hồi sau tinh chỉnh vẫn chấp thuận đổi trả sai quy định 60 ngày của doanh nghiệp.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Hoàn thiện trực tiếp vào Phiếu trình bày bài làm trong 30 phút trên lớp; mở quyền **Viewer** cho liên kết Google Sheets trước khi nộp LMS.
- Trích dẫn chính xác mã `Request_ID` từ tệp `urbanmate_customer_requests_raw.csv` trong bài làm để đối chiếu.
- Cuối giờ, giảng viên chọn 1–2 mẫu câu lệnh `RCTCO` chạy thử trực tiếp trên màn hình lớp với một đơn hàng quá hạn 60 ngày.

# Bài thực hành Session 03: Thực hành Prompting cơ bản — Thiết kế Bộ Câu lệnh RCTCO Đa Tác vụ và Đối sánh Thực nghiệm tại AromaBean Café

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 03 — Thực hành Prompting cơ bản (Buổi Thực hành chuyên sâu)
- **Doanh nghiệp tình huống:** Chuỗi cà phê & đồ uống giả định AromaBean Café
- **Chuẩn đầu ra đáp ứng:** `CLO2`, `CLO5`
  - `CLO2`: Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.
  - `CLO5`: Vận dụng AI để giải quyết các bài toán nghiệp vụ cơ bản, đảm bảo nguyên tắc an toàn thông tin và sử dụng AI có trách nhiệm.
- **Thời lượng thực hành tại lớp:** 60 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (`gemini.google.com`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S03_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Phân tích yêu cầu nghiệp vụ đa chiều từ bộ dữ liệu **150 phản hồi khách hàng** kết hợp **75 biên bản đối soát vận hành cửa hàng** của AromaBean Café.
- Thiết kế và thực thi trọn bộ **04 câu lệnh chuẩn `RCTCO`** phục vụ 4 nhóm công việc trọng tâm: **Phân loại**, **Trích xuất có cấu trúc**, **Tổng hợp báo cáo điều hành** và **Soạn thảo phản hồi khách hàng** trên Google Gemini.
- Thực nghiệm đối sánh định lượng giữa **Câu lệnh sơ lược (Raw Prompt)** và **Câu lệnh chuẩn `RCTCO`**, đồng thời tinh chỉnh xử lý các phản hồi đa sắc thái (`Mixed_Sentiment_Flag = 1`).
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`Operations Intern` tại Bộ phận Vận hành & Trải nghiệm Khách hàng của chuỗi cà phê giả định AromaBean Café**.

### Tình huống kinh doanh
Đầu mỗi tuần, Khối Vận hành của **AromaBean Café** phải tổng hợp phản hồi khách hàng từ 5 kênh (`Google Maps Review`, `GrabFood Rating`, `ShopeeFood Comment`, `QR Survey Tai Quan`, `Fanpage Inbox`) tại 5 cụm cửa hàng trọng điểm cùng nhật ký vận hành ca tại quầy (`aromabean_store_ops_reconciliation.csv`). Dữ liệu ghi nhận hai điểm nghẽn nổi bật: thời gian chờ lấy đồ uống kéo dài vào `Ca Trua (11-14h)` và sự cố đồ uống đá xay giao qua ứng dụng bị tan đá, lệch tem nắp ly.

Bên cạnh đó, nhiều bình luận mang sắc thái kép vừa khen hương vị đồ uống vừa phản ánh tốc độ phục vụ chậm (`Mixed_Sentiment_Flag = 1`), hoặc phiếu khảo sát đồ uống mới có cấu trúc câu so sánh đảo chiều dễ gây nhầm lẫn nếu đặt câu lệnh thiếu chặt chẽ. Trong **60 phút** thực hành chuyên sâu, bạn cần phối hợp cả 3 tài nguyên trong `Datasets/` để xây dựng bộ 4 câu lệnh `RCTCO`, đối sánh thực nghiệm với câu lệnh sơ lược và chuẩn hóa quy trình áp dụng đầu tuần cho Cửa hàng trưởng.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/aromabean_multichannel_feedback.csv` (150 bản ghi × 11 cột).
- **Các trường dữ liệu:** `Feedback_ID`, `Branch_Area`, `Source_Channel`, `Aspect_Category`, `Sentiment_Label`, `Star_Rating`, `Shift`, `Order_Value_VND`, `Menu_Item_Mentioned`, `Mixed_Sentiment_Flag`, `Customer_Comment_Summary`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 150 dòng × 11 cột; Tổng `Order_Value_VND` = 11.910.000 VNĐ; Điểm `Star_Rating` trung bình = 3.13/5 sao; Số bình luận đa sắc thái `Mixed_Sentiment_Flag = 1` là 50 ca.
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — Khảo sát đa nguồn):** Nhập `aromabean_multichannel_feedback.csv` vào tab `01_Raw_Feedback` và `aromabean_store_ops_reconciliation.csv` vào tab `02_Store_Ops_Logs`; dùng các hàm `COUNTIF`, `COUNTIFS`, `AVERAGE` thống kê phân bổ theo khía cạnh, ca làm việc, cờ `Mixed_Sentiment_Flag` và nhóm nhật ký `Log_Category`.
**Bước 2 (Google Gemini — Chạy 4 tác vụ `RCTCO` kèm thẻ `<data>` & `Export to Sheets`):** Mở các phiên **`+ New chat`** hoàn toàn độc lập giữa lần chạy câu lệnh sơ lược và lần chạy câu lệnh `RCTCO` (ngăn ngừa hiện tượng kế thừa ngữ cảnh ngoài ý muốn giữa hai phiên). Đặt tập dữ liệu mẫu và quy định mã ưu đãi tối đa `30.000 VNĐ` từ `aromabean_menu_sop_and_promo_briefs.md` vào thẻ `<data>...</data>`, sau đó dùng nút **`Export to Sheets`** xuất bảng trích xuất sang trang tính.
**Bước 3 (Google Docs — Lưu trữ đối chứng & Điều chỉnh giọng văn):** Sử dụng tính năng **`Modify response`** và nút **`Edit`** để tinh chỉnh độ súc tích của thư trả lời theo từng kênh (< 80 từ cho ứng dụng giao đồ ăn; chi tiết, lịch sự cho kênh đánh giá chi nhánh) và xuất minh chứng sang Google Docs.

### Nhiệm vụ 1: Phân tích yêu cầu nghiệp vụ và đối soát dữ liệu đa kênh trên Google Sheets (Vận dụng cơ bản — 10 phút — 2.0 điểm)
1. Trên tệp Google Sheets `AI101_S03_[HoTen]_[MaSV]`, thống kê điểm đánh giá trung bình `Star_Rating`, giá trị đơn trung bình `Order_Value_VND`, cơ cấu cảm xúc `Sentiment_Label`, số ca đa sắc thái `Mixed_Sentiment_Flag = 1` và phân bổ `Log_Category` từ tệp đối soát vận hành cửa hàng.
2. Lập ma trận xác định rõ cho 4 bài toán (Phân loại, Trích xuất, Tổng hợp, Soạn thảo): đối tượng sử dụng đầu ra, các cột dữ liệu đầu vào cần cung cấp và tiêu chuẩn nghiệm thu kết quả.

### Nhiệm vụ 2: Thiết kế và thực thi bộ 04 câu lệnh chuẩn RCTCO cho 4 bài toán vận hành (Vận dụng chuyên sâu — 10 phút — 2.5 điểm)
1. Lọc tập mẫu đại diện 20 phản hồi (bao phủ đủ 5 kênh, 4 ca và có cả dòng `Mixed_Sentiment_Flag = 1`) kết hợp quy định xử lý phàn nàn trong `Datasets/aromabean_menu_sop_and_promo_briefs.md` để thực thi đủ **04 câu lệnh chuẩn `RCTCO`** trên Google Gemini:
2. - **Câu lệnh 1 (Phân loại — Classification):** Gán nhãn đồng thời khía cạnh vận hành, sắc thái cảm xúc và mức độ ưu tiên xử lý cho từng mã `Feedback_ID`.
3. - **Câu lệnh 2 (Trích xuất — Extraction):** Trích xuất bảng cấu trúc từ `Customer_Comment_Summary` và các dòng `Giai_Trinh_Huy_Bill_POS` trong `aromabean_store_ops_reconciliation.csv` (kiểm tra các ca khuyết mã hóa đơn xuất lại), xuất thẳng sang tab `03_Extracted_Table` bằng nút `Export to Sheets`.
4. - **Câu lệnh 3 (Tổng hợp — Summarization):** Tổng hợp bản tin điều hành tuần (tối đa 250 từ) gửi Quản lý Vùng nêu bật 2 điểm nghẽn trọng tâm và số liệu dẫn chứng.
5. - **Câu lệnh 4 (Soạn thảo — Drafting):** Soạn 02 mẫu phản hồi khách hàng tuân thủ đúng quy chuẩn của `aromabean_menu_sop_and_promo_briefs.md` (hướng dẫn đặt trước `Pre-order` cho khách chờ món giờ trưa và quy định mã ưu đãi tối đa `30.000 VNĐ` cho sự cố giao hàng qua ứng dụng).

### Nhiệm vụ 3: Thực nghiệm đối sánh định lượng giữa Câu lệnh sơ lược và Câu lệnh chuẩn RCTCO (Phân tích — 20 phút — 3.0 điểm)
1. Mở phiên **`+ New chat`** mới hoàn toàn độc lập, chạy lại 4 tác vụ trên bằng **Câu lệnh sơ lược (Raw Prompt)** ngắn gọn tự phát (bao gồm cả phép thử phân tích 6 phiếu khảo sát thử mù `Trà Ô Long Mãng Cầu` có câu so sánh đảo chiều trong `aromabean_menu_sop_and_promo_briefs.md`).
2. Lập bảng chấm điểm đối sánh từng cặp `Raw Prompt` và `RCTCO Prompt` trên tab `04_Prompt_Comparison` theo 4 tiêu chí (Độ chính xác dữ kiện & không tự suy diễn thông tin ngoài nguồn; Tuân thủ định dạng bảng/độ dài; Phù hợp quy chế chuỗi đồ uống; Khả năng sử dụng ngay không cần biên tập thủ công).

### Nhiệm vụ 4: Tinh chỉnh quy tắc xử lý bình luận đa sắc thái và thiết kế quy trình đầu tuần tại cửa hàng (Sáng tạo — 20 phút — 2.5 điểm)
1. Phân tích hạn chế khi AI gán nhãn đơn lẻ cho các bình luận vừa khen chất lượng đồ uống vừa chê thời gian chờ lâu (`Mixed_Sentiment_Flag = 1`), từ đó dùng nút `Edit` nâng cấp khối `[Constraints]` và `[Output Format]` để tách bạch đánh giá theo từng khía cạnh.
2. Thiết kế quy trình 15 phút đầu ca sáng thứ Hai giúp Cửa hàng trưởng tại 5 khu vực ứng dụng bộ 4 câu lệnh `RCTCO` để điều phối nhân sự pha chế ca trưa và kiểm soát khâu đóng gói giao hàng trong phạm vi nguồn lực hiện có.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Tệp Google Sheets (`AI101_S03_[HoTen]_[MaSV]`):** Đủ 4 tab (`01_Raw_Feedback`, `02_Store_Ops_Logs`, `03_Extracted_Table`, `04_Prompt_Comparison`) với công thức đối soát chuẩn và bảng trích xuất từ Google Gemini.
2. **Tệp Google Docs (`AI101_S03_Prompt_Suite_[HoTen]_[MaSV]`):** Lưu toàn văn 04 câu lệnh sơ lược, 04 câu lệnh chuẩn `RCTCO` và phản hồi thực tế trên Google Gemini.
3. **Bảng chấm điểm đối sánh thực nghiệm `Raw` vs `RCTCO`:** Tổng hợp đầy đủ số liệu và phân tích lỗi điển hình tại Mục Nhiệm vụ 3 của Phiếu bài làm.
4. **Bản tinh chỉnh xử lý phản hồi đa sắc thái & quy trình 15 phút cho Cửa hàng trưởng:** Hoàn thiện tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S03_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Phân tích yêu cầu nghiệp vụ và đối soát dữ liệu đa nguồn trên Google Sheets (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Khai thác chính xác công thức thống kê trên cả hai tệp CSV của buổi học; xác định rõ mục tiêu, trường dữ liệu đầu vào và tiêu chuẩn đầu ra cho đủ 4 bài toán nghiệp vụ.
  - *Khá (1.4 – 1.7): Tính đúng các chỉ số thống kê chính nhưng phần mô tả tiêu chuẩn đầu ra của 1–2 tác vụ còn khái quát.
  - *Trung bình (1.0 – 1.3): Mới khảo sát tệp CSV chính, chưa kết nối dữ liệu đối soát vận hành cửa hàng vào phân tích bối cảnh.
  - *Chưa đạt (< 1.0): Không lập bảng thống kê dữ liệu nền hoặc nhập sai cấu trúc tệp dữ liệu.
- **Tiêu chí 2 — Thiết kế và thực thi bộ 04 câu lệnh chuẩn RCTCO đa tác vụ (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Hoàn thành đủ 4 tác vụ (Phân loại, Trích xuất, Tổng hợp, Soạn thảo) với cấu trúc 5 khối `RCTCO` chặt chẽ; bảng trích xuất xuất sang Google Sheets chuẩn cột, thư phản hồi tuân thủ đúng quy định mã ưu đãi trong tài liệu nguồn.
  - *Khá (1.8 – 2.1): Thực thi tốt cả 4 câu lệnh `RCTCO` nhưng bảng trích xuất cần căn chỉnh nhỏ hoặc thư phản hồi hơi dài so với kênh ứng dụng giao hàng.
  - *Trung bình (1.3 – 1.7): Chỉ hoàn thành 2–3 tác vụ hoặc thiếu cặp thẻ `<data>...</data>` và ràng buộc định dạng.
  - *Chưa đạt (< 1.3): Câu lệnh thiếu cấu trúc `RCTCO` hoặc không có minh chứng kết quả chạy trên Google Gemini.
- **Tiêu chí 3 — Thực nghiệm đối sánh định lượng giữa Câu lệnh sơ lược và Câu lệnh chuẩn RCTCO (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Tách phiên hội thoại độc lập nghiêm túc, chấm điểm đầy đủ 4 cặp câu lệnh theo 4 tiêu chí trên bảng đối sánh và chỉ ra sắc bén lỗi sai lệch ngữ nghĩa hoặc tự suy diễn thông tin ngoài nguồn của câu lệnh sơ lược.
  - *Khá (2.1 – 2.6): Lập đủ bảng đối sánh 4 cặp câu lệnh nhưng phần phân tích dẫn chứng cụ thể từ phản hồi của AI còn ngắn.
  - *Trung bình (1.5 – 2.0): Chỉ đối sánh 1–2 tác vụ hoặc chạy chung trong cùng một phiên chat làm nhiễu kết quả so sánh.
  - *Chưa đạt (< 1.5): Không thực hiện bước đối sánh giữa câu lệnh sơ lược và câu lệnh có cấu trúc.
- **Tiêu chí 4 — Tinh chỉnh ca đa sắc thái và thiết kế quy trình áp dụng tại cửa hàng (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Thiết kế quy tắc tách nhãn sắc sảo cho các phản hồi vừa khen vừa góp ý và câu so sánh đảo chiều; quy trình 15 phút đầu tuần cho Cửa hàng trưởng cụ thể, khả thi ngay trong định mức chi phí hiện tại.
  - *Khá (1.8 – 2.1): Nâng cấp được câu lệnh xử lý đa sắc thái hợp lý nhưng quy trình phối hợp tại cửa hàng chưa nêu rõ phân công từng vị trí.
  - *Trung bình (1.3 – 1.7): Nhận diện được hạn chế ở lần chạy đầu nhưng chưa cập nhật thành điều khoản ràng buộc cụ thể trong câu lệnh.
  - *Chưa đạt (< 1.3): Thiếu phần tinh chỉnh câu lệnh và đề xuất quy trình vận hành thực tế.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Thực hiện trọn vẹn trong 60 phút thực hành trên lớp; kiểm tra quyền chia sẻ **Viewer** cho cả tệp Google Sheets và Google Docs trước khi nộp bài.
- Luôn mở phiên `+ New chat` mới giữa lần thử nghiệm câu lệnh sơ lược và câu lệnh `RCTCO` để đảm bảo tính khách quan.
- Cuối buổi, đại diện 2 nhóm trình bày nhanh bảng đối sánh `04_Prompt_Comparison` và cách xử lý bình luận đa sắc thái.

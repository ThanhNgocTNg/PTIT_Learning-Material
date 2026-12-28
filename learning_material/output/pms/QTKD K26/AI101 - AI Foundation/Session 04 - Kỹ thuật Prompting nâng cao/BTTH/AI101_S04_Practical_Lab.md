# Bài thực hành Session 04: Kỹ thuật Prompting nâng cao — Vận dụng Few-shot, Prompt Chaining và Kiểm chứng Thông tin Bảo hành tại ElectroMart

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 04 — Kỹ thuật Prompting nâng cao (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Công ty Cổ phần Đầu tư ElectroMart (ElectroMart – ElectroMobile & ElectroHome)
- **Chuẩn đầu ra đáp ứng:** `CLO2`, `CLO3`
  - `CLO2`: Vận dụng các nguyên tắc và kỹ thuật Prompting để thiết kế câu lệnh phù hợp với yêu cầu nghiệp vụ.
  - `CLO3`: Đánh giá, kiểm chứng và tối ưu kết quả phản hồi của AI theo các tiêu chí về chất lượng và mức độ phù hợp.
- **Thời lượng thực hành tại lớp:** 30 phút
- **Hình thức thực hiện:** Cá nhân hoặc Nhóm đôi (2 sinh viên)
- **Công cụ thực hành:** Google Gemini (`gemini.google.com`), Google Sheets và Phiếu trình bày bài làm (`AI101_S04_Phieu_Trinh_Bay_Bai_Lam.md`) kết hợp Sổ tay công cụ `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`

---

## 1. Mục tiêu thực hành
Sau khi hoàn thành bài thực hành này, sinh viên có khả năng:
- Đánh giá định lượng sự khác biệt về độ chính xác phân loại (`Is_Correct_Classification` & `Rubric_Quality_Score_10`) và tần suất suy diễn sai (`Hallucination_Detected`) giữa 4 kỹ thuật: **Zero-shot**, **Few-shot**, **Role-based + Few-shot** và **Prompt Chaining**.
- Thiết kế câu lệnh kết hợp **Role-based + Few-shot Prompting** (3 cặp ví dụ chuẩn) và phân rã bài toán hậu mãi thành chuỗi câu lệnh nối tiếp (**Prompt Chaining** 3 bước) trên **Google Gemini**.
- Xây dựng bộ tiêu chí kiểm chứng kết quả đầu ra giúp nhân viên tổng đài ngăn chặn rủi ro tư vấn sai điều khoản bảo hành trong khung thời gian 30 phút.
- Thực thi chuẩn xác các bước thao tác kỹ thuật trên bộ công cụ được quy định, xử lý trọn vẹn các tình huống dữ liệu biên đa biến sát thực tế doanh nghiệp.

---

## 2. Bối cảnh doanh nghiệp & Hệ sinh thái Bộ dữ liệu thực hành

### Vai trò của bạn
Bạn đảm nhận vị trí **`QA Intern` & `Junior Business Analyst` tại Trung tâm Hỗ trợ Hậu mãi & Bảo hành của hệ thống điện máy giả định ElectroMart (Chuỗi ElectroMobile & ElectroHome)**.

### Tình huống kinh doanh
Tổng đài Hậu mãi của **ElectroMart** (`The Gioi Di Dong` & `Dien May Xanh`) tiếp nhận yêu cầu bảo hành trên 5 nhóm ngành hàng (`Dien thoai iPhone/Samsung`, `Laptop Van phong`, `May lanh Dien May Xanh`, `Noi chien & Gia dung`, `Phu kien Tai nghe/Sac`). Nghiệp vụ thẩm định đòi hỏi đối chiếu chính xác giữa số ngày thực tế kể từ lúc mua (`Purchase_Days_Elapsed`), trạng thái gói bảo hiểm rơi vỡ (`Has_Drop_Insurance`) và mô tả triệu chứng của khách hàng (`Customer_Symptom_Note`).

Kết quả kiểm tra trên **140 hồ sơ bảo hành mẫu** cho thấy kỹ thuật `Zero-shot` thường xuyên kết luận nhầm theo lời khai chủ quan của khách (ví dụ khách chọn mục `Loi man hinh trong 30 ngay` nhưng số ngày mua thực tế trên hóa đơn đã là `45` hoặc `120` ngày), dẫn tới phát sinh các ca suy diễn sai (`Hallucination_Detected = 1`). Trong **30 phút** thực hành tại lớp, bạn cần đối sánh nhanh 4 kỹ thuật trên Google Sheets và trực tiếp thiết kế câu lệnh `Role-based + Few-shot` cùng chuỗi `Prompt Chaining` 3 bước trên Google Gemini.

### Bộ dữ liệu và Tài liệu nguồn đầu vào (`Datasets/`)
- **Tệp dữ liệu chính của buổi học:** `Datasets/electromart_warranty_reviews_cases.csv` (140 bản ghi × 12 cột).
- **Các trường dữ liệu:** `Case_ID`, `Store_Brand`, `Product_Group`, `Warranty_Scenario`, `Purchase_Days_Elapsed`, `Prompt_Technique`, `Is_Correct_Classification`, `Rubric_Quality_Score_10`, `Hallucination_Detected`, `Verification_Status`, `Has_Drop_Insurance`, `Customer_Symptom_Note`.
- **Tài liệu mô tả cột:** `Datasets/DATA_DICTIONARY.md`.
- **Chỉ số đối soát chuẩn:** 140 dòng × 12 cột; Số hồ sơ phân loại Đúng toàn tập `Is_Correct_Classification = 1` là 117/140 ca (Độ chính xác toàn tập `Dataset Accuracy` = 83.57%); Điểm `Rubric_Quality_Score_10` trung bình = 8.57/10; Tổng số ca `Hallucination_Detected = 1` là 11 ca (toàn bộ nằm ở nhóm `Zero-shot`).
- **Tài liệu hướng dẫn thao tác công cụ:** `00_Tai_Lieu_Chung/AI101_Gemini_va_Gems_SOP_Toolkit.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

---

## 3. Hướng dẫn công cụ chi tiết & Chuỗi nhiệm vụ thực hành

### Quy trình thao tác chi tiết từng bước trên Bộ công cụ thực hành
**Bước 1 (Google Sheets — So sánh 4 kỹ thuật & Lọc ca lỗi):** Tải `electromart_warranty_reviews_cases.csv` lên Google Sheets, dùng các hàm `AVERAGEIF`, `SUMIF`, `COUNTIF` so sánh 4 kỹ thuật tại cột `Prompt_Technique` và bật `Filter` lọc các dòng có `Hallucination_Detected = 1`.
**Bước 2 (Google Gemini — Đóng khuôn `<examples>` cho Few-shot):** Mở **`+ New chat`**, thiết lập vai trò chuyên viên hậu mãi ElectroMart và đặt 03 cặp ví dụ mẫu đồng nhất cấu trúc `Dữ kiện đầu vào -> Đối chiếu số ngày & bảo hiểm -> Kết luận xử lý` trong thẻ `<examples>...</examples>` trước khi nạp hồ sơ cần phân loại.
**Bước 3 (Google Gemini — Chạy chuỗi 3 bước `Prompt Chaining`):** Mở phiên **`+ New chat`** mới, chia bài toán phức tạp thành 3 lượt tương tác nối tiếp, trong đó chỉ sao chép phần kết quả đã xác thực ở Bước 1 làm dữ liệu đầu vào cho Bước 2 và từ Bước 2 sang Bước 3.

### Nhiệm vụ 1: Đối sánh hiệu suất 4 kỹ thuật Prompting và nhận diện nguyên nhân lỗi trên Google Sheets (Vận dụng cơ bản — 5 phút — 2.0 điểm)
1. Trên bản sao làm việc của Google Sheets, lập bảng so sánh 4 nhóm kỹ thuật trong cột `Prompt_Technique` (`Zero-shot`, `Few-shot (3 vi du)`, `Role-based + Few-shot`, `Prompt Chaining (3 bước)`) theo Độ chính xác trung bình (`Is_Correct_Classification` & `Rubric_Quality_Score_10`), Tổng số ca `Hallucination_Detected` và Số ca `Cần chỉnh sửa Prompt`.
2. Lọc riêng các hồ sơ có `Hallucination_Detected = 1`, đối chiếu giữa cột `Warranty_Scenario`, `Purchase_Days_Elapsed` và `Customer_Symptom_Note` để chỉ ra nguyên nhân dữ liệu khiến câu lệnh đơn giản phán đoán sai.

### Nhiệm vụ 2: Thiết kế câu lệnh Role-based kết hợp Few-shot 03 ví dụ chuẩn trên Google Gemini (Vận dụng chuyên sâu — 8 phút — 2.5 điểm)
1. Soạn thảo câu lệnh kết hợp định danh vai trò (**Role-based**) với **03 ví dụ mẫu (`Few-shot`)** bao quát đủ 3 biên độ nghiệp vụ: Ví dụ 1 (`<= 30 ngày`, lỗi kỹ thuật nhà sản xuất), Ví dụ 2 (`31 – 365 ngày`, quá hạn đổi mới 30 ngày chuyển gửi hãng bảo hành), và Ví dụ 3 (`> 365 ngày` hoặc rơi vỡ ngoại lực phân biệt theo cột `Has_Drop_Insurance`).
2. Thực thi câu lệnh trên **Google Gemini** để phân loại lại 03 hồ sơ khó từ tệp CSV (bao gồm hồ sơ `ELM_CS_001` có `Purchase_Days_Elapsed = 45` ngày) và ghi nhận độ chính xác vào Phiếu bài làm.

### Nhiệm vụ 3: Phân rã bài toán và thực thi chuỗi câu lệnh 3 bước Prompt Chaining (Phân tích — 10 phút — 3.0 điểm)
1. Chọn 01 hồ sơ phức tạp (ví dụ khách hàng vừa phản ánh sự cố thiết bị vừa hỏi thủ tục `Doi sang dong may cao hon` hoặc có yếu tố `Has_Drop_Insurance`), phân rã thành **chuỗi 3 câu lệnh nối tiếp (`Prompt Chaining`)** trên Google Gemini:
2. - **Bước 1 (Trích xuất & Xác thực mốc thời gian):** Tách bạch số ngày thực tế `Purchase_Days_Elapsed`, nguyên nhân lỗi và trạng thái `Has_Drop_Insurance` so với lời khai ban đầu.
3. - **Bước 2 (Đối chiếu quy chế hậu mãi):** Nhận đầu ra sạch của Bước 1 làm đầu vào để kết luận đúng luồng xử lý và các điều kiện kỹ thuật viên cần kiểm tra tại quầy.
4. - **Bước 3 (Soạn phản hồi tư vấn khách hàng):** Nhận kết luận của Bước 2 để soạn tin nhắn giải thích rõ ràng, lịch sự, không tự suy diễn mức phí khấu hao phần trăm ngoài quy định.

### Nhiệm vụ 4: Xây dựng Bảng kiểm 04 tiêu chí kiểm chứng chống suy diễn sai cho tổng đài viên (Sáng tạo — 7 phút — 2.5 điểm)
1. Thiết kế trực tiếp vào Phiếu trình bày bài làm **Bảng kiểm 04 tiêu chí kiểm chứng kết quả đầu ra (Output Verification Checklist)** để nhân viên tổng đài ElectroMart rà soát nhanh trong 30 giây trước khi gửi phản hồi cho khách hàng mà không cần tăng thêm cấp phê duyệt trung gian.

---

## 4. Yêu cầu sản phẩm bàn giao
1. **Bảng đối sánh 4 kỹ thuật Prompting trên Google Sheets:** Tính toán chính xác độ chính xác trung bình và số ca suy diễn sai theo từng kỹ thuật (chia sẻ quyền xem `Viewer`).
2. **Câu lệnh Role-based + Few-shot (3 ví dụ mẫu) & kết quả kiểm nghiệm:** Trình bày tại Mục Nhiệm vụ 2 của Phiếu bài làm.
3. **Sơ đồ & kết quả thực thi chuỗi 3 bước Prompt Chaining trên Google Gemini:** Trình bày rõ luồng truyền dữ liệu trung gian tại Mục Nhiệm vụ 3 của Phiếu bài làm.
4. **Bảng kiểm 04 tiêu chí kiểm chứng đầu ra hậu mãi:** Hoàn thiện tại Mục Nhiệm vụ 4 của tệp `BTTH/AI101_S04_Phieu_Trinh_Bay_Bai_Lam.md`.

---

## 5. Tiêu chí đánh giá sản phẩm (Rubric)
Tổng điểm đánh giá: **10.0 điểm** (chấm theo 4 tiêu chí thành phần tương ứng với 4 nhiệm vụ thực hành):

- **Tiêu chí 1 — Đối sánh định lượng 4 kỹ thuật Prompting trên Google Sheets (2.0 điểm):**
  - *Xuất sắc (1.8 – 2.0): Áp dụng đúng các hàm điều kiện tính độ chính xác trung bình và phân bổ số ca suy diễn sai cho cả 4 kỹ thuật; chỉ ra chính xác mâu thuẫn giữa nhãn kịch bản khách chọn và số ngày mua thực tế.
  - *Khá (1.4 – 1.7): Tính đúng bảng tổng hợp theo 4 kỹ thuật nhưng phần giải thích quy luật gây lỗi ở nhóm `Zero-shot` còn ngắn.
  - *Trung bình (1.0 – 1.3): Thiếu 1 chỉ tiêu tổng hợp hoặc lọc sót các bản ghi cần chỉnh sửa câu lệnh.
  - *Chưa đạt (< 1.0): Không lập được bảng đối sánh công thức trên Google Sheets.
- **Tiêu chí 2 — Thiết kế câu lệnh Role-based kết hợp Few-shot 3 ví dụ chuẩn (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Thiết lập rõ vai trò chuyên môn và 3 cặp ví dụ mẫu có cấu trúc suy luận đồng nhất bao phủ đủ 3 biên độ thời gian/ngoại lực; phân loại chính xác các hồ sơ có dữ kiện mâu thuẫn trên Google Gemini.
  - *Khá (1.8 – 2.1): Đủ vai trò và 3 ví dụ mẫu chạy tốt trên Google Gemini nhưng định dạng đầu ra giữa 3 ví dụ chưa hoàn toàn đồng bộ.
  - *Trung bình (1.3 – 1.7): Chỉ đưa 1 ví dụ đơn lẻ hoặc cả 3 ví dụ cùng nằm trong một khoảng thời gian mua hàng.
  - *Chưa đạt (< 1.3): Vẫn đặt câu lệnh không kèm ví dụ mẫu, không vận dụng kỹ thuật `Few-shot`.
- **Tiêu chí 3 — Phân rã bài toán và thực thi chuỗi câu lệnh 3 bước Prompt Chaining (3.0 điểm):**
  - *Xuất sắc (2.7 – 3.0): Phân tách mạch lạc 3 bước nối tiếp theo tư duy `Task Decomposition`, thể hiện minh bạch việc dùng kết quả kiểm chứng của bước trước làm đầu vào cho bước sau và loại bỏ hoàn toàn suy diễn sai.
  - *Khá (2.1 – 2.6): Thực hiện đủ 3 bước nối tiếp hợp lý trên Google Gemini nhưng ranh giới nhiệm vụ giữa Bước 1 và Bước 2 còn hơi chồng lấn.
  - *Trung bình (1.5 – 2.0): Gộp toàn bộ yêu cầu vào một câu lệnh đơn lẻ thay vì thực thi theo chuỗi nhiều bước.
  - *Chưa đạt (< 1.5): Không thực hiện kỹ thuật `Prompt Chaining` trên Google Gemini.
- **Tiêu chí 4 — Thiết kế Bảng kiểm 04 tiêu chí kiểm chứng kết quả hậu mãi (2.5 điểm):**
  - *Xuất sắc (2.2 – 2.5): Đủ 4 tiêu chí kiểm chứng cụ thể, có tính định lượng và kiểm tra được ngay trong 30 giây (số ngày hóa đơn, điều kiện ngoại lực/bảo hiểm rơi vỡ, không tự suy diễn mức phí, hướng dẫn rõ bước tiếp theo).
  - *Khá (1.8 – 2.1): Đủ 4 tiêu chí phù hợp nghiệp vụ ElectroMart nhưng 1 tiêu chí diễn đạt còn thiên về định tính chung.
  - *Trung bình (1.3 – 1.7): Chỉ liệt kê 1–2 lưu ý rời rạc, chưa thành quy trình kiểm chứng có hệ thống.
  - *Chưa đạt (< 1.3): Thiếu bảng kiểm đánh giá và kiểm chứng thông tin đầu ra.

---

## 6. Hướng dẫn nghiệm thu và quy chuẩn nộp bài
- Hoàn thiện trực tiếp vào Phiếu trình bày bài làm trong 30 phút thực hành trên lớp và mở quyền **Viewer** cho liên kết Google Sheets.
- Khi trình bày Nhiệm vụ 3, ghi rõ kết quả đầu ra rút gọn của từng bước truyền sang bước kế tiếp để thể hiện đúng bản chất `Prompt Chaining`.
- Cuối buổi, giảng viên kiểm tra nhanh cách xử lý hồ sơ `Purchase_Days_Elapsed = 45` trên câu lệnh `Few-shot` của 2 nhóm ngẫu nhiên.

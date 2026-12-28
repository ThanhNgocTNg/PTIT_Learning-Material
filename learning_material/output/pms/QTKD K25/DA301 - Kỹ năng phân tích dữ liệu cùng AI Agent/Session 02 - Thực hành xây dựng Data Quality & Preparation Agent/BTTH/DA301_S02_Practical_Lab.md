# DA301_S02: Bài tập thực hành trên lớp - Xây dựng Data Quality & Preparation Agent Làm sạch Dữ liệu Bán lẻ Đa kênh tại FPT Shop

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 02 - Thực hành xây dựng Data Quality & Preparation Agent
- **Thời lượng:** 180 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Hệ thống Bán lẻ Công nghệ FPT Shop (FPT Retail)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Hệ thống Bán lẻ FPT Shop thuộc Công ty Cổ phần Bán lẻ Kỹ thuật số FPT (FPT Retail) vận hành hơn 800 cửa hàng trên toàn quốc cùng nền tảng bán hàng đa kênh (Website Fptshop.com.vn và gian hàng thương mại điện tử). Hàng ngày, phòng dữ liệu tiếp nhận tệp dữ liệu bán hàng tổng hợp từ nhiều nguồn phát sinh. Tuy nhiên, chất lượng dữ liệu nguồn đang gặp khủng hoảng nghiêm trọng: hơn 8% giao dịch bị khuyết thiếu mã khách hàng hoặc phương thức thanh toán, hàng chục đơn hàng bị ghi nhận trùng lặp do lỗi đồng bộ hệ thống, định dạng ngày tháng bị xáo trộn giữa chuẩn Việt Nam (`DD/MM/YYYY`) và chuẩn quốc tế (`YYYY-MM-DD`), tên danh mục sản phẩm bị nhân viên nhập tự do (ví dụ: 'DT', 'Dien thoai', 'SmartPhone', 'Điện Thoại'), và một số bản ghi xuất hiện giá bán âm hoặc số lượng mua lên đến hàng nghìn sản phẩm. Nếu đưa thẳng dữ liệu bẩn này vào hệ thống báo cáo BI, ban lãnh đạo FPT Shop sẽ nhận các số liệu doanh thu ảo và đưa ra quyết định sai lầm. Trong buổi thực hành này, sinh viên đóng vai trò Chuyên viên Quản trị Chất lượng Dữ liệu (Data Quality Analyst), chịu trách nhiệm cấu hình và vận hành AI Agent thực thi quy trình kiểm định 5 trục chất lượng, làm sạch, chuẩn hóa và cách ly dữ liệu dị biệt.

---

## 3. Mục tiêu thực hành & Quy định Nộp bài
### 3.1. Năng lực Nghiệp vụ Phân tích Dữ liệu (DA Core Competencies):
- Nắm vững và thực thi thuần thục các quy trình kỹ thuật dữ liệu: Data Profiling, Cleaning, EDA, PVM Decomposition, Pipeline Engineering, Forecasting và Executive Reporting.
- Rèn luyện tư duy phản biện số học: Luôn kiểm chứng đối soát kết quả, phân biệt rõ tương quan thống kê và quan hệ nhân quả, không đưa ra kết luận thiếu căn cứ định lượng.
- Kỹ năng đúc kết Insight và đề xuất giải pháp kinh doanh có tính hành động cao (Actionable Insights) giải quyết trực tiếp nỗi đau của doanh nghiệp.

### 3.2. Năng lực Điều phối Hệ thống AI Agent trên Google Antigravity:
- Thiết lập cấu hình Agent Blueprint, định nghĩa chính xác Goals, Inputs, Constraints và Tools.
- Làm chủ chu trình lập kế hoạch, suy luận và thực thi từng bước kết hợp kích hoạt công cụ tính toán số học độc lập trong môi trường cô lập (Sandbox).
- Vận hành hiệu quả vai trò Chuyên viên kiểm soát chất lượng thẩm định kết quả (Human-in-the-loop Validator) đảm bảo an toàn và tính tin cậy của hệ thống.

### 3.3. Quy Định Bắt Buộc: Nộp Đủ 02 Sản Phẩm Lên LMS:
Sinh viên bắt buộc phải nộp **đầy đủ 02 sản phẩm** sau vào ô nộp bài thực hành trên hệ thống LMS:
1. **Sản phẩm 1: Phiếu trình bày bài làm thực hành (DA Task Breakdown Worksheet):** Hoàn thành chi tiết theo Mẫu biểu quy định tại Mục 7 bên dưới (bao gồm bảng kế hoạch break task, các bước thực thi 4 nhiệm vụ, bằng chứng số học, lệnh điều phối Prompt, nhận định kinh doanh và giải pháp hành động).
2. **Sản phẩm 2: Toàn bộ kết quả phân tích trả từ AI Agent:** Tệp dữ liệu đầu ra đã được làm sạch / xử lý (tệp `.csv`), ảnh chụp màn hình nhật ký tiến trình thực thi (Execution Trace) hoặc báo cáo Markdown / tệp kịch bản tính toán trong môi trường cô lập (Sandbox) do Agent sinh ra trên Google Antigravity.

---

## 4. Dữ liệu đầu vào (Input Datasets)
Bộ dữ liệu thực hành đã được đóng gói chuẩn hóa trong thư mục `datasets/` của buổi học:
- **Tệp `datasets/fpt_shop_raw_sales.csv`:** Dữ liệu bán hàng thô đa kênh gồm 60 bản ghi chứa đầy đủ các bẫy lỗi: thiếu dữ liệu, trùng lặp, sai định dạng ngày, tên sản phẩm phân mảnh và dị biệt âm/bán sỉ.
- **Tệp `datasets/fpt_shop_store_master.csv`:** Danh mục chuẩn 15 cửa hàng FPT Shop mẫu gồm mã cửa hàng, tên cửa hàng, vùng miền và quản lý chi nhánh.
- **Tệp `datasets/DATA_DICTIONARY.md`:** Từ điển dữ liệu quy định cấu trúc trường, kiểu dữ liệu, miền giá trị chuẩn và danh mục mã lỗi phục vụ cách ly kiểm tra.

---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Data Profiling & Kiểm định Toàn diện 5 Trục Chất lượng Dữ liệu
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát toàn bộ 60 dòng dữ liệu trong `fpt_shop_raw_sales.csv`. Sinh viên thực hiện kiểm định chất lượng dữ liệu theo 5 trục chuẩn mực: (1) Tính hoàn chỉnh (Completeness): Đo lường tỷ lệ khuyết thiếu (Missing Rate) trên từng cột, đặc biệt là `Customer_ID`, `Payment_Method`, `Store_ID`. (2) Tính duy nhất (Uniqueness): Quét và phát hiện các bản ghi có trùng lặp hoàn toàn hoặc trùng lặp mã đơn hàng `Order_ID`. (3) Tính hợp lệ (Validity): Nhận diện các giá trị không đúng kiểu dữ liệu, ví dụ chữ cái trong cột số lượng, hoặc số lượng mua $\le 0$. (4) Tính nhất quán (Consistency): Phát hiện các biến thể gõ tay của danh mục `Product_Category` ('DT', 'Dien thoai', 'SmartPhone'...). (5) Tính kịp thời & chuẩn hóa thời gian: Phát hiện các bản ghi có định dạng ngày sai lệch.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Data Profiling Skill trên Google Antigravity. Ra lệnh cho Agent chạy mã Python phân tích thống kê cấu trúc dữ liệu thô: Đếm số lượng bản ghi rỗng từng cột, liệt kê các giá trị duy nhất (unique values) của cột phân loại, và đếm số lượng dòng trùng lặp mã đơn. Yêu cầu Agent xuất bản Bảng Điểm Sức khỏe Dữ liệu (Data Health Scorecard) với tỷ lệ phần trăm cụ thể cho từng trục.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng Đánh giá Sức khỏe Dữ liệu FPT Shop (Data Health Scorecard) kèm danh sách chi tiết các lỗi phát hiện.**

---

### Nhiệm vụ 2: Chuẩn hóa Định dạng Ngày tháng & Đồng nhất Từ điển Danh mục Sản phẩm
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thực hiện các thao tác tiền xử lý và làm sạch dữ liệu nghiệp vụ: - Chuẩn hóa toàn bộ cột `Order_Date` về một chuẩn duy nhất ISO 8601 (`YYYY-MM-DD`). - Xử lý triệt để khoảng trắng thừa (Leading/Trailing whitespaces) ở các trường văn bản. - Áp dụng bảng ánh xạ chuẩn hóa danh mục sản phẩm (Category Normalization Mapping):   + 'DT', 'Dien thoai', 'SmartPhone', 'dien thoai' $
ightarrow$ `'Smartphone'`   + 'LT', 'May tinh xach tay', 'Laptop Dell', 'laptop' $
ightarrow$ `'Laptop'`   + 'PK', 'Phu kien', 'Tai nghe', 'Sac cap' $
ightarrow$ `'Phụ kiện'`   + 'TB', 'May tinh bang', 'iPad' $
ightarrow$ `'Tablet'` - Xử lý các giá trị số tiền: Chuyển đổi chuỗi ký tự chứa dấu phẩy/chấm tiền tệ về dạng số nguyên (Integer).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent viết và thực thi hàm chuẩn hóa trong Sandbox Python. Bắt buộc Agent phải in ra bảng đối chiếu Trước - Sau (Before - After Transformation) cho 10 dòng dữ liệu mẫu để sinh viên kiểm tra mắt thường.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng mã chuẩn hóa dữ liệu (Transformation Script) và bảng đối chiếu kết quả trước/sau khi chuẩn hóa.**

---

### Nhiệm vụ 3: Nhận diện Dị biệt Thống kê & Thiết lập Bảng Cách ly (Quarantine Log)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết lập quy tắc nghiệp vụ và công thức thống kê để nhận diện các bản ghi bất thường: - Quy tắc nghiệp vụ 1: Đơn hàng có `Quantity` $\le 0$ hoặc `Unit_Price` $\le 0$ (nghi vấn đơn hủy hoặc lỗi nhập âm). - Quy tắc nghiệp vụ 2: Đơn hàng bán lẻ cá nhân có tổng giá trị giao dịch $> 150.000.000$ VNĐ hoặc số lượng mua $> 50$ sản phẩm (nghi vấn đơn bán buôn B2B hoặc gõ nhầm thừa số 0). - Áp dụng nguyên tắc Zero-Deletion: Tuyệt đối KHÔNG xóa các bản ghi lỗi khỏi hệ thống. - Thay vào đó, trích xuất toàn bộ các dòng nghi vấn sang bảng riêng `fpt_shop_quarantine_records.csv` và gắn nhãn mã lỗi chuẩn:   `ERR_NEGATIVE_VALUE`, `ERR_B2B_OUTLIER`, `ERR_DUPLICATE_ORDER`, `ERR_MISSING_MANDATORY`.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent áp dụng bộ lọc logic để tách tệp dữ liệu thành 2 nhánh: Nhánh dữ liệu đạt chuẩn và Nhánh dữ liệu nghi vấn cần cách ly. Lưu nhánh nghi vấn thành tệp CSV `datasets/fpt_shop_quarantine_records.csv` có bổ sung cột `Error_Code` và `Quarantine_Reason`.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp dữ liệu cách ly `fpt_shop_quarantine_records.csv` và Bảng phân loại nguyên nhân dị biệt.**

---

### Nhiệm vụ 4: Xuất bản Bộ Dữ liệu Sạch & Lập Báo cáo Kiểm toán Chất lượng Dữ liệu
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Kiểm tra bộ dữ liệu sạch cuối cùng: - Đảm bảo 100% bản ghi trong tệp sạch không còn giá trị null ở các trường bắt buộc, không còn trùng lặp mã đơn, và 100% ngày tháng đúng định dạng. - Tính toán Tỷ lệ Thu hồi Dữ liệu Sạch (Clean Data Yield Rate % = Số dòng sạch / Tổng số dòng ban đầu). - Đóng gói tệp dữ liệu sạch hoàn chỉnh `fpt_shop_clean_sales.csv`. - Soạn thảo Báo cáo Kiểm toán Chất lượng Dữ liệu (Data Quality Audit Report) gửi Giám đốc Vận hành FPT Shop: Nêu rõ thực trạng dữ liệu thô, các bước làm sạch đã thực hiện, số lượng bản ghi đưa vào diện cách ly cần bộ phận cửa hàng đối soát lại, và đề xuất 3 giải pháp kiểm soát dữ liệu tại nguồn (Validation on Input).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp dữ liệu `fpt_shop_clean_sales.csv` và lập Báo cáo Kiểm toán Chất lượng Dữ liệu định dạng Markdown (`fpt_shop_data_quality_report.md`). Báo cáo phải chứa đầy đủ biểu đồ phân bổ lỗi, số liệu định lượng trước/sau làm sạch và khuyến nghị nghiệp vụ.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp dữ liệu sạch `fpt_shop_clean_sales.csv` và Tệp Báo cáo Kiểm toán Chất lượng Dữ liệu `fpt_shop_data_quality_report.md`.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S02_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S02_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 02: Xây dựng Data Quality & Preparation Agent Làm sạch Dữ liệu Bán lẻ Đa kênh tại FPT Shop
**Doanh nghiệp ứng dụng:** Hệ thống Bán lẻ Công nghệ FPT Shop (FPT Retail)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại FPT Shop]
- **Tập dữ liệu đầu vào sử dụng:** `fpt_shop_raw_sales.csv`, `fpt_shop_store_master.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Data Profiling & Kiểm định Toàn diện 5 Trục Chất lượng Dữ liệu | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng Đánh giá Sức khỏe Dữ liệu FPT Shop (Data Health Scorecard) kèm danh sách chi tiết các lỗi phát hiện. |
| **Task 2** | Chuẩn hóa Định dạng Ngày tháng & Đồng nhất Từ điển Danh mục Sản phẩm | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng mã chuẩn hóa dữ liệu (Transformation Script) và bảng đối chiếu kết quả trước/sau khi chuẩn hóa. |
| **Task 3** | Nhận diện Dị biệt Thống kê & Thiết lập Bảng Cách ly (Quarantine Log) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp dữ liệu cách ly `fpt_shop_quarantine_records.csv` và Bảng phân loại nguyên nhân dị biệt. |
| **Task 4** | Xuất bản Bộ Dữ liệu Sạch & Lập Báo cáo Kiểm toán Chất lượng Dữ liệu | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp dữ liệu sạch `fpt_shop_clean_sales.csv` và Tệp Báo cáo Kiểm toán Chất lượng Dữ liệu `fpt_shop_data_quality_report.md`. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Data Profiling & Kiểm định Toàn diện 5 Trục Chất lượng Dữ liệu
1. **Mục tiêu & Kỹ thuật Phân tích Dữ liệu (DA Techniques):**
   - Các trường dữ liệu khảo sát / đối soát: `[...]`
   - Chỉ số / Công thức toán học & thống kê áp dụng: `[...]`
   - Kết quả số học đo đạc cụ thể (Số bản ghi, tỷ lệ %, giá trị đo được): `[...]`
2. **Quy trình Điều phối AI Agent trên Google Antigravity:**
   - Câu lệnh Prompt điều phối Agent:
     ```text
     [Dán câu lệnh Prompt chi tiết sinh viên đã sử dụng để giao việc cho Agent]
     ```
   - Kỹ năng / Tool Agent đã kích hoạt: `[...]`
   - Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát): [Nhận xét tính chuẩn xác của mã lệnh hoặc kết quả do Agent thực thi trong Sandbox]
3. **Nhận định Kinh doanh & Rủi ro Phát hiện (Business Insights):**
   - Vấn đề thực tế phát hiện qua số liệu: `[...]`
   - Tác động đến hoạt động vận hành / doanh thu của FPT Shop: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng Đánh giá Sức khỏe Dữ liệu FPT Shop (Data Health Scorecard) kèm danh sách chi tiết các lỗi phát hiện.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Chuẩn hóa Định dạng Ngày tháng & Đồng nhất Từ điển Danh mục Sản phẩm
1. **Mục tiêu & Kỹ thuật Phân tích Dữ liệu (DA Techniques):**
   - Các trường dữ liệu khảo sát / đối soát: `[...]`
   - Chỉ số / Công thức toán học & thống kê áp dụng: `[...]`
   - Kết quả số học đo đạc cụ thể (Số bản ghi, tỷ lệ %, giá trị đo được): `[...]`
2. **Quy trình Điều phối AI Agent trên Google Antigravity:**
   - Câu lệnh Prompt điều phối Agent:
     ```text
     [Dán câu lệnh Prompt chi tiết sinh viên đã sử dụng để giao việc cho Agent]
     ```
   - Kỹ năng / Tool Agent đã kích hoạt: `[...]`
   - Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát): [Nhận xét tính chuẩn xác của mã lệnh hoặc kết quả do Agent thực thi trong Sandbox]
3. **Nhận định Kinh doanh & Rủi ro Phát hiện (Business Insights):**
   - Vấn đề thực tế phát hiện qua số liệu: `[...]`
   - Tác động đến hoạt động vận hành / doanh thu của FPT Shop: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng mã chuẩn hóa dữ liệu (Transformation Script) và bảng đối chiếu kết quả trước/sau khi chuẩn hóa.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Nhận diện Dị biệt Thống kê & Thiết lập Bảng Cách ly (Quarantine Log)
1. **Mục tiêu & Kỹ thuật Phân tích Dữ liệu (DA Techniques):**
   - Các trường dữ liệu khảo sát / đối soát: `[...]`
   - Chỉ số / Công thức toán học & thống kê áp dụng: `[...]`
   - Kết quả số học đo đạc cụ thể (Số bản ghi, tỷ lệ %, giá trị đo được): `[...]`
2. **Quy trình Điều phối AI Agent trên Google Antigravity:**
   - Câu lệnh Prompt điều phối Agent:
     ```text
     [Dán câu lệnh Prompt chi tiết sinh viên đã sử dụng để giao việc cho Agent]
     ```
   - Kỹ năng / Tool Agent đã kích hoạt: `[...]`
   - Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát): [Nhận xét tính chuẩn xác của mã lệnh hoặc kết quả do Agent thực thi trong Sandbox]
3. **Nhận định Kinh doanh & Rủi ro Phát hiện (Business Insights):**
   - Vấn đề thực tế phát hiện qua số liệu: `[...]`
   - Tác động đến hoạt động vận hành / doanh thu của FPT Shop: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp dữ liệu cách ly `fpt_shop_quarantine_records.csv` và Bảng phân loại nguyên nhân dị biệt.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Xuất bản Bộ Dữ liệu Sạch & Lập Báo cáo Kiểm toán Chất lượng Dữ liệu
1. **Mục tiêu & Kỹ thuật Phân tích Dữ liệu (DA Techniques):**
   - Các trường dữ liệu khảo sát / đối soát: `[...]`
   - Chỉ số / Công thức toán học & thống kê áp dụng: `[...]`
   - Kết quả số học đo đạc cụ thể (Số bản ghi, tỷ lệ %, giá trị đo được): `[...]`
2. **Quy trình Điều phối AI Agent trên Google Antigravity:**
   - Câu lệnh Prompt điều phối Agent:
     ```text
     [Dán câu lệnh Prompt chi tiết sinh viên đã sử dụng để giao việc cho Agent]
     ```
   - Kỹ năng / Tool Agent đã kích hoạt: `[...]`
   - Đánh giá phản hồi & Kiểm chứng chu trình suy luận - thực thi (Suy nghĩ - Hành động - Quan sát): [Nhận xét tính chuẩn xác của mã lệnh hoặc kết quả do Agent thực thi trong Sandbox]
3. **Nhận định Kinh doanh & Rủi ro Phát hiện (Business Insights):**
   - Vấn đề thực tế phát hiện qua số liệu: `[...]`
   - Tác động đến hoạt động vận hành / doanh thu của FPT Shop: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp dữ liệu sạch `fpt_shop_clean_sales.csv` và Tệp Báo cáo Kiểm toán Chất lượng Dữ liệu `fpt_shop_data_quality_report.md`.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

### PHẦN 4: ĐỐI SOÁT TOÀN VẸN & KIỂM CHỨNG SỐ HỌC (DATA SANITY CHECK)
*Sinh viên kiểm chứng và đánh dấu xác nhận trước khi nộp bài:*
- [ ] 1. Tổng số dòng dữ liệu đầu ra được giải trình đầy đủ (Dữ liệu gốc = Dữ liệu sạch + Dữ liệu cách ly).
- [ ] 2. Toàn bộ các chỉ số thống kê (Mean, Median, Sum, Variance...) đã được kiểm tra bằng Python Sandbox, không có sai số ảo giác từ AI.
- [ ] 3. Không có bất kỳ giá trị NaN, Null hoặc định dạng sai lệch nào xuất hiện trong tệp dữ liệu sạch bàn giao.
- [ ] 4. Báo cáo tuân thủ nguyên tắc Minto Pyramid (thông điệp trọng tâm đặt trước, số liệu minh chứng đặt sau).

---

### PHẦN 5: DANH MỤC 02 SẢN PHẨM BÀN GIAO (DELIVERABLES SUBMISSION)
Sinh viên nộp đầy đủ **02 sản phẩm bắt buộc** theo quy định vào hệ thống LMS:
1. **Sản phẩm 1: Phiếu trình bày bài làm thực hành (Worksheet Breakdown):**
   - Tên tệp nộp: `DA301_S02_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của FPT Shop, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


---

## 8. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1 - Mức độ hoàn thiện Phiếu trình bày bài làm và Break task (3.5 điểm):
  - Điền đầy đủ, bài bản cả 4 nhiệm vụ trong phiếu trình bày bài làm theo đúng mẫu quy định (1.5 điểm).
  - Ghi nhận chi tiết các bước phân tích, công thức tính toán và câu lệnh Prompt điều phối Agent rõ ràng (1.0 điểm).
  - Thực hiện kiểm chứng đối soát số học (Sanity Check) đầy đủ, giải trình số liệu mạch lạc (1.0 điểm).
- Tiêu chí 2 - Độ chính xác và chất lượng kết quả trả về từ AI Agent (3.5 điểm):
  - Tệp dữ liệu đầu ra được xử lý sạch sẽ, đúng cấu trúc, không còn lỗi dữ liệu hoặc ngoại lai chưa xử lý (1.5 điểm).
  - Kết quả tính toán số học, bảng chỉ số thống kê và phân rã chính xác 100%, có bằng chứng Sandbox độc lập (2.0 điểm).
- Tiêu chí 3 - Chiều sâu của Nhận định Kinh doanh và Giải pháp Đề xuất (2.0 điểm):
  - Nhận định chỉ ra đúng bản chất vấn đề từ dữ liệu thực chứng, không suy diễn cảm tính (1.0 điểm).
  - Đề xuất giải pháp hành động cụ thể, khả thi và bám sát bối cảnh thực tế của doanh nghiệp (1.0 điểm).
- Tiêu chí 4 - Tính Kỷ luật, Toàn vẹn Dữ liệu và Quy cách Nộp bài (1.0 điểm):
  - Nộp đầy đủ 02 sản phẩm bàn giao theo đúng quy cách đặt tên tệp và thời hạn quy định (0.5 điểm).
  - Tuân thủ nguyên tắc an toàn dữ liệu, cam kết liêm chính học thuật (0.5 điểm).

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

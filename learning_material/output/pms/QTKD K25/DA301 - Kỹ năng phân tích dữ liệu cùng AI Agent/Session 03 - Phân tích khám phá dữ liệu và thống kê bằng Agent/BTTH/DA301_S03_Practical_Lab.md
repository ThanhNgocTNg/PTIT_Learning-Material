# DA301_S03: Bài tập thực hành trên lớp - Thiết kế Quy trình Phân tích Khám phá Dữ liệu (EDA Workflow) và Thống kê Mô tả tại Highlands Coffee

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent
- **Thời lượng:** 45 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Công ty Cổ phần Quốc tế Giao Khát Vọng (Highlands Coffee)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Chuỗi cà phê Highlands Coffee với hơn 700 quán trên toàn quốc phục vụ hàng trăm nghìn lượt khách mỗi ngày. Ban điều hành muốn tìm hiểu sâu về hành vi tiêu dùng thức uống, cơ cấu giỏ hàng và các yếu tố ảnh hưởng đến doanh thu từng cửa hàng. Để chuẩn bị cho chiến dịch tối ưu hóa menu, chuyên viên DA cần thiết kế quy trình phân tích khám phá dữ liệu (EDA Workflow), xác định các kỹ thuật thống kê mô tả phù hợp và lập bộ tiêu chí kiểm chứng kết quả phân tích tránh phụ thuộc mù quáng vào suy diễn của AI.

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
- **Tệp `datasets/highlands_store_orders.csv`:** Dữ liệu đơn hàng mẫu tại các quán Highlands Coffee gồm mã hóa đơn, mã cửa hàng, món chính, món ăn kèm, tổng tiền, thời gian phục vụ và điều kiện thời tiết.
- **Tệp `datasets/DATA_DICTIONARY.md`:** Từ điển dữ liệu mô tả các trường thông tin và thang đo thống kê của Highlands Coffee.

---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Thiết kế Kế hoạch Khám phá Dữ liệu (EDA Plan) & Phân loại Thang đo
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát dữ liệu đơn hàng Highlands Coffee. Phân loại chính xác thang đo thống kê cho từng biến: - Biến định tính định danh (Nominal): Mã cửa hàng, Tên đồ uống, Phương thức thanh toán. - Biến định tính thứ bậc (Ordinal): Kích cỡ ly (S, M, L), Khung thời gian phục vụ (Sáng, Trưa, Chiều, Tối). - Biến định lượng liên tục (Continuous): Tổng tiền đơn hàng, Thời gian phục vụ (phút), Nhiệt độ môi trường. - Biến định lượng rời rạc (Discrete): Số lượng ly trên hóa đơn. Xác định phương pháp thống kê tương ứng cho từng loại thang đo.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent quét tệp dữ liệu, lập bảng phân loại biến số và đề xuất các kỹ thuật thống kê tương ứng (Tần số, Tỷ lệ %, Mean, Median, Boxplot, Histogram).

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Kế hoạch phân tích EDA (EDA Blueprint) phân loại chi tiết thang đo và kỹ thuật trực quan hóa tương ứng.**

---

### Nhiệm vụ 2: Thiết lập Quy tắc Thống kê Mô tả & Nhận diện Hình dạng Phân phối
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết lập quy tắc lựa chọn thước đo độ tập trung (Central Tendency) và độ phân tán (Dispersion): - Khi phân phối chuẩn (Bell curve): Sử dụng Mean và Standard Deviation. - Khi phân phối lệch (Skewed distribution): Bắt buộc sử dụng Median và Interquartile Range (IQR). Thiết lập công thức tính hệ số bất đối xứng (Skewness) để phát hiện phân phối lệch phải của doanh thu giỏ hàng Highlands Coffee.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Agent thực thi tính toán các chỉ số thống kê mô tả trên cột doanh thu đơn hàng: Mean, Median, Mode, Std Dev, IQR, Skewness. Yêu cầu Agent xuất bảng so sánh Mean vs Median để chứng minh phân phối có bị lệch hay không.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng tổng hợp chỉ số thống kê mô tả và biểu đồ phân phối doanh thu giỏ hàng.**

---

### Nhiệm vụ 3: Xây dựng Khung Phân tích Mối quan hệ giữa các Biến (Bivariate Analysis)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế khung phân tích kiểm định mối quan hệ giữa 2 biến số kinh doanh: (1) Mối quan hệ giữa Nhiệt độ môi trường và Lượng tiêu thụ Cà phê đá vs Trà sen vàng. (2) Mối quan hệ giữa Thời gian phục vụ khách hàng và Điểm hài lòng CSAT. Lựa chọn hệ số tương quan phù hợp (Pearson cho biến liên tục phân phối chuẩn, Spearman cho biến phân phối lệch hoặc thứ bậc).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent tính ma trận tương quan và trực quan hóa mối quan hệ bằng Scatter Plot và Heatmap. Thiết lập cơ chế kiểm chứng: Phân biệt rõ kết quả tương quan thống kê (Correlation) với quan hệ nhân quả (Causation).

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Ma trận tương quan thống kê và danh mục các mối liên hệ có ý nghĩa kinh doanh tại Highlands Coffee.**

---

### Nhiệm vụ 4: Thiết lập Tiêu chí Kiểm chứng Kết quả của Agent & Lập Báo cáo EDA
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Xây dựng bộ tiêu chí 3 lớp kiểm chứng kết quả của AI Agent: - Lớp 1: Kiểm tra tính khả thi số học (Tổng tỷ lệ % = 100%, Min $\le$ Mean $\le$ Max). - Lớp 2: Kiểm tra đối soát với dữ liệu thô bằng truy vấn mẫu. - Lớp 3: Thẩm định tính logic nghiệp vụ bán lẻ F&B. Tổng hợp thành Báo cáo Phương pháp luận EDA hoàn chỉnh.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent xuất bản tệp Báo cáo Phương pháp luận Khám phá Dữ liệu (`highlands_eda_methodology_report.md`) tổng hợp toàn bộ các phát hiện và tiêu chí kiểm chứng.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Phương pháp luận EDA `highlands_eda_methodology_report.md` đạt chuẩn chất lượng.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S03_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S03_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 03: Thiết kế Quy trình Phân tích Khám phá Dữ liệu (EDA Workflow) và Thống kê Mô tả tại Highlands Coffee
**Doanh nghiệp ứng dụng:** Công ty Cổ phần Quốc tế Giao Khát Vọng (Highlands Coffee)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Highlands Coffee]
- **Tập dữ liệu đầu vào sử dụng:** `highlands_store_orders.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Thiết kế Kế hoạch Khám phá Dữ liệu (EDA Plan) & Phân loại Thang đo | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Kế hoạch phân tích EDA (EDA Blueprint) phân loại chi tiết thang đo và kỹ thuật trực quan hóa tương ứng. |
| **Task 2** | Thiết lập Quy tắc Thống kê Mô tả & Nhận diện Hình dạng Phân phối | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng tổng hợp chỉ số thống kê mô tả và biểu đồ phân phối doanh thu giỏ hàng. |
| **Task 3** | Xây dựng Khung Phân tích Mối quan hệ giữa các Biến (Bivariate Analysis) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Ma trận tương quan thống kê và danh mục các mối liên hệ có ý nghĩa kinh doanh tại Highlands Coffee. |
| **Task 4** | Thiết lập Tiêu chí Kiểm chứng Kết quả của Agent & Lập Báo cáo EDA | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Phương pháp luận EDA `highlands_eda_methodology_report.md` đạt chuẩn chất lượng. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Thiết kế Kế hoạch Khám phá Dữ liệu (EDA Plan) & Phân loại Thang đo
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
   - Tác động đến hoạt động vận hành / doanh thu của Highlands Coffee: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Kế hoạch phân tích EDA (EDA Blueprint) phân loại chi tiết thang đo và kỹ thuật trực quan hóa tương ứng.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Thiết lập Quy tắc Thống kê Mô tả & Nhận diện Hình dạng Phân phối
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
   - Tác động đến hoạt động vận hành / doanh thu của Highlands Coffee: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng tổng hợp chỉ số thống kê mô tả và biểu đồ phân phối doanh thu giỏ hàng.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Xây dựng Khung Phân tích Mối quan hệ giữa các Biến (Bivariate Analysis)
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
   - Tác động đến hoạt động vận hành / doanh thu của Highlands Coffee: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Ma trận tương quan thống kê và danh mục các mối liên hệ có ý nghĩa kinh doanh tại Highlands Coffee.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Thiết lập Tiêu chí Kiểm chứng Kết quả của Agent & Lập Báo cáo EDA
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
   - Tác động đến hoạt động vận hành / doanh thu của Highlands Coffee: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Phương pháp luận EDA `highlands_eda_methodology_report.md` đạt chuẩn chất lượng.**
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
   - Tên tệp nộp: `DA301_S03_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Highlands Coffee, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

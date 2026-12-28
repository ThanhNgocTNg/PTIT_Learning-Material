# DA301_S01: Bài tập thực hành trên lớp - Thiết kế Kiến trúc Agentic Data Analytics và Phân rã Quy trình Báo cáo Bán lẻ tại Thế Giới Di Động

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 01 - Thiết kế hệ thống Agentic Data Analytics
- **Thời lượng:** 45 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Tại Thế Giới Di Động (MWG), mạng lưới hơn 3.000 điểm bán bán lẻ thiết bị công nghệ tạo ra hàng triệu giao dịch mỗi ngày. Hiện nay, quy trình lập báo cáo doanh thu và biên lợi nhuận buổi sáng đang thực hiện thủ công, mất từ 3 đến 4 giờ làm việc của các chuyên viên dữ liệu. Tình trạng này dẫn đến độ trễ thông tin nghiêm trọng, khiến ban điều hành không kịp thời ra quyết định điều chỉnh giá bán và phân bổ tồn kho trong ngày. Bên cạnh đó, việc tính toán thủ công trên các bảng tính phân mảnh thường xuyên phát sinh sai sót số học, gây bất đồng giữa phòng kinh doanh và phòng kế toán. Trong buổi thực hành này, sinh viên đóng vai trò Chuyên viên Phân tích Dữ liệu (DA) chịu trách nhiệm khảo sát dữ liệu giao dịch mẫu, phân rã câu hỏi kinh doanh của ban giám đốc thành các tác vụ phân tích cụ thể và thiết kế kiến trúc Agentic Analytics trên Google Antigravity nhằm tự động hóa quy trình báo cáo.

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
- **Tệp `datasets/mwg_retail_transactions.csv`:** Dữ liệu giao dịch bán lẻ mẫu tại các cửa hàng gồm mã đơn, mã cửa hàng, ngành hàng, doanh thu, giá vốn và ngày giao dịch.
- **Tệp `datasets/DATA_DICTIONARY.md`:** Từ điển dữ liệu quy định kiểu dữ liệu, miền giá trị hợp lệ và quy tắc kiểm tra logic của Thế Giới Di Động.

---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Khảo sát Cấu trúc Dữ liệu & Đóng khung Câu hỏi Nghiệp vụ (Business Question Framing)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Sinh viên mở tệp dữ liệu `mwg_retail_transactions.csv`, đọc `DATA_DICTIONARY.md` để khảo sát schema bảng. Phân tích câu hỏi quản trị của Ban Giám đốc MWG: 'Ngành hàng nào và cụm chi nhánh nào đang có biên lợi nhuận gộp sụt giảm mạnh nhất trong tuần qua?'. Sinh viên phân rã câu hỏi lớn này thành 3 câu hỏi phân tích dữ liệu nhỏ hơn: (1) Doanh thu thuần và Giá vốn hàng bán (COGS) theo từng ngành hàng (Điện thoại, Laptop, Phụ kiện) là bao nhiêu? (2) Tỷ suất biên lợi nhuận gộp (Gross Margin %) của từng ngành hàng đạt bao nhiêu so với chỉ tiêu kế hoạch (Target = 18%)? (3) Cụm cửa hàng nào có biên lợi nhuận dưới 12% cần đưa vào danh sách cảnh báo đỏ?

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Khởi tạo phiên làm việc trên Google Antigravity. Ra lệnh cho Agent quét tệp dữ liệu, liệt kê danh sách các cột, số lượng bản ghi và kiểu dữ liệu. Yêu cầu Agent tóm tắt mục tiêu phân tích thành bảng yêu cầu kỹ thuật có đầy đủ Input Fields, Calculation Metrics và Output Filters.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng đặc tả bài toán phân tích kinh doanh (Business Analytics Brief) gồm mục tiêu, câu hỏi phân tích và danh sách chỉ số KPI cần tính.**

---

### Nhiệm vụ 2: Thiết kế Quy trình Phân tích Dữ liệu Đầu cuối (End-to-End Analytics Workflow)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế quy trình phân tích gồm 4 bước nghiệp vụ tuần tự: Bước 1 - Data Ingestion: Nạp và kiểm tra tính toàn vẹn của tệp giao dịch; Bước 2 - Deterministic Calculation: Tính toán Doanh thu, COGS, Lợi nhuận gộp (Gross Profit = Revenue - COGS) và Biên lợi nhuận gộp (Gross Margin % = Gross Profit / Revenue); Bước 3 - Segmentation & Filtering: Nhóm số liệu theo ngành hàng và lọc Top 5 cửa hàng có hiệu suất thấp nhất; Bước 4 - Synthesis & Reporting: Đúc kết nhận định và xuất bản bảng tóm tắt quản trị. Xác định rõ Input, Output và điều kiện chuyển tiếp giữa từng bước.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent vẽ sơ đồ luồng dữ liệu (Mermaid Workflow Diagram) mô tả chi tiết 4 bước phân tích trên. Cấu hình các điểm chốt kiểm soát (Validation Checkpoints): Nếu tổng doanh thu nhỏ hơn 0 hoặc giá vốn lớn hơn doanh thu ở bất kỳ dòng nào, hệ thống phải ghi cảnh báo.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Sơ đồ khối luồng phân tích dữ liệu (Analytics Workflow) và danh mục các điểm chốt kiểm soát rủi ro tính toán.**

---

### Nhiệm vụ 3: Điều phối Agent Thực thi Phân tích Số học trong Sandbox An toàn
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Trực tiếp giám sát Agent thực thi tính toán các chỉ số nghiệp vụ trong môi trường Sandbox độc lập. Sinh viên yêu cầu Agent tính toán chính xác tuyệt đối: - Tổng doanh thu toàn chuỗi và doanh thu từng ngành hàng. - Tỷ suất lợi nhuận gộp của từng ngành hàng. - Danh sách Top 3 cửa hàng đạt biên lợi nhuận cao nhất và Bottom 3 cửa hàng thấp nhất. Tuyệt đối không để Agent tự tính nhẩm ước lượng; bắt buộc đối chiếu kết quả trả về từ mã lệnh Python trong Sandbox.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Nhập Prompt yêu cầu Agent kích hoạt công cụ tính toán số học (Deterministic Python Tool), nạp dữ liệu từ `mwg_retail_transactions.csv` và in ra bảng tổng hợp số liệu. Quan sát Execution Trace để xác nhận Agent gọi đúng công cụ và không xảy ra hiện tượng bịa đặt số liệu (Hallucination).

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng kết quả tính toán số học đối soát độc lập kèm nhật ký thực thi (Execution Trace) của Agent.**

---

### Nhiệm vụ 4: Kiểm chứng Độ tin cậy & Xuất bản Báo cáo Kiến trúc Phân tích
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thực hiện đối soát ngẫu nhiên 3 con số trong bảng kết quả với dữ liệu nguồn để kiểm chứng tính xác thực. Đóng vai trò Chuyên viên DA viết nhận định kinh doanh: Đánh giá ngành hàng Phụ kiện có tỷ suất lợi nhuận cao nhất nhưng doanh số còn khiêm tốn, trong khi ngành hàng Điện thoại đóng góp 70% doanh thu nhưng biên lợi nhuận đang mỏng dần do cạnh tranh giá. Đề xuất giải pháp thiết lập cổng phê duyệt Human-in-the-loop trước khi gửi báo cáo lên Ban Giám đốc MWG.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent tổng hợp toàn bộ kết quả thành tệp Báo cáo Phân tích Dữ liệu hoàn chỉnh định dạng Markdown (`mwg_analytics_architecture_report.md`). Báo cáo phải có đầy đủ: Bối cảnh, Bảng số liệu đối soát, Biểu đồ phân tích, Nhận định nguyên nhân và Khuyến nghị hành động.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp báo cáo phân tích hoàn chỉnh `mwg_analytics_architecture_report.md` do Agent xuất bản đạt chuẩn nghiệp vụ.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S01_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S01_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 01: Thiết kế Kiến trúc Agentic Data Analytics và Phân rã Quy trình Báo cáo Bán lẻ tại Thế Giới Di Động
**Doanh nghiệp ứng dụng:** Công ty Cổ phần Đầu tư Thế Giới Di Động (MWG)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Thế Giới Di Động]
- **Tập dữ liệu đầu vào sử dụng:** `mwg_retail_transactions.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Khảo sát Cấu trúc Dữ liệu & Đóng khung Câu hỏi Nghiệp vụ (Business Question Framing) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng đặc tả bài toán phân tích kinh doanh (Business Analytics Brief) gồm mục tiêu, câu hỏi phân tích và danh sách chỉ số KPI cần tính. |
| **Task 2** | Thiết kế Quy trình Phân tích Dữ liệu Đầu cuối (End-to-End Analytics Workflow) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Sơ đồ khối luồng phân tích dữ liệu (Analytics Workflow) và danh mục các điểm chốt kiểm soát rủi ro tính toán. |
| **Task 3** | Điều phối Agent Thực thi Phân tích Số học trong Sandbox An toàn | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng kết quả tính toán số học đối soát độc lập kèm nhật ký thực thi (Execution Trace) của Agent. |
| **Task 4** | Kiểm chứng Độ tin cậy & Xuất bản Báo cáo Kiến trúc Phân tích | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp báo cáo phân tích hoàn chỉnh `mwg_analytics_architecture_report.md` do Agent xuất bản đạt chuẩn nghiệp vụ. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Khảo sát Cấu trúc Dữ liệu & Đóng khung Câu hỏi Nghiệp vụ (Business Question Framing)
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
   - Tác động đến hoạt động vận hành / doanh thu của Thế Giới Di Động: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng đặc tả bài toán phân tích kinh doanh (Business Analytics Brief) gồm mục tiêu, câu hỏi phân tích và danh sách chỉ số KPI cần tính.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Thiết kế Quy trình Phân tích Dữ liệu Đầu cuối (End-to-End Analytics Workflow)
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
   - Tác động đến hoạt động vận hành / doanh thu của Thế Giới Di Động: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Sơ đồ khối luồng phân tích dữ liệu (Analytics Workflow) và danh mục các điểm chốt kiểm soát rủi ro tính toán.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Điều phối Agent Thực thi Phân tích Số học trong Sandbox An toàn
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
   - Tác động đến hoạt động vận hành / doanh thu của Thế Giới Di Động: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng kết quả tính toán số học đối soát độc lập kèm nhật ký thực thi (Execution Trace) của Agent.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Kiểm chứng Độ tin cậy & Xuất bản Báo cáo Kiến trúc Phân tích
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
   - Tác động đến hoạt động vận hành / doanh thu của Thế Giới Di Động: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp báo cáo phân tích hoàn chỉnh `mwg_analytics_architecture_report.md` do Agent xuất bản đạt chuẩn nghiệp vụ.**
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
   - Tên tệp nộp: `DA301_S01_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Thế Giới Di Động, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

# DA301_S04: Bài tập thực hành trên lớp - Xây dựng EDA & Statistical Analysis Agent Phân tích Hành vi Khách hàng tại Phúc Long Coffee & Tea

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent
- **Thời lượng:** 180 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Chuỗi Trà & Cà phê Phúc Long (Phúc Long Coffee & Tea)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Phúc Long Coffee & Tea sở hữu mạng lưới hơn 150 cửa hàng trà và cà phê cao cấp tại các trung tâm thương mại và trục đường sầm uất. Ban lãnh đạo Phúc Long muốn tìm hiểu sâu sắc về thói quen tiêu dùng của khách hàng: Giá trị trung bình một giỏ hàng (AOV) thực sự là bao nhiêu? Các khung giờ cao điểm (Peak Hours) có đặc điểm tiêu dùng khác gì so với khung giờ thấp điểm? Tỷ lệ khách hàng mua trà sữa có gọi thêm bánh ngọt kèm theo (Attach Rate / Cross-selling) là bao nhiêu? Và liệu chính sách giảm giá khuyến mãi (Discount %) có thực sự kích thích khách hàng chi tiêu nhiều tiền hơn hay không? Trong buổi thực hành này, sinh viên đóng vai trò Chuyên viên Phân tích Dữ liệu Khách hàng (Customer Data Analyst), trực tiếp cấu hình và vận hành AI Agent thực hiện thống kê mô tả phân phối, phát hiện đơn hàng dị biệt bằng hàng rào Tukey 1.5xIQR, tính toán ma trận tương quan và phân tích giỏ hàng.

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
- **Tệp `datasets/phuclong_pos_orders.csv`:** Dữ liệu 60 giao dịch POS chi tiết tại các cửa hàng Phúc Long gồm mã hóa đơn, mã cửa hàng, nhóm khách hàng, món nước, món bánh kèm, đơn giá, % giảm giá, tổng thanh toán, khung giờ và điểm CSAT.
- **Tệp `datasets/phuclong_menu_items.csv`:** Danh mục thực đơn chuẩn của Phúc Long gồm mã món, tên món, nhóm sản phẩm (Trà sữa, Trà trái cây, Cà phê, Bánh ngọt, Đóng gói) và giá niêm yết.
- **Tệp `datasets/DATA_DICTIONARY.md`:** Từ điển dữ liệu quy định cấu trúc bảng, ý nghĩa các trường dữ liệu và công thức tính toán thống kê áp dụng cho Phúc Long.

---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Thống kê Mô tả Đa chiều & Phân tích Độ lệch Phân phối Doanh thu (AOV)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát toàn bộ dữ liệu giao dịch trong `phuclong_pos_orders.csv`. Sinh viên thực thi các phép tính thống kê mô tả chuyên sâu cho chỉ số Giá trị đơn hàng (AOV - `Total_Amount`): - Thước đo tập trung: Tính Trung bình (Mean), Trung vị (Median), Yếu vị (Mode). - Thước đo phân tán: Tính Phương sai (Variance), Độ lệch chuẩn (Standard Deviation), Khoảng biến thiên (Range = Max - Min). - Thước đo phân vị: Tính P25 (Q1), P50 (Q2), P75 (Q3), P90 và P99. - Phân tích hình dạng phân phối: Tính hệ số bất đối xứng (Skewness) và độ nhọn (Kurtosis). Nhận xét về mặt nghiệp vụ: Phân tích xem AOV có bị lệch phải (Right-skewed) do một số ít đơn hàng đặt tiệc công ty số lượng lớn hay không, và giải thích tại sao Giám đốc Kinh doanh Phúc Long nên dùng Median thay vì Mean để đánh giá mức chi tiêu của khách hàng phổ thông.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Statistical Analysis Skill trên Google Antigravity. Ra lệnh cho Agent xây dựng tập lệnh Python tính toán chính xác toàn bộ các chỉ số trên trong Sandbox. Yêu cầu Agent xuất bảng số liệu chi tiết và vẽ biểu đồ Histogram phân phối tần số doanh thu có đường kẻ phân vị Q1, Q2, Q3.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng chỉ số thống kê mô tả toàn diện về AOV Phúc Long và biểu đồ phân tích hình dạng phân phối doanh thu.**

---

### Nhiệm vụ 2: Phát hiện Đơn hàng Dị biệt bằng Hàng rào Tukey IQR & Phân đoạn Quy mô Đơn hàng
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Áp dụng phương pháp thống kê Tukey Fences để nhận diện chính xác các đơn hàng dị biệt (Outliers): - Tính khoảng cách tứ phân vị: $\text{IQR} = Q3 - Q1$. - Xác định Hàng rào dưới: $\text{Lower Bound} = Q1 - 1.5 \times \text{IQR}$. - Xác định Hàng rào trên: $\text{Upper Bound} = Q3 + 1.5 \times \text{IQR}$. - Lọc danh sách các hóa đơn vượt ngoài hàng rào trên (Outlier Orders). Phân tích bản chất nghiệp vụ của các đơn hàng dị biệt: Đây là đơn hàng mua sỉ/đặt tiệc văn phòng hay do lỗi nhập liệu của thu ngân? Phân loại các đơn hàng thành 3 phân khúc quy mô: Đơn nhỏ (Dưới Q1), Đơn trung bình (Q1 đến Q3), Đơn lớn (Trên Q3).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent tính toán chính xác ngưỡng Upper Bound và Lower Bound trên tệp dữ liệu Phúc Long. Trích xuất danh sách tất cả các đơn hàng dị biệt kèm thông tin chi tiết: Mã đơn, Giờ đặt, Món gọi, Số lượng và Tổng tiền.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng tổng hợp ngưỡng hàng rào Tukey IQR và Danh mục phân tích các đơn hàng dị biệt tại Phúc Long.**

---

### Nhiệm vụ 3: Phân tích Tương quan Đa biến & Kiểm định Tác động Khuyến mãi (Correlation Matrix)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Xây dựng ma trận tương quan giữa 4 biến số số lượng: `Unit_Price` (Giá bán), `Discount_Percent` (% Giảm giá), `Total_Amount` (Tổng tiền), và `CSAT_Rating` (Điểm đánh giá dịch vụ). - Tính hệ số tương quan Pearson giữa `% Giảm giá` và `Tổng tiền thanh toán`: Hệ số này mang giá trị dương hay âm? - Đánh giá thực nghiệm: Việc Phúc Long giảm giá 20-30% có làm tăng tổng chi tiêu của khách hàng không, hay khách chỉ tranh thủ mua rẻ món quen thuộc? - Phân tích tương quan giữa `% Giảm giá` và `Điểm CSAT`: Khách hàng săn khuyến mãi có đánh giá dịch vụ khắt khe hơn khách hàng thông thường không?

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent tính toán ma trận tương quan (Correlation Matrix) bằng hàm `pandas.corr()` trong Sandbox. Xuất bản biểu đồ Heatmap tương quan đa biến và viết đoạn phân tích diễn giải ý nghĩa của từng hệ số tương quan.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Ma trận tương quan đa biến (Correlation Heatmap) và Báo cáo kiểm định tác động của chính sách khuyến mãi.**

---

### Nhiệm vụ 4: Phân tích Giỏ hàng, Tỷ lệ Bán kèm (Attach Rate) & Xuất bản Báo cáo EDA Phúc Long
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thực hiện phân tích hành vi kết hợp sản phẩm trong giỏ hàng (Market Basket Analysis): - Tính Tỷ lệ Bán kèm Bánh ngọt (Pastry Attach Rate % = Số đơn có mua bánh ngọt / Tổng số đơn hàng có gọi thức uống). - So sánh Attach Rate giữa 3 khung giờ: Ca sáng (7h-9h), Ca trưa (11h30-13h30), và Ca tối (18h-21h). - Nhận diện top cặp sản phẩm được mua cùng nhau nhiều nhất (ví dụ: Trà Đào Phúc Long + Bánh Croissant). - Tổng hợp toàn bộ các phát hiện thành Báo cáo Khám phá Dữ liệu Chuyên sâu (Comprehensive EDA Report) gửi Ban Giám đốc Phúc Long:   Đề xuất 2 combo đồ uống - bánh ngọt kèm mức giá ưu đãi giúp tăng tỷ lệ Attach Rate từ 18% lên 30% trong khung giờ ăn trưa.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent tổng hợp toàn bộ kết quả phân tích thành tệp Báo cáo EDA chuyên nghiệp định dạng Markdown (`phuclong_eda_statistical_report.md`). Báo cáo phải có đầy đủ: Executive Summary, Bảng phân phối thống kê, Danh sách Outliers, Ma trận tương quan, Phân tích giỏ hàng và Khuyến nghị chiến lược menu.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Khám phá Dữ liệu Chuyên sâu `phuclong_eda_statistical_report.md` hoàn chỉnh.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S04_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S04_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 04: Xây dựng EDA & Statistical Analysis Agent Phân tích Hành vi Khách hàng tại Phúc Long Coffee & Tea
**Doanh nghiệp ứng dụng:** Chuỗi Trà & Cà phê Phúc Long (Phúc Long Coffee & Tea)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Phúc Long]
- **Tập dữ liệu đầu vào sử dụng:** `phuclong_pos_orders.csv`, `phuclong_menu_items.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Thống kê Mô tả Đa chiều & Phân tích Độ lệch Phân phối Doanh thu (AOV) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng chỉ số thống kê mô tả toàn diện về AOV Phúc Long và biểu đồ phân tích hình dạng phân phối doanh thu. |
| **Task 2** | Phát hiện Đơn hàng Dị biệt bằng Hàng rào Tukey IQR & Phân đoạn Quy mô Đơn hàng | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng tổng hợp ngưỡng hàng rào Tukey IQR và Danh mục phân tích các đơn hàng dị biệt tại Phúc Long. |
| **Task 3** | Phân tích Tương quan Đa biến & Kiểm định Tác động Khuyến mãi (Correlation Matrix) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Ma trận tương quan đa biến (Correlation Heatmap) và Báo cáo kiểm định tác động của chính sách khuyến mãi. |
| **Task 4** | Phân tích Giỏ hàng, Tỷ lệ Bán kèm (Attach Rate) & Xuất bản Báo cáo EDA Phúc Long | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Khám phá Dữ liệu Chuyên sâu `phuclong_eda_statistical_report.md` hoàn chỉnh. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Thống kê Mô tả Đa chiều & Phân tích Độ lệch Phân phối Doanh thu (AOV)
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
   - Tác động đến hoạt động vận hành / doanh thu của Phúc Long: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng chỉ số thống kê mô tả toàn diện về AOV Phúc Long và biểu đồ phân tích hình dạng phân phối doanh thu.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Phát hiện Đơn hàng Dị biệt bằng Hàng rào Tukey IQR & Phân đoạn Quy mô Đơn hàng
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
   - Tác động đến hoạt động vận hành / doanh thu của Phúc Long: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng tổng hợp ngưỡng hàng rào Tukey IQR và Danh mục phân tích các đơn hàng dị biệt tại Phúc Long.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Phân tích Tương quan Đa biến & Kiểm định Tác động Khuyến mãi (Correlation Matrix)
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
   - Tác động đến hoạt động vận hành / doanh thu của Phúc Long: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Ma trận tương quan đa biến (Correlation Heatmap) và Báo cáo kiểm định tác động của chính sách khuyến mãi.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Phân tích Giỏ hàng, Tỷ lệ Bán kèm (Attach Rate) & Xuất bản Báo cáo EDA Phúc Long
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
   - Tác động đến hoạt động vận hành / doanh thu của Phúc Long: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Khám phá Dữ liệu Chuyên sâu `phuclong_eda_statistical_report.md` hoàn chỉnh.**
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
   - Tên tệp nộp: `DA301_S04_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Phúc Long, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

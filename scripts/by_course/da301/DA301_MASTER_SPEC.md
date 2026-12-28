# ĐẶC TẢ CHUẨN THỐNG NHẤT TOÀN MÔN DA301 - KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT (QTKD K25)

## 1. THÔNG TIN CỐT LÕI & LIÊN THÔNG TỪ AI301
- **Đối tượng:** Sinh viên QTKD K25 đã hoàn thành môn **AI301 - AI Agent**.
- **Kiến thức nền tảng sinh viên đã học ở AI301 (Không dạy lại từ đầu, chỉ kế thừa & nâng cấp chuyên sâu cho Data Analytics):**
  - Chu trình hoạt động chung 5 bước của AI Agent (Perception – Planning – Action – Observation – Reflection).
  - Khung phân tích bài toán GIWO (Goal – Input – Workflow – Output) và Agent Blueprint cơ bản.
  - Cấu trúc gói Kỹ năng nghiệp vụ (`SKILL.md`, `instructions.md`, `references/`, `scripts/`).
  - Khái niệm cơ bản về MCP (Model Context Protocol), Dual Verification (Kiểm chứng hai lớp) và Human-in-the-loop (Bước con người kiểm duyệt).
- **Đường dẫn xuất bản học liệu:**
  `D:\Tài nguyên học tập\learning_material\output\pms\QTKD K25\DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent`
- **Công cụ triển khai xuyên suốt:** `Google Antigravity` (kết hợp `MCP` ở các buổi tích hợp dữ liệu đa nguồn).

---

## 2. QUY TẮC NGÔN NGỮ, VĂN PHONG & TỪ CẤM (BẮT BUỘC TUÂN THỦ 100%)
1. **Zero Emoji / Zero Icon Unicode:** Tuyệt đối KHÔNG dùng bất kỳ emoji hay ký hiệu icon unicode nào trong toàn bộ các tệp `.md`, `.csv`, `.xlsx`.
2. **Thuật ngữ chuẩn mực & tự nhiên:**
   - Dùng **`AI Agent`** (TUYỆT ĐỐI KHÔNG dùng *"tác tử"*, *"tác tử nhân tạo"*).
   - Dùng **`Tự rà soát và điều chỉnh (Reflection)`** (KHÔNG dùng *"phản tư"*).
   - Dùng **`Quá tải bộ nhớ thông tin`** (KHÔNG dùng *"ngộ độc ngữ cảnh"*).
   - Dùng **`Quy chuẩn bàn giao dữ liệu`** (KHÔNG dùng *"khế ước chuyển giao"*).
   - Dùng **`Câu lệnh gộp chung quá dài`** (KHÔNG dùng *"câu lệnh nguyên khối"*).
   - Dùng **`Chèn câu lệnh giả mạo`** (KHÔNG dùng *"tiêm chỉ thị"*).
   - Tuyệt đối KHÔNG viết các câu meta-comment lộ đối tượng như *"Dành cho sinh viên khối ngành kinh tế..."*, *"Sinh viên kinh tế không cần biết lập trình..."*.
3. **Danh sách Từ Cấm Tuyệt Đối:**
   - `thảm họa`, `thảm hoạ`, `ác mộng`, `kinh hoàng`, `kinh khiếp`, `khủng khiếp`, `chết người`, `chết chóc`, `chết chìm`, `tự sát`, `tàn khốc`, `đẫm máu`, `hủy diệt`, `tàn phá`, `vỡ trận`, `bóp nghẹt`, `nghiền nát`, `đốt tiền`, `toang`, `siêu nhanh`, `mới toanh`, `trong tích tắc`.
   - `giải phẫu`, `viết mã`, `sinh mã`, `sửa mã`, `chắc chắn rằng`, `không thể phủ nhận`, `bức tranh toàn cảnh`, `vũ khí bí mật`, `viên đạn bạc`, `chìa khóa vàng`, `thần thánh hóa`, `trợ thủ đắc lực`, `siêu sao`, `đỉnh cao`, `cách mạng hóa`, `bước nhảy vọt`, `độc nhất vô nhị`, `kỳ diệu`, `không ngờ`, `vi diệu`, `siêu việt`, `không thể tin được`, `tuyệt đỉnh`, `siêu cấp`, `tuyệt đối không được`, `vô cùng quan trọng`.
   - `văn minh`, `người gác cổng`, `tác tử`, `phản tư`.

---

## 3. MA TRẬN 15 SESSIONS, DOANH NGHIỆP XUYÊN SUỐT & CÔNG THỨC / KHUNG LÝ THUYẾT THỐNG NHẤT

### Session 01 (`LT`): `Session 01 - Thiết kế hệ thống Agentic Data Analytics`
- **Doanh nghiệp xuyên suốt (Single Enterprise):** `Thế Giới Di Động` (Trong cả 3 bài đọc, tiêu đề Mục 2 bắt buộc bắt đầu bằng `## 2. Thế Giới Di Động và ...`)
- **3 Bài học (Giữ nguyên 100% tiêu đề H1):**
  - `# Lesson 1: Kiến trúc Agentic Analytics và các mức độ tự động hóa phân tích dữ liệu.`
    - **Kiến thức chuẩn thống nhất:**
      1. **4 Mức độ tự động hóa phân tích dữ liệu (4 Levels of Analytics Automation):**
         - *Mức 0 - Phân tích thủ công (Manual Analytics):* Con người tự trích xuất, làm sạch, tính toán trên bảng tính và viết báo cáo.
         - *Mức 1 - Phân tích có công cụ hỗ trợ (Tool-assisted BI):* Hệ thống Dashboard tĩnh cập nhật theo lịch cố định, con người tự đọc biểu đồ và tìm nguyên nhân.
         - *Mức 2 - Phân tích hỗ trợ bởi AI (AI-assisted Analytics / Copilot):* AI trả lời từng câu hỏi đơn lẻ hoặc gợi ý công thức khi con người yêu cầu từng bước (phản hồi bị động theo lượt).
         - *Mức 3 - Phân tích tự chủ bằng AI Agent (Agentic Analytics):* AI Agent nhận mục tiêu kinh doanh, tự lập kế hoạch phân tích đa bước, chủ động kích hoạt chuỗi công cụ kiểm tra chất lượng dữ liệu, chạy thống kê, đối chiếu giả thuyết và xuất bản báo cáo có kiểm chứng.
      2. **Kiến trúc 5 tầng của Hệ thống Data Analytics Agent:**
         - Tầng 1: Tiếp nhận & Kết nối dữ liệu (Data Ingestion & Connectors).
         - Tầng 2: Điều phối & Lập kế hoạch phân tích (Analytical Planner & Orchestrator).
         - Tầng 3: Hệ thống Kỹ năng phân tích chuyên biệt (Specialized Analytics Skills: Profiling, Cleaning, EDA, KPI, Diagnostic, Forecasting, Reporting).
         - Tầng 4: Môi trường tính toán số học cô lập (Deterministic Calculation Sandbox - đảm bảo 100% phép tính số học thực thi bằng công cụ tính toán chuẩn xác, không để mô hình ngôn ngữ tự tính nhẩm).
         - Tầng 5: Lớp Kiểm soát, Đối soát & Phê duyệt (Verification Guardrails & Human-in-the-loop).
      3. **3 Cơ chế kiểm soát Data Analytics Agent:** Kiểm soát phạm vi truy cập dữ liệu (Read-only Data Guard), Kiểm soát độ chính xác tính toán (Deterministic Tool Enforcement), Kiểm soát ngưỡng phê duyệt quyết định (Human-in-the-loop Gate).
  - `# Lesson 2: Chuyển đổi Business Questions thành Analytical Tasks.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Khung chuyển đổi B2A (Business-to-Analytical Translation Framework - 4 Bước):**
         - *Bước 1 - Định hình câu hỏi kinh doanh & Mục tiêu quyết định (Business Question & Decision Goal):* Làm rõ câu hỏi quản trị cần trả lời và quyết định nào sẽ được đưa ra.
         - *Bước 2 - Xác định hệ thống chỉ số & Chiều phân tích (Metrics, KPIs & Dimensions):* Chỉ số mục tiêu (Target Metric), chỉ số thành phần (Driver Metrics) và các chiều cắt dữ liệu (Thời gian, Khu vực, Ngành hàng, Kênh bán, Phân khúc khách hàng).
         - *Bước 3 - Lựa chọn phương pháp phân tích (Analytical Method Selection):* Phân tích mô tả (Descriptive), Phân tích chẩn đoán (Diagnostic), Phân tích dự báo (Predictive), hay Phân tích đề xuất (Prescriptive).
         - *Bước 4 - Phân rã thành chuỗi Tác vụ phân tích nguyên tử (Atomic Analytical Tasks):* Mỗi tác vụ có Input rõ ràng, Phương pháp xử lý, Công cụ/Skill tương ứng và Output định lượng kiểm chứng được.
      2. **Công thức chỉ số bán lẻ chuẩn tại Thế Giới Di Động dùng xuyên suốt S01-S02:**
         - `Doanh thu thuần (Net Revenue) = Tổng doanh thu gộp (Gross Sales) - Giá trị chiết khấu (Discount Amount) - Giá trị hàng trả lại (Return Amount)`
         - `Giá trị đơn hàng trung bình (AOV) = Doanh thu thuần (Net Revenue) / Tổng số đơn hàng thành công (Completed Orders)`
         - `Tỷ suất lợi nhuận gộp (Gross Margin %) = [(Doanh thu thuần - Giá vốn hàng bán COGS) / Doanh thu thuần] * 100%`
  - `# Lesson 3: Thiết kế Analytics Workflow và chiến lược phối hợp Skills.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Quy trình phân tích dữ liệu đầu cuối 6 chặng (End-to-End Analytics Workflow):**
         `Data Ingestion -> Data Profiling & Cleaning -> Exploratory Analysis (EDA) -> KPI & Diagnostic Analysis -> Insight Synthesis -> Report Generation`.
      2. **Chiến lược phối hợp các Analytics Skills:** Phân tách vai trò độc lập giữa `data_profiling`, `data_cleaning`, `kpi_calculation`, `diagnostic_analysis`, `report_generation`.
      3. **Thiết kế Quy chuẩn phụ thuộc & Điểm chốt kiểm tra (Dependencies & Validation Checkpoints):**
         - *Input Schema & Pre-conditions:* Điều kiện dữ liệu đầu vào trước khi chạy Skill.
         - *Validation Checkpoint (Chốt kiểm tra):* Kiểm tra tổng đối soát (Control Totals), kiểm tra miền giá trị hợp lệ (Domain Range Check) trước khi bàn giao dữ liệu sang Skill kế tiếp.

### Session 02 (`TH`): `Session 02 - Thực hành xây dựng Data Quality & Preparation Agent`
- **Doanh nghiệp:** `Thế Giới Di Động`
- **Kỹ năng thực hành:** Xây dựng Agent với 3 Skills: `data_profiling`, `data_cleaning`, `data_validation` xử lý dữ liệu bán hàng đa nguồn (`mwg_raw_sales_multi_source.csv`, `mwg_store_master.csv`).
- **Quy tắc nghiệp vụ thống nhất:**
  - *6 Chiều chất lượng dữ liệu (6 Data Quality Dimensions):* Tính đầy đủ (Completeness), Tính duy nhất (Uniqueness), Tính hợp lệ định dạng (Validity), Tính nhất quán (Consistency), Tính chính xác (Accuracy), Tính kịp thời (Timeliness).
  - *Quy tắc xử lý giá trị bất thường (Quarantine Rule):* Agent KHÔNG tự ý xóa bỏ các giao dịch có giá trị cao bất thường (ví dụ đơn hàng B2B mua sỉ thiết bị văn phòng > 200 triệu VNĐ) khi chưa có quy tắc xác nhận; phải tách riêng vào danh sách `Quarantine_Review_Queue` kèm gắn cờ cảnh báo để kiểm tra, chỉ loại bỏ các bản ghi trùng mã giao dịch (`duplicate transaction_id`) hoặc lỗi âm vô lý đã quy định rõ trong từ điển dữ liệu.

### Session 03 (`LT`): `Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent`
- **Doanh nghiệp xuyên suốt:** `Highlands Coffee` (`## 2. Highlands Coffee và ...`)
- **3 Bài học:**
  - `# Lesson 1: Thiết kế EDA Workflow và lựa chọn phương pháp phân tích.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Quy trình 4 giai đoạn EDA trong Agentic Workflow:** (1) Khảo sát cấu trúc & kiểu dữ liệu (Structural & Type Profiling) -> (2) Phân tích đơn biến (Univariate Analysis) -> (3) Phân tích đa biến & mối quan hệ (Bivariate/Multivariate Analysis) -> (4) Tóm tắt phát hiện & Kiểm tra chất lượng EDA (EDA Verification & Summary).
      2. **Ma trận lựa chọn kỹ thuật EDA theo kiểu biến:** Biến định lượng liên tục (Continuous Numerical), Biến định lượng rời rạc (Discrete), Biến phân loại định danh (Nominal Categorical), Biến thứ bậc (Ordinal), Biến thời gian (Temporal).
  - `# Lesson 2: Tích hợp thống kê mô tả và phân tích mối quan hệ giữa các biến.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Bộ chỉ số thống kê mô tả chuẩn:** Trung bình cộng (`Mean`), Trung vị (`Median`), Yếu vị (`Mode`), Độ lệch chuẩn (`Standard Deviation - SD`), Khoảng tứ phân vị (`IQR = Q3 - Q1`), Hệ số biến thiên (`CV = (SD / Mean) * 100%`). Khi phân phối dữ liệu bị lệch mạnh (Skewed Distribution), bắt buộc dùng cặp `Median` và `IQR` thay vì chỉ nhìn `Mean` để tránh bị giá trị ngoại lai làm méo mó nhận định.
      2. **Phân tích tương quan (Correlation Analysis):** Hệ số tương quan tuyến tính Pearson ($r \in [-1, 1]$) cho biến chuẩn và tương quan hạng Spearman cho biến lệch/thứ bậc. Quy ước mức độ tương quan: $|r| < 0.3$ (Yếu), $0.3 \le |r| < 0.7$ (Trung bình), $|r| \ge 0.7$ (Mạnh).
      3. **Nguyên tắc phân biệt Kết quả thống kê (Statistical Fact) và Suy diễn của AI (AI Inference):** Tương quan không đồng nghĩa với nhân quả (Correlation does not imply Causation); cảnh giác với tương quan giả tạo (Spurious Correlation) do biến nhiễu (Confounding Variable - ví dụ nhiệt độ thời tiết mùa hè).
  - `# Lesson 3: Phát triển Analytics Skills cho phát hiện bất thường và hình thành giả thuyết.`
    - **Kiến thức chuẩn thống nhất:**
      1. **3 Phương pháp phát hiện điểm bất thường (Anomaly/Outlier Detection Rules):**
         - *Phương pháp IQR (Interquartile Range):* Điểm ngoại lai khi $X < Q_1 - 1.5 \times IQR$ hoặc $X > Q_3 + 1.5 \times IQR$.
         - *Phương pháp Z-Score:* Điểm ngoại lai khi $|Z| = |(X - \mu) / \sigma| > 3.0$.
         - *Phương pháp Quy tắc nghiệp vụ (Domain Business Rules):* Ví dụ tỷ lệ chiết khấu vượt trần chính sách (> 50%) hoặc thời gian phục vụ đơn hàng tại quầy > 45 phút.
      2. **Cấu trúc Giả thuyết kinh doanh chuẩn (Testable Business Hypothesis):** `Nếu [Nguyên nhân / Biến độc lập X thay đổi], thì [Kết quả / Chỉ số phụ thuộc Y sẽ biến động theo hướng Z], được kiểm chứng bằng [Chỉ số đo lường & Ngưỡng dữ liệu cụ thể]`.

### Session 04 (`TH`): `Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent`
- **Doanh nghiệp:** `Highlands Coffee`
- **Kỹ năng thực hành:** Xây dựng Agent tích hợp `eda_profiling`, `statistical_analysis`, `anomaly_hypothesis_generator` trên bộ dữ liệu cửa hàng, sản phẩm và giao dịch của Highlands Coffee (`highlands_store_daily_metrics.csv`, `highlands_product_mix.csv`).

### Session 05 (`LT`): `Session 05 - Advanced Business Analytics & Diagnostic Reasoning`
- **Doanh nghiệp xuyên suốt:** `Vinamilk` (`## 2. Vinamilk và ...`)
- **3 Bài học:**
  - `# Lesson 1: Thiết kế KPI Framework và phân tích hiệu suất kinh doanh.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Mô hình Cây chỉ số KPI (KPI Driver Tree):** Phân rã từ Mục tiêu chiến lược (North Star Metric) xuống các chỉ số thành phần cấp 1, cấp 2 theo công thức toán học chặt chẽ:
         - `Tổng Doanh Thu = Số lượng Điểm bán hoạt động (Active Outlets) x Số đơn hàng trung bình mỗi điểm bán (Order Frequency) x Giá trị trung bình mỗi đơn hàng (AOV)`
         - `Lợi nhuận gộp (Gross Profit) = Doanh thu thuần (Net Revenue) x Tỷ suất lợi nhuận gộp (Gross Margin %)`
      2. **3 Hệ quy chiếu so sánh hiệu suất chuẩn:** So với kỳ trước (`MoM`, `QoQ`, `YoY`), So với kế hoạch mục tiêu (`Actual vs Target / Budget`), So với chuẩn trung bình ngành hoặc nhóm cửa hàng đối chứng (`Benchmark / Cohort Comparison`).
  - `# Lesson 2: Diagnostic Analytics và phân tích các yếu tố ảnh hưởng.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Quy trình Chẩn đoán 4 bước (4-Step Diagnostic Workflow):** (1) Phát hiện biến động & Tính chênh lệch (Variance Detection: $\Delta = \text{Actual} - \text{Baseline}$, $\% \Delta = (\Delta / \text{Baseline}) \times 100\%$) -> (2) Khoan sâu đa chiều (Multi-dimensional Drill-down theo Khu vực, Kênh phân phối GT/MT, Nhóm sản phẩm) -> (3) Phân rã yếu tố đóng góp (Driver Decomposition: Tác động Sản lượng Volume Effect, Tác động Giá bán Price Effect, Tác động Cơ cấu giỏ hàng Mix Effect) -> (4) Cô lập điểm nghẽn chính yếu (Pareto 80/20 Isolation).
      2. **Công thức đóng góp vào tổng biến động (Contribution to Total Change):**
         `Tỷ trọng đóng góp biến động của nhóm i (%) = (Mức chênh lệch tuyệt đối của nhóm i / Tổng mức chênh lệch tuyệt đối toàn công ty) * 100%`.
  - `# Lesson 3: Phát triển Skills phân tích nguyên nhân và tạo Actionable Insights.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Quy trình kiểm chứng giả thuyết nguyên nhân gốc rễ (Root Cause Elimination Matrix):** Liệt kê các giả thuyết khả dĩ (Giá, Khuyến mãi, Đứt gãy tồn kho OOS, Đối thủ cạnh tranh, Thời tiết/Mùa vụ) -> Đối chiếu từng giả thuyết với bằng chứng dữ liệu định lượng -> Xác nhận (`Confirmed`) hoặc Bác bỏ (`Refuted`).
      2. **Khung cấu trúc 4 thành phần của một Actionable Insight (Khung F-C-A-I):**
         - `Finding (Phát hiện định lượng):` Chuyện gì đã xảy ra, ở đâu, quy mô bao nhiêu?
         - `Cause (Nguyên nhân gốc rễ đã kiểm chứng):` Tại sao nó xảy ra dựa trên bằng chứng số liệu nào?
         - `Action (Hành động cụ thể):` Ai cần làm gì, ở phân khúc/kênh nào, trong thời hạn nào?
         - `Impact (Tác động dự kiến):` Dự kiến cải thiện chỉ số KPI nào với biên độ bao nhiêu?
      3. **Thang đánh giá mức độ tin cậy của nhận định (Insight Confidence Level):** Cao (High: Đủ dữ liệu đa nguồn xác thực, loại trừ được biến nhiễu), Trung bình (Medium: Dữ liệu ủng hộ xu hướng nhưng thiếu 1 chiều kiểm chứng), Thấp (Low: Cỡ mẫu nhỏ hoặc dữ liệu khuyết thiếu).

### Session 06 (`TH`): `Session 06 - Thực hành xây dựng Business Diagnostic Agent`
- **Doanh nghiệp:** `Vinamilk`
- **Kỹ năng thực hành:** Xây dựng Agent với `kpi_variance_analyzer`, `multidimensional_drilldown`, `root_cause_insight_generator` xử lý dữ liệu doanh thu theo vùng, kênh GT/MT và dòng sản phẩm (`vinamilk_regional_channel_sales.csv`, `vinamilk_supply_promo_factors.csv`).

### Session 07 (`LT`): `Session 07 - Advanced Data Integration & Agentic Workflow`
- **Doanh nghiệp xuyên suốt:** `Giao Hàng Tiết Kiệm` (`## 2. Giao Hàng Tiết Kiệm và ...`)
- **3 Bài học:**
  - `# Lesson 1: Thiết kế Data Ingestion Workflow và tích hợp dữ liệu đa nguồn.`
    - **Kiến thức chuẩn thống nhất:**
      1. **3 Nhóm nguồn dữ liệu doanh nghiệp:** Tệp dữ liệu phẳng (Flat Files: CSV, Excel, Parquet), Cơ sở dữ liệu quan hệ (Relational Databases: SQL), Giao diện lập trình ứng dụng (REST APIs / Webhooks).
      2. **Quy trình 4 bước Hợp nhất dữ liệu đa nguồn (Data Ingestion & Consolidation Workflow):** Thu thập (Extract/Ingest) -> Ánh xạ cấu trúc & Chuẩn hóa khóa liên kết (Schema Mapping & Key Normalization) -> Kết nối bảng dữ liệu (Data Joining: Inner, Left, Full Outer Join) -> Đối soát tính toàn vẹn sau tích hợp (Post-join Integrity Reconciliation).
      3. **Kiểm tra toàn vẹn tham chiếu & Chống nhân bản bản ghi (Fan-out / Chasm Trap Prevention):** Đảm bảo số dòng và tổng giá trị tiền tệ không bị nhân đôi sai lệch khi kết nối bảng 1-nhiều (`One-to-Many Join`).
  - `# Lesson 2: Kết hợp MCP, Tools và Skills trong quy trình phân tích dữ liệu.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Mô hình phối hợp 3 lớp MCP – Tools – Skills trong Data Analytics:**
         - `MCP Connectors:` Cung cấp kết nối chuẩn hóa, an toàn tới các nguồn dữ liệu và hệ thống ngoài (Database, ERP, Cloud Storage).
         - `Deterministic Tools (Scripts):` Thực hiện truy vấn lọc, kết nối bảng dữ liệu lớn và tính toán tổng hợp ngoài bộ nhớ ngữ cảnh của mô hình ngôn ngữ.
         - `Analytics Skills:` Định nghĩa quy trình nghiệp vụ, quy tắc ánh xạ bảng và tiêu chuẩn kiểm tra chất lượng.
      2. **Chiến lược chống quá tải bộ nhớ thông tin (Context Offloading Strategy):** Tuyệt đối không nạp trực tiếp hàng chục nghìn dòng dữ liệu thô vào cửa sổ hội thoại của AI Agent; Agent chỉ đọc cấu trúc bảng (Schema), mẫu dữ liệu (Sample 5-10 dòng) và kết quả tổng hợp đã được công cụ xử lý.
  - `# Lesson 3: Xây dựng cơ chế kiểm soát, xử lý lỗi và tự động hóa Data Pipeline.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Tính chất Chạy lại an toàn (Idempotency):** Chạy lại quy trình tích hợp dữ liệu nhiều lần trên cùng một lô dữ liệu đầu vào phải cho ra đúng một kết quả duy nhất, không làm trùng lặp bản ghi.
      2. **Cơ chế Xử lý lỗi 3 tầng (3-Tier Error Handling):**
         - *Lỗi kết nối tạm thời (Transient Network/Timeout Error):* Tự động thử lại theo chu kỳ tăng dần (Retry with Backoff, tối đa 3 lần).
         - *Lỗi dữ liệu vi phạm quy tắc ở một số bản ghi (Record-level Data Error):* Cô lập bản ghi lỗi vào `Quarantine Log` và tiếp tục xử lý phần dữ liệu hợp lệ.
         - *Lỗi cấu trúc nghiêm trọng (Schema Drift / Critical Failure):* Dừng đường ống tại chốt kiểm tra (`Circuit Breaker`), bảo toàn dữ liệu đích cũ và gửi cảnh báo cho con người kiểm duyệt (`Human-in-the-loop Alert`).

### Session 08 (`KT`): `Session 08 - Kiểm tra giữa môn – Advanced Data Agent`
- **Doanh nghiệp:** `FPT Retail` (Hệ thống FPT Shop & Dược phẩm Long Châu)
- **Nội dung kiểm tra giữa môn:** Thực hành tổng hợp từ Session 01 đến Session 07: Làm sạch & kiểm định chất lượng dữ liệu (`Data Quality`), Phân tích khám phá & thống kê (`EDA & Outlier`), Tính toán hệ thống chỉ số `KPI` và Chẩn đoán nguyên nhân gốc rễ (`Diagnostic Analytics & Actionable Insights`) trên bộ dữ liệu chưa xử lý của FPT Retail (`fpt_retail_midterm_raw_orders.csv`, `fpt_retail_store_inventory.csv`).

### Session 09 (`TH`): `Session 09 - Thực hành xây dựng Automated Data Pipeline Agent`
- **Doanh nghiệp:** `Giao Hàng Tiết Kiệm`
- **Kỹ năng thực hành:** Xây dựng Automated Data Pipeline Agent hợp nhất 3 nguồn dữ liệu (`ghtk_b2b_merchants.csv`, `ghtk_shipment_orders_batch1.csv`, `ghtk_cod_reconciliation_batch2.csv`) với Schema Mapping, Validation Checkpoints, Logging, Quarantine Queue và kiểm thử chạy lại (Idempotent Re-run).

### Session 10 (`LT`): `Session 10 - Tư duy xây dựng Predictive & Decision Support Agent`
- **Doanh nghiệp xuyên suốt:** `WinCommerce` (`## 2. WinCommerce và ...`)
- **3 Bài học:**
  - `# Lesson 1: Thiết kế Predictive Analytics Workflow và lựa chọn phương pháp dự báo.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Quy trình 5 bước Dự báo kinh doanh bằng AI Agent:** (1) Xác định mục tiêu dự báo, khung thời gian (Forecast Horizon) và độ chi tiết (Granularity) -> (2) Chuẩn bị chuỗi thời gian & Xử lý thiếu hụt/ngoại lai -> (3) Phân rã thành phần chuỗi thời gian (Trend - Xu hướng, Seasonality - Mùa vụ, Residual - Nhiễu) -> (4) Lựa chọn và chạy công cụ dự báo -> (5) Kiểm định sai số trên tập kiểm thử (Backtesting / Hold-out Validation).
      2. **3 Kỹ thuật dự báo nền tảng trong kinh doanh:**
         - *Trung bình trượt & Trung bình trượt có trọng số (Simple / Weighted Moving Average - SMA/WMA):* Phù hợp dữ liệu ổn định, ngắn hạn, ít xu hướng dốc.
         - *Làm trơn hàm mũ & Phân tích chuỗi thời gian có mùa vụ (Exponential Smoothing / Seasonal Index):* Phù hợp bán lẻ có chu kỳ tuần/tháng/lễ Tết.
         - *Hồi quy tuyến tính (Linear Regression):* Phù hợp khi cần lượng hóa tác động của các biến giải thích (ngân sách khuyến mãi, mức giảm giá, lưu lượng khách) lên doanh số.
  - `# Lesson 2: Phân tích kịch bản và mô phỏng các quyết định kinh doanh.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Phân tích What-if (Độ nhạy tham số) và Xây dựng 3 Kịch bản kinh doanh chuẩn:**
         - *Kịch bản Cơ sở (Baseline Scenario):* Giữ nguyên các điều kiện vận hành và xu hướng hiện tại.
         - *Kịch bản Khả quan (Optimistic / Growth Scenario):* Nhu cầu thị trường tăng kết hợp chiến dịch kích cầu thành công.
         - *Kịch bản Thận trọng / Bất lợi (Conservative / Downside Scenario):* Sức mua suy giảm, chi phí đầu vào tăng hoặc đứt gãy nguồn cung.
      2. **Kiểm tra giả định và giới hạn dự báo (Assumption & Boundary Validation):** Mọi kịch bản phải nêu rõ giả định định lượng (ví dụ: hệ số co giãn cầu theo giá, giới hạn công suất kho tối đa) để tránh dự báo vượt quá năng lực cung ứng thực tế.
  - `# Lesson 3: Thiết kế Decision Support Skills và đánh giá chất lượng dự báo.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Bộ 3 chỉ số đo lường sai số dự báo chuẩn (Forecast Accuracy Metrics):**
         - `MAE (Mean Absolute Error - Sai số tuyệt đối trung bình) = (1/n) * Σ |Actual_t - Forecast_t|` (Đơn vị tính giống dữ liệu gốc, dễ giải thích quy mô lệch trung bình).
         - `RMSE (Root Mean Squared Error - Căn bậc hai sai số bình phương trung bình) = sqrt( (1/n) * Σ (Actual_t - Forecast_t)^2 )` (Phạt nặng các kỳ có sai số đột biến lớn).
         - `MAPE (Mean Absolute Percentage Error - Sai số phần trăm tuyệt đối trung bình) = (100% / n) * Σ (|Actual_t - Forecast_t| / Actual_t)` (So sánh độ chính xác không phụ thuộc quy mô đơn vị; lưu ý không dùng khi `Actual_t = 0`).
         - **Quy tắc Đối chiếu chuẩn cơ sở (Naive Baseline Comparison):** Mô hình dự báo chỉ được chấp nhận khi có sai số (MAE/MAPE) thấp hơn phương pháp dự báo ngây thơ (`Naive Forecast`: lấy nguyên giá trị kỳ liền trước làm dự báo kỳ sau).
      2. **Ma trận Hỗ trợ Ra quyết định (Decision Trade-off Matrix):** Chuyển hóa kết quả dự báo thành bảng đối chiếu các phương án hành động theo: Lợi ích kỳ vọng (Expected Value/Profit), Chi phí thực thi, Rủi ro tồn đọng (Overstock Cost vs Stockout Cost) và Khuyến nghị tối ưu.

### Session 11 (`TH`): `Session 11 - Thực hành xây dựng Predictive Analytics Agent`
- **Doanh nghiệp:** `WinCommerce`
- **Kỹ năng thực hành:** Xây dựng Predictive Analytics Agent với `time_series_forecaster`, `forecast_error_evaluator`, `what_if_scenario_simulator` trên bộ dữ liệu chuỗi thời gian doanh thu và nhu cầu hàng tiêu dùng nhanh tại WinMart (`wincommerce_weekly_demand_history.csv`, `wincommerce_promo_cost_parameters.csv`).

### Session 12 (`LT`): `Session 12 - Advanced Reporting & Decision Intelligence`
- **Doanh nghiệp xuyên suốt:** `PNJ` (`## 2. PNJ và ...`)
- **3 Bài học:**
  - `# Lesson 1: Thiết kế Automated BI Reporting Workflow.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Hệ thống Báo cáo Quản trị 3 cấp độ (3-Tier Management Reporting Architecture):**
         - *Báo cáo Vận hành (Operational Report):* Dành cho Cửa hàng trưởng/Trưởng ca; tần suất hàng ngày/theo giờ; chi tiết từng mã hàng, tồn kho quầy kệ, đơn hàng lỗi để xử lý tức thời.
         - *Báo cáo Chiến thuật (Tactical Report):* Dành cho Giám đốc Vùng/Trưởng phòng ngành hàng; tần suất hàng tuần/tháng; tập trung vào hiệu suất KPI theo vùng, phân tích chênh lệch kế hoạch (Variance) và điều chỉnh phân bổ nguồn lực ngắn hạn.
         - *Báo cáo Chiến lược (Strategic / Executive Report):* Dành cho Ban Tổng Giám đốc/HĐQT; tần suất hàng tháng/quý; tổng hợp sức khỏe tài chính toàn diện, xu hướng thị phần, dự báo kịch bản và quyết sách đầu tư dài hạn.
      2. **Quy trình 4 bước Tự động hóa Báo cáo BI (Automated BI Reporting Workflow):** Đồng bộ & Kiểm định dữ liệu nguồn -> Tính toán & Chuẩn hóa bảng chỉ số -> Tổng hợp nhận định & Thiết kế bố cục trực quan (Dashboard/Report Layout) -> Kiểm chứng chéo tự động & Phát hành theo phân quyền.
  - `# Lesson 2: Data Storytelling và Insight-driven Decision Making.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Nguyên lý Kim tự tháp Minto (Minto Pyramid Principle) trong Báo cáo điều hành:** Đưa kết luận và khuyến nghị cốt lõi lên đầu tiên (`Answer First / Executive Summary`), tiếp theo là 3-4 luận điểm chính (Key Arguments), và dưới cùng là hệ thống số liệu, bảng biểu chứng minh (Supporting Data Evidence).
      2. **Cấu trúc Kể chuyện bằng dữ liệu 4 nhịp (4-Arc Data Storytelling):**
         - *Bối cảnh & Mục tiêu (Context & Target):* Điểm xuất phát và mục tiêu kinh doanh kỳ vọng.
         - *Biến cố / Xung đột số liệu (Data Tension / Anomaly):* Khoảng cách chênh lệch hoặc rủi ro phát lộ từ dữ liệu.
         - *Nguyên nhân gốc rễ (Root Cause Evidence):* Minh chứng định lượng lý giải tại sao biến cố xảy ra.
         - *Quyết sách & Lộ trình hành động (Decision & Action Plan):* Phương án giải quyết kèm tác động tài chính định lượng.
  - `# Lesson 3: Đánh giá, giám sát và tối ưu hệ thống Data Analytics Agent.`
    - **Kiến thức chuẩn thống nhất:**
      1. **Khung đánh giá chất lượng 3 trụ cột cho Data Analytics Agent (3D Evaluation Framework):**
         - *Data Accuracy (Độ chính xác số liệu - Yêu cầu 100%):* Khớp tuyệt đối với kết quả tính toán độc lập trên tập dữ liệu chuẩn (Golden Dataset), 0% số liệu tự bịa đặt.
         - *Insight Quality (Chất lượng nhận định):* Đúng nguyên nhân gốc rễ, không nhầm lẫn tương quan với nhân quả, có gắn kèm bằng chứng số liệu và đề xuất khả thi.
         - *Workflow Reliability (Độ tin cậy vận hành):* Tỷ lệ hoàn thành quy trình không lỗi, kích hoạt đúng thứ tự Skills/Tools, xử lý an toàn khi dữ liệu đầu vào bất thường.
      2. **Bộ kịch bản kiểm thử chuẩn (Analytics Agent Test Suite):** Kiểm thử dữ liệu chuẩn (Golden Path Test), Kiểm thử dữ liệu biên/khuyết thiếu (Edge-case & Dirty Data Test), Kiểm thử chống suy diễn sai lệch (Anti-Hallucination & Spurious Correlation Trap Test).
      3. **Tối ưu hóa hiệu suất, chi phí & Cơ chế Human-in-the-loop:** Nén gọn dữ liệu trung gian, tái sử dụng kết quả tính toán (Caching), và đặt cổng phê duyệt của con người ở các báo cáo cấp chiến lược hoặc quyết định điều chỉnh ngân sách/giá bán.

### Session 13 (`TH`): `Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent`
- **Doanh nghiệp:** `PNJ`
- **Kỹ năng thực hành:** Xây dựng Autonomous BI Agent tự động hóa quy trình từ Data Cleaning -> KPI Calculation -> Diagnostic Analysis -> Dashboard/Report Generation -> Executive Summary (theo nguyên lý Minto) trên bộ dữ liệu kinh doanh trang sức PNJ (`pnj_retail_transactions_update.csv`, `pnj_branch_targets_costs.csv`).

### Session 14 (`TH`): `Session 14 - Thực hành phát triển Advanced Data Analytics Agent MVP`
- **Doanh nghiệp:** `Viettel Post` (Hoặc 5 chủ đề tự chọn có bộ dữ liệu chuẩn đi kèm: Sales Analytics, Customer Analytics, Marketing Analytics, Inventory Analytics, Financial Analytics).
- **Kỹ năng thực hành:** Thiết kế kiến trúc đầu cuối, xây dựng tối thiểu 4 Analytics Skills hoàn chỉnh, tích hợp quy trình kiểm định chất lượng và chuẩn bị sản phẩm MVP.

### Session 15 (`TH`): `Session 15 - Thực hành tổng hợp`
- **Doanh nghiệp:** `Tập đoàn Masan` (Bộ dữ liệu kiểm thử tổng hợp cuối môn `masan_capstone_stress_test_sales.csv`, `masan_capstone_inventory_finance.csv`).
- **Kỹ năng thực hành:** Demo trực tiếp hệ thống Data Analytics Agent đầu cuối, chạy kiểm thử áp lực (Stress Test) với dữ liệu thực chiến, xuất bản báo cáo quản trị và bảo vệ trước hội đồng phản biện.

---

## 4. QUY CHUẨN KỸ THUẬT CHO TỪNG LOẠI FILE HỌC LIỆU

### 4.1. Bài đọc (`DA301_S[XX]_L[01-03]_Reading.md`) — Chỉ có ở 6 buổi LT (`S01, S03, S05, S07, S10, S12`)
- **Đúng 7 mục H2 (Cấu trúc 7 phần chuẩn K25 như AI301):**
  - `# Lesson X: [Tên bài chính xác 100% theo PM]`
  - `## 1. Mục tiêu bài học` (Dùng thẻ `<div style="background: linear-gradient(135deg, #EFF6FF 0%, #F8FAFC 100%); ...">` chứa 3 mục tiêu cụ thể).
  - `## 2. [Tên Doanh Nghiệp] và [Bối cảnh thách thức dữ liệu cụ thể]` (Bắt buộc dùng chung 1 doanh nghiệp xuyên suốt 3 Lesson của cùng Session; KHÔNG có tiền tố "Tình huống dẫn nhập:" hay "Case Study:").
  - `## 3. [Tên Khung Lý Thuyết Cốt Lõi & Quy Trình Chung]`
    - Mở đầu bằng 2 đoạn văn xuôi thuần túy (prose) nêu rõ áp lực tác nghiệp nếu thiếu phương pháp này và hậu quả kinh doanh.
    - Chia thành các tiểu mục `### 3.1...`, `### 3.2...`, `### 3.3...` trình bày sâu sắc toàn bộ nội dung trong cột `Bài tập/Hoạt động` của PM, có bảng Markdown đối chiếu và thẻ HTML Grid cân đối (không dùng emoji!).
  - `## 4. [Tên bài toán giải quyết tại Doanh nghiệp]` (KHÔNG có tiền tố "Ứng dụng giải quyết bài toán:"):
    - `### 4.1. Bài toán kinh doanh và dữ liệu thực tế`
    - `### 4.2. Quy trình phân tích và phối hợp Skills của AI Agent`
    - `### 4.3. Kết quả đầu ra & Quyết định quản trị`
  - `## 5. Lưu ý` (Tiêu đề duy nhất là `## 5. Lưu ý`, chứa Hộp Đỏ `#FEF2F2` Cảnh báo rủi ro và Hộp Xanh `#F0FDF4` Định hướng giải pháp).
  - `## 6. Tổng kết` (Bảng HTML tổng kết đối chiếu hoặc lưới thẻ cân đối 2x2).
  - `## 7. Tài liệu tham khảo` (3 nguồn tài liệu học thuật chuẩn APA có `(YYYY)` như Davenport, Provost & Fawcett, Kimball, Russell & Norvig, Minto, Few, Hyndman & Athanasopoulos...).

### 4.2. Câu hỏi tự luận (`DA301_S[XX]_L[01-03]_Essay.md`) — Chỉ có ở 6 buổi LT
- 100% Pure Markdown (KHÔNG thẻ HTML, KHÔNG code block ` ``` `).
- Đúng 3 câu hỏi mức Nhớ (Bloom 1) bám sát lý thuyết Mục 3 của bài đọc:
  ```markdown
  # Lesson X: [Tên bài chính xác 100% theo PM]

  ### Câu 1: Câu hỏi ôn tập kiến thức
  **Câu hỏi:** [Nội dung câu hỏi]

  **Câu trả lời:**
  [Nội dung câu trả lời chi tiết, chuẩn xác]

  ### Câu 2: Câu hỏi ôn tập kiến thức
  ...
  ### Câu 3: Câu hỏi ôn tập kiến thức
  ...
  ```

### 4.3. Bài thực hành tại lớp (`DA301_S[XX]_Practical_Lab.md`) & `datasets/` — Có ở cả 15 Sessions
- Không dùng các dòng tiêu đề kiểu `## (4 TASKS BẮT BUỘC)` hay `### (15 phút - 2.5 Điểm)`.
- Cấu trúc rõ ràng:
  - `## 1. Thông tin chung` (45 phút cho buổi LT, 180 phút cho buổi TH/KT, công cụ Google Antigravity).
  - `## 2. Bối cảnh nghiệp vụ` (Đặt sinh viên vào vai trò Chuyên viên Phân tích Dữ liệu / Kiến trúc sư Data Agent tại doanh nghiệp của Session).
  - `## 3. Mục tiêu thực hành & Yêu cầu sản phẩm bàn giao` (Yêu cầu sinh viên cấu hình AI Agent trên Google Antigravity và nộp tệp Báo cáo phân tích do AI Agent xuất ra + tệp thiết kế Agent/Skills).
  - `## 4. Dữ liệu đầu vào` (Trỏ trực tiếp tới các tệp CSV trong `datasets/` và `datasets/DATA_DICTIONARY.md`).
  - `## 5. Hướng dẫn thực hành chi tiết` (Các bước thiết lập Agent, xây dựng Skills, viết kịch bản Prompt điều phối và kiểm chứng số liệu; **KHÔNG cho sẵn đáp án số liệu cuối cùng để sinh viên phải tự vận hành Agent phân tích**).
  - `## 6. Sản phẩm Bàn giao`
  - `## 7. Tiêu chí đánh giá sản phẩm (Rubric)` (Danh sách gạch đầu dòng thang điểm 10.0, kèm dòng `*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*` ở cuối file).
- Thư mục `datasets/` của mỗi Session bắt buộc có `DATA_DICTIONARY.md` (giải thích schema, quy tắc nghiệp vụ, công thức KPI) và ít nhất 1-2 tệp `.csv` dữ liệu thực tế (từ 30 đến 60 dòng dữ liệu chuẩn xác, có cài cắm đúng các mẫu dữ liệu khuyết, trùng lặp, ngoại lai hoặc biến động doanh thu để sinh viên thực hành).

### 4.4. Bài tập về nhà (`BTVN/DA301_S[XX]_BTVN_M[1-5]_BT1.md`) — 5 file/Session x 15 Sessions = 75 files
- Tiêu đề H1: `# Bài tập về nhà: [Tên bài tập viết hoa chữ cái đầu, không capslock toàn bộ]`
- Đúng 7 phần bắt buộc:
  1. `## 1. Thông tin bài tập` (Mã bài tập, Học phần, Session, Mức độ M1..M5, Thời gian làm bài dự kiến: 30-60 phút [tuyệt đối <= 60 phút], Hình thức: Cá nhân).
  2. `## 2. Bối cảnh` (Doanh nghiệp thực tế đồng bộ với Session).
  3. `## 3. Tình huống` (Vai trò cụ thể, vấn đề phân tích dữ liệu cần giải quyết).
  4. `## 4. Dữ liệu / Thông tin đầu vào` (Cung cấp bảng số liệu tóm tắt / thông số đầu vào rõ ràng để sinh viên có đủ dữ liệu làm bài mà không bị thiếu dữ kiện, kèm dòng `*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*`).
  5. `## 5. Nhiệm vụ thực hành` (M1-M2: 3 nhiệm vụ; M3-M5: 4 nhiệm vụ chuyên sâu; yêu cầu thiết kế/vận hành AI Agent trên Google Antigravity để phân tích dữ liệu và đề xuất quyết định, KHÔNG cho sẵn đáp án).
  6. `## 6. Yêu cầu sản phẩm đầu ra` (Định dạng `.md`, dung lượng 400-700 từ).
  7. `## 7. Tiêu chí đánh giá sản phẩm (Rubric)` (**BẮT BUỘC 100% DẠNG BULLET LIST, TUYỆT ĐỐI CẤM DÙNG BẢNG MARKDOWN TABLE `|---|` TRONG MỤC 7**).

### 4.5. Trắc nghiệm QLĐT (`DA301_S[XX]_L[01-03]_Quiz.xlsx` & `DA301_S[XX]_Entrance_Quiz.xlsx`)
- Định dạng 4 cột dọc QLĐT trên `Sheet1`: `['questionName', 'point', 'answerName', 'isCorrect']`.
- Lesson Quiz: 5 câu/file, `point = 20` (21 dòng cả header).
- Entrance Quiz: 15 câu/file, `point = 10` (61 dòng cả header).
- Ràng buộc sống còn:
  - Tỷ lệ độ dài 4 phương án trong mỗi câu: `max(len) / min(len) <= 1.28` (nghiêm ngặt `<= 1.35`).
  - Không có phương án nào chứa gợi ý tiếng Anh đơn lẻ trong ngoặc đơn `(English)` (Tốt nhất: viết thuần tiếng Việt tự nhiên hoặc nếu có thuật ngữ thì cả 4 phương án đều đồng nhất).
  - Vị trí đáp án đúng (`TRUE`) xáo trộn cân bằng (~25% mỗi vị trí A, B, C, D), không có 3 câu liên tiếp trùng vị trí.
  - Phương án đúng KHÔNG luôn là phương án dài nhất (cân bằng thứ hạng độ dài của phương án đúng ở cả 4 hạng 1, 2, 3, 4).

### 4.6. Trắc nghiệm Cuối giờ (`DA301_S[XX]_Exit_Quiz.xlsx`) — Ngân hàng 45 câu/Session x 15 Sessions
- Định dạng **12 cột phẳng** trên sheet `Quiz_CuoiGio`:
  `['question_content', 'answer_1', 'explanation_answer_1', 'answer_2', 'explanation_answer_2', 'answer_3', 'explanation_answer_3', 'answer_4', 'explanation_answer_4', 'isCorrect', 'difficulty', 'category']`
- Đúng **45 câu hỏi** mỗi file (46 dòng cả header):
  - Câu 1–18 (18 câu): `difficulty = 6` (Vận dụng vào tình huống doanh nghiệp thực tế).
  - Câu 19–33 (15 câu): `difficulty = 10` (Phân tích lỗi dữ liệu / Chẩn đoán nguyên nhân / Kiểm chứng thống kê).
  - Câu 34–45 (12 câu): `difficulty = 11` (Thiết kế kiến trúc / Tối ưu hóa quy trình Agent / Ra quyết định theo kịch bản).
- `category = 'BÀI MỚI'`.
- `isCorrect` là số nguyên `1`, `2`, `3`, hoặc `4`, phân bổ cân bằng (mỗi vị trí 11–12 câu trong 45 câu), không quá 2 câu liên tiếp trùng vị trí.
- Giải thích đáp án đúng bắt đầu bằng `Đúng. Vì ...`, giải thích 3 đáp án sai bắt đầu bằng `Sai. Vì ...` (tuyệt đối không có tiền tố kép `Sai. Đúng.` hay `Đúng. Sai.`).
- Tỷ lệ độ dài 4 phương án trả lời `max(len) / min(len) <= 1.28` (nghiêm ngặt `<= 1.35`), và phương án đúng không luôn là phương án dài nhất.


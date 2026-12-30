# DA301_S13: Bài tập thực hành trên lớp - Xây dựng Autonomous Business Intelligence Agent Tự động Tổng hợp Dashboard và Báo cáo Điều hành tại Tập đoàn DOJI

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent
- **Thời lượng:** 180 phút thực hành tại phòng máy
- **Doanh nghiệp ứng dụng:** Tập đoàn Vàng bạc Đá quý DOJI (DOJI Gold & Gems Group)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Tập đoàn Vàng bạc Đá quý DOJI là một trong những tập đoàn kinh tế tư nhân lớn nhất Việt Nam với hệ thống trung tâm kim hoàn, vàng miếng và trang sức cao cấp. Mỗi sáng thứ Hai, Ban Lãnh đạo Tập đoàn DOJI tổ chức cuộc họp giao ban điều hành với các Giám đốc Vùng và Trưởng khối kinh doanh. Để chuẩn bị cho cuộc họp, bộ phận DA phải thức trắng đêm Chủ Nhật để thu thập tệp dữ liệu giao dịch từ hơn 200 trung tâm kim hoàn, tổng hợp các chỉ số KPI, vẽ biểu đồ so sánh Kế hoạch vs Thực tế và viết báo cáo tóm tắt tình hình kinh doanh. Quy trình thủ công này vừa tốn kém nguồn lực, vừa dễ nhầm lẫn số liệu doanh thu vàng miếng và trang sức cưới. Trong buổi thực hành này, sinh viên đóng vai trò Chuyên viên Phân tích BI Cao cấp (Senior BI Analyst), trực tiếp cấu hình AI Agent tự động hóa toàn diện: Tiếp nhận tệp giao dịch mới nhất, tính toán các chỉ số KPI hiệu suất theo chi nhánh, tạo lập Dashboard quản trị động 3 cấp độ, soạn thảo Báo cáo Tóm tắt Điều hành theo cấu trúc Minto và thực hiện vai trò Người phê duyệt độc lập (Human Gatekeeper) trước khi xuất bản.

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
Bộ dữ liệu thực hành đã được chuẩn hóa đồng bộ trên Google Drive và Google Sheets để sinh viên tải về thực thi trực tiếp trong Python Sandbox:
- **Thư mục Dataset Google Drive (Session 13):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1bX7dLGbm2at3jszC8I61l9gIj4aOc17R)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`doji_store_transactions.csv`** *(450 dòng, 19 cột)*: Giao dịch bán lẻ tại 30 trung tâm kim hoàn DOJI trên 3 miền (`North`, `Central`, `South`) thuộc 4 dòng hàng (`Vang 24K`, `Trang suc Kim cuong`, `Trang suc Cuoi Wedding Land`, `Dong ho Cao cap`) gồm doanh thu (`Transaction_Value`), giá vốn (`COGS_VND`), lợi nhuận gộp (`Gross_Profit`) và điểm hài lòng (`Satisfaction_Score`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/14GDHCATlnB5gFQORCTzn04Oo-j7KKIpRJkQDDlQYPhc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1wgINF1aZ6kWHodw5dWUn1wrk7Nv5LoC2/view)
  - **`doji_regional_target.csv`** *(30 dòng, 11 cột)*: Bảng chỉ tiêu kế hoạch tháng của 30 trung tâm DOJI gồm `Monthly_Target_VND`, biên lợi nhuận mục tiêu (`Target_Gross_Margin_Pct`), diện tích quầy kệ (`Store_Area_Sqm`) và chi phí mặt bằng/nhân sự — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1wrGZ4QkbJGd1tp3-CM3siYRQC91reecWfHFvu5v7HHw/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/12YovLzbUecnkr0TKAgvWLvmXSYJm2U67/view)
  - **`doji_branch_scorecard.csv`** *(30 dòng, 9 cột)*: Thẻ điểm đối chiếu tỷ lệ hoàn thành kế hoạch (`Achievement_Pct`) và tỷ lệ OPEX/Doanh thu theo từng chi nhánh DOJI — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/12nYJ1qzxQlmCtJd38V3S7KsDNKMsw9asyAjcjHah5dU/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1H-ZR-x4G0NfJIbl6BX-zUmZZr73OKd9Y/view)
- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**
  - **`pnj_retail_transactions_update.csv`** *(60 dòng, 9 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Q5lwEZXN_G10xlYPX343jsnxY3FEsEOi45IkkCGpZOo/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1lOktrA4bIyUYGWK4PTfgpGuwDT3dAutR/view)
  - **`pnj_branch_targets_costs.csv`** *(30 dòng, 5 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1P8RJebvt9gJahAorlRzN3RIQeZJ9Q4DosTtEg8o2EZI/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/144VDhEjbJoZjBCzH3X2VQkwk08b4ZraZ/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1rMM-fyT4zPELbXZR5hJFQdrGmsxw19WR/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S13_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/1Fjib8FvOC92VKffTJ5CXjSiyOFPacuP3/view)

#### Bảng 4.1: Trích xuất mẫu `doji_store_transactions.csv` (5/450 dòng đầu)
| Transaction_ID | Branch_ID | Branch_Name | Region | Product_Line | Gold_Type | Customer_Segment | Quantity_Pieces |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DOJI_TX_50001 | DOJI_BR_002 | Trung tam Vang bac Trang suc DOJI 2 | Central | Dong ho Cao cap | Luxury_Watch | Walk_In_Retail | 1 |
| DOJI_TX_50002 | DOJI_BR_003 | Trung tam Vang bac Trang suc DOJI 3 | South | Trang suc Kim cuong | Diamond_18K | Wedding_Couple | 2 |
| DOJI_TX_50003 | DOJI_BR_004 | Trung tam Vang bac Trang suc DOJI 4 | South | Trang suc Cuoi Wedding Land | Gold_18K | Wedding_Couple | 1 |
| DOJI_TX_50004 | DOJI_BR_005 | Trung tam Vang bac Trang suc DOJI 5 | South | Vang 24K | Au_9999 | Wedding_Couple | 1 |
| DOJI_TX_50005 | DOJI_BR_006 | Trung tam Vang bac Trang suc DOJI 6 | North | Dong ho Cao cap | Luxury_Watch | Wedding_Couple | 1 |

#### Bảng 4.2: Trích xuất mẫu `doji_regional_target.csv` (5/30 dòng đầu)
| Branch_ID | Branch_Name | Region | Province | Store_Tier | Monthly_Target_VND | Monthly_Rent_VND | Staff_Count |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DOJI_BR_001 | Trung tam Vang bac Trang suc DOJI 1 | North | Ha Noi | Flagship_Tower | 3,756,000,000 | 170,871,489 | 32 |
| DOJI_BR_002 | Trung tam Vang bac Trang suc DOJI 2 | Central | Hai Phong | Flagship_Tower | 1,965,000,000 | 122,526,049 | 39 |
| DOJI_BR_003 | Trung tam Vang bac Trang suc DOJI 3 | South | Da Nang | Flagship_Tower | 4,575,000,000 | 339,378,767 | 32 |
| DOJI_BR_004 | Trung tam Vang bac Trang suc DOJI 4 | South | Hue | Flagship_Tower | 2,116,000,000 | 341,560,582 | 34 |
| DOJI_BR_005 | Trung tam Vang bac Trang suc DOJI 5 | South | TP Ho Chi Minh | Flagship_Tower | 2,311,000,000 | 239,016,542 | 23 |

#### Bảng 4.3: Trích xuất mẫu `doji_branch_scorecard.csv` (5/30 dòng đầu)
| Branch_ID | Branch_Name | Region | Target_Revenue_VND | Actual_Revenue_VND | Achievement_Pct | Operating_Expenses_VND | OPEX_to_Revenue_Pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DOJI_BR_001 | Trung tam Vang bac Trang suc DOJI 1 | North | 3,756,000,000 | 1,158,400,000 | 30.84 | 677,589,361 | 58.49 |
| DOJI_BR_002 | Trung tam Vang bac Trang suc DOJI 2 | Central | 1,965,000,000 | 1,187,600,000 | 60.44 | 718,657,561 | 60.51 |
| DOJI_BR_003 | Trung tam Vang bac Trang suc DOJI 3 | South | 4,575,000,000 | 1,232,900,000 | 26.95 | 888,223,458 | 72.04 |
| DOJI_BR_004 | Trung tam Vang bac Trang suc DOJI 4 | South | 2,116,000,000 | 1,053,900,000 | 49.81 | 919,950,727 | 87.29 |
| DOJI_BR_005 | Trung tam Vang bac Trang suc DOJI 5 | South | 2,311,000,000 | 1,831,100,000 | 79.23 | 632,270,677 | 34.53 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `doji_store_transactions.csv` (450 giao dịch) & `doji_regional_target.csv` (30 chi nhánh):**
  - Tổng Doanh thu thực tế toàn chuỗi (`SUM(Transaction_Value)`): **37,754,800,000 VNĐ**
  - Tổng Chỉ tiêu doanh thu kế hoạch (`SUM(Monthly_Target_VND)`): **40,080,000,000 VNĐ** *(Tỷ lệ hoàn thành kế hoạch toàn chuỗi = **94.2%**)*
  - Tổng Lợi nhuận gộp toàn chuỗi (`SUM(Gross_Profit)`): **6,153,280,130 VNĐ**
  - Biên lợi nhuận gộp bình quân gia quyền: **16.30%**
  - Điểm hài lòng trung bình (`MEAN(Satisfaction_Score)`): **4.40 / 5.0**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Tính toán Hệ thống Chỉ số Hiệu suất & Phân tích Đóng góp Ngành hàng (KPI Aggregation)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Khảo sát tệp dữ liệu `doji_store_transactions.csv` và `doji_regional_target.csv`. Sinh viên thực hiện tính toán số học các chỉ số kinh doanh cốt lõi của DOJI: - Doanh thu thuần và Lợi nhuận gộp toàn chuỗi. - Tỷ lệ hoàn thành kế hoạch doanh thu (% Target Achieved = Actual / Target) của từng trung tâm kim hoàn:   Lập bảng xếp hạng Top 3 trung tâm xuất sắc nhất và Bottom 3 trung tâm có nguy cơ không đạt chỉ tiêu. - Năng suất bán hàng trên diện tích quầy kệ (Sales per Sqm = Doanh thu / Diện tích m² quầy kệ). - Cơ cấu đóng góp doanh thu và lợi nhuận theo từng dòng sản phẩm: Nhận diện dòng hàng mang lại doanh thu lớn nhất (Vàng 24K)   và dòng hàng mang lại tỷ suất lợi nhuận gộp cao nhất (Trang sức Kim cương viên và Trang sức Cưới).

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Cấu hình Autonomous BI Skill trên Google Antigravity. Ra lệnh cho Agent xây dựng tập lệnh Python tính toán chính xác toàn bộ các chỉ số trong Sandbox. Yêu cầu Agent đối soát kết quả tính toán với dữ liệu nguồn và xuất bảng số liệu tổng hợp đa chiều.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng tổng hợp chỉ số KPI hiệu suất chuỗi trung tâm kim hoàn DOJI và cơ cấu đóng góp ngành hàng.**

---

### Nhiệm vụ 2: Thiết kế & Tạo lập Dashboard Quản trị Tự động Đa Tầng (Dynamic Dashboard)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thiết kế cấu trúc trực quan hóa Dashboard quản trị tuần gồm 3 khối thông tin: - Khối 1 - Thẻ Chỉ số Cấp cao (Executive KPI Cards): 4 thẻ nổi bật gồm Tổng doanh thu, % Hoàn thành kế hoạch, Biên lợi nhuận gộp trung bình và Số trung tâm đạt chỉ tiêu. - Khối 2 - Ma trận So sánh Thực tế vs Kế hoạch (Target vs Actual Matrix): Thể hiện rõ mức chênh lệch tuyệt đối (Variance) và tỷ lệ % hoàn thành theo từng vùng địa lý. - Khối 3 - Biểu đồ Phân tích Dòng hàng & Cảnh báo Chi nhánh Báo động Đỏ: Hiển thị cơ cấu doanh thu theo dòng sản phẩm và danh sách các cửa hàng có doanh thu < 80% chỉ tiêu. Áp dụng nguyên tắc Data-Ink Ratio: Bố cục tinh gọn, trực quan, chuyên nghiệp, sử dụng bảng định dạng Markdown chuẩn.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent xuất bản đoạn mã Markdown/HTML kết xuất giao diện Dashboard hoàn chỉnh trên màn hình phân tích. Dashboard phải tự động cập nhật số liệu chính xác từ kết quả tính toán ở Nhiệm vụ 1.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Giao diện Bảng điều khiển Quản trị Trực quan (Dynamic Business Dashboard) của Tập đoàn DOJI.**

---

### Nhiệm vụ 3: Soạn thảo Báo cáo Tóm tắt Điều hành theo Cấu trúc Minto (Executive Summary)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Biên soạn bản báo cáo điều hành tuần gửi Ban Lãnh đạo Tập đoàn DOJI: - Ứng dụng cấu trúc Kim tự tháp Minto (Answer First): Trình bày kết luận quan trọng nhất ngay ở 3 câu đầu tiên:   'Tổng doanh thu tuần đạt 94.2% kế hoạch. Điểm sáng tăng trưởng thuộc về Trang sức Kim cương tại thị trường Hà Nội (+12% Target);   tuy nhiên doanh thu chuỗi bán lẻ TP.HCM đang bị hụt 1.8 tỷ VNĐ do sức mua vàng trang sức cưới giảm sút'. - Trình bày 3 phát hiện kinh doanh (Business Findings) cốt lõi có số liệu dẫn chứng trực tiếp từ bảng phân tích. - Đề xuất 3 hành động cụ thể cho tuần tới: Đẩy mạnh chương trình ưu đãi nhẫn cưới tại khu vực phía Nam, điều chuyển nguồn hàng kim cương viên về trung tâm DOJI Tower.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent tạo lập nội dung bản Báo cáo Tóm tắt Điều hành (Executive Summary) tuân thủ nghiêm ngặt nguyên tắc Answer First và không dùng từ ngữ sáo rỗng.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bản Báo cáo Tóm tắt Điều hành (Executive Summary) gửi Ban Lãnh đạo DOJI.**

---

### Nhiệm vụ 4: Thực hiện Thẩm định Số liệu Human-in-the-loop Gate & Đóng gói Xuất bản Báo cáo
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Sinh viên thực thi vai trò Chuyên viên kiểm soát chất lượng (Human Gatekeeper): - Rà soát toàn bộ số liệu trên Dashboard và Báo cáo tóm tắt: Đối soát ngẫu nhiên 3 phép tính tổng và tỷ lệ % với dữ liệu gốc. - Đánh giá tính hợp lý của các đề xuất do Agent gợi ý: Bổ sung các góc nhìn kinh doanh thực tế mà máy móc không nắm bắt được. - Ký duyệt số (Verification Approval): Ghi nhận xác nhận phê duyệt vào tệp báo cáo và đóng gói xuất bản bản báo cáo chính thức.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp Báo cáo Quản trị Doanh nghiệp hoàn chỉnh định dạng Markdown (`doji_executive_bi_report.md`). Tệp báo cáo phải chứa đầy đủ phần phê duyệt của chuyên viên DA, Dashboard trực quan, Báo cáo điều hành và Kế hoạch hành động tuần tới.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Quản trị Doanh nghiệp Hoàn chỉnh `doji_executive_bi_report.md` đạt chuẩn nghiệm thu cao cấp.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S13_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S13_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 13: Xây dựng Autonomous Business Intelligence Agent Tự động Tổng hợp Dashboard và Báo cáo Điều hành tại Tập đoàn DOJI
**Doanh nghiệp ứng dụng:** Tập đoàn Vàng bạc Đá quý DOJI (DOJI Gold & Gems Group)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Tập đoàn DOJI]
- **Tập dữ liệu đầu vào sử dụng:** `doji_store_transactions.csv`, `doji_regional_target.csv`, `doji_branch_scorecard.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Tính toán Hệ thống Chỉ số Hiệu suất & Phân tích Đóng góp Ngành hàng (KPI Aggregation) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng tổng hợp chỉ số KPI hiệu suất chuỗi trung tâm kim hoàn DOJI và cơ cấu đóng góp ngành hàng. |
| **Task 2** | Thiết kế & Tạo lập Dashboard Quản trị Tự động Đa Tầng (Dynamic Dashboard) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Giao diện Bảng điều khiển Quản trị Trực quan (Dynamic Business Dashboard) của Tập đoàn DOJI. |
| **Task 3** | Soạn thảo Báo cáo Tóm tắt Điều hành theo Cấu trúc Minto (Executive Summary) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bản Báo cáo Tóm tắt Điều hành (Executive Summary) gửi Ban Lãnh đạo DOJI. |
| **Task 4** | Thực hiện Thẩm định Số liệu Human-in-the-loop Gate & Đóng gói Xuất bản Báo cáo | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Quản trị Doanh nghiệp Hoàn chỉnh `doji_executive_bi_report.md` đạt chuẩn nghiệm thu cao cấp. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Tính toán Hệ thống Chỉ số Hiệu suất & Phân tích Đóng góp Ngành hàng (KPI Aggregation)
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
   - Tác động đến hoạt động vận hành / doanh thu của Tập đoàn DOJI: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng tổng hợp chỉ số KPI hiệu suất chuỗi trung tâm kim hoàn DOJI và cơ cấu đóng góp ngành hàng.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Thiết kế & Tạo lập Dashboard Quản trị Tự động Đa Tầng (Dynamic Dashboard)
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
   - Tác động đến hoạt động vận hành / doanh thu của Tập đoàn DOJI: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Giao diện Bảng điều khiển Quản trị Trực quan (Dynamic Business Dashboard) của Tập đoàn DOJI.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Soạn thảo Báo cáo Tóm tắt Điều hành theo Cấu trúc Minto (Executive Summary)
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
   - Tác động đến hoạt động vận hành / doanh thu của Tập đoàn DOJI: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bản Báo cáo Tóm tắt Điều hành (Executive Summary) gửi Ban Lãnh đạo DOJI.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Thực hiện Thẩm định Số liệu Human-in-the-loop Gate & Đóng gói Xuất bản Báo cáo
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
   - Tác động đến hoạt động vận hành / doanh thu của Tập đoàn DOJI: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Quản trị Doanh nghiệp Hoàn chỉnh `doji_executive_bi_report.md` đạt chuẩn nghiệm thu cao cấp.**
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
   - Tên tệp nộp: `DA301_S13_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Tập đoàn DOJI, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

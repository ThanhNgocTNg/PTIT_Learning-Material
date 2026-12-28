# DA301_S15: Bài tập thực hành trên lớp - Thực hành Tổng hợp & Báo cáo Đồ án Tốt nghiệp Capstone Project tại Tập đoàn Masan

## 1. Thông tin chung
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 15 - Thực hành tổng hợp
- **Thời lượng:** 180 phút thực hành bảo vệ đồ án
- **Doanh nghiệp ứng dụng:** Tập đoàn Masan (Masan Group - Hợp lực Masan Consumer & WinCommerce)
- **Công cụ triển khai:** Google Antigravity (Workspace, Agent Skills System & Deterministic Python Sandbox)
- **Hình thức thực hiện:** Cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ chuyên sâu
Tập đoàn Masan là tập đoàn tiêu dùng - bán lẻ đa ngành hàng đầu Việt Nam sở hữu hệ sinh thái 'Point-of-Life' đặc thù riêng biệt: Sự kết hợp giữa nhà sản xuất hàng tiêu dùng nhanh Masan Consumer (các thương hiệu quốc dân: Chinsu, Nam Ngư, Omachi, Kokomi, Vinacafe, Wake-up 247, MEATDeli) và chuỗi siêu thị bán lẻ WinCommerce (hơn 3.500 cửa hàng WinMart và WinMart+). Đồ án tốt nghiệp học phần DA301 là bài kiểm tra năng lực thực chiến cao nhất: Sinh viên đóng vai trò Chuyên gia Phân tích Dữ liệu Trưởng (Lead Data Analyst), vận hành trực tiếp hệ thống AI Agent hoàn chỉnh để giải quyết bài toán chiến lược của Hội đồng Quản trị Masan Group: Đánh giá hiệu quả hợp lực cộng hưởng (Synergy Effect) giữa hàng tiêu dùng Masan Consumer và chuỗi bán lẻ WinCommerce; phân tích hành vi khách hàng mua sắm chéo thông qua hệ thống Hội viên WIN Member; và đề xuất chiến lược tối ưu hóa danh mục sản phẩm (Category Management) nhằm gia tăng thị phần và giá trị vòng đời khách hàng.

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
- **Thư mục Dataset Google Drive (Session 15):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1B3wIl2pyv7Jus0lHZWJPfPh8xds2zLEv)
- **Tệp dữ liệu trọng tâm sử dụng cho BTTH:**
  - **`masan_consumer_ecosystem.csv`** *(350 dòng, 14 cột)*: Giao dịch tích hợp hệ sinh thái Point-of-Life của Masan gồm phân nhóm Hội viên WIN (`is_win_member`), thương hiệu mua kèm (`consumer_brand`), vùng miền (`region`), ngày mua (`order_date`), tỷ lệ chiết khấu (`discount_pct`), giá trị thanh toán (`total_checkout_vnd`) và tần suất mua lặp lại (`repeat_orders_quarter`) — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/17oHy34do7gQvir68tLkLSwR2JrI6s1Iy_WtoyuB7RF4/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1pT9QB34fetmPjL4h1nS42nNaO3jotB_J/view)
  - **`masan_cross_selling_matrix.csv`** *(20 dòng, 8 cột)*: Ma trận bán chéo giữa các thương hiệu chủ lực (Omachi, MEATDeli, Chinsu, Ponnie, Vĩnh Hảo, Phúc Long) gồm `basket_penetration_pct`, `repeat_purchase_rate_pct` và `gross_margin_contribution_pct` — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1GXiMPslUgmbqKnWHmWj9Suwi-pm6s6ptYuWzCQLnxWQ/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1lwRlLl4u4dfaH01x81WGYq8gJ-ZK8Q20/view)
  - **`masan_synergy_metrics.csv`** *(40 dòng, 10 cột)*: Chỉ số đo lường doanh thu cộng hưởng và chi phí tiết kiệm nhờ dùng chung hạ tầng hệ sinh thái Masan — [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1Lu13A_1DqQXUajLiXmODATDd_h75H2vpJsjZ19gg7LU/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1kgHokVhENf4davM-ZYqM28dn03Met-Cl/view)
- **Tệp dữ liệu đối sánh / mở rộng bổ trợ:**
  - **`masan_capstone_stress_test_sales.csv`** *(480 dòng, 16 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1bWOTqHoG5UDtXzuJoh1339wJLSY_wyMFs0B3hOfW_YE/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1gqJIo7f_LoVEx_IWh_JbNf3t9K_meaLP/view)
  - **`masan_capstone_inventory_finance.csv`** *(20 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1VGEZuSmGO_pjJ4TgqjpFj-MBNOmgJkASTZD9T7kvCm8/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1FJxaq1yjb5m4BuVM6MB4-jMtFQfa962S/view)
- **Từ điển dữ liệu & Công thức chuẩn:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1wjEPpjtBW3OxgajvWZiGTCtPvUJO5TNw/view)
- **Mẫu phiếu trình bày bài làm:** [Tải DA301_S15_Phieu_Trinh_Bay_Bai_Lam.md trên Google Drive](https://drive.google.com/file/d/14XRdcfpqTh_q8h_nbUv-M0Tv_Pq_thmf/view)

#### Bảng 4.1: Trích xuất mẫu `masan_consumer_ecosystem.csv` (5/350 dòng đầu)
| order_id | order_date | region | store_type | is_win_member | consumer_brand | has_masan_consumer_item | cross_sell_bundle_id |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MSN_ECO_1001 | 2024-11-28 | Mien Trung | WinMart_Supermarket | 1 | Chinsu_Condiments | 1 | CS_01 |
| MSN_ECO_1002 | 2024-09-01 | Mien Nam | WinMart_Plus | 1 | PhucLong_Tea | 0 | CS_02 |
| MSN_ECO_1003 | 2024-11-25 | Mien Tay | WinMart_Supermarket | 1 | Vinacafe_Coffee | 0 | CS_02 |
| MSN_ECO_1004 | 2024-08-07 | Mien Bac | WinMart_Plus | 1 | Vinacafe_Coffee | 1 | NONE |
| MSN_ECO_1005 | 2024-08-04 | Mien Trung | WinMart_Plus | 1 | VinhHao_MineralWater | 1 | CS_02 |

#### Bảng 4.2: Trích xuất mẫu `masan_cross_selling_matrix.csv` (5/20 dòng đầu)
| pair_id | primary_brand | cross_sell_brand | combo_name | basket_penetration_pct | repeat_purchase_rate_pct | gross_margin_contribution_pct | avg_combo_uplift_vnd |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CS_01 | Omachi_Noodles | MEATDeli_Pork | Combo Bua An Dinh Duong Omachi + MEATDeli | 34.8 | 42.5 | 29.4 | 68,000 |
| CS_02 | Omachi_Noodles | Ponnie_Sausage | Combo Bua An Tron Goi Omachi + Ponnie + Vinh Hao | 38.2 | 45 | 31.2 | 55,000 |
| CS_03 | Chinsu_Condiments | MEATDeli_Pork | Combo Bep Viet Chinsu + Thit Mat MEATDeli | 41.5 | 48.2 | 33 | 72,000 |
| CS_04 | WinMart_Fresh_Produce | Chinsu_Condiments | Combo Rau Thit Tuoi + Gia Vi Chinsu | 44 | 51 | 30.5 | 49,000 |
| CS_05 | PhucLong_Tea | WinMart_Bakery | Combo Tra Sua Phuc Long + Banh Tuoi WinMart | 29.6 | 39.4 | 46.8 | 42,000 |

#### Bảng 4.3: Trích xuất mẫu `masan_synergy_metrics.csv` (5/40 dòng đầu)
| synergy_id | region | retail_channel | ecosystem_partner | synergy_mechanism | standalone_baseline_mil | synergy_actual_revenue_mil | revenue_uplift_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| SYN_001 | Mien Bac | WinMart_Plus | Masan_Consumer_Chinsu | Cross_Sell_Combo | 1,206.49 | 1,313.87 | 8.9 |
| SYN_002 | Mien Bac | WinMart_Plus | Masan_MEATLife_MEATDeli | Fresh_Traffic_Driver | 1,325.86 | 1,582.15 | 19.33 |
| SYN_003 | Mien Bac | WinMart_Supermarket | PhucLong_Kiosk | Shop_In_Shop_Synergy | 938.96 | 1,023.28 | 8.98 |
| SYN_004 | Mien Bac | WinMart_Supermarket | Masan_Consumer_Omachi | Endcap_Promo_Bundle | 452.64 | 505.51 | 11.68 |
| SYN_005 | Mien Bac | WIN_Membership_App | Techcombank_Cashless | Payment_Loyalty_Synergy | 691.14 | 815.06 | 17.93 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `masan_consumer_ecosystem.csv` (350 giỏ hàng):**
  - Tổng doanh thu thanh toán (`SUM(total_checkout_vnd)`): **56,299,860 VNĐ**
  - Giá trị giỏ hàng trung bình (AOV) của Hội viên WIN (`is_win_member == 1`, 220 đơn): **185,000 VNĐ/đơn** vs Khách vãng lai (`is_win_member == 0`, 130 đơn): **120,000 VNĐ/đơn** *(cao hơn **+54.2%**)*
  - Tỷ lệ giỏ hàng có chứa sản phẩm Masan Consumer (`MEAN(has_masan_consumer_item)`): **74.9%**
- **Tệp `masan_capstone_stress_test_sales.csv` (480 bản ghi):**
  - Số bản ghi hợp lệ (`error_flag == 0`): **466 / 480 dòng** *(14 bản ghi bẫy lỗi `error_flag != 0` cần tách vào nhật ký cách ly)*
  - Tổng doanh thu gộp tập sạch (`SUM(gross_revenue_vnd)` của 466 dòng hợp lệ `error_flag == 0`): **198,387,356,248 VNĐ**
---

## 5. Tiến trình Thực hành Chi tiết theo Từng Nghiệp vụ DA (DA Task Breakdown)

### Nhiệm vụ 1: Vận hành Thử nghiệm Toàn trình Hệ thống Agent trên Bộ Dữ liệu Mù (Blind Test)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Tiếp nhận bộ dữ liệu kiểm thử độc lập `masan_consumer_ecosystem.csv`. Sinh viên kích hoạt toàn bộ hệ thống Data Analytics Agent thực thi chu trình khép kín không can thiệp thủ công: - Bước 1: Agent tự động kiểm định schema và làm sạch dữ liệu. - Bước 2: Agent thực thi tính toán thống kê mô tả phân phối giỏ hàng AOV và giá trị chi tiêu của Hội viên WIN so với khách hàng vãng lai. - Bước 3: Agent phân tích chẩn đoán hiệu quả chiến lược hợp lực: Đo lường tỷ lệ các giỏ hàng tại WinMart có chứa ít nhất 1 sản phẩm của Masan Consumer (Basket Penetration Rate). - Ghi nhận thời gian thực thi (Execution Runtime) và tỷ lệ hoàn thành tự động 100% của chuỗi tác vụ.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Khởi động Agentic Workflow tổng hợp trên Google Antigravity. Ra lệnh cho Agent nạp dữ liệu mù, tự động lập kế hoạch điều phối nhiều bước và xuất bản nhật ký tiến trình thực thi (Execution Trace) chi tiết.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Nhật ký thực thi toàn trình (End-to-End Execution Trace) và Bảng kết quả phân tích sơ bộ hệ sinh thái Masan.**

---

### Nhiệm vụ 2: Kiểm toán Số học Độc lập & Thẩm định Tính Tin cậy của Báo cáo AI (Quality Audit)
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Đóng vai trò Chuyên viên Kiểm toán Dữ liệu Độc lập: - Thực hiện đối soát chéo (Cross-verification) toàn bộ các con số then chốt do Agent tạo ra với cơ sở dữ liệu nguồn:   + Tổng doanh thu hệ sinh thái.   + Mức chênh lệch AOV giữa Hội viên WIN (trung bình 185.000 VNĐ/đơn) và khách thường (120.000 VNĐ/đơn).   + Tỷ lệ bán chéo giữa mì Omachi và thịt mát MEATDeli. - Kiểm tra tính hợp lý của các suy diễn logic: Phát hiện và loại bỏ bất kỳ nhận định nào mang tính võ đoán hoặc thiếu căn cứ dữ liệu thực chứng. - Lập Bảng Kiểm toán Độ tin cậy Báo cáo (Audit Verification Scorecard) chứng thực kết quả đạt chuẩn 100% tin cậy.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Yêu cầu Agent chạy công cụ kiểm toán độc lập trong Sandbox, so sánh từng con số trong báo cáo với các hàm truy vấn SQL/Pandas trực tiếp từ bảng thô.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Bảng Kiểm toán Độ tin cậy Báo cáo (Audit Verification Scorecard) xác nhận số liệu chính xác 100%.**

---

### Nhiệm vụ 3: Xây dựng Hồ sơ Đồ án Tốt nghiệp & Bản Đề xuất Chiến lược Hội đồng Quản trị
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Hoàn thiện Hồ sơ Đồ án Tốt nghiệp Capstone Project chuyên nghiệp: - Phần 1 - Đặt vấn đề & Bối cảnh Chiến lược: Phân tích mô hình Point-of-Life của Masan Group. - Phần 2 - Phương pháp Luận & Kiến trúc Agentic Analytics: Trình bày quy trình điều phối AI Agent, hệ thống Skills và cơ chế kiểm soát chất lượng. - Phần 3 - Các Phát hiện Dữ liệu Đột phá (Breakthrough Data Insights):   Chứng minh chương trình Hội viên WIN Member giúp tăng 35% tần suất mua lặp lại và nâng giá trị giỏ hàng thêm 54%. - Phần 4 - Khuyến nghị Chiến lược Kinh doanh (Strategic Recommendations):   Đề xuất triển khai các gói combo thực phẩm dinh dưỡng 'Bữa ăn trọn gói' (Mì Omachi + Xúc xích Ponnie + Nước khoáng Vĩnh Hảo)   kèm ưu đãi độc quyền trên ứng dụng WIN App nhằm tối đa hóa doanh thu giỏ hàng.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Ra lệnh cho Agent xuất bản tệp Báo cáo Đồ án Tốt nghiệp hoàn chỉnh định dạng Markdown (`masan_capstone_final_report.md`). Báo cáo phải trình bày theo chuẩn học thuật và doanh nghiệp, có cấu trúc chặt chẽ, biểu đồ phân tích và khuyến nghị sắc sảo.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Tệp Báo cáo Đồ án Tốt nghiệp Hoàn chỉnh `masan_capstone_final_report.md` đạt chuẩn xuất sắc.**

---

### Nhiệm vụ 4: Thuyết trình Trực tiếp, Demo Tự chủ Hệ thống & Bảo vệ Đồ án trước Hội đồng
#### A. Yêu cầu Nghiệp vụ Phân tích Dữ liệu (Sinh viên cần làm gì):
Thực hiện buổi bảo vệ đồ án tốt nghiệp học phần DA301 trước Hội đồng Đánh giá: - Thuyết trình trong 15 phút: Trình bày phương pháp luận, kiến trúc Agent, kết quả phân tích dữ liệu và giá trị kinh tế mang lại cho Masan Group. - Trình diễn Live Demo trực tiếp: Đưa một câu hỏi kinh doanh đột xuất từ Hội đồng Giám khảo (ví dụ: 'Hãy phân tích ngay xu hướng tiêu thụ nước mắm Chinsu tại khu vực miền Trung trong các tháng mưa bão')   vào hệ thống AI Agent trên Google Antigravity; chứng minh Agent tự động phân tích và trả kết quả chính xác trong vòng 60 giây. - Trả lời phản biện chuyên môn về đạo đức dữ liệu, bảo mật thông tin và khả năng mở rộng của hệ thống trong thực tế.

#### B. Hướng dẫn Điều phối AI Agent trên Google Antigravity:
Chuẩn bị kịch bản phản hồi tình huống trực tiếp (Live Prompt Execution) sẵn sàng chạy tương tác trong Sandbox khi Hội đồng yêu cầu.

#### C. Sản phẩm Nghiệp vụ Bàn giao: **Biên bản đánh giá bảo vệ đồ án tốt nghiệp và Slide thuyết trình demo hệ thống AI Agent.**

---

## 6. Hồ sơ Sản phẩm Bàn giao (Deliverables Checklist)
Sinh viên hoàn thành buổi thực hành và nộp đúng **02 sản phẩm bắt buộc** sau:
1. **Sản phẩm 1 - Phiếu trình bày bài làm thực hành:** Tệp Markdown hoặc PDF hoàn thiện theo mẫu khung Mục 7 (`DA301_S15_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md`).
2. **Sản phẩm 2 - Toàn bộ kết quả phân tích trả từ AI Agent:**
   - Tệp dữ liệu sạch xuất bản (CSV/Excel) và tệp phân vùng cách ly lỗi (nếu có).
   - Tệp báo cáo phân tích hoặc nhật ký tiến trình thực thi (Execution Trace) / tệp kịch bản tính toán do AI Agent xuất ra.

---

## 7. Mẫu Phiếu Trình Bày Bài Làm Thực Hành (Worksheet Breakdown Template)
*Sinh viên sao chép khung mẫu bên dưới hoặc sử dụng tệp `DA301_S15_Phieu_Trinh_Bay_Bai_Lam.md` có sẵn trong thư mục buổi học để hoàn thành bài làm:*

# PHIẾU TRÌNH BÀY BÀI LÀM THỰC HÀNH - MÔN DA301
## KỸ NĂNG PHÂN TÍCH DỮ LIỆU CÙNG AI AGENT
### Session 15: Thực hành Tổng hợp & Báo cáo Đồ án Tốt nghiệp Capstone Project tại Tập đoàn Masan
**Doanh nghiệp ứng dụng:** Tập đoàn Masan (Masan Group - Hợp lực Masan Consumer & WinCommerce)

---

### PHẦN 1: THÔNG TIN SINH VIÊN & XÁC ĐỊNH BÀI TOÁN
- **Họ và tên sinh viên / Nhóm thực hiện:** [Điền họ và tên]
- **Mã số sinh viên (MSSV):** [Điền MSSV] | **Lớp:** [Điền Lớp]
- **Ngày thực hiện & Nộp bài:** [DD/MM/YYYY]
- **Vấn đề kinh doanh cốt lõi cần giải quyết:** [Tóm tắt 2-3 câu về bài toán phân tích tại Tập đoàn Masan]
- **Tập dữ liệu đầu vào sử dụng:** `masan_consumer_ecosystem.csv`, `masan_cross_selling_matrix.csv`, `masan_synergy_metrics.csv`, `DATA_DICTIONARY.md`
- **Môi trường & Công cụ triển khai:** Google Antigravity Agent, Python Deterministic Sandbox

---

### PHẦN 2: BẢNG KẾ HOẠCH BREAK TASK NGHIỆP VỤ (TASK BREAKDOWN MATRIX)
*Sinh viên phân rã mục tiêu buổi học thành 4 nhiệm vụ tuần tự trước khi ra lệnh cho AI Agent:*

| Task | Tên Nhiệm Vụ Nghiệp Vụ DA | Trọng Tâm Kỹ Thuật DA Áp Dụng | Công Cụ / Kỹ Năng Agent Sử Dụng | Sản Phẩm Đầu Ra Dự Kiến |
| :---: | :--- | :--- | :--- | :--- |
| **Task 1** | Vận hành Thử nghiệm Toàn trình Hệ thống Agent trên Bộ Dữ liệu Mù (Blind Test) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Nhật ký thực thi toàn trình (End-to-End Execution Trace) và Bảng kết quả phân tích sơ bộ hệ sinh thái Masan. |
| **Task 2** | Kiểm toán Số học Độc lập & Thẩm định Tính Tin cậy của Báo cáo AI (Quality Audit) | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Bảng Kiểm toán Độ tin cậy Báo cáo (Audit Verification Scorecard) xác nhận số liệu chính xác 100%. |
| **Task 3** | Xây dựng Hồ sơ Đồ án Tốt nghiệp & Bản Đề xuất Chiến lược Hội đồng Quản trị | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Tệp Báo cáo Đồ án Tốt nghiệp Hoàn chỉnh `masan_capstone_final_report.md` đạt chuẩn xuất sắc. |
| **Task 4** | Thuyết trình Trực tiếp, Demo Tự chủ Hệ thống & Bảo vệ Đồ án trước Hội đồng | [Ghi rõ kỹ thuật / công thức áp dụng] | [Agent Skill / Sandbox Code] | Biên bản đánh giá bảo vệ đồ án tốt nghiệp và Slide thuyết trình demo hệ thống AI Agent. |

---

### PHẦN 3: BÁO CÁO TIẾN TRÌNH THỰC THI CHI TIẾT TỪNG NHIỆM VỤ

#### NHIỆM VỤ 1: Vận hành Thử nghiệm Toàn trình Hệ thống Agent trên Bộ Dữ liệu Mù (Blind Test)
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
   - Tác động đến hoạt động vận hành / doanh thu của Tập đoàn Masan: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Nhật ký thực thi toàn trình (End-to-End Execution Trace) và Bảng kết quả phân tích sơ bộ hệ sinh thái Masan.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 2: Kiểm toán Số học Độc lập & Thẩm định Tính Tin cậy của Báo cáo AI (Quality Audit)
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
   - Tác động đến hoạt động vận hành / doanh thu của Tập đoàn Masan: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Bảng Kiểm toán Độ tin cậy Báo cáo (Audit Verification Scorecard) xác nhận số liệu chính xác 100%.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 3: Xây dựng Hồ sơ Đồ án Tốt nghiệp & Bản Đề xuất Chiến lược Hội đồng Quản trị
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
   - Tác động đến hoạt động vận hành / doanh thu của Tập đoàn Masan: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Tệp Báo cáo Đồ án Tốt nghiệp Hoàn chỉnh `masan_capstone_final_report.md` đạt chuẩn xuất sắc.**
   - [Chèn bảng số liệu tóm tắt hoặc ảnh chụp kết quả từ Agent tại đây]

---

#### NHIỆM VỤ 4: Thuyết trình Trực tiếp, Demo Tự chủ Hệ thống & Bảo vệ Đồ án trước Hội đồng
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
   - Tác động đến hoạt động vận hành / doanh thu của Tập đoàn Masan: `[...]`
4. **Minh chứng Bàn giao Nhiệm vụ:**
   - Sản phẩm đầu ra kỳ vọng: **Biên bản đánh giá bảo vệ đồ án tốt nghiệp và Slide thuyết trình demo hệ thống AI Agent.**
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
   - Tên tệp nộp: `DA301_S15_Phieu_Trinh_Bay_Bai_Lam_[MSSV].md` (hoặc định dạng `.pdf`)
   - Tình trạng: Đã hoàn thiện 100% nội dung các phần trên theo chuẩn nghiệp vụ.
2. **Sản phẩm 2: Tệp kết quả phân tích trả từ AI Agent:**
   - Tên tệp dữ liệu sạch xuất bản: `[...]` (định dạng `.csv`)
   - Tệp tóm tắt / Nhật ký tiến trình thực thi (Execution Trace) / Tệp kịch bản tính toán: `[...]` (định dạng `.py` hoặc `.json` hoặc `.md`)
   - Đường dẫn Google Drive / Kho lưu trữ bài làm: `[...]`

---
*Ghi chú: Toàn bộ các thông số và tình huống bài tập là dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

*Cam kết của sinh viên: Tôi cam đoan toàn bộ số liệu và báo cáo trên được thực hiện dựa trên dữ liệu thực chứng của Tập đoàn Masan, phản ánh trung thực quá trình phối hợp tác nghiệp cùng AI Agent trên Google Antigravity.*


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

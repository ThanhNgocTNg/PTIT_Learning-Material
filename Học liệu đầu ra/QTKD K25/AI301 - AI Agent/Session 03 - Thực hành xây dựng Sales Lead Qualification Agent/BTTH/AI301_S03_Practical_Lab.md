# AI301_S03: Bài tập thực hành - Xây dựng Sales Lead Qualification Agent trên Google Antigravity (Practical Lab 180 phút)

## 1. Thông tin chung
- **Học phần:** AI301 - AI Agent
- **Session:** Session 03 - Thực hành xây dựng Sales Lead Qualification Agent
- **Thời lượng:** 180 phút thực hành chuyên sâu tại phòng máy
- **Môi trường triển khai:** Google Antigravity (Workspace, Agent Skills System & Code Execution)
- **Hình thức thực hiện:** Nhóm 2 sinh viên (hoặc làm việc độc lập)

---

## 2. Bối cảnh nghiệp vụ
Tại Công ty Cổ phần Phần mềm Doanh nghiệp FPT SmartBiz, mỗi tuần bộ phận tiếp thị thu hút được hơn 300 khách hàng tiềm năng (Leads) đăng ký dùng thử phần mềm quản trị chuỗi cung ứng. Tuy nhiên, đội ngũ bán hàng chỉ có 5 chuyên viên tư vấn cao cấp. Hiện tượng "nghẽn phễu" xảy ra khi chuyên viên phải mất hàng giờ gọi điện cho những liên hệ không tiềm năng (sinh viên làm đồ án, người dùng tò mò không có ngân sách), trong khi các tập đoàn lớn có nhu cầu cấp bách lại bị chậm trễ phản hồi tới 2 ngày.

Ban Giám đốc giao nhiệm vụ cho nhóm của bạn: **Xây dựng một Sales Lead Qualification Agent hoàn chỉnh trên Google Antigravity** nhằm tự động hóa quy trình đánh giá, phân loại và xác định mức độ ưu tiên khách hàng tiềm năng.

---

## 3. Mục tiêu thực hành & Yêu cầu sản phẩm bàn giao
- **Mục tiêu kỹ thuật:** Xây dựng AI Agent trên Google Antigravity tích hợp tối thiểu **02 Custom Skills** hoạt động được:
 1. `lead_scoring`: Đọc dữ liệu khách hàng, tính toán điểm số Lead Score (0 - 100) theo khung BANT dựa trên công cụ tính điểm tự động.
 2. `customer_segmentation`: Phân loại khách hàng vào 3 phân khúc chuẩn: Hot Lead (>= 75 điểm), 50 - 74 điểm (Warm Lead), Cold/Unqualified (< 50 điểm).
 3. `sales_followup` (Khuyến khích/Tự chọn): Tự động soạn thảo thông điệp tiếp cận cá nhân hóa tương ứng với từng phân khúc.
- **Yêu cầu dữ liệu:** Xử lý trọn vẹn tệp dữ liệu giả lập gồm 20 Leads B2B.
- **Sản phẩm bàn giao:** Thư mục dự án AI Agent trên Google Antigravity, bộ Custom Skills, và 01 Báo cáo kết quả phân loại Lead định dạng Markdown.

---

## 4. Dữ liệu đầu vào

Bộ dữ liệu thực hành đã được đóng gói sẵn tại thư mục `datasets/` của buổi học:
- **Danh sách khách hàng tiềm năng:** `datasets/leads_dataset.csv`
- **Ma trận tiêu chí chấm điểm BANT:** `datasets/bant_scoring_matrix.csv`
- **Từ điển dữ liệu & Quy tắc phân loại:** `datasets/DATA_DICTIONARY.md`

---

## 5. Hướng Dẫn Thực Hành Chi Tiết (180 Phút)

### Giai đoạn 1: Thiết kế Agent Blueprint & Khởi tạo Không 30 phút (gian)
1. Mở không gian làm việc trên **Google Antigravity**.
2. Tạo tệp `BLUEPRINT.md` đặc tả khung GIWO:
 - **Goal:** Phân loại 100% Leads, tính điểm số khách quan, đề xuất kế hoạch chăm sóc cho chuyên viên bán hàng.
 - **Inputs:** Tệp `leads_dataset.csv`, khung tiêu chí chấm điểm BANT.
 - **Workflow:** Nạp dữ liệu -> Tính toán Lead Score -> Phân khúc khách hàng -> Soạn kế hoạch tiếp cận -> Xuất báo cáo tổng hợp.
 - **Outputs:** Báo cáo Markdown phân loại chi tiết và tệp `qualified_leads.csv`.

### Giai đoạn 2: Phát triển Custom Skill 1 - `lead_scoring` (50 phút)
Tạo cấu trúc thư mục trong `skills/lead_scoring/`:
- `SKILL.md`: Mô tả chức năng và từ khóa kích hoạt (`chấm điểm lead`, `tính điểm khách hàng`).
- `references/scoring_rubric.csv`: Ma trận điểm BANT (Quy mô công ty: 30đ, Chức danh người ra quyết định: 30đ, Ngân sách: 20đ, Thời gian triển khai: 20đ).
- `scripts/`: Công cụ tính điểm BANT tự động đóng gói sẵn, giúp AI Agent chấm điểm và xếp hạng khách hàng chính xác theo tiêu chí quy định.

### Giai đoạn 3: Phát triển Custom Skill 2 - `customer_segmentation` (40 phút)
Tạo thư mục trong `skills/customer_segmentation/`:
- `SKILL.md`: Định nghĩa quy tắc phân hạng:
 - **Tier 1 (Hot Lead - Score >= 75):** Ưu tiên số 1, chuyển Giám đốc Bán hàng gọi điện trong 30 phút.
 - **Tier 2 (Warm Lead - 50 <= Score < 75):** Ưu tiên số 2, gửi thư mời tham gia hội thảo trực tuyến và bản Demo mẫu.
 - **Tier 3 (Cold / Disqualified - Score < 50):** Gửi email cảm ơn, chuyển vào danh sách nhận bản tin tự động.

### Giai đoạn 4: Tích hợp, Thực thi & Kiểm thử Đối kháng (40 phút)
1. Khởi động Agent trên Google Antigravity, cung cấp kịch bản nạp toàn bộ danh sách 20 Leads.
2. Kiểm tra xem Agent có tự động kích hoạt tuần tự các Skills hay không.
3. Chạy kịch bản kiểm thử đối kháng: Nhập 1 Lead có thông tin mâu thuẫn (Chức danh "Tổng Giám đốc" nhưng quy mô "1 nhân sự", ngân sách "10 tỷ") xem Agent có phát hiện dị biệt hay không.

### Giai đoạn 5: Đóng gói Sản phẩm & Báo cáo Tổng kết (20 phút)
1. Xuất file kết quả phân loại cuối cùng `AI301_S03_Qualified_Report.md`.
2. Kiểm tra lại toàn bộ tài liệu thiết kế và tệp cấu trúc theo đúng tiêu chuẩn.

---

## 6. Tiêu Chí Đánh Giá Thực Hành (Rubric Chấm Điểm)
- **Tiêu chí 1: Cấu trúc Agent Blueprint & Tổ chức Workspace (2.0 điểm):** Đầy đủ mục tiêu, quy trình rõ ràng, cấu trúc thư mục chuẩn trên Google Antigravity.
- **Tiêu chí 2: Hoàn thiện Custom Skill `lead_scoring` (3.0 điểm):** Thiết lập ma trận BANT chuẩn xác, kịch bản lệnh (Prompting) điều khiển Agent nạp dữ liệu và tính điểm 100% khách quan.
- **Tiêu chí 3: Hoàn thiện Custom Skill `customer_segmentation` (2.5 điểm):** Phân hạng đúng 100% các nhóm Lead, xử lý được các trường hợp giáp ranh điểm số.
- **Tiêu chí 4: Khả năng Chạy Tự Chủ & Xử Lý Lỗi (1.5 điểm):** AI Agent tự động điều phối chuỗi kỹ năng, vượt qua bài kiểm thử đối kháng.
- **Tiêu chí 5: Báo cáo Bàn giao Nghiệp vụ (1.0 điểm):** Báo cáo Markdown trình bày chuyên nghiệp, có bảng tổng hợp và kế hoạch tiếp cận rõ ràng.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

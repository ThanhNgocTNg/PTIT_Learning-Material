# AI301_S05: Đề thi thực hành Kiểm tra Giữa kỳ - Xây dựng AI Agent Tích hợp Sales & BizDev trên Google Antigravity (Practical Exam 180 phút)

## 1. Thông tin kỳ thi
- **Học phần:** AI301 - AI Agent
- **Session:** Session 05 - Kiểm tra giữa môn
- **Thời lượng:** 180 phút làm bài độc lập trên máy tính
- **Môi trường sát hạch:** Google Antigravity (Workspace, Agent Blueprint, Skills System)
- **Hình thức:** Cá nhân (Mỗi sinh viên một máy tính riêng biệt, không trao đổi)

---

## 2. Đề bài Tổng quát
Tập đoàn Công nghệ Bán lẻ FPT SmartRetail đang chuẩn bị tung ra gói giải pháp "Hệ Thống Quản Lý Đơn Hàng Thông Minh Đa Kênh (Omnichannel OMS)". Ban Lãnh đạo yêu cầu mỗi sinh viên phải độc lập xây dựng một **Business AI Agent hoàn chỉnh trên Google Antigravity** có khả năng:
1. Tiếp nhận và sàng lọc danh sách 15 khách hàng tiềm năng là các chuỗi bán lẻ thời trang, mỹ phẩm và điện máy.
2. Tự động tính điểm Lead Score theo khung BANT và phân khúc khách hàng.
3. Phân tích đối thủ cạnh tranh trong phân khúc phần mềm bán lẻ (Haravan, KiotViet, Sapo) để chỉ ra lợi thế khác biệt của FPT Omnichannel OMS.
4. Tự động soạn thảo Bản chào giải pháp cá nhân hóa cho khách hàng tiềm năng cao nhất.

---

## 3. Cấu trúc Đề thi & Yêu cầu Kỹ thuật
Bài thi thực hành yêu cầu sinh viên hoàn thành trọn vẹn 4 phần công việc:

### Phần 1: Thiết kế Agent Blueprint Chuẩn Mực (2.5 điểm)
- Tạo tệp `BLUEPRINT.md` tuân thủ nghiêm ngặt khung GIWO.
- Xác định mục tiêu SMART đo lường được, xác định rõ dữ liệu đầu vào và cấu trúc bảng kết quả đầu ra.
- Thiết lập ít nhất 02 Hàng rào an toàn (Guardrails): Không tự ý duyệt giảm giá quá 15%; mọi số liệu tính toán chi phí phải được kiểm tra qua công cụ tính toán tự động.

### Phần 2: Đóng gói Custom Skill `lead_qualification` (3.0 điểm)
- Thư mục `skills/lead_qualification/` gồm đầy đủ `SKILL.md` (có thông tin khai báo kỹ năng chuẩn), `references/` và `scripts/`.
- Sử dụng module tính điểm đóng gói sẵn và thiết lập kịch bản Prompting có ràng buộc (Prompt Constraints) để Agent tự động tính điểm và phân loại 15 Leads.
- Phân loại chính xác các Lead vào 3 nhóm: Hot (>= 75), Warm (50 - 74), Disqualified (< 50).

### Phần 3: Đóng gói Custom Skill `competitor_intelligence` (2.5 điểm)
- Thư mục `skills/competitor_intelligence/` chứa tài liệu phân tích 3 đối thủ (Haravan, KiotViet, Sapo).
- Tự động xuất ma trận so sánh tính năng và chỉ ra 02 điểm vượt trội của FPT SmartRetail OMS (Khả năng xử lý 10.000 đơn/phút và tích hợp sẵn AI Agent dự báo tồn kho).

### Phần 4: Vận hành Điều phối & Xuất bản Báo cáo (2.0 điểm)
- Khởi chạy Agent trên **Google Antigravity**, điều phối chuỗi thực thi liên hoàn giữa 2 Skills.
- Xuất bản Báo cáo Tổng kết Thẩm định & Đề xuất Bán hàng `AI301_Midterm_Report_HoVaTen_MSV.md`.
- Báo cáo phải có đầy đủ: Danh sách Lead đã xếp hạng, Ma trận so sánh đối thủ, và 01 Thư chào hàng hoàn chỉnh gửi khách hàng đạt điểm cao nhất.

---

## 4. Dữ liệu đề thi

Bộ dữ liệu đề thi thực hành giữa kỳ được đóng gói sẵn tại thư mục `datasets/`:
- **Danh sách khách hàng doanh nghiệp:** `datasets/midterm_customer_leads.csv`
- **Biểu giá dịch vụ & Chính sách chiết khấu:** `datasets/charging_station_fleet_pricing.csv`
- **Từ điển dữ liệu & Hướng dẫn làm bài:** `datasets/DATA_DICTIONARY.md`

---

## 5. Quy Định Nộp Bài & Kỷ Luật Phòng Thi
1. Sinh viên nén toàn bộ thư mục dự án Agent trên Google Antigravity thành tệp `AI301_Midterm_HoVaTen_MSV.zip`.
2. Tệp nộp bắt buộc phải có: `BLUEPRINT.md`, thư mục `skills/`, tệp dữ liệu đầu vào và báo cáo kết quả Markdown `AI301_Midterm_Report_HoVaTen_MSV.md`.
3. Nghiêm cấm mọi hành vi sao chép bài làm hoặc chia sẻ tài khoản. Các bài thi có độ tương đồng nội dung trên 80% sẽ bị điểm 0 theo quy chế đào tạo.

---

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Phân tích đúng bài toán kinh doanh và xác định chuẩn dữ liệu đầu vào/đầu ra (3.0 điểm).
- Tiêu chí 2: Thiết kế quy trình xử lý và câu lệnh (Prompt) cho AI Agent rõ ràng, đúng các bước hướng dẫn (4.0 điểm).
- Tiêu chí 3: Kết quả chạy thử nghiệm trên Google Antigravity chính xác, trình bày báo cáo sạch đẹp và có nhận xét thực tế (3.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

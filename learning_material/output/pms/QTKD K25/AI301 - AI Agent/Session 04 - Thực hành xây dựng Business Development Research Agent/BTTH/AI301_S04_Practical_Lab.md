# AI301_S04: Bài tập thực hành - Xây dựng Business Development Research Agent trên Google Antigravity (Practical Lab 180 phút)

## 1. Thông tin chung
- **Học phần:** AI301 - AI Agent
- **Session:** Session 04 - Thực hành xây dựng Business Development Research Agent
- **Thời lượng:** 180 phút thực hành chuyên sâu tại phòng máy
- **Môi trường triển khai:** Google Antigravity (Workspace, Agent Skills System & Web Research Tools)
- **Hình thức thực hiện:** Nhóm 2 sinh viên (hoặc làm việc độc lập)

---

## 2. Bối cảnh nghiệp vụ
Công ty Cổ phần Công nghệ An ninh Mạng FPT CyberGuard đang lên kế hoạch mở rộng dịch vụ Trung tâm Điều hành An ninh Mạng thế hệ mới (Next-Gen SOC) cho khối các tổ chức Tài chính - Ngân hàng tại Việt Nam. Để xây dựng chiến lược tiếp cận thị trường thành công, Ban Lãnh đạo Khối Phát triển Kinh doanh (BizDev) cần có một tổng quan toàn diện:
1. Quy mô thị trường và mức độ sẵn sàng chi trả cho an ninh mạng của khối ngân hàng.
2. Năng lực, giải pháp và chính sách định giá của 3 đối thủ cạnh tranh lớn nhất (Viettel Cyber Security, VNPT Cyber Immunity, Bkav).
3. Các khoảng trống thị trường (Market Gaps) và cơ hội hợp tác chiến lược mới mở ra.

Nhiệm vụ của nhóm bạn: **Xây dựng một Business Development Research Agent hoàn chỉnh trên Google Antigravity** tích hợp bộ 3 kỹ năng: `market_research`, `competitor_analysis`, và `opportunity_evaluation` nhằm tự động hóa việc thu thập, phân tích và xuất bản Báo cáo Đề xuất Phát triển Kinh doanh chuẩn mực.

---

## 3. Mục tiêu thực hành & Yêu cầu sản phẩm bàn giao
- **Mục tiêu kỹ thuật:** Xây dựng AI Agent trên Google Antigravity tích hợp trọn vẹn **03 Custom Skills**:
 1. `market_research`: Tìm kiếm, tổng hợp dữ liệu quy mô thị trường (TAM, SAM, SOM) và xu hướng pháp lý (Thông tư 09/NHNN về an toàn thông tin ngân hàng).
 2. `competitor_analysis`: Quét thông tin dịch vụ, lập ma trận so sánh điểm mạnh/yếu (SWOT) và chính sách định giá của 3 đối thủ cạnh tranh chính.
 3. `opportunity_evaluation`: Đánh giá tiềm năng cơ hội theo mô hình ma trận Ma trận Điểm số Cơ hội (Opportunity Scoring Matrix) và đề xuất chiến lược thâm nhập.
- **Yêu cầu dữ liệu:** Kết quả phân tích phải có căn cứ số liệu minh bạch, có trích dẫn nguồn tài liệu tham chiếu (Fact Citation) và không chứa thông tin bịa đặt.
- **Sản phẩm bàn giao:** Thư mục dự án AI Agent trên Google Antigravity, bộ 3 Custom Skills, và 01 Báo cáo Đề xuất Phát triển Kinh doanh hoàn chỉnh định dạng Markdown.

---

## 4. Dữ liệu đầu vào

Bộ dữ liệu nghiên cứu thị trường và đối thủ đã được chuẩn bị sẵn tại thư mục `datasets/`:
- **Hồ sơ đối thủ cạnh tranh:** `datasets/competitor_profiles.csv`
- **Thống kê quy mô thị trường:** `datasets/cybersecurity_market_data.csv`
- **Danh sách doanh nghiệp mục tiêu:** `datasets/enterprise_target_prospects.csv`
- **Từ điển dữ liệu:** `datasets/DATA_DICTIONARY.md`

---

## 5. Hướng Dẫn Thực Hành Chi Tiết (180 Phút)

### Giai đoạn 1: Thiết kế Agent Blueprint & Cấu trúc Thư mục (30 phút)
1. Mở không gian làm việc trên **Google Antigravity**.
2. Thiết kế tệp `BLUEPRINT.md`:
 - Xác định rõ vai trò của AI Agent: "Chuyên viên Nghiên cứu Phát triển Kinh doanh Cấp cao".
 - Thiết lập các hàng rào an toàn (Guardrails): Mọi số liệu quy mô thị trường bắt buộc phải có nguồn trích dẫn minh bạch; tuyệt đối không đưa ra kết luận bôi nhọ đối thủ không có căn cứ.
 - Định nghĩa lược đồ chuyển giao thông tin giữa 3 Skills.

### Giai đoạn 2: Phát triển Custom Skill 1 - `market_research` (45 phút)
Tạo thư mục trong `skills/market_research/`:
- `SKILL.md`: Khai báo từ khóa kích hoạt (`nghiên cứu thị trường`, `quy mô ngành an ninh mạng`).
- `references/tam_sam_som_framework.md`: Khung phương pháp tính toán:
 - Tổng thị trường tiềm năng (TAM): Toàn bộ chi tiêu an ninh mạng của khối tài chính tại Việt Nam.
 - Thị trường mục tiêu có thể tiếp cận (SAM): Phân khúc dịch vụ thuê ngoài giám sát SOC 24/7.
 - Thị trường thực tế có thể chiếm lĩnh trong 2 năm (SOM): 15% thị phần khối ngân hàng thương mại vừa và nhỏ.
- Hướng dẫn AI Agent cách tổng hợp số liệu cô đọng kèm bảng phân tích xu hướng.

### Giai đoạn 3: Phát triển Custom Skill 2 - `competitor_analysis` (45 phút)
Tạo thư mục trong `skills/competitor_analysis/`:
- `SKILL.md`: Khai báo từ khóa kích hoạt (`phân tích đối thủ`, `so sánh năng lực cạnh tranh`).
- `references/competitor_profiles.csv`: Cấu trúc dữ liệu về 3 đối thủ chính.
- `scripts/`: Module phân tích ma trận SWOT tự động tổng hợp 4 chiều (Điểm mạnh, Điểm yếu, Cơ hội, Thách thức) và xuất bảng đối chiếu dịch vụ trực quan.

### Giai đoạn 4: Phát triển Custom Skill 3 - `opportunity_evaluation` (40 phút)
Tạo thư mục trong `skills/opportunity_evaluation/`:
- `SKILL.md`: Khai báo từ khóa kích hoạt (`đánh giá cơ hội`, `chiến lược thâm nhập`).
- Module tính điểm cơ hội thị trường (Thang điểm 100) dựa trên:
 $$\text{Điểm Cơ hội} = (\text{Quy mô} \times 0.3) + (\text{Tính cấp bách} \times 0.3) + (\text{Lợi thế cạnh tranh FPT} \times 0.4)$$
- Đề xuất 03 chiến lược tiếp cận thị trường (Go-To-Market Strategy) mang tính khả thi cao.

### Giai đoạn 5: Tích hợp Toàn diện & Xuất bản Báo cáo (20 phút)
1. Kích hoạt Agent thực hiện luồng nghiên cứu tự chủ từ đầu đến cuối trên Google Antigravity.
2. Kiểm tra chất lượng của Báo cáo Đề xuất Phát triển Kinh doanh `AI301_S04_BizDev_Proposal.md`.
3. Kiểm tra tính minh bạch của các nguồn trích dẫn dữ liệu.

---

## 6. Tiêu Chí Đánh Giá Thực Hành (Rubric Chấm Điểm)
- **Tiêu chí 1: Thiết kế Agent Blueprint & Quy chuẩn Workspace (2.0 điểm):** Blueprint chặt chẽ, có Guardrails chống ảo giác và cấu trúc thư mục chuẩn mực.
- **Tiêu chí 2: Hoàn thiện Custom Skill `market_research` (2.5 điểm):** Phân tích đúng TAM/SAM/SOM, trích dẫn văn bản pháp lý chính xác, số liệu có căn cứ.
- **Tiêu chí 3: Hoàn thiện Custom Skill `competitor_analysis` (2.5 điểm):** Ma trận so sánh 3 đối thủ sâu sắc, khách quan, nhận diện đúng điểm nghẽn của đối thủ.
- **Tiêu chí 4: Hoàn thiện Custom Skill `opportunity_evaluation` (2.0 điểm):** Script tính điểm cơ hội chuẩn xác, đề xuất 3 giải pháp Go-To-Market sắc bén.
- **Tiêu chí 5: Chất lượng Báo cáo Bàn giao (1.0 điểm):** Báo cáo Markdown chuẩn mực, ngôn từ chuyên nghiệp, bảng biểu trực quan, sẵn sàng trình ban giám đốc.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

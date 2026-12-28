# AI301_S01: Bài tập thực hành trên lớp - Phân tích Quy trình Phễu Bán hàng B2B và Phân rã Nhiệm vụ cho AI Agent trên Google Antigravity (In-Class Practical Lab)

## 1. Thông tin chung
- **Học phần:** AI301 - AI Agent
- **Session:** Session 01 - Tư duy AI Agent và ứng dụng trong doanh nghiệp
- **Thời lượng:** 45 phút thực hành trên lớp
- **Công cụ triển khai:** Google Antigravity (Agent Workspace & Prompting)
- **Hình thức:** Làm việc cá nhân hoặc nhóm 2 sinh viên

---

## 2. Bối cảnh nghiệp vụ
Công ty Cổ phần Giải pháp Phần mềm Doanh nghiệp FPT SmartBiz đang tiếp nhận trung bình 150 yêu cầu đăng ký tư vấn giải pháp chuyển đổi số mỗi tuần thông qua biểu mẫu đăng ký trên website. Hiện tại, toàn bộ thông tin Lead đổ về một bảng tính chung và một nhân viên thực tập phải mở từng dòng, tra cứu mã số thuế công ty trên mạng, copy thông tin vào CRM và gửi email chào hàng theo mẫu có sẵn. 

Tình trạng này dẫn đến 3 vấn đề nhức nhối:
1. Thời gian phản hồi Lead trung bình lên tới 18 giờ, khiến khách hàng tiềm năng đã liên hệ với đối thủ khác.
2. Nhiều khách hàng không đúng phân khúc mục tiêu (sinh viên làm đồ án, cá nhân không có nhu cầu thật) vẫn được chia cho chuyên viên bán hàng cao cấp gây lãng phí thời gian.
3. Email gửi đi cứng nhắc, không đề cập đến đúng bài toán và quy mô ngành nghề của doanh nghiệp.

Ban Giám đốc giao nhiệm vụ cho bạn: **Phân tích quy trình phễu bán hàng hiện tại, ứng dụng kỹ thuật phân rã nhiệm vụ (Task Decomposition) để thiết kế luồng hoạt động tự chủ (Agentic Workflow) cho Sales Lead Qualification Agent trên Google Antigravity.**

---

## 3. Mục tiêu thực hành
- Nhận diện các điểm nghẽn nghiệp vụ và xác định các mắt xích có thể tự động hóa bằng AI Agent.
- Vận dụng thành thạo khung định hình GIC-IO để mô tả rõ ràng Mục tiêu, Đầu vào, Ràng buộc và Đầu ra.
- Thực hành phân rã bài toán lớn thành chuỗi 3-4 nhiệm vụ con có ranh giới trách nhiệm rõ ràng.
- Khởi tạo không gian làm việc trên **Google Antigravity**, viết kịch bản Prompting điều phối thử nghiệm Agent phân tích một tập dữ liệu 5 Lead mẫu.

---

## 4. Dữ liệu đầu vào

Bộ dữ liệu thực hành đã được đóng gói sẵn tại thư mục `datasets/` của buổi học:
- **Tệp dữ liệu khách hàng tiềm năng:** `datasets/fpt_telecom_leads.csv`
- **Từ điển dữ liệu & Quy tắc chấm điểm:** `datasets/DATA_DICTIONARY.md`

---

## 5. Các bước thực hiện

### Bước 1: Phân tích Quy trình Hiện tại & Thiết lập Khung GIC-IO (15 phút)
1. Xác định bài toán nghiệp vụ hiện tại: Điểm nghẽn ở đâu? Chi phí lãng phí là gì?
2. Điền đầy đủ thông tin vào khung 5 thành tố GIC-IO:
 - **Goal:** Mục tiêu cụ thể cần đạt.
 - **Inputs:** Cấu trúc dữ liệu đầu vào.
 - **Constraints:** Ràng buộc nghiệp vụ (ví dụ: Phải nhận diện chính xác vai trò ra quyết định, không phân bổ khách hàng cá nhân cho chuyên viên cao cấp).
 - **Outputs:** Bảng xếp hạng Lead phân loại (Hot / Warm / Disqualified) kèm lý do và kế hoạch tiếp theo.
 - **Context:** Môi trường B2B của FPT SmartBiz.

### Bước 2: Thiết kế Sơ đồ Phân rã Nhiệm vụ (Task Decomposition) (15 phút)
Phân rã quy trình thành 3 nhiệm vụ con tuần tự:
- **Nhiệm vụ con 1 - Data Enrichment & Filtering:** Làm sạch dữ liệu, nhận diện và loại bỏ ngay các Lead không phù hợp (Disqualified: sinh viên, shop cá nhân siêu nhỏ không khớp chân dung B2B).
- **Nhiệm vụ con 2 - BANT Scoring & Segmentation:** Chấm điểm Lead Score (thang 100) dựa trên Quy mô nhân sự (tối đa 30 điểm), Vai trò người liên hệ (tối đa 30 điểm), và Nhu cầu thực tế (tối đa 40 điểm). Phân hạng:
 - Hot Lead: Điểm >= 75
 - Warm Lead: 50 <= Điểm < 75
 - Cold / Unqualified: Điểm < 50
- **Nhiệm vụ con 3 - Action Routing:** Chỉ định hành động tiếp theo cho từng phân nhóm:
 - Hot Lead: Chuyển thẳng Giám đốc Kinh doanh gọi điện trong 15 phút.
 - Warm Lead: Gửi email giải pháp chuyên sâu và hẹn Demo trực tuyến.
 - Disqualified: Gửi email cảm ơn và cung cấp tài nguyên học tập/dùng thử miễn phí.

### Bước 3: Thao tác Khởi tạo và Vận hành Agent trên Google Antigravity (15 phút)

1. **Khởi tạo và Mở Không gian làm việc (Open Workspace):**
   - Khởi động phần mềm **Google Antigravity**.
   - Chọn menu `File` -> `Open Folder...` (hoặc phím tắt `Ctrl + K, Ctrl + O`), trỏ trực tiếp vào thư mục bài tập của buổi học: `AI301 - AI Agent/Session 01 - Tư duy AI Agent và ứng dụng trong doanh nghiệp/`.
   - Quan sát cây thư mục bên trái (File Explorer): Xác nhận tệp dữ liệu khách hàng `datasets/fpt_telecom_leads.csv` và `datasets/DATA_DICTIONARY.md` đã sẵn sàng trong Workspace.

2. **Soạn thảo Kịch bản Lệnh Phân rã (Prompting with Task Decomposition):**
   - Mở cửa sổ hội thoại chính (**Agent Chat Panel**) ở góc phải giao diện.
   - Sao chép và dán kịch bản lệnh nghiệp vụ có cấu trúc sau vào ô chat:
     ```text
     Bạn là Trợ lý AI Phân loại Khách hàng Tiềm năng (Sales Lead Qualification Agent) của FPT SmartBiz.
     Nhiệm vụ của bạn:
     1. Hãy đọc dữ liệu 5 Lead mẫu trong tệp datasets/fpt_telecom_leads.csv (các mã từ LD-2024-001 đến LD-2024-005).
     2. Tham chiếu quy tắc chấm điểm BANT tại datasets/DATA_DICTIONARY.md:
        - Quy mô nhân sự (tối đa 30 điểm).
        - Chức danh người liên hệ (tối đa 30 điểm).
        - Nhu cầu và ngân sách (tối đa 40 điểm).
     3. Phân loại 5 Lead thành 3 nhóm: Hot Lead (>= 75 điểm), Warm Lead (50-74 điểm), và Disqualified (< 50 điểm).
     4. Xuất kết quả dưới dạng bảng Markdown chi tiết gồm các cột: Mã Lead, Tên người liên hệ, Doanh nghiệp, Điểm BANT, Xếp hạng, Hành động tiếp theo đề xuất.
     ```

3. **Quan sát Vết Thực thi Chu trình ReAct của Agent (Execution Trace):**
   - Nhấn `Enter` để phát lệnh và quan sát các bước tự động trong bảng Trace:
     - Thẻ `[Thinking]`: Agent phân tích các yêu cầu và lập kế hoạch đọc file CSV.
     - Thẻ `[Tool Call]`: Agent tự động kích hoạt công cụ `read_file` trỏ vào `datasets/fpt_telecom_leads.csv`.
     - Thẻ `[Observation]`: Agent đọc nội dung tệp dữ liệu trả về và trích xuất thông tin 5 Lead.
     - Thẻ `[Response]`: Agent tính toán điểm số và hiển thị bảng Markdown kết quả.

4. **Kiểm tra và Đối soát Kết quả Đầu ra:**
   - Đối chiếu kết quả phân loại của Agent:
     - Lead LD-2024-001 (Việt Logistics, 250 người, Giám đốc Vận hành): Đạt chuẩn Hot Lead.
     - Lead LD-2024-002 (Shop Xinh Mai, cá nhân, ngân sách thấp): Phân loại Disqualified.
     - Lead LD-2024-004 (Sinh viên hỏi tài liệu): Phân loại Disqualified ngay lập tức.
   - Sao chép bảng kết quả vào báo cáo thực hành của bạn.

---

## 6. Sản phẩm Bàn giao & Tiêu chí Đánh giá
Sinh viên nộp 01 file báo cáo định dạng Markdown (`AI301_S01_Lab_HoVaTen_MSV.md`) bao gồm:
- Bản mô tả khung GIC-IO của bài toán.
- Sơ đồ hoặc bảng phân rã chuỗi nhiệm vụ con kèm công thức chấm điểm.
- Bảng kết quả phân loại 5 Lead mẫu thực thi từ Google Antigravity.
- Nhận xét ngắn gọn về trải nghiệm vận hành Agentic Workflow so với việc xử lý thủ công.

---

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1: Phân tích đúng bài toán kinh doanh và xác định chuẩn dữ liệu đầu vào/đầu ra (3.0 điểm).
- Tiêu chí 2: Thiết kế quy trình xử lý và câu lệnh (Prompt) cho AI Agent rõ ràng, đúng các bước hướng dẫn (4.0 điểm).
- Tiêu chí 3: Kết quả chạy thử nghiệm trên Google Antigravity chính xác, trình bày báo cáo sạch đẹp và có nhận xét thực tế (3.0 điểm).

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

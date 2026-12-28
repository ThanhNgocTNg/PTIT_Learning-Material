# Kịch Bản Triển Khai & Điều Phối Học Phần Dự Án 10 Buổi — Chuẩn `PRJ301/PRJ303`

> Tài liệu này hướng dẫn cách vận hành thực tế trên lớp, cơ chế giao – nhận – chấm sản phẩm qua 10 phiên làm việc, nghệ thuật coaching Socratic không lộ đáp án và quy trình tổ chức Hội đồng Bảo vệ Demo Day.

---

## 1. Chuẩn Bị & Đóng Gói Trước Học Kỳ (`Pre-Course Packaging`)

1. **Tách biệt tuyệt đối 2 gói lưu trữ:**
   - **Gói `Giảng viên/` (Lưu nội bộ Hội đồng bộ môn):** `01_Đáp án vấn đề ẩn.docx`, `02_Kế hoạch giảng dạy 10 buổi.docx`, `03_Rubric và vai trò.docx`.
   - **Gói `Bộ đề theo ngành/` (Phát cho từng nhóm sau khi chốt phân case ở Buổi 1):** Mỗi ngành đóng gói thành 1 thư mục (hoặc 1 file `.zip` trong `phat_cho_sinh_vien/`) gồm đúng 4 thành phần: `01_Ho_so_moi_tu_van_RFP.docx`, `02_Hướng dẫn từng buổi/` (10 file), `03_Mẫu báo cáo tiến độ/` (10 biểu mẫu ngang), và `datasets/` (`ERD.md` + `data_dictionary.md` + `8–13` file `.csv`).
2. **Quy mô lớp & Phân bổ đề không trùng lặp:**
   - Một lớp tiêu chuẩn `40–45 sinh viên` chia thành **`8–9 nhóm` × `5 sinh viên/nhóm`**.
   - Với `9 bộ đề theo ngành`, **mỗi nhóm trong lớp nhận 1 doanh nghiệp/ngành riêng biệt** (đăng ký 3 nguyện vọng ở Buổi 1, bốc thăm nếu trùng) → triệt tiêu hoàn toàn hiện tượng chép bài liên nhóm và biến các buổi Review chéo / Demo Day thành diễn đàn học hỏi đa ngành cực kỳ sôi nổi.

---

## 2. Cấu Trúc Vận Hành 3 Nhịp Mỗi Buổi Học (`3,5 – 4 giờ/buổi`)

Thời gian trên lớp **không dùng để giảng lại lý thuyết dài dòng**, mà vận hành như **Phòng Điều hành Dự án Tư vấn (`Consulting War-Room`)**:
1. **Nhịp 1 — Mini-Lecture / Kích hoạt khung phương pháp (`20 – 30 phút`):** Nhắc nhanh công cụ/nguyên lý cốt lõi của học phần tích hợp gắn với buổi đó (ví dụ: Buổi 2 nhắc `BA201` BPMN & phân biệt triệu chứng vs. nguyên nhân; Buổi 4 nhắc `DA301` 6 chiều Data Quality; Buổi 6 nhắc `BI301` Star Schema & 3 tầng Dashboard; Buổi 7 nhắc `AI301` Agent Design Canvas & 4 sơ đồ luồng `SP6`).
2. **Nhịp 2 — Workshop Nhóm & Coaching Tại Bàn (`120 – 150 phút`):**
   - Các nhóm làm việc trực tiếp trên dữ liệu và biểu mẫu của doanh nghiệp mình; phần lớn khối lượng xử lý sâu được tiếp tục hoàn thiện ngoài giờ.
   - Giảng viên đi vòng qua từng nhóm kiểm tra tiến độ và gỡ vướng theo **Nguyên tắc Coaching Socratic**: chỉ đặt câu hỏi gợi mở chiều phân tích (*"Em đã tách chỉ số này theo thời gian để tìm điểm gãy chưa? Điểm gãy đó trùng với sự kiện nào trong RFP?"*, *"Bảng nào có cả kế hoạch và thực tế?"*, *"Đọc thử 50 đánh giá 1–2 sao gần nhất bằng AI xem chủ đề nào lặp lại?"*), **tuyệt đối không tiết lộ đáp án vấn đề ẩn trước Buổi 10**.
3. **Nhịp 3 — Stand-up / Phản biện Chéo / Checkpoint (`15 – 60 phút`):**
   - Buổi thường (`15–30'`): Stand-up nhanh (*Đã làm gì – Vướng gì – Việc tuần tới*) hoặc hoạt động ghép cặp phản biện chéo giữa 2 nhóm khác ngành.
   - Buổi Checkpoint (`Buổi 4` và `Buổi 7`, `60'`): Mỗi nhóm trình bày `7–8 phút` + `3 phút` giảng viên phản biện/chốt phạm vi ngay trên lớp.

---

## 3. Các Hoạt Động Sư Phạm Đắt Giá Trong Từng Giai Đoạn

### Giai đoạn 1: Khởi động, Thấu hiểu Nghiệp vụ & Chiến lược (`Buổi 1 – Buổi 3`)
- **Buổi 1 (Teaser & Team Charter):** Giảng viên chiếu 9 slide "teaser" cho 9 doanh nghiệp, chốt 5 vai trò trong `Team Charter` (`PM/Strategy`, `BA`, `Data`, `BI`, `AI Agent`), quán triệt kỷ luật *"Doanh nghiệp thật – Tình huống & dữ liệu giả định"* và kích hoạt Nhật ký tự học hằng tuần (`SKL105`).
- **Buổi 2 (Role-Play Phỏng vấn Lãnh đạo Doanh nghiệp):** Giảng viên/Trợ giảng đóng vai người ký RFP và 1–2 Trưởng bộ phận cho từng nhóm phỏng vấn `10–12 phút` (có thể dựng sẵn 1 AI Chatbot nạp hồ sơ RFP để sinh viên tập hỏi trước khi phỏng vấn thật!). Sau phỏng vấn, nhóm vẽ BPMN `AS-IS` và ánh xạ từng Pain Point vào bảng CSV nào có thể kiểm chứng được.
- **Buổi 3 (Nghiên cứu Thị trường Thật & Cây KPI):** Bắt buộc nhóm tra cứu báo cáo ngành công khai để lập bảng Benchmark `>= 5` chỉ số thật của ngành so với dữ liệu dự án, chấm điểm Trưởng thành số 6 trụ cột (1–5 có bằng chứng), vẽ Cây KPI từ mục tiêu Tài chính xuống Vận hành và ghép cặp **Review chéo KPI** giữa 2 nhóm.

### Giai đoạn 2: Làm sạch Dữ liệu, Khám phá Vấn đề ẩn & Xây Hệ thống BI (`Buổi 4 – Buổi 6`)
- **Buổi 4 (`CHECKPOINT 1` – Làm sạch Dữ liệu có Kiểm chứng với AI):**
  - Nhóm kiểm toán đủ 6 chiều chất lượng trên toàn bộ `8–13` bảng, lưu thành bảng sạch mới (không ghi đè gốc, ưu tiên gắn cờ `is_valid`, `is_duplicate`), ghi đầy đủ `Data Cleaning Log` (số dòng trước/sau, tác động số liệu) và `Prompt Log` (**bắt buộc có ít nhất 01 ví dụ AI làm sai mà nhóm phát hiện & sửa lại**).
- **Buổi 5 (Chẩn đoán Nguyên nhân Gốc rễ & "Phiên Phản Biện"):**
  - Mỗi thành viên trong nhóm (kể cả BA, PM, AI) phải trực tiếp đứng tên phân tích ít nhất `01 Insight` trong `SP4`.
  - Cuối buổi tổ chức **Phiên phản biện**: mỗi nhóm tung ra 1 Insight mạnh nhất, nhóm đối diện đặt câu hỏi *"Có cách giải thích nào khác cho con số này không?"* để rèn tư duy nhân quả, chống ngụy biện tương quan.
- **Buổi 6 (Star Schema BI & Usability Test Chéo):**
  - Xây dựng lược đồ hình sao (`>= 2` Fact, `>= 4` Dim + `Dim_Date`), `>= 12` Measures và Dashboard 3 trang.
  - **Usability Test chéo (`30'`):** Thành viên nhóm khác đóng vai Ban Giám đốc ngồi dùng thử Dashboard của nhóm chủ để tự trả lời 3 câu hỏi kinh doanh mà không cần giải thích miệng — chỗ nào lúng túng phải ghi nhận để chỉnh sửa ngay.

### Giai đoạn 3: Kiến trúc Giải pháp TO-BE, AI Agent & Business Case (`Buổi 7 – Buổi 8`)
- **Buổi 7 (`CHECKPOINT 2` – TO-BE, 4 Sơ đồ Luồng `SP6` & Chốt Phạm vi AI Agent):**
  - Điểm đặc sắc của `PRJ301`: Trước khi cho sinh viên bắt tay dựng Agent, bắt buộc vẽ **Bộ 4 sơ đồ luồng vận hành giải pháp (`SP6`)**: (1) Kiến trúc tổng thể, (2) Luồng xử lý dữ liệu & tần suất cập nhật, (3) Flowchart vận hành AI Agent có đủ nhánh ngoại lệ + điểm con người phê duyệt (*Human-in-the-loop*), (4) Swimlane cảnh báo & ra quyết định theo phòng ban.
  - Tại Checkpoint 2, **giảng viên trực tiếp chốt phạm vi AI Agent** với từng nhóm (chặn các đề tài quá rộng không kịp làm hoặc chatbot hỏi đáp chung chung không chạm vào dữ liệu dự án).
- **Buổi 8 (Workshop Song song 3 Mũi nhọn & Kiểm thử An toàn AI):**
  - Nhóm chia 3 mũi chạy song song: (a) Mũi `AI` dựng Agent trên dữ liệu trích xuất sạch & chạy **`>= 15` kịch bản kiểm thử** (gồm cả case biên, ngoài phạm vi, *prompt injection*, hỏi dò lộ dữ liệu cá nhân PII) + quay video dự phòng 3–5 phút; (b) Mũi `BA` mô phỏng `>= 2` kịch bản (1 bình thường + 1 ngoại lệ) chạy từng bước qua 4 sơ đồ `SP6`; (c) Mũi `PM/Strategy` lấy đúng con số thiệt hại tiền ở `SP4` tính ROI, Payback và độ nhạy (Xấu / Cơ sở / Tốt) trong khung ngân sách GĐ 1 của RFP.
  - Cuối buổi ghép đôi **Tổng duyệt bấm giờ lần 1** (`10'` trình bày thử/nhóm).

### Giai đoạn 4: Bảo vệ Demo Day & Đóng Vòng Học Tập Sâu (`Buổi 9 – Buổi 10`)
- **Buổi 9 (`DEMO DAY` – Hội đồng Nghiệm thu Đề xuất Tư vấn):**
  - Toàn bộ sản phẩm (`SP1, SP2, SP5, SP6, SP7, SP8`) nộp trước **2 ngày** để Hội đồng đọc trước.
  - Cấu trúc `27 phút/nhóm`: **`12 phút` Trình bày** (mạch SCQA: Tình huống → Phức tạp/Bằng chứng dữ liệu → Giải pháp TO-BE/BI/Agent → Lộ trình & ROI) + **`5 phút` Live Demo** Dashboard & AI Agent trên dữ liệu dự án + **`8 phút` Chất vấn đích danh từng thành viên** + `2 phút` chuyển nhóm. (Lớp 8–9 nhóm chạy trong ~4 giờ hoặc chia 2 hội đồng song song).
  - Khán giả (các nhóm chưa/đã bảo vệ) điền **Phiếu bình chọn chéo** (*Best Insight, Best Dashboard, Best AI Agent, Best Pitch*).
- **Buổi 10 (Công bố "Vấn đề ẩn", Đối chiếu Khoảng trống & Phản tư Cá nhân):**
  - **Khoảnh khắc "Aha!" đắt giá nhất môn học (`40'` đầu):** Giảng viên mở `01_Đáp án vấn đề ẩn` công bố toàn bộ các vấn đề được cài trong mã sinh dữ liệu của 9 doanh nghiệp (nhấn mạnh lại tính giả định). Từng nhóm tự điền bảng đối chiếu: *Vấn đề nào nhóm đã tìm đúng? Vấn đề nào bỏ sót? Chiều phân tích/bảng nào lẽ ra giúp phát hiện?*
  - Tiếp nối bằng nhận xét tổng kết của Hội đồng, **Retrospective nhóm** (`Start – Stop – Continue` + lời cảm ơn đồng đội), **Phiếu đánh giá đồng đẳng ẩn danh** (tính hệ số `clip(0,7; 1,1)`), viết **Phản tư cá nhân `SP9`**, trao giải bình chọn và hướng dẫn đóng gói dự án đã ẩn danh PII lên Portfolio (`CV / LinkedIn / GitHub`).

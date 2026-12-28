---
name: capstone_project_builder
description: Kỹ năng kiến trúc và sản xuất trọn bộ học liệu Môn Dự án Tích hợp Cuối kỳ (Capstone Project - mã môn PRJ101, PRJ202, PRJ301, PRJ303, PRJ404...) theo mô hình Đội Tư vấn Giải quyết Hồ sơ Mời Tư vấn (RFP) đa ngành. Bao gồm Bộ tài liệu Giảng viên (Đáp án vấn đề ẩn, Kế hoạch giảng dạy 10 buổi, Rubric & 5 vai trò + hệ số đồng đẳng) và N Bộ đề theo ngành (Hồ sơ RFP, 10 Hướng dẫn từng buổi, 10 Mẫu báo cáo tiến độ, Hệ sinh thái Dataset đa bảng hàng trăm nghìn dòng có ERD + Data Dictionary + 2 tầng bẫy lỗi chất lượng dữ liệu & vấn đề kinh doanh ẩn).
---

# Kiến trúc Sư phạm & Quy trình Sản xuất Học liệu Dự án Cuối kỳ (`PRJ*`)

> **Nguồn chuẩn hóa:** Đúc kết trực tiếp từ mô hình Dự án Cuối Học kỳ 3 K25 (`PRJ301 / PRJ303 – Dự án Chuyển đổi số và Phân tích dữ liệu kinh doanh`). Áp dụng cho các học phần Dự án tích hợp liên môn (`PRJ101`, `PRJ202`, `PRJ301`, `PRJ303`, `PRJ404`).
>
> **Bộ tài liệu kỹ thuật chi tiết bắt buộc đọc kèm khi triển khai:**
> 1. **Cách trình bày & thông số OOXML Word (`.docx`):** [`references/01_QUY_CHUAN_TRINH_BAY_DOCX.md`](file:///d:/Tài%20nguyên%20học%20tập/.agents/skills/capstone_project_builder/references/01_QUY_CHUAN_TRINH_BAY_DOCX.md) và thư viện dựng `.docx` chuẩn [`scripts/docx_prj_theme.py`](file:///d:/Tài%20nguyên%20học%20tập/.agents/skills/capstone_project_builder/scripts/docx_prj_theme.py).
> 2. **Cách thiết kế & sinh bộ dữ liệu 9 ngành (`800K – 2,6M dòng/case`):** [`references/02_KIEN_TRUC_DU_LIEU_9_NGANH.md`](file:///d:/Tài%20nguyên%20học%20tập/.agents/skills/capstone_project_builder/references/02_KIEN_TRUC_DU_LIEU_9_NGANH.md).
> 3. **Kịch bản triển khai, điều phối lớp học & bảo vệ 10 buổi:** [`references/03_KICH_BAN_TRIEN_KHAI_10_BUOI.md`](file:///d:/Tài%20nguyên%20học%20tập/.agents/skills/capstone_project_builder/references/03_KICH_BAN_TRIEN_KHAI_10_BUOI.md).
> 4. **Kho bản trích xuất mẫu 9 ngành tham chiếu:** `d:\Tài nguyên học tập\references\PRJ301_K25_Model\`.

---

## 1. Triết lý Sư phạm Cốt lõi (5 Trụ cột Thiết kế)

1. **Mô phỏng Đội Tư vấn Độc lập giải bài toán RFP (`Consulting RFP Simulation`):**
   - Sinh viên lập đội **5 thành viên** với **5 vai trò chuyên môn rõ sản phẩm chủ trì** (có thể co giãn 4–6 người), nhận **Hồ sơ Mời Tư vấn (`RFP`)** từ Ban Giám đốc doanh nghiệp và bảo vệ giải pháp đầu tư tại **Demo Day (Buổi 9)**.
2. **Nguyên tắc "Doanh nghiệp thật – Tình huống & Dữ liệu giả định" (`Real Brand, Simulated Scope & Data`):**
   - Thiết kế **8–9 Bộ đề theo ngành khác nhau** (TMĐT, F&B, Logistics, Y tế, Khách sạn, Giáo dục, Bán lẻ tiện lợi, Thời trang, Mỹ phẩm...) gắn với thương hiệu thật tại Việt Nam (*Shopee, Katinat, GHN, Victoria Healthcare, Mường Thanh, VUS, GS25, IVY moda, Cocoon...*).
   - **Phần thật:** Lịch sử doanh nghiệp, thị trường, xu hướng ngành, 3–5 đối thủ cạnh tranh và chỉ số chuẩn ngành (*Benchmark*) là thật — bắt buộc sinh viên tự nghiên cứu từ nguồn công khai và trích dẫn minh bạch.
   - **Phần giả định:** Phạm vi thí điểm, nhân vật lãnh đạo phát biểu trong RFP và toàn bộ dữ liệu CSV là mô phỏng có chủ đích. Bắt buộc đặt **Disclaimer nổi bật** ngay trang đầu RFP, nhắc ở Buổi 1 & Buổi 10, và quy định trừ điểm nếu trình bày phát hiện giả định như sự thật về doanh nghiệp.
   - **Viết trung tính trong RFP (Chống lộ đáp án):** Các nhận định của Trưởng bộ phận trong RFP pha trộn cả **nhận định đúng một nửa, ngộ nhận cảm tính và triệu chứng bề mặt**; các vấn đề nhạy cảm được diễn đạt trung tính để sinh viên buộc phải tự kiểm chứng và khám phá từ dữ liệu.
3. **Hệ sinh thái Dữ liệu Đa bảng Quy mô Lớn với 2 Tầng Bẫy Có Chủ Đích (`2-Layer Engineered Relational Datasets`):**
   - Mỗi bộ đề có **7–11 bảng CSV quan hệ** (quy mô hàng trăm nghìn đến ~1,4 triệu dòng, giai đoạn 2–3 năm) đi kèm **`ERD.md`** (Mermaid `erDiagram` + gợi ý Star Schema `Fact/Dimension` + `Dim_Date`) và **`data_dictionary.md`** (khóa chính, khóa ngoại, kiểu dữ liệu, `% trống` tính tự động từ dữ liệu thật, ví dụ mẫu).
   - **Tầng 1 — 11 Lỗi Chất lượng Dữ liệu Thực tế (theo 6 chiều Data Quality):**
     1. Dòng trùng lặp hoàn toàn (`0,2–0,5%`).
     2. Thực thể trùng khác mã — cùng khách/bệnh nhân/thành viên có 2 mã, tên viết HOA, SĐT biến thể (`1,2–3%`).
     3. Định dạng ngày tháng lẫn lộn `dd/mm/yyyy` xen `ISO yyyy-mm-dd` (`1–5%`).
     4. Tên tỉnh/thành không chuẩn: `"HCM"`, `"Sài Gòn"`, `"tp.hcm"`, `"Ha Noi"`, `"Nha Trang"` thay vì Khánh Hòa (`4–10%`).
     5. Số điện thoại đa định dạng: `+84...`, dấu cách/chấm, mất số `0` đầu (`10–15%`).
     6. Giá trị danh mục lệch hoa/thường: `"Grab"/"GRAB"/"grab food"`, `"FB Ads"/"facebook"` (`1–6%`).
     7. Khoảng trắng thừa đầu/cuối chuỗi (`3–5%`).
     8. Giá trị thiếu có phân biệt **thiếu tự nhiên** (ví dụ `voucher_code` trống ở đơn không dùng mã, `delivered_date` trống ở đơn hủy, chỉ 70% đơn cân lại) và **thiếu do lỗi thu thập** (`unit_cost`, `email`, `province`).
     9. Giá trị vô lý cực đoan: số lượng âm/quá lớn, đơn giá `= 0`, ngày sinh `1900-01-01`/`2099-01-01`, thời gian pha chế âm (`< 0,1%`).
     10. Sai logic thời gian: `delivered_date < shipped_date` (`~0,3%`).
     11. Khóa ngoại mồ côi hoặc lệch chữ hoa/thường (`SKU99999`, mã voucher viết thường).
   - **Tầng 2 — 6 đến 8 "Vấn đề kinh doanh ẩn" (`Hidden Business Problems`) + Cơ hội + Mùa vụ:**
     - Được cài trực tiếp vào script sinh dữ liệu (`generators/gen_XX_*.py`) với seed cố định.
     - Bắt buộc phải **kết nối liên bảng (`JOIN`) + cắt theo điểm gãy thời gian (`Before/After event`) + phân tích Cohort/RFM/Funnel/Pareto/Text Reviews** mới phát hiện được (ví dụ: đổi hãng vận chuyển giá rẻ từ 07/2024 làm vọt tỷ lệ trễ ở Miền Trung; chiến dịch voucher săn sale CAC rẻ nhưng retention lần 2 cực thấp gây biên âm; mở cửa hàng mới gây ăn mòn *cannibalization* cửa hàng cũ; bản cập nhật iOS làm sập phễu thanh toán 10 tuần; lô sản phẩm công thức v2 gây kích ứng; nghi vấn thu ngân hủy bill tiền mặt ca tối...).
     - Mỗi vấn đề ẩn đều dẫn tự nhiên tới **định lượng thiệt hại tài chính (VNĐ/năm)** cho *Business Case* và gợi mở **bài toán AI Agent thực chất** (tránh chatbot hỏi đáp chung chung "cho có").
4. **Tự do Công cụ nhưng Nghiêm ngặt Phương pháp & Minh bạch AI (`Tool-Agnostic, Method-Strict & AI-Audited`):**
   - Sinh viên tự chọn công cụ (Excel/Power Query, SQL, Python, Power BI, n8n/Dify/Coze/Copilot Studio, AI Agents...), nhưng **mọi con số phải tái lập được**, có **Prompt Log**, bảo mật PII (không đưa họ tên/SĐT/email thô lên AI công cộng), và bắt buộc ghi nhận **ít nhất 1 tình huống AI làm sai mà nhóm phát hiện & sửa lại**.
5. **Tích hợp Liên môn Xuyên suốt Học kỳ (`Cross-Course Integration`):**
   - Kết nối thực chất các học phần đã/đang học thành 1 chuỗi giá trị duy nhất: `SKL103` (Teamwork) + `SKL105` (Tự học & Phản tư) + `BA201/MAN104` (AS-IS/TO-BE, BPMN, User Story) + `MAN107/DTB` (Trưởng thành số, Cây KPI, Lộ trình & ROI) + `DA201/202/301` (Data Quality, Chẩn đoán với AI) + `BI301` (Star Schema, Dashboard 3 tầng) + `AI301` (Agent Design Canvas, Guardrails, 15+ Test Cases) + `SKL104` (Thuyết trình Bảo vệ).

---

## 2. Cấu trúc Thư mục Chuẩn của Học phần Dự án (`PRJ*`)

```text
[Mã môn PRJ] - [Tên Học phần Dự án]/
├── Giảng viên/                                      (⛔ Tuyệt mật với SV — Chỉ dành cho GV & Hội đồng)
│   ├── 01_Đáp án vấn đề ẩn.docx                     (Bảng tổng hợp lỗi DQ chung + 6-8 vấn đề ẩn/case + bằng chứng + độ lớn + Câu hỏi gợi mở Socratic)
│   ├── 02_Kế hoạch giảng dạy 10 buổi.docx           (Kịch bản điều phối phút-theo-phút 10 buổi, lịch nộp SP1-SP9, hướng dẫn Demo Day & Công bố đáp án)
│   └── 03_Rubric và vai trò.docx                    (5 vai trò nhóm, cơ cấu điểm 70/30, hệ số đóng góp 0.7-1.1, Rubric SP1-SP9, khung trừ điểm)
└── Bộ đề theo ngành/                                (8–9 bộ đề đa ngành để phân bổ không trùng lặp trong 1 lớp 40–45 SV)
    ├── 01_[ThươngHiệu]_[Ngành]/
    │   ├── 01_Ho_so_moi_tu_van_RFP.docx             (Hồ sơ mời tư vấn 12 mục chuẩn + Phụ lục ghi chú học thuật cho SV)
    │   ├── 02_Hướng dẫn từng buổi/                  (10 file hướng dẫn thực thi chi tiết gắn riêng cho doanh nghiệp/ngành đó)
    │   │   ├── Buoi_01_Khoi_dong_Team_Charter.docx
    │   │   ├── Buoi_02_Phan_tich_hien_trang_ASIS.docx
    │   │   ├── Buoi_03_Chien_luoc_so_va_KPI.docx
    │   │   ├── Buoi_04_Chat_luong_du_lieu_Checkpoint1.docx
    │   │   ├── Buoi_05_Insight_log.docx
    │   │   ├── Buoi_06_Mo_hinh_du_lieu_va_Dashboard.docx
    │   │   ├── Buoi_07_TOBE_va_Thiet_ke_Agent_Checkpoint2.docx
    │   │   ├── Buoi_08_Agent_Test_va_Business_case.docx
    │   │   ├── Buoi_09_Bao_ve_Demo_Day.docx
    │   │   └── Buoi_10_Tong_ket_va_Phan_tu.docx
    │   ├── 03_Mẫu báo cáo tiến độ/                  (10 biểu mẫu bàn giao điền sẵn khung bảng & checklist khớp 1-1 với 10 buổi)
    │   │   └── Phien_01..10_[Ten_Phien].docx
    │   └── datasets/                                (Hệ sinh thái dữ liệu đa bảng chưa làm sạch)
    │       ├── ERD.md                               (Sơ đồ Mermaid erDiagram + giải thích khóa + gợi ý Star Schema)
    │       ├── data_dictionary.md                   (Danh mục bảng, PK/FK, kiểu, % trống thực tế, giá trị ví dụ)
    │       └── [7–11 bảng dữ liệu].csv              (UTF-8 BOM, quy mô lớn thực tế)
    └── 02_[ThươngHiệu]_[Ngành]/ ... 09_[ThươngHiệu]_[Ngành]/
```

---

## 3. Lộ trình 10 Phiên Làm việc & Chuỗi 9 Sản phẩm Bàn giao (`SP1 – SP9`)

### Nhịp điều phối chuẩn mỗi buổi (3,5 – 4 giờ):
1. **Mini-lecture / Nhắc lại kiến thức nền (20–30 phút):** Ôn nhanh khung phương pháp của học phần tích hợp tương ứng.
2. **Workshop nhóm & Coaching tại bàn (120–150 phút):** Giảng viên đi từng nhóm gỡ vướng bằng **câu hỏi gợi mở Socratic** (tuyệt đối không nói thẳng đáp án vấn đề ẩn), hoặc đóng vai lãnh đạo doanh nghiệp cho sinh viên phỏng vấn (*Role-play* ở Buổi 2).
3. **Review / Stand-up / Phản biện chéo (15–30 phút):** Báo cáo nhanh, ghép cặp review chéo KPI, Usability Test chéo Dashboard, hoặc chấm Checkpoint.

### Ma trận 10 Buổi × 9 Sản phẩm (`SP1 – SP9`):
- **Buổi 1 (Khởi động & Team Charter):** Phân nhóm 5 vai trò, nhận RFP & Datasets, khám phá sơ bộ, ký Team Charter & lập kế hoạch dự án.
- **Buổi 2 (Khảo sát & Phân tích hiện trạng AS-IS):** Phỏng vấn Role-play doanh nghiệp, Stakeholder Map, vẽ BPMN `AS-IS`, lập bảng Pain Points đối chiếu bảng dữ liệu kiểm chứng, Data Profiling nhanh.
- **Buổi 3 (Thị trường, Chiến lược số & Cây KPI):** Nghiên cứu thị trường & 3–5 đối thủ thật + Benchmark `>= 5` chỉ số (có nguồn), chấm Trưởng thành số 6 trụ cột (1–5), xây Cây KPI & Từ điển KPI, viết 5–8 giả thuyết kinh doanh.
- **Buổi 4 (Làm sạch Dữ liệu với AI · `CHECKPOINT 1`):** Kiểm toán 6 chiều chất lượng (`>= 8–10` loại lỗi), làm sạch có kiểm chứng (lưu bảng mới, ưu tiên gắn cờ, không ghi đè gốc), ghi `Data Cleaning Log` + `Prompt Log` (kèm ví dụ AI sai). Bảo vệ Checkpoint 1 (7–8 phút/nhóm). *Nộp: `SP1 nháp`, `SP2 nháp`, `SP3 hoàn chỉnh`.*
- **Buổi 5 (Phân tích Khám phá & Chẩn đoán với AI):** Drill-down đa chiều, Cohort, RFM, Funnel, Pareto, Before/After, gom chủ đề Review bằng AI. Phiên phản biện chéo. *Đầu ra: `Insight Log >= 5 insights` (ít nhất 3 nguyên nhân gốc rễ + định lượng tiền).*
- **Buổi 6 (Mô hình Dữ liệu & Dashboard BI):** Xây Star Schema (`>= 2` Fact, `>= 4` Dim + `Dim_Date`), `>= 12` Measures bám cây KPI, Dashboard 3 trang (Điều hành, Chuyên sâu, Cảnh báo vận hành) + Usability Test chéo.
- **Buổi 7 (Quy trình TO-BE, Luồng Giải pháp & Thiết kế AI Agent · `CHECKPOINT 2`):** Vẽ BPMN `TO-BE`, User Stories (`Given-When-Then`), chấm ma trận chọn Use Case AI Agent (`Giá trị × Khả thi × Rủi ro`), điền `Agent Design Canvas`, vẽ **4 sơ đồ luồng `SP6`** (Kiến trúc tổng thể, Luồng dữ liệu, Luồng AI Agent có nhánh ngoại lệ & Human-in-the-loop, Swimlane cảnh báo). Giảng viên chốt phạm vi Agent vừa sức. *Nộp: `SP4`, `SP5 v1`, `SP6 nháp`.*
- **Buổi 8 (Xây dựng & Kiểm thử AI Agent, Mô phỏng Kịch bản & Business Case):** Build Agent chạy thật trên dữ liệu dự án, kiểm thử `>= 15` test cases (bình thường, biên, ngoài phạm vi, prompt injection, hỏi lộ PII), mô phỏng `>= 2` kịch bản trên 4 sơ đồ `SP6`, lập lộ trình 12–18 tháng + ROI & độ nhạy, tổng duyệt nhóm đôi. *Nộp 2 ngày trước Buổi 9: Trọn bộ `SP1, SP2, SP5, SP6, SP7, SP8`.*
- **Buổi 9 (`DEMO DAY` – Bảo vệ trước Hội đồng):** Mỗi nhóm ~25–27 phút (`12'` Pitch mạch Tình huống–Phức tạp–Giải pháp + `5'` Live Demo Dashboard & AI Agent + `8'` Hội đồng chất vấn đích danh từng thành viên). Các nhóm dưới khán đài chấm bình chọn chéo.
- **Buổi 10 (Tổng kết, Công bố Vấn đề ẩn & Phản tư):** Giảng viên công bố bảng **Vấn đề ẩn** để các nhóm tự đối chiếu vì sao tìm ra/bỏ sót; Retrospective (`Start–Stop–Continue`); Đánh giá đồng đẳng ẩn danh; Phản tư cá nhân & đóng gói Portfolio CV/LinkedIn/GitHub. *Nộp: Bản cuối kèm bảng "Ý kiến Hội đồng – Cách xử lý" + `SP9` Hồ sơ cá nhân.*

---

## 4. Cơ chế Phân vai & Đánh giá Chống "Đi nhờ nhóm" (Anti-Free-Riding Governance)

- **5 Vai trò chuẩn trong đội 5 sinh viên:**
  1. **Trưởng nhóm & Chiến lược số (`PM/Strategy`):** Chủ trì `SP2`, điều phối `SP8`.
  2. **Chuyên viên Phân tích Nghiệp vụ (`BA`):** Chủ trì `SP1`, đồng chủ trì `SP6`.
  3. **Kỹ sư & Phân tích Dữ liệu (`Data`):** Chủ trì `SP3`, đồng chủ trì `SP4`.
  4. **Chuyên viên `BI`:** Chủ trì `SP5`, đồng chủ trì `SP4`.
  5. **Kỹ sư `AI Agent`:** Chủ trì `SP7`, đồng chủ trì `SP6`.
  *(Mỗi thành viên bắt buộc trực tiếp phân tích ít nhất 01 Insight trong `SP4` và trực tiếp trình bày + trả lời chất vấn tại Demo Day).*
- **Cấu trúc điểm `70% Nhóm – 30% Cá nhân` kèm Hệ số đóng góp:**
  - **Điểm Nhóm (`70%`):** `Checkpoint 1 (5%)` + `Checkpoint 2 (5%)` + `Bộ sản phẩm SP1–SP7 (45%: SP1 5%, SP2 7%, SP3 6%, SP4 9%, SP5 7%, SP6 5%, SP7 6%)` + `Báo cáo & Bảo vệ SP8 (15%)`.
  - **Hệ số đóng góp cá nhân:** `Điểm nhóm quy đổi = Điểm nhóm × clip(% đóng góp đồng đẳng ÷ 20%, 0.7, 1.1)`.
  - **Điểm Cá nhân (`30%`):** `Hoàn thành vai trò chính (10%)` + `Trả lời chất vấn đích danh (7%)` + `Hồ sơ học tập & phản tư SP9 (8%)` + `Điểm đồng đẳng (5%)`.
- **Kỷ luật Học thuật & Khung Trừ điểm Bắt buộc:**
  - Số liệu không tái lập được theo phương pháp mô tả: **`-20%`** điểm sản phẩm.
  - Dùng AI không khai báo hoặc đưa số liệu do AI tự "bịa" vào báo cáo: **`-30%`** điểm sản phẩm.
  - Để lộ dữ liệu cá nhân thô (họ tên, SĐT, email) lên slide/báo cáo hoặc công cụ AI công cộng: **`-5%`** điểm nhóm.
  - Trình bày dữ liệu giả định như sự thật về doanh nghiệp thật: **`-10%`** điểm nhóm.

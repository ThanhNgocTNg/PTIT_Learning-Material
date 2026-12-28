# PTIT x Rikkei Education — Kho Học Liệu & Hệ Sinh Thái AI Agent

Kho lưu trữ tập trung toàn bộ học liệu đào tạo (khóa **QTKD K25 & K26**), Khung chương trình (`PMs`), bộ kỹ năng AI Agent (`.agents/skills`), quy chuẩn học thuật và các script tự động hóa sản xuất / kiểm định / đồng bộ LMS.

> **LƯU Ý CHO MỌI AI AGENT (Antigravity, Claude Code, Codex, Cursor, Gemini CLI...):**  
> Trước khi thực hiện **bất kỳ thao tác đọc/sửa/sản xuất học liệu nào**, Agent **BẮT BUỘC** đọc lần lượt 3 tài liệu gốc sau:
> 1. `GEMINI.md` — Giới hạn phạm vi làm việc, chính sách Zero-Deletion & Backup bắt buộc.
> 2. `.agents/AGENTS.md` — Tiêu chuẩn sản xuất học liệu LMS thống nhất (K25 & K26) & Điều hướng kỹ năng (Anti-Confusion Skill Routing).
> 3. `QUY_CHUAN_TU_NGU_HOC_THUAT.md` — Danh mục từ cấm, quy chuẩn văn phong học thuật tiếng Việt.
> 4. `.agents/DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md` — Danh mục chi tiết toàn bộ kỹ năng chuyên môn.

---

## 1. Cấu trúc Thư mục Repo

```text
PTIT_Learning-Material/
├── README.md                         # Hướng dẫn tổng quan & quy trình đa Agent (file này)
├── GEMINI.md                         # Quy tắc bảo vệ dữ liệu (Zero-Deletion & Backup)
├── QUY_CHUAN_TU_NGU_HOC_THUAT.md     # Quy chuẩn ngôn ngữ học thuật & danh mục từ cấm
├── .gitignore                        # Bỏ qua backups/, .env, cache, file tạm & credentials
│
├── .agents/                          # Hệ thống điều phối & bộ Skills chuẩn hóa cho Agent
│   ├── AGENTS.md                     # Quy chuẩn LMS thống nhất & Anti-Confusion Routing
│   ├── DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md
│   └── skills/                       # Toàn bộ SKILL.md theo từng loại học liệu
│
├── PMs/                              # Khung chương trình (Syllabus / Course PM) gốc
│   ├── 01_Course_PMs/
│   └── 02_Outlines_27_Courses/
│
├── learning_material/                # Hệ thống sản xuất & kho học liệu thành phẩm
│   ├── resources/                    # Template chính thức (Lesson quiz 16 cột, Exit quiz 14 cột...)
│   └── output/pms/                   # KHO HỌC LIỆU THÀNH PHẨM DUY NHẤT
│       ├── QTKD K25/                 # SKL104, SKL105, DA301, BI301, ...
│       └── QTKD K26/                 # DA101, AI101, MKT101, MAN101, SEL101, PRJ101, ...
│
├── Feedback/                         # Toàn bộ file phản hồi giảng viên & báo cáo rà soát
├── references/                       # Tài liệu tham khảo mẫu (vd mô hình PRJ301 K25)
├── scripts/                          # Script Python sản xuất, kiểm định, đồng bộ LMS theo môn
│   ├── by_course/<mã_môn>/           # Script riêng từng môn (da101, ai101, mkt101, prj101, skl104...)
│   └── common_utilities/             # Công cụ kiểm toán dùng chung
└── backups/                          # (Gitignored) Kho sao lưu cục bộ trước khi chỉnh sửa file
```

---

## 2. Quy tắc Bắt buộc cho Mọi Agent (Universal Agent Contract)

1. **Zero-Deletion Policy (Cấm tự ý xóa):**
   - Tuyệt đối không chạy lệnh xóa (`rm`, `del`, `Remove-Item`, `shutil.rmtree`, `git clean -f`...) khi chưa có chỉ đạo trực tiếp bằng văn bản từ User.
   - Khi cần sửa/ghi đè bất kỳ tệp học liệu nào trong `learning_material/output/`, **bắt buộc sao lưu trước** vào `backups/output_bak/<đường_dẫn_tương_đối>` (thư mục `backups/` đã được gitignore).
   - **Cấm tuyệt đối** lưu script `.py`/`.ps1`, file `.tmp`, `.bak` trong `learning_material/output/pms/`.
2. **Anti-Confusion Skill Routing (Chọn đúng Skill theo hệ môn):**
   - **Kỹ năng mềm (`SKL*`, `SSK*`):** Dùng `.agents/skills/soft_skills_material_builder/SKILL.md` — không gượng ép Case Study doanh nghiệp; tập trung tình huống sinh viên/cá nhân và Dự án Cá nhân Tích lũy.
   - **Kinh doanh, Quản trị, Dữ liệu, AI (`MAN*`, `SEL*`, `MKT*`, `DA*`, `BI*`, `AI*`):** Dùng `direct_material_generator` / `qtkd-lesson-generator` + các skill chuyên biệt (`ptit_reading_builder`, `ptit_homework_builder`, `lxd-quiz-architect`, `quizz_session`, `btth-case-study-designer`).
   - **Dự án Tích hợp Cuối kỳ (`PRJ101`, `PRJ202`, `PRJ301`, `PRJ303`...):** Dùng `capstone_project_builder` (2 khối `Giảng viên/` + `Bộ đề theo ngành/`).
   - **Slide PowerPoint (`.pptx`):** Pipeline 3 bước `skill-1-phan-tich-noi-dung-tho` → `skill-2-kien-truc-noi-dung-bai-giang` → `skill-3-thiet-ke-slide-tu-template`.
3. **Tiêu chuẩn LMS Thống nhất (K25 & K26):**
   - **Không sản xuất Entrance Quiz (Quiz Đầu giờ).**
   - **Lesson Quiz (5 câu):** Clone đúng `learning_material/resources/Lesson quiz template.xlsx` (16 cột phẳng).
   - **Exit Quiz (45 câu/buổi):** Clone đúng `learning_material/resources/Exit quiz template.xlsx` (14 cột phẳng + giữ sheet `Huong dan`), phân bố `difficulty`: `10` (18 câu), `11` (15 câu), `6` (12 câu); tỷ lệ độ dài `max/min <= 1.35`; 4 giải thích riêng biệt.
   - **Định dạng Excel Number bắt buộc cho LMS:** Các cột số (`points` cột C, `difficulty` cột E, `isCorrect` cột J) trong file Exit Quiz sau khi sinh bằng `openpyxl` **cần mở và lưu lại qua Microsoft Excel gốc** (hoặc Windows COM `Excel.Application`) với định dạng **Number (`0.00`)** để Excel sinh `sharedStrings.xml` chuẩn và LMS không báo lỗi định dạng `General`.
   - **BTVN (15 bài/buổi = `M1..M5 × BT1..BT3`):** Thứ tự chuẩn `M1=EASY`, `M2=FAIR`, `M3=MEDIUM`, `M4=GOOD`, `M5=EXCELLENT`; Rubric 100% **Bullet List** (cấm bảng Markdown Table `|---|`).
   - **BTTH:** Đủ 4 Task phân tầng Bloom kèm phút; cung cấp cả `.md` và bản Word `.docx` cho `Phieu_Trinh_Bay_Bai_Lam` (không ghi câu nhắc *"Tự đánh giá theo Rubric"* trong phiếu nộp trên LMS); khi đẩy lên LMS phải cắt bỏ phần Rubric và đặt mặc định `isRequired: false`.
4. **Không tự ý đẩy lên LMS:** Chỉ chạy script đồng bộ LMS khi có yêu cầu rõ ràng từ User.
5. **Bảo mật tuyệt đối:** Không bao giờ ghi cứng JWT token, API key, hoặc file credentials vào code/script. Mọi script đều đọc token từ biến môi trường `LMS_TOKEN`.

---

## 3. Cài đặt Môi trường (Quick Start cho Máy mới / Agent mới)

### Bước 1: Clone repo & cấu hình Git trên Windows
```powershell
git clone https://github.com/ThanhNgocTNg/PTIT_Learning-Material.git
cd PTIT_Learning-Material
git config core.quotepath false
git config core.longpaths true
```

### Bước 2: Cài đặt Python & thư viện cần thiết
Yêu cầu **Python 3.10+**:
```powershell
pip install openpyxl python-docx
```
*(Nếu chạy trên Windows có cài Microsoft Excel, có thể dùng PowerShell COM `Excel.Application` để lưu chuẩn định dạng Number `0.00` cho file `.xlsx` trước khi import LMS.)*

### Bước 3: Thiết lập biến môi trường cho các script đồng bộ LMS (Không commit)
Tạo file `.env` cục bộ (đã nằm trong `.gitignore`) hoặc gán trực tiếp trong phiên PowerShell trước khi chạy script trong `scripts/`:
```powershell
$env:LMS_TOKEN = "<YOUR_LMS_PAT_TOKEN>"
python scripts/by_course/ai101/sync_ai101_to_lms.py
```

---

## 4. Quy trình Làm việc Chung cho Nhiều Agent (Multi-Agent Git Workflow)

Để nhiều Agent (hoặc nhiều máy) cùng vận hành trên repo này mà **không ghi đè lẫn nhau**:

1. **Luôn đồng bộ trước khi bắt đầu task:**
   ```powershell
   git pull --rebase origin main
   ```
2. **Phân vùng theo môn học hoặc dùng nhánh riêng (`branch`) cho từng đợt lớn:**
   - Tránh để 2 Agent chỉnh sửa cùng 1 thư mục môn học (`learning_material/output/pms/.../<Mã môn>/`) song song trên cùng nhánh `main`.
   - Khuyến nghị đặt tên nhánh theo công việc: `feat/<ma_mon>-<noi_dung>` hoặc `fix/<ma_mon>-fb<so>` (ví dụ `fix/da101-fb3`, `feat/skl104-exit-quiz`).
3. **Checklist bắt buộc trước mỗi lần `git commit` & `git push`:**
   - [ ] Kiểm tra `git status` — không có file `.tmp`, `.bak`, `.env`, `backups/` hay file rác trong `learning_material/output/pms/`.
   - [ ] Đảm bảo **0 token/secret** (`eyJ...`, `AIza...`, `ghp_...`) trong các file thay đổi.
   - [ ] Viết commit message rõ mã môn & phạm vi thay đổi (ví dụ: `fix(DA101): update S05-S06 exit quizzes and add BTTH docx templates`).
   - [ ] Chạy `git pull --rebase origin main` rồi `git push`.

---

## 5. Khuyến nghị Prompt Khởi đầu cho Agent Mới

Khi mở một Agent mới (Claude Code, Codex, Cursor, Antigravity...) trên repo này, chỉ cần nhắn câu mở đầu ngắn gọn:

> *"Hãy đọc `README.md`, `GEMINI.md` và `.agents/AGENTS.md` trước để nắm toàn bộ quy chuẩn sản xuất học liệu, cấu trúc thư mục, Anti-Confusion Skill Routing và chính sách bảo vệ dữ liệu của repo này, sau đó thực hiện yêu cầu: [nội dung công việc]."*

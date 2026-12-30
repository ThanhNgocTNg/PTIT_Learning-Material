# PTIT x Rikkei Education — Kho Học Liệu & Hệ Sinh Thái AI Agent

Kho lưu trữ tập trung toàn bộ học liệu đào tạo (khóa **QTKD K25 & K26**), Khung chương trình (`PMs`), bộ kỹ năng AI Agent (`.agents/skills`), quy chuẩn học thuật và các script tự động hóa sản xuất / kiểm định / đồng bộ LMS.

> **Agent mới bắt đầu từ [`AGENTS.md`](AGENTS.md)** ở thư mục gốc: bốn điều phải nhớ, cần đọc gì cho từng việc, skill dùng ở mỗi bước, môn nào đã xong, cách tự kiểm. Tệp này mô tả chi tiết thư mục, luồng công việc và cài đặt.
>
> | Tài liệu | Dùng để |
> | :--- | :--- |
> | [`AGENTS.md`](AGENTS.md) | Điểm vào chung, quy tắc bắt buộc, bảng chọn skill |
> | [`QUY_CHUAN_TU_NGU_HOC_THUAT.md`](QUY_CHUAN_TU_NGU_HOC_THUAT.md) | Từ cấm và từ thay thế |
> | [`HUONG_DAN_VAN_PHONG.md`](HUONG_DAN_VAN_PHONG.md) | Cách dùng từ, viết câu, triển khai từng loại học liệu |
> | [`.agents/AGENTS.md`](.agents/AGENTS.md) | Tiêu chuẩn LMS: số lượng, tên tệp, số cột, thời lượng |
> | [`.agents/DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md`](.agents/DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md) | 26 skill và trạng thái từng skill |
> | [`GEMINI.md`](GEMINI.md) | Phạm vi làm việc, chính sách không xóa và sao lưu |

---

## 1. Định nghĩa Chi tiết Các Folder (Folder Taxonomy & Ownership)

### 1.1. Thư mục Cấp gốc (Root Folders)

| Folder | Vai trò & Nội dung chính | Quyền thao tác của Agent | Lưu ý bắt buộc |
|---|---|---|---|
| **`.agents/`** | Bộ não điều phối Agent: `AGENTS.md`, `DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md` và toàn bộ thư mục `skills/` (`SKILL.md`). | **Đọc bắt buộc**; chỉ sửa khi User yêu cầu cập nhật quy chuẩn/skill. | Không lưu file tạm hay log trong `.agents/`. |
| **`PMs/`** | Kho Khung chương trình (Syllabus / Course PM) gốc đầu vào (`01_Course_PMs/`, `02_Outlines_27_Courses/`). | **Chỉ đọc (Read-Only)** làm nguồn sự thật (Source of Truth) về CLO, Session, Lesson. | Không tự ý sửa PM gốc khi chưa có chỉ đạo. |
| **`learning_material/resources/`** | Các file Template chính thức (`Lesson quiz template.xlsx` 16 cột, `Exit quiz template.xlsx` 14 cột...). | **Chỉ đọc / Clone làm khuôn**. | Không ghi đè file template gốc; luôn clone ra file đích. |
| **`learning_material/output/pms/`** | **Kho học liệu gốc** (bài đọc `.md`, tự luận, quiz, BTTH, BTVN, dataset), chia theo khóa `QTKD K25/` và `QTKD K26/`. Môn đã có thư mục ở đây là đã xong, giữ nguyên. | **Đọc & Ghi** (chỉ ghi sau khi backup bản cũ sang `backups/output_bak/`). | **CẤM tuyệt đối** lưu `.py`, `.ps1`, `.tmp`, `.bak`, `_Archive` bên trong. |
| **`learning_material/output/html/`** | Bài đọc HTML tương tác của môn mới, dựng từ bài đọc `.md` (tạo khi có môn đầu tiên). | **Đọc & Ghi** bằng skill `html-course-builder`. | Không sửa tay tệp HTML đã dựng. Bộ HTML của môn cũ nằm ở repo `PTIT_Readings`. |
| **`learning_material/output/slides/`** | Slide `.pptx` theo buổi của môn mới (tạo khi có môn đầu tiên). | **Đọc & Ghi** bằng skill `rikkei-course-slides`. | Slide môn cũ nằm ở repo `PTIT_Slides`. |
| **`Feedback/`** | Toàn bộ file phản hồi giảng viên, báo cáo đánh giá học liệu (`.xlsx`, `.md`, `.json`) qua các vòng. | **Đọc** làm đầu vào cho Luồng xử lý Feedback; ghi báo cáo tổng hợp khi cần. | Giữ nguyên file feedback gốc của giảng viên. |
| **`references/`** | Học liệu mẫu tham chiếu kiến trúc (ví dụ `PRJ301_K25_Model/` làm chuẩn cho các môn Capstone `PRJ*`). | **Chỉ đọc (Read-Only)**. | Dùng để học cấu trúc/ERD/Rubric chuẩn, không sửa đổi. |
| **`scripts/`** | Mã nguồn Python/PowerShell tự động hóa sản xuất, kiểm định và đồng bộ LMS (`by_course/<mã_môn>/`, `common_utilities/`). | **Đọc & Ghi** thoải mái khi viết script tự động hóa. | **Cấm ghi cứng token/secret**; đọc token từ `$env:LMS_TOKEN`. |
| **`backups/`** *(gitignored)* | Kho sao lưu cục bộ (`backups/output_bak/<đường_dẫn_tương_đối>`). | **Chỉ ghi bản sao lưu trước khi sửa file**. | Không đẩy lên GitHub (đã nằm trong `.gitignore`). |

### 1.2. Cấu trúc Chuẩn bên trong Mỗi Môn Học (`learning_material/output/pms/<Khóa>/<Mã môn - Tên môn>/`)

- **Môn học chuẩn (`MAN`, `MKT`, `SEL`, `DA`, `AI`, `BI`, `SKL`, `SSK`...):**
  ```text
  <Mã môn> - <Tên môn>/
  ├── 00_Tai_Lieu_Chung/            # Glossary, Workbook, Hướng dẫn chung, Rubric tổng (tạo khi môn có)
  └── Session XX - <Tên buổi>/
      ├── Bai_Doc/                  # <Mã>_SXX_LYY_Reading.md (1.200–1.800 từ) + <Mã>_SXX_LYY_Essay.md (3 câu)
      ├── Quiz/                     # <Mã>_SXX_LYY_Quiz.xlsx (5 câu, 16 cột) + <Mã>_SXX_Exit_Quiz.xlsx (45 câu, 14 cột)
      ├── BTTH/                     # Practical_Lab.md + Phieu_Trinh_Bay_Bai_Lam.md & .docx (+ SOP/Handout nếu có)
      ├── BTVN/                     # 15 file: <Mã>_SXX_BTVN_M1..M5_BT1..BT3.md; môn SKL/SSK: 1 file <Mã>_SXX_BTVN.md
      └── Datasets/                 # File CSV UTF-8-SIG + DATA_DICTIONARY.md (+ SOP/Brief nếu có)
  ```
- **Môn Dự án Tích hợp Cuối kỳ (`PRJ101`, `PRJ202`, `PRJ301`, `PRJ303`, `PRJ404`...):**
  ```text
  <Mã môn> - <Tên dự án>/
  ├── Giảng viên/                   # 01_Đáp án vấn đề ẩn, 02_Kế hoạch giảng dạy 10 buổi, 03_Rubric và vai trò
  └── Bộ đề theo ngành/             # 8–9 thư mục ngành: 01_Ho_so_moi_tu_van_RFP.docx, 02_Hướng dẫn 10 buổi,
                                    # 03_Mẫu báo cáo tiến độ (SP1–SP9), datasets/ (CSV + ERD.md + data_dictionary.md)
  ```

---

## 2. Các Luồng Hoạt động Chuẩn (Standard Agent Workflows)

```mermaid
flowchart LR
    PM["PMs/ (Syllabus)"] --> W1["Luồng 1: Sản xuất học liệu"]
    W1 --> OUT["learning_material/output/pms/"]
    FB["Feedback/ (GV review)"] --> W2["Luồng 2: Xử lý Feedback"]
    W2 -->|Backup trước| BAK["backups/output_bak/"]
    W2 --> OUT
    OUT --> QA["Quality Gate + Excel COM Number"]
    QA --> W5["Luồng 5: Bài đọc HTML"]
    QA --> W6["Luồng 6: Slide PowerPoint"]
    W5 -->|Chỉ khi User yêu cầu| W3["Luồng 3: Đồng bộ LMS"]
    QA -->|Chỉ khi User yêu cầu| W3
    QA --> W7["Luồng 7: Git Pull / Commit / Push"]
```

### Luồng 1: Sản xuất Mới Trọn bộ Học liệu 1 Môn học
1. **Nạp đầu vào:** Đọc Khung chương trình trong `PMs/` để chốt danh sách Session, Lesson, CLO, thời lượng (Lý thuyết vs Thực hành).
2. **Định tuyến Skill (Anti-Confusion Routing):**
   - `SKL* / SSK*` → `soft_skills_material_builder`
   - `MAN* / MKT* / SEL* / DA* / AI* / BI*` → `direct_material_generator` + `ptit_reading_builder` + `ptit_homework_builder` + `lxd-quiz-architect` + `quizz_session` + `btth-case-study-designer`
   - `PRJ*` → `capstone_project_builder`
3. **Sản xuất vào `learning_material/output/pms/<Khóa>/<Mã môn>/`:** Tuân thủ đúng cấu trúc 5 thư mục con (`Bai_Doc`, `Quiz`, `BTTH`, `BTVN`, `Datasets`).
4. **Nghiệm thu Quality Gate:** Chạy bộ kiểm định (`learning_material_verifier`, `fact_citation_auditor`, script audit riêng) đảm bảo `0` từ cấm, `0` emoji, `0` rò rỉ kiến thức chưa học, `max/min <= 1.35` cho Quiz, `0` bảng Markdown trong Rubric BTVN.
5. **Chuẩn hóa định dạng Excel gốc:** Mở và lưu lại toàn bộ `*_Exit_Quiz.xlsx` qua Microsoft Excel COM (`Excel.Application`) với định dạng **Number (`0.00`)** cho cột `C` (`points`), `E` (`difficulty`), `J` (`isCorrect`).

### Luồng 2: Tiếp nhận & Xử lý Feedback Giảng viên
1. **Phân tích & Phát hiện xung đột:** Đọc file trong `Feedback/`, đối chiếu trực tiếp với học liệu hiện có trên `learning_material/output/pms/` để tách rõ lỗi thực tế vs mục đã sửa vs xung đột yêu cầu, trình bày phương án để User chốt.
2. **Sao lưu bắt buộc:** Copy toàn bộ file sắp chỉnh sửa sang `backups/output_bak/` (giữ nguyên đường dẫn tương đối).
3. **Thực thi chỉnh sửa có mục tiêu:** Sửa theo đúng phạm vi đã chốt (ví dụ: chỉ sửa nội dung `.md` nếu User tự sửa HTML; giữ nguyên bảng gốc Google Drive IDs nếu chỉ cập nhật dữ liệu; cập nhật đồng thời `.md` và `.docx` cho Phiếu BTTH).
4. **Tái kiểm định:** Chạy lại Quality Gate + lưu Excel COM cho các Quiz đã sửa.

### Luồng 3: Đồng bộ Học liệu lên LMS *(Chỉ chạy khi User yêu cầu)*
1. **Kiểm tra hiện trạng LMS:** Gọi `lms_get_course_outline` để đối chiếu số Session, Lesson, Practice, Homework, Quiz hiện có (tránh tạo trùng lặp).
2. **Quy tắc đẩy chuẩn:**
   - **Bài đọc:** Nếu môn đã có Bài đọc HTML tùy biến trên LMS → giữ nguyên HTML, chỉ cập nhật Essay/Quiz nếu được yêu cầu. Nếu là buổi Thực hành chưa có Lesson → tạo `Lesson 1` chứa Handout/SOP/Data Dictionary để triệt tiêu `SESSION_NO_LESSON`.
   - **BTTH:** Cắt bỏ phần Rubric & nhãn thừa; mặc định đặt `isRequired: false` (không bắt buộc chuẩn bị trước).
   - **BTVN:** Khớp 1-1 theo ID/vị trí hiện có để `lms_update_homework`, không tạo dư bản ghi.
   - **Quiz:** Lesson Quiz gắn trực tiếp vào từng Lesson; Exit Quiz đẩy lên Quiz Bank LMS *(lưu ý: tab Session Quiz cấp buổi học trên web LMS cần import tay file `.xlsx` đã chuẩn hóa Excel Number nếu dùng)*.
3. **Nghiệm thu sau đẩy:** Chạy `lms_check_course` và báo cáo rõ số `errors` / `warnings`.

### Luồng 4: Trích xuất & Báo cáo Dữ liệu Đào tạo từ LMS
- Sử dụng cổng MCP `lms-analytics` / `lms` (`lms_find_courses`, `lms_find_classes`, `lms_list_course_classes`, `lms_class_learning_results`, `lms_class_transcript`, `lms_course_class_statistics`) để tổng hợp tỷ lệ qua/trượt môn, điểm số, chuyên cần, cảnh báo học vụ theo lớp/khóa.

### Luồng 5: Dựng bài đọc HTML tương tác
1. Bài đọc `.md` của môn đã đạt kiểm định và được duyệt.
2. Theo skill `html-course-builder`: lập kế hoạch hoạt động cho cả môn, làm một bài mẫu, rồi mới nhân ra.
3. Dựng bằng bộ khởi tạo vào `learning_material/output/html/<Mã môn>/`; kiểm bằng `validate.js --browser` và xem ảnh chụp.
4. Bản HTML là bản đưa lên LMS. Sửa nội dung thì sửa `.md` trước rồi dựng lại.

### Luồng 6: Thiết kế Slide Bài giảng PowerPoint (`.pptx`)
- Theo skill `rikkei-course-slides`: đọc học liệu của buổi → lập kế hoạch từng trang → dựng từ mẫu `[RE]` → `rikkei_deck.py check` → kết xuất và xem từng trang.
- Lưu tại `learning_material/output/slides/<Mã môn>/<Mã môn>_Session_<NN>.pptx`.
- Bộ `skill-1`, `skill-2`, `skill-3` là phương án dự phòng, chỉ dùng khi người phụ trách yêu cầu dựng theo template khác.

### Luồng 7: Đồng bộ Git Đa Agent (Multi-Agent Collaboration)
- Xem chi tiết tại **Mục 5** bên dưới (`git pull --rebase` → phân vùng theo môn/nhánh → kiểm tra `git status` & 0 secret → `commit` & `push`).

---

## 3. Quy tắc Bắt buộc cho Mọi Agent (Universal Agent Contract)

1. **Zero-Deletion Policy (Cấm tự ý xóa):**
   - Tuyệt đối không chạy lệnh xóa (`rm`, `del`, `Remove-Item`, `shutil.rmtree`, `git clean -f`...) khi chưa có chỉ đạo trực tiếp bằng văn bản từ User.
   - Khi cần sửa/ghi đè bất kỳ tệp học liệu nào trong `learning_material/output/`, **bắt buộc sao lưu trước** vào `backups/output_bak/<đường_dẫn_tương_đối>` (thư mục `backups/` đã được gitignore).
   - **Cấm tuyệt đối** lưu script `.py`/`.ps1`, file `.tmp`, `.bak` trong `learning_material/output/pms/`.
2. **Anti-Confusion Skill Routing (Chọn đúng Skill theo hệ môn):**
   - **Kỹ năng mềm (`SKL*`, `SSK*`):** Dùng `.agents/skills/soft_skills_material_builder/SKILL.md` — không gượng ép Case Study doanh nghiệp; tập trung tình huống sinh viên/cá nhân và Dự án Cá nhân Tích lũy.
   - **Kinh doanh, Quản trị, Dữ liệu, AI (`MAN*`, `SEL*`, `MKT*`, `DA*`, `BI*`, `AI*`):** Dùng `direct_material_generator` / `qtkd-lesson-generator` + các skill chuyên biệt (`ptit_reading_builder`, `ptit_homework_builder`, `lxd-quiz-architect`, `quizz_session`, `btth-case-study-designer`).
   - **Dự án Tích hợp Cuối kỳ (`PRJ101`, `PRJ202`, `PRJ301`, `PRJ303`...):** Dùng `capstone_project_builder` (2 khối `Giảng viên/` + `Bộ đề theo ngành/`).
   - **Bài đọc HTML:** `html-course-builder`.
   - **Slide PowerPoint (`.pptx`):** `rikkei-course-slides`.
3. **Tiêu chuẩn LMS Thống nhất (K25 & K26):**
   - **Không sản xuất Entrance Quiz (Quiz Đầu giờ).**
   - **Lesson Quiz (5 câu):** Clone đúng `learning_material/resources/Lesson quiz template.xlsx` (16 cột phẳng).
   - **Exit Quiz (45 câu/buổi):** Clone đúng `learning_material/resources/Exit quiz template.xlsx` (14 cột phẳng + giữ sheet `Huong dan`), phân bố `difficulty`: `10` (18 câu), `11` (15 câu), `6` (12 câu); tỷ lệ độ dài `max/min <= 1.35`; 4 giải thích riêng biệt.
   - **Định dạng Excel Number bắt buộc cho LMS:** Các cột số (`points` cột C, `difficulty` cột E, `isCorrect` cột J) trong file Exit Quiz sau khi sinh bằng `openpyxl` **cần mở và lưu lại qua Microsoft Excel gốc** (hoặc Windows COM `Excel.Application`) với định dạng **Number (`0.00`)** để Excel sinh `sharedStrings.xml` chuẩn và LMS không báo lỗi định dạng `General`.
   - **BTVN (15 bài/buổi = `M1..M5 × BT1..BT3`):** Thứ tự chuẩn `M1=EASY`, `M2=FAIR`, `M3=MEDIUM`, `M4=GOOD`, `M5=EXCELLENT`; Rubric 100% **Bullet List** (cấm bảng Markdown Table `|---|`). Môn kỹ năng (`SKL`, `SSK`) làm 1 bài mỗi buổi, tệp `<Mã>_SXX_BTVN.md`.
   - **BTTH:** Đủ 4 Task phân tầng Bloom kèm phút; cung cấp cả `.md` và bản Word `.docx` cho `Phieu_Trinh_Bay_Bai_Lam` (không ghi câu nhắc *"Tự đánh giá theo Rubric"* trong phiếu nộp trên LMS); khi đẩy lên LMS phải cắt bỏ phần Rubric và đặt mặc định `isRequired: false`.
4. **Không tự ý đẩy lên LMS:** Chỉ chạy script đồng bộ LMS khi có yêu cầu rõ ràng từ User.
5. **Bảo mật tuyệt đối:** Không bao giờ ghi cứng JWT token, API key, hoặc file credentials vào code/script. Mọi script đều đọc token từ biến môi trường `LMS_TOKEN`.

---

## 4. Cài đặt Môi trường (Quick Start cho Máy mới / Agent mới)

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
pip install -r requirements.txt
```
Dựng bài đọc HTML cần **Node.js 20+**, cài thư viện một lần tại bộ khởi tạo:
```powershell
cd .agents/skills/html-course-builder/assets/reading-starter
npm install
npm run setup-browser   # bỏ qua nếu máy đã có Playwright hoặc Chrome
```
Dựng slide cần cài phông **Montserrat** và có PowerPoint hoặc LibreOffice để kết xuất xem lại. Lệnh cho Linux và danh sách những thứ không có trong repo nằm ở `AGENTS.md` mục 6.

*(Nếu chạy trên Windows có cài Microsoft Excel, có thể dùng PowerShell COM `Excel.Application` để lưu chuẩn định dạng Number `0.00` cho file `.xlsx` trước khi import LMS.)*

### Bước 3: Thiết lập biến môi trường cho các script đồng bộ LMS (Không commit)
Tạo file `.env` cục bộ (đã nằm trong `.gitignore`) hoặc gán trực tiếp trong phiên PowerShell trước khi chạy script trong `scripts/`:
```powershell
$env:LMS_TOKEN = "<YOUR_LMS_PAT_TOKEN>"
python scripts/by_course/ai101/sync_ai101_to_lms.py
```

---

## 5. Quy trình Làm việc Chung cho Nhiều Agent (Multi-Agent Git Workflow)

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

## 6. Khuyến nghị Prompt Khởi đầu cho Agent Mới

Khi mở một Agent mới (Claude Code, Codex, Cursor, Antigravity...) trên repo này, chỉ cần nhắn câu mở đầu ngắn gọn:

> *"Đọc `AGENTS.md` ở thư mục gốc và các tệp mà nó chỉ định cho loại việc này, rồi thực hiện: [việc cần làm, mã môn, buổi]. Phạm vi được sửa: [thư mục]. Có đưa lên LMS không: [không / phần nào]."*

Claude Code, Codex và Cursor tự nạp `AGENTS.md` hoặc `CLAUDE.md`; Gemini CLI nạp `GEMINI.md`, tệp này trỏ về `AGENTS.md`.

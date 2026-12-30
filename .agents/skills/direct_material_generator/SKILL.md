---
name: direct_material_generator
description: >-
  Quy trình điều phối sản xuất học liệu một môn học: nạp PM từ PMs/01_Course_PMs, phân loại hệ môn, chọn skill cho từng loại học liệu,
  lưu vào learning_material/output/pms, kiểm toán chất lượng, và đưa lên LMS khi người phụ trách yêu cầu.
---

# DIRECT MATERIAL GENERATOR — MASTER ORCHESTRATOR WORKFLOW
> **Quy trình chuẩn hóa sản xuất học liệu tự động đa tác nhân (Multi-Agent Production Workflow)**  
> **Áp dụng tại:** thư mục gốc của repo | **Cập nhật:** 10/2026

---

## 🎯 1. MỤC TIÊU VÀ VAI TRÒ
Kỹ năng này biến agent thành một **Master Orchestrator Agent**, chịu trách nhiệm điều phối toàn bộ vòng đời sản xuất học liệu cho một môn học hoặc buổi học cụ thể:
1. **Nạp dữ liệu đầu vào** từ thư mục quy hoạch PM trung tâm.
2. **Nhận diện chính xác hệ môn học** để điều hướng đúng bộ kỹ năng (Skill Routing), **tuyệt đối không nhầm lẫn** giữa môn Kinh doanh và môn Lập trình.
3. **Sản xuất trọn bộ học liệu** theo chuẩn sư phạm PTIT x Rikkei Education và tiêu chuẩn render LMS AI mới nhất.
4. **Xuất bản thành phẩm duy nhất** vào cây thư mục Single Source of Truth (`learning_material/output/pms/`).
5. **Kiểm toán chất lượng (Audit)** và đưa lên LMS qua MCP khi người phụ trách yêu cầu.

---

## 🚀 2. QUY TRÌNH THỰC THI 6 BƯỚC KHÉP KÍN (STANDARD 6-STEP WORKFLOW)

```mermaid
flowchart TD
    Step1["Bước 1: Nạp PM\n(PMs/01_Course_PMs/)"] --> Step2["Bước 2: Phân loại Môn & Điều hướng Skill\n(.agents\\DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md)"]
    Step2 --> Step3["Bước 3: Biên soạn Học liệu Chuẩn\n(Reading, BTVN 7 phần, Quiz 16 cột và 14 cột, Lab)"]
    Step3 --> Step4["Bước 4: Xuất bản Thư mục Đích Chuẩn\n(learning_material\\output\\pms\\[Mã] - [Tên]\\)"]
    Step4 --> Step5["Bước 5: Kiểm toán Chất lượng\n(fair-material-auditor & scripts\\by_course\\)"]
    Step5 -->|Khi được yêu cầu| Step6["Bước 6: Đồng bộ LMS\n(LMS MCP Tools)"]
```

---

### BƯỚC 1: Nạp & Thẩm định Khung Chương trình (PM Intake & Validation)
1. **Vị trí tệp PM đầu vào:**
   - Mở và đọc file Excel chương trình khung chi tiết trực tiếp tại:  
     👉 [**`PMs/01_Course_PMs/[QTKD K25 hoặc QTKD K26]/[Mã môn] - [Tên môn].xlsx`**](../../../PMs/01_Course_PMs/)
   - DA101 và SKL105 chỉ có PM tại [`learning_material/documents/`](../../../learning_material/documents/).
   - Môn mới chưa có PM trong `01_Course_PMs`: dừng ở bước này và làm theo mục 4 "Môn mới chưa có PM chi tiết" của [`AGENTS.md`](../../../AGENTS.md). Không dùng `PMs/02_Outlines_27_Courses/` vì các tệp ở đó đã hỏng.
2. **Trích xuất thông tin cốt lõi:**
   - Mã môn (`course_code`), Tên môn (`course_name`), Số tín chỉ, Tổng số Session.
   - Với từng Session: Tiêu đề buổi học, Loại buổi (Lý thuyết / Thực hành / Mini-Project / Thi), Danh sách các Lesson (ID, Tên bài, Mục tiêu chi tiết, Chuẩn đầu ra CLO/PLO, Bối cảnh doanh nghiệp thực tế).

---

### BƯỚC 2: Phân Loại Hệ Môn & Điều Hướng Kỹ Năng (Anti-Confusion Skill Routing)
> **BẮT BUỘC ĐỐI CHIẾU:** [**`.agents/DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md`**](../../../.agents/DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md)

| Loại Môn Học | Mã Môn Tiêu Biểu | Bộ Skill BẮT BUỘC Dùng | Đặc thù Bắt buộc |
| :--- | :--- | :--- | :--- |
| **Kinh doanh, Quản trị, Kinh tế & Dữ liệu ứng dụng** | `MAN101`, `SEL101`, `MKT101`, `BI301`, `DA101`, `DA301`, `AI101`, `AI301`... | - **Reading:** [`ptit_reading_builder`](../ptit_reading_builder/SKILL.md)<br>- **BTVN LMS (15 bài/buổi):** [`ptit_homework_builder`](../ptit_homework_builder/SKILL.md)<br>- **Quiz LMS:** [`lxd-quiz-architect`](../lxd-quiz-architect/SKILL.md) & [`quizz_session`](../quizz_session/SKILL.md)<br>- **BTTH / Case Study:** [`btth-case-study-designer`](../btth-case-study-designer/SKILL.md)<br>- **Bài đọc HTML:** [`html-course-builder`](../html-course-builder/SKILL.md)<br>- **Slide PPTX:** [`rikkei-course-slides`](../rikkei-course-slides/SKILL.md) | Bám sát doanh nghiệp thực tế xuyên suốt từng Session; Rubric BTVN 100% Bullet List (cấm Markdown table). |
| **Kỹ năng mềm & Phát triển bản thân** | `SKL104`, `SKL105`, `SSK101`, `SSK102`, `SSK103`... | - **Chủ đạo:** [`soft_skills_material_builder`](../soft_skills_material_builder/SKILL.md)<br>- **Quiz LMS:** [`lxd-quiz-architect`](../lxd-quiz-architect/SKILL.md) & [`quizz_session`](../quizz_session/SKILL.md) | KHÔNG gượng ép Case Study doanh nghiệp; xây dựng **Dự án Cá nhân Tích lũy (Portfolio)** xuyên suốt môn học. |

---

### BƯỚC 3: Tiêu Chuẩn Biên Soạn Học Liệu (Pedagogical & Structural Standards)

#### 1. Bài đọc & Tự luận (Reading & Essay - Lesson Level):
- **Cấu trúc 8 thành phần chuẩn & Dung lượng Micro-learning (`1.200 – 1.800 từ` văn bản thuần):**
  - Phân cấp tiêu đề nghiêm ngặt `H1 -> H2 -> H3` (cấm nhảy `H1 -> H3` hoặc `H2 -> H4` ở cả `.md`, `.html` và `Essay.md`).
  - Đủ 8 phần đúng trật tự: `(1) Mục tiêu LLO` → `(2) Kết nối bài học` (bắt buộc ở mọi bài) → `(3) Tình huống doanh nghiệp` (nêu mâu thuẫn chưa giải quyết, có sơ đồ `mermaid` chuẩn, kết thúc bằng câu hỏi `?`) → `(4) Lý thuyết cốt lõi` (bao phủ 100% ý trong Syllabus đúng trình tự tiên quyết) → `(5) Giải quyết tình huống mở đầu` → `(6) Tổng kết` (**đặt trước Lưu ý**) → `(7) Lưu ý` (Hộp Đỏ & Hộp Xanh dùng `<h3>`) → `(8) Tài liệu tham khảo` (tối thiểu **3–5 nguồn chuẩn APA 7th**).
  - Thuật ngữ chuyên ngành tiếng Anh gắn `<dfn title="...">`, mọi bảng Markdown bọc trong `<div class="overflow-x-auto">`, 0 Text Emoji Unicode, 0 từ cấm theo [**`QUY_CHUAN_TU_NGU_HOC_THUAT.md`**](../../../QUY_CHUAN_TU_NGU_HOC_THUAT.md).

#### 2. Bài tập về nhà (BTVN LMS - 15 bài/Session: `M1..M5 × BT1..BT3`):
> Môn kỹ năng (`SKL`, `SSK`) làm 1 bài mỗi buổi, theo `soft_skills_material_builder`. Phần dưới dành cho môn chuyên ngành.

- **Chuẩn cấu trúc 7 phần & Phân hóa độc lập 100% (Zero Boilerplate):**
  - Cố định trật tự 5 mức Bloom tăng dần: `M1: VDCB (EASY)` → `M2: VDNC (FAIR)` → `M3: PT (MEDIUM)` → `M4: ST (GOOD)` → `M5: TK (EXCELLENT)`, thời lượng `<= 60 phút`, khai báo rõ mã `CLO`.
  - Cả 15 bài trong Session phải khác biệt thực chất về Bối cảnh, Tình huống, Bảng dữ liệu đầu vào, Nhiệm vụ và Rubric; **cấm rò rỉ dữ liệu tài chính/hiệu suất của các buổi cuối môn vào các buổi đầu môn**.
  - `## 7. Tiêu chí đánh giá sản phẩm (Rubric)`: Thiết kế đủ **5 mức hoàn thành** (*Xuất sắc, Giỏi, Khá, Trung bình, Yếu/Kém*) dưới dạng **100% Bullet List phân cấp**, **TUYỆT ĐỐI KHÔNG DÙNG BẢNG MARKDOWN TABLE `|---|`** và kiểm tra không bị đứt chữ cuối file.

#### 3. Trắc nghiệm (Quiz - 2 Template riêng biệt, BỎ Quiz Đầu giờ):
- **Lesson Quiz (5 câu/bài học):** Template duy nhất `learning_material/resources/Lesson quiz template.xlsx` (16 cột phẳng, Sheet `Template Import Quiz`, 6 dòng).
- **Exit Quiz (Session Quiz / Quiz Cuối giờ - Ngân hàng 45 câu/buổi):** Template duy nhất `learning_material/resources/Exit quiz template.xlsx` (14 cột phẳng trên Sheet `Template Import Quiz` + giữ nguyên Sheet `Huong dan`, 46 dòng cho LMS random 15 câu, đủ 4 cột giải thích riêng biệt cho từng đáp án `Đúng. Vì ...` / 3 câu `Sai. Vì ...` khác nhau).
- **Bỏ Quiz Đầu giờ (Entrance Quiz):** Không sản xuất Entrance Quiz.
- **Chất lượng câu hỏi Context-Driven:** Cấm công thức ghép chuỗi cơ học, cấm mở đầu đáp án `"Thực hiện <danh từ>..."`, cấm phương án nhiễu cực đoan/vô lý (*"Sao chép y nguyên..."*, *"Bỏ qua..."*, *"Cắt giảm toàn bộ..."*), cấm cắt cụt từ cuối câu, tỷ lệ độ dài $\le 1.35$, phân bổ vị trí đáp án đúng tự nhiên (20%–30%).

---

### BƯỚC 4: Xuất Bản Vào Thư Mục Đích Duy Nhất (Single Source of Truth)

Toàn bộ sản phẩm hoàn thành **CHỈ ĐƯỢC PHÉP LƯU TRỮ TẠI THƯ MỤC THÀNH PHẨM DUY NHẤT**:
👉 [**`learning_material/output/pms/[QTKD K25 hoặc QTKD K26]/[Mã môn] - [Tên môn]/`**](../../../learning_material/output/pms/)

**Cấu trúc thư mục buổi học chuẩn (áp dụng đồng nhất mọi môn):**
```text
learning_material/output/pms/[QTKD K25 | QTKD K26]/[Mã môn] - [Tên môn]/
├── 00_Tai_Lieu_Chung/                     <-- Glossary, Workbook, tài liệu chung toàn môn (nếu có)
└── Session [XX] - [Tên Buổi Học]/
    ├── Bai_Doc/                           <-- Reading + Essay của các Lesson
    │   ├── [Mã]_S[XX]_L01_Reading.md
    │   └── [Mã]_S[XX]_L01_Essay.md
    ├── Quiz/                              <-- Lesson Quiz (16 cột) + Exit Quiz (14 cột)
    │   ├── [Mã]_S[XX]_L01_Quiz.xlsx
    │   └── [Mã]_S[XX]_Exit_Quiz.xlsx
    ├── BTTH/                              <-- Practical Lab + Phiếu bài làm + SOP/Template/Rubric buổi
    │   └── [Mã]_S[XX]_Practical_Lab.md
    ├── BTVN/                              <-- 15 BTVN/buổi (M1..M5 × BT1..BT3); môn SKL/SSK: 1 bài
    │   ├── [Mã]_S[XX]_BTVN_M1_BT1.md
    │   └── ...
    └── Datasets/                          <-- Dữ liệu CSV + DATA_DICTIONARY.md (nếu có)
```

---

### BƯỚC 5: Thẩm Định Chất Lượng Độc Lập & Kiểm Chứng Học Thuật (Quality Gate & Academic Verification)
> 🚨 **CƠ CHẾ KÍCH HOẠT TỰ ĐỘNG BẮT BUỘC (MANDATORY AUTO-TRIGGER):**  
> Ngay sau khi sản xuất xong học liệu ở Bước 4, Agent **BẮT BUỘC TỰ ĐỘNG GỌI** bộ đôi kỹ năng thẩm định độc lập [`learning_material_verifier`](../learning_material_verifier/SKILL.md) và [`fact_citation_auditor`](../fact_citation_auditor/SKILL.md).

1. **Lệnh thực thi tự động (Master CLI Command):**
   ```powershell
   python "scripts/common_utilities/verify_learning_material.py" --course "learning_material/output/pms/[QTKD K25 hoặc QTKD K26]/[Mã môn] - [Tên môn]"
   ```
2. **Khung thẩm định 7 trụ cột tự động:**
   - [x] **Trụ cột 1 (Cấu trúc thư mục):** Nguyên tử hóa theo Session, không file rác.
   - [x] **Trụ cột 2 (Bài đọc):** 8 thành phần chuẩn, Single Enterprise per Session, UI Box cảnh báo/giải pháp, 0 từ cấm.
   - [x] **Trụ cột 3 (Tự luận):** Đúng 3 câu gắn ngữ cảnh bài học, 100% Pure Markdown.
   - [x] **Trụ cột 4 (Thực hành Lab):** Thời lượng chuẩn, Rubric thang 10.
   - [x] **Trụ cột 5 (BTVN LMS):** Đủ 15 bài/buổi (5 mức × 3 bài; môn `SKL`, `SSK`: 1 bài/buổi), đúng 7 phần, thời gian <= 60p, **Rubric dạng Bullet List (TUYỆT ĐỐI CẤM MARKDOWN TABLE `|---|`)**.
   - [x] **Trụ cột 6 (Trắc nghiệm):** Lesson Quiz dùng duy nhất `Lesson quiz template.xlsx` (16 cột phẳng, Sheet `Template Import Quiz`, 5 câu); Exit Quiz (Session Quiz) dùng duy nhất `Exit quiz template.xlsx` (14 cột phẳng + Sheet `Huong dan`, đủ 45 câu ngân hàng độc lập để LMS bốc 15 câu, giải thích riêng biệt cho từng đáp án); không tạo Entrance Quiz; tỷ lệ độ dài <= 1.35, 0 từ cấm, 0 thiên kiến vị trí.
   - [x] **Trụ cột 7 (Học thuật & Nguồn):** Tác giả/danh ngôn chính chủ, định nghĩa chuẩn mực, số liệu có nguồn uy tín hoặc disclaimer giả định `*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*`.
3. **Quy tắc chặn nghiệm thu (CAPA Blocking Rule):**
   - 🟢 **PASS (0 Errors):** Học liệu đạt chuẩn -> Bàn giao. Chỉ sang Bước 6 khi người phụ trách yêu cầu đưa lên LMS.
   - 🔴 **FAIL (Có lỗi):** **DỪNG NGAY LẬP TỨC**. Tuyệt đối KHÔNG đồng bộ lên LMS khi chưa sửa xong lỗi. Agent phải tự động phân tích nguyên nhân gốc (RCA), sửa chữa file vi phạm và chạy lại Verifier cho đến khi đạt 🟢 PASS.

---

### BƯỚC 6: Đồng Bộ Lên Hệ Thống LMS (LMS Synchronization)
> Không tự chạy bước này. Cần yêu cầu trực tiếp của người phụ trách cho đúng môn và đúng phần.

Sau khi học liệu được thẩm định đạt và có yêu cầu:
1. Sử dụng hệ thống **LMS MCP Tools** để đồng bộ:
   - `lms_set_lesson_reading`: Đẩy bài đọc + 3 câu Essay (`type: "TEXT"`, `points: 10.0`) vào các Lesson lý thuyết; với các buổi Thực hành/Bảo vệ chưa có Lesson trên LMS, tạo `Lesson 1` và đẩy tài liệu Handout/SOP/Quy chế để triệt tiêu lỗi `SESSION_NO_LESSON`.
   - `lms_add_homework` / `lms_update_homework`: Khởi tạo và liên kết đủ 15 BTVN/Session (`M1=EASY, M2=FAIR, M3=MEDIUM, M4=GOOD, M5=EXCELLENT`); môn `SKL`, `SSK` là 1 BTVN/Session.
   - `lms_add_practice` / `lms_update_practice`: Cắt bỏ Rubric & nhãn điểm/tasks thừa, ghép `Phieu_Trinh_Bay_Bai_Lam.md`, và **mặc định đặt `isRequired: false` (không bắt buộc)**.
2. Chạy `lms_check_course` đối soát đảm bảo `0` lỗi nội dung/cấu trúc và `0` cảnh báo trước khi báo cáo hoàn tất cho người dùng.

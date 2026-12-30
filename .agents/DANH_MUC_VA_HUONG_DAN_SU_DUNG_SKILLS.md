# Danh mục skill và cách chọn

Repo có 26 skill trong `.agents/skills/`. Mỗi skill là một thư mục có tệp `SKILL.md`; đọc hết tệp đó trước khi làm. Điểm vào chung là [`AGENTS.md`](../AGENTS.md) ở thư mục gốc.

## 1. Chọn nhanh

| Việc được giao | Skill |
| :--- | :--- |
| Sản xuất trọn bộ học liệu một môn chuyên ngành (`MAN`, `MKT`, `SEL`, `DA`, `AI`, `BI`, `DX`) | `direct_material_generator`, rồi các skill mà nó chỉ định |
| Môn kỹ năng (`SKL`, `SSK`) | `soft_skills_material_builder` |
| Môn dự án (`PRJ`) | `capstone_project_builder` |
| Viết hoặc sửa một bài đọc `.md` và ba câu tự luận | `ptit_reading_builder` |
| Quiz bài học (5 câu, 16 cột) | `lxd-quiz-architect` |
| Exit Quiz cuối buổi (45 câu, 14 cột) | `quizz_session`, cùng nguyên tắc viết câu của `lxd-quiz-architect` |
| Bài thực hành tại lớp | `btth-case-study-designer` |
| Bài tập về nhà: môn chuyên ngành 15 bài mỗi buổi (môn kỹ năng 1 bài, theo `soft_skills_material_builder`) | `ptit_homework_builder` |
| Bài đọc HTML tương tác | `html-course-builder` |
| Slide `.pptx` | `rikkei-course-slides` |
| Video bài học hoàn chỉnh (`.mp4`) | `qtkd-video-elearning` |
| Trước khi soạn và trước khi bàn giao mọi học liệu | `tranh-lap-loi-feedback` |
| Đọc hoặc đăng bài đọc trên LMS | `lms-reading-upload` |
| Kiểm định học liệu vừa làm | `learning_material_verifier` → `fact_citation_auditor` |
| Đánh giá tổng thể học liệu của một môn | `fair-material-auditor` |

## 2. Những chỗ hay nhầm

- **Bài đọc `.md` và bài đọc HTML là hai bước.** `ptit_reading_builder` viết nội dung; `html-course-builder` trình bày lại nội dung đó. Không dùng skill HTML để viết nội dung mới.
- **Chỉ một cách làm slide.** `rikkei-course-slides` dùng mẫu `[RE]` chính thức. `skill-1`, `skill-2`, `skill-3` là phương án dự phòng.
- **Chỉ một cách làm HTML.** `agent_all_in_one` và `effective_biz_generator` là hai cách cũ, giao diện khác bộ đang đưa lên LMS. Không dùng cho bài đọc.
- **Không dùng `learning_material/skills/`.** Thư mục đó là hệ cũ, phần lớn viết cho môn lập trình (`reading_generator`, `exercise_generator`, `lab_generator`…). Skill trùng tên ở đó cũng là bản cũ.
- **Video và kịch bản video là hai việc.** `qtkd-video-elearning` làm ra video; `video_script_generator` chỉ viết kịch bản cho giảng viên quay.
- **Không làm Quiz đầu giờ (Entrance Quiz).**

## 3. Danh sách đầy đủ

**Đang dùng** nghĩa là áp dụng cho việc mới. **Khi được yêu cầu** nghĩa là không tự chạy trong quy trình thường. **Dự phòng** và **Cũ** nghĩa là chỉ mở khi người phụ trách nêu tên.

### Sản xuất nội dung

| Skill | Trạng thái | Đầu ra |
| :--- | :--- | :--- |
| [`direct_material_generator`](skills/direct_material_generator/SKILL.md) | Đang dùng | Điều phối từ PM đến trọn bộ học liệu |
| [`qtkd-lesson-generator`](skills/qtkd-lesson-generator/SKILL.md) | Đang dùng | Bản rút gọn của quy trình trên cho môn QTKD; nếu khác nhau, theo `direct_material_generator` |
| [`ptit_reading_builder`](skills/ptit_reading_builder/SKILL.md) | Đang dùng | `*_Reading.md`, `*_Essay.md` |
| [`lxd-quiz-architect`](skills/lxd-quiz-architect/SKILL.md) | Đang dùng | `*_Quiz.xlsx` và nguyên tắc viết câu hỏi |
| [`quizz_session`](skills/quizz_session/SKILL.md) | Đang dùng | `*_Exit_Quiz.xlsx` |
| [`btth-case-study-designer`](skills/btth-case-study-designer/SKILL.md) | Đang dùng | `*_Practical_Lab.md`, phiếu bài làm |
| [`ptit_homework_builder`](skills/ptit_homework_builder/SKILL.md) | Đang dùng | 15 tệp `*_BTVN_M?_BT?.md` mỗi buổi, môn chuyên ngành |
| [`soft_skills_material_builder`](skills/soft_skills_material_builder/SKILL.md) | Đang dùng | Học liệu môn kỹ năng, dự án cá nhân tích lũy |
| [`capstone_project_builder`](skills/capstone_project_builder/SKILL.md) | Đang dùng | Bộ giảng viên và bộ đề theo ngành |

### Trình bày và phát hành

| Skill | Trạng thái | Đầu ra |
| :--- | :--- | :--- |
| [`html-course-builder`](skills/html-course-builder/SKILL.md) | Đang dùng | HTML tương tác; có [bộ khởi tạo](skills/html-course-builder/assets/reading-starter/README.md) cho môn mới |
| [`rikkei-course-slides`](skills/rikkei-course-slides/SKILL.md) | Đang dùng | Slide `.pptx`; có mẫu, logo và công cụ dựng, kiểm tra |
| [`qtkd-video-elearning`](skills/qtkd-video-elearning/SKILL.md) | Khi được yêu cầu | Video `.mp4` từ một bài đọc, có bài mẫu AI101 |
| [`lms-reading-upload`](skills/lms-reading-upload/SKILL.md) | Khi được yêu cầu | Bài đọc trên LMS |
| [`skill-1-phan-tich-noi-dung-tho`](skills/skill-1-phan-tich-noi-dung-tho/SKILL.md) | Dự phòng | Slide theo template khác, bước 1 |
| [`skill-2-kien-truc-noi-dung-bai-giang`](skills/skill-2-kien-truc-noi-dung-bai-giang/SKILL.md) | Dự phòng | Bước 2 |
| [`skill-3-thiet-ke-slide-tu-template`](skills/skill-3-thiet-ke-slide-tu-template/SKILL.md) | Dự phòng | Bước 3 |
| [`agent_all_in_one`](skills/agent_all_in_one/SKILL.md) | Cũ | Giáo trình HTML một tệp theo mẫu BA201 |
| [`effective_biz_generator`](skills/effective_biz_generator/SKILL.md) | Cũ | Trang HTML minh họa mô hình kinh doanh |

### Kiểm định và ghi nhớ

| Skill | Trạng thái | Đầu ra |
| :--- | :--- | :--- |
| [`tranh-lap-loi-feedback`](skills/tranh-lap-loi-feedback/SKILL.md) | Đang dùng | Ba bảng lập trước khi viết; danh sách dấu hiệu lỗi đã bị góp ý |
| [`learning_material_verifier`](skills/learning_material_verifier/SKILL.md) | Đang dùng | Kết quả đạt hoặc chưa đạt theo từng tiêu chí |
| [`fact_citation_auditor`](skills/fact_citation_auditor/SKILL.md) | Đang dùng | Danh sách trích dẫn, số liệu cần sửa |
| [`fair-material-auditor`](skills/fair-material-auditor/SKILL.md) | Khi được yêu cầu | Báo cáo đánh giá một môn |
| [`lessons_learned`](skills/lessons_learned/SKILL.md) | Tham khảo | Lỗi kỹ thuật đã gặp và cách tránh |

### Học liệu bổ trợ

| Skill | Trạng thái | Đầu ra |
| :--- | :--- | :--- |
| [`session_mindmap_compiler`](skills/session_mindmap_compiler/SKILL.md) | Khi được yêu cầu | Sơ đồ tư duy của buổi |
| [`video_script_generator`](skills/video_script_generator/SKILL.md) | Khi được yêu cầu | Kịch bản quay video |
| [`obsidian_graph_view`](skills/obsidian_graph_view/SKILL.md) | Khi được yêu cầu | Bộ ghi chú liên kết cho Obsidian |

## 4. Thêm hoặc sửa skill

1. Chỉ làm khi người phụ trách yêu cầu. Sao lưu bản cũ vào `backups/output_bak/`.
2. `name` trong phần đầu tệp trùng tên thư mục. `description` nói rõ làm gì và dùng khi nào; có dấu hai chấm thì viết dạng khối `>-` để phần khai báo đọc được.
3. Đường dẫn tính từ thư mục gốc của repo hoặc thư mục skill, không ghi ổ đĩa của máy cá nhân.
4. Tệp skill cần dùng (mẫu, script, ảnh) đặt trong chính thư mục skill.
5. Cập nhật bảng trong tệp này và, nếu đổi cách làm chính, cập nhật [`AGENTS.md`](../AGENTS.md).

`.agents/mcp_config.json` hiện không phải tệp cấu hình hợp lệ (chứa mã Python), nên không dùng để kết nối MCP. Cấu hình MCP đặt trong công cụ đang chạy.

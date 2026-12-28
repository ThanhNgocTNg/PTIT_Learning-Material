# 📚 CẨM NANG TOÀN DIỆN & BẢN ĐỒ ĐIỀU HƯỚNG SKILLS (AGENT SKILL MATRIX)

> **Tài liệu chuẩn hóa điều hướng kỹ năng cho Antigravity & Multi-Agent Workspace**  

> **Áp dụng tại:** `D:\Tài nguyên học tập\` | **Cập nhật:** 10/2026



---



## 🧭 I. NGUYÊN NHÂN GÂY NHẦM LẪN SAU ĐỢT RECOVER & NGUYÊN TẮC KHẮC PHỤC



### 1. Nguyên nhân gốc rễ

Hệ thống học liệu được phát triển qua 2 giai đoạn công nghệ khác nhau:

1. **Giai đoạn 1 (Môn Lập trình / CNTT / Computer Science):** Thiết kế cho các môn học lập trình (Python, Java, JS, Docker, SQL...). Các skill giai đoạn này (`reading_generator`, `exercise_generator`, `lab_generator`) tập trung vào **code sandbox trực tiếp, live runtime trace (Pyodide), bộ 15 bài tập thuật toán, testcase và file mã nguồn**.

2. **Giai đoạn 2 (Môn Quản trị Kinh doanh, Kinh tế, Kỹ năng số - PTIT x Rikkei Education):** Thiết kế cho các môn nghiệp vụ (MAN101, SEL101, MKT101, SSK101, SSK102, SSK103, BI301...). Các skill giai đoạn này (`ptit_reading_builder`, `ptit_homework_builder`, `lxd-quiz-architect`, `btth-case-study-designer`) tập trung vào **bối cảnh doanh nghiệp thực tế 100%, ma trận DIKW, rubric dạng danh sách (không dùng table), và template import LMS phẳng 13-14 cột**.



Sau đợt phục hồi dữ liệu (Recover), các thư mục skill của cả 2 giai đoạn nằm lẫn lộn trong `.agents/skills/` và một số skill bị mất phần khai báo (YAML Frontmatter), dẫn đến việc Agent thường xuyên:

- ❌ **Nhầm lẫn bài đọc:** Lấy skill `reading_generator` (sinh HTML code sandbox) áp dụng cho môn Quản trị học / Kỹ năng bán hàng (thay vì dùng `ptit_reading_builder`).

- ❌ **Nhầm lẫn bài tập:** Lấy skill `exercise_generator` (sinh 15 bài tập code thuật toán) thay vì `ptit_homework_builder` (sinh BTVN 7 phần kinh doanh không table rubric).

- ❌ **Nhầm lẫn Slide:** Lấy `classroom_lecture_generator` (HTML visualizer) khi user cần slide PowerPoint (`skill-1..3`).



---



## 🎯 II. BẢNG MA TRẬN ĐIỀU HƯỚNG: KHI NÀO DÙNG SKILL NÀO? (ANTI-CONFUSION MATRIX)



| Nghiệp Vụ Cần Làm | Lĩnh Vực / Môn Học | Skill BẮT BUỘC Sử Dụng | TUYỆT ĐỐI KHÔNG Dùng |

| :--- | :--- | :--- | :--- |

| **Soạn Bài đọc (Reading Material)** | Môn QTKD, Kinh tế, Kỹ năng (MAN, SEL, MKT, SSK, BI...) | 👉 [`ptit_reading_builder`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/ptit_reading_builder/SKILL.md) | ❌ `reading_generator` *(Tránh sinh code sandbox/WASM)* |

| **Soạn Bài đọc (Reading Material)** | Môn Lập trình, CNTT (Python, Java, React, SQL, Cloud...) | 👉 [`reading_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/reading_generator/SKILL.md) | ❌ `ptit_reading_builder` |

| **Soạn Bài tập về nhà (BTVN LMS)** | Môn QTKD, Kinh tế, Kỹ năng (BTVN 7 phần, rubric list) | 👉 [`ptit_homework_builder`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/ptit_homework_builder/SKILL.md) | ❌ `exercise_generator` *(Tránh sinh bài code)* |

| **Soạn Bộ bài tập Code (15 bài)** | Môn Lập trình, Thuật toán, Phần mềm | 👉 [`exercise_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/exercise_generator/SKILL.md) | ❌ `ptit_homework_builder` |

| **Thiết kế Case Study / Bài tập lớn** | Môn QTKD, Phân tích dữ liệu thực tế, Mini-case | 👉 [`btth-case-study-designer`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/btth-case-study-designer/SKILL.md) | ❌ `lab_generator` |

| **Thiết kế Bài Lab Thực hành Code** | Môn CNTT, Cài đặt môi trường, Docker, Git, CLI | 👉 [`lab_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/lab_generator/SKILL.md) | ❌ `btth-case-study-designer` |

| **Soạn Trắc nghiệm / Quiz chuẩn LMS** | Ngân hàng câu hỏi 13-14 cột (Lesson & Exit Quiz) | 👉 [`lxd-quiz-architect`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/lxd-quiz-architect/SKILL.md) & [`quizz_session`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/quizz_session/SKILL.md) | ❌ `quiz_generator` *(Đã cũ, dễ sót cột)* |

| **Dựng Slide Thuyết trình PowerPoint** | Mọi môn học từ tài liệu/outline thô ra `.pptx` chuẩn | 👉 Pipeline 3 bước: [`skill-1`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/skill-1-phan-tich-noi-dung-tho/SKILL.md) ➔ [`skill-2`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/skill-2-kien-truc-noi-dung-bai-giang/SKILL.md) ➔ [`skill-3`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/skill-3-thiet-ke-slide-tu-template/SKILL.md) | ❌ `classroom_lecture_generator` *(Ra file HTML)* |

| **Dựng Dashboard Bài giảng Trực quan Web** | Trình diễn lớp học 2 cột (Lý thuyết + Interactive Demo) | 👉 [`classroom_lecture_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/classroom_lecture_generator/SKILL.md) | ❌ `skill-3` |

| **Kiểm toán chất lượng học liệu** | Rà soát tiêu chuẩn FAIR, từ ngữ cấm, cấu trúc | 👉 [`fair-material-auditor`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/fair-material-auditor/SKILL.md) + [`lessons_learned`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/lessons_learned/SKILL.md) | ❌ Tự đoán không có căn cứ |

| **Thẩm định & Nghiệm thu Học liệu (Quality Gate)** | Toàn diện mọi môn học: cấu trúc bài đọc, BTVN rubric list (cấm table), essay pure MD, trắc nghiệm QLĐT/LMS, 0 từ cấm | 👉 [`learning_material_verifier`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/learning_material_verifier/SKILL.md) | ❌ Bỏ qua khâu thẩm định tự động trước khi xuất bản |

| **Thẩm định Học thuật, Nguồn & Số liệu (Anti-Hallucination)** | Kiểm chứng danh ngôn, định nghĩa lý thuyết chuẩn, số liệu có căn cứ/disclaimer giả định | 👉 [`fact_citation_auditor`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/fact_citation_auditor/SKILL.md) | ❌ Tự bịa danh ngôn, lý thuyết hoặc số liệu (Ảo giác AI) |

| **Kịch bản quay Video bài giảng** | Kịch bản Teleprompter phân cảnh MC & Visual cue | 👉 [`video_script_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/video_script_generator/SKILL.md) | — |

| **Sơ đồ tư duy buổi học** | Markmap Mindmap (.md) tương thích VS Code / XMind | 👉 [`session_mindmap_compiler`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/session_mindmap_compiler/SKILL.md) | — |



---



## 📂 III. CHI TIẾT 31 SKILLS PHÂN THEO NHÓM CHỨC NĂNG



### NHÓM 1: MÔN QUẢN TRỊ KINH DOANH, KINH TẾ & KỸ NĂNG (TRỌNG TÂM HIỆN TẠI)



#### 1. [`ptit_reading_builder`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/ptit_reading_builder/SKILL.md)

- **Mục đích:** Biên soạn bài đọc chuyên sâu (Reading Material) cho dự án PTIT x Rikkei Education.

- **Tiêu chuẩn:** Cấu trúc 5 phần cố định, bắt buộc gắn bối cảnh doanh nghiệp thực tế Việt Nam/toàn cầu có dẫn nguồn, không dùng từ ngữ cấm (theo [GEMINI.md](file:///D:/Tài%20nguyên%20học%20tập/GEMINI.md)), tích hợp 3 câu hỏi đọc hiểu chống AI sao chép.

- **Output:** File `*_Reading.md` hoặc `reading.html`.



#### 2. [`ptit_homework_builder`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/ptit_homework_builder/SKILL.md)

- **Mục đích:** Biên soạn Bài tập về nhà (Homework / BTVN) theo chuẩn cấu trúc LMS AI mới nhất.

- **Tiêu chuẩn:** Đúng 7 phần quy định: Tên bài, Thông tin chung, Bối cảnh doanh nghiệp, Mục tiêu học tập, Nhiệm vụ người học, Tiêu chí đánh giá Rubric (Định dạng Bullet List, TUYỆT ĐỐI KHÔNG dùng bảng Markdown Table vì lỗi render LMS), Hướng dẫn nộp bài.

- **Output:** File `*_BTVN_M*.md`.



#### 3. [`qtkd-lesson-generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/qtkd-lesson-generator/SKILL.md)

- **Mục đích:** Tự động hóa sản xuất trọn bộ học liệu cho 1 Lesson hoặc Session Quản trị Kinh doanh từ Syllabus.

- **Vai trò:** Điều phối sản xuất đồng bộ: Đọc đề cương -> Khung lý thuyết -> Bài đọc -> Câu hỏi tự luận -> Bài tập.



#### 4. [`btth-case-study-designer`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/btth-case-study-designer/SKILL.md)

- **Mục đích:** Thiết kế bài tập thực hành lớn (BTTH), mini-case và tình huống kinh doanh phức hợp dựa trên bộ dữ liệu thực tế (Dataset / Data Dictionary).

- **Áp dụng:** Các môn BI301, DA101, MAN101, MKT101 khi cần phân tích dữ liệu thực tế.



#### 5. [`lxd-quiz-architect`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/lxd-quiz-architect/SKILL.md)

- **Mục đích:** Thiết kế hệ thống câu hỏi trắc nghiệm (Lesson Quiz 5 câu, Exit Quiz) chuẩn thang đo Bloom (Nhận biết - Thông hiểu - Vận dụng).

- **Tiêu chuẩn:** Format 13-14 cột phẳng xuất Excel/CSV tương thích LMS, giải thích chi tiết vì sao đúng/sai, không bẫy vô lý, loại bỏ các đáp án "Tất cả đều đúng/sai".



#### 6. [`quizz_session`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/quizz_session/SKILL.md)

- **Mục đích:** Sinh đề kiểm tra đầu giờ (Entrance Quiz) và cuối giờ (Exit Quiz) cho từng Session dựa trên mục tiêu tổng hợp của buổi học.



#### 7. [`effective_biz_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/effective_biz_generator/SKILL.md)

- **Mục đích:** Sinh các sơ đồ khung chiến lược tương tác tự lập (SWOT, BCG, McKinsey, Canvas, Value Chain...) bằng HTML/CSS/JS thuần, 100% tiếng Việt có dấu.



#### 8. [`agent_all_in_one`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/agent_all_in_one/SKILL.md)

- **Mục đích:** Đóng gói toàn bộ giáo trình môn học thành 1 file HTML duy nhất (All-In-One Electronic Textbook) có Sidebar điều hướng, Roadmap N bước nghiệp vụ, Tabs bài học, chế độ Dark/Light.



---



### NHÓM 2: MÔN LẬP TRÌNH, CNTT & KỸ THUẬT PHẦN MỀM (CHUYÊN BIỆT IT)



#### 9. [`reading_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/reading_generator/SKILL.md)

- **Mục đích:** Sinh bài đọc tương tác HTML cho các môn lập trình (Python, JS, C++, Java...).

- **Đặc điểm:** Tích hợp Pyodide WebAssembly live code sandbox, theo dõi biến (Code Tracker), thẻ so sánh Good/Bad Code.



#### 10. [`exercise_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/exercise_generator/SKILL.md)

- **Mục đích:** Sinh bộ 15 bài tập lập trình phân tầng theo độ khó (Dễ, Trung bình, Nâng cao), kèm mô tả Input/Output, Test cases ẩn, và ràng buộc ngôn ngữ.



#### 11. [`lab_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/lab_generator/SKILL.md)

- **Mục đích:** Dựng bài thực hành phòng Lab kỹ thuật với các bước thao tác môi trường, cài đặt thư viện, cấu hình Docker, thực thi code và checklist định lượng.



#### 12. [`reading_questions_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/reading_questions_generator/SKILL.md)

- **Mục đích:** Sinh chính xác 3 câu hỏi tình huống đọc hiểu bám sát các đoạn mã (code snippet) trong bài đọc kỹ thuật.



#### 13. [`session_inclass_exercise_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/session_inclass_exercise_generator/SKILL.md)

- **Mục đích:** Sinh bài tập tổng hợp 30 phút trên lớp (In-class Synthesis Exercise) cho buổi lý thuyết CNTT theo nguyên tắc "Closed How - Open What & Why".



#### 14. [`quiz_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/quiz_generator/SKILL.md)

- **Mục đích:** Bộ sinh quiz kỹ thuật theo ma trận 5 câu (Syntax, Execution Flow, Code Trace, Comparison, Trap Prediction).



---



### NHÓM 3: THIẾT KẾ SLIDE BÀI GIẢNG (POWERPOINT & WEB VISUALIZER)



#### 15. [`skill-1-phan-tich-noi-dung-tho`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/skill-1-phan-tich-noi-dung-tho/SKILL.md) *(Bước 1/3)*

- **Mục đích:** Đọc tài liệu thô (Word, PDF, outline, ghi chú) -> Rút trích cấu trúc nội dung cốt lõi -> Chuẩn hóa khuôn đầu vào cho Skill 2.



#### 16. [`skill-2-kien-truc-noi-dung-bai-giang`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/skill-2-kien-truc-noi-dung-bai-giang/SKILL.md) *(Bước 2/3)*

- **Mục đích:** Thiết kế kiến trúc sư phạm slide-by-slide đa lĩnh vực, dẫn dắt từ trực quan đến logic, phân rã nội dung thành bảng phân cảnh chi tiết cho Skill 3.



#### 17. [`skill-3-thiet-ke-slide-tu-template`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/skill-3-thiet-ke-slide-tu-template/SKILL.md) *(Bước 3/3)*

- **Mục đích:** Sinh file PowerPoint `.pptx` hoàn chỉnh từ file phân cảnh của Skill 2 bằng cách trích xuất Design Tokens từ template `.pptx` mẫu của trường/tổ chức qua thao tác OOXML trực tiếp.



#### 18. [`classroom_lecture_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/classroom_lecture_generator/SKILL.md)

- **Mục đích:** Dựng trang bài giảng trực quan HTML trên lớp (`slides.html`) bố cục 2 cột (Cột trái: thẻ lý thuyết tóm tắt 2h; Cột phải: demo tương tác live code/runtime).



#### 19. [`visualizer_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/visualizer_generator/SKILL.md)

- **Mục đích:** Dựng bộ máy đồ họa tương tác State Machine thuần HTML/CSS/JS mô phỏng trực quan các cơ chế kỹ thuật hoặc luồng quy trình phức tạp.



---



### NHÓM 4: KIỂM TOÁN CHẤT LƯỢNG, BẢO ĐẢM QUY CHUẨN & TRÍ NHỚ (EVALUATION & MEMORY)



#### 20. [`fair-material-auditor`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/fair-material-auditor/SKILL.md)

- **Mục đích:** Rà soát, kiểm toán chất lượng học liệu theo tiêu chuẩn FAIR-by-Design và danh mục từ ngữ cấm trong [GEMINI.md](file:///D:/Tài%20nguyên%20học%20tập/GEMINI.md).

- **Nhiệm vụ:** Phát hiện lỗi vỡ giao diện, lỗi tràn bảng Markdown, lỗi thiếu nguồn tình huống, kiểm tra tính nhất quán giữa mục tiêu và bài tập.



#### 21. [`lessons_learned`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/lessons_learned/SKILL.md)

- **Mục đích:** Kho tri thức lưu trữ các bài học kinh nghiệm, các "bẫy" sai lầm đã giải quyết, các phản hồi từ hội đồng chuyên môn Rikkei x PTIT để tránh lặp lại lỗi cũ.



#### 22. [`lecture_ui_reviewer`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/lecture_ui_reviewer/SKILL.md)

- **Mục đích:** Chụp màn hình Playwright và dùng Vision AI kiểm toán giao diện bài giảng tương tác trên lớp (kiểm tra lỗi tràn layout, lỗi console, lỗi vỡ responsive).



---



### NHÓM 5: TRỰC QUAN HÓA, TRUYỀN THÔNG & TỔNG HỢP (MEDIA & COMPILATION)



#### 23. [`image_prompt_standard`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/image_prompt_standard/SKILL.md)

- **Mục đích:** Chuẩn tạo prompt sinh ảnh kỹ thuật (Imagen 3 / DALL-E) dạng 2D flat vector infographic, tỷ lệ 16:9, lề an toàn 32px, tiêu đề tiếng Việt có dấu ngắn gọn, TUYỆT ĐỐI KHÔNG dùng text emoji.



#### 24. [`video_script_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/video_script_generator/SKILL.md)

- **Mục đích:** Viết kịch bản quay video bài giảng (`SCRIPT.md`) phân cột 2 thành phần: Lời dẫn MC (Teleprompter) và Chỉ đạo hình ảnh/Visual cue từng phân cảnh.



#### 25. [`session_mindmap_compiler`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/session_mindmap_compiler/SKILL.md)

- **Mục đích:** Tổng hợp kiến thức cả buổi học thành sơ đồ tư duy Markmap Markdown tương thích VS Code Markmap Extension và XMind.



#### 26. [`session_reading_compiler`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/session_reading_compiler/SKILL.md)

- **Mục đích:** Gom toàn bộ bài đọc của các lesson trong 1 buổi thành file trung tâm `reading_all.html` với giao diện sáng hiện đại, iframe mượt mà.



#### 27. [`obsidian_graph_view`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/obsidian_graph_view/SKILL.md)

- **Mục đích:** Thiết lập cấu trúc liên kết 2 chiều WikiLinks (`[[Tên_Khái_Niệm]]`) xây dựng đồ thị tri thức đồ sộ trên Obsidian Graph View.



#### 28. [`exam_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/exam_generator/SKILL.md)

- **Mục đích:** Sinh đề thi giữa kỳ và cuối kỳ (Đề thực hành, Câu hỏi vấn đáp, Đề thi trắc nghiệm) thích ứng theo cấu trúc kiến trúc của môn học.



#### 29. [`direct_material_generator`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/direct_material_generator/SKILL.md)

- **Mục đích:** Đóng vai trò là Agent tổng điều phối (Orchestrator Agent) đọc Syllabus, đối chiếu Master SSOT, nạp skill con tương ứng và sinh học liệu khép kín.



---



### NHÓM 6: THẨM ĐỊNH HỌC LIỆU & KIỂM CHỨNG HỌC THUẬT ĐỘC LẬP (VERIFICATION & ACADEMIC AUDIT SUITE)



> 🚨 **QUY TẮC BẮT BUỘC:** Nhóm kỹ năng này hoàn toàn TÁCH BIỆT với nhóm sản xuất. Sau mỗi lần sản xuất học liệu, bộ đôi kỹ năng này **BẮT BUỘC TỰ ĐỘNG ĐƯỢC GỌI LÊN** để thẩm định và đóng vai trò là Cổng nghiệm thu chất lượng (Quality Gatekeeper) trước khi bàn giao hoặc đưa lên LMS.



#### 30. [`learning_material_verifier`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/learning_material_verifier/SKILL.md)

- **Mục đích:** Cổng chất lượng và kiểm toán học liệu độc lập (Quality Gate & Compliance Verifier).

- **Phạm vi kiểm tra:**

  1. Cấu trúc bài đọc 5 phần cố định, Single Enterprise per Session, UI Box cảnh báo/giải pháp.

  2. BTVN đúng 7 phần, Rubric dạng danh sách gạch đầu dòng (TUYỆT ĐỐI CẤM Markdown Table `|---|`).

  3. Câu hỏi tự luận Essay đúng 3 câu mức Nhớ (Bloom 1), 100% Pure Markdown.

  4. Trắc nghiệm chuẩn QLĐT (Sheet1, 4 dòng/câu, tỷ lệ đáp án <= 1.35) hoặc LMS (14 cột).

  5. 0 từ cấm theo quy định `GEMINI.md`.

- **Lệnh thực thi tự động:**

  `python "D:\Tài nguyên học tập\scripts\common_utilities\verify_learning_material.py" --course "<Đường dẫn khóa học>"`



#### 31. [`fact_citation_auditor`](file:///D:/Tài%20nguyên%20học%20tập/.agents/skills/fact_citation_auditor/SKILL.md)

- **Mục đích:** Thẩm định học thuật chuyên sâu và kiểm chứng nguồn dẫn, số liệu thực chứng (Anti-Hallucination & Academic Fact Checker).

- **Phạm vi kiểm tra:**

  1. Thẩm định trích dẫn danh ngôn & tác giả chính chủ (Peter Drucker, Philip Kotler, Michael Porter, Garr Reynolds, Barbara Minto, Simon Sinek...). Cấm tự bịa danh ngôn.

  2. Thẩm định tính chính xác của các khung lý thuyết kinh điển (P.O.L.C, 5 lực lượng cạnh tranh, Chuỗi giá trị, Vòng tròn vàng, Kim tự tháp Minto...).

  3. Thẩm định số liệu thống kê: Bắt buộc có nguồn uy tín (Gartner, McKinsey, Statista, GSO...) HOẶC ghi chú miễn trừ trách nhiệm chuẩn: `*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*`.

  4. Thẩm định danh mục tài liệu tham khảo chuẩn mực APA/Harvard có năm xuất bản.

- **Lệnh thực thi tự động:**

  `python "D:\Tài nguyên học tập\scripts\common_utilities\audit_citations_and_facts.py" --course "<Đường dẫn khóa học>"`



---



## 🔒 IV. 4 NGUYÊN TẮC VÀNG KHI LÀM VIỆC ĐỂ KHÔNG BAO GIỜ BỊ NHẦM



1. **XÁC ĐỊNH LOẠI MÔN TRƯỚC TIÊN:**

   - Nếu môn là **Kinh tế / Quản trị / Kỹ năng** (MAN, SEL, MKT, SSK, BI, FIN...) ➔ **Chỉ dùng Nhóm 1**. Không bao giờ sinh code Python hay live sandbox.

   - Nếu môn là **Lập trình / Kỹ thuật** (AI, DA, PRJ, Code...) ➔ **Dùng Nhóm 2**.

2. **CHUẨN FORMAT LMS PTIT (ÁP DỤNG ĐỒNG BỘ 100% CHO CẢ KHÓA K25 VÀ K26):**

   - **Sinh viên K25 & K26 học trực tiếp 100% trên LMS**: Toàn bộ học liệu K25 tuân thủ nghiêm ngặt chuẩn LMS AI mới nhất.

   - **Bộ 5 BTVN/buổi**: Bắt buộc đủ 5 bài BTVN phân cấp Bloom (`M1_BT1` đến `M5_BT1`) tương ứng `EASY` đến `EXCELLENT`.

   - **Rubric BTVN**: 100% định dạng Bullet List (gạch đầu dòng), **TUYỆT ĐỐI CẤM MARKDOWN TABLE `|---|`** (chống vỡ giao diện LMS).

   - **Bài thực hành (BTTH) cấp buổi**: Đầy đủ bối cảnh, khi đồng bộ LMS bắt buộc cắt bỏ phần Rubric và loại bỏ nhãn thời gian/điểm số cố định.

   - **Câu hỏi bài học (Essays)**: Đúng 3 câu hỏi mức Nhớ (Bloom Level 1), tích hợp trực tiếp vào bài đọc LMS dưới dạng câu hỏi đọc hiểu `type: TEXT` (10 điểm/câu).

   - **Bộ 3 lớp Quiz chuẩn khảo thí LMS**: Lesson Quiz (5 câu QLĐT), Entrance Quiz (15 câu QLĐT), Exit Quiz (Ngân hàng 45 câu chuẩn 12 cột phẳng `Quiz_CuoiGio` để LMS bốc ngẫu nhiên 15 câu).

   - **Bài đọc (Readings)**: Bắt buộc cấu trúc chuẩn, không từ cấm, 0 text emoji, gắn liền tình huống nghiệp vụ thực tế.

3. **TUÂN THỦ ZERO-DELETION & BACKUP TRONG [GEMINI.md](file:///D:/Tài%20nguyên%20học%20tập/GEMINI.md):**

   - Trước khi sửa bất kỳ file học liệu nào, tạo bản sao lưu an toàn.

   - **CẤM LƯU FILE .bak TRONG OUTPUT:** Mọi file sao lưu BẮT BUỘC lưu tại D:\\Tài nguyên học tập\\backups\\output_bak\\... (giữ nguyên cấu trúc thư mục tương đối), tuyệt đối không để file .bak trong thư mục output/ làm ô nhiễm thư mục xuất bản.

   - Mọi học liệu thành phẩm đã nghiệm thu đưa vào [`learning_material/output/pms/`](file:///D:/Tài%20nguyên%20học%20tập/learning_material/output/pms/).

4. **BẮT BUỘC CHẠY AUTO-VERIFIER SAU MỖI LẦN SẢN XUẤT (POST-PRODUCTION QUALITY GATE):**

   - Ngay sau khi hoàn thành sản xuất bất kỳ môn học nào, Agent **BẮT BUỘC TỰ ĐỘNG GỌI** kỹ năng Nhóm 6:

     `python "D:\Tài nguyên học tập\scripts\common_utilities\verify_learning_material.py" --course "<Đường dẫn khóa học>"`

   - Chỉ khi trạng thái đạt 🟢 PASS (0 lỗi nghiêm trọng) mới được phép bàn giao hoặc đồng bộ lên LMS. Nếu FAIL, quy trình sản xuất bị chặn đứng và bắt buộc khắc phục ngay lập tức.



### 30. `soft_skills_material_builder`

- **Tên:** Kỹ năng sản xuất học liệu Môn Kỹ năng mềm (Soft Skills)

- **Mục đích:** Chuyên biệt sản xuất trọn bộ học liệu cho các môn Kỹ năng mềm (mã môn `SKL`, `SSK`... ví dụ SKL104, SSK101, SSK102, SSK103...).

- **Đặc thù tối thượng:** **TUYỆT ĐỐI KHÔNG CẦN CASE STUDY DOANH NGHIỆP**. Thay vào đó, tập trung 100% vào tâm lý học hành vi, tình huống thực tế và **Dự án Cá nhân Tích lũy (Cumulative Personal Project / Portfolio)** tự chọn đề tài xuyên suốt môn học.

- **Phân công BTTH & BTVN theo chuẩn LMS K25:** BTTH tại lớp giải quyết Part 1 (nháp/thị phạm, khi đẩy LMS cắt bỏ Rubric); BTVN về nhà triển khai trọn vẹn **Bộ 5 bài BTVN phân cấp Bloom (M1_BT1 đến M5_BT1)** kế thừa dự án cá nhân, Rubric 100% Bullet List (không dùng Markdown Table).

- **Hệ thống Quiz K25:** Trang bị đầy đủ Lesson Quiz 5 câu, Entrance Quiz 15 câu QLĐT và Exit Quiz ngân hàng 45 câu 12 cột phẳng.

- **Đường dẫn:** `d:\Tài nguyên học tập\.agents\skills\soft_skills_material_builder\SKILL.md`




















































































































































































   - **Bộ 3 lớp Quiz chuẩn khảo thí LMS**: Lesson Quiz (5 câu QLĐT), Entrance Quiz (15 câu QLĐT), Exit Quiz (Ngân hàng 45 câu chuẩn 12 cột phẳng `Quiz_CuoiGio` để LMS bốc ngẫu nhiên 15 câu).
   - **Bộ 2 lớp Quiz chuẩn khảo thí LMS (Bỏ Quiz Đầu giờ):** Lesson Quiz (5 câu theo `learning_material/resources/Lesson quiz template.xlsx` 16 cột phẳng) và Exit Quiz / Session Quiz (Ngân hàng 45 câu theo `learning_material/resources/Exit quiz template.xlsx` 14 cột phẳng + Sheet `Huong dan` để LMS bốc ngẫu nhiên 15 câu, giải thích riêng biệt cho từng phương án).































- **Hệ thống Quiz K25:** Trang bị đầy đủ Lesson Quiz 5 câu, Entrance Quiz 15 câu QLĐT và Exit Quiz ngân hàng 45 câu 12 cột phẳng.
- **Hệ thống Quiz chuẩn LMS:** Trang bị Lesson Quiz 5 câu (`Lesson quiz template.xlsx` 16 cột phẳng) và Exit Quiz / Session Quiz ngân hàng 45 câu (`Exit quiz template.xlsx` 14 cột phẳng + Sheet `Huong dan`, bỏ Quiz Đầu giờ).
# Hướng dẫn cho agent làm việc trong repo này

Đây là điểm vào chung cho mọi agent (Claude Code, Codex, Gemini CLI, Antigravity, Cursor). Repo chứa toàn bộ quy trình sản xuất học liệu PTIT x Rikkei Education: từ khung chương trình đến bài đọc, bài tập, quiz, bản HTML tương tác và slide.

"Người phụ trách" trong tài liệu là chủ repo, người giao việc và duyệt sản phẩm.

## 1. Bốn điều phải nhớ

1. **Môn đã xong thì để nguyên.** Mọi môn đã có thư mục trong `Học liệu đầu ra/QTKD K25/` và `Học liệu đầu ra/QTKD K26/` (danh sách ở mục 4) được coi là đã xong. Không sửa, không "chuẩn hóa lại", không dựng lại, kể cả khi thấy khác quy chuẩn hiện tại. Phát hiện lỗi thì báo, chỉ sửa khi người phụ trách nêu đích danh môn và phần cần sửa.
2. **Không đưa gì lên LMS** khi người phụ trách chưa yêu cầu cho đúng môn và đúng phần đó. Làm xong tệp trong repo không có nghĩa là được đăng.
3. **Không xóa tệp.** Trước khi sửa một tệp học liệu, sao lưu vào `backups/output_bak/<đường dẫn tương đối>`. Không để tệp `.bak`, tệp tạm hay script trong `Học liệu đầu ra/`.
4. **Repo công khai.** Không ghi token, mật khẩu, dữ liệu sinh viên vào bất kỳ tệp nào. Script đọc token từ biến môi trường `LMS_TOKEN`.

## 2. Đọc gì trước khi làm

Đọc đủ các tệp trong hàng tương ứng, theo thứ tự. Tất cả đường dẫn tính từ thư mục gốc của repo, dù clone ở đâu.

| Được giao việc | Đọc |
| :--- | :--- |
| Mọi việc có viết nội dung | `QUY_CHUAN_TU_NGU_HOC_THUAT.md` → `HUONG_DAN_VAN_PHONG.md` |
| Soạn bài đọc, tự luận, quiz, BTTH, BTVN | Hai tệp trên → `.agents/AGENTS.md` (tiêu chuẩn từng loại) → `.agents/skills/tranh-lap-loi-feedback/SKILL.md` (lỗi đã bị góp ý, ba bảng phải lập trước khi viết) → skill ở mục 3 |
| Dựng bài đọc HTML | Hai tệp trên → `.agents/skills/html-course-builder/SKILL.md` |
| Làm video bài học (`.mp4`) | Hai tệp trên → `.agents/skills/qtkd-video-elearning/SKILL.md` |
| Làm slide | Hai tệp trên → `.agents/skills/rikkei-course-slides/SKILL.md` |
| Xử lý góp ý của giảng viên | `README.md` mục 2, Luồng 2 → `.agents/skills/tranh-lap-loi-feedback/SKILL.md` mục 5 → tiêu chuẩn của loại học liệu bị góp ý |
| Đọc hoặc đăng LMS | `.agents/skills/lms-reading-upload/SKILL.md` |
| Tìm skill, hiểu skill nào còn dùng | `.agents/DANH_MUC_VA_HUONG_DAN_SU_DUNG_SKILLS.md` |

**Khi các tài liệu nói khác nhau**, áp dụng theo thứ tự: yêu cầu trực tiếp của người phụ trách → tệp này → `QUY_CHUAN_TU_NGU_HOC_THUAT.md` và `.agents/AGENTS.md` → `SKILL.md` → ví dụ, script và học liệu cũ. Riêng môn kỹ năng (`SKL`, `SSK`) và môn dự án (`PRJ`), quy tắc đặc thù trong skill của loại môn đó thắng quy tắc chung. Không chọn thầm: ghi trong phần bàn giao đã theo tài liệu nào.

### Đường dẫn đã đổi (30/12/2026)

Gặp đường dẫn ở một cột mà không thấy tệp thì tìm ở cột còn lại. Đường dẫn cũ còn xuất hiện trong góp ý, ghi chú, bản sao lưu và bản clone chưa cập nhật. Khi viết mới, chỉ dùng cột "Hiện tại".

| Cũ | Hiện tại |
| :--- | :--- |
| `learning_material/output/pms/<Khóa>/<Môn>/` hoặc `output/<Khóa>/<Môn>/` | `Học liệu đầu ra/<Khóa>/<Môn>/` |
| `learning_material/output/pms/<Môn>/` (không có khóa) | `Học liệu đầu ra/QTKD K25/<Môn>/` hoặc `Học liệu đầu ra/QTKD K26/<Môn>/` |
| `learning_material/output/html/`, `output/html/` | `Học liệu đầu ra/html/` |
| `learning_material/output/slides/`, `output/slides/` | `Học liệu đầu ra/slides/` |
| `PMs/` | `Khung chương trình/` (các thư mục con giữ nguyên tên) |
| `D:\Tài nguyên học tập\...` | `<thư mục gốc của repo>/...`; trong script là biến `REPO_ROOT` |
| `SEL101 - Kỹ năng bán hàng/` | `SEL101 - Kỹ năng bán hàng thực chiến/` |
| Trong một buổi: `Bài đọc/` | `Bai_Doc/` |
| Trong một buổi: `Thực hành/`, `Bài thực hành/` | `BTTH/` |
| Trong một buổi: `Quizz lesson/`, hoặc tệp quiz nằm ngay ở thư mục buổi | `Quiz/` |

- Bản sao lưu tạo trước ngày đổi vẫn nằm ở `backups/output_bak/learning_material/output/pms/...`.
- Tên thư mục có dấu cách và dấu tiếng Việt: luôn đặt đường dẫn trong ngoặc kép khi gõ lệnh.
- Phần mềm cũ trong `learning_material/` nếu chạy lại vẫn tự tạo `learning_material/output/`; đó không phải kho học liệu.

## 3. Quy trình và skill dùng cho từng bước

Bước sau chỉ bắt đầu khi bước trước đã được duyệt hoặc người phụ trách yêu cầu làm tiếp.

| Bước | Sản phẩm | Skill | Nơi lưu |
| :--- | :--- | :--- | :--- |
| 1. Đọc PM | Danh sách buổi, bài, CLO, thời lượng | `direct_material_generator` | Không sửa `Khung chương trình/` |
| 2a. Ba bảng của môn | Bảng khái niệm theo buổi, bảng số liệu tình huống, bảng tên gọi | `tranh-lap-loi-feedback` | Nơi làm việc, ngoài `Học liệu đầu ra/` |
| 2b. Nội dung gốc | Bài đọc `.md`, tự luận, quiz, BTTH, BTVN, dataset | Môn chuyên ngành: `ptit_reading_builder`, `lxd-quiz-architect`, `quizz_session`, `btth-case-study-designer`, `ptit_homework_builder`. Môn kỹ năng: `soft_skills_material_builder`. Môn dự án: `capstone_project_builder` | `Học liệu đầu ra/<Khóa>/<Mã - Tên môn>/` |
| 3. Kiểm định | Báo cáo lỗi, tệp đã sửa | `tranh-lap-loi-feedback`, `learning_material_verifier`, `fact_citation_auditor`, `fair-material-auditor` | Báo cáo để ngoài `Học liệu đầu ra/` |
| 4. Bài đọc HTML | Bản tổng hợp và từng bài riêng | `html-course-builder` | `Học liệu đầu ra/html/<Mã môn>/` |
| 5. Slide | Một tệp `.pptx` mỗi buổi | `rikkei-course-slides` | `Học liệu đầu ra/slides/<Mã môn>/` |
| 6. Video, khi được yêu cầu | Một video `.mp4` cho mỗi bài đọc | `qtkd-video-elearning` | Theo skill |
| 7. LMS | Bài đã đăng và đã đọc lại để đối chiếu | `lms-reading-upload` | LMS, chỉ khi được yêu cầu |

- Bài đọc `.md` là **nguồn nội dung**. Bản HTML là bản trực quan đưa lên LMS. Sửa nội dung thì sửa `.md` trước, rồi dựng lại HTML; không sửa tay tệp HTML đã dựng.
- Bài tập về nhà: môn chuyên ngành 15 bài mỗi buổi; môn kỹ năng (`SKL`, `SSK`) 1 bài mỗi buổi, theo quyết định tạm thời ngày 28/12/2026.
- Slide lấy nội dung từ bài đọc, BTTH và BTVN của đúng buổi đó.
- HTML và slide của các môn cũ nằm ở repo `PTIT_Readings` và `PTIT_Slides`. Hai repo đó là kho sản phẩm đã giao; môn mới làm tại repo này.

## 4. Môn học theo khóa

Số trong ngoặc là số buổi, mỗi buổi 120 phút. **In đậm** là môn đã có học liệu, tức là đã xong.

**K26** (32 môn, theo chương trình cập nhật 12/2026):

| Kỳ | Môn |
| :--- | :--- |
| I | **SSK101** (4), **SSK102** (9), **SSK103** (4), **MAN101** (11), **SEL101** (17), **MKT101** (12), **DA101** (14), **AI101** (10), **PRJ101** (10) |
| II | SSK204 (2), SSK205 (2), MAN202 (20), MAN203 (10), DX201 (25), AI202 (15), PRJ202 (10) |
| III | SSK306 (2), SSK307 (2), MAN304 (5), DA302 (15), DA303 (20), AI303 (15), PRJ303 (10) |
| IV | SSK408 (2), SSK409 (2), MAN405 (15), AI404 (20), AI405 (20), PRJ404 (10) |
| V | SSK510 (4), SSK511 (4), OJT501 (160) |

**K25** (môn không nằm trong bảng K26): **BI301**, **AI301**, **DA301**, **SKL104**, **SKL105**, và bộ mẫu dự án **PRJ301** trong `references/`.

- `BI301` là môn K25 nhưng thư mục đang nằm trong `QTKD K26/`. Không tự chuyển.
- Bảng trên thắng số buổi trong `Chương trình Cử nhân Quản trị kinh doanh số K26.xlsx` (tệp này ghi cũ MAN101 13 buổi, SEL101 18 buổi).
- Khoảng 300 tệp trong repo bị hỏng (toàn byte 0 hoặc lẫn dữ liệu khác), chủ yếu ở BI301, SSK101, SSK102, SSK103, PM của SEL101, SSK101, SSK102, SSK103, và toàn bộ `Khung chương trình/02_Outlines_27_Courses/`. Gặp tệp không mở được thì báo, không đoán nội dung để viết lại. Trong đó có 65 tệp `.py`, phần lớn ở `scripts/common_utilities/`; không dựa vào chúng.

**Môn mới chưa có PM chi tiết.** Repo chỉ có thông tin chung của từng môn kỳ II đến kỳ V (số buổi, công cụ, môn tiên quyết) tại `learning_material/obsidian_vault/Học kỳ <số>/<Mã> - <Tên>.md`; chưa có danh sách buổi, bài và CLO. Trước khi viết học liệu cho môn mới:
1. Hỏi người phụ trách có PM của môn không.
2. Nếu được yêu cầu tự soạn, làm bản đề xuất PM theo đúng hai trang tính `CLO môn học` và `PM chi tiết` của `Khung chương trình/01_Course_PMs/QTKD K26/AI101 - AI Foundation.xlsx`, đúng số buổi ở bảng trên, không lặp nội dung môn tiên quyết. Ghi rõ là bản đề xuất.
3. Chỉ viết học liệu sau khi PM được duyệt.

## 5. Cách làm một việc được giao

1. Xác định môn, buổi, loại sản phẩm và phạm vi được phép sửa. Thiếu thông tin nào làm đổi kết quả thì hỏi gộp một lần; phần còn lại chọn cách hiểu hợp lý nhất và ghi rõ.
2. Tạo nhánh riêng cho công việc. Hai agent không sửa cùng một thư mục môn cùng lúc.
3. Đọc nguồn thật (PM, bài đọc, dataset) trước khi viết. Số liệu, tên nút bấm, trích dẫn phải tìm lại được trong nguồn.
4. Làm trọn một buổi mẫu, tự kiểm, gửi người phụ trách duyệt, rồi mới làm các buổi khác. Không sinh hàng loạt bằng cách thay tên doanh nghiệp vào một khuôn câu.
5. Tự kiểm theo mục 7, sửa đến khi hết lỗi.
6. Bàn giao ngắn gọn: đã làm tệp nào, đã kiểm bằng cách nào và kết quả, còn thiếu gì, đã đăng LMS hay chưa.

## 6. Chuẩn bị máy và những thứ không có trong repo

Quy trình, skill, mẫu, logo và công cụ đều nằm trong repo này; không cần lịch sử trao đổi cũ hay hai repo `PTIT_Readings`, `PTIT_Slides` để làm môn mới. Cài một lần:

```bash
pip install -r requirements.txt
cd .agents/skills/html-course-builder/assets/reading-starter && npm install
npm run example && node validate.js example --browser   # nếu báo không mở được trình duyệt thì chạy: npm run setup-browser
# Linux, để xem trước slide đúng phông (chạy ở thư mục gốc của repo):
sudo apt-get install -y fonts-montserrat libreoffice poppler-utils
mkdir -p ~/.config/fontconfig/conf.d && cp .agents/skills/rikkei-course-slides/assets/60-montserrat-bold.conf ~/.config/fontconfig/conf.d/ && fc-cache -f
```

Trên Windows hoặc macOS, cài phông Montserrat từ Google Fonts và xem slide bằng PowerPoint. Máy không cài được trình duyệt hoặc phông thì vẫn dựng được, nhưng phải ghi trong bàn giao là chưa xem bằng mắt.

| Việc | Cần người phụ trách cung cấp |
| :--- | :--- |
| Bắt đầu một môn mới | PM đã duyệt (mục 4) |
| Đọc hoặc đăng LMS | Kết nối MCP của LMS hoặc `LMS_TOKEN` còn hạn, và yêu cầu nêu đúng môn, đúng phần |
| Bài đọc dạy dùng phần mềm phải đăng nhập | Ảnh chụp màn hình, nếu agent không vào được công cụ |
| Exit Quiz trước khi nhập vào LMS | Mở và lưu lại bằng Microsoft Excel trên Windows (định dạng Number). Máy không có Excel thì ghi rõ bước này chưa làm |
| Sửa HTML hoặc slide của môn cũ | Quyền vào repo `PTIT_Readings` hoặc `PTIT_Slides` |
| Môn có tệp hỏng | Bản lành của tệp |

## 7. Kiểm tra trước khi bàn giao

- `python scripts/common_utilities/verify_learning_material.py --course "<thư mục môn>"`: cấu trúc, định dạng, từ cấm.
- `python .agents/skills/tranh-lap-loi-feedback/scripts/kiem_tra_loi_lap.py --course "<thư mục môn>" --session <số buổi> --khai-niem "<bảng khái niệm>"`: dấu hiệu lỗi nội dung từng bị góp ý. Mỗi dòng phải sửa hoặc ghi lý do giữ.
- `python scripts/common_utilities/audit_citations_and_facts.py --course "<thư mục môn>"`: trích dẫn và nguồn.
- Bài đọc HTML: `node .agents/skills/html-course-builder/assets/reading-starter/validate.js <thư mục dựng> --browser`.
- Slide: `python .agents/skills/rikkei-course-slides/scripts/rikkei_deck.py check <tệp.pptx>`, rồi kết xuất và xem từng trang.
- Script không đọc được ý. Vẫn phải đọc lại toàn bộ câu chữ theo danh sách cuối `HUONG_DAN_VAN_PHONG.md`.
- `git status` và `git diff --stat`: không có tệp ngoài phạm vi, nhất là trong `Học liệu đầu ra/`.

Nói đúng mức đã kiểm. Chưa mở trên trình duyệt hoặc chưa xem slide bằng mắt thì ghi là chưa.

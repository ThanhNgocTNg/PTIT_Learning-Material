# Bộ khởi tạo bài đọc HTML

Tách từ bộ dựng AI101 (bản 24/12/2026), bỏ phần riêng của môn. Cần Node.js 20 trở lên.

```bash
cd .agents/skills/html-course-builder/assets/reading-starter
npm install            # chỉ lần đầu
npm run example        # dựng và kiểm bài mẫu trong example/
```

## Dựng một môn mới

Tạo thư mục `learning_material/output/html/<Mã môn>/` gồm:

| Tệp | Bắt buộc | Nội dung |
| :--- | :--- | :--- |
| `course.config.json` | Có | Thông tin môn và đường dẫn nguồn |
| `activities.js` | Có | Hoạt động mở đầu và câu hỏi đối chiếu của từng bài |
| `visuals.js` | Khi có sơ đồ, hình mục 4 hoặc ảnh thao tác | Kiểu trình bày sơ đồ, hình tình huống, ảnh |
| `images/` | Khi có ảnh thao tác | Ảnh và `provenance.json` |
| `course.css` | Không | Kiểu riêng cho hình tự vẽ của môn |

```bash
# chạy từ thư mục gốc của repo
S=.agents/skills/html-course-builder/assets/reading-starter
node $S/build.js learning_material/output/html/MAN202
node $S/validate.js learning_material/output/html/MAN202 --browser   # cần Playwright: npm install playwright && npx playwright install chromium
```

Kết quả: `<Mã môn>_All_In_One.html`, `readings/Session_XX/Lesson_YY/*.html`, `course-manifest.json` (nguồn và mã băm để biết bài nào đã đổi). Ảnh chụp kiểm tra nằm trong `.work/`.

### course.config.json

```json
{
  "code": "MAN202",
  "title": "Tên môn",
  "eyebrow": "QTKD K26 · Rikkei Education",
  "summary": "Một hoặc hai câu giới thiệu môn.",
  "source": "../../pms/QTKD K26/MAN202 - Tên môn",
  "revision": "2027-01-10",
  "companies": { "1": "Tên doanh nghiệp của buổi 1" },
  "sessions": [1, 2],
  "hero": "hero.svg"
}
```

`source` tính từ thư mục dựng. `sessions` (chỉ dựng một số buổi), `companies`, `hero`, `disclosure` không bắt buộc. Tên thư mục nguồn theo mẫu `Session 01 - Tên buổi`, tên bài có `_L01_` và kết thúc bằng `Reading.md`.

### activities.js

Xem [example/activities.js](example/activities.js); hàm khai báo ở [engine/activity-helpers.js](engine/activity-helpers.js). Đường dẫn gọi từ thư mục dựng của môn:

```js
const a = require('../../../../.agents/skills/html-course-builder/assets/reading-starter/engine/activity-helpers');
```

- Khóa là `s<buổi>-l<bài>`, ví dụ `s1-l2`.
- `entry.brief` có đủ `purpose`, `context`, `steps`, `deliverable`, `followUp`.
- `discoveries` có đúng một phần tử cho mỗi tiểu mục `### 3.x` của bài nguồn, theo thứ tự. Tiểu mục không cần câu hỏi dùng `a.reading()`.

### visuals.js

- `diagrams`: mỗi khối `mermaid` trong nguồn cần một phần tử, theo thứ tự xuất hiện: `['kiểu', 'Tiêu đề']`. Các kiểu có sẵn: `two-risks`, `cause-chain`, `technique-tree`, `approval-pipeline`, `control-tiers`, `privacy-gate`, `quality-checks`, `knowledge-stack`, `three-options`, `safe-route` (xem `engine/visuals.css`).
- Sơ đồ có `subgraph`, mũi tên nét đứt hoặc vòng lặp thì tự vẽ: `{title: '…', render: (source, {esc}) => '<svg …>'}`. Hàm nhận nguyên văn Mermaid để đối chiếu đủ nút.
- `cases`: hình mục 4 của từng bài, `{title, lead, after, file, body}`. `after` là một chuỗi có trong bảng hoặc đoạn nguồn; hình đứng ngay sau đó.
- `guides`: ảnh thao tác.

```js
guides: [{
  lesson: 'S01_L03', section: '3.2', image: 'sheets-filter',
  title: 'Bật bộ lọc cho bảng dữ liệu', path: ['Sheets', 'Data', 'Create a filter'],
  crop: [0, 0, 1200, 600],                       // vùng ảnh hiển thị: x, y, rộng, cao
  steps: [['Bấm Data trên thanh menu.', [310, 40, 60, 28]], ['Chọn Create a filter.', [320, 210, 190, 32]]],
  expected: 'Biểu tượng lọc xuất hiện ở mỗi ô tiêu đề.'
}]
```

`images/provenance.json`:

```json
{ "sheets-filter": { "file": "sheets-filter.png", "width": 1920, "height": 900, "source": "https://support.google.com/docs/…", "captureDate": "2027-01-08" } }
```

## Khi bộ dựng dừng lại

Bộ dựng cố ý dừng khi số hoạt động không khớp số tiểu mục, sơ đồ mất nút, thiếu nguồn ảnh, tệp nguồn hỏng. Sửa khai báo hoặc bài nguồn; không bỏ bước kiểm tra để dựng cho qua.

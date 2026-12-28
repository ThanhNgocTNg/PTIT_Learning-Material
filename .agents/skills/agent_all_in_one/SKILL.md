---
name: agent_all_in_one
description: Agent & Kỹ năng đóng gói toàn bộ quy trình, kiến trúc, giao diện và mã nguồn xây dựng Giáo trình Điện tử HTML All-in-One tương tác cao (chuẩn Rikkei Education x PTIT trích xuất từ môn BA201) để tự động hóa xây dựng cho mọi môn học khác (HRM, MKT, QDA, FIN...). Tự động chuyển đổi Khung chương trình (Syllabus) thành 1 file HTML duy nhất với Sidebar, Roadmap N Bước nghiệp vụ, Tabs Bài học/Bài tập, Footer Navigation và Chế độ tối/sáng.
---

# AGENT ALL-IN-ONE: HỆ THỐNG XÂY DỰNG GIÁO TRÌNH ĐIỆN TỬ HTML TƯƠNG TÁC
**Chuẩn Thiết kế & Công nghệ:** Rikkei Education × PTIT (Trích xuất từ dự án chuẩn vàng `BA201_All_In_One.html`)

---

## 1. TỔNG QUAN & MỤC TIÊU ĐẦU RA

**Agent All in one** là bộ kỹ năng chuyên biệt giúp tự động hóa toàn bộ quá trình thiết kế, lập trình và biên dịch tài liệu/khung chương trình (Syllabus) của **bất kỳ môn học nào** thành **01 file HTML All-in-One duy nhất** (`[MaMon]_All_In_One.html`) chạy độc lập offline trên trình duyệt (không cần server backend).

### Đặc điểm cốt lõi của Sản phẩm đầu ra:
1. **Một file duy nhất (All-in-One HTML):** Chứa toàn bộ CSS, Icons (Phosphor Icons), Javascript (GSAP, Tailwind CDN), cấu trúc dữ liệu và nội dung 10-15 chương của môn học.
2. **Trải nghiệm học tập mượt mà (UI/UX WOW):** Giao diện hiện đại, màu sắc nhận diện sắc nét (`#be111c` Rikkei Red / Theme riêng từng môn), hiệu ứng chuyển trang GSAP, Dark/Light Mode với độ tương phản cao.
3. **Cấu trúc phân lớp khoa học:**
   - **Sidebar Navigation:** Menu trượt bên trái, liệt kê tất cả các Chương (Session) kèm mô tả ngắn.
   - **Trang chủ Tổng quan (`view-overview`):** Hero banner, chỉ số thống kê khóa học, danh mục các chương dưới dạng Card tương tác.
   - **Lộ trình Nghiệp vụ Thực chiến (`view-roadmap`):** Lưới N Bước hành trình nghiệp vụ tương ứng từng bài học, kèm Khung chi tiết 3 cột (`Mục tiêu - Kỹ thuật - Đầu ra`) và nút "Chuyển đến học ngay Session này".
   - **Chương học phân Tab (`view-session-X`):** Chuyển đổi qua lại giữa các bài Lý thuyết (`Lesson X`), Bài tập Thực hành (`Bài tập X`) và Tổng kết (`Summary`) mà không cần tải lại trang.

---

## 2. STACK CÔNG NGHỆ BẮT BUỘC (FIXED TECH STACK)

Mọi file HTML All-in-One phải khai báo đúng các CDN thư viện chuẩn sau trong thẻ `<head>`:

```html
<!-- Google Fonts: Inter & Montserrat -->
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@700;800;900&display=swap" rel="stylesheet">
<!-- Phosphor Icons (Icons bộ chuẩn) -->
<script src="https://unpkg.com/@phosphor-icons/web"></script>
<!-- Tailwind CSS CDN -->
<script src="https://cdn.tailwindcss.com"></script>
<!-- GSAP Animation Library -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/gsap.min.js"></script>
<!-- Mermaid JS (cho sơ đồ vector nếu cần) -->
<script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
```

**Cấu hình Tailwind Theme chuẩn:**
```javascript
tailwind.config = {
  theme: {
    extend: {
      colors: {
        rikkei: {
          red: '#be111c',      // Màu chủ đạo (hoặc màu riêng tùy môn học)
          darkred: '#8f0d15',
          light: '#fff5f5',
          border: '#ffd6d9',
          gold: '#f59e0b'
        }
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
        heading: ['Montserrat', 'sans-serif']
      }
    }
  }
}
```

---

## 3. TIÊU CHUẨN THIẾT KẾ CÁC THÀNH PHẦN GIAO DIỆN (UI/UX STANDARDS)

### A. Lộ trình Nghiệp vụ Thực chiến (`Roadmap View`)
- **KHÔNG chia theo chặng chung chung (`Chặng 1, Chặng 2...`)** nếu môn học có quy trình rõ ràng. Hãy vẽ **Hành trình N Bước Nghiệp vụ chuyên sâu (`Bước 1 -> Bước N`)** tương ứng trực tiếp với chủ đề nghiệp vụ của từng bài học/Session.
- **Lưới hiển thị (Grid Layout):** Sử dụng `grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4` để hiển thị các Bước.
- **Khung chi tiết bên dưới (`Roadmap Detail Box`):** Khi học viên chọn 1 Bước, tự động làm nổi bật Card đó (`active highlight`) và hiển thị 3 góc độ chuyên sâu:
  1. `1. Mục tiêu & Nghiệp vụ cốt lõi (Core Activities)` (`<i class="ph-bold ph-target text-amber-600"></i>`)
  2. `2. Kỹ thuật & Công cụ áp dụng (Techniques & Tools)` (`<i class="ph-bold ph-wrench text-blue-600"></i>`)
  3. `3. Đầu ra Nghiệp vụ (Key Deliverables)` (`<i class="ph-bold ph-file-check text-emerald-600"></i>`)
- **Nút Nhảy Nhanh:** Ngay trên tiêu đề Khung chi tiết, đặt nút bấm `Chuyển đến học ngay Session này (<i class="ph-bold ph-arrow-right"></i>)` (`onclick="showSession(sNum)"`).

### B. Cấu trúc Tab Lý thuyết (`Lesson X`)
Mỗi bài học lý thuyết (`type = "LT"`) trong Session được hiển thị dưới dạng Tab Panel:
- **Badge Tiêu đề:** `Lesson X • Lý thuyết chuyên sâu` + Tiêu đề bài học + Vai trò & Doanh nghiệp Case Study.
- **3 Trụ cột Kiến thức (`3 Key Pillars`):** Lưới `grid-cols-1 md:grid-cols-3 gap-6`. Mỗi trụ cột có Icon box màu sắc riêng (Đỏ, Xanh dương, Vàng/Xanh lá), từ khóa chính, tiêu đề đầy đủ và danh sách kiến thức chi tiết.
- **Trực quan hóa Sơ đồ & Phương pháp luận (`Diagram Section`):** Hiển thị Flowchart SVG hoặc Mermaid biểu diễn luồng quy trình, công cụ phái sinh. Đảm bảo nền SVG có màu trắng/sáng hoặc độ tương phản cao khi chuyển sang Dark Mode (`bg-white dark:bg-gray-800`).
- **Diễn biến Cốt truyện Liền mạch (`Story Arc Case Study`):** **QUY TẮC BẮT BUỘC:** Trong 1 Session, toàn bộ các Lesson BẮT BUỘC dùng chung DUY NHẤT 1 Doanh nghiệp Case Study cốt lõi (chuẩn mực BI301: S01 Zara, S02 Netflix...). Ưu tiên chọn doanh nghiệp gần gũi, quen thuộc với sinh viên và bối cảnh Việt Nam (Vinamilk, MWG, VinFast, Highlands, Haidilao, CellphoneS, Base.vn, Coolmate...), với số liệu và tình huống thuộc các năm gần đây (từ 2020 đến nay). Tuyệt đối không phân mảnh mỗi lesson 1 case.
  1. *Ứng dụng thực chiến tại Doanh nghiệp trọng tâm xuyên suốt Session (`Core Company Study`)*
  2. *Mở rộng Đa ngành (`Cross-Industry Adaptation`)* cho các lĩnh vực khác (FMCG, Banking, E-commerce...).

### C. Cấu trúc Tab Bài tập Thực hành (`Bài tập X` / `btth`)
**QUY TẮC VÀNG CHUẨN RIKKEI:** Bài thực hành KHÔNG ghi là `Lesson X` hay `BTTH` mà phải ghi rõ là **`Bài tập 1`**, **`Bài tập 2`**... trên cả thanh Tab Navigation lẫn Header Badge.
Nội dung Bài thực hành KHÔNG nhồi nhét cốt truyện lý thuyết mà phải tái cấu trúc thành **3 Khối Chuyên biệt**:
1. **Khối 1: Bài toán thực tế & Bối cảnh nhập vai (`Problem Statement Banner`)**
   - Khung viền màu xanh ngọc (`border-l-8 border-emerald-600 bg-emerald-50/60`), nêu ngắn gọn tình huống kinh doanh, Nỗi đau vận hành (`Pain points`) và vai trò nhiệm vụ của học viên.
2. **Khối 2: Nổi bật Các Task Học viên Cần Làm (`Actionable Tasks Grid`)**
   - Đóng khung riêng biệt kèm nhãn `Bắt buộc • Đầu ra thực hành`.
   - Mỗi Task được phân rã rõ ràng theo thang đo Bloom (`Task 1: Nhận diện`, `Task 2: Mô hình hóa`, `Task 3: Đánh giá ROI`, `Task 4: Thiết kế MVP`...), đặt trong Card có viền màu nổi bật (`border-2 border-emerald-400`, `border-blue-400`...), nhãn góc phải và checkbox icon lớn.
3. **Khối 3: 💡 Gợi ý tổng quan & Hướng dẫn cách làm (`Implementation Guidance & Hints`)**
   - Đặt ngay phía dưới các Task (trong khung nền vàng nhạt `bg-amber-50/80 border border-amber-300`). Cung cấp định hướng từng bước, mẹo xử lý điểm nghẽn và sơ đồ Flowchart hướng dẫn thực chiến.

### D. Thanh Điều hướng Cuối bài (`Footer Navigation Bar`)
Ở phần cuối (`phía cuối`) của mọi Lesson / Bài tập (`LT`, `TH`, `btth`, `sum`), trước thẻ đóng `</article>`, bắt buộc tích hợp thanh Footer Navigation:
- **Nút bên trái:** `Bài trước (Previous Lesson)` (`onclick="prevLessonInSession(sNum, currentLId)"`).
- **Nút bên phải:** `Chuyển sang Bài tiếp theo (Next Lesson)` (`onclick="nextLessonInSession(sNum, currentLId)"`). Nếu đang ở Tab cuối cùng (Summary), chuyển thành `Chuyển sang Chương tiếp theo (Next Session)`.
- **Hành vi tự động (`Smooth Scroll to Top`):** Khi nhấn chuyển bài, hàm JavaScript tự động cuộn trang mượt mà lên đầu bài học mới (`window.scrollTo({ top: 0, behavior: 'smooth' })`).

### E. Nút Nổi Lên Đầu Trang (`Back to Top Button`)
- Đặt nút tròn cố định ở góc dưới bên phải (`fixed bottom-6 right-6 md:bottom-8 md:right-8 z-50 rounded-2xl bg-blue-600 text-white shadow-xl`).
- Lắng nghe sự kiện `window.addEventListener('scroll')`: khi `window.scrollY > 300` thì hiện ra (`opacity-100 pointer-events-auto translate-y-0`), ngược lại thì ẩn đi (`opacity-0 pointer-events-none translate-y-4`). Nhấn vào gọi `window.scrollTo({ top: 0, behavior: 'smooth' })`.

---

## 4. QUY TRÌNH KỸ THUẬT XÂY DỰNG TỰ ĐỘNG (IMPLEMENTATION WORKFLOW)

Khi nhận yêu cầu xây dựng Giáo trình All-in-One cho một môn học mới (hoặc chỉnh sửa môn hiện tại), Agent thực hiện chuẩn theo **4 Bước**:

### Bước 1: Chuẩn bị Dữ liệu Khung Chương trình (`Syllabus Schema`)
Khởi tạo hoặc tải mảng cấu trúc dữ liệu `$Syllabus` trong script PowerShell (`build_all_in_one_slides.ps1` hoặc `build_[mamon]_all_in_one.ps1`).
Mỗi phần tử trong `$Syllabus` đại diện cho 1 Lesson với đầy đủ các trường:
`s` (Session #), `l` (Lesson #), `type` ("LT" hay "TH"), `title`, `company`, `role`, `kw1..kw3`, `kw1_title..kw3_title`, `kw1_desc..kw3_desc`, `other_company`, `other_domain`, `story_prev`, `story_next`.

### Bước 2: Thiết lập Bộ Script PowerShell HEREDOC Builder
Tạo script PowerShell chuyển đổi tự động (`build_all_in_one_slides.ps1`). Script sử dụng kỹ thuật chuỗi HEREDOC (`@" ... "@`) để nối tuần tự:
1. Header & Styles (`<head>`, CSS variables, Dark mode overrides).
2. Top Navigation Bar (Logo, tiêu đề môn, theme toggle, menu trigger).
3. Sidebar Navigation Menu (vòng lặp `foreach` qua các Session).
4. View 1: Overview Page (`#view-overview`).
5. View 2: Roadmap Page (`#view-roadmap` với lưới N bước và Detail Box).
6. View 3..N+2: Session Pages (`#view-session-1` đến `#view-session-N`). Bên trong mỗi Session có Sub-header, Tab Navigation Buttons (Lesson 1, Lesson 2, Bài tập 1, Tổng kết) và các Tab Panel (`article class="lesson-panel"`).
7. Footer Navigation Bar trong từng `article`.
8. Floating Back to Top Button & JavaScript Controller Functions (`showView`, `showSession`, `showLessonTab`, `nextLessonInSession`, `prevLessonInSession`, `showRoadmapDetail`, `toggleTheme`, `scrollToTop`).

### Bước 3: Ghi File với Mã hóa UTF-8 BOM Chuẩn xác
Để đảm bảo hiển thị hoàn hảo tiếng Việt có dấu trên mọi trình duyệt Windows/macOS, bắt buộc ghi ra file HTML bằng `UTF-8 with BOM`:
```powershell
$OutPath = Join-Path $PSScriptRoot "[MaMon]_All_In_One.html"
$utf8Bom = New-Object System.Text.UTF8Encoding($true)
[System.IO.File]::WriteAllText($OutPath, $html, $utf8Bom)
```

### Bước 4: Kiểm định Tự động (`Automatic Verification`)
Sau khi chạy script build ra file `.html`, luôn chạy script kiểm thử (`verify_html.ps1`) để xác nhận:
- Số lượng Session View (`id="view-session-X"`) khớp 100% với số chương trong Syllabus.
- Số lượng nút chuyển trang `showSession(X)` trong Sidebar, Overview Card và Roadmap Detail Box.
- Không có ký tự rác lỗi phông (`System.Collections.Hashtable`, `$()` chưa parse).
- Khả năng hoạt động mượt mà của Tab, Next/Prev Lesson và Back to Top.

---

## 5. THAM KHẢO & MẪU SCRIPT (TEMPLATES & REFERENCES)

Để xem mẫu mã nguồn PowerShell Builder và HTML Skeleton hoàn chỉnh trích xuất từ môn `BA201`, hãy kiểm tra các file trong thư mục của skill này:
- `templates/build_all_in_one_template.ps1`: Mẫu script PowerShell chuẩn hóa, có thể thay đổi biến `$CourseCode`, `$CourseName`, `$Syllabus` để build ngay cho môn học mới.
- `templates/verify_html_template.ps1`: Mẫu script kiểm thử tính toàn vẹn của file HTML All-in-One sau khi tạo.

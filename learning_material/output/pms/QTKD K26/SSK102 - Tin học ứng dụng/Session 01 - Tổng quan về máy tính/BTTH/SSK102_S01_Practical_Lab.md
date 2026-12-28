# Bài tập Thực hành Session 01: Thao tác cơ bản trên Hệ điều hành, Giám sát hiệu năng và An toàn số

<div style="background: linear-gradient(135deg, #f0f9ff, #e0f2fe); border-left: 6px solid #0284c7; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #0f172a; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>💻</span> Bối Cảnh Thực Hành Nghiệp Vụ
  </h3>
  <p style="font-size: 1.05em; color: #334155; line-height: 1.7;">
    Bạn vừa gia nhập ban hỗ trợ kỹ thuật và văn phòng chuyển đổi số tại Học viện. Máy trạm văn phòng mà bạn tiếp quản (hoặc máy tính cá nhân của bạn) hiện đang vận hành rất chậm chạp: Thời gian phản hồi ứng dụng lâu, con trỏ chuột thường xuyên quay tròn giật lag khi mở tệp, nhiều ứng dụng nặng chiếm dụng bộ nhớ RAM, phân vùng ổ đĩa hệ thống chứa nhiều danh mục tệp tin chưa được rà soát phân bổ khiến không gian bộ nhớ ảo bị thu hẹp, và trình duyệt web chứa nhiều tệp rác đệm (Cache) chưa được dọn dẹp.
  </p>
  <p style="font-size: 1.05em; color: #334155; line-height: 1.7; margin-bottom: 0;">
    Nhiệm vụ của bạn trong buổi thực hành hôm nay là vận dụng kiến thức về kiến trúc phần cứng, mô hình chu trình IPSO, hệ điều hành (Windows hoặc macOS) và kỹ năng duyệt web an toàn để chuẩn hóa toàn diện thiết bị: Đọc thông số cấu hình và giám sát hiệu năng tài nguyên hệ thống, bật hiển thị định dạng tệp và phân tích trực quan không gian phân bổ lưu trữ ổ đĩa, thiết lập thanh dấu trang tra cứu học thuật, và <strong>nhập toàn bộ nội dung trả lời kèm ảnh chụp màn hình minh chứng trực tiếp vào ô nộp bài trên hệ thống LMS</strong>.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Hình Thức Làm Bài Trực Tiếp Trên LMS & Khả Năng Tương Thích Đa Nền Tảng (Windows & macOS):**
> - **Làm bài trực tiếp trên hệ thống LMS**: Sinh viên không nộp tệp rời rạc. Toàn bộ nội dung trả lời (thông số kỹ thuật, số liệu đo đạc, giải thích) và hình ảnh chụp màn hình minh chứng (Screenshot) đều được nhập/dán trực tiếp vào ô soạn thảo nội dung (Rich Text Box) của bài tập trên hệ thống LMS.
> - **Hỗ trợ đầy đủ 100% cho cả 2 hệ điều hành**: Sinh viên sử dụng máy tính chạy **Windows** hoặc **macOS (MacBook)** đều thực hiện đầy đủ các nhiệm vụ theo hướng dẫn song song chi tiết bên dưới.
> - **Kỹ thuật chụp và dán ảnh màn hình nhanh vào LMS**:
>   - **Trên Windows**: Nhấn tổ hợp phím **`Win + Shift + S`** (hoặc phím `PrtScn`), quét vùng màn hình cần chụp ➔ Nhấp chuột vào ô nội dung trên LMS và nhấn **`Ctrl + V`** để dán ảnh trực tiếp.
>   - **Trên macOS**: Nhấn tổ hợp phím **`Cmd + Control + Shift + 4`** để chụp vùng màn hình lưu thẳng vào bộ nhớ tạm Clipboard (hoặc `Cmd + Shift + 4` lưu ảnh ra Desktop rồi chèn vào ô) ➔ Nhấp vào ô nội dung trên LMS và nhấn **`Cmd + V`** để dán ảnh trực tiếp.
> - Tuyệt đối không can thiệp hay xóa các tệp tin hệ thống trong thư mục hệ điều hành gốc (`C:\Windows`, `Program Files`, hoặc `/System`, `/Library`).

---

### 🧭 Bảng Đối Chiếu Thao Tác Tương Đương: Windows vs macOS

| Nghiệp Vụ Kỹ Thuật | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Xem cấu hình máy (CPU, RAM, OS)** | `Settings ➔ System ➔ About` (hoặc `Win + R` gõ `dxdiag`) | Menu Apple (****) góc trên trái ➔ **About This Mac** (hoặc `System Settings ➔ General ➔ About`) |
| **Chụp ảnh màn hình dán vào LMS** | Nhấn **`Win + Shift + S`** ➔ Dán (`Ctrl + V`) vào LMS | Nhấn **`Cmd + Control + Shift + 4`** ➔ Dán (`Cmd + V`) vào LMS |
| **Giám sát hiệu năng (CPU, RAM)** | Mở **Task Manager** (`Ctrl + Shift + Esc`) ➔ Tab **Processes** / **Performance** | Mở **Activity Monitor** (`Cmd + Space`) ➔ Tab **Memory** / **CPU** |
| **Quản trị tiến trình & Buộc thoát** | Task Manager ➔ Tab **Processes** ➔ Chọn app ➔ **End Task** | Activity Monitor ➔ Chọn tiến trình ➔ Bấm nút **X** ➔ **Force Quit** |
| **Bật hiển thị đuôi file (.docx, .pdf)** | File Explorer ➔ `View ➔ Show ➔ File name extensions` | Finder ➔ `Settings ➔ Advanced ➔ Show all filename extensions` |
| **Phân tích phân bổ ổ đĩa (Storage)** | Mở `Settings` ➔ `System` ➔ `Storage` | Menu Apple (****) ➔ `System Settings` ➔ `General` ➔ `Storage` |
| **Xóa cache / Dấu trang trình duyệt** | Xóa cache: `Ctrl + Shift + Delete`<br>Lưu Bookmark: `Ctrl + D` | Xóa cache: `Cmd + Shift + Delete`<br>Lưu Bookmark: `Cmd + D` |
| **Nộp bài thực hành** | Nhập nội dung & dán ảnh trực tiếp vào ô LMS | Nhập nội dung & dán ảnh trực tiếp vào ô LMS |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Chẩn Đoán Cấu Hình Phần Cứng & Giám Sát Hiệu Năng Hệ Thống (30% Thang điểm)

1. **Đọc và ghi nhận thông số cấu hình máy tính:**
   - **Trên Windows**: Mở `Settings` ➔ `System` ➔ `About` (hoặc nhấn `Windows + R`, gõ `dxdiag` và nhấn Enter).
   - **Trên macOS**: Nhấp biểu tượng quả táo (****) góc trên bên trái màn hình ➔ Chọn **About This Mac (Giới thiệu về máy Mac này)** ➔ Chọn `More Info` (hoặc vào `System Settings` ➔ `General` ➔ `About`).
   - Nhập trực tiếp các thông tin sau vào ô nội dung bài nộp trên LMS:
     ```text
     [PHẦN 1: THÔNG SỐ PHẦN CỨNG THIẾT BỊ LÀM VIỆC]
     - Họ và tên sinh viên: ... | Mã sinh viên: ... | Lớp: ...
     - Tên và thế hệ vi xử lý (CPU / Apple Silicon Chip): ...
     - Dung lượng bộ nhớ RAM vật lý (Unified Memory / RAM): ... GB
     - Dung lượng ổ cứng còn trống (Ổ C: trên Win / Ổ Macintosh HD trên Mac): ... GB
     - Tên và phiên bản hệ điều hành (Windows Edition & Version / macOS Version): ...
     ```
   - **Chụp ảnh minh chứng 1**: Chụp ảnh màn hình cửa sổ hiển thị thông số cấu hình máy tính của bạn (`Win + Shift + S` trên Windows / `Cmd + Control + Shift + 4` trên macOS) ➔ **Dán trực tiếp ảnh vào ô nội dung trên LMS** ngay bên dưới mục này.

2. **Giám sát hiệu năng tài nguyên thời gian thực & Nhận diện ứng dụng chiếm dụng RAM:**
   - **Trên Windows**: Nhấn tổ hợp phím **`Ctrl + Shift + Esc`** mở **Task Manager** ➔ Chuyển sang tab **Processes** (hoặc tab **Performance**).
     - Quan sát tỷ lệ phần trăm sử dụng hiện tại của **CPU** và **Memory (RAM)**.
     - Nhấp vào tiêu đề cột **Memory** để sắp xếp theo thứ tự giảm dần: Nhận diện **02 ứng dụng/tiến trình đang chiếm dụng nhiều dung lượng RAM nhất** trên máy tính của bạn (ví dụ: Google Chrome, MS Edge, Zalo, Microsoft Word, IDE...).
   - **Trên macOS**: Nhấn **`Cmd + Space`**, gõ **Activity Monitor** và nhấn Enter ➔ Chuyển sang tab **Memory**.
     - Quan sát mục **Memory Used** (Dung lượng RAM đã sử dụng) và biểu đồ **Memory Pressure** (Áp lực bộ nhớ).
     - Nhấp vào cột **Memory** để sắp xếp giảm dần: Nhận diện **02 ứng dụng đang chiếm dụng nhiều RAM nhất**.
   - Nhập vào ô nội dung trên LMS:
     ```text
     [PHẦN 2: GIÁM SÁT HIỆU NĂNG TÀI NGUYÊN THỜI GIAN THỰC]
     - Tỷ lệ sử dụng CPU thời gian thực: ... %
     - Mức sử dụng bộ nhớ RAM thời gian thực: ... % (hoặc ... GB / Tổng số ... GB)
     - Tên 02 ứng dụng đang chiếm dụng nhiều bộ nhớ RAM nhất hiện tại:
       1. [Tên ứng dụng 1]: ... MB (hoặc GB) RAM
       2. [Tên ứng dụng 2]: ... MB (hoặc GB) RAM
     ```
   - **Chụp ảnh minh chứng 2**: Chụp ảnh màn hình cửa sổ Task Manager (tab Processes hiển thị cột Memory) hoặc Activity Monitor (tab Memory) ➔ **Dán trực tiếp ảnh vào ô nội dung trên LMS**.

3. **Thực hành nguyên tắc tắt an toàn tiến trình treo (Not Responding):**
   - **Trên Windows**: Mở thử ứng dụng phụ (Paint / Calculator), quan sát trong tab **Processes** của Task Manager, chọn ứng dụng và nhấp **End Task**.
   - **Trên macOS**: Mở thử ứng dụng phụ (Calculator / Notes), mở **Activity Monitor** (`Cmd + Space`), trong tab **CPU** chọn ứng dụng và bấm biểu tượng dừng (**X**) ➔ Chọn **Quit** (hoặc **Force Quit**) để hiểu cơ chế can thiệp an toàn của Hệ điều hành.
   - Trình bày ngắn gọn 1-2 câu trong ô nội dung trên LMS: *Tại sao khi gặp ứng dụng bị treo đơ, người dùng nên sử dụng công cụ End Task / Force Quit thay vì ấn giữ nút nguồn vật lý để tắt cưỡng bức máy tính?*

---

### Nhiệm Vụ 2: Bật Hiển Thị Đuôi Mở Rộng & Phân Tích Phân Bổ Dung Lượng Ổ Đĩa (File Extensions & Storage Analysis) (35% Thang điểm)

1. **Kích hoạt tính năng hiển thị phần mở rộng tệp tin (File Name Extensions):**
   - Để nhận diện chính xác các định dạng tệp tin và phòng tránh cạm bẫy mã độc mở rộng kép (như `.pdf.exe`), sinh viên bật hiển thị phần mở rộng:
     - **Trên Windows**: Trong File Explorer, chọn menu `View ➔ Show ➔ Tích chọn File name extensions` (trên Windows 11) hoặc chọn tab `View ➔ Tích chọn ô File name extensions` (trên Windows 10).
     - **Trên macOS**: Trong Finder, vào menu `Finder ➔ Settings (hoặc Preferences) ➔ Thẻ Advanced ➔ Tích chọn "Show all filename extensions"`.

2. **Phân tích phân bổ dung lượng ổ đĩa hệ thống (Storage Analyzer):**
   - **Trên Windows**:
     - Nhấn tổ hợp phím **`Win + I`** mở **Settings** ➔ Chọn **System** ➔ Chọn **Storage**.
     - Hệ điều hành sẽ tự động quét và hiển thị chi tiết các phân nhóm chiếm dụng dung lượng trên ổ đĩa hệ thống (`C:`):
       - **Installed apps**: Các phần mềm, công cụ đã cài đặt.
       - **Temporary files**: Tệp tin tạm thời, tệp tải về, bộ nhớ đệm cache hệ điều hành.
       - **Other / Documents / Pictures**: Các tệp tin dữ liệu của người dùng.
     - Nhấp vào mục **Temporary files** để quan sát danh sách chi tiết các loại tệp rác: *Delivery Optimization Files, Thumbnails, Temporary Internet Files, Recycle Bin, Windows Update Cleanup...*
   - **Trên macOS**:
     - Nhấp biểu tượng Apple (****) góc trên bên trái ➔ Chọn **System Settings (Cài đặt hệ thống)** ➔ Chọn **General (Cài đặt chung)** ➔ Chọn **Storage (Dung lượng)** *(hoặc trên macOS cũ: About This Mac ➔ Thẻ Storage)*.
     - Quan sát biểu đồ phân bổ dung lượng ổ đĩa hệ thống **Macintosh HD**:
       - **Applications**: Dung lượng các ứng dụng cài đặt.
       - **macOS / System Data**: Dữ liệu hệ thống và các tệp đệm cache.
       - **Documents / Developer / Trash**: Dữ liệu người dùng và thùng rác.
     - Nhấp vào biểu tượng thông tin `(i)` cạnh các mục để quan sát chi tiết danh sách các ứng dụng hoặc tệp tin chiếm dụng dung lượng lớn nhất.

3. **Ghi nhận thông số phân bổ ổ đĩa và minh chứng dán trực tiếp vào LMS:**
   - Nhập trực tiếp các số liệu sau vào ô nội dung bài nộp trên LMS:
     ```text
     [PHẦN 3: PHÂN TÍCH LƯU TRỮ Ổ ĐĨA & ĐỊNH DẠNG TỆP TIN]
     - Trạng thái hiển thị phần mở rộng tệp (.docx, .pdf, .exe): [Đã bật thành công]
     - Tổng dung lượng ổ đĩa hệ thống: ... GB (Đã dùng: ... GB | Còn trống: ... GB)
     - Tỷ lệ phần trăm ổ đĩa còn trống: ... %
     - Danh mục chiếm dụng dung lượng lớn nhất trên ổ cứng: [Installed apps / Applications / System Data] - Dung lượng: ... GB
     - Dung lượng danh mục tệp tạm thời (Temporary files trên Win / System Data & Caches trên Mac): ... MB (hoặc GB)
     - Nhận định an toàn số: Ổ đĩa hệ thống của bạn có đang ở mức dung lượng an toàn không? (Khuyến nghị: Phân vùng hệ thống nên trống tối thiểu 15 - 20% dung lượng để đảm bảo không gian hoán đổi bộ nhớ ảo Virtual Memory và duy trì tốc độ đọc/ghi của ổ SSD).
     ```
   - **Chụp ảnh minh chứng 3**: Chụp ảnh màn hình cửa sổ phân tích dung lượng lưu trữ (**Settings ➔ Storage** trên Windows hoặc **System Settings ➔ General ➔ Storage** trên macOS) hiển thị rõ thanh phân bổ dung lượng và các phân nhóm dữ liệu ➔ **Dán trực tiếp ảnh vào ô nội dung trên LMS**.

---

### Nhiệm Vụ 3: Thiết Lập Trình Duyệt Web & Kỹ Thuật Tra Cứu Học Thuật (25% Thang điểm)

1. **Dọn dẹp và bảo mật trình duyệt web (Google Chrome / MS Edge / Safari):**
   - Mở trình duyệt web. Nhấn tổ hợp phím **`Ctrl + Shift + Delete`** (trên Windows) hoặc **`Cmd + Shift + Delete`** (trên macOS với Chrome/Edge; trên Safari vào `Safari ➔ Clear History`).
   - Thực hành dọn dẹp **Bộ nhớ đệm (Cached images and files)** và Cookies để giải phóng bộ nhớ.

2. **Tổ chức Thanh Dấu Trang (Bookmark Bar) phục vụ học tập:**
   - Bật thanh dấu trang: Nhấn **`Ctrl + Shift + B`** (Windows) hoặc **`Cmd + Shift + B`** (macOS).
   - Nhấp chuột phải vào thanh dấu trang ➔ Chọn **Add folder (Thêm thư mục)**: `01_CongThongTin_PTIT`.
   - Mở cổng thông tin đào tạo của trường, nhấn tổ hợp phím **`Ctrl + D`** (Windows) hoặc **`Cmd + D`** (macOS) để lưu liên kết trực tiếp vào thư mục vừa tạo.

3. **Tra cứu tài liệu học thuật với toán tử tìm kiếm nâng cao:**
   - Sử dụng Google Search với cú pháp toán tử nâng cao:
     `"Tin học ứng dụng" site:edu.vn filetype:pdf`
   - Tải 01 tệp tài liệu định dạng PDF phù hợp về máy tính và lưu vào thư mục học tập của bạn.

4. **Minh chứng trên LMS:**
   - Nhập vào ô nội dung trên LMS:
     ```text
     [PHẦN 4: AN TOÀN SỐ & TRA CỨU HỌC THUẬT]
     - Cú pháp toán tử tìm kiếm nâng cao đã thực hiện: ...
     - Tên tệp tài liệu PDF đã tra cứu và tải về: ...
     ```
   - **Chụp ảnh minh chứng 4**: Chụp ảnh màn hình trình duyệt hiển thị thanh Bookmark có thư mục `01_CongThongTin_PTIT` hoặc ảnh trang kết quả tìm kiếm nâng cao ➔ **Dán trực tiếp ảnh vào ô nội dung trên LMS**.

---

### Nhiệm Vụ 4: Rà Soát Toàn Diện & Hoàn Tất Nộp Bài Trên LMS (10% Thang điểm)

1. **Rà soát nội dung trong ô bài nộp trên LMS:**
   - Sinh viên kiểm tra lại toàn bộ nội dung đã nhập vào ô soạn thảo LMS, đảm bảo có đủ 4 phần:
     - [x] Thông số phần cứng thiết bị + **Ảnh chụp màn hình 1** (Cấu hình hệ thống).
     - [x] Chỉ số giám sát tài nguyên CPU/RAM & 2 ứng dụng chiếm dụng RAM nhất + **Ảnh chụp màn hình 2** (Task Manager / Activity Monitor).
     - [x] Số liệu phân tích ổ đĩa + **Ảnh chụp màn hình 3** (Cửa sổ Storage Settings / macOS Storage hiển thị phân bổ ổ đĩa và các danh mục).
     - [x] Cú pháp toán tử tìm kiếm + **Ảnh chụp màn hình 4** (Thanh dấu trang / Kết quả tìm kiếm).
2. **Định dạng bài nộp & Nhấn gửi:**
   - Đảm bảo các đoạn văn ngay ngắn, ảnh chụp màn hình hiển thị rõ ràng, không bị vỡ hạt hay che khuất chữ.
   - Nhấn nút **Gửi bài / Nộp bài (Submit assignment)** trên hệ thống LMS để hoàn tất bài thực hành.

---

## 📋 BẢNG ĐỐI CHIẾU Ý NGHĨA CÁC PHÂN NHÓM DUNG LƯỢNG HỆ THỐNG (SYSTEM STORAGE BREAKDOWN)

*Bảng tra cứu giúp sinh viên hiểu rõ bản chất từng danh mục lưu trữ khi phân tích dung lượng ổ đĩa trên hệ điều hành:*

| Danh Mục Lưu Trữ | Mô Tả Bản Chất Kỹ Thuật | Vai Trò & Lưu Ý Vận Hành | Nền Tảng Tương Ứng |
| :--- | :--- | :--- | :--- |
| **Installed Apps / Applications** | Không gian lưu trữ mã nguồn nhị phân, thư viện liên kết và tài nguyên của các phần mềm cài đặt. | Chiếm dung lượng cố định lớn nhất; cần gỡ cài đặt đúng quy trình khi không sử dụng. | Windows / macOS |
| **Temporary Files** | Các tệp tin được phần mềm tạo ra tạm thời trong quá trình hoạt động (tệp đệm in ấn, báo cáo lỗi, tệp nháp). | Giúp HĐH chạy mượt mà nhưng thường tích tụ phình to theo thời gian nếu không dọn dẹp. | Windows Storage / macOS Caches |
| **Thumbnails (Hình thu nhỏ)** | Bộ nhớ đệm lưu trữ trước các ảnh thu nhỏ của tệp tin/video để tăng tốc độ hiển thị trong Explorer/Finder. | Tự động sinh ra khi duyệt thư mục hình ảnh; không gây hại cho hệ thống. | Windows Storage |
| **Delivery Optimization Files** | Dữ liệu đệm phục vụ phân phối bản cập nhật Windows giữa các máy tính trong cùng mạng nội bộ. | Tự động sinh ra trong các bản cập nhật HĐH định kỳ. | Windows Storage |
| **Recycle Bin / Trash** | Không gian lưu trữ tạm các tệp tin người dùng đã xóa vào thùng rác nhưng chưa xóa vĩnh viễn. | Vẫn chiếm dụng dung lượng ổ đĩa thật cho đến khi thực hiện thao tác Empty. | Windows / macOS |
| **Thư mục Downloads** | Nơi lưu trữ mặc định toàn bộ tệp tin tải về từ trình duyệt (bộ cài đặt, tệp tài liệu, ảnh, video...). | Thường là nguyên nhân chính gây đầy ổ đĩa do thói quen quên phân loại tệp. | Cả 2 hệ điều hành |
| **System Data / macOS** | Dữ liệu nhân hệ điều hành, tệp nhật ký (logs), bộ nhớ ảo (swap/pagefile) và snapshot hệ thống. | Do HĐH tự động quản lý để duy trì sự ổn định, không thể can thiệp tùy tiện. | macOS / Windows |

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ CHI TIẾT (RUBRIC CHẤM ĐIỂM)

| Tiêu Chí Đánh Giá | Xuất Sắc (8.5 - 10) | Khá (7.0 - 8.4) | Cần Cải Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Cấu hình phần cứng & Giám sát hiệu năng (30%)** | Nhập đầy đủ, chính xác 4 thông số phần cứng vào ô LMS; có ảnh chụp cấu hình máy rõ nét; giám sát đúng chỉ số CPU/RAM và nhận diện chuẩn 2 ứng dụng chiếm nhiều RAM nhất kèm ảnh chụp Task Manager / Activity Monitor; giải thích chuẩn cơ chế End Task / Force Quit. | Ghi nhận được thông số phần cứng nhưng còn thiếu 1 mục; ảnh chụp hơi mờ hoặc chỉ nêu được 1 ứng dụng ngốn RAM. | Không xác định được thông số cấu hình; thiếu ảnh chụp minh chứng; không biết cách thao tác trên công cụ Task Manager / Activity Monitor. |
| **Hiển thị đuôi tệp & Phân tích dung lượng ổ đĩa (35%)** | Bật hiển thị đuôi tệp thành công; mở đúng công cụ phân tích lưu trữ Storage; đo lường và nhập chính xác các chỉ số phân bổ ổ đĩa (Tổng dung lượng, Đã dùng, Còn trống, Danh mục chiếm dung lượng lớn nhất) vào LMS; có nhận định chuẩn xác về an toàn bộ nhớ ảo và dán ảnh chụp màn hình Storage sắc nét vào LMS. | Mở được giao diện Storage nhưng nhập thiếu 1-2 chỉ số dung lượng; ảnh chụp còn hơi mờ hoặc thiếu nhận định an toàn. | Không tìm được công cụ Storage; không biết cách đọc các chỉ số phân bổ dung lượng; thiếu ảnh chụp minh chứng dán vào LMS. |
| **Bảo mật duyệt web & Tìm kiếm nâng cao (25%)** | Thao tác xóa Cache/Cookies thành thạo; tạo thư mục dấu trang và lưu liên kết bằng phím tắt `Ctrl + D` / `Cmd + D`; thực hiện đúng cú pháp toán tử nâng cao `site:` và `filetype:`; có ảnh chụp minh chứng dán vào LMS. | Xóa được dữ liệu duyệt web; tạo được dấu trang nhưng tìm kiếm nâng cao chưa đúng cú pháp toán tử; ảnh chụp còn thiếu. | Chưa biết cách xóa bộ nhớ đệm trình duyệt; không thao tác được phím tắt và toán tử tìm kiếm cơ bản; thiếu minh chứng. |
| **Trình bày & Hoàn tất nộp bài trên LMS (10%)** | Toàn bộ thông tin điền và 4 ảnh chụp màn hình minh chứng được bố trí ngay ngắn, rõ ràng trong ô nội dung bài nộp trên LMS; nộp bài đúng hạn. | Đầy đủ nội dung và ảnh nhưng trình bày còn hơi xô lệch, chưa phân tách các phần rõ ràng. | Thiếu ảnh chụp minh chứng hoặc dán lỗi ảnh; để trống các ô nội dung yêu cầu; nộp trễ hạn. |

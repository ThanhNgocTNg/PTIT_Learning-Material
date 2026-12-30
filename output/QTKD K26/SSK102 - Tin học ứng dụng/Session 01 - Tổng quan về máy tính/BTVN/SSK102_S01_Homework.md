# Bài tập về nhà Session 01: Tổng quan về máy tính

<div style="background: linear-gradient(135deg, #fdf4ff, #fae8ff); border-left: 6px solid #c026d3; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #4a044e; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>💻</span> Tình Huống Thực Tế: Chuẩn Hóa Môi Trường Số & Đánh Giá Thiết Bị Cá Nhân (Windows & macOS)
  </h3>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7;">
    Bạn vừa bước chân vào giảng đường đại học và chuẩn bị bước vào chuỗi ngày học tập với hàng chục bài tập môn học, tài liệu giáo trình và dữ liệu số. Dù bạn sử dụng máy tính chạy <strong>Windows</strong> hay <strong>macOS (MacBook)</strong>, việc nắm bắt chính xác năng lực phần cứng, kiểm soát tải hiệu năng, phân tích dung lượng bộ nhớ lưu trữ và thiết lập trình duyệt khoa học ngay từ tuần đầu tiên là chìa khóa then chốt để đảm bảo máy vận hành ổn định, mượt mà và an toàn suốt học kỳ.
  </p>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7; margin-bottom: 0;">
    Nhiệm vụ của bạn là thực hiện trực tiếp các thao tác chẩn đoán phần cứng, giám sát hiệu năng CPU/RAM, kích hoạt hiển thị phần mở rộng tệp tin chống mã độc, phân tích dung lượng ổ đĩa hệ thống, thiết lập hệ thống dấu trang học thuật 4 nhóm chuyên nghiệp, và <strong>nhập toàn bộ nội dung trả lời kèm ảnh chụp màn hình minh chứng trực tiếp vào ô nộp bài trên hệ thống LMS</strong>.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Hình Thức Làm Bài Trực Tiếp Trên LMS & Hỗ Trợ Đa Nền Tảng (Windows & macOS):**
> - **Làm bài trực tiếp trên hệ thống LMS**: Toàn bộ nội dung trả lời (thông số kỹ thuật, số liệu phân tích) và hình ảnh chụp màn hình minh chứng (Screenshot) đều được nhập/dán trực tiếp vào ô soạn thảo nội dung (Rich Text Box) của bài tập về nhà trên LMS.
> - **Hỗ trợ đầy đủ 100% cho cả 2 hệ điều hành**: Sinh viên sử dụng máy tính chạy **Windows** hoặc **macOS (MacBook)** đều thực hiện đầy đủ các nhiệm vụ theo hướng dẫn song song bên dưới.
> - **Kỹ thuật chụp và dán ảnh màn hình nhanh vào LMS**:
>   - **Trên Windows**: Nhấn tổ hợp phím **`Win + Shift + S`** (hoặc `PrtScn`), quét vùng màn hình cần chụp ➔ Nhấp chuột vào ô nội dung trên LMS và nhấn **`Ctrl + V`** để dán ảnh trực tiếp.
>   - **Trên macOS**: Nhấn tổ hợp phím **`Cmd + Control + Shift + 4`** để chụp vùng màn hình lưu thẳng vào Clipboard ➔ Nhấp vào ô nội dung trên LMS và nhấn **`Cmd + V`** để dán ảnh trực tiếp.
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

## 🎯 CÁC NHIỆM VỤ THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Chẩn Đoán Cấu Hình Phần Cứng & Giám Sát Hiệu Năng Thiết Bị Cá Nhân (30% Thang điểm)

1. **Kiểm tra và ghi nhận thông số cấu hình máy tính cá nhân:**
   - **Trên Windows**: Mở `Settings` ➔ `System` ➔ `About` (hoặc nhấn `Windows + R`, gõ `dxdiag` và nhấn Enter).
   - **Trên macOS**: Nhấp vào menu quả táo (****) góc trên bên trái ➔ Chọn **About This Mac (Giới thiệu về máy Mac này)** ➔ Chọn `More Info` (hoặc vào `System Settings` ➔ `General` ➔ `About`).
   - Nhập trực tiếp các thông số sau vào ô bài làm trên LMS:
     ```text
     [PHẦN 1: THÔNG SỐ PHẦN CỨNG MÁY TÍNH CÁ NHÂN]
     - Họ và tên sinh viên: ... | Mã sinh viên: ... | Lớp: ...
     - Thiết bị sử dụng: [Laptop Windows / MacBook]
     - Tên và thế hệ vi xử lý (CPU / Apple Silicon Chip): ...
     - Dung lượng bộ nhớ RAM vật lý (RAM / Unified Memory): ... GB
     - Dung lượng còn trống của phân vùng hệ thống (Ổ C / Macintosh HD): ... GB
     - Tên và phiên bản hệ điều hành (Windows Edition & Version / macOS Version): ...
     ```
   - **Chụp ảnh minh chứng 1**: Chụp ảnh màn hình cửa sổ hiển thị thông số cấu hình máy tính cá nhân (`Win + Shift + S` trên Windows / `Cmd + Control + Shift + 4` trên macOS) ➔ **Dán trực tiếp ảnh vào ô nội dung trên LMS**.

2. **Giám sát hiệu năng tài nguyên thời gian thực & Nhận diện ứng dụng chiếm dụng RAM:**
   - **Trên Windows**: Nhấn **`Ctrl + Shift + Esc`** mở **Task Manager** ➔ Tab **Processes** (hoặc **Performance**).
     - Quan sát tỷ lệ sử dụng **CPU** và **Memory (RAM)** thời gian thực.
     - Sắp xếp cột **Memory** giảm dần: Nhận diện **02 ứng dụng đang chiếm dụng nhiều RAM nhất** trên máy tính của bạn.
   - **Trên macOS**: Nhấn **`Cmd + Space`**, mở **Activity Monitor** ➔ Tab **Memory**.
     - Quan sát dung lượng **Memory Used** và biểu đồ **Memory Pressure**.
     - Nhấp cột **Memory** giảm dần: Nhận diện **02 ứng dụng chiếm nhiều RAM nhất**.
   - Nhập vào ô nội dung trên LMS:
     ```text
     [PHẦN 2: GIÁM SÁT HIỆU NĂNG TÀI NGUYÊN THỜI GIAN THỰC]
     - Tỷ lệ sử dụng CPU hiện tại: ... %
     - Mức sử dụng bộ nhớ RAM: ... % (hoặc ... GB / Tổng số ... GB)
     - 02 Ứng dụng chiếm dụng nhiều RAM nhất hiện tại:
       1. [Tên ứng dụng 1]: ... MB (hoặc GB) RAM
       2. [Tên ứng dụng 2]: ... MB (hoặc GB) RAM
     ```
   - **Chụp ảnh minh chứng 2**: Chụp ảnh màn hình cửa sổ Task Manager (tab Processes) hoặc Activity Monitor (tab Memory) ➔ **Dán trực tiếp ảnh vào ô nội dung trên LMS**.

3. **Nguyên tắc an toàn khi xử lý ứng dụng treo (Not Responding):**
   - Trả lời ngắn gọn 1-2 câu trong ô nội dung LMS: *Tại sao khi một ứng dụng bị đơ (Not Responding), sinh viên không nên giữ nút nguồn vật lý để tắt cưỡng bức máy tính mà nên dùng công cụ End Task (Windows) hoặc Force Quit (macOS)? Nêu rủi ro đối với dữ liệu và ổ cứng nếu tắt nguồn đột ngột.*

---

### Nhiệm Vụ 2: Bật Hiển Thị Đuôi Mở Rộng & Phân Tích Phân Bổ Dung Lượng Ổ Đĩa (35% Thang điểm)

1. **Kích hoạt hiển thị phần mở rộng tệp tin (File Name Extensions):**
   - Để nhận diện chính xác các định dạng tệp tin và phòng tránh mã độc mở rộng kép (như `.pdf.exe`, `.docx.vbs`):
     - **Trên Windows**: File Explorer ➔ Menu `View ➔ Show ➔ Tích chọn File name extensions` (Windows 11) hoặc tab `View ➔ Tích ô File name extensions` (Windows 10).
     - **Trên macOS**: Finder ➔ Menu `Finder ➔ Settings (Preferences) ➔ Advanced ➔ Tích chọn "Show all filename extensions"`.

2. **Phân tích phân bổ dung lượng ổ đĩa hệ thống (Storage Analyzer):**
   - **Trên Windows**:
     - Nhấn **`Win + I`** mở **Settings** ➔ Chọn **System** ➔ Chọn **Storage**.
     - Quan sát các nhóm chiếm dụng dung lượng trên ổ đĩa hệ thống (`C:`):
       - **Installed apps**: Các ứng dụng và phần mềm cài đặt.
       - **Temporary files**: Tệp tạm thời, bộ nhớ đệm cache hệ thống.
       - **Other / Documents / Pictures**: Dữ liệu cá nhân của người dùng.
   - **Trên macOS**:
     - Menu Apple (****) ➔ **System Settings** ➔ **General** ➔ **Storage**.
     - Quan sát biểu đồ phân bổ dung lượng ổ đĩa **Macintosh HD**:
       - **Applications**: Ứng dụng cài đặt.
       - **macOS / System Data**: Dữ liệu hệ thống và tệp bộ nhớ đệm cache.
       - **Documents / Trash**: Tài liệu người dùng và thùng rác.

3. **Ghi nhận thông số phân tích lưu trữ và minh chứng dán vào LMS:**
   - Nhập trực tiếp các số liệu sau vào ô nội dung bài nộp trên LMS:
     ```text
     [PHẦN 3: PHÂN TÍCH LƯU TRỮ Ổ ĐĨA & ĐỊNH DẠNG TỆP TIN]
     - Trạng thái hiển thị phần mở rộng tệp (.docx, .pdf, .exe): [Đã bật thành công]
     - Tổng dung lượng ổ đĩa hệ thống: ... GB (Đã dùng: ... GB | Còn trống: ... GB)
     - Tỷ lệ phần trăm ổ đĩa còn trống: ... %
     - Danh mục chiếm dụng dung lượng lớn nhất trên máy: [Installed apps / Applications / System Data] - Dung lượng: ... GB
     - Dung lượng danh mục tệp tạm thời (Temporary files trên Win / System Data & Caches trên Mac): ... MB (hoặc GB)
     - Nhận định an toàn số: Ổ đĩa hệ thống của bạn có đang ở mức dung lượng an toàn không? (Khuyến nghị: Phân vùng hệ thống nên trống tối thiểu 15 - 20% dung lượng để đảm bảo không gian hoán đổi bộ nhớ ảo Virtual Memory và duy trì tốc độ đọc/ghi của ổ SSD).
     ```
   - **Chụp ảnh minh chứng 3**: Chụp ảnh màn hình cửa sổ phân tích dung lượng lưu trữ (**Settings ➔ Storage** trên Windows hoặc **System Settings ➔ General ➔ Storage** trên macOS) hiển thị rõ thanh phân bổ dung lượng và các phân nhóm dữ liệu ➔ **Dán trực tiếp ảnh vào ô nội dung trên LMS**.

---

### Nhiệm Vụ 3: Chuẩn Hóa Môi Trường Duyệt Web & Tra Cứu Học Thuật (25% Thang điểm)

1. **Dọn dẹp bộ nhớ đệm trình duyệt web (Google Chrome / MS Edge / Safari):**
   - Mở trình duyệt, nhấn tổ hợp phím **`Ctrl + Shift + Delete`** (Windows) hoặc **`Cmd + Shift + Delete`** (macOS với Chrome/Edge; Safari vào `Safari ➔ Xóa lịch sử...`).
   - Chọn dọn dẹp **Bộ nhớ đệm (Cached images and files)** và Cookies để giải phóng dung lượng và đảm bảo trình duyệt luôn tải về dữ liệu mới nhất từ cổng đào tạo.

2. **Thiết lập Cấu trúc Thanh Dấu Trang (Bookmark Bar) 4 nhóm chuyên nghiệp:**
   - Nhấn **`Ctrl + Shift + B`** (Windows) hoặc **`Cmd + Shift + B`** (macOS) để luôn hiển thị thanh dấu trang.
   - Tạo 4 thư mục phân loại nghiệp vụ trên thanh dấu trang (chuột phải vào thanh dấu trang ➔ Thêm thư mục):
     - `01_CongThongTin_PTIT`: Lưu đường dẫn Cổng đào tạo, Cổng khảo thí, và LMS trường.
     - `02_CongCu_VanPhong`: Lưu đường dẫn Google Drive, Email sinh viên.
     - `03_CoSoDuLieu_KinhTe`: Lưu ít nhất 2 trang tra cứu dữ liệu kinh tế uy tín (Tổng cục Thống kê `gso.gov.vn`, Vietstock, World Bank Data...).
     - `04_KyNang_NgheNghiep`: Lưu đường dẫn các cổng thông tin việc làm, LinkedIn hoặc tài liệu học tập nghề nghiệp.
   - Sử dụng phím tắt **`Ctrl + D`** (Windows) hoặc **`Cmd + D`** (macOS) để lưu các trang web vào đúng thư mục tương ứng.

3. **Thực hành toán tử tìm kiếm nâng cao (Search Operators):**
   - Sử dụng Google Search với cú pháp toán tử nâng cao:
     `"Kinh tế số" site:edu.vn filetype:pdf`
   - Tải 01 tệp tài liệu nghiên cứu học thuật định dạng PDF về máy tính của bạn.

4. **Minh chứng trên LMS:**
   - Nhập vào ô nội dung trên LMS:
     ```text
     [PHẦN 4: AN TOÀN SỐ & TRA CỨU HỌC THUẬT]
     - Danh sách 4 thư mục dấu trang đã thiết lập: 01_CongThongTin_PTIT, 02_CongCu_VanPhong, 03_CoSoDuLieu_KinhTe, 04_KyNang_NgheNghiep
     - Cú pháp toán tử tìm kiếm nâng cao đã thực hiện: ...
     - Tên tệp tài liệu PDF đã tra cứu và tải về: ...
     ```
   - **Chụp ảnh minh chứng 4**: Chụp ảnh màn hình trình duyệt hiển thị thanh Bookmark có đủ 4 thư mục hoặc ảnh trang kết quả tìm kiếm nâng cao ➔ **Dán trực tiếp ảnh vào ô nội dung trên LMS**.

---

### Nhiệm Vụ 4: Rà Soát Toàn Diện & Hoàn Tất Nộp Bài Trên LMS (10% Thang điểm)

1. **Rà soát nội dung trong ô bài nộp trên LMS:**
   - Sinh viên kiểm tra lại toàn bộ nội dung đã nhập vào ô soạn thảo LMS, đảm bảo có đủ 4 phần:
     - [x] Thông số phần cứng thiết bị + **Ảnh chụp màn hình 1** (Cấu hình hệ thống).
     - [x] Chỉ số giám sát tài nguyên CPU/RAM & 2 ứng dụng chiếm dụng RAM nhất + **Ảnh chụp màn hình 2** (Task Manager / Activity Monitor).
     - [x] Số liệu phân tích ổ đĩa + **Ảnh chụp màn hình 3** (Cửa sổ Storage Settings / macOS Storage hiển thị phân bổ dung lượng và các danh mục).
     - [x] Cú pháp toán tử tìm kiếm + **Ảnh chụp màn hình 4** (Thanh dấu trang 4 nhóm / Kết quả tìm kiếm).
2. **Định dạng bài nộp & Nhấn gửi:**
   - Đảm bảo các đoạn văn ngay ngắn, ảnh chụp màn hình hiển thị rõ ràng, không bị vỡ hạt hay che khuất chữ.
   - Nhấn nút **Gửi bài / Nộp bài (Submit assignment)** trên hệ thống LMS để hoàn tất bài tập về nhà.

---

## 📋 BẢNG ĐỐI CHIẾU Ý NGHĨA CÁC PHÂN NHÓM DUNG LƯỢNG HỆ THỐNG (SYSTEM STORAGE BREAKDOWN)

*Bảng tra cứu giúp sinh viên hiểu rõ bản chất từng danh mục lưu trữ khi phân tích dung lượng ổ đĩa trên hệ điều hành:*

| Danh Mục Lưu Trữ | Mô Tả Bản Chất Kỹ Thuật | Vai Trò & Lưu Ý Vận Hành | Nền Tảng Tương Ứng |
| :--- | :--- | :--- | :--- |
| **Installed Apps / Applications** | Không gian lưu trữ mã nguồn nhị phân, thư viện liên kết và tài nguyên của các phần mềm cài đặt. | Chiếm dung lượng cố định lớn nhất; cần gỡ cài đặt đúng quy trình khi không sử dụng. | Windows / macOS |
| **Temporary Files** | Các tệp tin được phần mềm tạo ra tạm thời trong quá trình hoạt động (tệp đệm in ấn, báo cáo lỗi, tệp nháp). | Giúp HĐH chạy mượt mà nhưng thường tích tụ phình to theo thời gian nếu không rà soát. | Windows Storage / macOS Caches |
| **Thumbnails (Hình thu nhỏ)** | Bộ nhớ đệm lưu trữ trước các ảnh thu nhỏ của tệp tin/video để tăng tốc độ hiển thị trong Explorer/Finder. | Tự động sinh ra khi duyệt thư mục hình ảnh; không gây hại cho hệ thống. | Windows Storage |
| **Delivery Optimization Files** | Dữ liệu đệm phục vụ phân phối bản cập nhật Windows giữa các máy tính trong cùng mạng nội bộ. | Tự động sinh ra trong các bản cập nhật HĐH định kỳ. | Windows Storage |
| **Recycle Bin / Trash** | Không gian lưu trữ tạm các tệp tin người dùng đã xóa vào thùng rác nhưng chưa xóa vĩnh viễn. | Vẫn chiếm dụng dung lượng ổ đĩa thật cho đến khi thực hiện thao tác Empty. | Windows / macOS |
| **Thư mục Downloads** | Nơi lưu trữ mặc định toàn bộ tệp tin tải về từ trình duyệt (bộ cài đặt, tệp tài liệu, ảnh, video...). | Thường là nguyên nhân chính gây đầy ổ đĩa do thói quen quên phân loại tệp. | Cả 2 hệ điều hành |
| **System Data / macOS** | Dữ liệu nhân hệ điều hành, tệp nhật ký (logs), bộ nhớ ảo (swap/pagefile) và snapshot hệ thống. | Do HĐH tự động quản lý để duy trì sự ổn định, không thể can thiệp tùy tiện. | macOS / Windows |

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ CHI TIẾT (RUBRIC CHẤM ĐIỂM)

| Tiêu Chí Đánh Giá | Xuất Sắc (8.5 - 10) | Khá (7.0 - 8.4) | Cần Cải Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Cấu hình phần cứng & Giám sát hiệu năng (30%)** | Nhập đầy đủ, chính xác 4 thông số phần cứng vào ô LMS; có ảnh chụp cấu hình máy rõ nét; giám sát đúng chỉ số CPU/RAM và nhận diện chuẩn 2 ứng dụng chiếm nhiều RAM nhất kèm ảnh chụp Task Manager / Activity Monitor; giải thích chuẩn cơ chế End Task / Force Quit và rủi ro tắt nguồn cưỡng bức. | Ghi nhận được thông số phần cứng nhưng còn thiếu 1 mục; ảnh chụp hơi mờ hoặc chỉ nêu được 1 ứng dụng ngốn RAM. | Không xác định được thông số cấu hình; thiếu ảnh chụp minh chứng; không biết cách thao tác trên công cụ Task Manager / Activity Monitor. |
| **Hiển thị đuôi tệp & Phân tích dung lượng ổ đĩa (35%)** | Bật hiển thị đuôi tệp thành công; mở đúng công cụ phân tích lưu trữ Storage; đo lường và nhập chính xác các chỉ số phân bổ ổ đĩa (Tổng dung lượng, Đã dùng, Còn trống, Danh mục chiếm dung lượng lớn nhất) vào LMS; có nhận định chuẩn xác về an toàn bộ nhớ ảo và dán ảnh chụp màn hình Storage sắc nét vào LMS. | Mở được giao diện Storage nhưng nhập thiếu 1-2 chỉ số dung lượng; ảnh chụp còn hơi mờ hoặc thiếu nhận định an toàn. | Không tìm được công cụ Storage; không biết cách đọc các chỉ số phân bổ dung lượng; thiếu ảnh chụp minh chứng dán vào LMS. |
| **Bảo mật duyệt web & Tìm kiếm nâng cao (25%)** | Thao tác xóa Cache/Cookies thành thạo; thiết lập đầy đủ 4 thư mục dấu trang phân nhóm học tập chuyên nghiệp; thực hiện đúng cú pháp toán tử nâng cao `site:` và `filetype:`; có ảnh chụp minh chứng dán vào LMS. | Xóa được dữ liệu duyệt web; tạo được 2-3 thư mục dấu trang; tìm kiếm nâng cao chưa đúng cú pháp toán tử; ảnh chụp còn thiếu. | Chưa biết cách xóa bộ nhớ đệm trình duyệt; không thao tác được phím tắt và toán tử tìm kiếm cơ bản; thiếu minh chứng. |
| **Trình bày & Hoàn tất nộp bài trên LMS (10%)** | Toàn bộ thông tin điền và 4 ảnh chụp màn hình minh chứng được bố trí ngay ngắn, rõ ràng trong ô nội dung bài nộp trên LMS; nộp bài đúng hạn. | Đầy đủ nội dung và ảnh nhưng trình bày còn hơi xô lệch, chưa phân tách các phần rõ ràng. | Thiếu ảnh chụp minh chứng hoặc dán lỗi ảnh; để trống các ô nội dung yêu cầu; nộp trễ hạn. |

# Bài tập Thực hành Session 09: Thực hành tổng hợp: Soạn thảo văn bản + Trang tính + Thiết kế bài thuyết trình

<div style="background: linear-gradient(135deg, #fdf4ff, #fae8ff); border-left: 6px solid #c026d3; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #4a044e; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>🎓</span> Bối Cảnh Nghiệp Vụ: Chuỗi Tích Hợp Công Cụ Quản Trị Dự Án Sự Kiện
  </h3>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7;">
    Đồ án thực hành tổng hợp cuối học phần đánh giá toàn diện năng lực <strong>Tích hợp liên thông công cụ số (Cross-tool Integration Pipeline)</strong> của sinh viên trong một kịch bản tác nghiệp thực tế của doanh nghiệp: Quản trị và triển khai chiến dịch tổ chức sự kiện <strong>"Hội Thảo Đổi Mới Sáng Tạo &amp; Khởi Nghiệp Số Sinh Viên (PTIT InnoFest 2026)"</strong>.
  </p>
  <p style="font-size: 1.05em; color: #4a044e; line-height: 1.7; margin-bottom: 0;">
    Dữ liệu không nằm rời rạc mà luân chuyển theo chuỗi giá trị quản trị thông tin chuẩn mực:
    <br><strong>Phân tích dữ liệu khách mời &amp; tài trợ (Google Sheets) ➔ Soạn thảo báo cáo kế hoạch sự kiện chuẩn học thuật (Google Docs) ➔ Thiết kế bài thuyết trình báo cáo ban lãnh đạo (Google Slides) ➔ Đóng gói phân quyền hồ sơ an toàn trên đám mây (Google Drive)</strong>.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Kỷ Luật Tích Hợp Đa Nền Tảng & Tương Thích Tuyệt Đối (Windows & macOS):**
> - **Hỗ trợ đầy đủ 100% cho cả 2 hệ điều hành**: Toàn bộ chuỗi tác nghiệp liên công cụ (Sheets ➔ Docs ➔ Slides ➔ Drive) được thiết kế vận hành song song hoàn hảo trên cả máy tính chạy **Windows** và **macOS (MacBook)**.
> - **Nguyên tắc luân chuyển dữ liệu không vỡ định dạng**: Khi sao chép dữ liệu từ Sheets sang Docs, sử dụng tùy chọn dán liên kết hoặc định dạng bảng chuẩn mực; khi đưa biểu đồ sang Slides, sử dụng tính năng **Linked Chart (Biểu đồ liên kết)** để số liệu tự động cập nhật khi bảng tính gốc thay đổi.
> - Bắt buộc xuất bản đầy đủ cả tệp nguồn đám mây và tệp đóng gói tĩnh PDF để lưu trữ hồ sơ nghiệp vụ.

---

### 🧭 Bảng Đối Chiếu Thao Tác & Phím Tắt Tương Đương Chuỗi Công Cụ: Windows vs macOS

| Phân Hệ Nghiệp Vụ | Nghiệp Vụ Kỹ Thuật | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- | :--- |
| **Google Sheets** | **Khóa dải ô tuyệt đối ($)** | Nhấn phím **`F4`** | Nhấn phím **`Fn + F4`** (hoặc **`Cmd + T`**) |
| **Google Sheets** | **Xuống dòng trong ô** | `Alt + Enter` | `Option + Enter` |
| **Google Sheets** | **Dấu ngăn cách đối số hàm** | Phẩy `,` (Locale US) / Chấm phẩy `;` (Locale VN) | Phẩy `,` (Locale US) / Chấm phẩy `;` (Locale VN) |
| **Google Docs** | **Ngắt trang báo cáo độc lập** | `Ctrl + Enter` | `Cmd + Enter` |
| **Google Docs** | **Gán Styles Heading 1 / 2** | `Ctrl + Alt + 1` / `Ctrl + Alt + 2` | `Cmd + Option + 1` / `Cmd + Option + 2` |
| **Google Docs** | **Ghim hàng tiêu đề bảng** | Chuột phải dòng tiêu đề ➔ Ghim hàng | Chạm 2 ngón Trackpad (hoặc `Control + Click`) ➔ Ghim hàng |
| **Google Slides** | **Tạo mới / Nhân bản Slide** | `Ctrl + M` / `Ctrl + D` | `Cmd + M` / `Cmd + D` |
| **Google Slides** | **Nhóm / Hủy nhóm khối sơ đồ** | `Ctrl + Alt + G` / `Ctrl + Alt + Shift + G` | `Cmd + Option + G` / `Cmd + Option + Shift + G` |
| **Google Slides** | **Trình chiếu kiểm tra báo cáo** | `Ctrl + F5` (hoặc nút Trình chiếu) | `Cmd + Return` / `Cmd + Enter` (hoặc nút Trình chiếu) |
| **Google Drive** | **Phân quyền chia sẻ hồ sơ** | Chuột phải vào thư mục ➔ Chia sẻ | Chạm 2 ngón tay trên Trackpad ➔ Chia sẻ |
| **Toàn hệ thống** | **Dán không định dạng** | `Ctrl + Shift + V` | `Cmd + Shift + V` |
| **Toàn hệ thống** | **Xuất bản tệp PDF** | `Ctrl + P` (chọn Save as PDF) hoặc `Tệp ➔ Tải xuống ➔ PDF` | `Cmd + P` (chọn Save as PDF) hoặc `Tệp ➔ Tải xuống ➔ PDF` |

---

## 🎯 CÁC GIAI ĐOẠN TRIỂN KHAI THỰC HÀNH TÍCH HỢP

Sinh viên thực hiện tuần tự qua 4 giai đoạn kỹ thuật với bộ dữ liệu nguồn được cung cấp sẵn:

### Giai Đoạn 1: Xử Lý Dữ Liệu & Phân Tích Tài Trợ Trên Trang Tính (Google Sheets) (25% Thang điểm)
1. **Khởi tạo và nhập dữ liệu:**
   - Tạo một tệp Google Sheets mang tên: `1_Data_Khach_Moi_[HọVaTên]`.
   - Sao chép toàn bộ 20 bản ghi từ **Bộ Dữ Liệu Nguồn Chuẩn Hóa** (ở phần dưới) vào trang tính.
2. **Kỹ thuật bảng tính chuyên sâu đã học:**
   - **Data Validation:** Cấu hình Dropdown cho cột *Nhóm Khách Hàng* (`C2:C21`) với 2 giá trị chuẩn: `VIP` và `Tiêu chuẩn`.
   - **Định dạng tiền tệ:** Định dạng cột *Giá Trị Tài Trợ Dự Kiến* sang kiểu tiền tệ Việt Nam có dấu phân cách hàng nghìn và ký hiệu `₫` (căn lề phải).
   - **Cố định hàng:** Thiết lập `Xem ➔ Cố định ➔ 1 hàng` cho tiêu đề bảng.
   - **Chuyển đổi bảng có cấu trúc:** Chuyển vùng dữ liệu thành bảng có cấu trúc (`Định dạng ➔ Chuyển đổi thành bảng`).
3. **Thống kê tính toán & Định dạng có điều kiện:**
   - Sử dụng hàm `=SUM(D2:D21)` để tính **Tổng kinh phí tài trợ dự kiến toàn sự kiện**.
   - Sử dụng hàm `=SUMIF(C2:C21, "VIP", D2:D21)` để tính **Tổng kinh phí tài trợ từ nhóm khách mời VIP** *(Lưu ý: trên Mac dùng `Fn + F4` / `Cmd + T` để khóa ô nếu cần)*.
   - Thiết lập công thức tính **Tỷ trọng tài trợ của nhóm VIP** (`=Tổng_VIP / Tổng_Kinh_Phí`).
   - **Conditional Formatting:** Tự động tô màu nền xanh lá nhạt (`#dcfce7`) cho các khoản tài trợ lớn từ **30.000.000 ₫** trở lên.
4. **Trích xuất dữ liệu & Trực quan hóa:**
   - Bật bộ lọc (Filter) để trích xuất riêng danh sách các khách mời thuộc nhóm **VIP** (chuẩn bị đưa sang Báo cáo ở Giai đoạn 2).
   - Vẽ một **Biểu đồ tròn (Pie Chart)** thể hiện cơ cấu tỷ trọng tài trợ giữa nhóm VIP và nhóm Tiêu chuẩn. Đặt tiêu đề biểu đồ rõ ràng: *"Cơ Cấu Kinh Phí Tài Trợ Dự Kiến PTIT InnoFest 2026"*.

---

### Giai Đoạn 2: Xây Dựng Báo Cáo Kế Hoạch Sự Kiện Hoàn Chỉnh (Google Docs) (30% Thang điểm)
1. **Thiết lập tài liệu chuẩn thể thức:**
   - Tạo tệp Google Docs mang tên: `2_Bao_Cao_Su_Kien_[HọVaTên]`.
   - Thiết lập chế độ **Có trang (Pages)**, khổ giấy **A4**, căn lề tiêu chuẩn: Trên `2.0 cm` – Dưới `2.0 cm` – Trái `3.0 cm` – Phải `2.0 cm`.
   - Phông chữ thống nhất: **Times New Roman** hoặc **Arial**, cỡ chữ `12pt`, khoảng cách dòng `1.5`, giãn cách sau đoạn `6pt`, căn đều hai bên (**Justify** - phím tắt `Ctrl + Shift + J` trên Windows / `Cmd + Shift + J` trên macOS).
2. **Cấu trúc báo cáo 3 trang chuẩn mực:**
   - **Trang 1 - Trang bìa & Mục lục:**
     - Nửa trên là Trang bìa trang trọng: Tên trường, khoa, tiêu đề báo cáo kế hoạch, thông tin sinh viên thực hiện.
     - Sử dụng tính năng ngắt trang (`Ctrl + Enter` trên Windows / `Cmd + Enter` trên macOS) và chèn **Mục lục tự động (Table of Contents)** có số trang.
     - Bật tùy chọn **Trang đầu tiên khác biệt (Different first page)** để ẩn hoàn toàn số trang và Header/Footer tại trang bìa.
   - **Trang 2 - Kế hoạch tổng thể sự kiện (Heading 1 & Heading 2):**
     - Đề mục `1. Bối cảnh & Mục tiêu tổ chức hội thảo` (Heading 1 - `Ctrl + Alt + 1` / `Cmd + Option + 1`).
     - Đề mục `1.1. Mục tiêu truyền thông và kết nối doanh nghiệp` (Heading 2 - `Ctrl + Alt + 2` / `Cmd + Option + 2`).
     - Đề mục `1.2. Thời gian, địa điểm và quy mô dự kiến` (Heading 2).
   - **Trang 3 - Danh sách khách mời danh dự (VIP) & Dự toán kinh phí (Heading 1 & Heading 2):**
     - Đề mục `2. Danh sách đối tác chiến lược & Khách mời danh dự (VIP)` (Heading 1).
     - **Kỹ thuật tích hợp:** Chèn bảng dữ liệu danh sách khách mời VIP đã được lọc từ Google Sheets sang. Căn chỉnh bảng chuẩn mực (cột chữ căn trái, cột số tiền tài trợ căn phải, cột STT căn giữa), kích hoạt tính năng **Ghim hàng tiêu đề (Pin header row)** bằng thao tác chuột phải (Windows) hoặc chạm 2 ngón Trackpad (macOS).
     - Đề mục `2.2. Tổng kết nguồn lực tài trợ dự kiến`: Trình bày số liệu tổng tài trợ và tỷ trọng nhóm VIP đã tính toán ở Giai đoạn 1.
3. **Đầu trang và chân trang:**
   - Header: *"Kế Hoạch Tổ Chức Hội Thảo PTIT InnoFest 2026"* (chữ nghiêng `9pt`, căn phải).
   - Footer: Đánh số trang tự động ở góc dưới bên phải (bắt đầu hiển thị từ trang 2).

---

### Giai Đoạn 3: Thiết Kế Bộ Trang Chiếu Báo Cáo Lãnh Đạo (Google Slides) (20% Thang điểm)
1. **Thiết lập giao diện nhận diện thương hiệu qua Edit Theme:**
   - Tạo tệp Google Slides mang tên: `3_Slide_Bao_Cao_[HọVaTên]`.
   - Đảm bảo tỷ lệ màn hình rộng **16:9**.
   - Vào menu `Trang trình bày ➔ Chỉnh sửa giao diện (Edit theme)` để cấu hình logo huy hiệu `🎓 PTIT InnoFest` cố định ở góc trên bên phải, phông chữ tiêu đề không chân hiện đại (Roboto/Montserrat) và bảng màu chủ đạo (Xanh dương đậm `#1e3a8a` và Xanh lá `#15803d`).
2. **Cấu trúc 5 trang chiếu súc tích:**
   - **Slide 1 - Tiêu đề (Title):** Tên sự kiện *"Hội Thảo Đổi Mới Sáng Tạo & Khởi Nghiệp Số Sinh Viên 2026"*, Đơn vị tổ chức, Họ tên sinh viên.
   - **Slide 2 - Mục tiêu & Điểm nổi bật:** Trình bày 3 thông điệp chính về quy mô sự kiện (500 sinh viên, 20 doanh nghiệp công nghệ, 10 dự án đổi mới sáng tạo).
   - **Slide 3 - Cơ cấu khách mời & Nhà tài trợ (Kỹ thuật tích hợp):**
     - Chèn **Biểu đồ tròn liên kết (Linked Chart)** từ tệp Google Sheets đã vẽ ở Giai đoạn 1 (`Chèn ➔ Biểu đồ ➔ Từ Trang tính`).
     - Nêu bật con số tổng tài trợ dự kiến và tỷ trọng đóng góp của nhóm VIP.
   - **Slide 4 - Quy trình tổ chức 3 bước:**
     - Thiết kế sơ đồ quy trình 3 giai đoạn bằng Shapes/Diagram: *Giai đoạn 1: Tiếp đón & Khai mạc ➔ Giai đoạn 2: Tọa đàm chuyên đề & Trình diễn công nghệ ➔ Giai đoạn 3: Kết nối đầu tư & Khen thưởng*.
     - Cài đặt hiệu ứng hoạt ảnh xuất hiện tuần tự theo nhấp chuột cho 3 khối quy trình.
   - **Slide 5 - Kế hoạch triển khai & Đề xuất phê duyệt:** Tóm tắt mốc tiến độ chính và thông điệp kêu gọi sự đồng thuận từ Ban Giám hiệu.
3. **Ghi chú diễn giả (Speaker Notes):** Nhập 2 - 3 câu kịch bản phát biểu vào khung Speaker Notes tại Slide 2 và Slide 3.

---

### Giai Đoạn 4: Đóng Gói Hồ Sơ & Cấu Hình Phân Quyền Đám Mây (Google Drive) (25% Thang điểm)
1. **Khởi tạo và tổ chức thư mục hồ sơ:**
   - Khởi tạo một thư mục trên Google Drive mang tên: `SSK102_Final_Project_[MãSV]_[HọVaTên]`.
   - Đưa đầy đủ **03 tệp tin sản phẩm gốc** vào thư mục:
     - `1_Data_Khach_Moi_[HọVaTên]` (Google Sheets)
     - `2_Bao_Cao_Su_Kien_[HọVaTên]` (Google Docs)
     - `3_Slide_Bao_Cao_[HọVaTên]` (Google Slides)
   - Xuất bản thêm **02 tệp PDF** (Bản PDF của Báo cáo Docs và Bản PDF của Slide trình chiếu - phím tắt `Ctrl + P` / `Cmd + P`) để Giảng viên đối soát bố cục chuẩn xác.
2. **Cấu hình phân quyền truy cập theo nguyên tắc Least Privilege:**
   - Nhấp chuột phải (hoặc chạm 2 ngón Trackpad trên macOS) vào thư mục hồ sơ ➔ Chọn **Chia sẻ (Share)**.
   - Cấu hình: **Bất kỳ ai có đường liên kết (Anyone with the link)** với vai trò là **Người nhận xét (Commenter)**.
   - Mở Cài đặt bánh răng ⚙️: Tắt quyền của Editor để bảo vệ toàn vẹn hồ sơ.
3. **Nộp bài:** Sao chép đường liên kết thư mục Google Drive nộp lên hệ thống học tập LMS.

---

## 📋 BỘ DỮ LIỆU NGUỒN CHUẨN HÓA 20 KHÁCH MỜI & TÀI TRỢ

*Sinh viên sao chép chính xác danh sách dữ liệu sau vào Google Sheets ở Giai đoạn 1:*

| Mã KM | Tên Doanh Nghiệp / Tổ Chức | Nhóm Khách Hàng | Giá Trị Tài Trợ Dự Kiến (VNĐ) | Người Đại Diện |
| :--- | :--- | :--- | :--- | :--- |
| KM01 | Công ty Cổ phần Rikkei Education | VIP | 50.000.000 | Ông Nguyễn Viết Lâm |
| KM02 | Tập đoàn Công nghệ FPT Software | VIP | 45.000.000 | Bà Trần Thị Hải |
| KM03 | Tổng Công ty Công nghệ VNPT Technology | VIP | 40.000.000 | Ông Lê Hoàng Long |
| KM04 | Tổng Công ty Giải pháp Doanh nghiệp Viettel | VIP | 45.000.000 | Ông Vũ Tuấn Anh |
| KM05 | Công ty Cổ phần VNG Corporation | VIP | 35.000.000 | Bà Đỗ Minh Châu |
| KM06 | Viện Nghiên cứu Trí tuệ Nhân tạo VinAI | VIP | 35.000.000 | Ông Hoàng Đức Nam |
| KM07 | Ngân hàng TMCP Kỹ thương Techcombank | VIP | 30.000.000 | Bà Phạm Thùy Linh |
| KM08 | Công ty Cổ phần Dịch vụ Di động MoMo | VIP | 30.000.000 | Ông Bùi Quang Huy |
| KM09 | Ngân hàng Thương mại Cổ phần Quân Đội (MB) | Tiêu chuẩn | 20.000.000 | Bà Đặng Diệu Hoa |
| KM10 | Công ty Cổ phần Giải pháp Thanh toán VNPAY | Tiêu chuẩn | 20.000.000 | Ông Nguyễn Quốc Trung |
| KM11 | Nền tảng Thương mại Điện tử Shopee Vietnam | Tiêu chuẩn | 15.000.000 | Bà Vũ Thanh Hằng |
| KM12 | Công ty Cổ phần Ti Ki (Tiki) | Tiêu chuẩn | 15.000.000 | Ông Trần Đình Trọng |
| KM13 | Công ty Cổ phần Công nghệ Base.vn | Tiêu chuẩn | 20.000.000 | Ông Phạm Hồng Quân |
| KM14 | Tập đoàn One Mount Group | Tiêu chuẩn | 15.000.000 | Bà Lê Cẩm Tú |
| KM15 | Công ty Cổ phần MISA | Tiêu chuẩn | 20.000.000 | Ông Ngô Minh Hiếu |
| KM16 | Tập đoàn Công nghệ BKAV | Tiêu chuẩn | 10.000.000 | Ông Hoàng Hải Đăng |
| KM17 | Nền tảng Tuyển dụng Công nghệ TopCV | Tiêu chuẩn | 10.000.000 | Bà Nguyễn Bảo Trâm |
| KM18 | Tổng Công ty Viễn thông CMC Telecom | Tiêu chuẩn | 15.000.000 | Ông Đỗ Khắc Cường |
| KM19 | Công ty TNHH Sun Asterisk Vietnam | Tiêu chuẩn | 10.000.000 | Bà Bùi Phương Mai |
| KM20 | Ngân hàng TMCP Ngoại thương Vietcombank | Tiêu chuẩn | 20.000.000 | Ông Lê Văn Thành |

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ CHI TIẾT (RUBRIC CHẤM ĐIỂM)

| Tiêu Chí Đánh Giá | Xuất Sắc (8.5 - 10) | Khá (7.0 - 8.4) | Cần Cải Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Bảng tính & Phân tích (25%)** | Data Validation Dropdown chuẩn; tính đúng Tổng tài trợ, SUMIF nhóm VIP, tỷ trọng; Conditional Formatting đúng; vẽ đúng biểu đồ tròn cơ cấu tài trợ trên mọi nền tảng Windows/macOS. | Tính toán đúng nhưng thiếu Dropdown hoặc biểu đồ chưa có tiêu đề/tỷ lệ phần trăm; Conditional Formatting dùng màu chói. | Dùng phép cộng thủ công; không biết dùng hàm SUM/SUMIF; không vẽ biểu đồ. |
| **Giai đoạn 2: Báo cáo Kế hoạch Docs (30%)** | Đúng cấu trúc 3 trang; Pages format; Styles phân cấp mạch lạc; Mục lục tự động chuẩn; Different First Page ẩn số trang bìa; chèn bảng VIP căn chỉnh lề và ghim hàng tiêu đề chuẩn xác. | Đủ 3 trang nhưng Mục lục chưa chuẩn vị trí; bảng dữ liệu chèn vào chưa căn phải cột số; chưa ghim hàng tiêu đề bảng. | Dưới 3 trang; không có mục lục tự động; tự gõ tay số trang lộ ở bìa; không áp dụng Styles. |
| **Giai đoạn 3: Bài trình chiếu Slides (20%)** | Đủ 5 slide súc tích; Edit theme gắn logo và màu sắc đồng bộ; chèn biểu đồ liên kết từ Sheets; sơ đồ 3 bước vẽ đẹp kèm hiệu ứng tuần tự; có Speaker Notes. | Đủ 5 slide nhưng logo dán thủ công; biểu đồ dán dạng ảnh tĩnh không liên kết; sơ đồ quy trình còn đơn điệu. | Thiếu slide; nhét văn bản quá tải; không có biểu đồ; hiệu ứng bay nhảy lộn xộn. |
| **Giai đoạn 4: Đóng gói & Phân quyền (25%)** | Thư mục Drive chứa đủ 3 file gốc + 2 file PDF xuất bản; cấu hình phân quyền đúng Commenter; tắt quyền tự chia sẻ của Editor an toàn 100%. | Đủ 3 file gốc nhưng thiếu bản PDF; link chia sẻ đặt quyền Viewer; chưa khóa quyền trong bánh răng. | Thư mục bị khóa (Restricted) không mở được; cấp sai quyền Editor; thiếu file sản phẩm. |

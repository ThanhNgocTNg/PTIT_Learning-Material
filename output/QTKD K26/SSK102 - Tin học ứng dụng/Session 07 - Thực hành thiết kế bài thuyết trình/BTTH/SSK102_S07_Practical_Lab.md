# Bài tập Thực hành Session 07: Thực hành thiết kế bài thuyết trình dựa theo nội dung có sẵn

<div style="background: linear-gradient(135deg, #fff1f2, #ffe4e6); border-left: 6px solid #e11d48; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #881337; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>🎤</span> Bối Cảnh Nghiệp Vụ: Thiết Kế Pitch Deck Từ Nội Dung Có Sẵn
  </h3>
  <p style="font-size: 1.05em; color: #881337; line-height: 1.7;">
    Bạn đang đảm nhiệm vai trò Trưởng nhóm Truyền thông &amp; Thiết kế cho dự án khởi nghiệp công nghệ giao vận <strong>"EcoShip - Nền Tảng Giao Hàng Xanh Bằng Xe Máy Điện"</strong>. Nhóm sáng lập vừa hoàn thiện bản thuyết minh dự án và chuẩn bị tham gia buổi trình diễn gọi vốn hạt giống trước các nhà đầu tư mạo hiểm.
  </p>
  <p style="font-size: 1.05em; color: #881337; line-height: 1.7; margin-bottom: 0;">
    Nhiệm vụ của bạn là tiếp nhận <strong>Bộ nội dung và số liệu nguồn có sẵn</strong> do nhóm cung cấp để chuyển hóa thành một bộ tài liệu trình chiếu (Pitch Deck rút gọn gồm 05 trang chiếu) trên nền tảng <strong>Google Slides</strong>. Bài thực hành yêu cầu vận dụng các nguyên lý thị giác trực quan, thiết lập logo và nhận diện thương hiệu tập trung qua <code>Edit theme</code>, trực quan hóa sơ đồ quy trình và vẽ biểu đồ tăng trưởng chuẩn mực.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Kỷ Luật Thiết Kế Trình Chiếu & Tương Thích Đa Nền Tảng (Windows & macOS):**
> - **Hỗ trợ đầy đủ cho cả 2 hệ điều hành**: Sinh viên sử dụng máy tính chạy **Windows** hoặc **macOS (MacBook)** đều thực hiện đầy đủ các nhiệm vụ theo bảng đối chiếu thao tác tương đương bên dưới.
> - **Cấu hình Master tập trung**: Không dán logo hoặc chỉnh phông từng trang riêng lẻ. Bắt buộc cấu hình qua công cụ `Edit theme` (Chỉnh sửa giao diện).
> - **Kiểm soát mật độ thông tin**: Mọi câu từ dài dòng, số liệu phụ trợ được đưa xuống phần **Ghi chú của người thuyết trình (Speaker Notes)**, giữ cho bề mặt slide luôn thoáng đạt và chuyên nghiệp.

---

### 🧭 Bảng Đối Chiếu Thao Tác & Phím Tắt Tương Đương: Windows vs macOS

| Nghiệp Vụ Kỹ Thuật | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Cấu hình Master Theme** | `Trang trình bày ➔ Chỉnh sửa giao diện (Edit theme)` | `Trang trình bày ➔ Chỉnh sửa giao diện (Edit theme)` |
| **Nhân bản đối tượng / thẻ sơ đồ (Duplicate)** | `Ctrl + D` | `Cmd + D` |
| **Chọn nhiều đối tượng đồng thời** | Nhấn giữ phím `Shift` và click chuột | Nhấn giữ phím `Shift` và click chuột |
| **Căn gióng các khối hình (Align)** | Menu `Sắp xếp ➔ Căn chỉnh` (Trái / Giữa / Phân phối đều) | Menu `Sắp xếp ➔ Căn chỉnh` (Trái / Giữa / Phân phối đều) |
| **Nhóm các khối sơ đồ (Group)** | `Ctrl + Alt + G` | `Cmd + Option + G` |
| **Hủy nhóm khối sơ đồ (Ungroup)** | `Ctrl + Alt + Shift + G` | `Cmd + Option + Shift + G` |
| **Sao chép / Dán định dạng màu sắc (Paint Format)** | `Ctrl + Alt + C` / `Ctrl + Alt + V` | `Cmd + Option + C` / `Cmd + Option + V` |
| **Trình chiếu kiểm tra hoạt ảnh** | `Ctrl + F5` (hoặc nút Trình chiếu) | `Cmd + Return` / `Cmd + Enter` (hoặc nút Trình chiếu) |
| **Thoát chế độ trình chiếu** | Phím `Esc` | Phím `Esc` |
| **Thao tác chuột phải trên hình khối** | Nhấp chuột phải | Chạm 2 ngón tay trên Trackpad hoặc `Control + Click` |
| **Xuất tệp PDF** | `Ctrl + P` hoặc `Tệp ➔ Tải xuống ➔ PDF` | `Cmd + P` hoặc `Tệp ➔ Tải xuống ➔ PDF` |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

*Bài thực hành yêu cầu sinh viên xây dựng bộ bài trình bày rút gọn gồm đúng 05 trang chiếu bám sát Bộ nội dung có sẵn:*

### Nhiệm Vụ 1: Quản Trị Nhận Diện Thương Hiệu Tập Trung (25% Thang điểm)
1. **Thiết lập tỷ lệ khung hình:**
   - Đảm bảo tỷ lệ trang chiếu là **16:9 (Màn hình rộng - Widescreen)** (`Tệp ➔ Thiết lập trang`).
2. **Cấu hình nhận diện thương hiệu qua Edit Theme:**
   - Không dán logo thủ công lên từng trang. Bắt buộc vào menu **Trang trình bày ➔ Chỉnh sửa giao diện (Edit theme)** trong Google Slides.
   - Chèn biểu trưng/logo dự án (hoặc tạo một logo văn bản dạng huy hiệu: `🌿 EcoShip`) cố định tại góc trên bên phải của trang Theme Master.
   - Thiết lập bảng màu chủ đạo của dự án: Màu xanh lá đậm (`#15803d`) làm màu tiêu đề chính, màu đen xám (`#1e293b`) cho nội dung văn bản.
   - Chọn phông chữ không chân hiện đại thống nhất: **Montserrat, Roboto** hoặc **Arial**.

---

### Nhiệm Vụ 2: Chuyển Hóa Nội Dung Sang Cấu Trúc 5 Trang Chiếu Rút Gọn (40% Thang điểm)
Sinh viên sử dụng toàn bộ thông tin trong phần *Bộ Nội Dung Nguồn Chuẩn Hóa* để thiết kế lần lượt 5 trang chiếu:

1. **Trang chiếu 1 - Tiêu đề (Title Slide):**
   - Tên dự án: **EcoShip**.
   - Slogan định vị: *"Giao Vận Xanh - Vì Tương Lai Đô Thị Sạch"*.
   - Thông tin nhóm sáng lập: Họ tên sinh viên, Mã sinh viên, Lớp.
2. **Trang chiếu 2 - Vấn đề thị trường (Problem Statement):**
   - Thể hiện nổi bật chỉ số định lượng trọng tâm: **72%** (định dạng số kích thước lớn `48pt - 60pt`, màu cảnh báo nổi bật).
   - Thông điệp đi kèm: *"72% lượng khí thải carbon từ hoạt động giao vận tại các đô thị lớn phát sinh từ đội xe máy xăng giao hàng chặng cuối"*.
   - Chừa khoảng trắng thị giác, không đưa các đoạn văn miêu tả dài dòng.
3. **Trang chiếu 3 - Quy trình giải pháp (Solution Process):**
   - Thiết kế sơ đồ trực quan thể hiện **quy trình vận hành 3 bước** bằng công cụ Shapes, Lines hoặc Diagram:
     - *Bước 1: Tiếp nhận & Phân loại tự động tại Kho trung tâm*.
     - *Bước 2: Tối ưu lộ trình thông minh qua ứng dụng EcoShip Rider*.
     - *Bước 3: Giao hàng tận tay khách hàng bằng 100% xe máy điện không khí thải*.
   - Bố trí 3 khối hộp cân đối nằm ngang kèm mũi tên điều hướng trực quan. Sử dụng tính năng nhân bản (`Ctrl + D` / `Cmd + D`) và nhóm đối tượng (`Ctrl + Alt + G` / `Cmd + Option + G`) để căn chỉnh đối xứng.
4. **Trang chiếu 4 - Động lực tăng trưởng (Traction & Metrics):**
   - Sử dụng **bộ dữ liệu doanh thu giả định** được cung cấp trong đề bài để xây dựng một **Biểu đồ cột (Column Chart)** thể hiện rõ xu hướng tăng trưởng doanh thu qua 4 quý gần nhất.
   - Biểu đồ phải có tiêu đề rõ ràng, hiển thị nhãn số liệu (Data labels) trên mỗi cột và chú thích đơn vị đo (Triệu VNĐ).
5. **Trang chiếu 5 - Yêu cầu gọi vốn (The Ask):**
   - Định dạng con số quy mô vốn nổi bật: **1.5 TỶ VNĐ CHO 12% CỔ PHẦN**.
   - Trình bày 3 mục đích sử dụng vốn chính bằng danh sách thoáng mắt hoặc các thẻ bo góc (50% Đội xe điện & Trạm sạc; 30% Nâng cấp thuật toán; 20% Tiếp thị đối tác).

---

### Nhiệm Vụ 3: Thiết Lập Hoạt Ảnh Điều Hướng & Ghi Chú Diễn Giả (20% Thang điểm)
1. **Hoạt ảnh chuyển trang (Transitions):**
   - Thiết lập hiệu ứng chuyển tiếp giữa các trang chiếu nhẹ nhàng: Chọn **Phai màu (Fade)** với thời lượng vừa phải (~0.5s) cho toàn bộ bài thuyết trình.
2. **Hoạt ảnh đối tượng (Object Animations):**
   - Tại Trang chiếu 3 (Quy trình 3 bước), thiết lập hiệu ứng xuất hiện tuần tự (Fade in / Appear) cho từng bước quy trình theo nhịp bấm chuột để hỗ trợ diễn giải.
3. **Ghi chú diễn giả (Speaker Notes):**
   - Tại Trang chiếu 2 (Problem) và Trang chiếu 5 (The Ask), nhập tối thiểu 2 - 3 câu kịch bản phát biểu chi tiết vào khung **Speaker Notes** bên dưới slide (đảm bảo không đưa những câu dài này lên mặt slide).

---

### Nhiệm Vụ 4: Trình Chiếu Thử Nghiệm, Đóng Gói & Nộp Bài (15% Thang điểm)
1. **Chạy thử nghiệm bài thuyết trình:**
   - Nhấn tổ hợp phím **`Ctrl + F5`** (trên Windows) hoặc **`Cmd + Return` / `Cmd + Enter`** (trên macOS) để kiểm tra hoạt ảnh chuyển trang và xuất hiện của các đối tượng đồ họa.
2. **Đường dẫn liên kết Google Slides trực tuyến:**
   - Thiết lập quyền **Người nhận xét (Commenter)** để giảng viên kiểm tra cấu trúc Theme Master, Speaker Notes và hiệu ứng hoạt ảnh.
3. **01 Bản xuất bản PDF (.pdf):**
   - Xuất tệp PDF từ Google Slides (`Tệp ➔ Tải xuống ➔ Tài liệu PDF (.pdf)` hoặc `Ctrl + P` / `Cmd + P`) để xác nhận bố cục cố định và phông chữ không bị xô lệch. Đặt tên tệp: `SSK102_S07_PitchDeck_[HọVàTên].pdf`.

---

## 📄 BỘ NỘI DUNG NGUỒN CHUẨN HÓA (STANDARDIZED CONTENT)

*Sinh viên trích xuất đúng các thông tin sau để đưa vào bài thiết kế:*

```text
DỰ ÁN KHỞI NGHIỆP: EcoShip - Nền tảng Giao hàng Xanh
Slogan: "Giao Vận Xanh - Vì Tương Lai Đô Thị Sạch"
Đơn vị phát triển: Nhóm Dự án Khởi nghiệp Sáng tạo K26 - PTIT

1. THỰC TRẠNG & NỖI ĐAU THỊ TRƯỜNG:
- Bùng nổ thương mại điện tử tạo áp lực khổng lồ lên môi trường đô thị.
- Con số trọng tâm: 72% lượng khí thải carbon của ngành logistics chặng cuối (Last-mile Delivery) tại Hà Nội và TP.HCM đến từ đội ngũ xe máy chạy xăng truyền thống.
- Chi phí nhiên liệu xăng dầu chiếm tới 35% doanh thu của tài xế, biến động thất thường.

2. MÔ HÌNH GIẢI PHÁP 3 BƯỚC:
- Bước 1 (Gom hàng): Tiếp nhận kiện hàng từ các sàn TMĐT và phân loại tự động tại Micro-Hub.
- Bước 2 (Điều phối): Hệ thống AI tính toán lộ trình tối ưu và phân bổ đơn hàng thông minh cho tài xế.
- Bước 3 (Giao vận): Đội ngũ tài xế giao hàng tận nơi bằng 100% xe máy điện thông minh, không khí thải, không tiếng ồn.

3. DỮ LIỆU TĂNG TRƯỞNG DOANH THU GIẢ ĐỊNH (TRACTION):
- Quý 1/2025: 150 Triệu VNĐ
- Quý 2/2025: 320 Triệu VNĐ
- Quý 3/2025: 580 Triệu VNĐ
- Quý 4/2025: 920 Triệu VNĐ
(Tăng trưởng doanh thu đạt trên 500% sau 1 năm thử nghiệm tại thị trường Hà Nội).

4. KẾ HOẠCH GỌI VỐN (THE ASK):
- Mục tiêu huy động: 1.500.000.000 VNĐ (1,5 Tỷ đồng) - Đổi lấy 12% Cổ phần doanh nghiệp.
- Kế hoạch phân bổ nguồn vốn:
  + 50% (750 Triệu): Đầu tư mở rộng đội xe máy điện và hệ thống tủ đổi pin nhanh.
  + 30% (450 Triệu): Tuyển dụng kỹ sư phát triển thuật toán AI điều phối đơn hàng.
  + 20% (300 Triệu): Marketing mở rộng mạng lưới khách hàng doanh nghiệp và đối tác TMĐT.
```

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ CHI TIẾT (RUBRIC CHẤM ĐIỂM)

| Tiêu Chí Đánh Giá | Xuất Sắc (8.5 - 10) | Khá (7.0 - 8.4) | Cần Cải Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Cấu hình Theme Master & Đồng bộ (25%)** | Cấu hình logo và màu sắc tập trung bằng `Edit theme` chuẩn xác; tỷ lệ 16:9; phông chữ không chân thống nhất 100% mọi slide trên mọi nền tảng Windows/macOS. | Có logo nhưng dán thủ công một vài trang; bảng màu còn thay đổi chưa đồng bộ. | Không dùng Theme Master/Edit theme; phông chữ lộn xộn, co kéo logo méo mó. |
| **Cấu trúc 5 Slide & Trực quan hóa (40%)** | Bám sát 5 slide rút gọn; chỉ số 72% nổi bật; sơ đồ 3 bước vẽ bằng shape cân đối; vẽ đúng biểu đồ cột doanh thu có nhãn dữ liệu rõ ràng. | Đủ 5 slide nhưng sơ đồ quy trình còn thô sơ; biểu đồ thiếu tiêu đề hoặc thiếu nhãn dữ liệu; chữ còn hơi dày. | Thiếu trang chiếu; tự tạo số liệu sai lệch; không có sơ đồ quy trình; không vẽ biểu đồ. |
| **Khoảng trắng & Thẩm mỹ thị giác (20%)** | Mật độ chữ vừa vặn, khoảng trắng thoáng mắt; tương phản màu sắc cao; kịch bản chi tiết nằm gọn trong Speaker Notes. | Bố cục tương đối tốt nhưng còn đưa nhiều câu dài lên slide; Speaker Notes còn sơ sài. | Slide đặc nghẹt chữ như văn bản Word; màu chữ chìm vào nền khó đọc. |
| **Hoạt ảnh & Nộp bài (15%)** | Chuyển trang Fade nhẹ nhàng; hoạt ảnh quy trình xuất hiện tuần tự theo nhấp chuột; chạy thử nghiệm mượt mà; nộp đầy đủ link Commenter + tệp PDF chuẩn. | Hiệu ứng đầy đủ nhưng còn dùng hiệu ứng quay vòng gây rối mắt; nộp thiếu 1 trong 2 định dạng yêu cầu. | Hiệu ứng lộn xộn, gây mất tập trung; không nộp được liên kết chia sẻ (bị khóa quyền). |

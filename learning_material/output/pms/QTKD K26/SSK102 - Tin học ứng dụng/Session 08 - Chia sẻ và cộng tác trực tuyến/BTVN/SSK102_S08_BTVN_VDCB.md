# Bài tập về nhà Session 08: Vận Dụng Cơ Bản (VDCB) - Khởi tạo Không gian Làm việc Nhóm và Phân quyền Cộng tác Số (Docs - Sheets - Slides)

<div style="background: linear-gradient(135deg, #fdf4ff, #fae8ff); border-left: 6px solid #c026d3; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #c026d3; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>📁</span> Tình Huống: Khởi tạo Không gian Làm việc Nhóm và Phân quyền Cộng tác Số
  </h3>
  <p style="font-size: 1.05em; color: #c026d3; line-height: 1.7; margin-bottom: 0;">
    Bạn được tín nhiệm bầu làm Trưởng nhóm thực hiện Dự án Bài tập lớn cuối kỳ môn Tin học ứng dụng (Chủ đề: <em>"Kế hoạch Chuyển đổi số Quy trình Vận hành cho Doanh nghiệp Bán lẻ Vừa và Nhỏ"</em>). Để chuẩn bị cho toàn bộ quá trình làm việc nhóm kéo dài 4 tuần, bạn chịu trách nhiệm thiết lập Không gian làm việc số (Digital Workspace) trên Google Drive cho nhóm 4 thành viên. Giảng viên yêu cầu nhóm không chỉ phân quyền thư mục đơn thuần, mà phải <strong>trực tiếp khởi tạo và định dạng hoàn chỉnh bộ 3 tài liệu làm việc cốt lõi</strong>: Một văn bản Google Docs (Kế hoạch hành động và biên bản họp), một trang tính Google Sheets (Theo dõi tiến độ có công thức tự động), và một bộ slide Google Slides (Đề cương báo cáo đề tài), đồng thời áp dụng chính sách phân quyền đa cấp độ an toàn.
  </p>
</div>

---

## 🎯 YÊU CẦU THỰC HÀNH

### Nhiệm Vụ 1: Soạn thảo Biên bản họp & Kế hoạch Dự án trên Google Docs
- **Khởi tạo:** Tạo một tài liệu Google Docs mới đặt tên là `01_KeHoach_HanhDong_Nhom01`.
- **Soạn thảo và Định dạng văn bản chuẩn mực:**
  - Tiêu đề văn bản: `KẾ HOẠCH HÀNH ĐỘNG VÀ BIÊN BẢN HỌP KHỞI ĐỘNG DỰ ÁN BTL` (Cỡ chữ 16pt, In đậm, Căn giữa).
  - Khối thông tin chung: Ghi rõ Tên đề tài, Tên nhóm, Thời gian họp, Nền tảng họp (Google Meet), và Danh sách 4 thành viên (Họ tên, MSSV, Vai trò trong nhóm).
  - Áp dụng phân cấp tiêu đề tự động: `Heading 1` cho các mục lớn (1. Mục tiêu dự án, 2. Phân công nhiệm vụ, 3. Quy ước làm việc nhóm), `Heading 2` cho các tiểu mục.
  - Quy cách định dạng: Font `Arial` hoặc `Times New Roman`, cỡ chữ 12pt, dãn dòng 1.2 lines, căn đều hai bên (Justified), khoảng cách đoạn Spacing After 6pt.
  - Kẻ Bảng ma trận phân công nhiệm vụ: Gồm 5 cột (STT, Thành viên, Nhiệm vụ chính, Sản phẩm bàn giao, Hạn chót) dựa trên Dữ liệu mẫu bên dưới.

### Nhiệm Vụ 2: Thiết lập Bảng theo dõi Tiến độ Dự án trên Google Sheets
- **Khởi tạo:** Tạo một trang tính Google Sheets mới đặt tên là `02_TheoDoi_TienDo_Nhom01`.
- **Thiết kế bảng tính theo dõi tiến độ (Vùng A3:G11):**
  - Tiêu đề bảng: `BẢNG THEO DÕI TIẾN ĐỘ THỰC HIỆN BÀI TẬP LỚN NHÓM 01` (Cỡ chữ 14pt, In đậm, Merge & Center vùng A1:G1).
  - Tiêu đề cột tại dòng 3: `STT | Hạng Mục Công Việc | Người Phụ Trách | Ngày Bắt Đầu | Hạn Hoàn Thành | Trạng Thái | Tiến Độ (%)`.
  - Nhập đầy đủ 8 đầu mục công việc từ phần Dữ liệu mẫu.
- **Cấu hình menu thả xuống và Định dạng có điều kiện:**
  - Tại cột Trạng thái (F4:F11): Sử dụng tính năng **Xác thực dữ liệu (Data Validation)** tạo Menu thả xuống (Dropdown) gồm 3 trạng thái: `Chưa thực hiện`, `Đang thực hiện`, `Đã hoàn thành`.
  - Áp dụng **Định dạng có điều kiện (Conditional Formatting)**:
    - Nếu ô là `Đã hoàn thành`: Tô nền xanh lá nhạt (`#dcfce7`), chữ xanh lá đậm (`#15803d`).
    - Nếu ô là `Đang thực hiện`: Tô nền vàng nhạt (`#fef9c3`), chữ cam đậm (`#c2410c`).
    - Nếu ô là `Chưa thực hiện`: Tô nền xám nhạt (`#f1f5f9`), chữ xám (`#64748b`).
- **Lập công thức thống kê tự động tại vùng I3:J7:**
  - Ô J3: Đếm tổng số công việc bằng hàm `=COUNTA(B4:B11)`.
  - Ô J4: Đếm số công việc đã hoàn thành bằng hàm `=COUNTIF(F4:F11, "Đã hoàn thành")`.
  - Ô J5: Đếm số công việc đang thực hiện bằng hàm `=COUNTIF(F4:F11, "Đang thực hiện")`.
  - Ô J6: Tính Tỷ lệ hoàn thành dự án bằng công thức `=J4/J3` và định dạng phần trăm (Percent).

### Nhiệm Vụ 3: Thiết kế Bộ Slide Đề cương Báo cáo trên Google Slides
- **Khởi tạo:** Tạo một bài thuyết trình Google Slides mới đặt tên là `03_Slide_DeCuong_Nhom01` (Tỷ lệ khung hình 16:9 tiêu chuẩn).
- **Thiết kế 3 trang slide chuyên nghiệp:**
  - **Slide 1 (Trang bìa):** Tên đề tài nghiên cứu nổi bật, Tên môn học `SSK102 - Tin học ứng dụng`, Tên nhóm `Nhóm 01 - Lớp D23`, Danh sách 4 thành viên nhóm, ngày tháng thực hiện. Sử dụng màu nền đồng bộ nhận diện.
  - **Slide 2 (Mục tiêu & Phương pháp):** Trình bày 3 mục tiêu cốt lõi của đề tài bằng 3 khối hộp (Shapes) bo góc có đổ bóng nhẹ, kết hợp icon hoặc đánh số thứ tự trực quan.
  - **Slide 3 (Kế hoạch hành động 4 tuần):** Lập bảng timeline 4 giai đoạn thực hiện dự án, thể hiện rõ các mốc bàn giao sản phẩm (Milestones) và kết quả kỳ vọng.

### Nhiệm Vụ 4: Quản trị Thư mục và Phân quyền Truy cập Đa cấp độ trên Google Drive
- **Cấu trúc thư mục:** Tạo thư mục chính mang tên `SSK102_BTL_Nhom01_ChuyenDoiSo` trên Google Drive. Di chuyển cả 3 file vừa tạo (`01_KeHoach_...`, `02_TheoDoi_...`, `03_Slide_...`) vào thư mục này.
- **Phân quyền nội bộ (Internal Access):**
  - Nhấp chuột phải vào thư mục > Chọn **Chia sẻ (Share)**.
  - Nhập địa chỉ email của 3 bạn cùng nhóm (dùng email học tập sinh viên hoặc email giả định).
  - Cấp quyền **Người chỉnh sửa (Editor)** để các bạn có toàn quyền cùng soạn thảo, nhập liệu bảng tính và làm slide.
- **Phân quyền nộp bài cho Giảng viên (Public / Review Access):**
  - Tại mục **Quyền truy cập chung (General access)**, chuyển từ `Bị hạn chế` (Restricted) sang `Bất kỳ ai có đường liên kết` (**Anyone with the link**).
  - Chọn vai trò **Người xem (Viewer)** hoặc **Người nhận xét (Commenter)** để giảng viên có thể click link vào thẩm định toàn bộ sản phẩm của nhóm mà không lo rủi ro bị sửa đổi công thức hay xóa nhầm file.

---

## 📄 DỮ LIỆU MẪU (RAW DATA)

### 1. Dữ liệu văn bản Kế hoạch nhóm (Google Docs):
```text
CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc

BIÊN BẢN HỌP KHỞI ĐỘNG BÀI TẬP LỚN NHÓM 01
Thời gian: 19h30, Ngày 15/10/2026 | Hình thức: Trực tuyến qua Google Meet
Đề tài: Kế hoạch Chuyển đổi số Quy trình Bán lẻ và Chăm sóc Khách hàng cho Doanh nghiệp Vừa và Nhỏ

DANH SÁCH THÀNH VIÊN VÀ PHÂN CÔNG VAI TRÒ:
1. Trần Đức Anh (MSSV: B23DCCN012) - Trưởng nhóm: Điều phối chung, quản trị Drive, kiểm soát tiến độ.
2. Nguyễn Mai Linh (MSSV: B23DCCN045) - Thành viên: Khảo sát hiện trạng, phân tích quy trình bán hàng.
3. Lê Quốc Bảo (MSSV: B23DCCN078) - Thành viên: Xây dựng giải pháp công nghệ, lập bảng tính ngân sách.
4. Phạm Quỳnh Trang (MSSV: B23DCCN099) - Thành viên: Thiết kế slide thuyết trình, tổng hợp tài liệu tham khảo.

QUY ƯỚC LÀM VIỆC NHÓM:
- Mọi tài liệu phải lưu trữ tập trung trên thư mục Google Drive của nhóm.
- Báo cáo tiến độ trên Google Sheets trước 21h00 Chủ nhật hàng tuần.
- Góp ý văn bản sử dụng chế độ Đề xuất (Suggesting) và gắn thẻ @email thành viên.
```

### 2. Dữ liệu bảng tính Tiến độ dự án (Google Sheets):
```text
STT | Hạng Mục Công Việc | Người Phụ Trách | Ngày Bắt Đầu | Hạn Hoàn Thành | Trạng Thái
1 | Họp khởi động và thống nhất đề cương chi tiết | Trần Đức Anh | 15/10/2026 | 17/10/2026 | Đã hoàn thành
2 | Thiết kế biểu mẫu khảo sát doanh nghiệp trên Google Forms | Nguyễn Mai Linh | 18/10/2026 | 21/10/2026 | Đã hoàn thành
3 | Thu thập và xử lý số liệu khảo sát trên Google Sheets | Lê Quốc Bảo | 22/10/2026 | 25/10/2026 | Đang thực hiện
4 | Soạn thảo nội dung Chương 1 và Chương 2 trên Google Docs | Nguyễn Mai Linh | 24/10/2026 | 28/10/2026 | Đang thực hiện
5 | Xây dựng mô hình bảng tính ngân sách đầu tư chuyển đổi số | Lê Quốc Bảo | 26/10/2026 | 30/10/2026 | Chưa thực hiện
6 | Thiết kế bài thuyết trình báo cáo tiến độ trên Google Slides | Phạm Quỳnh Trang | 28/10/2026 | 02/11/2026 | Chưa thực hiện
7 | Rà soát lỗi chính tả, chuẩn hóa định dạng và trích dẫn APA | Phạm Quỳnh Trang | 03/11/2026 | 05/11/2026 | Chưa thực hiện
8 | Tổng duyệt toàn bộ sản phẩm và xuất bản báo cáo hoàn chỉnh | Trần Đức Anh | 06/11/2026 | 08/11/2026 | Chưa thực hiện
```

---

## 📤 HƯỚNG DẪN NỘP BÀI
- **Hình thức nộp bài:**
  - Copy đường liên kết (Link) của thư mục chính `SSK102_BTL_Nhom01_ChuyenDoiSo` trên Google Drive.
  - Dán đường link vào ô nộp bài tại mục bài tập tương ứng trên hệ thống LMS.
- **Kiểm tra trước khi nộp:**
  - Mở trình duyệt ở chế độ Ẩn danh (Incognito Window) và dán link vào để kiểm tra xem người ngoài có mở xem được thư mục và 3 file tài liệu bên trong mà không bị yêu cầu đăng nhập tài khoản sở hữu hay không.
  - Đảm bảo trong thư mục chứa đúng 3 file: 01 file Google Docs, 01 file Google Sheets và 01 file Google Slides.

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ (RUBRIC)

Học viên được đánh giá trên thang điểm 10 theo các tiêu chí chi tiết sau:

- **1. Sản phẩm Google Docs: Soạn thảo văn bản Kế hoạch nhóm (2.5 Điểm)**
  - Khởi tạo đúng file Google Docs `01_KeHoach_HanhDong_Nhom01` trong thư mục nhóm (0.5 điểm)
  - Soạn thảo đầy đủ nội dung biên bản họp, danh sách thành viên và bảng ma trận phân công nhiệm vụ (1.0 điểm)
  - Áp dụng chuẩn xác hệ thống Heading 1, Heading 2, cỡ chữ 12pt, căn đều hai bên Justified, dãn dòng 1.2 lines (1.0 điểm)

- **2. Sản phẩm Google Sheets: Bảng theo dõi tiến độ tự động (3.0 Điểm)**
  - Khởi tạo đúng file Google Sheets `02_TheoDoi_TienDo_Nhom01`, nhập đầy đủ 8 đầu mục công việc và định dạng tiêu đề bảng Merge & Center trang trọng (0.5 điểm)
  - Cấu hình thành công Menu thả xuống (Data Validation Dropdown) cho cột Trạng thái gồm 3 giá trị chuẩn (0.5 điểm)
  - Cài đặt đúng Định dạng có điều kiện (Conditional Formatting) tự động đổi màu nền và màu chữ cho 3 trạng thái (0.5 điểm)
  - Thiết lập công thức đếm tổng số đầu việc tại ô J3: `=COUNTA(B4:B11)` ra kết quả 8 đầu việc (0.5 điểm)
  - Thiết lập công thức đếm số việc hoàn thành tại ô J4: `=COUNTIF(F4:F11, "Đã hoàn thành")` ra kết quả 2 đầu việc (0.5 điểm)
  - Thiết lập công thức tính Tỷ lệ % tiến độ tại ô J6: `=J4/J3` ra kết quả 25.0% có áp dụng định dạng hiển thị phần trăm (0.5 điểm)

- **3. Sản phẩm Google Slides: Đề cương thuyết trình dự án (2.0 Điểm)**
  - Khởi tạo đúng file Google Slides `03_Slide_DeCuong_Nhom01` theo tỷ lệ chuẩn 16:9 (0.5 điểm)
  - Thiết kế tối thiểu 3 trang slide (Slide tiêu đề, Slide mục tiêu nghiên cứu, Slide kế hoạch hành động 4 tuần) có bố cục thoáng đạt, màu sắc nhận diện đồng bộ và thẩm mỹ (1.5 điểm)

- **4. Quản trị Không gian Lưu trữ & Phân quyền Google Drive (2.5 Điểm)**
  - Tạo đúng thư mục `SSK102_BTL_Nhom01_ChuyenDoiSo` chứa trọn vẹn 3 file tài liệu Docs, Sheets, Slides (0.5 điểm)
  - Thực hiện chia sẻ nội bộ qua Email với quyền Editor (Người chỉnh sửa) cho các thành viên nhóm (1.0 điểm)
  - Cấu hình chuẩn xác quyền truy cập chung dạng "Anyone with the link can view/comment" (Bất kỳ ai có liên kết đều có thể xem/nhận xét) đảm bảo giảng viên truy cập chấm điểm thành công mà không bị rò rỉ quyền phá hoại tài liệu (1.0 điểm)

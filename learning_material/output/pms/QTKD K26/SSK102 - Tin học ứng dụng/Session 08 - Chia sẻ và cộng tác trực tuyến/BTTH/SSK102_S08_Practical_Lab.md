# Bài tập Thực hành Session 08: Thiết lập Không gian Lưu trữ Đám mây & Quy trình Họp Trực tuyến Chuẩn mực

<div style="background: linear-gradient(135deg, #f5f3ff, #ede9fe); border-left: 6px solid #7c3aed; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #4c1d95; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>☁️</span> Bối Cảnh Thực Hành Nghiệp Vụ
  </h3>
  <p style="font-size: 1.05em; color: #5b21b6; line-height: 1.7;">
    Bạn vừa được bổ nhiệm làm Trưởng nhóm điều phối dự án Hợp tác Nghiên cứu & Chuyển giao Tri thức Số giữa Học viện Công nghệ Bưu chính Viễn thông và Tập đoàn Công nghệ Rikkei. Nhóm dự án gồm 10 thành viên đa dạng: 02 Cố vấn Chuyên gia, 01 Trưởng nhóm (bạn), 05 Thành viên sinh viên nghiên cứu, và 02 Đại diện doanh nghiệp khách mời. 
  </p>
  <p style="font-size: 1.05em; color: #5b21b6; line-height: 1.7; margin-bottom: 0;">
    Nhiệm vụ của bạn trong buổi thực hành là xây dựng hoàn chỉnh <strong>Hạ tầng Cộng tác Số Trực Tuyến</strong> trên Google Workspace: Tổ chức cây thư mục Google Drive bảo mật, thiết lập ma trận phân quyền chi tiết (Viewer, Commenter, Editor), cấu hình chính sách bảo vệ tài liệu mật, thực hành quy trình cộng tác thời gian thực (Real-time Collaboration & Version History), và thiết lập lịch họp trực tuyến <strong>Google Meet</strong> chuyên nghiệp với đầy đủ Host Controls và Agenda.
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Nguyên Tắc An Ninh Thông Tin & Tương Thích Đa Nền Tảng (Windows & macOS):**
> - **Hỗ trợ đầy đủ cho cả 2 hệ điều hành**: Sinh viên sử dụng máy tính chạy **Windows** hoặc **macOS (MacBook)** đều thực hiện đầy đủ các nhiệm vụ theo hướng dẫn song song chi tiết bên dưới.
> - Tuyệt đối không để thư mục chứa tài liệu nội bộ ở chế độ công khai `Bất kỳ ai có đường liên kết đều có thể xem`.
> - Luôn áp dụng nguyên tắc đặc quyền tối thiểu (Principle of Least Privilege): Chỉ cấp quyền chỉnh sửa (Editor) khi thực sự cần thiết; đối tác và người tham khảo ngoài nhóm chỉ được cấp quyền Viewer hoặc Commenter.
> - **Lưu ý đặc thù người dùng macOS (MacBook)**: Để chia sẻ màn hình trong Google Meet, hệ điều hành macOS yêu cầu cấp quyền riêng tư hệ thống: Vào `Menu Apple  ➔ System Settings ➔ Privacy & Security ➔ Screen & System Audio Recording` ➔ Bật cho phép trình duyệt **Google Chrome** hoặc **Safari**.

---

### 🧭 Bảng Đối Chiếu Thao Tác & Phím Tắt Tương Đương: Windows vs macOS

| Nghiệp Vụ Kỹ Thuật | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Mở Lịch sử phiên bản (Version History)** | `Ctrl + Alt + Shift + H` | `Cmd + Option + Shift + H` |
| **Thêm nhận xét / Bình luận mới** | `Ctrl + Alt + M` | `Cmd + Option + M` |
| **Bật / Tắt Microphone (Google Meet)** | `Ctrl + D` | `Cmd + D` |
| **Bật / Tắt Camera (Google Meet)** | `Ctrl + E` | `Cmd + E` |
| **Giơ tay phát biểu (Google Meet)** | `Ctrl + Alt + H` | `Cmd + Option + H` |
| **Thao tác chuột phải trên Drive / Docs** | Nhấp chuột phải | Chạm 2 ngón tay trên Trackpad hoặc `Control + Click` |
| **Chụp ảnh màn hình làm báo cáo minh chứng** | Nhấn phím `PrtScn` hoặc `Win + Shift + S` | Nhấn tổ hợp phím `Cmd + Shift + 4` (vùng) hoặc `Cmd + Shift + 3` (toàn màn hình) |
| **Cấp quyền chia sẻ màn hình (Google Meet)** | Tự động hỗ trợ trên trình duyệt | Cần bật quyền trong `System Settings ➔ Privacy & Security ➔ Screen Recording` |

---

## 🎯 CÁC YÊU CẦU THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Thiết Lập Cây Thư Mục Đám Mây & Ma Trận Phân Quyền Trên Google Drive (30% Thang điểm)
1. **Khởi tạo cấu trúc thư mục Google Drive dự án:**
   - Tạo thư mục gốc: `[MãLớp]_[TênNhóm]_DuAnChuyenGiaoSo`.
   - Tạo 3 thư mục con phân cấp chuyên biệt:
     - `01_Tai_lieu_Chung_va_Quy_dinh` (Chứa tài liệu giới thiệu, cẩm nang quy chế).
     - `02_Ke_hoach_va_San_pham_Nghien_cuu` (Chứa bản thảo Docs, Sheets, Slides đang cùng làm việc).
     - `03_Tai_chinh_Hop_dong_Bao_mat` (Chứa dự toán kinh phí và thỏa thuận hợp tác bảo mật).
2. **Thiết lập Ma trận Phân quyền Truy cập (Access Permissions Matrix):**
   - Thư mục `01`: Phân quyền cho toàn nhóm ở quyền **Người xem (Viewer)**.
   - Thư mục `02`: Phân quyền cho 5 thành viên sinh viên ở quyền **Người chỉnh sửa (Editor)**; Cố vấn chuyên gia ở quyền **Người nhận xét (Commenter)**.
   - Thư mục `03`: Chỉ cấp quyền truy cập riêng cho Trưởng nhóm và Cố vấn Chuyên gia; ẩn hoàn toàn đối với các tài khoản khác.
3. **Kích hoạt bảo mật chống sao chép tài liệu mật:**
   - Tại thư mục `03`, nhấp chuột phải (hoặc chạm 2 ngón Trackpad trên macOS) ➔ Chọn **Chia sẻ (Share)** ➔ Bấm biểu tượng bánh răng Cài đặt ở góc trên hộp thoại ➔ Bỏ tích chọn tùy chọn cho phép người xem và người nhận xét tải xuống, in ấn và sao chép.

---

### Nhiệm Vụ 2: Thực Hành Cộng Tác Thời Gian Thực & Quản Trị Phiên Bản (35% Thang điểm)
1. **Tạo tài liệu cộng tác trực tuyến:**
   - Trong thư mục `02`, tạo một tệp Google Docs mới: `Ke_Hoach_Hanh_Dong_Tuan_1_[TênNhóm]`.
2. **Kỹ thuật phản hồi và giao việc thông minh (Mentions & Action Items):**
   - Chèn ít nhất 2 nhận xét (Comments bằng phím tắt `Ctrl + Alt + M` trên Windows / `Cmd + Option + M` trên macOS) có gắn thẻ thành viên cụ thể bằng cú pháp `@dia_chi_email` kèm nội dung giao việc rõ ràng (Ví dụ: *@sv1@ptit.edu.vn Em vui lòng cập nhật bảng số liệu khảo sát trước 17h thứ Sáu*).
   - Đánh dấu tích chọn ô `Assign to...` để chuyển nhận xét thành Tác vụ hành động.
3. **Quản trị lịch sử phiên bản (Version History):**
   - Thực hiện chỉnh sửa thêm nội dung tại 2 thời điểm khác nhau.
   - Mở **Lịch sử phiên bản** (`Tệp ➔ Lịch sử phiên bản ➔ Xem lịch sử phiên bản` hoặc `Ctrl + Alt + Shift + H` trên Windows / `Cmd + Option + Shift + H` trên macOS).
   - Đặt tên cho một mốc phiên bản quan trọng: `Mốc 1 - Bản thảo phê duyệt lần đầu`.

---

### Nhiệm Vụ 3: Lên Lịch & Cấu Hình Phòng Họp Google Meet Chuẩn Mực (25% Thang điểm)
1. **Khởi tạo sự kiện trên Google Calendar:**
   - Đặt tên cuộc họp chuyên nghiệp: `Họp Khởi Động Dự Án Chuyển Giao Tri Thức Số - Tuần 1`.
   - Thiết lập thời gian họp cụ thể (ví dụ: Thứ Hai tuần tới, 09:00 - 10:30).
   - Thêm đường liên kết phòng họp tự động **Google Meet**.
2. **Đính kèm tài nguyên & Xây dựng Chương trình nghị sự (Meeting Agenda):**
   - Trong phần mô tả cuộc họp trên Lịch, soạn thảo khung chương trình rõ ràng gồm 3 phần:
     - *09:00 - 09:15: Tuyên bố lý do và giới thiệu thành viên tham dự*.
     - *09:15 - 10:00: Trình bày đề án kế hoạch hành động và phân công nhiệm vụ*.
     - *10:00 - 10:30: Thảo luận mở, giải đáp thắc mắc và kết luận của Chủ tọa*.
   - Đính kèm tệp Google Docs kế hoạch tuần 1 trực tiếp vào sự kiện Google Calendar.
3. **Cấu hình Quản trị viên phòng họp (Host Controls):**
   - Thiết lập các tùy chọn an ninh cuộc họp: Kiểm soát quyền chia sẻ màn hình, quyền gửi tin nhắn trò chuyện, và bật tính năng yêu cầu duyệt thành viên ngoài tổ chức trước khi tham gia.
   - Thực hành phím tắt điều khiển cuộc họp: Bật/tắt mic (`Ctrl + D` / `Cmd + D`), Bật/tắt cam (`Ctrl + E` / `Cmd + E`), Giơ tay (`Ctrl + Alt + H` / `Cmd + Option + H`).
   - Đối với sinh viên dùng macOS: Kiểm tra xác nhận đã cấp quyền chia sẻ màn hình trong System Settings để có thể trình bày tài liệu trong buổi họp.

---

### Nhiệm Vụ 4: Đóng Gói Báo Cáo Minh Chứng & Nộp Bài (10% Thang điểm)
- Soạn thảo báo cáo minh chứng trên Docs, chèn ảnh chụp màn hình (dùng `Win + Shift + S` trên Windows hoặc `Cmd + Shift + 4` trên macOS):
  - Cây thư mục Google Drive kèm danh sách email đã phân quyền.
  - Lịch sử phiên bản (Version History) có đặt tên mốc.
  - Lời mời họp trên Google Calendar có đính kèm tệp và đường dẫn Google Meet.
- Xuất tệp PDF báo cáo nộp lên hệ thống.

---

## 📄 MA TRẬN PHÂN QUYỀN VÀ THÔNG TIN MẪU

| Nhóm Đối Tượng | Địa Chỉ Email Giả Lập | Thư Mục Được Truy Cập | Cấp Độ Quyền Hạn | Lý Do Nghiệp Vụ |
| :--- | :--- | :--- | :--- | :--- |
| **Trưởng nhóm (Chủ sở hữu)** | `truongnhom@ptit.edu.vn` | Toàn bộ các thư mục | Chủ sở hữu (Owner) | Điều phối toàn diện dự án |
| **Cố vấn Chuyên gia** | `covan.chuyengia@rikkei.edu.vn` | Thư mục 01, 02, 03 | Commenter (Mục 02) / Viewer (Mục 03) | Đóng góp ý kiến chuyên môn |
| **Thành viên Sinh viên** | `sinhvien01@ptit.edu.vn` | Thư mục 01, 02 | Viewer (Mục 01) / Editor (Mục 02) | Trực tiếp sản xuất nội dung |
| **Khách mời Doanh nghiệp** | `khachmoi.partner@corp.vn` | Thư mục 01 | Người xem (Viewer) | Chỉ theo dõi tiến độ chung |

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ CHI TIẾT (RUBRIC CHẤM ĐIỂM)

| Tiêu Chí Đánh Giá | Xuất Sắc (8.5 - 10) | Khá (7.0 - 8.4) | Cần Cải Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Cấu trúc Drive & Phân quyền (30%)** | Cây thư mục 3 tầng phân định rành mạch; phân quyền đúng 100% theo ma trận; bật chống tải tệp mật chuẩn xác trên cả Windows và macOS. | Cây thư mục đầy đủ nhưng phân quyền nhầm 1 đối tượng; chưa bật tùy chọn chống sao chép tài liệu mật. | Cây thư mục lộn xộn; mở quyền public lung tung làm rò rỉ dữ liệu mật. |
| **Cộng tác Docs & Version History (35%)** | Sử dụng `@mention` kèm tác vụ giao việc thông minh; đặt tên mốc lịch sử phiên bản có ý nghĩa nghiệp vụ rõ ràng (bằng phím tắt `Ctrl + Alt + Shift + H` / `Cmd + Option + Shift + H`). | Có comment và tag thành viên nhưng chưa gán tác vụ (Assign); lịch sử phiên bản chưa đặt tên mốc. | Không biết dùng tính năng bình luận; không biết cách mở và đặt tên Version History. |
| **Lên lịch Google Meet & Agenda (25%)** | Sự kiện Calendar đầy đủ thông tin; Agenda 3 phần chuyên nghiệp; đính kèm tài liệu Drive chuẩn; cấu hình Host Controls an toàn; làm chủ phím tắt điều khiển Meet. | Có tạo cuộc họp Meet trên Lịch nhưng phần Agenda sơ sài hoặc quên đính kèm tệp tài liệu. | Tạo cuộc họp Meet trực tiếp không qua Lịch; thiếu Agenda và không kiểm soát quyền Host. |
| **Báo cáo minh chứng & Đóng gói (10%)** | Báo cáo minh chứng đầy đủ ảnh chụp rõ nét từng bước; trình bày mạch lạc, xuất tệp PDF đúng tên quy định. | Báo cáo đầy đủ nhưng ảnh chụp còn mờ hoặc thiếu 1 ảnh minh chứng. | Báo cáo sơ sài, thiếu minh chứng thực hành thực tế hoặc nộp trễ hạn. |

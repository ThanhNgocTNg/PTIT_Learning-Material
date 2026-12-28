# Bài tập về nhà Session 08: Chia sẻ và cộng tác trực tuyến

<div style="background: linear-gradient(135deg, #ecfdf5, #d1fae5); border-left: 6px solid #059669; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #064e3b; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>🛡️</span> Bối Cảnh Nghiệp Vụ: Điều Phối Môi Trường Làm Việc Số Cho Dự Án (Windows & macOS)
  </h3>
  <p style="font-size: 1.05em; color: #064e3b; line-height: 1.7;">
    Bạn đang đảm nhiệm vai trò Trưởng nhóm Điều phối trong dự án số hóa của lớp. Nhóm chuẩn bị bước vào giai đoạn tăng tốc với sự tham gia của 5 thành viên sinh viên và 1 Giảng viên cố vấn. Để đảm bảo dữ liệu dự án không bị thất lạc, tránh rủi ro xóa nhầm và điều hành các phiên thảo luận nhóm hiệu quả, bạn được giao nhiệm vụ chuẩn bị môi trường cộng tác số:
  </p>
  <p style="font-size: 1.05em; color: #064e3b; line-height: 1.7; margin-bottom: 0;">
    1. <strong>Nhiệm vụ 1:</strong> Thiết lập cây thư mục dự án trên <strong>Google Drive</strong> theo mô hình 3 tầng khuyến nghị, cấu hình phân quyền theo nguyên tắc đặc quyền tối thiểu (Least Privilege) và kích hoạt các biện pháp hạn chế sao chép nội bộ.
    <br>2. <strong>Nhiệm vụ 2:</strong> Lên lịch phiên họp nhóm trực tuyến trên <strong>Google Meet</strong> qua Calendar, xây dựng Chương trình nghị sự (Agenda) có mục tiêu cụ thể và thiết kế mẫu Biên bản hành động (Decision - Action Item - Owner - Deadline).
  </p>
</div>

---

## 📌 QUY ĐỊNH BẮT BUỘC TRƯỚC KHI BẮT ĐẦU

> [!IMPORTANT]
> **Hỗ Trợ Đa Nền Tảng (Windows & macOS):**
> - Sinh viên thực hiện bài làm trên máy tính chạy **Windows** hoặc **macOS (MacBook)** thông qua trình duyệt web trên **Google Drive, Calendar và Meet**.
> - Nắm vững bảng đối chiếu thao tác tương đương và lưu ý quyền riêng tư khi chia sẻ màn hình trên macOS bên dưới.

---

### 🧭 Bảng Đối Chiếu Thao Tác Tương Đương: Windows vs macOS

| Nghiệp Vụ Cộng Tác Trực Tuyến | Thao Tác Trên Windows | Thao Tác Trên macOS (MacBook) |
| :--- | :--- | :--- |
| **Mở menu chuột phải trên Google Drive** | Nhấp chuột phải (Right-click) | Chạm 2 ngón tay đồng thời trên Trackpad (Two-finger tap) |
| **Chụp ảnh minh chứng dán vào Docs** | Nhấn **`Win + Shift + S`** ➔ `Ctrl + V` | Nhấn **`Cmd + Control + Shift + 4`** ➔ `Cmd + V` |
| **Tạo thư mục mới nhanh trên Drive** | Phím tắt: Bấm phím **`C`** ➔ chọn Thư mục | Phím tắt: Bấm phím **`C`** ➔ chọn Thư mục |
| **Cài đặt bảo vệ chia sẻ nâng cao** | Nhấp biểu tượng Bánh răng ⚙️ trong hộp thoại Chia sẻ | Nhấp biểu tượng Bánh răng ⚙️ trong hộp thoại Chia sẻ |
| **Cấp quyền chia sẻ màn hình Google Meet** | Hoạt động ngay trên trình duyệt | Cần cấp phép trong: `System Settings ➔ Privacy & Security ➔ Screen Recording` |
| **Bật/Tắt Microphone trong Google Meet** | `Ctrl + D` | `Cmd + D` |
| **Bật/Tắt Camera trong Google Meet** | `Ctrl + E` | `Cmd + E` |

---

## 🎯 CÁC NHIỆM VỤ THỰC HÀNH CỤ THỂ

### Nhiệm Vụ 1: Quản Trị Cây Thư Mục & Phân Quyền Truy Cập (50% Thang điểm)
1. **Thiết lập cây thư mục 3 tầng khuyến nghị trên Google Drive:**
   - Khởi tạo thư mục gốc mang tên: `SSK102_DuAn_[MãSV]_[HọVaTên]`.
   - Bên trong thư mục gốc, tạo 3 thư mục con phân cấp logic:
     - `01_Tai_Lieu_Dau_Vao`: Chứa đề cương, tài liệu tham khảo và dữ liệu thô.
     - `02_San_Pham_Dang_Xu_Ly`: Chứa các bản thảo Google Docs, Sheets, Slides đang làm việc của nhóm.
     - `03_Ho_So_Xuat_Ban`: Chứa các bản PDF chính thức đã khóa định dạng để nộp Giảng viên.
2. **Cấu hình phân quyền theo nguyên tắc đặc quyền tối thiểu (Least Privilege):**
   - Tại thư mục `02_San_Pham_Dang_Xu_Ly`: Cấp quyền **Người chỉnh sửa (Editor)** cho 01 địa chỉ email thành viên nhóm cùng làm bài.
   - Tại thư mục gốc hoặc thư mục `03_Ho_So_Xuat_Ban`: Cấp quyền **Người nhận xét (Commenter)** cho email của Giảng viên để nhận phản hồi đánh giá.
   - **Kích hoạt biện pháp kiểm soát chia sẻ nâng cao:** Truy cập biểu tượng Bánh răng ⚙️ trong hộp thoại chia sẻ:
     - Bỏ chọn: *"Người chỉnh sửa có thể thay đổi quyền và chia sẻ"*.
     - Bỏ chọn: *"Người xem và người nhận xét có thể nhìn thấy tùy chọn tải xuống, in và sao chép"*.
3. **Minh chứng kỹ thuật:**
   - Chụp ảnh màn hình cấu trúc cây thư mục 3 tầng trên Google Drive.
   - Chụp ảnh màn hình hộp thoại Chia sẻ và cửa sổ Cài đặt bánh răng thể hiện rõ danh sách tài khoản được phân quyền và các tùy chọn kiểm soát đã tắt.

---

### Nhiệm Vụ 2: Thiết Lập Họp Số & Biên Bản Hành Động Chuẩn Mực (50% Thang điểm)
1. **Lên lịch cuộc họp qua Google Calendar:**
   - Tạo một sự kiện mang tên: `Họp Khởi Động Dự Án K26 - Nhóm [Họ Tên]`.
   - Bấm thêm hội nghị truyền hình Google Meet, chọn khung giờ họp cụ thể.
   - Thêm địa chỉ email của tối thiểu 01 thành viên nhóm vào danh sách khách mời.
2. **Xây dựng Chương trình nghị sự (Agenda) có mục tiêu rõ ràng:**
   - Nhập nội dung sau vào phần mô tả (Description) của sự kiện trên Calendar:
     - **Mục tiêu cuộc họp (Objective):** Thống nhất kế hoạch phân công nhiệm vụ và rà soát dữ liệu đầu vào.
     - **Kết quả mong đợi (Desired Outcomes):** Chốt danh sách phân công nhiệm vụ cho từng thành viên và lịch nộp bài.
     - **Thời lượng chi tiết:** 05 phút điểm danh & mục tiêu ➔ 15 phút thảo luận ➔ 10 phút chốt phân công.
3. **Chuẩn bị Mẫu Biên Bản Hành Động (Action Minutes):**
   - Soạn thảo sẵn một biểu mẫu ghi chép trên Google Docs theo cấu trúc chuẩn 4 thành tố:
     $$\mathbf{Decision\ (Quyết\ định)\ \longrightarrow\ Action\ Item\ (Đầu\ việc)\ \longrightarrow\ Owner\ (Phụ\ trách)\ \longrightarrow\ Deadline\ (Hạn\ chót)}$$
   - Ghi thử nghiệm 02 dòng hành động mẫu cho dự án của bạn.
4. **Minh chứng kỹ thuật:**
   - Chụp ảnh màn hình sự kiện cuộc họp trên Google Calendar (hiển thị rõ thời gian, link Google Meet, khách mời và phần Agenda chi tiết).
   - Đính kèm mẫu Biên bản hành động vào báo cáo.

---

## 📝 PHƯƠNG THỨC NỘP BÀI & TIÊU CHÍ ĐÁNH GIÁ

### 1. Hình Thức Nộp Bài:
- Tổng hợp toàn bộ hình ảnh minh chứng và nội dung Biên bản họp vào 01 tệp báo cáo Google Docs (chia sẻ quyền Commenter hoặc xuất tệp PDF).
- Đính kèm đường dẫn liên kết thư mục Google Drive (với quyền Commenter) ở đầu trang báo cáo để Giảng viên kiểm tra trực tiếp.

### 2. Tiêu Chí Đánh Giá Chi Tiết (Rubric Chấm Điểm):

| Tiêu Chí Đánh Giá | Xuất Sắc (8.5 - 10) | Khá (7.0 - 8.4) | Cần Cải Thiện (< 7.0) |
| :--- | :--- | :--- | :--- |
| **Cấu trúc Cây Thư Mục & Quản trị (25%)** | Cây thư mục 3 tầng phân cấp chuẩn mực; tên thư mục và tệp không dấu khoa học, đúng quy cách. | Có chia thư mục nhưng chưa đủ 3 tầng hoặc còn để tệp rải rác ngoài thư mục gốc. | Không chia thư mục; để dữ liệu lộn xộn, đặt tên tùy tiện. |
| **Phân quyền & Kiểm soát An toàn (25%)** | Áp dụng đúng nguyên tắc Least Privilege (Editor cho bạn làm chung, Commenter cho GV); tắt quyền chia sẻ tiếp và chặn tải xuống chuẩn. | Phân quyền đúng nhưng chưa kích hoạt cài đặt bánh răng bảo vệ nâng cao. | Cấp quyền Editor công khai cho bất kỳ ai có link; chia sẻ sai địa chỉ email. |
| **Lịch họp Calendar & Agenda (25%)** | Tạo sự kiện Calendar chuẩn; Agenda có đầy đủ Mục tiêu (Objective), Kết quả cần đạt (Outcomes) và phân bổ thời lượng rõ ràng. | Có tạo lịch họp nhưng phần Agenda còn sơ sài, thiếu mục tiêu hoặc thiếu thời lượng. | Không tạo được lịch họp qua Calendar; thiếu link phòng họp Meet. |
| **Mẫu Biên bản Hành động (25%)** | Biên bản thiết kế chuẩn cấu trúc: Decision - Action Item - Owner - Deadline; phân công rõ người rõ việc. | Biên bản ghi chép chung chung dạng văn xuôi, chưa tách rõ Action item và Deadline. | Thiếu mẫu biên bản họp; không phân công trách nhiệm. |

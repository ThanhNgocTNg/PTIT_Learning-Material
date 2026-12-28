# Bài tập về nhà Session 08: Thiết Kế (TK) - Thiết kế Kiến trúc Không gian Lưu trữ Đám mây và Ma trận Phân quyền Dự án

<div style="background: linear-gradient(135deg, #fffbeb, #fef3c7); border-left: 6px solid #d97706; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #d97706; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>📁</span> Tình Huống: Thiết kế Kiến trúc Không gian Lưu trữ Đám mây và Ma trận Phân quyền Dự án
  </h3>
  <p style="font-size: 1.05em; color: #d97706; line-height: 1.7; margin-bottom: 0;">
    Bạn đảm nhận vai trò Trưởng ban Công nghệ & Quản trị Thông tin của Dự án Sinh viên Nghiên cứu Khoa học cấp Học viện với sự tham gia của 12 thành viên thuộc 3 phân ban chuyên môn (Nội dung, Kỹ thuật, Truyền thông) và 02 Giảng viên hướng dẫn. Do dự án có nhiều tài liệu mật (Đề cương nghiên cứu, dữ liệu khảo sát gốc, báo cáo tài chính tài trợ), bạn cần <strong>thiết kế một Kiến trúc Không gian Lưu trữ Đám mây 3 tầng chuẩn mực trên Google Drive</strong> kết hợp <strong>Ma trận Phân quyền Truy cập (Access Control Matrix)</strong> chặt chẽ theo nguyên tắc đặc quyền tối thiểu (Least Privilege), đồng thời lập kế hoạch điều phối họp trực tuyến an toàn trên Google Calendar & Google Meet.
  </p>
</div>

---

## 🎯 YÊU CẦU THỰC HÀNH

### Nhiệm Vụ 1: Thiết kế Sơ đồ Cây Thư mục Dự án 3 Tầng trên Google Drive
- **Khởi tạo thư mục gốc:** `NCKH_2026_DuAn_ChuyenDoiSo_Nhom01`.
- **Cấu trúc phân tầng chuẩn hóa 3 tầng:**
  - **Tầng 1 (Root):** Thư mục dự án chính.
  - **Tầng 2 (Phân vùng nghiệp vụ - 4 thư mục chính):**
    - `01_QUAN_LY_DIEU_HANH` (Lưu kế hoạch tổng thể, biên bản họp, tài chính).
    - `02_NOI_DUNG_NGHIEN_CUU` (Lưu đề cương, bản thảo tiểu luận, tài liệu tham khảo).
    - `03_DU_LIEU_KHAO_SAT` (Lưu bảng tính số liệu gốc, file xử lý phân tích).
    - `04_BAO_CAO_TRUYEN_THONG` (Lưu slide thuyết trình, hình ảnh minh họa, poster).
  - **Tầng 3 (Phân loại trạng thái làm việc trong mỗi thư mục Tầng 2):**
    - `WIP_Dang_Xu_Ly` (Tài liệu đang soạn thảo, mở quyền chỉnh sửa nội bộ).
    - `ARCHIVE_Luu_Tru` (Tài liệu phiên bản cũ đã hoàn thành mốc).
    - `FINAL_Xuat_Ban` (Sản phẩm hoàn chỉnh cuối cùng ở định dạng PDF/View-only).
- **Quy tắc đặt tên file (Naming Convention):** Thiết lập quy ước chuẩn: `[MãDựÁn]_[TênTàiLiệu]_[PhiênBản]_[NgàyYYYYMMDD]`.

### Nhiệm Vụ 2: Xây dựng Ma trận Phân quyền Truy cập (Access Control Matrix)
- Thiết lập bảng ma trận phân quyền chi tiết cho 4 nhóm đối tượng:
  - **Nhóm 1 - Giảng viên hướng dẫn:** Toàn quyền xem và nhận xét phản biện trên toàn bộ thư mục dự án; không cho phép chỉnh sửa trực tiếp nội dung để giữ tính khách quan.
  - **Nhóm 2 - Trưởng nhóm & Phó nhóm:** Quyền Quản trị viên (Editor/Manager), toàn quyền điều phối, tạo thư mục và phân quyền thành viên.
  - **Nhóm 3 - Thành viên phân ban:** Quyền Editor trong thư mục phân ban phụ trách; quyền Viewer trong các thư mục của phân ban khác.
  - **Nhóm 4 - Khách vãng lai / Hội đồng chấm điểm:** Quyền Viewer đối với thư mục `FINAL_Xuat_Ban` thông qua đường liên kết chung (Anyone with the link).
- **Cấu hình bảo mật nâng cao:** Kích hoạt tính năng chặn tải xuống, in ấn và sao chép (*Disable download, print, and copy for commenters and viewers*) trên các tài liệu nhạy cảm.

### Nhiệm Vụ 3: Thiết kế Bản Đặc tả Lịch trình & Hội họp Trực tuyến An toàn (Calendar & Meet Blueprint)
- **Lập kế hoạch sự kiện trên Google Calendar:**
  - Tên sự kiện: `[NCKH 2026] Họp Báo Cáo Tiến Độ Dự Án Định Kỳ Tuần 4`.
  - Thiết lập lịch lặp lại: 20h00 - 21h30 Thứ Bảy hàng tuần.
  - Tích hợp phòng họp Google Meet tự động với mã cuộc họp an toàn.
  - Đính kèm đường dẫn thư mục Google Drive của buổi họp vào phần mô tả sự kiện (Agenda 3 phần rõ ràng).
- **Thiết lập cơ chế kiểm soát phòng họp (Host Controls):**
  - Bật tính năng **Quản lý của người tổ chức (Host Management)**: Bắt buộc người tham gia ngoài tổ chức phải yêu cầu xin vào (Phòng chờ Admit/Deny).
  - Tắt quyền tự do chia sẻ màn hình đối với khách tham gia (chỉ Host và người được chỉ định mới được trình chiếu).
  - Quy định quy trình ghi biên bản họp (Live Meeting Notes) trên tệp Google Docs liên kết.

---

## 📄 DỮ LIỆU MẪU (RAW DATA)

### 1. Danh sách nhân sự và phân ban dự án:
```text
1. TS. Nguyễn Văn Khoa (Khoa CNTT) - Giảng viên hướng dẫn: nguyenk@ptit.edu.vn
2. Trần Đức Anh (B23DCCN012) - Trưởng dự án: anh.td@ptit.edu.vn
3. Lê Quốc Bảo (B23DCCN078) - Trưởng ban Kỹ thuật & Dữ liệu: bao.lq@ptit.edu.vn
4. Nguyễn Mai Linh (B23DCCN045) - Trưởng ban Nội dung nghiên cứu: linh.nm@ptit.edu.vn
5. Phạm Quỳnh Trang (B23DCCN099) - Trưởng ban Truyền thông & Báo cáo: trang.pq@ptit.edu.vn
```

### 2. Đặc tả ma trận phân quyền phân ban (Access Matrix):
```text
Thư Mục Dự Án | Giảng Viên | Trưởng Dự Án | Ban Nội Dung | Ban Kỹ Thuật | Ban Truyền Thông | Bên Ngoài / Hội Đồng
01_QUAN_LY_DIEU_HANH | Commenter | Editor (Owner) | Viewer | Viewer | Viewer | Không truy cập
02_NOI_DUNG_NGHIEN_CUU | Commenter | Editor | Editor | Viewer | Viewer | Không truy cập
03_DU_LIEU_KHAO_SAT | Commenter | Editor | Viewer | Editor | Viewer | Không truy cập
04_BAO_CAO_TRUYEN_THONG | Commenter | Editor | Viewer | Viewer | Editor | Không truy cập
FINAL_Xuat_Ban (Toàn bộ) | Commenter | Editor | Viewer | Viewer | Viewer | Viewer (Qua Link)
```

### 3. Kịch bản Agenda họp tuần trên Google Calendar & Meet:
```text
Tiêu đề: [NCKH 2026] Họp Đánh Giá Tiến Độ Tuần 4 & Phê Duyệt Đề Cương
Thời gian: 20:00 - 21:30 | Nền tảng: Google Meet
Chủ trì: Trần Đức Anh | Thư ký ghi chép: Nguyễn Mai Linh

NỘI DUNG CUỘC HỌP (AGENDA):
- Phần 1 (20:00 - 20:15): Báo cáo tiến độ tổng thể các đầu việc tuần 3 (Trình chiếu bảng Sheets theo dõi).
- Phần 2 (20:15 - 20:50): Thảo luận chi tiết nội dung Chương 2 và phương pháp thu thập dữ liệu (Trình bày slide).
- Phần 3 (20:50 - 21:20): Lắng nghe ý kiến nhận xét và định hướng học thuật từ Giảng viên hướng dẫn.
- Phần 4 (21:20 - 21:30): Thống nhất việc cần làm (Action Items) tuần 4 và phân công người phụ trách trên Docs.
Tài liệu đính kèm: Link Thư mục Drive dự án NCKH_2026_DuAn_ChuyenDoiSo_Nhom01.
```

---

## 📤 HƯỚNG DẪN NỘP BÀI
- **Hình thức nộp bài:**
  - Hoàn thành báo cáo thiết kế trên tệp Google Docs (trình bày sơ đồ cây thư mục, bảng ma trận phân quyền và ảnh chụp màn hình thiết lập sự kiện Calendar & Meet).
  - Cung cấp đường link thư mục Google Drive đã thiết lập cấu trúc thực tế kèm ảnh minh chứng phân quyền.
  - Dán đường link Google Docs bài làm vào ô nộp bài trên LMS với chế độ chia sẻ: **"Bất kỳ ai có liên kết đều có thể xem" (Anyone with the link can view)**.

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ (RUBRIC)

Học viên được đánh giá trên thang điểm 10 theo các tiêu chí chi tiết sau:

- **1. Thiết kế Sơ đồ Cây Thư mục Dự án 3 tầng (3.0 Điểm)**
  - Thiết kế đúng cấu trúc 3 tầng chuẩn hóa: Thư mục gốc -> 4 Phân vùng nghiệp vụ -> 3 Phân loại trạng thái (WIP, Archive, Final) (1.5 điểm)
  - Áp dụng chuẩn xác quy tắc đặt tên file Naming Convention có tiền tố, phiên bản và ngày tháng (1.5 điểm)

- **2. Xây dựng Ma trận Phân quyền Bảo mật (3.5 Điểm)**
  - Thiết lập đầy đủ bảng ma trận phân quyền theo ma trận vai trò cho cả 4 nhóm đối tượng, tuân thủ nguyên tắc đặc quyền tối thiểu (Least Privilege) (2.0 điểm)
  - Cấu hình chuẩn xác tính năng bảo mật nâng cao: Chặn tải xuống, in ấn và sao chép đối với nhóm chỉ xem (Viewer/Commenter) (1.5 điểm)

- **3. Đặc tả Lịch trình & Kiểm soát Cuộc họp Google Meet (3.5 Điểm)**
  - Thiết lập sự kiện lịch lặp lại trên Google Calendar, có đính kèm đường dẫn Google Meet và Agenda họp 4 phần chuyên nghiệp (1.5 điểm)
  - Cấu hình các tính năng Host Controls quản trị phòng họp an toàn (bật Host Management duyệt người vào phòng, khóa chia sẻ màn hình tự do) (1.0 điểm)
  - Thiết lập quy trình ghi chép biên bản cuộc họp trực tiếp trên Google Docs đồng tác giả (1.0 điểm)

# Bài tập về nhà Session 08: Sáng Tạo (ST) - Xây dựng Quy trình Làm việc Số và Hội họp Trực tuyến Chuẩn mực (Drive - Docs - Sheets - Slides - Meet)

<div style="background: linear-gradient(135deg, #fef2f2, #fee2e2); border-left: 6px solid #991b1b; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #991b1b; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>🔄</span> Tình Huống: Xây dựng Quy trình Làm việc Số và Hội họp Trực tuyến Chuẩn mực
  </h3>
  <p style="font-size: 1.05em; color: #991b1b; line-height: 1.7; margin-bottom: 0;">
    Một doanh nghiệp khởi nghiệp công nghệ quy mô 30 nhân sự đang chuyển đổi mạnh mẽ sang mô hình làm việc kết hợp linh hoạt (Hybrid Working). Tuy nhiên, công ty đang gặp phải tình trạng "bội thực cuộc họp" (Meeting Fatigue): Các buổi họp trực tuyến thường kéo dài lê thê không có mục tiêu rõ ràng, người tham gia không nắm được tài liệu trước, tài liệu thảo luận bị phân tán rải rác và sau cuộc họp không ai theo dõi việc cần làm. Bạn hãy đóng vai trò Chuyên viên Quản trị Văn phòng Số (Digital Workplace Specialist), xây dựng <strong>Bộ Quy chuẩn Vận hành Không Giấy tờ và Điều phối Cuộc họp Trực tuyến Hiệu quả 3 Pha</strong> tích hợp toàn diện hệ sinh thái <em>Google Drive, Docs, Sheets, Slides, Calendar và Meet</em>.
  </p>
</div>

---

## 🎯 YÊU CẦU THỰC HÀNH

### Nhiệm Vụ 1: Xây dựng Bộ Quy chuẩn Cộng tác Văn bản & Bảng tính Số (Collaboration Protocol)
- **Quy chuẩn ghi biên bản họp trực tiếp (Live Collaborative Scribing):**
  - Soạn thảo mẫu văn bản Google Docs chuẩn: `01_QuyChuan_HopKhongGiayTo_2026`.
  - Quy định phân vai rõ ràng: 01 Thư ký chính phụ trách tóm lược ý chính trên Docs; các thành viên tham dự sử dụng chế độ **Đề xuất (Suggesting)** khi muốn chỉnh sửa hoặc bổ sung ý kiến phát sinh để không làm gián đoạn luồng ghi chép.
  - Quy chuẩn giao việc tự động (Smart Action Items): Mọi nhiệm vụ phát sinh trong cuộc họp bắt buộc phải gắn thẻ `@email_thành_viên` kèm hộp kiểm (Checkbox) để Google Workspace tự động tạo nhiệm vụ trong Google Tasks của người đó.
- **Quy tắc đóng băng và gắn nhãn mốc lịch sử phiên bản (Version Control Standard):**
  - Thiết lập quy ước đặt tên mốc phiên bản quan trọng (Named Versions) trong menu `File > Version history`:
    - `Mốc 1 - Agenda gửi trước họp`: Đóng băng trước giờ họp 24h.
    - `Mốc 2 - Biên bản kết thúc cuộc họp`: Đóng băng ngay khi cuộc họp kết thúc.
    - `Mốc 3 - Bản phê duyệt lãnh đạo`: Đóng băng sau khi Chủ tọa rà soát và ký duyệt.

### Nhiệm Vụ 2: Thiết kế Quy trình Hội họp Trực tuyến Tối ưu 3 Pha (3-Phase Virtual Meeting System)
- **Pha 1: Trước cuộc họp (Pre-meeting Phase - Chuẩn bị chủ động):**
  - Quy tắc "Không Agenda - Không họp": Bắt buộc khởi tạo sự kiện trên Google Calendar trước tối thiểu 24 giờ.
  - Đính kèm tệp Google Docs chứa Agenda chi tiết và tệp Google Sheets theo dõi số liệu trực tiếp vào mô tả sự kiện Calendar.
  - Thiết lập cài đặt nhắc hẹn tự động: Gửi thông báo trước 1 ngày và trước 15 phút.
- **Pha 2: Trong cuộc họp (In-meeting Phase - Tương tác an toàn & Đúng giờ):**
  - Cấu hình quản trị phòng họp Google Meet an toàn bằng **Host Controls**: Khóa chia sẻ màn hình tự do, bật phòng chờ quản lý người tham gia ngoài tổ chức.
  - Tối ưu hóa thời gian: Áp dụng phương pháp "Đọc trong im lặng" (Silent Reading) 5 phút đầu giờ để tất cả thành viên cùng đọc qua tài liệu đính kèm trên Docs trước khi bắt đầu thảo luận.
  - Sử dụng công cụ Giơ tay phát biểu (Raise Hand) và Thăm dò ý kiến trực tiếp (In-call Polls) để biểu quyết nhanh các vấn đề quan trọng.
- **Pha 3: Sau cuộc họp (Post-meeting Phase - Lưu trữ & Theo dõi cam kết):**
  - Tự động di chuyển tệp video ghi hình cuộc họp (Recording) vào thư mục Google Drive chung mang tên `04_RECORDINGS_CUOC_HOP`.
  - Trích xuất toàn bộ danh mục việc cần làm (Action Items) sang tệp Google Sheets `02_TheoDoi_CamKet_SauHop` trong vòng 2 giờ sau họp.

### Nhiệm Vụ 3: Thiết lập Ma trận Xử lý Sự cố An ninh Phòng họp Trực tuyến (Security Incident Protocol)
- Lập bảng ma trận hướng dẫn xử lý tức thì cho 3 tình huống sự cố điển hình trên môi trường trực tuyến:
  - **Sự cố 1 (Xâm nhập trái phép / Zoombombing):** Có tài khoản lạ vào phòng bật tiếng hoặc chia sẻ nội dung phản cảm. Hướng xử lý: Thao tác của Host tắt micro toàn bộ, xóa ngay người dùng khỏi cuộc họp và bật chế độ khóa phòng họp (Lock Meeting).
  - **Sự cố 2 (Vô tình chia sẻ thông tin nhạy cảm):** Người thuyết trình chia sẻ nhầm toàn bộ màn hình (Entire Screen) để lộ dữ liệu cá nhân hoặc tin nhắn riêng tư. Hướng xử lý: Host lập tức ngắt quyền chia sẻ của người đó, hướng dẫn chỉ chia sẻ dạng Một thẻ (Tab) hoặc Một cửa sổ (Window).
  - **Sự cố 3 (Xóa nhầm / Ghi đè tài liệu chung):** Thành viên lỡ tay xóa mất một phần nội dung quan trọng trên Google Docs/Sheets trong lúc họp. Hướng xử lý: Mở ngay Lịch sử phiên bản (`Ctrl + Alt + Shift + H`) để khôi phục lại mốc trước đó.

### Nhiệm Vụ 4: Mô hình Tính toán Hiệu quả Tiết kiệm Thời gian & Chi phí (Meeting Efficiency ROI)
- Xây dựng bài toán định lượng trên bảng tính Google Sheets:
  - Thông số đầu vào: Doanh nghiệp có 30 nhân sự; mức lương trung bình 150,000 VNĐ/giờ/người; trước đây mỗi tuần họp 3 cuộc, mỗi cuộc kéo dài 90 phút.
  - Hiệu quả cải tiến: Nhờ có Agenda gửi trước và biên bản số, thời lượng mỗi cuộc họp rút ngắn xuống còn 45 phút (tiết kiệm 45 phút/cuộc họp).
  - Thiết lập công thức tính toán số giờ tiết kiệm được mỗi tuần, giá trị tiền lương tiết kiệm được mỗi tháng và tính tỷ lệ hoàn vốn hiệu suất.

---

## 📄 DỮ LIỆU MẪU (RAW DATA)

### 1. Dữ liệu bảng tính Phân tích Hiệu quả Tiết kiệm Họp trực tuyến (Google Sheets):
```text
Chỉ Số Đo Lường | Hiện Trạng (Trước Cải Tiến) | Mục Tiêu (Sau Cải Tiến) | Mức Cải Thiện
Số cuộc họp định kỳ mỗi tuần | 3 cuộc | 3 cuộc | 0%
Thời lượng trung bình mỗi cuộc | 90 phút (1.5 giờ) | 45 phút (0.75 giờ) | Tiết kiệm 50%
Tổng số nhân sự tham gia trung bình | 15 người | 15 người | Tinh gọn thành phần
Tổng số giờ họp của toàn thể nhân sự/tuần | 67.5 giờ | 33.75 giờ | Tiết kiệm 33.75 giờ/tuần
Chi phí tiền lương hao phí cho họp/tháng | 40,500,000 VNĐ | 20,250,000 VNĐ | Tiết kiệm 20,250,000 VNĐ/tháng
```

### 2. Danh mục việc cần làm sau họp (Action Items Template):
```text
STT | Nhiệm Vụ Cần Làm | Người Chịu Trách Nhiệm | Hạn Chót | Mức Độ Ưu Tiên | Trạng Thái
1 | Cập nhật slide đề cương theo góp ý của cuộc họp | Phạm Quỳnh Trang | 18h00 - 18/10/2026 | Cao | Đang thực hiện
2 | Phân quyền thư mục Drive dự án theo ma trận mới | Trần Đức Anh | 12h00 - 19/10/2026 | Cao | Đã hoàn thành
3 | Hoàn thiện bảng tính phân tích ngân sách dự án | Lê Quốc Bảo | 20h00 - 20/10/2026 | Trung bình | Chưa bắt đầu
4 | Gửi biên bản họp đã phê duyệt cho toàn thể nhóm | Nguyễn Mai Linh | 10h00 - 18/10/2026 | Khẩn cấp | Đã hoàn thành
```

---

## 📤 HƯỚNG DẪN NỘP BÀI
- **Hình thức nộp bài:**
  - Soạn thảo toàn bộ Đề án Cẩm nang Quy trình trên tệp Google Docs chuẩn (gồm Sơ đồ quy trình 3 pha, Ma trận xử lý sự cố an ninh và Bảng tính hiệu quả kinh tế).
  - Đính kèm ảnh chụp màn hình minh chứng: Thiết lập sự kiện Google Calendar có gắn Agenda Docs/Sheets và phòng họp Google Meet với Host Controls đã cấu hình an toàn.
  - Nộp đường link Google Docs bài làm lên LMS với quyền chia sẻ: **"Bất kỳ ai có liên kết đều có thể xem" (Anyone with the link can view)**.

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ (RUBRIC)

Học viên được đánh giá trên thang điểm 10 theo các tiêu chí chi tiết sau:

- **1. Quy chuẩn Cộng tác Văn bản & Bảng tính Số (2.5 Điểm)**
  - Thiết kế quy trình ghi chép biên bản sống Live Scribing trên Google Docs mạch lạc, có phân định vai trò chính và người dùng chế độ Suggesting (1.0 điểm)
  - Ứng dụng chuẩn xác cú pháp giao việc `@email` kèm Checkbox tạo Action Item tự động (0.5 điểm)
  - Thiết lập đúng quy ước đặt tên 3 mốc lịch sử phiên bản quan trọng (Named Versions) (1.0 điểm)

- **2. Thiết kế Quy trình Hội họp Trực tuyến Tối ưu 3 Pha (3.0 Điểm)**
  - Pha Pre-meeting: Thiết lập đúng sự kiện Google Calendar gửi trước 24h, đính kèm đầy đủ Agenda Docs và bảng Sheets (1.0 điểm)
  - Pha In-meeting: Cấu hình chuẩn xác tính năng bảo vệ Host Controls trên Google Meet, áp dụng kỹ thuật Silent Reading đầu giờ và biểu quyết In-call Polls (1.0 điểm)
  - Pha Post-meeting: Thiết lập quy trình tự động lưu trữ video Recording vào Drive và cập nhật bảng Action Items trong vòng 2 giờ (1.0 điểm)

- **3. Ma trận Xử lý Sự cố An ninh Phòng họp Trực tuyến (2.5 Điểm)**
  - Phân tích và đưa ra giải pháp xử lý triệt để, chuẩn xác cho cả 3 tình huống sự cố điển hình (Xâm nhập phá hoại, Lộ màn hình nhạy cảm, Xóa nhầm tài liệu chung) (2.5 điểm)

- **4. Bài toán Định lượng Hiệu quả Tiết kiệm Kinh tế (2.0 Điểm)**
  - Thiết lập bảng tính trên Google Sheets với công thức tính toán toán học tường minh:
    + Số giờ họp tiết kiệm mỗi tuần: `Hours_Saved = 3 * (1.5 - 0.75) * 15 = 33.75` giờ (1.0 điểm)
    + Số tiền lương bảo toàn mỗi tháng (4 tuần): `Cost_Saved = 33.75 * 150000 * 4 = 20,250,000` VNĐ/tháng (1.0 điểm)

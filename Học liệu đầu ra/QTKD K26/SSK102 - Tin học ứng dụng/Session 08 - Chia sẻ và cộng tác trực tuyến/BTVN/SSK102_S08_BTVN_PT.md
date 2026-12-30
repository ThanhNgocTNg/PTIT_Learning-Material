# Bài tập về nhà Session 08: Phân Tích (PT) - Phân Tích Rủi Ro An Ninh Dữ Liệu Đám Mây và Sự Cố Hội Họp Trực Tuyến

<div style="background: linear-gradient(135deg, #f0fdf4, #dcfce7); border-left: 6px solid #16a34a; padding: 25px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 25px;">
  <h3 style="color: #16a34a; margin-top: 0; display: flex; align-items: center; gap: 10px;">
    <span>🔍</span> Tình Huống: Phân Tích Rủi Ro An Ninh Dữ Liệu Đám Mây và Sự Cố Hội Họp Trực Tuyến
  </h3>
  <p style="font-size: 1.05em; color: #16a34a; line-height: 1.7; margin-bottom: 0;">
    Một doanh nghiệp thương mại điện tử quy mô 80 nhân sự vừa trải qua một sự cố an ninh thông tin nghiêm trọng: Một nhân viên mới vô tình chia sẻ bảng tính Google Sheets chứa toàn bộ danh sách 12,500 khách hàng VIP kèm lịch sử mua hàng và doanh thu nội bộ bằng chế độ <strong>"Bất kỳ ai có liên kết đều có thể chỉnh sửa" (Anyone with the link can edit)</strong> vào nhóm Zalo cộng đồng đối tác thay vì nhóm nội bộ công ty. Trước khi phát hiện và thu hồi quyền sau 3.5 giờ, tệp dữ liệu đã bị tải về máy cá nhân nhiều lần và một số trang tính quan trọng bị xóa nhầm. Bên cạnh đó, các cuộc họp trực tuyến của công ty thường xuyên bị người lạ vào quấy nhiễu do chia sẻ link Google Meet công khai không cài đặt quyền Host. Với vai trò Chuyên viên Tư vấn An toàn Thông tin Số, bạn hãy thực hiện <strong>Báo cáo Phân tích Rủi ro Toàn diện và Thiết lập Quy trình Ứng phó Sự cố Đám mây</strong>.
  </p>
</div>

---

## 🎯 YÊU CẦU THỰC HÀNH

### Nhiệm Vụ 1: Phân tích Nguyên nhân Gốc rễ Sai lầm Phân quyền (Root Cause Analysis)
- **So sánh đối chiếu 3 cơ chế cấp quyền chia sẻ liên kết trên Google Drive:**
  - `Bị hạn chế (Restricted)`: Nguyên lý vận hành, mức độ an toàn và các kịch bản bắt buộc áp dụng.
  - `Người dùng trong tổ chức (Within Domain)`: Ưu điểm và rủi ro rò rỉ khi tài khoản nội bộ bị chiếm dụng.
  - `Bất kỳ ai có liên kết (Anyone with the link)`: Phân tích vì sao tùy chọn này tạo ra lỗ hổng bảo mật cực kỳ nguy hiểm đối với các tài liệu nội bộ và số liệu kinh doanh.
- **Chỉ ra 2 sai lầm cốt tử trong tình huống:**
  1. Sai lầm về phạm vi đối tượng tiếp cận (General Access Scope).
  2. Sai lầm về cấp độ đặc quyền (Cấp quyền Editor thay vì Viewer/Commenter).

### Nhiệm Vụ 2: Đánh giá Thiệt hại và Nguy cơ Lạm quyền Chỉnh sửa (Editor Privileges Exploitation)
- **Phân tích quyền hạn của vai trò Editor:**
  - Liệt kê đầy đủ 4 hành vi rủi ro cao nhất mà một người có quyền Editor có thể thực hiện trên Google Drive:
    - 1. Chỉnh sửa, ghi đè nội dung và làm hỏng công thức tính toán.
    - 2. Xóa tệp tài liệu và di chuyển vào thùng rác (Trash).
    - 3. Tải tệp về máy cá nhân dưới dạng file Excel/PDF để sao chép dữ liệu ra ngoài.
    - 4. Tự ý chia sẻ tiếp đường link cho người ngoài (Secondary Sharing) nếu chủ sở hữu không chặn tính năng này.
- **Định lượng tác động:** Căn cứ vào bảng số liệu thiệt hại trong phần Dữ liệu mẫu để đánh giá tổn thất tài chính, uy tín thương hiệu và nguy cơ pháp lý liên quan đến Nghị định bảo vệ dữ liệu cá nhân (PDPD).

### Nhiệm Vụ 3: Xây dựng Kế hoạch Ứng phó & Thu hồi Quyền Tức thì (Incident Containment Protocol)
- **Quy trình kỹ thuật xử lý sự cố trong 15 phút đầu tiên:**
  - Bước 1: Khóa liên kết công khai ngay lập tức (Chuyển General Access từ *Anyone with the link* về *Restricted*).
  - Bước 2: Rà soát danh sách chia sẻ cá nhân, thực hiện lệnh **Xóa quyền truy cập (Remove access)** đối với toàn bộ các địa chỉ email không thuộc tổ chức.
  - Bước 3: Truy cập Lịch sử phiên bản (Version History) để đối soát các ô dữ liệu bị chỉnh sửa/xóa và thực hiện thao tác khôi phục (Restore revision) về thời điểm an toàn trước khi xảy ra sự cố.
  - Bước 4: Kích hoạt tính năng bảo vệ chuyên sâu trong cài đặt bánh răng của tệp: Tích chọn **"Người xem và người nhận xét không thể tải xuống, in hoặc sao chép"** (*Disable download, print, copy*).

### Nhiệm Vụ 4: Phân tích Rủi ro Cuộc họp Trực tuyến và Giải pháp Host Controls (Google Meet Security)
- **Phân tích các nguy cơ phổ biến khi họp Google Meet:**
  - Nguy cơ 1: Hiện tượng người lạ xâm nhập quấy phá (Zoombombing) do chia sẻ link Meet công khai không kiểm duyệt.
  - Nguy cơ 2: Người tham gia tự do chia sẻ màn hình làm lộ dữ liệu cá nhân hoặc hình ảnh phản cảm.
  - Nguy cơ 3: Rò rỉ thông tin mật từ các tệp tài liệu đính kèm trên Google Calendar/Meet khi không giới hạn quyền xem.
- **Đề xuất bộ quy tắc quản trị phòng họp Host Controls chuẩn mực:** Thiết lập 4 quy định an toàn bắt buộc người chủ trì (Host) phải cấu hình trước và trong mọi cuộc họp nội bộ.

---

## 📄 DỮ LIỆU MẪU (RAW DATA)

### 1. Bảng số liệu thống kê hậu quả của sự cố rò rỉ dữ liệu đám mây:
```text
Chỉ Số Đo Lường Sự Cố | Số Liệu Thực Tế Ghi Nhận | Đánh Giá Tác Động Nghiệp Vụ
Số lượng bản ghi thông tin khách hàng bị lộ | 12,500 khách hàng VIP | Nguy cơ khách hàng bị lừa đảo mạo danh
Thời gian tồn tại lỗ hổng trước khi thu hồi link | 3 giờ 30 phút | Đủ thời gian để dữ liệu bị tải hàng loạt
Số lượt tải xuống tệp dữ liệu trong thời gian lộ | 45 lượt tải về máy lạ | Nguy cơ lộ giá vốn và chiết khấu cho đối thủ
Số phản ánh phàn nàn của khách hàng trong 48h | 185 cuộc gọi khiếu nại | Suy giảm nghiêm trọng niềm tin thương hiệu
Chi phí tài chính ước tính xử lý khủng hoảng | 120,000,000 VNĐ | Gồm chi phí pháp lý, truyền thông và đền bù
```

### 2. Bảng so sánh 3 cấp độ phân quyền chia sẻ Google Drive:
```text
Cấp Độ Chia Sẻ | Cơ Chế Bảo Vệ | Rủi Ro Rò Rỉ | Khuyến Nghị Áp Dụng
Bị hạn chế (Restricted) | Bắt buộc phải đăng nhập email được cấp quyền | Cực thấp (An toàn nhất) | Bắt buộc cho tài liệu tài chính, nhân sự, bí mật kinh doanh
Trong tổ chức (Domain) | Bất kỳ ai có tài khoản @doanhnghiep.vn đều xem được | Trung bình (Rủi ro khi lộ nick) | Dùng cho thông báo chung, tài liệu đào tạo nội bộ
Bất kỳ ai có liên kết | Không cần đăng nhập, chỉ cần có link là xem được | Rất cao (Nguy hiểm nhất) | Chỉ dùng cho tài liệu marketing công khai, bài nộp khảo sát
```

---

## 📤 HƯỚNG DẪN NỘP BÀI
- **Hình thức nộp bài:**
  - Soạn thảo báo cáo phân tích hoàn chỉnh trên Google Docs (trình bày đủ 4 phần phân tích, bảng đối chiếu và kế hoạch hành động khắc phục).
  - Định dạng chuẩn: Tiêu đề rõ ràng, áp dụng Heading, kẻ bảng thống kê gọn gàng, dãn dòng 1.2 lines.
  - Dán đường link Google Docs bài làm vào ô nộp bài trên LMS với quyền chia sẻ: **"Bất kỳ ai có liên kết đều có thể xem" (Anyone with the link can view)**.

---

## 📊 TIÊU CHÍ ĐÁNH GIÁ (RUBRIC)

Học viên được đánh giá trên thang điểm 10 theo các tiêu chí chi tiết sau:

- **1. Phân tích Nguyên nhân Gốc rễ Sai phạm Phân quyền (2.5 Điểm)**
  - So sánh đối chiếu chính xác bản chất và mức độ an toàn của 3 cơ chế cấp link (Restricted, Domain, Anyone with the link) (1.5 điểm)
  - Chỉ rõ 2 sai lầm nghiêm trọng trong tình huống về phạm vi đối tượng và cấp quyền Editor sai lệch (1.0 điểm)

- **2. Đánh giá Thiệt hại & Nguy cơ Quyền Editor Không Kiểm Soát (2.5 Điểm)**
  - Phân tích đầy đủ 4 hành vi rủi ro cao nhất của quyền Editor (ghi đè, xóa thùng rác, tải về máy riêng, share thứ cấp) (1.5 điểm)
  - Vận dụng số liệu thực tế định lượng chính xác thiệt hại tài chính, pháp lý và uy tín thương hiệu (1.0 điểm)

- **3. Quy trình Kỹ thuật Ứng phó & Thu hồi Quyền Tức thì (2.5 Điểm)**
  - Trình bày mạch lạc quy trình xử lý khẩn cấp trong 15 phút đầu gồm 4 bước kỹ thuật chuẩn xác (khóa link, Remove access, khôi phục Version History, chặn download/print/copy) (2.5 điểm)

- **4. Phân tích An ninh Cuộc họp & Giải pháp Host Controls (2.5 Điểm)**
  - Chỉ rõ 3 nguy cơ an ninh phổ biến khi họp Google Meet không kiểm soát (Zoombombing, lộ màn hình nhạy cảm, rò rỉ tài liệu đính kèm) (1.5 điểm)
  - Thiết lập bộ 4 quy tắc cấu hình Host Controls an toàn có tính khả thi cao khi ứng dụng thực tế (1.0 điểm)

# DIGITAL TOOLKIT SOP 01: QUY TRÌNH NGHIÊN CỨU HIỆN TRẠNG SỐ & ĐỐI THỦ BẰNG SIMILARWEB

> **Học phần:** MKT101 - Digital Marketing | **Session 02:** Phân tích Hiện trạng Số & Đối thủ Cạnh tranh  
> **Bộ công cụ thực hành:** Similarweb Free/Extension, Meta Ad Library, Google Trends & Google Search Autocomplete  
> **Doanh nghiệp tình huống mẫu:** Biti's Hunter (`bitis.com.vn`) đối đầu Ananas (`ananas.vn`)

---

##  MỤC TIÊU NGHIỆP VỤ
Sau khi hoàn thành bài thực hành theo SOP này, sinh viên có khả năng:
1. Thao tác độc lập trên giao diện Similarweb để tra cứu và trích xuất 5 nhóm chỉ số cốt lõi của website bất kỳ.
2. Thiết lập bảng so sánh song song (Head-to-Head Comparison) giữa thương hiệu mục tiêu và đối thủ trực tiếp.
3. Chụp ảnh màn hình minh chứng đạt chuẩn học thuật (rõ số liệu, đủ ngày tháng) và phân tích tìm ra khoảng trống thị trường (Market Gap).

---

##  CÁC BƯỚC THỰC HIỆN CHI TIẾT (STEP-BY-STEP WORKFLOW)

### BƯỚC 1: TRUY CẬP VÀ KHỞI TẠO BỘ LỌC TÌM KIẾM
1. Mở trình duyệt web và truy cập địa chỉ: `https://www.similarweb.com/` (hoặc cài đặt tiện ích mở rộng *Similarweb Browser Extension* trên Chrome).
2. Tại thanh tìm kiếm trung tâm, nhập tên miền chính thức của thương hiệu mục tiêu: `bitis.com.vn`  Nhấn **Enter**.
3. **Thao tác kiểm tra phạm vi dữ liệu (Data Scope Check):**
   - Quan sát góc trên bên phải màn hình: Kiểm tra phạm vi địa lý (chọn **Vietnam**) và khung thời gian phân tích (chọn **Last 3 Months** để có số liệu gần nhất).

---

### BƯỚC 2: TRÍCH XUẤT 5 CHỈ SỐ TRAFFIC & USER ENGAGEMENT CỐT LÕI
Sinh viên cuộn chuột đến mục **Traffic & Engagement Overview** và ghi nhận chính xác các chỉ số sau vào Sheet `S02_Digital_Audit` của Master Workbook:

```
+---------------------------------------------------------------------------------------------------+
| GIAO DIỆN SIMILARWEB: TRAFFIC & ENGAGEMENT OVERVIEW                                              |
+---------------------------------------------------------------------------------------------------+
| [1] Total Visits:                 | 1.100.000 lượt (Tổng lượt truy cập trong tháng gần nhất)      |
| [2] Last Month Change:           | -3.2% (Biến động tăng/giảm so với tháng trước)                |
| [3] Bounce Rate (Tỷ lệ thoát):   | 55.20% (Tỷ lệ người dùng chỉ xem 1 trang rồi rời đi)          |
| [4] Pages per Visit:              | 3.42 trang (Số trang trung bình một khách hàng xem/lần ghé)   |
| [5] Avg Visit Duration:           | 00:02:10 (Thời gian trung bình người dùng dừng lại trên web)  |
+---------------------------------------------------------------------------------------------------+
```

> [!TIP]
> **Kỹ thuật chụp ảnh màn hình nộp LMS:**
> - Nhấn phím `Win + Shift + S` (Windows) hoặc `Cmd + Shift + 4` (macOS).
> - Quét vùng chứa đủ 5 chỉ số trên kèm tên miền `bitis.com.vn`. Đảm bảo ảnh chụp có độ phân giải cao, không bị che khuất thanh menu.

---

### BƯỚC 3: THIẾT LẬP SO SÁNH ĐỐI THỦ SONG SONG (COMPETITOR COMPARISON)
1. Tại đầu trang kết quả của Biti's, nhấp vào nút **`+ Compare` (So sánh)** bên cạnh logo Biti's.
2. Nhập tên miền của đối thủ cạnh tranh trực tiếp: `ananas.vn`  Chọn tên miền chính xác từ danh sách gợi ý.
3. Hệ thống sẽ hiển thị bảng biểu so sánh tương quan giữa 2 thương hiệu:

```mermaid
graph LR
    A["Website Biti's (bitis.com.vn)"] --> C["Bộ Đo Lường Similarweb"]
    B["Website Ananas (ananas.vn)"] --> C
    C --> D["So sánh Traffic Share (%)"]
    C --> E["So sánh Cơ cấu Kênh (Marketing Channels)"]
    C --> F["So sánh Nhân khẩu học & Sở thích (Demographics)"]
```

---

### BƯỚC 4: BÓC TÁCH CƠ CẤU NGUỒN TRUY CẬP (MARKETING CHANNELS DISTRIBUTION)
Cuộn chuột xuống biểu đồ **Marketing Channels**, ghi nhận tỷ trọng % của 6 nguồn traffic:

1. **Direct (Truy cập trực tiếp):** Khách hàng gõ thẳng URL hoặc bấm từ bookmark $\rightarrow$ Đo lường sức mạnh nhận diện thương hiệu.
2. **Organic Search (Tìm kiếm tự nhiên):** Lượng truy cập từ kết quả SEO miễn phí trên Google $\rightarrow$ Đo lường năng lực làm nội dung số và thứ hạng từ khóa.
3. **Paid Search (Tìm kiếm trả phí):** Lượng truy cập từ quảng cáo Google Ads (Search/Shopping) $\rightarrow$ Đo lường mức độ đầu tư ngân sách PPC.
4. **Social (Mạng xã hội):** Lượng truy cập được điều hướng từ Facebook, TikTok, Youtube, Instagram.
5. **Referral (Giới thiệu):** Lượng truy cập từ các bài báo PR, trang tin tức hoặc blog đánh giá có gắn backlink.
6. **Display Ads (Mạng hiển thị):** Lượng truy cập từ quảng cáo banner hiển thị (GDN).

---

##  CHECKLIST ĐÁNH GIÁ CHẤT LƯỢNG BÀI NỘP (SUBMISSION AUDIT)

Sinh viên rà soát các tiêu chí sau trước khi hoàn tất nộp bài vào LMS:
- [ ] Ảnh chụp màn hình rõ nét, hiển thị rõ tên miền, thời gian đo và số liệu định lượng.
- [ ] Số liệu đã được điền đầy đủ vào Sheet `S02_Digital_Audit` trong file Master Project Workbook.
- [ ] Có đoạn văn nhận xét phân tích (150 - 200 từ) chỉ rõ:
  - *Doanh nghiệp nào đang chiếm ưu thế về tổng lượng truy cập?*
  - *Chất lượng traffic của ai tốt hơn (dựa vào Bounce Rate và Avg Visit Duration)?*
  - *Khoảng trống cơ hội (Market Gap) của thương hiệu mục tiêu nằm ở kênh nào (ví dụ: Ananas đang bỏ trống kênh Organic Search, Biti's có thể đẩy mạnh SEO để chiếm lĩnh)?*

# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S13 - THỰC HÀNH XÂY DỰNG DASHBOARD BẰNG LARK BASE</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Hình thức: <strong>Phiên thực hành chuyên sâu (Practical Session)</strong> | Nền tảng công nghệ: <strong>Lark Base (Bitable)</strong> | Doanh nghiệp Case Study: <strong>Pharmacity / Chuỗi Bán lẻ</strong> | Sản phẩm cốt lõi: <strong>01 Hệ Thống Quản Trị Pipeline & Dashboard Vận Hành Đa Chiều Trên Lark Base</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Nắm vững kiến trúc Cơ sở dữ liệu đa chiều Không cần lập trình (No-code Multi-dimensional Database) trên nền tảng Lark Base (Bitable).
- Hiểu rõ cơ chế liên kết bảng hai chiều (Link Records / Lookup), các trường tính toán (Formula, Rollup) và các chế độ xem dữ liệu (Grid, Kanban, Gallery, Gantt).
- Thấu hiểu ưu thế của Lark Base trong việc tích hợp giữa Quản trị dữ liệu vận hành thời gian thực và Tự động hóa quy trình nghiệp vụ (Automations).

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Thiết kế hoàn chỉnh cấu trúc cơ sở dữ liệu trên Lark Base gồm 3 bảng liên kết: `Bảng Nhà thuốc`, `Bảng Sự cố Cung ứng` và `Bảng Lô Thuốc Cận Date`.
- Thiết lập các chế độ xem nghiệp vụ: Chế độ Kanban quản lý tiến độ xử lý sự cố đứt hàng, chế độ Grid lọc cảnh báo hạn dùng.
- Xây dựng trang Dashboard vận hành trên Lark Base với đầy đủ các tiện ích (Widgets): KPI Indicator, Biểu đồ Cột, Biểu đồ Đường và Bảng tổng hợp theo người phụ trách.
- Cấu hình 01 luồng Tự động hóa (Automation Rule): Tự động gửi tin nhắn thông báo vào nhóm Lark khi một mã thuốc thiết yếu bị đứt hàng.

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Thích ứng nhanh chóng với các công cụ cộng tác và quản trị dữ liệu số thế hệ mới trên nền tảng đám mây.
- Tinh thần chủ động tối ưu hóa quy trình làm việc nhóm và chia sẻ thông tin minh bạch trong tổ chức.

---

## ⏱️ 2. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Khảo sát kiến thức nền tảng (10 câu Entrance Quiz), dẫn nhập bài toán chuyển đổi số vận hành nhà thuốc lên Lark Base. | Điểm số Entrance Quiz trên LMS, sinh viên truy cập không gian làm việc Lark. |
| **Giai đoạn 2: Hướng dẫn tính năng Lark Base** | 25 phút *(15 - 40)* | Hướng dẫn tạo bảng, cấu hình trường Link Records, Lookup, thiết lập Kanban view và các Dashboard Widgets. | Sinh viên nắm vững các thao tác kỹ thuật trên giao diện Lark Base. |
| **Giai đoạn 3: Thực hành tại lớp phần 1 (Dựng CSDL & Views)** | 35 phút *(40 - 75)* | Sinh viên nhập dữ liệu mẫu, thiết lập liên kết quan hệ 1-Nhiều giữa các bảng và tạo các bộ lọc Kanban theo trạng thái. | CSDL Lark Base hoàn chỉnh với các chế độ xem dữ liệu đa dạng. |
| **Giai đoạn 4: Thực hành tại lớp phần 2 (Dựng Dashboard & Automation)** | 35 phút *(75 - 110)* | Sinh viên thiết kế màn hình Dashboard bằng các Widgets và cấu hình luồng Automation tự động thông báo sự cố. Nộp link. | Đường link chia sẻ Dashboard Lark Base hoàn chỉnh nộp lên LMS. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá đầu ra qua Exit Quiz (10 câu), tổng kết ưu thế so sánh giữa Excel và Lark Base, giao BTVN `BI301_S13_Homework.md`. | Kết quả Exit Quiz trên LMS, tiếp nhận nhiệm vụ BTVN. |

---

## 📊 3. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Kích hoạt Entrance Quiz. Giới thiệu nền tảng Lark Base: Công cụ No-code mạnh mẽ đang được các tập đoàn bán lẻ ứng dụng sâu rộng. | Làm Entrance Quiz trên LMS. Đăng nhập tài khoản Lark và mở không gian Base mới. | LMS PTIT, Màn hình máy chiếu. |
| **25 Phút** *(15 - 40)* | Hướng dẫn Kỹ thuật | Live Demo: Tạo trường Link to another record, cấu hình trường Rollup tính tổng doanh thu cửa hàng, chuyển đổi sang Kanban view theo Dược sĩ phụ trách, tạo Dashboard Widget. | Quan sát màn hình giảng viên, thao tác đồng thời tạo bảng trên Base cá nhân. | Nền tảng Lark Base, Trình duyệt Web. |
| **35 Phút** *(40 - 75)* | Thực hành Phần 1 | Quan sát, hỗ trợ kỹ thuật liên kết khóa giữa 2 bảng. Hướng dẫn sinh viên gán màu sắc trạng thái cho Kanban card. | Nhập tập dữ liệu 30 sự cố cung ứng thuốc, thiết lập quan hệ liên kết bảng và cấu hình Kanban view theo 3 cột: Tiếp nhận -> Đang điều chuyển -> Đã bổ sung. | Lark Base, Tệp `BI301_S13_Practical_Lab.md`. |
| **35 Phút** *(75 - 110)* | Thực hành Phần 2 | Hướng dẫn cấu hình Dashboard view: Kéo thả các widget số liệu KPI, Biểu đồ cột phân bố sự cố theo Quận và thiết lập Automation gửi bot message. | Hoàn thiện trang Dashboard vận hành, thử nghiệm kích hoạt automation và nộp đường link chia sẻ phân quyền 'Viewer' lên LMS. | Lark Base Dashboard & Automations, LMS PTIT. |
| **10 Phút** *(110 - 120)* | Tổng kết & Đánh giá | Mở cổng Exit Quiz (10 câu). Trình chiếu 1 Dashboard Lark Base xuất sắc để nhận xét đối sánh. Giao nhiệm vụ BTVN. | Hoàn thành Exit Quiz trên LMS. Lắng nghe nhận xét rút kinh nghiệm, ghi nhận deadline nộp BTVN. | LMS PTIT, Đề `BI301_S13_Homework.md`. |

---

## 🛠️ 4. TRỌNG TÂM ĐẦU RA THỰC HÀNH TẠI LỚP (PRACTICAL LAB FOCUS)

- Sản phẩm bắt buộc: Hoàn thành tệp bài nộp `BI301_S13_Practical_Lab.md` kèm đường link Lark Base gồm:
  1. Cơ sở dữ liệu đa bảng có liên kết Link/Lookup chuẩn mực.
  2. 01 Chế độ xem Kanban điều hành tiến độ bổ sung thuốc cho các nhà thuốc.
  3. 01 Màn hình Dashboard chứa tối thiểu 4 widgets (2 KPI cards, 1 Column Chart, 1 Donut Chart).
  4. 01 Luồng Automation hoạt động ổn định tự động gửi thông báo khi có sự cố mới.

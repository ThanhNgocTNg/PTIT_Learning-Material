# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S11 - NGUYÊN TẮC THIẾT KẾ DASHBOARD</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Doanh nghiệp Case Study: <strong>Pharmacity</strong> | Công cụ cốt lõi: <strong>3 tầng Dashboard (Few), Tỷ lệ Data-Ink (Tufte), Định luật Gestalt, Quy tắc 5 giây, Wireframe 12 cột</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Phân biệt rõ ràng mục tiêu, đối tượng sử dụng và tần suất cập nhật của 3 nhóm Dashboard: Strategic, Analytical và Operational Dashboard.
- Nắm vững nguyên lý Tỷ lệ Mực Dữ liệu (Data-Ink Ratio) của Edward Tufte, nhận diện và loại bỏ hoàn toàn các dạng rác thị giác (Chartjunk).
- Thấu hiểu các định luật tâm lý học Gestalt (Proximity, Similarity, Enclosure) và quy luật quét mắt tự nhiên (F-pattern, Z-pattern) trên giao diện số.

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Phác thảo bản vẽ Wireframe Dashboard chuyên nghiệp trên hệ thống lưới 12 cột (12-column Grid) tuân thủ Quy tắc 5 giây.
- Lựa chọn chuẩn xác dạng biểu đồ trực quan hóa dữ liệu phù hợp với câu hỏi kinh doanh, khắc phục triệt để các lỗi dùng sai biểu đồ (như lạm dụng Pie Chart hoặc Truncated Y-axis).
- Xây dựng Dòng chảy Thông tin 4 Tầng: Overview -> Problem -> Breakdown -> Detail.

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Tư duy thiết kế lấy người dùng làm trung tâm (User-centric design mindset), thấu hiểu nhu cầu của từng cấp bậc quản trị.
- Tinh thần thẩm mỹ hiện đại, chuộng sự tinh tế, tối giản và chuẩn mực trong giao tiếp thị giác.

---

## ⏱️ 2. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Khảo sát kiến thức nền tảng (10 câu Entrance Quiz), chiếu 2 Dashboard mẫu (1 tốt, 1 lỗi) của chuỗi Pharmacity. | Điểm số Entrance Quiz trên LMS, sinh viên nhận diện các lỗi thiết kế trực quan. |
| **Giai đoạn 2: Khám phá lý thuyết & Phân tích giải pháp** | 40 phút *(15 - 55)* | Giảng dạy 3 loại Dashboard của Stephen Few, Data-Ink Ratio của Tufte, các định luật Gestalt và Quy tắc 5 giây. | Bản ghi chép nguyên lý thiết kế trực quan có hệ thống. |
| **Giai đoạn 3: Hướng dẫn công cụ & Thị phạm kỹ thuật** | 30 phút *(55 - 85)* | Live Demo quy trình phác thảo Wireframe Dashboard Giám sát Cung ứng Thuốc Pharmacity trên công cụ vẽ lưới 12 cột. | Bản Wireframe mẫu chuẩn mực đối sánh cho sinh viên. |
| **Giai đoạn 4: Thực hành tại lớp (Practical Lab)** | 25 phút *(85 - 110)* | Sinh viên thực hành cá nhân: Đánh giá lỗi 2 Dashboard cho sẵn và vẽ lại Wireframe cho Dược sĩ Trưởng nhà thuốc. | Tệp bài làm `BI301_S11_Practical_Lab.md` nộp lên LMS. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá đầu ra qua Exit Quiz (10 câu), tổng kết 3 nguyên tắc vàng thiết kế giao diện, giao bài tập về nhà. | Kết quả Exit Quiz trên LMS, tiếp nhận nhiệm vụ BTVN `BI301_S11_Homework.md`. |

---

## 📊 3. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Mở cổng Entrance Quiz. Chiếu màn hình Dashboard rác thị giác chứa 3D charts và màu mè lòe loẹt, yêu cầu sinh viên tìm lỗi trong 60 giây. | Làm Entrance Quiz trên LMS. Phát biểu chỉ ra các điểm rối rắm trên màn hình ví dụ. | LMS PTIT, Slide bài giảng. |
| **40 Phút** *(15 - 55)* | Khám phá Lý thuyết | Thuyết giảng về 3 tầng Dashboard (CEO vs Category Manager vs Pharmacist), công thức Data-Ink Ratio, loại bỏ Chartjunk, định luật Gestalt, dòng chảy thông tin 4 tầng. | Lắng nghe, ghi chép, trả lời câu hỏi phản biện: Tại sao Pie Chart 15 lát cắt lại làm sai lệch nhận thức? | Slide `BI301_S11_Slide.md`, Socratic Questioning. |
| **30 Phút** *(55 - 85)* | Thị phạm Công cụ | Live Demo trên Diagrams.net: Thiết lập lưới 12 cột, bố trí 4 thẻ KPI Card ở khu vực vàng Top-Left, chèn Combo Chart giám sát đứt hàng và Horizontal Bar Chart ranking. | Quan sát màn hình máy chiếu, thao tác đồng thời tạo khung xương Wireframe trên máy tính cá nhân. | Diagrams.net / Figma, Máy chiếu. |
| **25 Phút** *(85 - 110)* | Thực hành Practical Lab | Giao đề bài `BI301_S11_Practical_Lab.md`. Quan sát, hướng dẫn sinh viên áp dụng đúng quy tắc phân bổ Above the Fold và 5-second rule. | Hoàn thiện bản phân tích lỗi Dashboard cũ và vẽ Wireframe chuẩn hóa cho nhà thuốc Pharmacity. | Tệp đề bài Practical Lab, Máy tính cá nhân. |
| **10 Phút** *(110 - 120)* | Tổng kết & Exit Quiz | Kích hoạt Exit Quiz (10 câu). Đúc kết thông điệp: "Đơn giản là đỉnh cao của sự tinh tế; Đặt KPI quan trọng nhất ở Top-Left". Giao BTVN. | Hoàn thành Exit Quiz trên LMS, ghi nhận deadline nộp BTVN `BI301_S11_Homework.md`. | LMS PTIT, Đề BTVN. |

---

## 🔍 4. HƯỚNG DẪN THỊ PHẠM KỸ THUẬT (LIVE DEMO GUIDE)

1. **Bước 1 (10 phút) - Kỹ thuật Refactoring biểu đồ**:
   - Chuyển đổi Pie Chart 15 lát cắt thành Horizontal Bar Chart xếp hạng từ Top 1 đến Top 15.
   - Chuyển đổi Column Chart bị cắt cụt trục Y thành Variance Chart chuẩn gốc 0.
2. **Bước 2 (10 phút) - Thiết lập lưới Wireframe 12 cột**:
   - Hàng 1 (15% chiều cao): 4 Thẻ KPI Card (In-stock Rate, Stock-out SKUs, Inventory Value, Near-expiry Value).
   - Hàng 2 (50% chiều cao): Khối trái (7 cột) Combo Chart Trend; Khối phải (5 cột) Horizontal Bar Chart.
   - Hàng 3 (35% chiều cao): Bảng dữ liệu tra cứu 18 SKU đứt hàng khẩn cấp.
3. **Bước 3 (10 phút) - Kiểm thử Quy tắc 5 giây**:
   - Mời một sinh viên nhìn vào Wireframe vừa vẽ trong 5 giây và yêu cầu trả lời: Nhóm thuốc nào đang bị đứt hàng nhiều nhất và tỷ lệ sẵn có hàng đạt bao nhiêu %?

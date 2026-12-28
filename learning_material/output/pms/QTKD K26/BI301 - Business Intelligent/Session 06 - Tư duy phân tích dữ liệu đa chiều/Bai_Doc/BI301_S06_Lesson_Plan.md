# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S06 - TƯ DUY PHÂN TÍCH DỮ LIỆU ĐA CHIỀU</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Doanh nghiệp Case Study: <strong>FPT Shop / F.Studio</strong> | Công cụ cốt lõi: <strong>Khối OLAP, 5 thao tác đại số OLAP (Slice, Dice, Drill-down, Roll-up, Pivot), 6 phương pháp phân tích kinh doanh</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Tái hiện chính xác cấu trúc Khối dữ liệu đa chiều (OLAP Cube), phân biệt 3 kiến trúc ROLAP, MOLAP và HOLAP.
- Nắm vững định nghĩa và cơ chế vận hành của 5 thao tác đại số OLAP: Slice, Dice, Drill-down, Roll-up và Pivot.
- Hiểu rõ mục đích và phương pháp luận của 6 phương pháp phân tích kinh doanh cơ bản: Trend, Growth, Benchmarking, Variance, Ranking và Contribution Analysis.

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Vận dụng thành thạo các thao tác cắt lớp và khoan sâu trên bảng tính để nhận diện hiện tượng bù trừ số liệu (Aggregation Camouflage).
- Tính toán chuẩn xác các chỉ số tăng trưởng chuỗi thời gian: MoM, QoQ và YoY, nhận biết và xử lý bẫy tính mùa vụ trong bán lẻ công nghệ.
- Thiết kế Biểu đồ Thác nước (Waterfall Chart) để bóc tách các thành tố đóng góp tăng/giảm vào chênh lệch doanh thu tổng thể.

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Hình thành phản xạ tư duy đa chiều, không bằng lòng với các con số trung bình chung chung.
- Tinh thần khách quan, kiên trì đào sâu tìm kiếm bản chất biến động dữ liệu.

---

## 📋 2. NỘI DUNG VÀ HỌC LIỆU TRỌNG TÂM

### Các Bài Học Thuộc Buổi Học:
- **Lesson 1: Phân tích dữ liệu theo nhiều chiều**
- **Lesson 2: Drill-down và phân rã vấn đề**
- **Lesson 3: Các phương pháp phân tích kinh doanh cơ bản**

### Chuẩn Bị Của Giảng Viên:
- Slide bài giảng điện tử `BI301_S06_Slide.md` chuẩn thời lượng 120 phút.
- LMS PTIT: Kích hoạt đề thi `BI301_S06_Entrance_Quiz.xlsx` (10 câu) và `BI301_S06_Exit_Quiz.xlsx` (10 câu).
- Tệp đề bài thực hành `BI301_S06_Practical_Lab.md` kèm bộ dữ liệu bán lẻ FPT Shop.

### Chuẩn Bị Của Sinh Viên:
- Đọc kỹ trước bài đọc học thuật: `BI301_S06_L01_Reading.md`, `BI301_S06_L02_Reading.md`, `BI301_S06_L03_Reading.md`.
- Hoàn thành bài tự luận: `BI301_S06_L01_Essay.md`, `BI301_S06_L02_Essay.md`, `BI301_S06_L03_Essay.md`.
- Máy tính xách tay có phần mềm Excel sẵn sàng tính năng Pivot Table.

---

## ⏱️ 3. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Khảo sát kiến thức nền tảng (10 câu Entrance Quiz), dẫn dắt tình huống nghịch lý doanh thu FPT Shop. | Điểm số Entrance Quiz trên LMS, sinh viên tập trung vào bài toán đa chiều. |
| **Giai đoạn 2: Khám phá lý thuyết & Phân tích giải pháp** | 40 phút *(15 - 55)* | Giảng dạy khối OLAP, 5 thao tác đại số, bẫy bù trừ số liệu, so sánh MoM vs YoY, 6 phương pháp phân tích. | Bản ghi chép kiến thức có cấu trúc của sinh viên. |
| **Giai đoạn 3: Hướng dẫn công cụ & Thị phạm kỹ thuật** | 30 phút *(55 - 85)* | Live Demo thao tác Slice/Dice/Drill-down trên Excel Pivot Table, vẽ biểu đồ Waterfall bóc tách thâm hụt 80 tỷ. | Mẫu phân tích đa chiều và biểu đồ Waterfall chuẩn mực. |
| **Giai đoạn 4: Thực hành tại lớp (Practical Lab)** | 25 phút *(85 - 110)* | Sinh viên thực hành phân tích bộ dữ liệu FPT Shop, thực hiện khoan sâu đa chiều xác định ngành hàng suy giảm. | Tệp bài làm `BI301_S06_Practical_Lab.md` nộp lên hệ thống. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá đầu ra qua Exit Quiz (10 câu), tổng kết quy luật khoan sâu đa chiều, giao bài tập về nhà. | Điểm số Exit Quiz trên LMS, tiếp nhận nhiệm vụ BTVN `BI301_S06_Homework.md`. |

---

## 📊 4. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Mở cổng Entrance Quiz. Đặt câu hỏi kích thích tư duy: 'Doanh thu toàn quốc tăng 8% nhưng tại sao 300 cửa hàng tỉnh lại kêu cứu?'. | Làm Entrance Quiz trên LMS. Thảo luận nhanh cặp đôi về bẫy số trung bình. | LMS PTIT, Slide bài giảng. |
| **40 Phút** *(15 - 55)* | Khám phá Lý thuyết | Thuyết giảng về cấu trúc OLAP Cube, phân biệt ROLAP vs MOLAP, 5 thao tác đại số, tại sao YoY triệt tiêu mùa vụ tốt hơn MoM trong bán lẻ. | Lắng nghe, tương tác trả lời câu hỏi phân biệt giữa Hierarchical vs Cross-dimensional Drill-down. | Slide `BI301_S06_Slide.md`, Socratic Questioning. |
| **30 Phút** *(55 - 85)* | Thị phạm Công cụ | Live Demo trên Excel Pivot Table: Thực hiện Slice cố định Năm 2024, Dice lọc Sản phẩm x Khu vực, Pivot hoán đổi hàng cột, dựng Waterfall Chart. | Quan sát màn hình máy chiếu, thao tác đồng thời trên file Excel mẫu cá nhân. | Microsoft Excel Pivot Table & Waterfall Chart. |
| **25 Phút** *(85 - 110)* | Thực hành Practical Lab | Giao đề bài `BI301_S06_Practical_Lab.md`. Quan sát, can thiệp hỗ trợ các sinh viên gặp khó khăn khi thiết lập biểu đồ Waterfall. | Thực hiện khoan sâu 4 bước trên tập dữ liệu FPT Shop, chỉ ra ngành hàng Laptop bị suy giảm che khuất bởi iPhone. | Tệp đề bài Practical Lab, Máy tính cá nhân. |
| **10 Phút** *(110 - 120)* | Tổng kết & Exit Quiz | Kích hoạt Exit Quiz (10 câu). Đúc kết 3 thông điệp: "Đừng tin số trung bình; Luôn khoan sâu đa chiều; Dùng Waterfall kể chuyện chênh lệch". Giao BTVN. | Hoàn thành Exit Quiz trên LMS, ghi nhận deadline nộp BTVN `BI301_S06_Homework.md`. | LMS PTIT, Đề BTVN. |

---

## 🔍 5. HƯỚNG DẪN THỊ PHẠM KỸ THUẬT (LIVE DEMO GUIDE)

1. **Bước 1 (10 phút) - Thao tác đại số trên Pivot Table**:
   - Mở bảng dữ liệu FPT Shop 2.000 dòng.
   - Slice: Kéo `Year` vào Filter và chọn 2024.
   - Dice: Lọc đồng thời `Region = 'Miền Trung'` và `Category = 'Laptop'`.
   - Pivot: Chuyển `Quarter` từ Rows sang Columns để so sánh xu hướng quý giữa các dòng máy.
2. **Bước 2 (10 phút) - Tính toán tăng trưởng YoY và Contribution %**:
   - Thêm cột tính toán: `% YoY Growth = (Sales_2024 - Sales_2023) / Sales_2023`.
   - Dùng tính năng Show Values As: `% of Grand Total` để phân tích tỷ trọng đóng góp của từng chi nhánh.
3. **Bước 3 (10 phút) - Dựng Biểu đồ Thác nước (Waterfall Chart)**:
   - Tạo bảng tóm tắt chênh lệch doanh thu giữa Kế hoạch (1.000 tỷ) và Thực tế (920 tỷ) phân rã theo 4 ngành hàng.
   - Chèn Waterfall Chart, thiết lập cột Kế hoạch và Thực tế là cột chốt (Set as Total), định dạng cột tăng màu xanh lá, cột giảm màu đỏ.

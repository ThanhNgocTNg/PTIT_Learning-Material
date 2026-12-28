# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S05 - THỰC HÀNH KHÁM PHÁ VÀ KIỂM TRA DỮ LIỆU</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Hình thức: <strong>Phiên thực hành chuyên sâu (Practical Session)</strong> | Doanh nghiệp Case Study: <strong>Coolmate D2C E-commerce</strong> | Sản phẩm cốt lõi: <strong>Data Dictionary + Data Quality Checklist + Báo Cáo Sàng Lọc Dữ Liệu</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Nắm vững quy trình Khám phá hồ sơ dữ liệu (Data Profiling) và các kỹ thuật phát hiện dữ liệu lỗi (Missing, Duplicate, Invalid, Outlier).
- Hiểu rõ cấu trúc tiêu chuẩn của một Từ điển dữ liệu (Data Dictionary) trong doanh nghiệp.
- Thấu hiểu cơ chế hoạt động của các Business Rules trong việc tự động sàng lọc và cách ly dữ liệu bẩn.

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Sử dụng thành thạo các hàm bảng tính Excel (COUNTBLANK, COUNTIF, VLOOKUP/XLOOKUP, IFERROR, FILTER) để kiểm tra chất lượng dữ liệu.
- Hoàn thiện tài liệu Data Dictionary chi tiết cho một bộ dữ liệu bán lẻ đa kênh gồm 15-20 trường thông tin.
- Thiết lập hệ thống Data Quality Checklist có tính năng tự động đánh dấu cờ cảnh báo (Flagging) khi phát hiện bản ghi sai lệch.

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Rèn luyện tính cẩn trọng, tỉ mỉ và đạo đức nghề nghiệp trong việc bảo toàn tính trung thực của dữ liệu.
- Tinh thần hoài nghi khoa học, không bao giờ tin tưởng mù quáng vào dữ liệu thô khi chưa qua bước kiểm định.

---

## ⏱️ 2. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Khảo sát kiến thức nền tảng (10 câu Entrance Quiz), tiếp nhận bộ dữ liệu thô chưa sạch của Coolmate. | Điểm số Entrance Quiz trên LMS, sinh viên tải dữ liệu thực hành. |
| **Giai đoạn 2: Hướng dẫn kỹ thuật Data Profiling** | 25 phút *(15 - 40)* | Hướng dẫn phương pháp Data Profiling, các hàm Excel kiểm tra lỗi và cấu trúc Data Dictionary chuẩn. | Sinh viên nắm vững quy trình sàng lọc và tiêu chí đánh giá. |
| **Giai đoạn 3: Thực hành tại lớp phần 1 (Data Profiling & Cleanse)** | 35 phút *(40 - 75)* | Sinh viên trực tiếp thao tác trên bảng tính: Đếm tỷ lệ khuyết thiếu, phát hiện bản ghi trùng lặp và giá trị ngoại lai. | Bảng báo cáo kết quả rà soát dữ liệu lỗi của bộ dữ liệu Coolmate. |
| **Giai đoạn 4: Thực hành tại lớp phần 2 (Data Dictionary & DQ Checklist)** | 35 phút *(75 - 110)* | Sinh viên xây dựng Data Dictionary chuẩn hóa và thiết lập bảng kiểm tra Data Quality Checklist có công thức tự động. | File sản phẩm thực hành hoàn chỉnh nộp lên hệ thống LMS. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá chuẩn đầu ra qua Exit Quiz (10 câu), tổng kết các lỗi dữ liệu nguy hiểm nhất, giao bài tập về nhà. | Kết quả Exit Quiz trên LMS, lịch hẹn nộp BTVN `BI301_S05_Homework.md`. |

---

## 📊 3. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Mở cổng Entrance Quiz. Giới thiệu bộ dữ liệu 100 đơn hàng thực tế của Coolmate chứa các lỗi ẩn tinh vi. | Làm Entrance Quiz trên LMS. Mở file dữ liệu thực hành trên máy cá nhân. | LMS PTIT, Slide `BI301_S05_Slide.md`. |
| **25 Phút** *(15 - 40)* | Hướng dẫn Kỹ thuật | Thị phạm các kỹ thuật rà soát dữ liệu trên Excel: Dùng Conditional Formatting tô màu Duplicate; dùng hàm COUNTBLANK kiểm tra Completeness; dùng phép toán kiểm tra Validity. | Quan sát màn hình giảng viên, ghi chép cú pháp các hàm kiểm tra logic. | Máy chiếu, Excel / Google Sheets. |
| **35 Phút** *(40 - 75)* | Thực hành Phần 1 | Quan sát sinh viên thực hành, hỗ trợ kỹ thuật xử lý dữ liệu ngày tháng sai định dạng và xử lý đơn hàng trùng lặp. | Thực hiện rà soát 6 chiều chất lượng dữ liệu, phân loại các lỗi phát hiện được vào bảng tổng hợp. | Bảng tính Excel, Tệp đề bài `BI301_S05_Practical_Lab.md`. |
| **35 Phút** *(75 - 110)* | Thực hành Phần 2 | Hướng dẫn xây dựng Data Dictionary (tên trường, kiểu dữ liệu, ràng buộc, mô tả) và thiết lập cột cờ cảnh báo lỗi tự động. | Hoàn thiện tài liệu Data Dictionary và bảng DQ Checklist có gắn công thức kiểm tra logic tự động. | Excel / Google Docs, Hệ thống LMS nộp bài. |
| **10 Phút** *(110 - 120)* | Tổng kết & Exit Quiz | Kích hoạt Exit Quiz (10 câu). Nhận xét nhanh: Chỉ ra lỗi lọt lưới phổ biến khi kiểm tra đơn giá âm. Giao bài tập về nhà. | Hoàn thành Exit Quiz trên LMS. Lắng nghe đúc kết kinh nghiệm và lưu thông tin BTVN. | LMS PTIT, Đề BTVN. |

---

## 🛠️ 4. TRỌNG TÂM ĐẦU RA THỰC HÀNH TẠI LỚP (PRACTICAL LAB FOCUS)

- Sản phẩm bắt buộc: Hoàn thành tệp bài nộp `BI301_S05_Practical_Lab.md` gồm:
  1. Bảng Data Profiling Summary: Thống kê tỷ lệ khuyết thiếu, số bản ghi trùng lặp và các giá trị ngoại lai được phát hiện.
  2. Bảng Data Dictionary chuẩn gồm 8 cột thông tin cho toàn bộ các trường trong Fact Sales.
  3. Bảng Data Quality Checklist tự động với các công thức Excel tường minh (ví dụ: `=IF(AND(F4>=0, G4<=F4), "VALID", "INVALID")`).

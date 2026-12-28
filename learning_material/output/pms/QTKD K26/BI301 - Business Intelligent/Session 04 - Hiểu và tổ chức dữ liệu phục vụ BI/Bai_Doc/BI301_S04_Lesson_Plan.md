# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S04 - HIỂU VÀ TỔ CHỨC DỮ LIỆU PHỤC VỤ BI</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Doanh nghiệp Case Study: <strong>Coolmate D2C E-commerce</strong> | Công cụ cốt lõi: <strong>Mô hình chiều Kimball, Fact & Dimension, Star Schema, Grain, 3 loại Measure, 6 chiều DAMA Data Quality</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Nắm vững nguyên lý Mô hình hóa dữ liệu chiều (Dimensional Modeling) theo trường phái Ralph Kimball.
- Phân biệt rõ ràng vai trò của Bảng Sự kiện (Fact Table) và Bảng Chiều (Dimension Table); phân biệt Mô hình Ngôi sao (Star Schema) và Mô hình Bông tuyết (Snowflake Schema).
- Định nghĩa chuẩn xác Mức độ chi tiết dữ liệu (Grain), phân biệt 3 loại Measure (Additive, Semi-additive, Non-additive) và 6 chiều kích chất lượng dữ liệu DAMA.

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Thiết kế sơ đồ mô hình dữ liệu Star Schema hợp nhất cho doanh nghiệp thương mại điện tử đa kênh gồm 1 Fact Table và 4 Dimension Tables.
- Nhận diện và xử lý xung đột Grain giữa cấp độ đơn hàng (Header) và cấp độ dòng sản phẩm (Line-item).
- Xây dựng Danh mục kiểm tra Chất lượng Dữ liệu (Data Quality Checklist) với 5 quy tắc tự động ngăn chặn dữ liệu lỗi.

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Nhận thức sâu sắc về nguyên tắc GIGO (Rác vào rác ra) và tác hại của dữ liệu bẩn đối với quyết định chiến lược.
- Tinh thần cẩn trọng, kỷ luật và tuân thủ các quy tắc mô hình hóa chuẩn mực.

---

## 📋 2. NỘI DUNG VÀ HỌC LIỆU TRỌNG TÂM

### Các Bài Học Thuộc Buổi Học:
- **Lesson 1: Cấu trúc dữ liệu kinh doanh**
- **Lesson 2: Dimension, Measure và Grain**
- **Lesson 3: Chất lượng dữ liệu**

### Chuẩn Bị Của Giảng Viên:
- Slide bài giảng điện tử `BI301_S04_Slide.md` chuẩn thời lượng 120 phút.
- LMS PTIT: Kích hoạt đề thi `BI301_S04_Entrance_Quiz.xlsx` (10 câu) và `BI301_S04_Exit_Quiz.xlsx` (10 câu).
- Tệp đề bài thực hành `BI301_S04_Practical_Lab.md` kèm bộ dữ liệu đơn hàng Coolmate.

### Chuẩn Bị Của Sinh Viên:
- Đọc kỹ trước bài đọc học thuật: `BI301_S04_L01_Reading.md`, `BI301_S04_L02_Reading.md`, `BI301_S04_L03_Reading.md`.
- Hoàn thành bài tự luận: `BI301_S04_L01_Essay.md`, `BI301_S04_L02_Essay.md`, `BI301_S04_L03_Essay.md`.
- Máy tính xách tay cá nhân sẵn sàng công cụ thiết kế mô hình hoặc bảng tính.

---

## ⏱️ 3. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Khảo sát kiến thức đầu giờ (10 câu Entrance Quiz), dẫn nhập tình huống dữ liệu đa kênh Coolmate. | Kết quả Entrance Quiz trên LMS, sự tập trung của sinh viên. |
| **Giai đoạn 2: Khám phá lý thuyết & Phân tích giải pháp** | 40 phút *(15 - 55)* | Giảng dạy Dimensional Modeling, Star Schema, xác định Grain, phân loại 3 loại Measure và 6 chiều chất lượng DAMA. | Sinh viên nắm vững bản chất kiến trúc dữ liệu và quy chuẩn thiết kế. |
| **Giai đoạn 3: Hướng dẫn công cụ & Thị phạm kỹ thuật** | 30 phút *(55 - 85)* | Live Demo thiết kế Star Schema trên công cụ trực quan: Nối quan hệ 1-Nhiều giữa Fact và Dimensions, xử lý phân bổ Grain. | Mẫu thiết kế Star Schema chuẩn mực làm tài liệu đối chiếu. |
| **Giai đoạn 4: Thực hành tại lớp (Practical Lab)** | 25 phút *(85 - 110)* | Sinh viên thực hành phân tích bộ dữ liệu mẫu Coolmate, xác định Grain, phát hiện lỗi dữ liệu và lập DQ Checklist. | Bản báo cáo thực hành `BI301_S04_Practical_Lab.md` nộp lên hệ thống. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá đầu ra qua Exit Quiz (10 câu), tổng kết quy tắc 1-10-100 và giao nhiệm vụ BTVN `BI301_S04_Homework.md`. | Kết quả điểm số Exit Quiz, tiếp nhận nhiệm vụ BTVN. |

---

## 📊 4. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Kích hoạt Entrance Quiz. Nêu bài toán thực tế Coolmate: Bán hàng trên Website, Shopee, TikTok Shop nhưng số liệu doanh thu mâu thuẫn. | Làm Entrance Quiz trên LMS. Thảo luận nhanh về nguyên nhân mâu thuẫn dữ liệu đa kênh. | LMS PTIT, Slide bài giảng. |
| **40 Phút** *(15 - 55)* | Khám phá Lý thuyết | Thuyết giảng về Fact vs Dimension, tại sao Star Schema tối ưu cho BI, phân biệt Additive vs Non-additive measures, 6 tiêu chuẩn DAMA. | Lắng nghe, ghi chép, trả lời câu hỏi phân biệt loại Measure (tại sao tồn kho không cộng dồn theo thời gian). | Slide `BI301_S04_Slide.md`, Socratic Questioning. |
| **30 Phút** *(55 - 85)* | Thị phạm Công cụ | Live Demo trên màn hình: Tạo Fact Table cấp độ Line-item, tạo 4 bảng Dim (Date, Customer, Product, Channel), viết công thức phân bổ voucher. | Thực hành thao tác đồng thời trên phần mềm vẽ sơ đồ dữ liệu hoặc Excel Data Model. | Diagrams.net / Power BI Model View. |
| **25 Phút** *(85 - 110)* | Thực hành Practical Lab | Giao đề bài `BI301_S04_Practical_Lab.md`. Quan sát sinh viên kiểm tra lỗi dữ liệu (Missing, Invalid, Duplicate) và thiết kế DQ Checklist. | Phân tích tập dữ liệu mẫu 20 dòng của Coolmate, xác định Grain và hoàn thiện bảng kiểm tra chất lượng. | Tệp đề bài Practical Lab, Máy tính cá nhân. |
| **10 Phút** *(110 - 120)* | Tổng kết & Exit Quiz | Kích hoạt Exit Quiz (10 câu). Đúc kết thông điệp cốt lõi: "Grain sai thì vạn dặm sai; Dữ liệu rác thì quyết định rác". Giao BTVN. | Hoàn thành Exit Quiz trên LMS, ghi nhận deadline nộp BTVN `BI301_S04_Homework.md`. | LMS PTIT, Đề BTVN. |

---

## 🔍 5. HƯỚNG DẪN THỊ PHẠM KỸ THUẬT (LIVE DEMO GUIDE)

1. **Bước 1 (10 phút) - Xác định Grain và Phân biệt Fact vs Dimension**:
   - Trình chiếu bảng bán hàng đa kênh thô của Coolmate. Hướng dẫn sinh viên xác định Grain: Mỗi dòng là một mặt hàng trong đơn (`Order_Line_Item`).
   - Tách các cột mô tả sang các bảng Dim: `Dim_Product`, `Dim_Customer`, `Dim_Channel`, `Dim_Date`.
2. **Bước 2 (10 phút) - Phân loại 3 loại Measure và Viết DAX/Measure logic**:
   - Additive: `SUM(Quantity)`, `SUM(Gross_Sales)`.
   - Semi-additive: Tồn kho cuối kỳ `CALCULATE(SUM(Inventory), LASTDATE(Dim_Date[Date]))`.
   - Non-additive: Tỷ lệ lợi nhuận gộp `DIVIDE(SUM(Gross_Profit), SUM(Net_Sales))`.
3. **Bước 3 (10 phút) - Thiết lập 5 quy tắc Data Quality tự động**:
   - Viết các biểu thức kiểm tra: Kiểm tra Uniqueness của mã đơn hàng; Kiểm tra Validity `Net_Sales >= 0`; Kiểm tra Completeness `City NOT NULL`.

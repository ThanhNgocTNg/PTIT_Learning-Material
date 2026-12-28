# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S01 - TỔNG QUAN VỀ BUSINESS INTELLIGENCE</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Doanh nghiệp Case Study: <strong>Grab Việt Nam</strong> | Công cụ cốt lõi: <strong>Tháp DIKW, Khung Gartner 4 cấp độ phân tích, Mô hình Kiến trúc BI & Quy trình ETL/ELT</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Tái hiện chính xác định nghĩa Business Intelligence (BI) và vai trò chiến lược của dữ liệu trong quản trị doanh nghiệp số hiện đại.
- Phân biệt rõ ràng 4 tầng trong Tháp nhận thức DIKW (Data - Information - Knowledge - Wisdom) và phân biệt hệ thống giao dịch OLTP với hệ thống phân tích BI/OLAP.
- Giải thích nguyên lý vận hành của quy trình BI 4 bước chuẩn mực và sự chuyển dịch công nghệ từ ETL sang ELT trên nền tảng Cloud Data Warehouse.

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Bóc tách một tập dữ liệu vận hành thô thành các chỉ số thông tin có cấu trúc, gắn ngữ cảnh và định hướng phân tích.
- Phác thảo sơ đồ kiến trúc luồng dữ liệu (Data Pipeline) từ các hệ thống tác nghiệp nguồn (POS, CRM, App) đến Kho dữ liệu tập trung (Data Warehouse) và Dashboard điều hành.
- Phân loại chính xác các nhu cầu phân tích vào 4 cấp độ của Gartner (Descriptive, Diagnostic, Predictive, Prescriptive).

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Hình thành tư duy quản trị dựa trên dữ liệu thực chứng (Data-driven mindset), loại bỏ thói quen phán đoán cảm tính chủ quan.
- Tinh thần trách nhiệm và ý thức nghiêm cẩn về tính toàn vẹn và chất lượng dữ liệu trong doanh nghiệp.

---

## 📋 2. NỘI DUNG VÀ HỌC LIỆU TRỌNG TÂM

### Các Bài Học Thuộc Buổi Học:
- **Lesson 1: Từ dữ liệu đến quyết định kinh doanh**
- **Lesson 2: Business Intelligence trong doanh nghiệp**
- **Lesson 3: Quy trình Business Intelligence**

### Chuẩn Bị Của Giảng Viên:
- Slide bài giảng điện tử `BI301_S01_Slide.md` chuẩn thời lượng 120 phút.
- Hệ thống LMS PTIT: Kích hoạt đề thi `BI301_S01_Entrance_Quiz.xlsx` (10 câu) và `BI301_S01_Exit_Quiz.xlsx` (10 câu).
- Tệp đề bài thực hành `BI301_S01_Practical_Lab.md` kèm bộ dữ liệu giao dịch mẫu của Grab Việt Nam.

### Chuẩn Bị Của Sinh Viên:
- Đọc kỹ trước bài đọc học thuật: `BI301_S01_L01_Reading.md`, `BI301_S01_L02_Reading.md`, `BI301_S01_L03_Reading.md`.
- Hoàn thành bài tự luận rèn luyện: `BI301_S01_L01_Essay.md`, `BI301_S01_L02_Essay.md`, `BI301_S01_L03_Essay.md` trước giờ lên lớp.
- Máy tính xách tay cá nhân cài sẵn phần mềm bảng tính Excel hoặc tài khoản Google Sheets.

---

## ⏱️ 3. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Kích hoạt tư duy, khảo sát kiến thức đầu giờ qua 10 câu Entrance Quiz, dẫn nhập Case Study Grab Việt Nam. | Kết quả Entrance Quiz trên LMS, tâm thế sẵn sàng của sinh viên. |
| **Giai đoạn 2: Khám phá lý thuyết & Phân tích giải pháp** | 40 phút *(15 - 55)* | Giảng giải bản chất Tháp DIKW, phân biệt OLTP vs BI, 4 cấp độ Gartner và quy trình BI 4 bước chuẩn mực. | Bản ghi chép kiến thức cốt lõi, sự thấu hiểu bản chất mô hình. |
| **Giai đoạn 3: Hướng dẫn công cụ & Thị phạm kỹ thuật** | 30 phút *(55 - 85)* | Giảng viên thị phạm trực tiếp (Live Demo) quy trình bóc tách một log dữ liệu thô của Grab thành thông tin và kiến trúc Data Pipeline. | Sinh viên nắm vững cách tổ chức dữ liệu thô và nhận diện các tầng DIKW. |
| **Giai đoạn 4: Thực hành tại lớp (Practical Lab)** | 25 phút *(85 - 110)* | Sinh viên thực hành phân loại tập dữ liệu giao dịch cuốc xe, xác định hiện tượng và đề xuất luồng BI. | Sản phẩm bài tập `BI301_S01_Practical_Lab.md` hoàn thành tại lớp. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá chuẩn đầu ra qua Exit Quiz (10 câu), đúc kết 3 thông điệp cốt lõi và giao nhiệm vụ BTVN. | Điểm số Exit Quiz trên LMS, xác nhận nhiệm vụ BTVN. |

---

## 📊 4. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Mở cổng Entrance Quiz (10 câu, 7 phút). Phân tích nhanh 2 câu sai phổ biến. Nêu bài toán thực tế Grab: 'Tại sao khách hàng hủy cuốc xe giờ cao điểm?'. | Làm Entrance Quiz trên LMS. Lắng nghe giải thích và thảo luận nhanh về bài toán cung cầu Grab. | LMS PTIT, Slide bài giảng, Phương pháp vấn đáp gợi mở. |
| **40 Phút** *(15 - 55)* | Khám phá Lý thuyết | Thuyết giảng tương tác về Tháp DIKW, phân biệt OLTP vs BI (tại sao không truy vấn trực tiếp trên OLTP), quy trình ETL vs ELT. Mổ xẻ Case Study Grab. | Theo dõi slide, ghi chép có cấu trúc, trả lời câu hỏi chất vấn Socratic của giảng viên. | Slide `BI301_S01_Slide.md`, Socratic questioning. |
| **30 Phút** *(55 - 85)* | Thị phạm Công cụ | Live Demo trích xuất log đơn hàng Grab, chuyển đổi từ Data -> Information -> Finding -> Insight. Hướng dẫn thiết lập luồng chuyển hóa dữ liệu. | Quan sát màn hình máy chiếu, thao tác đồng thời trên file dữ liệu mẫu cá nhân. | Bảng tính Excel / Google Sheets, Sơ đồ luồng dữ liệu. |
| **25 Phút** *(85 - 110)* | Thực hành Practical Lab | Giao đề bài `BI301_S01_Practical_Lab.md`. Quan sát, hướng dẫn sinh viên gặp khó khăn logic, chấm điểm nhanh một số bài tiêu biểu. | Bóc tách 10 dòng giao dịch thô, phân loại 4 tầng DIKW và phác thảo kiến trúc luồng dữ liệu giải pháp. | Tệp đề bài Practical Lab, máy tính cá nhân. |
| **10 Phút** *(110 - 120)* | Tổng kết & Exit Quiz | Kích hoạt bài thi Exit Quiz (10 câu, 6 phút). Tổng kết 3 quy tắc vàng: Business-first, Single Source of Truth, Actionable Insight. Hướng dẫn BTVN. | Hoàn thành Exit Quiz trên LMS, ghi nhận phản hồi và lưu hạn nộp BTVN `BI301_S01_Homework.md`. | LMS PTIT, Tệp `BI301_S01_Homework.md`. |

---

## 🔍 5. HƯỚNG DẪN THỊ PHẠM KỸ THUẬT (LIVE DEMO GUIDE)

1. **Bước 1 (10 phút) - Bóc tách tầng DIKW trên dữ liệu Grab**: Giảng viên mở file log thô chứa 1.000 dòng sự kiện đặt xe của Grab:
   - Chỉ ra dòng dữ liệu thô: `RIDE_10482 | 2024-09-15 18:32 | Q1_HCM | DRIVER_UNAVAILABLE | 45000`.
   - Chuyển thành Information: Pivot doanh thu và số lượng đơn bị hủy theo Quận và Khung giờ, chỉ ra tỷ lệ hủy cuốc tại Quận 1 giờ tan tầm lên tới 34%.
2. **Bước 2 (10 phút) - Xác định Cấp độ Phân tích Gartner**:
   - Descriptive: Doanh thu cuốc xe giảm 15% tại Quận 1.
   - Diagnostic: Khoan sâu dữ liệu thấy số lượng tài xế bật ứng dụng giảm 40% do mưa lớn gây ngập đường Nguyễn Hữu Cảnh.
3. **Bước 3 (10 phút) - Thị phạm Luồng kiến trúc dữ liệu (Data Pipeline)**:
   - Mô phỏng luồng di chuyển của dữ liệu từ ứng dụng tài xế/khách hàng qua Event Stream (Kafka) đổ về Data Lakehouse và tổng hợp lên Dashboard điều hành thời gian thực.

---

## 🛠️ 6. TRỌNG TÂM THỰC HÀNH TẠI LỚP (PRACTICAL LAB FOCUS)

- Sinh viên mở tệp `BI301_S01_Practical_Lab.md` và giải quyết tình huống Grab Việt Nam gặp khủng hoảng tỷ lệ hủy chuyến tăng cao.
- Nhiệm vụ trọng tâm: Phân loại dữ liệu thô vào bảng ma trận DIKW, chỉ ra điểm khác biệt giữa giải pháp triệu chứng (giảm giá) và giải pháp căn nguyên (điều phối giá động).

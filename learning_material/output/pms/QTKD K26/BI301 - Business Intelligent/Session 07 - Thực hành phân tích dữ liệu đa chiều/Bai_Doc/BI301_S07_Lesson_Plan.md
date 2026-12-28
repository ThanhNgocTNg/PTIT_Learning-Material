# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S07 - THỰC HÀNH PHÂN TÍCH DỮ LIỆU ĐA CHIỀU</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Hình thức: <strong>Phiên thực hành chuyên sâu (Practical Session)</strong> | Doanh nghiệp Case Study: <strong>FPT Shop / F.Studio</strong> | Sản phẩm cốt lõi: <strong>Báo Cáo Phân Tích Đa Chiều Toàn Diện (Trend, Growth, Variance, Ranking, Contribution)</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Vận dụng thành thục 6 phương pháp phân tích kinh doanh cơ bản vào một bộ dữ liệu bán lẻ thực chiến.
- Hiểu rõ cơ chế kết hợp đồng thời nhiều chiều phân tích (Sản phẩm x Khu vực x Kênh phân phối x Thời gian) để cô lập biến động.
- Nắm vững các tiêu chuẩn trực quan hóa báo cáo phân tích theo chuẩn Tufte (tối ưu hóa tỷ lệ Data-Ink).

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Sử dụng thành thạo Excel nâng cao: Pivot Table, Calculated Items, Calculated Fields, Slicers, Timeline và Biểu đồ phối hợp.
- Tính toán đầy đủ ma trận các chỉ số: Doanh thu thực tế, Doanh thu kế hoạch, Variance tuyệt đối, Variance tương đối, Tăng trưởng YoY và Tỷ trọng đóng góp %.
- Viết báo cáo tóm tắt phát hiện (Key Findings Brief) sắc bén, chỉ ra nguyên nhân biến động và nhóm sản phẩm kéo lùi tăng trưởng.

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Tác phong chuyên nghiệp, chuẩn xác về số liệu và tính logic trong lập luận kinh doanh.
- Tinh thần làm việc tập trung, kỷ luật trong việc hoàn thành toàn diện các yêu cầu báo cáo đúng thời hạn.

---

## ⏱️ 2. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Khảo sát kiến thức nền tảng (10 câu Entrance Quiz), phổ biến đề bài phân tích dữ liệu bán lẻ FPT Shop. | Điểm số Entrance Quiz trên LMS, sinh viên tải dữ liệu thực hành. |
| **Giai đoạn 2: Hướng dẫn kỹ thuật phân tích ma trận** | 25 phút *(15 - 40)* | Hướng dẫn cấu trúc báo cáo 5 chiều, các công thức Calculated Field và cách thiết lập Slicers liên kết nhiều Pivot Table. | Sinh viên nắm vững các bước triển khai kỹ thuật và Rubric đánh giá. |
| **Giai đoạn 3: Thực hành tại lớp phần 1 (Xử lý Pivot & Chỉ số)** | 35 phút *(40 - 75)* | Sinh viên trực tiếp thao tác tạo các bảng Pivot Table phân tích Trend, Growth YoY, Ranking Top/Bottom và Contribution %. | Các bảng Pivot phân tích hoàn thiện trên file Excel cá nhân. |
| **Giai đoạn 4: Thực hành tại lớp phần 2 (Biểu đồ & Findings Brief)** | 35 phút *(75 - 110)* | Sinh viên vẽ biểu đồ kết hợp (Combo Chart, Waterfall Chart, Treemap) và soạn thảo bản báo cáo tóm tắt Findings nộp lên LMS. | Báo cáo phân tích hoàn chỉnh kèm file Excel dữ liệu tính toán. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá đầu ra qua Exit Quiz (10 câu), nhận xét nhanh bài làm, giao bài tập về nhà `BI301_S07_Homework.md`. | Kết quả Exit Quiz trên LMS, ghi nhận nhiệm vụ BTVN. |

---

## 📊 3. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Mở cổng Entrance Quiz. Giới thiệu đề bài: Phân tích 5.000 dòng giao dịch bán lẻ công nghệ quý 3 của FPT Shop để báo cáo HĐQT. | Hoàn thành Entrance Quiz trên LMS. Tải và giải nén bộ dữ liệu thực hành. | LMS PTIT, Slide `BI301_S07_Slide.md`. |
| **25 Phút** *(15 - 40)* | Hướng dẫn Kỹ thuật | Hướng dẫn tạo Calculated Field trong Pivot Table: `= ('Doanh thu thực tế' - 'Mục tiêu') / 'Mục tiêu'`. Hướng dẫn thiết lập Report Connections cho Slicer. | Quan sát màn hình giảng viên, thực hành mô phỏng các công thức tính toán trên máy cá nhân. | Máy chiếu, Microsoft Excel. |
| **35 Phút** *(40 - 75)* | Thực hành Phần 1 | Quan sát, hỗ trợ kỹ thuật từng bàn. Nhắc nhở sinh viên định dạng đúng số tiền tệ và phần trăm (1 chữ số thập phân). | Xây dựng 4 bảng Pivot Table: Bảng Trend theo tháng, Bảng Ranking theo chi nhánh, Bảng Phân rã Variance theo ngành hàng. | Phần mềm Excel, Tệp đề bài `BI301_S07_Practical_Lab.md`. |
| **35 Phút** *(75 - 110)* | Thực hành Phần 2 | Kiểm tra tính chính xác của các biểu đồ và hướng dẫn cấu trúc văn phong viết Key Findings súc tích, chuyên nghiệp. | Thiết kế biểu đồ trực quan, viết bản tóm tắt 3-5 phát hiện kinh doanh đắt giá và nộp bài lên LMS. | Excel, Word / Google Docs, LMS PTIT. |
| **10 Phút** *(110 - 120)* | Tổng kết & Đánh giá | Mở cổng Exit Quiz (10 câu). Trình chiếu 1 bảng phân tích chuẩn mực để đối sánh. Giao nhiệm vụ BTVN. | Hoàn thành Exit Quiz trên LMS. Lắng nghe nhận xét rút kinh nghiệm, ghi nhận deadline nộp BTVN. | LMS PTIT, Đề `BI301_S07_Homework.md`. |

---

## 🛠️ 4. TRỌNG TÂM ĐẦU RA THỰC HÀNH TẠI LỚP (PRACTICAL LAB FOCUS)

- Sản phẩm bắt buộc: Hoàn thành tệp bài nộp `BI301_S07_Practical_Lab.md` gồm:
  1. Bảng phân tích đa chiều hoàn chỉnh với đầy đủ các cột: Actual, Budget, Absolute Variance, Percentage Variance, YoY Growth %, Contribution %.
  2. Biểu đồ Waterfall bóc tách chênh lệch doanh thu và Biểu đồ Thanh ngang Ranking Top/Bottom cửa hàng.
  3. Bản tổng hợp 5 Findings kinh doanh có giá trị hành động cao cho ban giám đốc FPT Shop.

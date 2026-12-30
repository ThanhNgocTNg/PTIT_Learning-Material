# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S09 - THỰC HÀNH PHÂN TÍCH NGUYÊN NHÂN BIẾN ĐỘNG KPI</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Hình thức: <strong>Phiên thực hành chuyên sâu (Practical Session)</strong> | Doanh nghiệp Case Study: <strong>ShopeeFood</strong> | Sản phẩm cốt lõi: <strong>Analysis Tree -> Findings -> Hypotheses -> Business Intervention Plan</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Vận dụng tích hợp phương pháp phân rã Cây chỉ số (Analysis Tree), kỹ thuật chẩn đoán nguyên nhân và kiểm định giả thuyết vào bài toán thực tế.
- Thấu hiểu mối liên kết chặt chẽ từ một biến động KPI bề mặt đến chuỗi giả thuyết kinh doanh có thể kiểm chứng được bằng dữ liệu.
- Nắm vững các tiêu chuẩn thiết kế thử nghiệm A/B Testing có ý nghĩa thống kê (p-value, confidence interval).

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Dựng Cây phân tích nguyên nhân (Analysis Tree) đa tầng bóc tách sự sụt giảm của một KPI cốt lõi thành các driver vi mô.
- Lập bảng Ma trận RCA tổng hợp các phát hiện (Findings) định lượng, loại bỏ các tương quan giả tạo.
- Soạn thảo đề xuất kế hoạch can thiệp kinh doanh (Business Intervention Plan) kèm thiết kế thử nghiệm A/B Testing cụ thể.

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Tinh thần nghiêm cẩn, khoa học và cầu thị trong việc tìm kiếm nguyên nhân gốc rễ.
- Thói quen đề xuất giải pháp luôn đi kèm phương án đo lường và kiểm soát rủi ro bằng dữ liệu.

---

## ⏱️ 2. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Khảo sát kiến thức nền tảng (10 câu Entrance Quiz), tiếp nhận hồ sơ sự cố KPI biến động của ShopeeFood. | Điểm số Entrance Quiz trên LMS, sinh viên nắm vững bài toán thực hành. |
| **Giai đoạn 2: Hướng dẫn quy trình dựng Analysis Tree** | 25 phút *(15 - 40)* | Hướng dẫn cách kết nối Cây KPI với chuỗi giả thuyết nguyên nhân (Analysis Tree to Hypotheses Framework). | Sinh viên hiểu rõ các bước triển khai và Rubric đánh giá. |
| **Giai đoạn 3: Thực hành tại lớp phần 1 (Dựng Analysis Tree)** | 35 phút *(40 - 75)* | Sinh viên trực tiếp phân tích tập dữ liệu sự cố, bóc tách các driver và dựng sơ đồ Analysis Tree trên Draw.io. | Sơ đồ Analysis Tree hoàn chỉnh với các nhánh nguyên nhân logic. |
| **Giai đoạn 4: Thực hành tại lớp phần 2 (RCA & Kế hoạch A/B)** | 35 phút *(75 - 110)* | Sinh viên hoàn thiện Ma trận RCA, viết 3 giả thuyết kinh doanh và thiết kế kế hoạch thử nghiệm A/B Testing. | File báo cáo thực hành hoàn chỉnh nộp lên hệ thống LMS. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá đầu ra qua Exit Quiz (10 câu), nhận xét nhanh các bài làm tiêu biểu, giao bài tập về nhà `BI301_S09_Homework.md`. | Kết quả Exit Quiz trên LMS, ghi nhận nhiệm vụ BTVN. |

---

## 📊 3. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Kích hoạt Entrance Quiz. Giới thiệu tình huống: Tỷ lệ hoàn tất đơn hàng (Fulfillment Rate) của ShopeeFood tại khu vực quận Tân Bình giảm từ 96% xuống 81%. | Hoàn thành Entrance Quiz trên LMS. Đọc kỹ dữ liệu báo cáo vận hành. | LMS PTIT, Slide `BI301_S09_Slide.md`. |
| **25 Phút** *(15 - 40)* | Hướng dẫn Kỹ thuật | Trình chiếu mẫu Analysis Tree kết hợp với Ma trận RCA. Hướng dẫn cách lượng hóa mức độ tác động của từng nguyên nhân (Impact Sizing). | Quan sát mẫu chuẩn, ghi chép các tiêu chí bắt buộc trong Rubric. | Máy chiếu, Mẫu Analysis Tree. |
| **35 Phút** *(40 - 75)* | Thực hành Phần 1 | Quan sát các nhóm, hướng dẫn sinh viên đối soát dữ liệu giờ cao điểm và phân loại các nguyên nhân do Đối tác quán ăn vs Tài xế. | Phân tích tập dữ liệu 50 sự cố, vẽ sơ đồ Analysis Tree phân rã Fulfillment Rate thành các nhánh driver cụ thể. | Draw.io, Excel, Tệp `BI301_S09_Practical_Lab.md`. |
| **35 Phút** *(75 - 110)* | Thực hành Phần 2 | Hướng dẫn xây dựng Ma trận RCA đầy đủ 6 cột và thiết kế thử nghiệm A/B Testing có phân chia nhóm Control vs Variant. | Hoàn thiện Ma trận RCA, viết 3 giả thuyết SMART và hoàn tất báo cáo nộp lên hệ thống LMS. | Word / Google Docs, Hệ thống LMS. |
| **10 Phút** *(110 - 120)* | Tổng kết & Đánh giá | Mở cổng Exit Quiz (10 câu). Trình chiếu 1 bài làm tốt để nhận xét đối sánh. Giao nhiệm vụ BTVN. | Làm Exit Quiz trên LMS. Lắng nghe nhận xét rút kinh nghiệm, ghi nhận deadline nộp BTVN. | LMS PTIT, Đề `BI301_S09_Homework.md`. |

---

## 🛠️ 4. TRỌNG TÂM ĐẦU RA THỰC HÀNH TẠI LỚP (PRACTICAL LAB FOCUS)

- Sản phẩm bắt buộc: Hoàn thành tệp bài nộp `BI301_S09_Practical_Lab.md` gồm:
  1. Sơ đồ Analysis Tree bóc tách độ lệch Fulfillment Rate từ 96% xuống 81% (The Gap = -15%).
  2. Bảng Ma trận RCA 6 cột với đầy đủ căn cứ số liệu kiểm chứng và người chịu trách nhiệm.
  3. Bản đề xuất Kế hoạch Thử nghiệm A/B Testing chuẩn hóa gồm tiêu chuẩn chọn mẫu, Primary Metric và Guardrail Metric.

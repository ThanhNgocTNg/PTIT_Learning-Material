# GIÁO ÁN CHI TIẾT (LESSON PLAN) - HỌC PHẦN BI301

<div style="background: linear-gradient(135deg, #1e3a8a, #0284c7); color: #ffffff; padding: 22px 26px; border-radius: 12px; margin-bottom: 25px; box-shadow: 0 4px 10px rgba(0,0,0,0.08);">
  <h2 style="margin: 0 0 8px 0; color: #ffffff; font-size: 1.35em;">📘 KẾ HOẠCH BÀI GIẢNG: BI301_S08 - TƯ DUY PHÂN TÍCH NGUYÊN NHÂN VÀ HIỆU QUẢ KINH DOANH</h2>
  <p style="margin: 0; font-size: 0.95em; opacity: 0.95; line-height: 1.6;">
    Học phần: <strong>BI301 - Business Intelligent</strong> | Chuẩn thời lượng: <strong>120 phút (Chuẩn hóa)</strong> | Doanh nghiệp Case Study: <strong>ShopeeFood</strong> | Công cụ cốt lõi: <strong>Price-Volume Variance, Kỹ thuật 5 Whys, Biểu đồ Xương cá 6M, Ma trận RCA, A/B Testing & Kiểm định Giả thuyết</strong>
  </p>
</div>

---

## 🎯 1. MỤC TIÊU BÀI HỌC (LEARNING OBJECTIVES - KHUNG K-S-A & BLOOM)

Sau khi hoàn thành buổi học, sinh viên đáp ứng đầy đủ các chuẩn đầu ra sau:

### 🧠 Về Kiến Thức (Knowledge - Bloom Level 1 & 2):
- Nắm vững phương pháp phân rã biến động doanh thu thành Hiệu ứng Sản lượng (Volume Variance) và Hiệu ứng Giá (Price Variance).
- Thấu hiểu nguyên lý vận hành của kỹ thuật 5 Whys, Biểu đồ Xương cá Ishikawa (khung 6M) và Ma trận Phân tích Nguyên nhân Gốc rễ (RCA Matrix).
- Phân biệt rõ ràng giữa Mối quan hệ Tương quan (Correlation) và Quan hệ Nhân quả thực chất (Causation); hiểu quy trình kiểm định giả thuyết bằng A/B Testing.

### 🛠️ Về Kỹ Năng (Skills - Bloom Level 3 & 4):
- Bóc tách một nghịch lý kinh doanh (ví dụ: Doanh thu giảm 15% nhưng số lượng đơn hàng chỉ giảm 3%) thành các driver thành phần.
- Xây dựng chuỗi 5 câu hỏi 5 Whys liên hoàn dựa trên dữ liệu thực tế để chạm đến căn nguyên gốc rễ ở cấp độ quy trình/công nghệ.
- Thiết kế một kế hoạch thử nghiệm A/B Testing hoàn chỉnh: Tiêu chuẩn chọn mẫu, chia nhóm ngẫu nhiên, Metric chính, Guardrail Metric và tiêu chí Roll-out.

### 🌟 Về Thái Độ & Tư Duy Hệ Thống (Attitude & Values):
- Tư duy phản biện khoa học, kiên quyết không dừng lại ở việc đổ lỗi cho cá nhân mà tìm kiếm lỗi ở cấp độ hệ thống.
- Thói quen kiểm chứng giả thuyết bằng dữ liệu thực nghiệm trước khi ban hành chính sách quy mô lớn.

---

## 📋 2. NỘI DUNG VÀ HỌC LIỆU TRỌNG TÂM

### Các Bài Học Thuộc Buổi Học:
- **Lesson 1: Phân tích hiệu suất và chênh lệch KPI**
- **Lesson 2: Tư duy tìm nguyên nhân**
- **Lesson 3: Từ số liệu đến giả thuyết kinh doanh**

### Chuẩn Bị Của Giảng Viên:
- Slide bài giảng điện tử `BI301_S08_Slide.md` chuẩn thời lượng 120 phút.
- LMS PTIT: Kích hoạt đề thi `BI301_S08_Entrance_Quiz.xlsx` (10 câu) và `BI301_S08_Exit_Quiz.xlsx` (10 câu).
- Tệp đề bài thực hành `BI301_S08_Practical_Lab.md` kèm bộ dữ liệu giao đồ ăn ShopeeFood.

### Chuẩn Bị Của Sinh Viên:
- Đọc kỹ trước bài đọc học thuật: `BI301_S08_L01_Reading.md`, `BI301_S08_L02_Reading.md`, `BI301_S08_L03_Reading.md`.
- Hoàn thành bài tự luận: `BI301_S08_L01_Essay.md`, `BI301_S08_L02_Essay.md`, `BI301_S08_L03_Essay.md`.
- Máy tính xách tay cá nhân sẵn sàng bảng tính hoặc công cụ vẽ sơ đồ.

---

## ⏱️ 3. PHÂN BỔ TIẾN TRÌNH DẠY HỌC CHUẨN 120 PHÚT

| Giai Đoạn Tiến Trình | Thời Lượng | Mục Tiêu Sư Phạm Trọng Tâm | Sản Phẩm Đầu Ra |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động, Kết nối & Entrance Quiz** | 15 phút *(00 - 15)* | Khảo sát kiến thức nền tảng (10 câu Entrance Quiz), nêu nghịch lý 'Đơn hàng tăng nhưng GMV giảm' của ShopeeFood. | Kết quả Entrance Quiz trên LMS, sự tập trung cao độ của sinh viên. |
| **Giai đoạn 2: Khám phá lý thuyết & Phân tích giải pháp** | 40 phút *(15 - 55)* | Giảng dạy Price-Volume Mix, phương pháp 5 Whys, Biểu đồ Xương cá 6M, Ma trận RCA và nguyên lý thử nghiệm A/B Testing. | Sinh viên nắm vững phương pháp luận chẩn đoán nguyên nhân gốc rễ. |
| **Giai đoạn 3: Hướng dẫn công cụ & Thị phạm kỹ thuật** | 30 phút *(55 - 85)* | Live Demo quy trình dựng chuỗi 5 Whys từ dữ liệu log GPS tài xế ShopeeFood, lập bảng Ma trận RCA và thiết kế A/B Test plan. | Mẫu sơ đồ 5 Whys và Ma trận RCA chuẩn mực làm tài liệu đối chiếu. |
| **Giai đoạn 4: Thực hành tại lớp (Practical Lab)** | 25 phút *(85 - 110)* | Sinh viên thực hành nhóm: Phân rã nguyên nhân sự cố tỷ lệ hủy đơn trưa tăng vọt, lập Ma trận RCA và đề xuất A/B test. | Bản báo cáo thực hành `BI301_S08_Practical_Lab.md` nộp lên LMS. |
| **Giai đoạn 5: Tổng kết bài học, Exit Quiz & Giao BTVN** | 10 phút *(110 - 120)* | Đánh giá đầu ra qua Exit Quiz (10 câu), tổng kết thông điệp "Tìm nguyên nhân ở quy trình, kiểm chứng bằng A/B test". Giao BTVN. | Điểm số Exit Quiz trên LMS, tiếp nhận nhiệm vụ BTVN `BI301_S08_Homework.md`. |

---

## 📊 4. MA TRẬN HOẠT ĐỘNG DẠY VÀ HỌC CHI TIẾT

| Thời Lượng | Hoạt Động | Nhiệm Vụ Giảng Viên | Nhiệm Vụ Sinh Viên | Công Cụ & Phương Pháp |
| :--- | :--- | :--- | :--- | :--- |
| **15 Phút** *(00 - 15)* | Khởi động & Khảo sát | Kích hoạt Entrance Quiz. Nêu câu hỏi hóc búa: 'Tại sao khách hàng đặt đồ ăn vẫn nhiều nhưng công ty lại mất doanh thu?'. | Làm Entrance Quiz trên LMS. Thảo luận nhanh cặp đôi về vai trò của chỉ số AOV. | LMS PTIT, Slide bài giảng. |
| **40 Phút** *(15 - 55)* | Khám phá Lý thuyết | Thuyết giảng về Volume Variance vs Price Variance, tại sao doanh thu tăng nhưng lợi nhuận giảm do lạm dụng voucher, 5 Whys, RCA Matrix, p-value trong A/B Testing. | Theo dõi slide, tương tác trả lời câu hỏi phân biệt Tương quan ảo vs Nhân quả thực chất. | Slide `BI301_S08_Slide.md`, Socratic Questioning. |
| **30 Phút** *(55 - 85)* | Thị phạm Công cụ | Live Demo bóc tách log sự cố hủy đơn của ShopeeFood: Đi từ thời gian giao trễ -> tài xế chờ lâu -> bếp quá tải -> thuật toán gán đơn tự động. Dựng Ma trận RCA. | Quan sát màn hình máy chiếu, ghi chép cấu trúc 5 bước hỏi-đáp liên hoàn. | Draw.io / Excel, Máy chiếu. |
| **25 Phút** *(85 - 110)* | Thực hành Practical Lab | Giao đề bài `BI301_S08_Practical_Lab.md`. Quan sát các nhóm, hướng dẫn sinh viên không dừng lại ở câu trả lời 'do nhân viên thiếu trách nhiệm'. | Hoàn thiện chuỗi 5 Whys, lập bảng Ma trận RCA 6 cột và phác thảo đề xuất thử nghiệm A/B Testing. | Tệp đề bài Practical Lab, Máy tính cá nhân. |
| **10 Phút** *(110 - 120)* | Tổng kết & Exit Quiz | Kích hoạt Exit Quiz (10 câu). Nhận xét nhanh: Khen ngợi nhóm tìm ra lỗi thuật toán điều phối. Giao bài tập về nhà. | Hoàn thành Exit Quiz trên LMS, ghi nhận deadline nộp BTVN `BI301_S08_Homework.md`. | LMS PTIT, Đề BTVN. |

---

## 🔍 5. HƯỚNG DẪN THỊ PHẠM KỸ THUẬT (LIVE DEMO GUIDE)

1. **Bước 1 (10 phút) - Tính toán Price-Volume Variance trên Excel**:
   - `Volume Variance = (Actual_Orders - Target_Orders) * Target_AOV`.
   - `Price Variance = (Actual_AOV - Target_AOV) * Actual_Orders`.
   - Chứng minh số tiền thâm hụt 14% GMV hoàn toàn do Price Variance âm vì khách tách đơn săn freeship.
2. **Bước 2 (10 phút) - Thị phạm chuỗi 5 Whys tìm nguyên nhân hủy đơn**:
   - Why 1: Khách chờ quá 45 phút.
   - Why 2: Tài xế đứng chờ tại quán 28 phút.
   - Why 3: Bếp nhà hàng quá tải giờ trưa.
   - Why 4: Ứng dụng Merchant tự động nhận đơn (Auto-accept) không giới hạn tải.
   - Why 5: Thuật toán điều phối thiếu tính năng dự báo thời gian nấu (Prep-time Estimation).
3. **Bước 3 (10 phút) - Thiết lập Kế hoạch A/B Testing kiểm chứng**:
   - Thiết lập Control Group (gán tài xế như cũ) vs Variant Group (chỉ gọi tài xế khi bếp còn 5 phút nấu).
   - Đo lường Primary Metric (Tỷ lệ hủy đơn) và Guardrail Metric (Điểm đánh giá tài xế).

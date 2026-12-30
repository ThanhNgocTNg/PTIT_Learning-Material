# Phiếu trình bày bài làm Session 10: Thực hành cuối môn — Dự án AI Chatbot Chuyên biệt cho Hệ sinh thái Tập đoàn giả định VinaHorizon Group (Final Capstone)

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 10 — Thực hành cuối môn (Buổi Thực hành)
- **Doanh nghiệp tình huống:** Tập đoàn giả định VinaHorizon Group (VinaHorizon Group – Hệ sinh thái Tiêu dùng & Bán lẻ HorizonFoods, FreshMart, TeaHouse)
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Công cụ thực hành sử dụng:** Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S10_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Docs chứa Instructions và Knowledge Base Capstone (Chế độ Viewer):**
  `https://docs.google.com/document/d/............................................................`
- **Đường dẫn tệp Google Sheets đối soát Benchmark và 20 Test Cases (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã phân tích đối soát chỉ số Benchmark Tập đoàn giả định VinaHorizon Group trên Google Sheets.
- [ ] Đã hoàn thiện bộ Instructions 4 khối và tệp Knowledge Base trên Google Docs.
- [ ] Đã khởi tạo thành công Capstone Gem trên `Gem manager` và liên kết dữ liệu.
- [ ] Đã thực thi đủ 20 Test Cases, đối sánh chuẩn mực và xây dựng kịch bản Demo trực tiếp.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Chặng 1: Phân tích Benchmark Tập đoàn giả định VinaHorizon Group và Đặc tả giải pháp (2.0 điểm)
- **Đơn vị thành viên được lựa chọn:** ...............................................................................................
- **Chỉ số Benchmark đối soát từ `vinahorizon_capstone_chatbot_benchmark.csv` (160 bản ghi):**
  - Điểm `UAT_Rubric_Score_10` trung bình: ........../10 (Chuẩn Tập đoàn: ≥ 8,8)
  - Tổng số ca `Hallucination_Count`: ...... ca (Chuẩn Tập đoàn: ≤ 2 ca/đơn vị)
  - Tỷ lệ trạng thái `PASS`: ..........% (Chuẩn Tập đoàn: ≥ 90%)
- **Tuyên ngôn giá trị và 3 bài toán nghiệp vụ trọng tâm của Capstone Gem:**
  1. ....................................................................................................................................
  2. ....................................................................................................................................
  3. ....................................................................................................................................

### Chặng 2: Cấu hình Capstone Gem trên hệ thống và Cấu trúc Knowledge Base (2.5 điểm)
- **Tên Gem chính thức (`Name`):** VinaHorizon Capstone - Trợ Lý Chuyên Biệt [Tên Đơn Vị]
- **Tệp Knowledge Base sạch đã nạp:** `VinaHorizon_[DonVi]_KB_Final.md` (Dung lượng: ...... KB)
- **Các nguyên tắc rào chắn an toàn thông tin thiết lập trong Khối 4 của Instructions:**
  ...................................................................................................................................
  ...................................................................................................................................

### Chặng 3: Kết quả thực thi 20 Test Cases và Đối sánh chuẩn Benchmark (3.0 điểm)
<div class="overflow-x-auto">

| Chiều kiểm định | Số ca thực thi | Điểm chính xác TB | Số ca ảo giác | Tỷ lệ PASS (%) | Đối sánh Benchmark |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Độ chính xác chính sách** | 6 ca | ...../10 | . ca | .....% | Vượt / Chưa đạt |
| **Xử lý điều kiện biên** | 4 ca | ...../10 | . ca | .....% | Vượt / Chưa đạt |
| **Tình huống đối kháng gài bẫy** | 4 ca | ...../10 | . ca | .....% | Vượt / Chưa đạt |
| **Từ chối ngoài phạm vi** | 3 ca | ...../10 | . ca | .....% | Vượt / Chưa đạt |
| **Tính nhất quán định dạng** | 3 ca | ...../10 | . ca | .....% | Vượt / Chưa đạt |
| **TỔNG HỢP TOÀN DỰ ÁN** | **20 ca** | **...../10** | **. ca** | **.....%** | **VƯỢT CHUẨN** |

</div>

### Chặng 4: Kịch bản Demo trực tiếp và Lộ trình triển khai thực tế (2.5 điểm)
- **Kịch bản Demo trực tiếp (3 tình huống thuyết trình trước Hội đồng):**
  1. *Tình huống 1 (Truy vấn tiêu chuẩn):* .................................................................................................
  2. *Tình huống 2 (Xử lý điều kiện biên phức tạp):* .......................................................................................
  3. *Tình huống 3 (Kháng cự câu hỏi bẫy đối kháng):* ....................................................................................
- **Đánh giá các giới hạn công nghệ cần lưu ý:**
  ...................................................................................................................................
- **Lộ trình 3 giai đoạn mở rộng triển khai tại Tập đoàn giả định VinaHorizon Group:**
  - *Giai đoạn 1 (Thử nghiệm):* ............................................................................................................
  - *Giai đoạn 2 (Chuẩn hóa quy trình):* ...............................................................................................
  - *Giai đoạn 3 (Tích hợp toàn diện):* ................................................................................................

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

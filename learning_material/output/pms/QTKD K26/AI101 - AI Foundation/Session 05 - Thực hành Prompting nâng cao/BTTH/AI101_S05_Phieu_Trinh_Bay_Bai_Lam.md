# Phiếu trình bày bài làm Session 05: Thực hành Prompting nâng cao — Phân rã Bài toán Ra mắt Sản phẩm và Đóng gói Chuỗi Câu lệnh Tái sử dụng tại NutriPure

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 05 — Thực hành Prompting nâng cao (Buổi Thực hành chuyên sâu)
- **Doanh nghiệp tình huống:** Công ty Dinh dưỡng giả định NutriPure
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S05_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Sheets thực hành 3 tab (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`
- **Đường dẫn tệp Google Docs lưu chuỗi 4 bước Prompt Chaining (Chế độ Viewer):**
  `https://docs.google.com/document/d/............................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã tính toán chính xác chỉ số đối soát ngân sách và tỷ lệ hoàn thành KPI vùng trên Google Sheets trước khi chạy chuỗi câu lệnh.
- [ ] Đã sử dụng thẻ bàn giao `<ket_qua_chot_buoc_N>` giữa các bước và mở phiên `+ New chat` độc lập cho Bước 4 kiểm chứng pháp quy.
- [ ] Đã kiểm tra `Ctrl + F` đảm bảo không sót dữ liệu cứng trong bộ mẫu tham số hóa và thử nghiệm thành công trên nhãn hàng thứ hai.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Đối soát danh mục chiến dịch, KPI vùng & Sơ đồ phân rã 4 bước (2.0 điểm)
- **Chỉ số đối soát từ Google Sheets:**
  - Tổng & Trung bình `Draft_Budget_Mil_VND`: ............. triệu VNĐ / ...... triệu VNĐ.
  - Điểm `Fact_Check_Score_10` TB nhóm `San_Sang_Tai_Su_Dung`: ...... | Nhóm `Can_Bo_Sung_Rang_Buoc`: ......
  - Vùng bán hàng cần ưu tiên cải thiện độ phủ từ `nutripure_survey_kpi_and_horeca.csv`: .......................................
- **Sơ đồ phân rã 4 bước cho chiến dịch đã chọn (`Brief_ID`: `NTP_BR_...`):**
  - *Bước 1 (Input -> Output):* ..........................................................................................................
  - *Bước 2 (Input -> Output):* ..........................................................................................................
  - *Bước 3 (Input -> Output):* ..........................................................................................................
  - *Bước 4 (Input -> Output):* ..........................................................................................................

### Nhiệm vụ 2: Kết quả vận hành chuỗi 4 bước Prompt Chaining trên Google Gemini (2.5 điểm)
<div class="overflow-x-auto">

| Chặng trong chuỗi | Nội dung cốt lõi đã chốt trong `<ket_qua_chot_buoc_N>` | Kiểm tra khớp ràng buộc đề bài |
| :--- | :--- | :--- |
| **Bước 1 — Chân dung & Định vị** | .................................................................... | .................................... |
| **Bước 2 — Ma trận thông điệp kênh** | .................................................................... | .................................... |
| **Bước 3 — Kịch bản & Ngân sách** | .................................................................... | Tổng = ...... / ...... triệu VNĐ |
| **Bước 4 — Kiểm chứng độc lập** | .................................................................... | .................................... |

</div>

### Nhiệm vụ 3: Biên bản kiểm chứng dinh dưỡng – pháp quy & tối ưu vòng lặp (3.0 điểm)
- **Các điểm sai lệch / rủi ro pháp lý phát hiện ở Vòng chạy 1 (đối chiếu với `nutripure_nutrition_and_ad_compliance_pack.md`):**
  ...................................................................................................................................
- **Điều khoản ràng buộc đã bổ sung vào câu lệnh và kết quả nghiệm thu ở Vòng chạy 2:**
  ...................................................................................................................................

### Nhiệm vụ 4: Bộ khung chuỗi câu lệnh tham số hóa tái sử dụng (2.5 điểm)
- **Danh sách các biến tham số hóa `{{...}}` đã chuẩn hóa trong Playbook:**
  ...................................................................................................................................
- **Kết quả chạy kiểm chứng tái sử dụng trên dòng sản phẩm thứ hai (`Brief_ID` / `Product_Line` mới):**
  ...................................................................................................................................

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

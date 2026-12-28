# Phiếu trình bày bài làm Session 04: Kỹ thuật Prompting nâng cao — Vận dụng Few-shot, Prompt Chaining và Kiểm chứng Thông tin Bảo hành tại ElectroMart

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 04 — Kỹ thuật Prompting nâng cao (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Công ty Cổ phần Đầu tư ElectroMart (ElectroMart – ElectroMobile & ElectroHome)
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 30 phút
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com`), Google Sheets và Phiếu trình bày bài làm (`AI101_S04_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Sheets đối sánh 4 kỹ thuật Prompting (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã dùng công thức điều kiện đối sánh đủ 4 nhóm kỹ thuật tại cột `Prompt_Technique` trên Google Sheets.
- [ ] Đã thiết kế đủ 3 cặp ví dụ mẫu đồng nhất cấu trúc trong thẻ `<examples>...</examples>` cho câu lệnh `Role-based + Few-shot`.
- [ ] Đã thực thi tuần tự 3 bước `Prompt Chaining` và kiểm chứng 0% thông tin mức phí tự suy diễn.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Đối sánh hiệu suất 4 kỹ thuật Prompting tại ElectroMart (2.0 điểm)
<div class="overflow-x-auto">

| Kỹ thuật Prompting (`Prompt_Technique`) | Số hồ sơ | Độ chính xác TB (`%`) | Số ca `Hallucination_Detected = 1` | Số ca `Cần chỉnh sửa Prompt` |
| :--- | :---: | :---: | :---: | :---: |
| `Zero-shot` | 35 | ..........% | ...... | ...... |
| `Few-shot (3 vi du)` | 35 | ..........% | ...... | ...... |
| `Role-based + Few-shot` | 35 | ..........% | ...... | ...... |
| `Prompt Chaining (3 bước)` | 35 | ..........% | ...... | ...... |

</div>

- **Nguyên nhân dữ liệu cốt lõi gây suy diễn sai khi dùng `Zero-shot`:**
  ...................................................................................................................................

### Nhiệm vụ 2: Thiết kế câu lệnh Role-based + Few-shot 03 ví dụ mẫu (2.5 điểm)
- **Tóm tắt 03 cặp ví dụ mẫu (`Input -> Suy luận đối chiếu -> Kết luận`) đặt trong thẻ `<examples>`:**
  - *Ví dụ 1 (`<= 30` ngày — Lỗi NSX):* ......................................................................................................
  - *Ví dụ 2 (`31 – 365` ngày — Gửi bảo hành hãng):* ...................................................................................
  - *Ví dụ 3 (`> 365` ngày hoặc rơi vỡ ngoại lực):* ....................................................................................
- **Kết quả chạy kiểm nghiệm trên hồ sơ `ELM_CS_001` (`Purchase_Days_Elapsed = 45` ngày) và 02 hồ sơ khác:**
  ...................................................................................................................................

### Nhiệm vụ 3: Thực thi chuỗi câu lệnh 3 bước Prompt Chaining (3.0 điểm)
- **Mã hồ sơ phức tạp đã chọn (`Case_ID`):** `ELM_CS_...`
  - **Bước 1 (Trích xuất & xác thực mốc ngày mua / bảo hiểm rơi vỡ — Kết quả đầu ra):**
    ...............................................................................................................................
  - **Bước 2 (Đối chiếu quy chế bảo hành từ đầu ra Bước 1 — Kết luận hướng xử lý):**
    ...............................................................................................................................
  - **Bước 3 (Thông báo tư vấn khách hàng hoàn chỉnh từ đầu ra Bước 2):**
    ...............................................................................................................................

### Nhiệm vụ 4: Bảng kiểm 04 tiêu chí kiểm chứng kết quả đầu ra cho tổng đài viên (2.5 điểm)
1. **Tiêu chí 1 (Đối chiếu số ngày hóa đơn `Purchase_Days_Elapsed`):** ..............................................................
2. **Tiêu chí 2 (Kiểm tra điều khoản ngoại lực & `Has_Drop_Insurance`):** ........................................................
3. **Tiêu chí 3 (Ngăn chặn tự suy diễn mức phí khấu hao ngoài quy định):** ......................................................
4. **Tiêu chí 4 (Chuẩn mực ngôn từ dịch vụ & hướng dẫn điểm tiếp nhận):** ..................................................

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

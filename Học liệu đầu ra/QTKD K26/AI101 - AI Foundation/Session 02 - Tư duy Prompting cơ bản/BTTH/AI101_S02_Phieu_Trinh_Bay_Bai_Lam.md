# Phiếu trình bày bài làm Session 02: Tư duy Prompting cơ bản — Chuyển đổi Yêu cầu CSKH Đa kênh thành Câu lệnh Chuẩn RCTCO tại UrbanMate

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 02 — Tư duy Prompting cơ bản (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Thương hiệu thời trang thương mại điện tử D2C giả định UrbanMate
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 30 phút
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com`), Google Sheets và Phiếu trình bày bài làm (`AI101_S02_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Sheets chẩn đoán câu lệnh (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã tính đúng điểm trung bình `Raw_Prompt_Score_10` vs `Structured_RCTCO_Score_10` và lọc nhóm đơn `Order_Days_Ago > 60` trên Google Sheets.
- [ ] Đã tách phiên `+ New chat` độc lập giữa lần thử câu lệnh sơ lược và câu lệnh chuẩn 5 thành phần `RCTCO` có thẻ `<data>...</data>`.
- [ ] Đã dùng nút `Edit` bổ sung ràng buộc phủ định ngăn AI tự suy diễn mã ưu đãi hoặc cam kết sai chính sách 60 ngày.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Đối soát điểm chất lượng câu lệnh và lọc đơn quá hạn trên Google Sheets (2.0 điểm)
- **Chỉ số tổng hợp trên 120 bản ghi:**
  - Điểm trung bình `Raw_Prompt_Score_10`: ...... / 10 | Điểm trung bình `Structured_RCTCO_Score_10`: ...... / 10.
  - Tổng số yêu cầu vượt thời hạn đổi trả 60 ngày (`Order_Days_Ago > 60`): ...... / 120 yêu cầu.

<div class="overflow-x-auto">

| Nhóm lỗi giao tiếp (`Common_Prompt_Flaw`) | Số lượng ca | Điểm Raw TB | Điểm RCTCO TB | Nhận xét tác động |
| :--- | :---: | :---: | :---: | :--- |
| `Thieu boi canh don hang` | ...... | ...... | ...... | .......................... |
| `Khong neu dinh dang dau ra` | ...... | ...... | ...... | .......................... |
| `Cau lenh qua mo ho 4 tu` | ...... | ...... | ...... | .......................... |
| `Thieu rang buoc chinh sach 60 ngay` | ...... | ...... | ...... | .......................... |
| `Dat nhieu yeu cau mau thuan` | ...... | ...... | ...... | .......................... |

</div>

### Nhiệm vụ 2: Đặc tả thông tin đầu vào cho 02 tình huống đối lập (2.5 điểm)
<div class="overflow-x-auto">

| Hạng mục đặc tả | Tình huống A (`Order_Days_Ago <= 60`) | Tình huống B (`Order_Days_Ago > 60`) |
| :--- | :--- | :--- |
| Mã `Request_ID` & Kênh (`Channel`) | `UBM_REQ_...` — .................... | `UBM_REQ_...` — .................... |
| Dòng sản phẩm & Số ngày mua | .................... (. ngày) | .................... (. ngày) |
| Thời hạn `Resolution_SLA_Hours` & Giá trị đơn | . giờ — ........... VNĐ | . giờ — ........... VNĐ |
| Mục tiêu & Định dạng đầu ra mong muốn | ............................................ | ............................................ |

</div>

### Nhiệm vụ 3: Thiết kế câu lệnh chuẩn 5 thành phần RCTCO và đối sánh kết quả (3.0 điểm)
- **Nội dung câu lệnh chuẩn 5 thành phần `RCTCO` cho Tình huống B (Đơn quá hạn > 60 ngày):**
  - **[Role — Vai trò]:** ......................................................................................................................
  - **[Context — Bối cảnh & `<data>`]:** ..............................................................................................
  - **[Task — Nhiệm vụ]:** ....................................................................................................................
  - **[Constraints — Ràng buộc]:** ......................................................................................................
  - **[Output Format — Định dạng đầu ra]:** ......................................................................................
- **Điểm khác biệt cốt lõi giữa phản hồi của Câu lệnh sơ lược (4–6 từ) và Câu lệnh chuẩn `RCTCO` trên Google Gemini:**
  ...................................................................................................................................

### Nhiệm vụ 4: Tinh chỉnh khối ràng buộc bằng nút `Edit` và khung câu lệnh mẫu (2.5 điểm)
- **Chi tiết AI dễ tự suy diễn thông tin không có thật khi thiếu ràng buộc (mã giảm giá không tồn tại, số điện thoại giả định, hứa đổi hàng quá hạn...):**
  ...................................................................................................................................
- **02 ràng buộc phủ định bổ sung vào khối `[Constraints]` sau khi nhấn `Edit`:**
  1. ...............................................................................................................................
  2. ...............................................................................................................................
- **Khung câu lệnh `RCTCO` chuẩn hóa dùng chung cho nhân viên CSKH UrbanMate:**
  ...................................................................................................................................

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

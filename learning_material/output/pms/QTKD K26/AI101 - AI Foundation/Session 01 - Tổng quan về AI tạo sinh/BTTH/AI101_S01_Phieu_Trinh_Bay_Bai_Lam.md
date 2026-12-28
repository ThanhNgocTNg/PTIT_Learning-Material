# Phiếu trình bày bài làm Session 01: Tổng quan về AI tạo sinh — Kiểm toán Danh mục Tác vụ AI và Phân định Trách nhiệm Con người tại NovaCare Retail

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 01 — Tổng quan về AI tạo sinh (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Công ty Bán lẻ NovaCare Retail (Hệ thống thiết bị số NovaTech & Chuỗi Nhà thuốc Bình An)
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 30 phút
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com`), Google Sheets cơ bản và Phiếu trình bày bài làm (`AI101_S01_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Sheets đối soát cơ bản (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã tạo tab bản sao làm việc trên Google Sheets và tính đúng các hàm cơ bản `COUNTA`, `SUM`, `AVERAGE`.
- [ ] Đã thay thế sạch 100% thông tin định danh cá nhân giả lập (PII) bằng thao tác Tìm & Thay thế thông thường trước khi đưa vào Google Gemini.
- [ ] Đã tách phiên `+ New chat` độc lập và đối chiếu mọi con số trong câu trả lời của Google Gemini với bảng dữ liệu gốc.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Đối soát nhanh danh mục 120 tác vụ AI trên Google Sheets (2.0 điểm)
<div class="overflow-x-auto">

| Chỉ tiêu đối soát | Hàm Google Sheets cơ bản sử dụng | Giá trị kết quả | Nhận xét nhanh |
| :--- | :--- | :---: | :--- |
| Tổng số dòng tác vụ (`Task_ID`) | `=COUNTA(...)` | ...... dòng | .......................... |
| Tổng & Trung bình thời gian thủ công (`Manual_Time_Min`) | `=SUM(...)` / `=AVERAGE(...)` | ...... / ...... phút | .......................... |
| Tổng & Trung bình thời gian có AI (`AI_Assisted_Time_Min`) | `=SUM(...)` / `=AVERAGE(...)` | ...... / ...... phút | .......................... |
| Tổng & Trung bình thời gian tiết kiệm (`Time_Saved_Min`) | `=SUM(...)` / `=AVERAGE(...)` | ...... / ...... phút | .......................... |
| Quan sát nhanh qua `Filter` trên cột `PII_Sensitivity` | Lọc `Có PII - Cần giả danh hóa` | ...... dòng | .......................... |

</div>

### Nhiệm vụ 2: Phân định ranh giới trách nhiệm giữa Con người và AI (2.5 điểm)
- **Ghi nhận nhanh từ 16 dòng tiêu biểu đại diện cho 4 cơ chế tại cột `Recommended_Governance`:**
  - Ví dụ mã `Task_ID` thuộc nhóm `AI tạo bản nháp` / `AI trích xuất + Người kiểm duyệt`: .................................................
  - Ví dụ mã `Task_ID` thuộc nhóm `Con người quyết định 100%`: ....................................................................................
- **Giải thích vì sao tư vấn liều dùng thuốc kê đơn (Bình An) và phê duyệt hoàn tiền ngoại lệ (NovaTech) bắt buộc do con người quyết định 100%:**
  ...................................................................................................................................
  ...................................................................................................................................
- **Nhóm tác vụ an toàn đề xuất ưu tiên triển khai giai đoạn đầu (nêu rõ `Business_Task`, `Department` và lợi ích thời gian):**
  ...................................................................................................................................

### Nhiệm vụ 3: Nhật ký ẩn danh hóa PII và tương tác đa phương thức trên Google Gemini (3.0 điểm)
- **Lượt thực hành 1 — Xử lý văn bản có chứa thông tin định danh giả lập:**
  - *Mã tác vụ tham chiếu:* `NCR_AI_...`
  - *Câu ghi chú giả lập ban đầu (chứa tên/SĐT mẫu):* .......................................................................................
  - *Câu ghi chú sau khi ẩn danh hóa đưa vào Google Gemini:* ........................................................................
  - *Nhận xét chất lượng bản tóm tắt của Google Gemini:* .................................................................................
- **Lượt thực hành 2 — Tương tác với bảng 15 dòng dữ liệu sạch (`Không PII`):**
  - *Yêu cầu đã nhập vào phiên `+ New chat` trên Google Gemini:* .....................................................................
  - *Kết quả đối chiếu con số AI phản hồi với hàm `SUM` / `AVERAGE` trên Google Sheets:* ...............................

### Nhiệm vụ 4: Bộ 03 quy tắc sử dụng AI có trách nhiệm tại NovaTech & Bình An (2.5 điểm)
1. **Quy tắc 1 (Kiểm soát dữ liệu đầu vào & ẩn danh hóa PII):** ..............................................................................
2. **Quy tắc 2 (Đối chiếu kết quả AI với nguồn dữ liệu chính thống):** .................................................................
3. **Quy tắc 3 (Phân quyền kiểm duyệt cuối cùng đối với nghiệp vụ Y tế & Tài chính):** ......................................

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

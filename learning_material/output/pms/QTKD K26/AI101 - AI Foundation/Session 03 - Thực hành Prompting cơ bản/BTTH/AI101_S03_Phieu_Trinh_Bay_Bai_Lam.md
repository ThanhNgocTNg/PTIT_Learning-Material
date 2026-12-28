# Phiếu trình bày bài làm Session 03: Thực hành Prompting cơ bản — Thiết kế Bộ Câu lệnh RCTCO Đa Tác vụ và Đối sánh Thực nghiệm tại AromaBean Café

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 03 — Thực hành Prompting cơ bản (Buổi Thực hành chuyên sâu)
- **Doanh nghiệp tình huống:** Chuỗi cà phê & đồ uống giả định AromaBean Café
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Công cụ thực hành sử dụng:** Google Gemini (`gemini.google.com`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S03_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Sheets thực hành 4 tab (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`
- **Đường dẫn tệp Google Docs lưu bộ 04 câu lệnh RCTCO & kết quả Gemini (Chế độ Viewer):**
  `https://docs.google.com/document/d/............................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã nhập và đối soát đầy đủ 2 tệp CSV trên Google Sheets, giữ nguyên vẹn dữ liệu gốc.
- [ ] Đã mở phiên `+ New chat` độc lập giữa câu lệnh sơ lược và câu lệnh `RCTCO`, đồng thời dùng nút `Export to Sheets` cho tác vụ trích xuất bảng.
- [ ] Đã đối chiếu mọi thông tin ưu đãi và phương án đền bù với tệp `aromabean_menu_sop_and_promo_briefs.md`.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Phân tích yêu cầu nghiệp vụ & Đối soát dữ liệu đa nguồn (2.0 điểm)
- **Chỉ số đối soát từ Google Sheets:**
  - Điểm sao TB (`Star_Rating`): ...... / 5.0 | Giá trị đơn TB (`Order_Value_VND`): ........... VNĐ | Số dòng `Mixed_Sentiment_Flag = 1`: . dòng.
  - Phân bổ `Sentiment_Label`: Tích cực: . dòng | Trung tính: . dòng | Tiêu cực: . dòng.
  - Số biên bản `Giai_Trinh_Huy_Bill_POS` trong `aromabean_store_ops_reconciliation.csv`: . dòng.
- **Tiêu chuẩn đầu ra mục tiêu cho 4 bài toán nghiệp vụ:**
  1. *Phân loại:* .............................................................................................................................
  2. *Trích xuất:* ...........................................................................................................................
  3. *Tổng hợp:* .............................................................................................................................
  4. *Soạn thảo:* ............................................................................................................................

### Nhiệm vụ 2: Tóm tắt thiết kế bộ 04 câu lệnh chuẩn RCTCO (2.5 điểm)
<div class="overflow-x-auto">

| Tác vụ nghiệp vụ | Vai trò (`Role`) & Nguồn `<data>` | Ràng buộc cốt lõi (`Constraints`) | Định dạng đầu ra (`Output Format`) |
| :--- | :--- | :--- | :--- |
| **1. Phân loại (Classification)** | ............................................ | ............................................ | ............................................ |
| **2. Trích xuất (Extraction)** | ............................................ | ............................................ | ............................................ |
| **3. Tổng hợp (Summarization)** | ............................................ | ............................................ | ............................................ |
| **4. Soạn thảo (Drafting)** | ............................................ | ............................................ | ............................................ |

</div>

- **02 điểm nghẽn vận hành trọng tâm trích từ Bản tin Tổng hợp Điều hành do Google Gemini tạo ra:**
  1. ............................................................................................................................................
  2. ............................................................................................................................................

### Nhiệm vụ 3: Bảng đối sánh thực nghiệm giữa Câu lệnh sơ lược và Câu lệnh chuẩn RCTCO (3.0 điểm)
<div class="overflow-x-auto">

| Tác vụ kiểm nghiệm | Điểm Raw Prompt (/10) | Điểm RCTCO Prompt (/10) | Hạn chế cụ thể của Raw Prompt ghi nhận trên Google Gemini |
| :--- | :---: | :---: | :--- |
| 1. Phân loại 20 phản hồi mẫu | ...... | ...... | .................................................................... |
| 2. Trích xuất bảng cấu trúc & POS | ...... | ...... | .................................................................... |
| 3. Tổng hợp báo cáo điều hành & thử mù | ...... | ...... | .................................................................... |
| 4. Soạn thư phản hồi khách hàng | ...... | ...... | .................................................................... |

</div>

### Nhiệm vụ 4: Tinh chỉnh ca đa sắc thái và quy trình 15 phút cho Cửa hàng trưởng (2.5 điểm)
- **Điều khoản bổ sung vào `[Constraints]` & `[Output Format]` để xử lý bình luận đa sắc thái (`Mixed_Sentiment_Flag = 1`) và câu so sánh đảo chiều:**
  ...................................................................................................................................
- **Quy trình 15 phút đầu ca sáng thứ Hai áp dụng bộ 4 câu lệnh tại cửa hàng AromaBean Café:**
  ...................................................................................................................................

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

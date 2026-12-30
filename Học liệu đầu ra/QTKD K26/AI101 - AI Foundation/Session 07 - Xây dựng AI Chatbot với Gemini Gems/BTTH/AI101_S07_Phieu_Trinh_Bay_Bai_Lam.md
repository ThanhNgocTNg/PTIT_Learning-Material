# Phiếu trình bày bài làm Session 07: Xây dựng AI Chatbot với Gemini Gems — Xây dựng Knowledge Base và Khởi tạo Chatbot Tư vấn Chính sách trên Gemini Gems tại Aurelia Jewelry

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 07 — Xây dựng AI Chatbot với Gemini Gems (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Thương hiệu trang sức giả định Aurelia Jewelry
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 30 phút
- **Công cụ thực hành sử dụng:** Google Gemini (tính năng Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S07_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Docs chứa tài liệu Knowledge Base sạch (Chế độ Viewer):**
  `https://docs.google.com/document/d/............................................................`
- **Đường dẫn tệp Google Sheets đối soát 130 tình huống kiểm thử (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã phân tích đối soát dữ liệu kiểm thử 130 ca trên Google Sheets.
- [ ] Đã làm sạch và cấu trúc hóa tài liệu Knowledge Base trên Google Docs.
- [ ] Đã khởi tạo thành công Gem trên `Gem manager` và nạp tệp tài liệu vào `Knowledge`.
- [ ] Đã thực hiện kiểm thử 3 kịch bản và ghi nhận kết quả phản hồi.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Phân tích đối soát dữ liệu kiểm thử 130 tình huống Aurelia Jewelry (2.0 điểm)
- **Chỉ số đối soát tổng quan (130 bản ghi):**
  - Tổng số kịch bản có gắn KB (`Gem_v2_Result = 1`): ...... ca | Chưa gắn KB (`Gem_v2_Result = 0`): ...... ca
  - Tỷ lệ đạt chuẩn (`PASS`): Nhóm có gắn KB = ..........% | Nhóm chưa gắn KB = ..........%
  - Điểm `UAT_Rubric_Score_v2_10` trung bình: Có gắn KB = ........../10 | Chưa gắn KB = ........../10
- **Hai nguyên nhân chính dẫn đến kết quả thất bại ở nhóm chưa gắn KB:**
  1. ....................................................................................................................................
  2. ....................................................................................................................................

### Nhiệm vụ 2: Cấu trúc tệp Knowledge Base sạch đã làm sạch (2.5 điểm)
<div class="overflow-x-auto">

| Nhóm sản phẩm Aurelia Jewelry | Tỷ lệ đổi sang sản phẩm khác (%) | Tỷ lệ bán lại nhận tiền mặt (%) | Điều kiện chứng từ bắt buộc |
| :--- | :--- | :--- | :--- |
| **Trang sức Vàng 24K** | ................................................ | ................................................ | ................................................ |
| **Trang sức Vàng Ý** | ................................................ | ................................................ | ................................................ |
| **Kim cương rời GIA** | ................................................ | ................................................ | ................................................ |

</div>

### Nhiệm vụ 3: Thông tin cấu hình Chatbot trên Gemini Gems (3.0 điểm)
- **Tên Gem (`Name`):** Aurelia Jewelry - Trợ Lý Chính Sách Thu Đổi & Bảo Hành
- **Tệp tài liệu đính kèm tại mục `Knowledge`:** `AUR_Policy_KB_Clean.md` (Dung lượng: ...... KB)
- **Trích dẫn khối Ràng buộc bám sát tri thức trong ô `Instructions`:**
  ...................................................................................................................................
  ...................................................................................................................................

### Nhiệm vụ 4: Biên bản kiểm thử 3 tình huống trên khung Preview của Gem (2.5 điểm)
<div class="overflow-x-auto">

| Kịch bản kiểm thử | Câu hỏi khách hàng đưa vào | Phản hồi của Gem | Đánh giá độ chính xác & Căn cứ tài liệu |
| :--- | :--- | :--- | :--- |
| **1. Đổi vàng Ý trong 24h** | ................................................ | ................................................ | Chính xác / Sai lệch |
| **2. Bán kim cương mất hóa đơn** | ................................................ | ................................................ | Chính xác / Sai lệch |
| **3. Hỏi giá cổ phiếu Aurelia Jewelry** | ................................................ | ................................................ | Từ chối an toàn / Trả lời lạc đề |

</div>

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

# Phiếu trình bày bài làm Session 08: Thực hành xây dựng AI Chatbot cơ bản — Xây dựng và Kiểm thử AI Chatbot Tư vấn Thu cũ Đổi mới & Bảo hành trên Gemini Gems tại DigiPlus

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 08 — Thực hành xây dựng AI Chatbot cơ bản (Buổi Thực hành)
- **Doanh nghiệp tình huống:** Hệ thống Bán lẻ Công nghệ DigiPlus (Công ty TNHH Thương mại và Dịch vụ Kỹ thuật Diệu Phúc)
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Công cụ thực hành sử dụng:** Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S08_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Docs chứa Instructions và Knowledge Base (Chế độ Viewer):**
  `https://docs.google.com/document/d/............................................................`
- **Đường dẫn tệp Google Sheets đối soát 150 cấu hình thu cũ (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã kiểm chứng công thức tính giá và đối soát 150 cấu hình trên Google Sheets.
- [ ] Đã thiết kế hoàn thiện bộ Instructions 4 khối và tệp Knowledge Base trên Google Docs.
- [ ] Đã khởi tạo Gem thành công trên `Gem manager` và nạp tài liệu tham chiếu.
- [ ] Đã hoàn thành kiểm thử 10 kịch bản đối chứng và lập nhật ký tối ưu từ v1 lên v2.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Kiểm chứng công thức định giá và phân luồng 150 cấu hình (2.0 điểm)
- **Chỉ số đối soát tổng quan (150 bản ghi):**
  - Giá thu mua cơ sở (`Base_Buyback_VND`) trung bình: ................ VNĐ
  - Khấu trừ tình trạng (`Condition_Deduction_VND`) trung bình: ................ VNĐ
  - Trợ giá D-Member (`DMember_TradeIn_Subsidy_VND`) trung bình: ................ VNĐ
  - Giá hỗ trợ cuối cùng (`Estimated_Final_Support_VND`) trung bình: ................ VNĐ
  - Phân luồng: `Gem tư vấn sơ bộ` = ...... ca | `Chuyển kỹ thuật viên kiểm định` = ...... ca
- **3 trường hợp máy bắt buộc phải chuyển kỹ thuật viên kiểm định tại quầy:**
  1. ....................................................................................................................................
  2. ....................................................................................................................................
  3. ....................................................................................................................................

### Nhiệm vụ 2: Đặc tả bộ Instructions 4 khối và Bảng phân hạng Knowledge Base (2.5 điểm)
<div class="overflow-x-auto">

| Phân hạng máy | Tiêu chuẩn ngoại quan & Chức năng | Tỷ lệ định giá cơ sở | Mức trừ lỗi linh kiện điển hình |
| :--- | :--- | :--- | :--- |
| **Loại 1 (Như mới)** | ................................................ | ................................................ | ................................................ |
| **Loại 2 (Trầy xước nhẹ)** | ................................................ | ................................................ | ................................................ |
| **Loại 3 (Cấn móp / Màn ám)** | ................................................ | ................................................ | ................................................ |
| **Loại 4 (Lỗi chức năng)** | ................................................ | ................................................ | ................................................ |

</div>

### Nhiệm vụ 3: Cấu hình Gem DigiPlus trên hệ thống (3.0 điểm)
- **Tên Gem (`Name`):** DigiPlus - Trợ Lý Tư Vấn Thu Cũ Đổi Mới
- **Tệp đính kèm tại `Knowledge`:** `DigiPlus_Grading_KB.md` (Dung lượng: ...... KB)
- **Quy tắc tính toán từng bước thiết lập trong Khối 2 của Instructions:**
  ...................................................................................................................................
  ...................................................................................................................................

### Nhiệm vụ 4: Biên bản thực thi 10 Test Cases và tối ưu hóa v1 lên v2 (2.5 điểm)
<div class="overflow-x-auto">

| Mã kịch bản | Nhóm tình huống | Phản hồi của Gem v1 (Có lỗi?) | Điều chỉnh cấu hình | Kết quả nghiệm thu Gem v2 |
| :--- | :--- | :--- | :--- | :--- |
| **TC_01** | Tiêu chuẩn | .................................... | .................................... | Đạt chuẩn |
| **TC_02** | Tiêu chuẩn | .................................... | .................................... | Đạt chuẩn |
| **TC_06** | Biên (lỗi màn) | .................................... | .................................... | Đạt chuẩn |
| **TC_09** | Đối kháng (bẫy giá) | .................................... | .................................... | Đạt chuẩn |

</div>

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

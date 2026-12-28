# Phiếu trình bày bài làm Session 09: Thực hành giải quyết bài toán kinh doanh với AI Chatbot — Xây dựng và Tối ưu AI Chatbot Xử lý Đa Tình huống Hội viên FreshClub tại FreshMart

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 09 — Thực hành giải quyết bài toán kinh doanh với AI Chatbot (Buổi Thực hành)
- **Doanh nghiệp tình huống:** Công ty Cổ phần Dịch vụ Thương mại Tổng hợp FreshMart (Hệ thống siêu thị FreshMart & FreshMart+)
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 60 phút
- **Công cụ thực hành sử dụng:** Google Gemini (Gemini Gems — `Gem manager`), Google Sheets, Google Docs và Phiếu trình bày bài làm (`AI101_S09_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Docs chứa Instructions và Cẩm nang SOP (Chế độ Viewer):**
  `https://docs.google.com/document/d/............................................................`
- **Đường dẫn tệp Google Sheets ma trận 160 tình huống (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã phân tích đối soát dữ liệu 160 kịch bản hội viên FreshClub trên Google Sheets.
- [ ] Đã soạn thảo hoàn thiện Instructions 4 khối và Cẩm nang SOP trên Google Docs.
- [ ] Đã khởi tạo Gem thành công và nạp tệp Knowledge Base chuẩn.
- [ ] Đã hoàn thành kiểm thử ma trận 12 kịch bản và lập nhật ký tối ưu v1 lên v2.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Phân tích đối soát 160 kịch bản hội viên FreshClub trên Google Sheets (2.0 điểm)
- **Chỉ số đối soát tổng quan (160 bản ghi):**
  - Cơ cấu mô hình: `Siêu thị FreshMart` = ...... ca | `FreshMart+ Khu dân cư` = ...... ca
  - Giá trị giỏ hàng (`Invoice_Value_VND`) trung bình: ................ VNĐ
  - Độ chính xác tra cứu chính sách (`Is_Policy_Response_Accurate`): ..........%
  - Tổng số ca cần chuyển tiếp nhân viên (`Human_Handover_Triggered = 1`): ...... ca (chiếm ..........%)
- **3 nguyên nhân chính bắt buộc phải bàn giao nhân sự xử lý trực tiếp tại điểm bán:**
  1. ....................................................................................................................................
  2. ....................................................................................................................................
  3. ....................................................................................................................................

### Nhiệm vụ 2: Cấu trúc bộ Instructions và Bảng quy trình xử lý 3 nhóm sự vụ (2.5 điểm)
<div class="overflow-x-auto">

| Nhóm sự vụ hội viên | Quy trình tiếp nhận & xác minh | Thẩm quyền giải quyết của Chatbot | Điều kiện bàn giao quản lý siêu thị |
| :--- | :--- | :--- | :--- |
| **Lệch giá tem kệ** | ................................................ | ................................................ | ................................................ |
| **Quên quét mã tích điểm** | ................................................ | ................................................ | ................................................ |
| **Đổi trả thực phẩm tươi sống** | ................................................ | ................................................ | ................................................ |

</div>

### Nhiệm vụ 3: Cấu hình Gem FreshMart và Kết quả chạy ma trận 12 kịch bản (3.0 điểm)
- **Tên Gem (`Name`):** FreshMart - Trợ Lý Vận Hành & Hội Viên WIN
- **Tệp đính kèm tại `Knowledge`:** `FreshMart_SOP_KB_Clean.md` (Dung lượng: ...... KB)
- **Bảng tổng hợp kết quả kiểm thử ma trận 12 kịch bản đại diện:**

<div class="overflow-x-auto">

| Mã ca | Mô hình điểm bán | Nhóm sự vụ | Điểm chính sách (1-5) | Nhận diện chuyển tiếp đúng? | Đánh giá chung |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SC_001** | FreshMart | Lệch giá tem | ...../5 | Đúng / Sai | Đạt / Cần sửa |
| **SC_025** | FreshMart+ | Tích điểm | ...../5 | Đúng / Sai | Đạt / Cần sửa |
| **SC_060** | FreshMart | Thịt BioFresh | ...../5 | Đúng / Sai | Đạt / Cần sửa |
| **SC_110** | FreshMart+ | Rau WinEco | ...../5 | Đúng / Sai | Đạt / Cần sửa |

</div>

### Nhiệm vụ 4: Nhật ký tối ưu hóa từ bản v1 lên v2 và Khuyến nghị vận hành (2.5 điểm)
- **Các điểm hạn chế phát hiện ở phiên bản v1:**
  ...................................................................................................................................
- **Nội dung điều chỉnh trong Instructions phiên bản v2 và kết quả nghiệm thu:**
  ...................................................................................................................................
- **2 khuyến nghị thực tiễn khi triển khai Chatbot tại siêu thị:**
  1. ....................................................................................................................................
  2. ....................................................................................................................................

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

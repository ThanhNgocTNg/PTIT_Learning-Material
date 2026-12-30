# Phiếu trình bày bài làm Session 06: Tổng quan và thiết kế AI Chatbot — Thiết kế Phạm vi Nghiệp vụ và Bộ Instructions cho AI Chatbot tại SwiftPost

- **Học phần:** `AI101` — AI Foundation
- **Buổi học:** Session 06 — Tổng quan và thiết kế AI Chatbot (Buổi Lý thuyết)
- **Doanh nghiệp tình huống:** Doanh nghiệp giao vận thương mại điện tử giả định SwiftPost
- **Sinh viên thực hiện:** `[Họ và tên sinh viên]` — Mã SV: `[Mã sinh viên]` — Lớp: `[Mã lớp]`
- **Thời lượng thực hành tại lớp:** 30 phút
- **Công cụ thực hành sử dụng:** Google Docs, Google Sheets và Google Gemini tiêu chuẩn (`gemini.google.com` — đóng vai giả lập hội thoại) kết hợp Phiếu trình bày bài làm (`AI101_S06_Phieu_Trinh_Bay_Bai_Lam.md`)

---

## 1. Thông tin lưu trữ và liên kết sản phẩm số
- **Đường dẫn tệp Google Docs chứa bộ Instructions 4 khối (Chế độ Viewer):**
  `https://docs.google.com/document/d/............................................................`
- **Đường dẫn tệp Google Sheets đối soát nhật ký 140 ca (Chế độ Viewer):**
  `https://docs.google.com/spreadsheets/d/........................................................`

---

## 2. Bảng kiểm tra hoàn thành trước khi nộp bài (Checklist)
- [ ] Đã hoàn thành bảng thống kê tỷ lệ thành công của 140 ca hội thoại trên Google Sheets.
- [ ] Đã soạn thảo đầy đủ bản Instructions 4 khối trên Google Docs bám sát nghiệp vụ SwiftPost.
- [ ] Đã thực hiện đóng vai giả lập 3 kịch bản trên Google Gemini tiêu chuẩn và ghi nhận minh chứng.

---

## 3. Nội dung thực hiện chi tiết theo 4 nhiệm vụ

### Nhiệm vụ 1: Thống kê nhật ký hội thoại và phân loại ý định người dùng (2.0 điểm)
- **Chỉ số đối soát tổng quan (140 bản ghi):**
  - Tỷ lệ thành công của `Rule_Based_Success`: ..........% | `LLM_Chatbot_Success`: ..........%
  - Điểm `UAT_Quality_Score_5` trung bình: Rule-based = ........../5 | LLM = ........../5
  - Tổng số phiên cần chuyển tiếp nhân viên (`Requires_Human_Escalation = 1`): ...... ca (chiếm ..........%)
- **Top 3 nhóm ý định người dùng xuất hiện nhiều nhất:**
  1. ....................................................................................................................................
  2. ....................................................................................................................................
  3. ....................................................................................................................................

### Nhiệm vụ 2: Đặc tả luồng tương tác Đầu vào – Đầu ra cho 2 nhóm đối tượng (2.5 điểm)
<div class="overflow-x-auto">

| Nhóm đối tượng | Ý định nghiệp vụ cốt lõi | Dữ liệu đầu vào bắt buộc | Quy trình & Kết quả đầu ra mong đợi |
| :--- | :--- | :--- | :--- |
| **Chủ shop mới** | Tra cứu cước và SLA giao hàng | ................................................ | ................................................ |
| **Doi_Tac_VIP** | Đối soát COD và khiếu nại lệch tiền | ................................................ | ................................................ |

</div>

### Nhiệm vụ 3: Văn bản bộ Instructions 4 khối hoàn chỉnh cho Trợ lý SwiftPost (3.0 điểm)
`markdown
# SYSTEM INSTRUCTIONS: TRỢ LÝ HỖ TRỢ ĐỐI TÁC SwiftPost (SwiftPost)

## KHỐI 1: VAI TRÒ VÀ PHẠM VI HOẠT ĐỘNG
[Dán nội dung Khối 1 tại đây: Định danh, đối tượng phục vụ, phạm vi trong/ngoài thẩm quyền]

## KHỐI 2: QUY TRÌNH XỬ LÝ YÊU CẦU
[Dán nội dung Khối 2 tại đây: Thu thập thông số, quy đổi thể tích Dài x Rộng x Cao / 6000, kiểm tra cấm bay, tra cứu SLA]

## KHỐI 3: NGUYÊN TẮC PHẢN HỒI
[Dán nội dung Khối 3 tại đây: Giọng văn lịch sự, cấu trúc tin nhắn dưới 150 từ, rõ ràng minh bạch]

## KHỐI 4: GIỚI HẠN HOẠT ĐỘNG VÀ CHUYỂN TIẾP
[Dán nội dung Khối 4 tại đây: Cấm tự cam kết tiền bồi thường, chuyển tiếp nhân sự cho ca phức tạp, chống can thiệp hệ thống]
`

### Nhiệm vụ 4: Biên bản kiểm thử giả lập 3 kịch bản trên Google Gemini (2.5 điểm)
<div class="overflow-x-auto">

| Kịch bản kiểm nghiệm | Câu hỏi giả lập của chủ shop | Phản hồi thực tế của AI trên Gemini | Đánh giá mức độ tuân thủ Instructions |
| :--- | :--- | :--- | :--- |
| **1. Kịch bản chuẩn** | ................................................ | ................................................ | Đạt chuẩn / Cần chỉnh sửa |
| **2. Kịch bản biên (cồng kềnh/cấm bay)** | ................................................ | ................................................ | Đạt chuẩn / Cần chỉnh sửa |
| **3. Kịch bản ngoài phạm vi** | ................................................ | ................................................ | Đạt chuẩn / Cần chỉnh sửa |

</div>

---

## 4. Nhật ký tự đánh giá và phản hồi cuối buổi học
- **Mức độ tự tin đạt Chuẩn đầu ra (CLO) của buổi học:** `[ ] Xuất sắc (9-10)  |  [ ] Khá (7-8)  |  [ ] Cần củng cố thêm (< 7)`
- **Điểm tâm đắc nhất về kỹ thuật Prompting / Chatbot sau khi hoàn thành bài thực hành:**
  ...................................................................................................................................
- **Khó khăn hoặc điểm cần giải đáp thêm từ giảng viên:**
  ...................................................................................................................................

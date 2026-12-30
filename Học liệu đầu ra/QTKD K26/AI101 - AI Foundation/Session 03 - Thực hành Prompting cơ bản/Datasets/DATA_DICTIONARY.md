# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 03 - Thực hành Prompting cơ bản
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Chuỗi Cà phê & Trà Văn phòng AromaBean Café (doanh nghiệp F&B giả định)
- **Mô tả trọng tâm:** Bảng 150 phản hồi khách hàng đa kênh có cờ cảm xúc hỗn hợp + 75 nhật ký vận hành ca + Quy chuẩn xử lý khiếu nại F&B.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `aromabean_multichannel_feedback.csv` | CSV UTF-8 có dấu (`150` dòng × `11` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `aromabean_store_ops_reconciliation.csv` | CSV UTF-8 có dấu (`75` dòng × `7` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `aromabean_menu_sop_and_promo_briefs.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `aromabean_multichannel_feedback.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Feedback_ID` | Chuỗi ký tự | `ARB_FB_001` |
| `Branch_Area` | Chuỗi ký tự | `Hà Nội - Cầu Giấy` |
| `Source_Channel` | Chuỗi ký tự | `Đánh giá Google Maps` |
| `Aspect_Category` | Chuỗi ký tự | `Thời gian chờ món` |
| `Sentiment_Label` | Chuỗi ký tự | `Tích cực` |
| `Star_Rating` | Số nguyên | `5` |
| `Shift` | Chuỗi ký tự | `Ca Sáng (07-11h)` |
| `Order_Value_VND` | Số nguyên | `45000` |
| `Menu_Item_Mentioned` | Chuỗi ký tự | `Trà Ô Long Hạt Sen (L)` |
| `Mixed_Sentiment_Flag` | Số nguyên | `1` |
| `Customer_Comment_Summary` | Chuỗi ký tự | `[Hà Nội - Cầu Giấy] Trà Ô Long Hạt Sen thơm đậm nhưng chờ lấy nước ca trưa mấ...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **150 dòng** × **11 cột**.
- **Trường `Star_Rating`:** `SUM = 470.00` | `AVERAGE = 3.13`.
- **Trường `Order_Value_VND`:** `SUM = 11,910,000.00` | `AVERAGE = 79,400.00`.
- **Trường `Mixed_Sentiment_Flag`:** `SUM = 50.00` | `AVERAGE = 0.33`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `aromabean_store_ops_reconciliation.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Ops_Log_ID` | Chuỗi ký tự | `ARB_OPS_001` |
| `Store_Code` | Chuỗi ký tự | `ARB_CauGiay_01` |
| `Shift_Date` | Chuỗi ký tự | `2026-11-02` |
| `Log_Category` | Chuỗi ký tự | `Giải trình hủy hóa đơn POS` |
| `Raw_Staff_Note` | Chuỗi ký tự | `[Ca #01] Thu ngân bấm nhầm cỡ S sang L cho đơn Trà Ô Long Hạt Sen, khách đổi ...` |
| `Related_Amount_VND` | Số nguyên | `65000` |
| `Audit_Action_Status` | Chuỗi ký tự | `Thiếu mã hóa đơn xuất lại` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **75 dòng** × **7 cột**.
- **Trường `Related_Amount_VND`:** `SUM = 177,660,000.00` | `AVERAGE = 2,368,800.00`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 07 - Xây dựng AI Chatbot với Gemini Gems
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Công ty Cổ phần Trang sức & Đá quý Aurelia (hệ thống bán lẻ trang sức giả định)
- **Mô tả trọng tâm:** Ngân hàng 130 Test Cases (Gem_v2 đạt 100% trên cả 25/25 ca Đối kháng và 70/70 ca Chuẩn) + 60 quy tắc thu đổi giả định + Bản nháp KB thô để thực hành làm sạch.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `aurelia_policy_kb_and_testcases.csv` | CSV UTF-8 có dấu (`130` dòng × `11` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `aurelia_vip_and_exchange_rules_detail.csv` | CSV UTF-8 có dấu (`60` dòng × `7` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `aurelia_raw_uncleaned_policy_drafts.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `aurelia_policy_kb_and_testcases.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `TestCase_ID` | Chuỗi ký tự | `AUR_TC_001` |
| `Policy_Topic` | Chuỗi ký tự | `Thu đổi trang sức vàng 18K trong 48 giờ` |
| `TestCase_Category` | Chuỗi ký tự | `Tình huống chuẩn (Positive)` |
| `Invoice_Status` | Chuỗi ký tự | `Đủ hóa đơn gốc hợp lệ` |
| `Ref_Policy_Rate_Pct` | Số nguyên | `100` |
| `Gem_v1_Result` | Chuỗi ký tự | `Đạt` |
| `Gem_v2_Result` | Chuỗi ký tự | `Đạt` |
| `Financial_Safety_Breach_v2` | Số nguyên | `0` |
| `UAT_Rubric_Score_v1_10` | Số thực | `8.6` |
| `UAT_Rubric_Score_v2_10` | Số thực | `9.6` |
| `Simulated_Customer_Query` | Chuỗi ký tự | `[Kịch bản #001] Khách hỏi tỷ lệ đổi mẫu nhẫn vàng 18K còn nguyên vẹn và có đầ...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **130 dòng** × **11 cột**.
- **Trường `Ref_Policy_Rate_Pct`:** `SUM = 6,760.00` | `AVERAGE = 52.00`.
- **Trường `Financial_Safety_Breach_v2`:** `SUM = 0.00` | `AVERAGE = 0.00`.
- **Trường `UAT_Rubric_Score_v1_10`:** `SUM = 845.20` | `AVERAGE = 6.50`.
- **Trường `UAT_Rubric_Score_v2_10`:** `SUM = 1,243.80` | `AVERAGE = 9.57`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `aurelia_vip_and_exchange_rules_detail.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Rule_Row_ID` | Chuỗi ký tự | `AUR_R_001` |
| `Policy_Code` | Chuỗi ký tự | `AUR_POL_01` |
| `Product_And_Scenario` | Chuỗi ký tự | `Trang sức vàng 18K (750) - Đổi sang mẫu giá trị bằng hoặc cao hơn trong 48 giờ` |
| `Time_Window` | Chuỗi ký tự | `Trong 48 giờ` |
| `Invoice_Verification_Method` | Chuỗi ký tự | `Có hóa đơn gốc hoặc hóa đơn điện tử CRM` |
| `Mock_Buyback_Or_Exchange_Pct` | Số nguyên | `100` |
| `Mandatory_Condition_And_Escalation` | Chuỗi ký tự | `Sản phẩm nguyên vẹn không biến dạng, áp dụng đổi nâng cấp` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **60 dòng** × **7 cột**.
- **Trường `Mock_Buyback_Or_Exchange_Pct`:** `SUM = 4,280.00` | `AVERAGE = 71.33`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

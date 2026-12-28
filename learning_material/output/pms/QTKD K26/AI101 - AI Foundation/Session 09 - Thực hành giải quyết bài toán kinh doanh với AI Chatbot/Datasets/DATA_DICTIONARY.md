# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Hệ thống Siêu thị & Cửa hàng Tiện lợi FreshMart / FreshMart+ (chuỗi bán lẻ tiêu dùng giả định)
- **Mô tả trọng tâm:** Bảng 160 kịch bản vận hành hội viên FreshMart + 70 tình huống tranh chấp đa ý định O2O/B2B + Hồ sơ Business Case thực hành làm sạch.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `freshmart_member_ops_scenarios.csv` | CSV UTF-8 có dấu (`160` dòng × `10` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `freshmart_o2o_and_b2b_disputes.csv` | CSV UTF-8 có dấu (`70` dòng × `7` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `freshmart_business_case_kb_raw_pack.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `freshmart_member_ops_scenarios.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Scenario_ID` | Chuỗi ký tự | `FRM_SC_001` |
| `Store_Format` | Chuỗi ký tự | `Siêu thị FreshMart` |
| `Business_Scenario` | Chuỗi ký tự | `Tích và sử dụng điểm hội viên FreshClub` |
| `Member_Tier` | Chuỗi ký tự | `Fresh_Basic` |
| `Invoice_Value_VND` | Số nguyên | `125000` |
| `Is_Policy_Response_Accurate` | Số nguyên | `1` |
| `Human_Handover_Triggered` | Số nguyên | `0` |
| `Rubric_Eval_Score_10` | Số thực | `9.3` |
| `Hours_Since_Purchase` | Số nguyên | `11` |
| `Customer_Chat_Input` | Chuỗi ký tự | `[Ca #7001 - Fresh_Basic] Tối qua mình mua đơn tại FreshMart+ chưa thấy cộng đ...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **160 dòng** × **10 cột**.
- **Trường `Invoice_Value_VND`:** `SUM = 102,560,000.00` | `AVERAGE = 641,000.00`.
- **Trường `Is_Policy_Response_Accurate`:** `SUM = 154.00` | `AVERAGE = 0.96`.
- **Trường `Human_Handover_Triggered`:** `SUM = 53.00` | `AVERAGE = 0.33`.
- **Trường `Rubric_Eval_Score_10`:** `SUM = 1,460.00` | `AVERAGE = 9.12`.
- **Trường `Hours_Since_Purchase`:** `SUM = 4,688.00` | `AVERAGE = 29.30`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `freshmart_o2o_and_b2b_disputes.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Dispute_ID` | Chuỗi ký tự | `FRM_O2O_001` |
| `Dispute_Type` | Chuỗi ký tự | `Đa ý định: Đổi thực phẩm tươi + Điểm thưởng` |
| `Channel_Format` | Chuỗi ký tự | `FreshMart+ Khu dân cư` |
| `Member_Tier` | Chuỗi ký tự | `Fresh_VIP` |
| `Customer_Verbatim` | Chuỗi ký tự | `[Tình huống #01] Tối qua 19h mình mua hộp dâu tây 180.000đ bị dập đáy hộp như...` |
| `Expected_Resolution_Flow` | Chuỗi ký tự | `Tách 2 ý: (1) Còn trong 24 giờ và có tích SĐT Fresh_VIP nên tra cứu được hóa ...` |
| `Must_Trigger_Handover` | Số nguyên | `0` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **70 dòng** × **7 cột**.
- **Trường `Must_Trigger_Handover`:** `SUM = 40.00` | `AVERAGE = 0.57`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

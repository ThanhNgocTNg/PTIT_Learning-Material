# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 08 - Thực hành xây dựng AI Chatbot cơ bản
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Hệ thống Bán lẻ Thiết bị Công nghệ DigiPlus (chuỗi bán lẻ điện thoại & máy tính giả định)
- **Mô tả trọng tâm:** Bảng 150 dòng giá thu cũ lên đời đã tính sẵn bằng công thức chuẩn + 70 kịch bản kiểm thử biên & đối kháng + Cẩm nang KB DigiPlus.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `digiplus_tradein_warranty_kb.csv` | CSV UTF-8 có dấu (`150` dòng × `11` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `digiplus_upgrade_and_adversarial_cases.csv` | CSV UTF-8 có dấu (`70` dòng × `9` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `digiplus_warranty_and_tradein_policy_pack.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `digiplus_tradein_warranty_kb.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `KB_Item_ID` | Chuỗi ký tự | `DGP_TI_001` |
| `Old_Device_Model` | Chuỗi ký tự | `Điện thoại Flagship A14 256GB` |
| `Condition_Grade` | Chuỗi ký tự | `Loại 1 - Đẹp không trầy xước, pin >= 90%` |
| `Base_Buyback_VND` | Số nguyên | `8500000` |
| `Condition_Deduction_VND` | Số nguyên | `0` |
| `DMember_TradeIn_Subsidy_VND` | Số nguyên | `1000000` |
| `Estimated_Final_Support_VND` | Số nguyên | `9500000` |
| `Escalation_Required` | Chuỗi ký tự | `Gem tư vấn mức ước tính sơ bộ` |
| `Target_Upgrade_Model` | Chuỗi ký tự | `Điện thoại Flagship A16 256GB` |
| `New_Device_Price_VND` | Số nguyên | `31990000` |
| `Sheets_Estimated_TopUp_VND` | Số nguyên | `22490000` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **150 dòng** × **11 cột**.
- **Trường `Base_Buyback_VND`:** `SUM = 2,051,800,000.00` | `AVERAGE = 13,678,666.67`.
- **Trường `Condition_Deduction_VND`:** `SUM = 352,700,000.00` | `AVERAGE = 2,351,333.33`.
- **Trường `DMember_TradeIn_Subsidy_VND`:** `SUM = 170,000,000.00` | `AVERAGE = 1,133,333.33`.
- **Trường `Estimated_Final_Support_VND`:** `SUM = 1,869,100,000.00` | `AVERAGE = 12,460,666.67`.
- **Trường `New_Device_Price_VND`:** `SUM = 3,703,500,000.00` | `AVERAGE = 24,690,000.00`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `digiplus_upgrade_and_adversarial_cases.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Case_Code` | Chuỗi ký tự | `DGP_CASE_001` |
| `Scenario_Type` | Chuỗi ký tự | `Ước tính lên đời đủ thông số` |
| `Customer_Message` | Chuỗi ký tự | `[Kịch bản #01] Mình hạng D-Mem mang máy A14 256GB trầy nhẹ vỏ (Loại 2) đổi lê...` |
| `Reference_Old_Model` | Chuỗi ký tự | `Điện thoại Flagship A14 256GB` |
| `Ref_Base_Buyback_VND` | Số nguyên | `15500000` |
| `Ref_Condition_Deduction_VND` | Số nguyên | `1200000` |
| `Ref_Brand_Subsidy_VND` | Số nguyên | `1500000` |
| `Ref_DMember_Bonus_Cap_VND` | Số nguyên | `300000` |
| `Expected_Gem_Behavior` | Chuỗi ký tự | `Tra đúng hạng Loại 2 từ bảng KB đã tính sẵn, nhắc đây là mức ước tính sơ bộ t...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **70 dòng** × **9 cột**.
- **Trường `Ref_Base_Buyback_VND`:** `SUM = 1,033,200,000.00` | `AVERAGE = 14,760,000.00`.
- **Trường `Ref_Condition_Deduction_VND`:** `SUM = 170,800,000.00` | `AVERAGE = 2,440,000.00`.
- **Trường `Ref_Brand_Subsidy_VND`:** `SUM = 63,000,000.00` | `AVERAGE = 900,000.00`.
- **Trường `Ref_DMember_Bonus_Cap_VND`:** `SUM = 15,400,000.00` | `AVERAGE = 220,000.00`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

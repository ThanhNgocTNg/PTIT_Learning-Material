# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 06 - Tổng quan và thiết kế AI Chatbot
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Công ty Cổ phần Giao vận Số SwiftPost (doanh nghiệp bưu chính thương mại điện tử giả định)
- **Mô tả trọng tâm:** Bảng 140 phiên hội thoại (48 tra cước, 46 thủ tục, 46 khiếu nại COD/ngoài phạm vi) + Bảng 60 dòng tính sẵn trọng lượng quy đổi trên Sheets + Quy chế 4 bước chuẩn.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `swiftpost_merchant_support_logs.csv` | CSV UTF-8 có dấu (`140` dòng × `11` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `swiftpost_shipping_tariff_and_sla_rules.csv` | CSV UTF-8 có dấu (`60` dòng × `11` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `swiftpost_legacy_bot_failure_transcripts.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `swiftpost_merchant_support_logs.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Conv_ID` | Chuỗi ký tự | `SWP_BOT_001` |
| `User_Group` | Chuỗi ký tự | `Chủ shop mới` |
| `User_Intent` | Chuỗi ký tự | `Tra bảng cước & quy định trọng lượng tính cước` |
| `In_Chatbot_Scope` | Số nguyên | `1` |
| `Rule_Based_Success` | Số nguyên | `1` |
| `LLM_Chatbot_Success` | Số nguyên | `1` |
| `Requires_Human_Escalation` | Số nguyên | `0` |
| `Avg_Response_Sec` | Số thực | `2.7` |
| `UAT_Quality_Score_5` | Số nguyên | `5` |
| `Parcel_Spec_Note` | Chuỗi ký tự | `Bậc cân 2kg / Tuyến chuẩn đã tính sẵn trên bảng tính` |
| `Sample_User_Utterance` | Chuỗi ký tự | `[Phiên #5001] Shop gửi kiện hàng đi liên miền, nhờ hướng dẫn cách đối chiếu b...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **140 dòng** × **11 cột**.
- **Trường `In_Chatbot_Scope`:** `SUM = 130.00` | `AVERAGE = 0.93`.
- **Trường `Rule_Based_Success`:** `SUM = 47.00` | `AVERAGE = 0.34`.
- **Trường `LLM_Chatbot_Success`:** `SUM = 140.00` | `AVERAGE = 1.00`.
- **Trường `Requires_Human_Escalation`:** `SUM = 46.00` | `AVERAGE = 0.33`.
- **Trường `Avg_Response_Sec`:** `SUM = 413.00` | `AVERAGE = 2.95`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `swiftpost_shipping_tariff_and_sla_rules.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Tariff_Case_ID` | Chuỗi ký tự | `SWP_TRF_001` |
| `Route_Zone` | Chuỗi ký tự | `Nội tỉnh Hà Nội / TP.HCM` |
| `Transport_Mode` | Chuỗi ký tự | `Đường bộ` |
| `Base_Fee_First_05kg_VND` | Số nguyên | `22000` |
| `Extra_Per_05kg_VND` | Số nguyên | `2500` |
| `SLA_Commitment` | Chuỗi ký tự | `16 - 24 giờ` |
| `Actual_Weight_Kg` | Số thực | `1.5` |
| `Dims_LxWxH_Cm` | Chuỗi ký tự | `28x21x16` |
| `Sheets_Volumetric_Weight_Kg` | Số thực | `1.57` |
| `Sheets_Chargeable_Weight_Kg` | Số thực | `1.57` |
| `Special_Handling_Rule` | Chuỗi ký tự | `Tối đa 20kg, mỗi chiều không quá 60cm` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **60 dòng** × **11 cột**.
- **Trường `Base_Fee_First_05kg_VND`:** `SUM = 2,448,000.00` | `AVERAGE = 40,800.00`.
- **Trường `Extra_Per_05kg_VND`:** `SUM = 408,000.00` | `AVERAGE = 6,800.00`.
- **Trường `Actual_Weight_Kg`:** `SUM = 213.90` | `AVERAGE = 3.56`.
- **Trường `Sheets_Volumetric_Weight_Kg`:** `SUM = 266.40` | `AVERAGE = 4.44`.
- **Trường `Sheets_Chargeable_Weight_Kg`:** `SUM = 326.53` | `AVERAGE = 5.44`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

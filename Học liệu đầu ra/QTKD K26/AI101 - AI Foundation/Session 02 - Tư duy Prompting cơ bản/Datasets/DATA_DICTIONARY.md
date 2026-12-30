# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 02 - Tư duy Prompting cơ bản
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Công ty Cổ phần Thời trang Số UrbanMate (thương hiệu thời trang thương mại điện tử D2C giả định)
- **Mô tả trọng tâm:** Tập 120 yêu cầu CSKH đa kênh + Bảng 60 thông số SKU & B2B + Quy chế nội bộ giả định (chuẩn chat <= 90 từ, Email 130-170 từ).

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `urbanmate_customer_requests_raw.csv` | CSV UTF-8 có dấu (`120` dòng × `11` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `urbanmate_b2b_and_product_specs.csv` | CSV UTF-8 có dấu (`60` dòng × `10` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `urbanmate_messy_ops_policy_notes.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `urbanmate_customer_requests_raw.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Request_ID` | Chuỗi ký tự | `UBM_REQ_001` |
| `Channel` | Chuỗi ký tự | `Facebook Inbox` |
| `Product_Line` | Chuỗi ký tự | `Tất Thể Thao Kháng Khuẩn` |
| `Customer_Intent` | Chuỗi ký tự | `Đổi kích cỡ tất chưa mở hộp` |
| `Order_Days_Ago` | Số nguyên | `12` |
| `Common_Prompt_Flaw` | Chuỗi ký tự | `Thiếu bối cảnh đơn hàng` |
| `Raw_Prompt_Score_10` | Số thực | `4.1` |
| `Structured_RCTCO_Score_10` | Số thực | `9.0` |
| `Resolution_SLA_Hours` | Số nguyên | `4` |
| `Order_Value_VND` | Số nguyên | `574000` |
| `Customer_Raw_Message` | Chuỗi ký tự | `[Mã đơn #UBM2401] Mình mới nhận áo tuần trước, mặc thử lên người thấy hơi chậ...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **120 dòng** × **11 cột**.
- **Trường `Order_Days_Ago`:** `SUM = 3,523.00` | `AVERAGE = 29.36`.
- **Trường `Raw_Prompt_Score_10`:** `SUM = 504.30` | `AVERAGE = 4.20`.
- **Trường `Structured_RCTCO_Score_10`:** `SUM = 1,071.90` | `AVERAGE = 8.93`.
- **Trường `Resolution_SLA_Hours`:** `SUM = 1,104.00` | `AVERAGE = 9.20`.
- **Trường `Order_Value_VND`:** `SUM = 55,380,000.00` | `AVERAGE = 461,500.00`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `urbanmate_b2b_and_product_specs.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Spec_ID` | Chuỗi ký tự | `UBM_B2B_001` |
| `SKU_Code` | Chuỗi ký tự | `UBM_SKU_01` |
| `Product_Name` | Chuỗi ký tự | `Áo Thun Nam ActiveCool` |
| `Material_Composition` | Chuỗi ký tự | `55% Sorona + 45% Polyester thoáng khí nhanh khô` |
| `Available_Sizes` | Chuỗi ký tự | `S, M, L, XL, 2XL, 3XL` |
| `Listed_Price_VND` | Số nguyên | `299000` |
| `Return_Window_Days` | Số nguyên | `60` |
| `Special_Policy_Condition` | Chuỗi ký tự | `Đổi trả miễn phí 60 ngày khi chưa giặt và không bám mùi lạ` |
| `B2B_Client_Segment` | Chuỗi ký tự | `Công ty Công nghệ` |
| `B2B_Order_Qty` | Số nguyên | `80` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **60 dòng** × **10 cột**.
- **Trường `Listed_Price_VND`:** `SUM = 18,340,000.00` | `AVERAGE = 305,666.67`.
- **Trường `Return_Window_Days`:** `SUM = 3,600.00` | `AVERAGE = 60.00`.
- **Trường `B2B_Order_Qty`:** `SUM = 9,180.00` | `AVERAGE = 153.00`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 05 - Thực hành Prompting nâng cao
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Công ty Cổ phần Thực phẩm & Dinh dưỡng NutriPure (doanh nghiệp FMCG giả định)
- **Mô tả trọng tâm:** Bảng 150 đề bài chiến dịch đa bước + 90 bản ghi đối soát KPI vùng + Hồ sơ thông số dinh dưỡng & quy chuẩn truyền thông.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `nutripure_product_launch_inputs.csv` | CSV UTF-8 có dấu (`150` dòng × `11` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `nutripure_survey_kpi_and_horeca.csv` | CSV UTF-8 có dấu (`90` dòng × `10` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `nutripure_nutrition_and_ad_compliance_pack.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `nutripure_product_launch_inputs.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Brief_ID` | Chuỗi ký tự | `NTP_BR_001` |
| `Product_Line` | Chuỗi ký tự | `Sữa Tươi Trang Trại Xanh 180ml` |
| `Target_Segment` | Chuỗi ký tự | `Sinh viên & Gen Z năng động` |
| `Distribution_Channel` | Chuỗi ký tự | `Video ngắn TikTok` |
| `Chain_Step_Count` | Số nguyên | `3` |
| `Draft_Budget_Mil_VND` | Số nguyên | `15` |
| `Fact_Check_Score_10` | Số thực | `8.8` |
| `Reusable_Template_Ready` | Chuỗi ký tự | `Sẵn sàng tái sử dụng` |
| `Estimated_Conversion_Pct` | Số thực | `4.73` |
| `Target_Unit_Cost_VND` | Số nguyên | `36000` |
| `Campaign_KPI_Constraint` | Chuỗi ký tự | `Tăng nhận diện dòng ít đường, giữ chi phí thu hút đơn dùng thử <= 42.000đ / N...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **150 dòng** × **11 cột**.
- **Trường `Chain_Step_Count`:** `SUM = 599.00` | `AVERAGE = 3.99`.
- **Trường `Draft_Budget_Mil_VND`:** `SUM = 6,750.00` | `AVERAGE = 45.00`.
- **Trường `Fact_Check_Score_10`:** `SUM = 1,352.10` | `AVERAGE = 9.01`.
- **Trường `Estimated_Conversion_Pct`:** `SUM = 690.86` | `AVERAGE = 4.61`.
- **Trường `Target_Unit_Cost_VND`:** `SUM = 7,200,000.00` | `AVERAGE = 48,000.00`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `nutripure_survey_kpi_and_horeca.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Record_ID` | Chuỗi ký tự | `NTP_KPI_001` |
| `Quarter` | Chuỗi ký tự | `Q1_2026` |
| `SKU_Name` | Chuỗi ký tự | `Sữa Tươi Trang Trại Xanh 180ml` |
| `Sales_Region` | Chuỗi ký tự | `Miền Bắc` |
| `Target_Revenue_Mil_VND` | Số thực | `1152.0` |
| `Actual_Revenue_Mil_VND` | Số thực | `1267.2` |
| `Target_Store_Coverage_Pct` | Số nguyên | `88` |
| `Actual_Store_Coverage_Pct` | Số nguyên | `92` |
| `Horeca_Milk_Cost_Per_Cup_VND` | Số nguyên | `4800` |
| `Regional_Supervisor_Field_Note` | Chuỗi ký tự | `[Báo cáo vùng #01] Vượt chỉ tiêu nhờ combo bữa sáng tiện lợi gần khu trường đ...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **90 dòng** × **10 cột**.
- **Trường `Target_Revenue_Mil_VND`:** `SUM = 114,750.00` | `AVERAGE = 1,275.00`.
- **Trường `Actual_Revenue_Mil_VND`:** `SUM = 113,550.00` | `AVERAGE = 1,261.67`.
- **Trường `Target_Store_Coverage_Pct`:** `SUM = 8,070.00` | `AVERAGE = 89.67`.
- **Trường `Actual_Store_Coverage_Pct`:** `SUM = 7,785.00` | `AVERAGE = 86.50`.
- **Trường `Horeca_Milk_Cost_Per_Cup_VND`:** `SUM = 486,000.00` | `AVERAGE = 5,400.00`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

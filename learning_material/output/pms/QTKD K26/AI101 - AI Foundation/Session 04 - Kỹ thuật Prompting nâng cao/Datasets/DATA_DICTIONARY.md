# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 04 - Kỹ thuật Prompting nâng cao
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Công ty Cổ phần Bán lẻ Điện máy ElectroMart (hệ thống giả định gồm chuỗi ElectroMobile & ElectroHome)
- **Mô tả trọng tâm:** Bảng 140 hồ sơ bảo hành (tách rõ kết quả phân loại Đúng/Sai để tính Accuracy toàn tập và điểm Rubric từng ca) + 80 danh mục hàng hóa + Quy chế hậu mãi.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `electromart_warranty_reviews_cases.csv` | CSV UTF-8 có dấu (`140` dòng × `12` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `electromart_catalog_and_installment_messy.csv` | CSV UTF-8 có dấu (`80` dòng × `6` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `electromart_warranty_policy_reference_pack.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `electromart_warranty_reviews_cases.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Case_ID` | Chuỗi ký tự | `ELM_CS_001` |
| `Store_Brand` | Chuỗi ký tự | `ElectroMobile` |
| `Product_Group` | Chuỗi ký tự | `Điện thoại thông minh` |
| `Warranty_Scenario` | Chuỗi ký tự | `Báo lỗi màn hình (cần đối chiếu mốc 30 ngày)` |
| `Purchase_Days_Elapsed` | Số nguyên | `45` |
| `Prompt_Technique` | Chuỗi ký tự | `Zero-shot` |
| `Is_Correct_Classification` | Số nguyên | `0` |
| `Rubric_Quality_Score_10` | Số thực | `5.6` |
| `Hallucination_Detected` | Số nguyên | `0` |
| `Verification_Status` | Chuỗi ký tự | `Cần chỉnh sửa Prompt` |
| `Has_Drop_Insurance` | Chuỗi ký tự | `Không mua kèm` |
| `Customer_Symptom_Note` | Chuỗi ký tự | `[Phiếu #3101] Màn hình xuất hiện sọc dọc sát mép phải dù máy không rơi cấn, k...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **140 dòng** × **12 cột**.
- **Trường `Purchase_Days_Elapsed`:** `SUM = 14,630.00` | `AVERAGE = 104.50`.
- **Trường `Is_Correct_Classification`:** `SUM = 117.00` | `AVERAGE = 0.84`.
- **Trường `Rubric_Quality_Score_10`:** `SUM = 1,200.00` | `AVERAGE = 8.57`.
- **Trường `Hallucination_Detected`:** `SUM = 11.00` | `AVERAGE = 0.08`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `electromart_catalog_and_installment_messy.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Item_Row_ID` | Chuỗi ký tự | `ELM_CAT_001` |
| `Supplier_Raw_Code` | Chuỗi ký tự | `NCC_GD_01_01` |
| `Messy_Supplier_Product_Title` | Chuỗi ký tự | `Nồi chiên không dầu AeroChef XL 6,2 lít đen chính hãng - Lô 2` |
| `Standard_3Level_Category_Tree` | Chuỗi ký tự | `Gia dụng nhà bếp > Nồi chiên không dầu > Dung tích trên 5 lít` |
| `Installment_Partner_Plan` | Chuỗi ký tự | `Trả góp 0% kỳ hạn 6 tháng` |
| `Technical_And_Finance_Rule` | Chuỗi ký tự | `Trả trước 30%, bảo hiểm khoản vay tùy chọn không bắt buộc` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **80 dòng** × **6 cột**.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

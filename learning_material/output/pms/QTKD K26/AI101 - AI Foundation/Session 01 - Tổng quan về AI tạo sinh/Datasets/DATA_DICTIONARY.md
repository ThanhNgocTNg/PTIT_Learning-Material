# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 01 - Tổng quan về AI tạo sinh
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Công ty Cổ phần Bán lẻ NovaCare (doanh nghiệp giả định vận hành chuỗi công nghệ NovaTech & Nhà thuốc Bình An)
- **Mô tả trọng tâm:** Tập 120 đầu việc rà soát phân quyền AI + 60 hồ sơ thực hành bảo vệ PII theo Luật 91/2025/QH15 + Gói chứng từ đa phương thức.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `novacare_ai_usecases_audit.csv` | CSV UTF-8 có dấu (`120` dòng × `12` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `novacare_tickets_pii_drill.csv` | CSV UTF-8 có dấu (`60` dòng × `8` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `novacare_supplier_invoices_multimodal_pack.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `novacare_ai_usecases_audit.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Task_ID` | Chuỗi ký tự | `NCR_AI_001` |
| `Department` | Chuỗi ký tự | `CSKH NovaTech` |
| `Business_Task` | Chuỗi ký tự | `Tóm tắt lịch sử phản hồi khiếu nại bảo hành đã khử định danh` |
| `Input_Modality` | Chuỗi ký tự | `Văn bản` |
| `PII_Sensitivity` | Chuỗi ký tự | `Không chứa PII` |
| `Hallucination_Risk` | Chuỗi ký tự | `Thấp` |
| `Recommended_Governance` | Chuỗi ký tự | `Cấp 1: AI tạo bản nháp - Nhân sự biên tập` |
| `Manual_Time_Min` | Số nguyên | `40` |
| `AI_Assisted_Time_Min` | Số nguyên | `18` |
| `Time_Saved_Min` | Số nguyên | `22` |
| `Store_Or_Unit` | Chuỗi ký tự | `NovaTech Cầu Giấy` |
| `Sample_Operational_Case` | Chuỗi ký tự | `[Ca #001] Tổng hợp 15 cuộc chat đã giả danh hóa khách hỏi nâng cấp RAM laptop...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **120 dòng** × **12 cột**.
- **Trường `Manual_Time_Min`:** `SUM = 5,300.00` | `AVERAGE = 44.17`.
- **Trường `AI_Assisted_Time_Min`:** `SUM = 3,040.00` | `AVERAGE = 25.33`.
- **Trường `Time_Saved_Min`:** `SUM = 2,260.00` | `AVERAGE = 18.83`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `novacare_tickets_pii_drill.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Ticket_ID` | Chuỗi ký tự | `NCR_DRILL_001` |
| `Business_Unit` | Chuỗi ký tự | `Nhà thuốc Bình An` |
| `Raw_Input_Snippet` | Chuỗi ký tự | `[Mã ca #001] Khách gửi ảnh đơn thuốc huyết áp kèm họ tên Nguyễn Văn M (SĐT 09...` |
| `Modality` | Chuỗi ký tự | `Hình ảnh + Văn bản` |
| `PII_Risk_Class` | Chuỗi ký tự | `Dữ liệu cá nhân nhạy cảm (Y tế)` |
| `Governance_Decision` | Chuỗi ký tự | `Cấm tải lên AI công cộng - Dược sĩ xử lý 100%` |
| `Baseline_Manual_Min` | Số nguyên | `38` |
| `Target_Quality_Gate` | Chuỗi ký tự | `Kiểm soát PII nhạy cảm & thẩm quyền y tế` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **60 dòng** × **8 cột**.
- **Trường `Baseline_Manual_Min`:** `SUM = 2,180.00` | `AVERAGE = 36.33`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

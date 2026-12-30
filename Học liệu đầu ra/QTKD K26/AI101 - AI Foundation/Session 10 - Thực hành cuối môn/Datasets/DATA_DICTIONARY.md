# TỪ ĐIỂN DỮ LIỆU & BẢN ĐỒ TÀI NGUYÊN THỰC HÀNH (DATA DICTIONARY)

## 1. Thông tin chung — Session 10 - Thực hành cuối môn
- **Học phần:** `AI101` — AI Foundation
- **Doanh nghiệp mô phỏng xuyên suốt:** Tập đoàn Tiêu dùng & Bán lẻ Đa ngành VinaHorizon (hệ sinh thái giả định gồm FreshMart, HorizonFoods, TeaHouse, BioFresh)
- **Mô tả trọng tâm:** Ngân hàng 160 kịch bản kiểm chuẩn Final Project + Bảng 80 quy tắc chiết khấu & hội viên 4 đơn vị + Hồ sơ chính sách VinaHorizon Group.

<div class="overflow-x-auto">

| STT | Tên tệp tài nguyên | Định dạng & Quy mô | Vai trò trong học tập |
| :---: | :--- | :---: | :--- |
| **1** | `vinahorizon_capstone_chatbot_benchmark.csv` | CSV UTF-8 có dấu (`160` dòng × `9` cột) | Dữ liệu chính cho ví dụ Bài đọc, **BTTH** tại lớp và nhóm **BTVN** phân tích tổng hợp. |
| **2** | `vinahorizon_4bu_calculation_tables.csv` | CSV UTF-8 có dấu (`80` dòng × `7` cột) | Dữ liệu mở rộng đa điều kiện cho **BTVN** xử lý ca biên, khử PII và đối soát bảng tính. |
| **3** | `vinahorizon_4bu_official_policy_packs.md` | Markdown UTF-8 | Văn bản quy chế giả định / bản nháp thô để thực hành làm sạch tài liệu và nạp vào Gemini Gems. |

</div>

## 2. Đặc tả cấu trúc & Chỉ số đối soát Tệp 1: `vinahorizon_capstone_chatbot_benchmark.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Benchmark_ID` | Chuỗi ký tự | `VHG_CAP_001` |
| `Business_Unit` | Chuỗi ký tự | `FreshMart CSKH Bán lẻ` |
| `Test_Dimension` | Chuỗi ký tự | `Hỏi đáp chính sách trong phạm vi KB` |
| `Expected_Behavior` | Chuỗi ký tự | `Trích dẫn đúng điều khoản KB & hỏi đủ thông số` |
| `UAT_Rubric_Score_10` | Số thực | `9.0` |
| `Hallucination_Count` | Số nguyên | `0` |
| `Latency_Sec` | Số thực | `2.0` |
| `Benchmark_Status` | Chuỗi ký tự | `Đạt chuẩn nghiệm thu` |
| `Simulated_Test_Prompt` | Chuỗi ký tự | `[FreshMart CSKH Bán lẻ - #001] Cho mình hỏi điều kiện đổi trả thực phẩm tươi ...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 1)
- **Quy mô bản ghi (`COUNT`):** **160 dòng** × **9 cột**.
- **Trường `UAT_Rubric_Score_10`:** `SUM = 1,501.60` | `AVERAGE = 9.38`.
- **Trường `Hallucination_Count`:** `SUM = 0.00` | `AVERAGE = 0.00`.
- **Trường `Latency_Sec`:** `SUM = 412.00` | `AVERAGE = 2.58`.

## 3. Đặc tả cấu trúc & Chỉ số đối soát Tệp 2: `vinahorizon_4bu_calculation_tables.csv`

<div class="overflow-x-auto">

| Tên trường | Kiểu dữ liệu | Giá trị mẫu tiêu biểu |
| :--- | :---: | :--- |
| `Rule_ID` | Chuỗi ký tự | `VHG_RULE_001` |
| `Business_Unit` | Chuỗi ký tự | `HorizonFoods Đại lý Tạp hóa GT` |
| `Policy_Tier_Or_Module` | Chuỗi ký tự | `Bậc Bạc GT #02` |
| `Qualification_Condition` | Chuỗi ký tự | `Doanh số nhập hàng chuẩn từ 10 đến dưới 25 triệu VNĐ/tháng` |
| `Discount_Or_Rebate_Pct` | Số thực | `3.0` |
| `Fixed_Bonus_Or_Cap_VND` | Số nguyên | `300000` |
| `Exception_And_Safety_Rule` | Chuỗi ký tự | `Thưởng trưng bày 300.000đ chỉ cộng khi duyệt đủ 2 ảnh kệ trên ứng dụng trước ...` |

</div>

### Chỉ số đối soát chuẩn (Control Totals — Tệp 2)
- **Quy mô bản ghi (`COUNT`):** **80 dòng** × **7 cột**.
- **Trường `Discount_Or_Rebate_Pct`:** `SUM = 655.00` | `AVERAGE = 8.19`.
- **Trường `Fixed_Bonus_Or_Cap_VND`:** `SUM = 11,650,000.00` | `AVERAGE = 145,625.00`.

*Ghi chú: Toàn bộ doanh nghiệp, quy chế và dữ liệu trên là giả định phục vụ mục đích học tập.*

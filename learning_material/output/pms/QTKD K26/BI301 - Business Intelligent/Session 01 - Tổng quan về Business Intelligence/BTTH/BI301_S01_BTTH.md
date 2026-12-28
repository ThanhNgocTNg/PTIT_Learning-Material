# Bài thực hành: Phân tích Data-to-Decision tại Uniqlo

## 1. Mục tiêu thực hành (Learning Objectives)
Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3)**: Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Uniqlo.
* **Mức độ Phân tích (Bloom Level 4)**: Tính toán chính xác các chỉ số cốt lõi.

## 2. Tình huống thực hành (Business Scenario)
**Vai trò:** Data Analyst

**Bối cảnh & Tình huống:** 
Uniqlo áp dụng triết lý LifeWear, tập trung vào công nghệ sợi vải và tối ưu chi phí qua phân tích dữ liệu.
Dòng áo khoác AIRism chống UV bất ngờ bị chê ở khu vực miền Bắc do chất vải không cản được gió lạnh.

## 3. Dữ liệu đầu vào mô phỏng (Dataset / Raw Data)
| Mã SP | Dòng | Khu Vực | Mùa | Lượt Xem | Lượt Mua | Tỷ Lệ Đổi Trả |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| U11 | AIRism | Miền Nam | Thu Đông | 500k | 50k | 1% |
| U11 | AIRism | Miền Bắc | Thu Đông | 600k | 80k | 45% |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 4. Hướng dẫn thực hành từng bước (Step-by-step Execution)
- **Bước 1:** Trích xuất Data về Lượt mua và Lượt trả của Miền Bắc.
- **Bước 2:** Tính toán Information (Tỷ lệ chuyển đổi và Tỷ lệ trả hàng).
- **Bước 3:** Đào sâu Insight (Tại sao ngoài Bắc lại trả hàng nhiều vào mùa Thu Đông?).
- **Bước 4:** Đưa ra Decision (Đề xuất luân chuyển hàng tồn kho vào lại Miền Nam).

## 5. Sản phẩm đầu ra kỳ vọng (Deliverables)
- Nộp 01 File Markdown (.md) chứa báo cáo phân tích

## 6. Tiêu chí đánh giá (Practical Lab Rubric)
- **Tiêu chí 1: Khai phá dữ liệu (3.0 điểm)**
  + Trích xuất số liệu chính xác (1.5 điểm)
  + Tính đúng CR và Return Rate (1.5 điểm)
- **Tiêu chí 2: Đúc kết Insight (4.0 điểm)**
  + Chỉ ra sai lầm khi phân phối áo làm mát vào mùa lạnh miền Bắc (4.0 điểm)
- **Tiêu chí 3: Ra quyết định (3.0 điểm)**
  + Đề xuất điều phối hàng hóa hợp lý (3.0 điểm)

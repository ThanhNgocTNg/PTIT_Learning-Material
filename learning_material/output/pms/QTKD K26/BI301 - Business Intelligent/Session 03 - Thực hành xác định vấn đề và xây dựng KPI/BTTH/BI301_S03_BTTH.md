# Bài thực hành: Thiết kế Cây KPI tại Highlands Coffee

## 1. Mục tiêu thực hành (Learning Objectives)
Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3)**: Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Highlands Coffee.
* **Mức độ Phân tích (Bloom Level 4)**: Tính toán chính xác các chỉ số cốt lõi.

## 2. Tình huống thực hành (Business Scenario)
**Vai trò:** Data Analyst

**Bối cảnh & Tình huống:** 
Highlands Coffee đang đối mặt với việc giá nguyên vật liệu đầu vào tăng cao, bào mòn lợi nhuận.
Giám đốc vận hành muốn cắt giảm chi phí mà không làm giảm chất lượng đồ uống.

## 3. Dữ liệu đầu vào mô phỏng (Dataset / Raw Data)
| Hạng mục | Tỷ trọng Chi phí | Mức tăng giá so với năm trước | Tỷ lệ hao hụt |
| :--- | :--- | :--- | :--- |
| Cà phê hạt | 30% | +15% | 2% |
| Ly nhựa/ống hút| 15% | +5% | 8% |
| Sữa/Đường | 25% | +10% | 5% |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 4. Hướng dẫn thực hành từng bước (Step-by-step Execution)
- **Bước 1:** Phân tích hạng mục có chi phí và hao hụt bất thường nhất.
- **Bước 2:** Vẽ Cây KPI phân rã Lợi Nhuận (Profit = Revenue - Cost). Nhấn mạnh nhánh Cost.
- **Bước 3:** Đặt 3 câu hỏi kinh doanh (Business Questions) để tìm nguyên nhân hao hụt ly nhựa.
- **Bước 4:** Đề xuất 1 Business Rule để quản lý chặt việc tiêu hao ly nhựa tại cửa hàng.

## 5. Sản phẩm đầu ra kỳ vọng (Deliverables)
- Nộp 01 File Markdown (.md) chứa báo cáo phân tích

## 6. Tiêu chí đánh giá (Practical Lab Rubric)
- **Tiêu chí 1: Phân tích Dữ liệu (3.0 điểm)**
  + Nhận diện đúng Ly nhựa có tỷ lệ hao hụt cao nhất (8%) (3.0 điểm)
- **Tiêu chí 2: Vẽ KPI Tree (4.0 điểm)**
  + Phân rã đúng 2 nhánh Revenue và Cost (2.0 điểm)
  + Phân rã sâu nhánh Cost thành Nguyên liệu và Bao bì (2.0 điểm)
- **Tiêu chí 3: Hành động (3.0 điểm)**
  + Câu hỏi BQ sắc bén (1.5 điểm)
  + Business rule khả thi trên hệ thống POS (1.5 điểm)

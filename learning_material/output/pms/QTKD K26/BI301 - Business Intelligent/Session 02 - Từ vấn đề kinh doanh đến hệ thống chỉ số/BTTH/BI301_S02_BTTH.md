# Bài thực hành: Phân rã Chỉ số Vận hành tại Spotify

## 1. Mục tiêu thực hành (Learning Objectives)
Sau khi hoàn thành bài thực hành này, sinh viên đạt được các chuẩn đầu ra sau:
* **Mức độ Vận dụng (Bloom Level 3)**: Khai thác và xử lý dữ liệu thực tế tại doanh nghiệp Spotify.
* **Mức độ Phân tích (Bloom Level 4)**: Tính toán chính xác các chỉ số cốt lõi.

## 2. Tình huống thực hành (Business Scenario)
**Vai trò:** Data Analyst

**Bối cảnh & Tình huống:** 
Spotify cung cấp dịch vụ nghe nhạc trực tuyến. Họ đo lường mức độ tương tác thông qua thời gian nghe.
Số lượng người dùng gia tăng nhưng doanh thu từ quảng cáo (Ad-supported) lại giảm do thời lượng nghe nhạc (Listening Hours) sụt giảm.

## 3. Dữ liệu đầu vào mô phỏng (Dataset / Raw Data)
| Khu Vực | Tháng | Số User Miễn Phí | Giờ Nghe TB | Lượt Bỏ Qua Quảng Cáo | Doanh Thu Quảng Cáo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Bắc Mỹ | T9 | 10M | 45 giờ | 80% | 5M USD |
| Bắc Mỹ | T10| 11M | 30 giờ | 95% | 3M USD |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 4. Hướng dẫn thực hành từng bước (Step-by-step Execution)
- **Bước 1:** Tính chỉ số Doanh thu / Giờ nghe.
- **Bước 2:** Vẽ nhánh nhân quả giải thích tại sao User tăng mà Doanh thu giảm.
- **Bước 3:** Phân loại Leading và Lagging Indicator trong tập dữ liệu.
- **Bước 4:** Đề xuất 1 chỉ số KPI mới để theo dõi chất lượng Playlist của Spotify.

## 5. Sản phẩm đầu ra kỳ vọng (Deliverables)
- Nộp 01 File Markdown (.md) chứa báo cáo phân tích

## 6. Tiêu chí đánh giá (Practical Lab Rubric)
- **Tiêu chí 1: Tính toán (3.0 điểm)**
  + Tính đúng Doanh thu / Giờ nghe T9 và T10 (3.0 điểm)
- **Tiêu chí 2: KPI Tree (4.0 điểm)**
  + Giải thích sự nghịch lý: User tăng nhưng chất lượng tương tác (Giờ nghe) giảm (4.0 điểm)
- **Tiêu chí 3: Leading & Metric mới (3.0 điểm)**
  + Chỉ định Lượt bỏ qua quảng cáo là Leading Indicator (1.5 điểm)
  + Đề xuất KPI mới (1.5 điểm)

# Bài tập về nhà: Milestone 1 - Xây dựng cây chỉ số đo lường hiệu suất (KPI Driver Tree) cho ngành hàng sữa

## 1. Mục tiêu bài tập
- Vận dụng kiến thức về Chẩn đoán nguyên nhân biến động hiệu suất kinh doanh và phân tích PVM vào giải quyết bài toán kinh doanh cụ thể tại doanh nghiệp Vinamilk.
- Rèn luyện kỹ năng phối hợp công cụ phân tích dữ liệu cùng AI Agent nhằm tự động hóa quy trình tác nghiệp và đảm bảo tính chính xác 100% của số liệu.
- Hoàn thành đầy đủ các yêu cầu kỹ thuật và xuất bản sản phẩm phân tích đạt chuẩn trong thời gian tối đa 60 phút.

## 2. Bối cảnh nghiệp vụ
Tại doanh nghiệp Vinamilk, bộ phận Phân tích Dữ liệu và Hỗ trợ Ra quyết định đang triển khai giai đoạn 1 của dự án nâng cao năng lực quản trị thông minh. Với quy mô vận hành lớn và khối lượng dữ liệu phát sinh liên tục hàng ngày, đội ngũ chuyên viên cần xây dựng quy trình phân tích chuẩn mực, có khả năng tự động hóa cao và hạn chế tối đa sai sót do thao tác thủ công. Trong bài tập này, sinh viên đóng vai trò là Chuyên viên Phân tích Dữ liệu (Data Analyst) phụ trách xử lý tập dữ liệu nghiệp vụ thực tế, áp dụng các nguyên tắc phân tích khoa học để đưa ra các nhận định sắc bén và khuyến nghị hành động thiết thực cho ban quản lý.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1-bPd9C0ngc6a2k4HKMEq0pYZkfHgvYqR)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`vinamilk_sales_pvm_q3.csv`** *(270 dòng, 20 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1fXFDEk8fPjfQuwSdl-PAcVUNDyyzLKGojzgbT8c3QBk/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1BjtrEJiwlMM8RX8jS9s2SAt1C77Cga9v/view)
  - **`vinamilk_cogs_packaging_q3.csv`** *(270 dòng, 19 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1r4GfbdA-IPnTYee3TTbYLV5wKHHZkzgfzaXd8qBljlI/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1G5qsalaunFbwa33vZ6e0WTDDs0TMmOZT/view)
  - **`vinamilk_market_benchmarks.csv`** *(30 dòng, 6 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1kue653xJQlV8lQeeaOVwwmkS521VK34_uuBV7pfu2qo/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1BKo8BddE7DtRdbA1qE9OPx066iXj3bSa/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1KTgQakOu0V4d5nT9b3ucvYXopMQzGInZ/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `vinamilk_sales_pvm_q3.csv` (5/270 dòng đầu)
| record_id | month_period | region | channel | product_category | product_name | budget_volume_units | actual_volume_units |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| PVM_0001 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi tiet trung 100% (Thung 48 hop 180ml) | 10,850 | 11,651 |
| PVM_0002 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi Organic cao cap (Thung 12 hop 1L) | 4,565 | 4,185 |
| PVM_0003 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua an Vinamilk Co Duong (Thung 48 hu 100g) | 8,831 | 9,344 |
| PVM_0004 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua uong men song Probi (Thung 50 chai) | 5,375 | 4,993 |
| PVM_0005 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua bot | Sua bot Dielac Alpha Gold (Lon 850g) | 4,470 | 4,132 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `vinamilk_cogs_packaging_q3.csv` (5/270 dòng đầu)
| cost_record_id | record_id | month_period | region | channel | product_category | product_name | packaging_type |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| COGS_0001 | PVM_0001 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi tiet trung 100% (Thung 48 hop 180ml) | Hop giay Tetra Pak 6 lop |
| COGS_0002 | PVM_0002 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi Organic cao cap (Thung 12 hop 1L) | Hop giay Tetra Pak Sinh hoc |
| COGS_0003 | PVM_0003 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua an Vinamilk Co Duong (Thung 48 hu 100g) | Hu nhua PP & Mang nhom |
| COGS_0004 | PVM_0004 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua uong men song Probi (Thung 50 chai) | Chai nhua HDPE khang khuan |
| COGS_0005 | PVM_0005 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua bot | Sua bot Dielac Alpha Gold (Lon 850g) | Lon thiec cao cap nap nhua |

#### Bảng 3.3: Trích xuất mẫu dữ liệu `vinamilk_market_benchmarks.csv` (5/30 dòng đầu)
| region | product_category | vinamilk_market_share_pct | market_growth_rate_pct | competitor_price_index | channel_penetration_pct |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mien Bac | Sua Nuoc | 48.5 | 7 | 0.97 | 81.5 |
| Mien Bac | Sua Chua | 44.6 | 3.34 | 0.97 | 75.2 |
| Mien Bac | Sua Dac | 43.3 | 2.94 | 1.05 | 65.2 |
| Mien Bac | Sua Bot | 50.6 | 5.11 | 0.93 | 91.2 |
| Mien Bac | Nuoc Giai Khat | 54.9 | 5.93 | 1.08 | 65.1 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
- **Tệp `vinamilk_sales_pvm_q3.csv` (270 dòng):**
  - Tổng Doanh thu kế hoạch (`SUM(budget_revenue_bil)`): **489.10 tỷ VNĐ**
  - Tổng Doanh thu thực tế (`SUM(actual_revenue_bil)`): **507.90 tỷ VNĐ** *(tăng nhẹ **+3.84%**)*
  - Tổng chênh lệch doanh thu (`SUM(total_variance_bil)`): **+18.79 tỷ VNĐ**, gồm:
    + Biến động do Sản lượng (`SUM(volume_variance_bil)`): **+21.67 tỷ VNĐ**
    + Biến động do Cơ cấu Mix (`SUM(mix_variance_bil)`): **+2.87 tỷ VNĐ**
    + Biến động do Giá bán (`SUM(price_variance_bil)`): **-5.75 tỷ VNĐ**
  - Biên lợi nhuận gộp kế hoạch vs thực tế: **43.68%** → **41.88%** *(sụt giảm đúng **-1.80 điểm phần trăm**)*
- **Tệp `vinamilk_cogs_packaging_q3.csv` (270 dòng):**
  - Tổng Giá vốn kế hoạch vs thực tế: **275.45 tỷ VNĐ** → **295.18 tỷ VNĐ**
  - Chi phí nguyên liệu sữa thô: **180.74 tỷ VNĐ** → **183.96 tỷ VNĐ**
  - Chi phí bao bì đóng gói: **66.16 tỷ VNĐ** → **80.63 tỷ VNĐ** *(đơn giá bao bì bình quân tăng **+15.18%**, tổng chi phí bao bì tăng **+21.87%**)*
  - Chi phí nhân công trực tiếp: **28.55 tỷ VNĐ** → **30.60 tỷ VNĐ**

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiếp nhận và tiền kiểm tra dữ liệu (15 phút)**
  - Tải tệp dữ liệu vào không gian làm việc của AI Agent.
  - Kiểm tra số lượng dòng, số lượng cột và đối chiếu kiểu dữ liệu của từng trường với tài liệu đặc tả.
  - Phát hiện các bất thường ban đầu (nếu có) như giá trị bị thiếu, định dạng không đồng nhất hoặc các bản ghi ngoại lai.
- **Nhiệm vụ 2: Thực thi quy trình phân tích trọng tâm theo Milestone 1 (30 phút)**
  - Áp dụng các phương pháp và công cụ chuyên môn phù hợp để giải quyết yêu cầu kỹ thuật của bài toán: Xây dựng cây chỉ số đo lường hiệu suất (KPI Driver Tree) cho ngành hàng sữa.
  - Tính toán chính xác các chỉ số định lượng, đối soát tổng số liệu và xây dựng các bảng biểu hoặc biểu đồ minh họa rõ ràng.
  - Phân tích nguyên nhân đằng sau các diễn biến số liệu và rút ra ít nhất 02 nhận định kinh doanh then chốt.
- **Nhiệm vụ 3: Đóng gói kết quả và đề xuất khuyến nghị quản trị (15 phút)**
  - Tổng hợp toàn bộ quá trình phân tích thành một báo cáo súc tích, tuân thủ nguyên tắc trình bày mạch lạc và hướng tới đối tượng người đọc.
  - Đưa ra khuyến nghị hành động cụ thể cho ban điều hành Vinamilk, nêu rõ thứ tự ưu tiên, nguồn lực cần thiết và tác động tài chính kỳ vọng.

## 5. Yêu cầu sản phẩm bàn giao
- Tệp báo cáo kết quả thực hành định dạng Markdown hoặc PDF có cấu trúc hoàn chỉnh gồm 3 phần: (1) Tóm tắt phương pháp và kết quả tính toán, (2) Nhận định chuyên sâu kèm minh chứng số liệu, (3) Khuyến nghị hành động.
- Tệp dữ liệu đầu ra đã được làm sạch hoặc bảng chỉ số tổng hợp (định dạng CSV hoặc Excel) nếu bài thực hành có yêu cầu xuất bản dữ liệu.
- Ảnh chụp màn hình minh chứng các bước phối hợp thao tác cùng AI Agent trong quá trình thực hiện nhiệm vụ.

## 6. Hướng dẫn nộp bài
- Sinh viên đóng gói toàn bộ sản phẩm bàn giao vào một thư mục đặt tên theo định dạng chuẩn: `DA301_S05_BTVN_M1_BT1_[MãSinhViên]`.
- Nén thư mục thành tệp định dạng `.zip` và tải lên đúng vị trí quy định trên cổng hệ thống học tập LMS trước hạn chót được thông báo.
- Đảm bảo quyền truy cập tệp ở chế độ công khai để giảng viên và trợ giảng có thể tải về chấm điểm thuận tiện.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
- Tiêu chí 1 - Mức độ hoàn thành quy trình kỹ thuật và độ chính xác số liệu (Đánh giá tối đa 4.0 điểm):
  - Tiếp nhận và xử lý đầy đủ các trường dữ liệu theo đúng yêu cầu đề bài (1.0 điểm).
  - Kết quả tính toán các chỉ số thống kê, bảng số liệu và biểu đồ hoàn toàn chính xác, không có sai số số học (2.0 điểm).
  - Thao tác công cụ mượt mà, lưu vết đầy đủ các bước thực hiện trong báo cáo (1.0 điểm).
- Tiêu chí 2 - Độ sâu sắc của nhận định kinh doanh và chất lượng khuyến nghị (Đánh giá tối đa 4.0 điểm):
  - Nhận định chỉ ra đúng bản chất nguyên nhân, dựa trên bằng chứng dữ liệu xác thực, không suy diễn cảm tính (2.0 điểm).
  - Đề xuất được giải pháp hành động khả thi, phù hợp với bối cảnh kinh doanh thực tế của doanh nghiệp (2.0 điểm).
- Tiêu chí 3 - Kỹ năng trình bày và tính chuyên nghiệp của hồ sơ nộp bài (Đánh giá tối đa 2.0 điểm):
  - Báo cáo có bố cục mạch lạc, văn phong chuẩn mực kinh doanh, không lỗi chính tả (1.0 điểm).
  - Đặt tên tệp đúng quy cách, đóng gói sản phẩm ngăn nắp và nộp bài đúng hạn quy định (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

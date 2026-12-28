# Bài tập về nhà: Thiết kế Ma trận kiểm chứng và loại trừ nguyên nhân gốc rễ cho sự suy giảm biên lãi gộp tại Vinamilk

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S05_BTVN_M4_BT2`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 05 - Advanced Business Analytics & Diagnostic Reasoning
- **Mức độ:** Mức 4: Sáng tạo (ST - Giỏi)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Vinamilk, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Chuyên gia Tư vấn Chiến lược Kinh doanh (Business Diagnostic Consultant) tại Vinamilk.
- **Tình huống phát sinh:** Khi phát hiện biên lợi nhuận gộp (`gross_margin_pct`) tại một số phân khúc giảm so với chuẩn, phòng kinh doanh và phòng cung ứng đưa ra nhiều giả thuyết trái chiều (giảm giá bán để giữ sản lượng, dịch chuyển cơ cấu sang dòng biên lãi thấp, hoặc biến động chi phí vùng).
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 05):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/1-bPd9C0ngc6a2k4HKMEq0pYZkfHgvYqR)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`vinamilk_monthly_kpi_summary.csv`** *(120 dòng, 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1BuBrOBWavJFO0UQL4rgvB5Gad_D7bLK6ECg0S0LmsIc/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/19fXXrZk1z-gAHHlMUsbDhpViOV0Zw71w/view)
  - **`vinamilk_cogs_packaging_q3.csv`** *(270 dòng, 19 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/1r4GfbdA-IPnTYee3TTbYLV5wKHHZkzgfzaXd8qBljlI/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1G5qsalaunFbwa33vZ6e0WTDDs0TMmOZT/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1KTgQakOu0V4d5nT9b3ucvYXopMQzGInZ/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `vinamilk_monthly_kpi_summary.csv` (5/120 dòng đầu)
| region | product_line | month_period | target_revenue_bil | actual_revenue_bil | achievement_rate_pct | gross_margin_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Mien Bac | Sua Nuoc | Thang 07 | 20.44 | 19.24 | 94.13 | 43.5 |
| Mien Bac | Sua Nuoc | Thang 08 | 21.42 | 22.02 | 102.8 | 44.4 |
| Mien Bac | Sua Nuoc | Thang 09 | 14.14 | 14.28 | 100.99 | 43.7 |
| Mien Bac | Sua Nuoc | Thang 10 | 18.1 | 18.35 | 101.38 | 41.8 |
| Mien Bac | Sua Chua | Thang 07 | 8.54 | 8.31 | 97.31 | 45.2 |

#### Bảng 3.2: Trích xuất mẫu dữ liệu `vinamilk_cogs_packaging_q3.csv` (5/270 dòng đầu)
| cost_record_id | record_id | month_period | region | channel | product_category | product_name | packaging_type |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| COGS_0001 | PVM_0001 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi tiet trung 100% (Thung 48 hop 180ml) | Hop giay Tetra Pak 6 lop |
| COGS_0002 | PVM_0002 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua tuoi | Sua tuoi Organic cao cap (Thung 12 hop 1L) | Hop giay Tetra Pak Sinh hoc |
| COGS_0003 | PVM_0003 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua an Vinamilk Co Duong (Thung 48 hu 100g) | Hu nhua PP & Mang nhom |
| COGS_0004 | PVM_0004 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua chua | Sua chua uong men song Probi (Thung 50 chai) | Chai nhua HDPE khang khuan |
| COGS_0005 | PVM_0005 | 2024-07 | Mien Bac | Dai ly truyen thong (GT) | Sua bot | Sua bot Dielac Alpha Gold (Lon 850g) | Lon thiec cao cap nap nhua |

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
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `vinamilk_monthly_kpi_summary.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`region, product_line, month_period, target_revenue_bil, actual_revenue_bil, volume_ton, avg_unit_price_mil, gross_margin_pct`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ sáng tạo: (1) Xác định các bản ghi có `gross_margin_pct` giảm sâu nhất trong `vinamilk_monthly_kpi_summary.csv`; (2) Thiết kế Ma trận loại trừ nguyên nhân gốc rễ (Root Cause Elimination Matrix) gồm 4 giả thuyết (Giảm đơn giá, Đổi cơ cấu sản phẩm, Sụt quy mô vùng, Mùa vụ); (3) Kiểm chứng định lượng từng giả thuyết bằng số liệu Sandbox và phân loại trạng thái (`Confirmed` / `Refuted` / `Needs External Data`); (4) Đề xuất bộ giải pháp phục hồi biên lãi gộp có lượng hóa đánh đổi sản lượng.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Vinamilk (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Vinamilk, nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 650 - 800 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Vinamilk.
- **Sản phẩm kỹ thuật đặc thù của bài:** Ma trận Root Cause Elimination Matrix có bằng chứng Sandbox và phương án phục hồi biên lợi nhuận gộp cho Vinamilk.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S05_BTVN_M4_BT2_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `vinamilk_monthly_kpi_summary.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Ma trận Root Cause Elimination Matrix có bằng chứng Sandbox và phương án phục hồi biên lợi nhuận gộp cho Vinamilk. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Vinamilk, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (650 - 800 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S05_BTVN_M4_BT2_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

# Bài tập về nhà: Thiết kế hệ thống sinh giả thuyết kinh doanh định lượng và lộ trình thử nghiệm A/B cho Highlands Coffee

## 1. Thông tin bài tập
- **Mã bài tập:** `DA301_S03_BTVN_M5_BT3`
- **Học phần:** DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent
- **Session:** Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent
- **Mức độ:** Mức 5: Thiết kế (TK - Xuất sắc)
- **Thời gian làm bài dự kiến:** Tối đa 60 phút
- **Hình thức thực hiện:** Cá nhân
- **Mục tiêu cốt lõi:** Vận dụng trực tiếp kiến thức và kỹ năng phân tích dữ liệu cùng AI Agent vào giải quyết bài toán thực tế tại Highlands Coffee, đảm bảo 100% số liệu được kiểm chứng qua Python Sandbox và xuất bản sản phẩm đạt chuẩn quản trị.

## 2. Bối cảnh nghiệp vụ và tình huống dữ liệu
- **Vai trò đảm nhiệm:** Kiến trúc sư Chiến lược Dữ liệu (Lead Decision Intelligence Architect) tại Highlands Coffee.
- **Tình huống phát sinh:** Sau khi EDA phát hiện các quy luật phân phối và tương quan trên tập khách hàng Highlands Coffee, ban lãnh đạo cần chuyển hóa các phát hiện thống kê đó thành danh mục giả thuyết kinh doanh có thể kiểm chứng qua thử nghiệm thực địa (A/B Testing).
- **Yêu cầu đặt ra:** Thay vì thao tác thủ công rời rạc hoặc để mô hình ngôn ngữ tự suy diễn cảm tính, bạn cần thiết lập quy trình phối hợp chặt chẽ giữa tư duy phân tích dữ liệu (Data Analytics) và công cụ tính toán số học trong Sandbox của Google Antigravity để giải quyết dứt điểm bài toán quản trị trên.

## 3. Dữ liệu đầu vào
- **Thư mục Dataset Google Drive (Session 03):** [Mở thư mục Datasets trên Google Drive](https://drive.google.com/drive/folders/15gNTAKDw5fpHMdSj4CEPu9nFgWqe2-bv)
- **Tệp dữ liệu sử dụng (Truy cập trực tiếp Google Sheets hoặc tải CSV):**
  - **`highlands_customer_revenue_sample.csv`** *(280 dòng, 7 cột)*: [Mở bằng Google Sheets](https://docs.google.com/spreadsheets/d/12TtXnCD85KFg13NI6nnBnJ4xASN--wmJhr3YYLvS4Ik/edit) | [Tải tệp CSV gốc](https://drive.google.com/file/d/1fAjiiSITcXCUsCy9YkYkMQyY7zuTG6VC/view)
- **Từ điển dữ liệu & Quy tắc nghiệp vụ:** [Xem DATA_DICTIONARY.md trên Google Drive](https://drive.google.com/file/d/1dGS_92xz3BkojBkimVlBzI4aXKL4rj-w/view)

#### Bảng 3.1: Trích xuất mẫu dữ liệu `highlands_customer_revenue_sample.csv` (5/280 dòng đầu)
| customer_id | member_tier | visit_frequency_month | avg_order_value_vnd | peak_hour_visit | monthly_clv_vnd | app_order_ratio_pct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| HL_CUST_2001 | Bronze | 4 | 39,576 | 12:00-13:30 | 158,304 | 0.54 |
| HL_CUST_2002 | Silver | 5 | 64,906 | 07:00-09:00 | 324,530 | 0.44 |
| HL_CUST_2003 | Silver | 7 | 52,074 | 15:00-17:00 | 364,518 | 0.81 |
| HL_CUST_2004 | Silver | 7 | 71,478 | 12:00-13:30 | 500,346 | 0.61 |
| HL_CUST_2005 | Bronze | 1 | 37,806 | 07:00-09:00 | 37,806 | 0.33 |

#### Chỉ số đối soát dữ liệu chuẩn (Control Totals):
1. **Tệp `highlands_store_orders.csv` (480 đơn):**
   - Tổng doanh thu ghi nhận (`SUM(total_amount_vnd)`): **29,883,000 VNĐ**
   - Tổng sản lượng ly bán ra (`SUM(quantity)`): **681 ly**
   - Giá trị đơn hàng trung bình (AOV): **62,256 VNĐ**
   - Tỷ trọng cơ cấu nhóm sản phẩm:
     + Trà Sen Vàng & Trà Thạch Đào (Tea): chiếm ~32% tổng sản lượng.
     + Freeze Trà Xanh & Freeze Socola (Freeze): chiếm ~28% sản lượng nhưng đóng góp ~38% doanh thu nhờ đơn giá cao.
     + Phin Sữa Đá & Cà phê truyền thống (Traditional Coffee): chiếm ~30% sản lượng.
   - Khung giờ cao điểm: Tập trung 54% tổng số đơn vào 2 khung: Sáng (7:00 - 9:00) và Chiều (14:00 - 16:00).
2. **Tệp `highlands_daily_weather.csv` (93 bản ghi):**
   - Nhiệt độ bình quân 3 miền: Bắc (24.3°C), Trung (26.7°C), Nam (28.7°C).
   - Hệ số tương quan Pearson giữa Lượng mưa (`rainfall_mm`) và Lưu lượng khách (`peak_footfall_index`): $r pprox -0.72$ (tương quan nghịch chặt chẽ).

*Quy tắc bắt buộc: Sinh viên tải dữ liệu từ liên kết Google Drive / Google Sheets ở trên và thực thi 100% phép tính thống kê, lọc chuẩn hóa qua Python Sandbox trong Google Antigravity, tuyệt đối không tính nhẩm hoặc để mô hình ngôn ngữ tự suy diễn số liệu.*

## 4. Nhiệm vụ thực hành chi tiết
- **Nhiệm vụ 1: Tiền kiểm định toàn vẹn dữ liệu và xác lập chuẩn đối soát gốc (10 phút)**
  - Nạp bộ dữ liệu `highlands_customer_revenue_sample.csv` vào Google Antigravity, đối chiếu đầy đủ lược đồ cột (`customer_id, member_tier, visit_frequency_month, avg_order_value, peak_hour_visit, promo_spend_vnd, temp_celsius`) với `datasets/DATA_DICTIONARY.md`.
  - Tính tổng đối soát cơ sở (Baseline Control Totals) trong Python Sandbox và ghi nhận rõ mọi ngoại lệ dữ liệu trước khi xử lý chuyên sâu.
- **Nhiệm vụ 2: Triển khai chuỗi phân tích chuyên sâu theo yêu cầu bài toán (25 phút)**
  - Phối hợp AI Agent thực thi đầy đủ các bước tính toán định lượng trong Python Sandbox (đảm bảo 0% sai số số học): Thực hiện 4 nhiệm vụ thiết kế: (1) Tổng hợp tối thiểu 04 phát hiện định lượng chắc chắn từ `highlands_customer_revenue_sample.csv` (phân bổ hạng thẻ, khung giờ, nhiệt độ, tỷ lệ khuyến mãi); (2) Chuyển hóa thành 04 Giả thuyết kinh doanh chuẩn (`Nếu X thay đổi -> Y biến động Z -> đo bằng chỉ số & ngưỡng W`); (3) Thiết kế khung ma trận ưu tiên thử nghiệm (Impact vs Effort) và chọn 02 giả thuyết triển khai A/B Test trước; (4) Xác định chỉ số thành công (Success Metric) và chỉ số an toàn (Guardrail Metric) cho từng thử nghiệm.
  - Lưu vết rõ câu lệnh điều phối (Prompt), công thức toán học áp dụng và kết quả trung gian của từng bước.
- **Nhiệm vụ 3: Kiểm chứng chéo, phản biện giả thuyết và kiểm soát rủi ro vận hành (15 phút)**
  - Đối soát toàn vẹn số học giữa các chiều cắt dữ liệu và kiểm tra chặt chẽ các ràng buộc nghiệp vụ tại Highlands Coffee (tránh nhầm lẫn tương quan với nhân quả hoặc ngoại suy vượt biên).
  - Xác định rõ giới hạn dữ liệu, mức độ tin cậy của nhận định và điểm cần con người phê duyệt (Human-in-the-loop).
- **Nhiệm vụ 4: Tổng hợp báo cáo điều hành và khuyến nghị hành động định lượng (10 phút)**
  - Trình bày kết quả theo cấu trúc mạch lạc (đưa kết luận trọng tâm lên trước, bảng số liệu minh chứng đặt sau).
  - Đề xuất kế hoạch hành động ưu tiên cho lãnh đạo Highlands Coffee, nêu rõ mục tiêu định lượng, thứ tự ưu tiên và tác động kỳ vọng.

## 5. Yêu cầu sản phẩm đầu ra
- **Báo cáo phân tích hoàn chỉnh (Markdown hoặc PDF, dung lượng 700 - 850 từ):** Trình bày rõ ràng gồm 3 phần: (1) Phương pháp phân tích và bảng số liệu đã kiểm chứng từ Sandbox, (2) Nhận định chuyên sâu có dẫn chứng định lượng, (3) Khuyến nghị hành động cụ thể cho Highlands Coffee.
- **Sản phẩm kỹ thuật đặc thù của bài:** Danh mục 04 giả thuyết kinh doanh định lượng, Ma trận ưu tiên thử nghiệm và Bản thiết kế thử nghiệm A/B cho Highlands Coffee.
- **Minh chứng phối hợp AI Agent:** Lưu lại câu lệnh điều phối (Prompt), bảng đối soát số học hoặc ảnh chụp màn hình quá trình thực thi cùng AI Agent trên Google Antigravity.

## 6. Hướng dẫn nộp bài
- Sinh viên hoàn thành toàn bộ sản phẩm và đóng gói vào một thư mục đặt tên theo quy chuẩn: `DA301_S03_BTVN_M5_BT3_[MãSinhViên]`.
- Nén thư mục thành tệp `.zip` (hoặc lưu trên Google Drive ở chế độ cho phép người có liên kết xem) và nộp đúng vị trí bài tập trên cổng hệ thống LMS trước thời hạn quy định.
- Kiểm tra kỹ tính toàn vẹn của tệp báo cáo, bảng số liệu CSV/Excel (nếu có) và ảnh minh chứng trước khi nhấn gửi bài.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Toàn bộ bài làm được chấm theo thang điểm 10.0 với cấu trúc tiêu chí phân cấp như sau:

- **Tiêu chí 1: Độ chính xác số học và mức độ hoàn thành quy trình kỹ thuật (40% - 4.0 điểm)**
  - Nạp đúng tập dữ liệu `highlands_customer_revenue_sample.csv`, kiểm định đầy đủ cấu trúc trường và không bỏ sót bản ghi hoặc lỗi tham chiếu (1.0 điểm).
  - Toàn bộ công thức tính toán, chỉ số định lượng và bảng đối soát Control Totals thực thi chính xác 100% trong Sandbox, không có sai số tính nhẩm (2.0 điểm).
  - Hoàn thiện đầy đủ sản phẩm đặc thù theo yêu cầu: Danh mục 04 giả thuyết kinh doanh định lượng, Ma trận ưu tiên thử nghiệm và Bản thiết kế thử nghiệm A/B cho Highlands Coffee. (1.0 điểm).
- **Tiêu chí 2: Chiều sâu phân tích nghiệp vụ và tính khả thi của khuyến nghị (40% - 4.0 điểm)**
  - Nhận định chỉ ra đúng bản chất vấn đề kinh doanh tại Highlands Coffee, dựa hoàn toàn trên bằng chứng số liệu thực chứng và tránh suy diễn cảm tính (2.0 điểm).
  - Khuyến nghị giải pháp cụ thể, khả thi, có thứ tự ưu tiên rõ ràng và gắn với tác động kinh doanh định lượng (2.0 điểm).
- **Tiêu chí 3: Cấu trúc trình bày chuyên nghiệp và lưu vết thao tác AI Agent (20% - 2.0 điểm)**
  - Báo cáo mạch lạc, đạt chuẩn dung lượng (700 - 850 từ), văn phong học thuật - kinh doanh chuẩn mực, không lỗi chính tả (1.0 điểm).
  - Lưu vết rõ quy trình điều phối AI Agent, đặt tên gói nộp đúng chuẩn `DA301_S03_BTVN_M5_BT3_[MãSinhViên]` và nộp đúng hạn (1.0 điểm).

---
*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập và thực hành phân tích kinh doanh cùng AI Agent.*

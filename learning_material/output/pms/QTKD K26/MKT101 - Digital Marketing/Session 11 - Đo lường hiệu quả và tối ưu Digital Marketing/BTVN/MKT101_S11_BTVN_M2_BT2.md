# Bài tập về nhà: Chuẩn hóa và tính toán báo cáo đo lường GA4 và tối ưu phễu tại Google Merchandise Store (GA4 Demo Account) (M2_BT2)

## 1. Thông tin bài tập
- **Mã bài tập:** MKT101_S11_BTVN_M2_BT2
- **Học phần:** MKT101 - Digital Marketing
- **Session:** Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing
- **Lesson:** Lesson 01 - Hệ thống chỉ số đo lường phễu; Lesson 02 - Báo cáo GA4 & Quy trình 3 bước tối ưu
- **Chuẩn đầu ra đáp ứng (CLO):** CLO1, CLO5 (Giải thích hệ thống chỉ số đo lường phễu và đánh giá hiệu quả, đề xuất điều chỉnh kế hoạch dựa trên dữ liệu GA4)
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - FAIR
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân (liên kết trực tiếp dữ liệu dự án nhóm)

## 2. Bối cảnh
Bước sang kỳ đánh giá hiệu suất giữa Quý II khi quy mô tệp khách hàng trực tuyến bắt đầu mở rộng, sau 2 tuần chạy chiến dịch thực tế, đội ngũ Google Merchandise Store (GA4 Demo Account) trích xuất dữ liệu từ báo cáo Traffic Acquisition và Pages and screens trong 30 ngày gần nhất trên hệ thống Google Analytics 4 (GA4) nhằm thực hiện chẩn đoán điểm rớt phễu giữa Organic Social, Paid Search và Direct traffic. Mục tiêu cốt lõi của buổi học là đọc hiểu báo cáo Thu nạp lưu lượng (Traffic Acquisition), tránh bẫy chỉ số bề nổi (Vanity Metrics) và lập phương án tối ưu hóa 3 bước trên Tab 8 Master Project Workbook.

## 3. Tình huống
Đảm nhận vai trò Chuyên viên Digital Marketing (Digital Marketing Executive) tại Google Merchandise Store (GA4 Demo Account) (kịch bản M2-BT2), bạn nhận thấy một thành viên trong nhóm chỉ trích xuất con số 111,000 người dùng của kênh Organic Social để báo cáo thành tích khả quan, trong khi lờ đi thực tế CTR kênh này chỉ đạt 0.6%, đồng thời kênh Paid Social tuy có CTR tốt (3.0%) nhưng Engagement Rate chỉ đạt 40% và CVR rớt xuống 0.9% (ROAS chỉ đạt 1.8).

## 4. Dữ liệu / Thông tin đầu vào
Dưới đây là bảng dữ liệu nghiệp vụ phục vụ giải quyết tình huống tại **Google Merchandise Store (GA4 Demo Account)** (mã dữ liệu `MKT101_S11_BTVN_M2_BT2`):

<div class="overflow-x-auto">

| Kênh thu nạp trên GA4 (Traffic Acquisition) | Số người dùng (Users / Reach) | Tỷ lệ nhấp (CTR) | Tỷ lệ phiên tương tác (Engagement Rate) | Tỷ lệ chuyển đổi mua hàng (CVR) | Chi phí / Đơn hàng (CPA) & ROAS |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Organic Social (Mạng xã hội tự nhiên)** | 111,000 users | 0.6% | 35% | 0.4% | Không tốn phí quảng cáo trực tiếp |
| **Paid Social (Quảng cáo Video ngắn)** | 59,000 users | 3.0% | 40% | 0.9% | CPA: 153,000 VNĐ - ROAS: 1.8 |
| **Paid Search (Quảng cáo Tìm kiếm từ khóa)** | 32,000 users | 3.8% | 72% | 3.2% | CPA: 68,000 VNĐ - ROAS: 4.4 |
| **Direct & Email Hội viên (Kênh giữ chân)** | 17,000 users | 4.8% | 74% | 3.9% | CPA: 18,000 VNĐ - ROAS: 7.5 |

</div>

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
1. Phân loại các chỉ số trong bảng GA4 của Google Merchandise Store (GA4 Demo Account) vào đúng 3 tầng phễu (TOFU - MOFU - BOFU) và giải thích vì sao việc chỉ báo cáo con số 111,000 users của Organic Social lại là bẫy Chỉ số phù phiếm (Vanity Metric).
2. So sánh hiệu suất chuyển đổi giữa Paid Social (CTR 3.0%, Engagement Rate 40%, CVR 0.9%) và Paid Search (CVR 3.2%, ROAS 4.4) để chỉ ra điểm rớt phễu nghiêm trọng nhất.
3. Đề xuất 02 hành động cải thiện cụ thể (01 cho Hook/Visual của Organic Social có CTR thấp và 01 cho trang đích đón lưu lượng Paid Social) để điền vào Tab 8 Master Project Workbook.

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng bài nộp:** 01 báo cáo phân tích định dạng Markdown (`.md`), PDF hoặc trích xuất trang tính tương ứng từ tệp `MKT101_Master_Project_Workbook.xlsx`.
- **Hạng mục cập nhật tích lũy:** Đồng bộ kết quả xử lý vào **Tab 8 (Báo cáo đo lường phễu GA4 & Quy trình 3 bước tối ưu)** của Master Project Workbook.
- **Cấu trúc bắt buộc của sản phẩm nộp:** Trình bày tuần tự theo đúng 3 nhiệm vụ thực hành ở Mục 5, có trích dẫn số liệu đối chứng từ Mục 4 và lập luận rõ cơ sở ra quyết định.
- **Dung lượng khuyến nghị:** Khoảng 500 - 650 từ (không tính bảng biểu dữ liệu), văn phong quản trị kinh doanh chuyên nghiệp, súc tích, hoàn thành trọn vẹn trong thời lượng 45 phút.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%).

- **Xử lý dữ liệu và vận dụng chuẩn xác khung lý thuyết (Nhiệm vụ 1) (30% - 3.0 điểm):**
  - *Mức Xuất sắc (85% - 100% trọng số):* Phân loại và trích xuất đúng 100% dữ liệu theo khung lý thuyết của buổi học, không nhầm lẫn khái niệm nền tảng.
  - *Mức Giỏi (75% - 84% trọng số):* Phân loại đúng từ 80% - 90% dữ liệu, giải thích hợp lý nhưng còn thiếu 1 chi tiết phụ.
  - *Mức Khá (65% - 74% trọng số):* Phân loại đúng khoảng 65% - 75% dữ liệu, một số nhận định còn mô tả bề mặt.
  - *Mức Trung bình (50% - 64% trọng số):* Chỉ liệt kê lại dữ liệu đầu vào đạt 50% - 60%, nhầm lẫn 1 - 2 thuật ngữ cốt lõi.
  - *Mức Yếu / Kém (Dưới 50% trọng số):* Trình bày sai bản chất lý thuyết dưới 50% hoặc bỏ trống yêu cầu của nhiệm vụ 1.
- **Phân tích nguyên nhân và lập luận dựa trên số liệu (Nhiệm vụ 2) (40% - 4.0 điểm):**
  - *Mức Xuất sắc (85% - 100% trọng số):* Phân tích nguyên nhân và mối liên hệ nhân quả sắc bén, trích dẫn trực tiếp con số từ bảng dữ liệu đầu vào để chứng minh.
  - *Mức Giỏi (75% - 84% trọng số):* Lập luận logic, có trích dẫn số liệu minh họa nhưng phần đối chiếu giữa các biến số chưa thật sâu.
  - *Mức Khá (65% - 74% trọng số):* Nhận diện được vấn đề chính từ bảng dữ liệu nhưng lập luận còn chung chung, ít đối chiếu định lượng.
  - *Mức Trung bình (50% - 64% trọng số):* Nhận xét cảm tính không dựa trên bảng số liệu đầu vào, bỏ sót điểm nghẽn quản trị trọng tâm.
  - *Mức Yếu / Kém (Dưới 50% trọng số):* Không phân tích được mối liên hệ dữ liệu hoặc sao chép lại nguyên văn đề bài.
- **Tính khả thi của giải pháp và chuẩn hóa đầu ra Workbook (Nhiệm vụ 3) (30% - 3.0 điểm):**
  - *Mức Xuất sắc (85% - 100% trọng số):* Đề xuất giải pháp khả thi trong phạm vi nguồn lực, chỉ rõ đầu mục cập nhật vào Master Project Workbook và trình bày đúng chuẩn dung lượng.
  - *Mức Giỏi (75% - 84% trọng số):* Giải pháp hợp lý, bám sát vấn đề đã chẩn đoán, trình bày mạch lạc và đầy đủ cấu trúc yêu cầu.
  - *Mức Khá (65% - 74% trọng số):* Giải pháp đúng hướng nhưng còn thiếu thông số hành động cụ thể hoặc chưa gắn kết rõ với Workbook.
  - *Mức Trung bình (50% - 64% trọng số):* Đề xuất rời rạc, khẩu hiệu chung chung không giải quyết đúng nguyên nhân đã nêu ở nhiệm vụ trước.
  - *Mức Yếu / Kém (Dưới 50% trọng số):* Thiếu phần đề xuất hành động hoặc bài nộp sơ sài, sai định dạng quy định.

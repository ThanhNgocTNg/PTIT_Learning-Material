# Bài tập về nhà: Thiết kế hệ thống trí tuệ nhân tạo giám sát và huấn luyện chất lượng cuộc gọi tiếp cận (Call Quality Coaching AI) Viettel

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S07_L01_BTVN_TK_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 07 - Thực hành
- **Lesson:** Thực hành kỹ năng tiếp cận khách hàng trực tiếp và qua điện thoại
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Viettel Telecom vận hành mạng lưới hàng ngàn nhân viên kinh doanh thực hiện hơn 100,000 cuộc gọi tiếp cận khách hàng doanh nghiệp và cá nhân mỗi ngày.

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Trung tâm Huấn luyện Bán hàng Số & Trí tuệ Nhân tạo

Trước đây, các trưởng nhóm bán hàng chỉ có thể nghe lại ngẫu nhiên 1-2% số lượng cuộc gọi để nhận xét thủ công. Phần lớn nhân viên mắc lỗi nói quá nhanh, cướp lời khách hàng, sử dụng từ ngữ không chuẩn mực hoặc bỏ qua bước lắng nghe mà không ai phát hiện kịp thời để chấn chỉnh. Bạn cần thiết kế một hệ thống AI Speech Analytics tự động phân tích 100% cuộc gọi tiếp cận theo thời gian thực và đưa ra các khuyến nghị huấn luyện cá nhân hóa cho từng nhân viên.

## 4. Dữ liệu / Thông tin đầu vào
| Thông số âm thanh & Ngôn ngữ | Tiêu chuẩn cuộc gọi xuất sắc | Cảnh báo vi phạm của AI |
| :--- | :--- | :--- |
| **Tỷ lệ thời lượng nói / nghe (Talk/Listen Ratio)**| Nhân viên nói 45%, Khách hàng nói 55% | Nhân viên độc thoại trên 75% thời lượng cuộc gọi |
| **Tốc độ nói (Speech Rate)** | 120 - 140 từ / phút (vừa phải, rõ ràng) | Nói quá nhanh (>180 từ/phút) hoặc quá chậm (<90 từ/phút) |
| **Thời gian im lặng lắng nghe (Pause Duration)**| Dừng 1.5 - 2 giây sau khi khách nói xong | Cắt lời khách khi khách chưa kết thúc câu (Interruption) |
| **Từ khóa cảm xúc tiêu cực** | Thấu cảm, tôn trọng, dạ vâng lễ phép | Phát hiện các từ ngữ tranh cãi, gắt gỏng hoặc từ ngữ cấm |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế Kiến trúc Hệ thống Phân tích Giọng nói AI (Speech Analytics Architecture)
Mô tả quy trình từ ghi âm cuộc gọi, chuyển đổi âm thanh thành văn bản (Speech-to-Text), phân tích cảm xúc (Sentiment Analysis) đến chấm điểm.

### Nhiệm vụ 2: Xây dựng Bảng Tiêu chí Chấm điểm Cuộc gọi Tiếp cận Tự động (Auto-Scoring Rubric 100 điểm)
Thiết lập trọng số cho 5 khía cạnh: Lời chào mở đầu, Khám phá nhu cầu, Lắng nghe thấu cảm, Trình bày giải pháp và Chốt hành động tiếp theo.

### Nhiệm vụ 3: Thiết kế Giao diện Trợ lý Huấn luyện Ảo (Real-time In-call Agent Prompting)
Mô phỏng màn hình pop-up gợi ý thời gian thực nhắc nhở nhân viên: 'Bạn đang nói quá nhanh, hãy chậm lại' hoặc 'Hãy đặt câu hỏi mở'.

### Nhiệm vụ 4: Xây dựng Lộ trình Huấn luyện Khắc phục Điểm yếu Tự động (Automated Coaching Loop)
Hệ thống tự động đề xuất bài học ngắn 5 phút và bài tập đóng vai mô phỏng cho nhân viên có điểm số dưới 70 điểm.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Kiến trúc công nghệ Hệ thống AI Speech Analytics toàn diện.
- Phần 2: Bảng tiêu chí chấm điểm cuộc gọi tự động định lượng 100 điểm.
- Phần 3: Cơ chế nhắc nhở thông minh thời gian thực (Real-time In-call Prompts).
- Phần 4: Vòng lặp huấn luyện khắc phục kỹ năng cá nhân hóa dựa trên dữ liệu lớn.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Kiến trúc công nghệ phân tích giọng nói hiện đại (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Ứng dụng chuẩn xác công nghệ xử lý ngôn ngữ tự nhiên (NLP) và nhận diện cảm xúc giọng nói (2.0 điểm).
- Mô hình xử lý dữ liệu lớn đảm bảo bảo mật thông tin khách hàng và phân tích tức thì sau cuộc gọi (1.5 điểm).

2. Tiêu chí 2: Bộ chỉ số định lượng đánh giá kỹ năng tiếp cận chuẩn mực (3.5 điểm)
- Các chỉ số kỹ thuật: Tỷ lệ nói/nghe, tần suất ngắt lời, tốc độ nhịp điệu được đo lường chính xác bằng thuật toán (2.0 điểm).
- Thang điểm 100 phản ánh đúng cấu trúc chuẩn của một cuộc gọi bán hàng chuyên nghiệp (1.5 điểm).

3. Tiêu chí 3: Giá trị sư phạm của hệ thống huấn luyện tự động (3.0 điểm)
- Cơ chế trợ lý ảo thời gian thực hỗ trợ nhân viên ngay trong lúc gọi mà không gây phân tâm (1.5 điểm).
- Vòng lặp đào tạo vi mô (Micro-learning) giúp nhân viên tiến bộ vượt bậc từng ngày (1.5 điểm).

# Bài tập về nhà: Thiết kế hệ thống trí tuệ nhân tạo nhận diện và gợi ý xử lý từ chối thời gian thực (Real-time Objection Handling AI) cho CMC Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S11_L01_BTVN_TK_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 11 - Kỹ năng xử lý từ chối
- **Lesson:** Lesson 2: Các mô hình xử lý từ chối khách hàng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
CMC Telecom vận hành trung tâm bán hàng B2B chuyên xử lý các cơ hội kinh doanh giải pháp điện toán đám mây và an ninh mạng.

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Trung tâm Ứng dụng AI và Tối ưu hóa Hiệu suất Bán hàng

Nhân viên kinh doanh B2B khi đàm phán qua điện thoại hoặc họp trực tuyến Zoom/Teams thường bị lúng túng mất bình tĩnh khi khách hàng đưa ra các lý do từ chối kỹ thuật hóc búa (về bảo mật dữ liệu, giá cước quốc tế, hoặc sự lệ thuộc vào hạ tầng đối tác). Việc đào tạo bằng cẩm nang giấy thông thường không thể giúp nhân viên phản xạ tức thì ngay lập tức. Bạn cần thiết kế một hệ thống trợ lý ảo AI (Real-time Objection Copilot) lắng nghe cuộc đàm phán, nhận diện chính xác loại từ chối trong vòng 1.5 giây và hiển thị ngay trên màn hình các luận điểm phản hồi sắc bén cùng các bằng chứng số liệu đối chiếu.

## 4. Dữ liệu / Thông tin đầu vào
| Lời từ chối kỹ thuật của khách hàng | Thuật toán AI phân loại nhận diện | Gợi ý hành động tức thì trên màn hình (Copilot Prompt) |
| :--- | :--- | :--- |
| **'Dữ liệu đám mây không an toàn bằng server riêng tại công ty'**| Phân loại: Từ chối về Niềm tin Bảo mật (Security Objection) | Hiện mã chứng chỉ ISO 27017/27018 + Dẫn chứng 5 Ngân hàng đang dùng CMC Cloud |
| **'Dùng Cloud quốc tế AWS, Azure uy tín hơn CMC Cloud'**| Phân loại: Từ chối về Định vị Thương hiệu (Brand Equity) | Bảng so sánh độ trễ trong nước (CMC: 3ms vs AWS: 45ms) + Thanh toán bằng VNĐ không lo tỷ giá |
| **'Bên anh chưa có ngân sách chuyển đổi số đợt này'**| Phân loại: Từ chối về Thời hạn & Ưu tiên (Budget/Priority) | Gợi ý mô hình dùng trước trả sau, tài trợ 3 tháng phí dịch vụ đầu tiên |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế Kiến trúc Luồng Dữ liệu Xử lý Ngôn ngữ Tự nhiên Thời gian thực (Real-time NLP Pipeline)
Mô tả quy trình nhận diện giọng nói (STT), phân tích ý định (Intent Recognition), đối chiếu kho dữ liệu tri thức và đẩy gợi ý ra màn hình dưới 1.5 giây.

### Nhiệm vụ 2: Xây dựng Thư viện Tri thức Giải mã 20 Lỗ hổng Từ chối Kỹ thuật Cloud & Security
Thiết lập cấu trúc cơ sở dữ liệu gồm: Luận điểm cốt lõi, Số liệu thực nghiệm đối chiếu, và Khung câu hỏi đảo ngược tình thế.

### Nhiệm vụ 3: Thiết kế Giao diện Trực quan Thân thiện (Non-intrusive UI Widget)
Thiết kế thẻ hiển thị gợi ý bán trong suốt gọn gàng ở góc màn hình không che khuất tài liệu thuyết trình của nhân viên.

### Nhiệm vụ 4: Thiết lập Vòng phản hồi Tự học và Nâng cấp Thuật toán (Reinforcement Learning Loop)
Hệ thống tự động ghi nhận tỷ lệ chốt đơn thành công sau mỗi gợi ý để tự động tối ưu hóa câu từ phản hồi cho các cuộc gọi sau.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Kiến trúc công nghệ Hệ thống AI Copilot xử lý từ chối thời gian thực độ trễ cực thấp.
- Phần 2: Cấu trúc Thư viện Tri thức Chuyên gia (Knowledge Graph) ngành Điện toán Đám mây.
- Phần 3: Thiết kế trải nghiệm người dùng UI/UX Widget trợ lý ảo trong cuộc đàm phán.
- Phần 4: Cơ chế Học tăng cường (Reinforcement Learning) tự hoàn thiện thuật toán từ dữ liệu thực tế.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Kiến trúc trí tuệ nhân tạo và xử lý tín hiệu hiện đại (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Hiểu sâu quy trình trích xuất ý định ngôn ngữ thời gian thực với độ trễ dưới 1.5 giây (2.0 điểm).
- Mô hình dữ liệu bảo đảm tối đa tính bảo mật thông tin nội bộ cuộc họp B2B (1.5 điểm).

2. Tiêu chí 2: Chiều sâu học thuật của Thư viện Tri thức đàm phán (3.5 điểm)
- Các gợi ý phản hồi có tính thuyết phục kỹ thuật cao, dẫn chứng tiêu chuẩn quốc tế và số liệu định lượng (2.0 điểm).
- Cấu trúc logic gồm Lập luận - Số liệu - Câu hỏi xoay chuyển tình thế bài bản (1.5 điểm).

3. Tiêu chí 3: Khả năng tự học và tính khả thi trong doanh nghiệp (3.0 điểm)
- Vòng lặp học tăng cường giúp hệ thống ngày càng thông minh hơn sau mỗi thương vụ thực tế (1.5 điểm).
- Thiết kế giao diện tinh tế không làm phân tâm nhân viên bán hàng khi đang đối thoại (1.5 điểm).

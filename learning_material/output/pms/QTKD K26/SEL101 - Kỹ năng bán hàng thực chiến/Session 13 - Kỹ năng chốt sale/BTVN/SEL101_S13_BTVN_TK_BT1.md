# Bài tập về nhà: Thiết kế hệ thống dự báo điểm rơi chốt giao dịch bằng trí tuệ nhân tạo (Deal Closing Readiness Engine) cho CMC Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S13_L01_BTVN_TK_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 13 - Kỹ năng chốt sale
- **Lesson:** Lesson 1: Nhận diện dấu hiệu chốt sale khách hàng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
CMC Telecom quản lý hàng ngàn cơ hội kinh doanh hạ tầng đám mây và viễn thông doanh nghiệp lớn với chu kỳ bán hàng kéo dài từ 3 đến 9 tháng.

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Khoa học Dữ liệu Kinh doanh & Tối ưu hóa Doanh thu (Chief Revenue Data Scientist)

Các nhân viên kinh doanh B2B thường gặp hai lỗi nghiêm trọng: Hoặc là chốt sale quá vội vã khi khách hàng chưa đủ niềm tin khiến thương vụ đổ vỡ, hoặc là do dự không dám chốt khiến cơ hội bị đối thủ nẫng tay trên. Ban Lãnh đạo cần một hệ thống AI phân tích dữ liệu lớn hành vi của khách hàng để tính toán 'Chỉ số Sẵn sàng Chốt đơn' (Deal Closing Readiness Score - DCR từ 0 đến 100 điểm) và đưa ra cảnh báo chính xác thời điểm vàng để nhân viên tung cú chốt quyết định.

## 4. Dữ liệu / Thông tin đầu vào
| Các nguồn dữ liệu hành vi của khách hàng B2B | Tín hiệu hành vi định lượng (Behavioral Signals) | Trọng số tác động đến điểm DCR |
| :--- | :--- | :--- |
| **Hành vi tương tác Email & Đọc tài liệu** | Khách hàng mở file báo giá kỹ thuật trên 5 lần, chuyển tiếp cho CFO | Trọng số: 25% |
| **Hành vi trên hệ thống thử nghiệm (PoC)** | Khách hàng kích hoạt trên 80% tính năng thử nghiệm, import dữ liệu thật | Trọng số: 35% |
| **Tần suất câu hỏi pháp lý và điều khoản SLA** | Luật sư của khách gửi bản góp ý sửa đổi hợp đồng và hỏi tài khoản ngân hàng | Trọng số: 30% |
| **Tương tác cấp cao (C-Level Engagement)**| Tổng Giám đốc khách hàng đồng ý tham gia cuộc họp rà soát cuối cùng | Trọng số: 10% |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế Kiến trúc Thuật toán Chấm điểm Sẵn sàng Chốt đơn (DCR Scoring Algorithm)
Mô tả công thức toán học tổng hợp 4 nhóm tín hiệu hành vi số để tính toán điểm số DCR từ 0 đến 100 điểm theo thời gian thực.

### Nhiệm vụ 2: Thiết lập Quy tắc Kích hoạt 'Cửa sổ Thời cơ Vàng' (Golden Closing Window)
Xác định ngưỡng kích hoạt: Khi DCR vượt ngưỡng 85 điểm, hệ thống tự động bắn thông báo cho Giám đốc Bán hàng và đề xuất kỹ thuật chốt sale tương thích.

### Nhiệm vụ 3: Thiết kế Kịch bản Can thiệp Chống Mất Deal (Stalled Deal Revival)
Quy định hành động tự động khi một cơ hội đạt 80 điểm nhưng bị đứng yên quá 7 ngày không có tương tác mới.

### Nhiệm vụ 4: Thiết lập hệ thống bảng điều khiển trực quan (Executive Deal Closing Dashboard)
Giao diện theo dõi xác suất chốt đơn và doanh thu dự kiến trong tháng cho toàn bộ đội ngũ bán hàng B2B.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Kiến trúc thuật toán định lượng Chỉ số Sẵn sàng Chốt đơn (DCR Algorithm).
- Phần 2: Ma trận phân tích 4 nhóm tín hiệu hành vi mua sắm B2B số hóa.
- Phần 3: Quy tắc kích hoạt Cửa sổ Thời cơ Vàng và khuyến nghị kỹ thuật chốt sale AI.
- Phần 4: Bản thiết kế Giao diện Bảng điều khiển Quản trị Doanh thu Dự báo (Revenue Dashboard).

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Kiến trúc khoa học dữ liệu và mô hình dự báo hiện đại (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Công thức toán học DCR lượng hóa chính xác các hành vi tương tác số phức tạp (2.0 điểm).
- Mô hình học máy dự báo chính xác thời điểm vàng chốt đơn với độ tin cậy trên 85% (1.5 điểm).

2. Tiêu chí 2: Quy tắc kích hoạt hành động kinh doanh thực tế (3.5 điểm)
- Cơ chế cảnh báo thông minh giúp nhân viên không bỏ lỡ khoảnh khắc khách hàng muốn mua nhất (2.0 điểm).
- Kế hoạch giải cứu các thương vụ bị đóng băng (Stalled Deals) khả thi và sắc bén (1.5 điểm).

3. Tiêu chí 3: Giá trị quản trị doanh thu cấp cao cho ban lãnh đạo (3.0 điểm)
- Bảng điều khiển trực quan hỗ trợ dự báo chính xác dòng tiền doanh thu quý (1.5 điểm).
- Nâng cao tỷ lệ chốt đơn thành công toàn tập đoàn viễn thông tăng trưởng 20% (1.5 điểm).

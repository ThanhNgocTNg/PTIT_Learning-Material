# Bài tập về nhà: Thiết kế Quy trình Phối hợp Chuyển giao Khách hàng Sau Chốt Đơn FPT Telecom

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S15_L01_BTVN_TK_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 15 - Quản lý mối quan hệ khách hàng
- **Lesson:** Lesson 1: Xây dựng mối quan hệ lâu dài với khách hàng
- **Mức độ:** Mức 5: Thiết kế (TK) - Xuất sắc
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Tại FPT Telecom, sau khi nhân viên bán hàng ký kết hợp đồng dịch vụ kênh truyền số liệu Internet leased-line với khách hàng doanh nghiệp, dự án cần được chuyển giao nhịp nhàng cho đội ngũ Kỹ thuật triển khai và Chăm sóc khách hàng (Customer Success).

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Quản lý Khách hàng Doanh nghiệp (B2B Account Executive)

Thực tế ghi nhận nhiều trường hợp sau khi ký hợp đồng, nhân viên bán hàng bàn giao thông tin thiếu sót hoặc không thông báo kịp thời cho đội kỹ thuật, dẫn đến việc kéo cáp chậm trễ, cấu hình sai địa chỉ IP tĩnh mà khách hàng yêu cầu, khiến khách hàng bức xúc ngay trong tháng đầu tiên sử dụng. Bạn hãy thiết kế Quy trình Chuyển giao Khách hàng Sau Bán 4 Bước (Post-sale Customer Handover Protocol) giữa bộ phận Bán hàng và bộ phận Vận hành Kỹ thuật nhằm đảm bảo trải nghiệm dịch vụ liền mạch.

## 4. Dữ liệu / Thông tin đầu vào
| Giai đoạn chuyển giao dự án B2B | Bộ phận chịu trách nhiệm chính | Tài liệu / Biên bản bắt buộc bàn giao | Thời hạn hoàn thành tối đa |
| :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Họp bàn giao nội bộ (Internal Handover)** | Sales & Quản lý Kỹ thuật Dự án | Phiếu yêu cầu kỹ thuật chi tiết (Service Order Form) | Trong 24 giờ sau ký hợp đồng |
| **Giai đoạn 2: Khảo sát thực địa & Triển khai kéo cáp** | Đội ngũ Kỹ sư Viễn thông FPT | Biên bản khảo sát hạ tầng & Lộ trình thi công | Tối đa 48 giờ làm việc |
| **Giai đoạn 3: Kiểm thử đường truyền & Nghiệm thu (UAT)** | Kỹ sư FPT & Trưởng phòng IT Khách | Biên bản kiểm thử kỹ thuật và đo tốc độ băng thông | Ngay khi hoàn tất lắp đặt |
| **Giai đoạn 4: Kích hoạt dịch vụ & Bàn giao CSKH** | Chuyên viên Customer Success (CSM) | Thư chào mừng chính thức & Hướng dẫn liên hệ hỗ trợ | Trong vòng 4 giờ sau nghiệm thu |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết kế sơ đồ luồng phối hợp 4 giai đoạn chuyển giao khách hàng
Mô tả chi tiết nhiệm vụ và trách nhiệm phối hợp của nhân viên bán hàng từ lúc có hợp đồng ký kết đến khi khách hàng sử dụng dịch vụ ổn định.

### Nhiệm vụ 2: Xây dựng Phiếu Bàn giao Yêu cầu Kỹ thuật Nội bộ (Internal Handover Brief)
Thiết kế biểu mẫu bàn giao gồm các thông tin trọng yếu: Thông số băng thông, số lượng IP tĩnh, đầu mối kỹ thuật phía khách hàng, và các cam kết đặc biệt mà Sales đã hứa hẹn.

### Nhiệm vụ 3: Thiết lập quy chuẩn Cuộc gọi Xác nhận Hài lòng Đầu tiên (Day-3 Check-in Call)
Soạn thảo kịch bản cuộc gọi điện thoại của nhân viên bán hàng sau 3 ngày kể từ khi kích hoạt dịch vụ để kiểm tra sự hài lòng của khách hàng và củng cố mối quan hệ lâu dài.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Sơ đồ quy trình phối hợp 4 giai đoạn chuyển giao sau bán hàng B2B.
- Phần 2: Biểu mẫu Phiếu Bàn giao Yêu cầu Kỹ thuật Nội bộ (Internal Handover Brief).
- Phần 3: Kịch bản cuộc gọi thăm hỏi và xác nhận chất lượng dịch vụ (Day-3 Check-in).

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Quy trình chuyển giao liền mạch, khoa học (3.5 điểm)
- Tuân thủ chuẩn mực đạo đức nghề bán hàng và quy định pháp luật hiện hành.
- Phân định rõ trách nhiệm giữa Sales, Kỹ thuật và Customer Success (2.0 điểm).
- Thời hạn thực hiện (SLA) hợp lý, khả thi (1.5 điểm).

2. Tiêu chí 2: Biểu mẫu bàn giao kỹ thuật chuẩn xác, đầy đủ (3.5 điểm)
- Ghi nhận đầy đủ các thông tin cốt lõi, tránh việc thất lạc yêu cầu của khách (2.0 điểm).
- Thiết kế rõ ràng, dễ sử dụng cho các phòng ban (1.5 điểm).

3. Tiêu chí 3: Kỹ năng chăm sóc sau bán tận tâm (3.0 điểm)
- Cuộc gọi thăm hỏi Day-3 thể hiện tinh thần trách nhiệm trọn vẹn của người bán hàng (1.5 điểm).
- Lời thoại chân thành, xây dựng nền tảng vững chắc cho việc tái tục và bán thêm dịch vụ (1.5 điểm).

# Bài tập về nhà: Thiết kế chiến lược đàm phán hợp đồng mức dịch vụ (SLA) và điều khoản phạt vi phạm với Ngân hàng cho FPT Software

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S09_L01_BTVN_VDNC_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 09 - Kỹ năng đàm phán bán hàng
- **Lesson:** Lesson 2: Các chiến thuật đàm phán với khách hàng
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Trung bình
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
FPT Software đàm phán hợp đồng bảo trì và vận hành hệ thống phần mềm ngân hàng số (Core Banking Support) trị giá 1.5 triệu USD/năm với một ngân hàng thương mại cổ phần lớn.

## 3. Tình huống
**Vai trò của sinh viên:** Giám đốc Hợp đồng & Pháp lý Thương mại (Commercial Legal Director)

Ban Pháp chế và Giám đốc Rủi ro của Ngân hàng đưa ra bản dự thảo hợp đồng với các điều khoản vô cùng ngặt nghèo: Thời gian phản ứng sự cố cấp độ 1 phải dưới 5 phút, thời gian khắc phục triệt để dưới 30 phút; nếu hệ thống gián đoạn quá 1 giờ trong tháng, FPT Software phải chịu phạt 20% giá trị hợp đồng năm (tương đương 300,000 USD) và bồi thường toàn bộ thiệt hại giao dịch của khách hàng. Đây là điều khoản có thể đẩy doanh nghiệp vào rủi ro pháp lý khôn lường. Bạn cần thiết kế chiến lược đàm phán điều chỉnh các điều khoản SLA và mức trần bồi thường (Liability Cap) về mức an toàn.

## 4. Dữ liệu / Thông tin đầu vào
| Điều khoản dự thảo của Ngân hàng | Rủi ro pháp lý khôn lường | Đề xuất sửa đổi của FPT Software | Căn cứ đàm phán chuẩn quốc tế |
| :--- | :--- | :--- | :--- |
| Thời gian khắc phục sự cố cấp 1: dưới 30 phút | Không khả thi với các lỗi phần cứng hoặc cáp quang biển | Phản ứng trong 15 phút, giải pháp tạm thời trong 1 giờ, khắc phục triệt để trong 4 giờ | Tiêu chuẩn ITIL và thông lệ dịch vụ CNTT ngân hàng toàn cầu |
| Phạt 20% giá trị hợp đồng nếu gián đoạn 1 giờ | Mức phạt vi phạm vượt quá quy định của Luật Thương mại | Phạt theo tỷ lệ phần trăm giờ gián đoạn, tối đa không quá 8% giá trị tháng phát sinh | Điều 301 Luật Thương mại Việt Nam: Phạt vi phạm tối đa 8% phần nghĩa vụ bị vi phạm |
| Bồi thường toàn bộ thiệt hại giao dịch của khách hàng | Thiệt hại gián tiếp vô hạn (Consequential Damages) | Loại trừ thiệt hại gián tiếp, giới hạn tổng mức bồi thường (Cap) không quá 100% giá trị hợp đồng năm | Thông lệ hợp đồng mẫu dịch vụ công nghệ thông tin quốc tế / Agile IT Contracts |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Phân tích 3 rủi ro pháp lý và vận hành cốt tử trong dự thảo hợp đồng
Chỉ ra nguy cơ khủng hoảng nghiêm trọng khi cam kết thời gian khắc phục sự cố phi thực tế và rủi ro bồi thường thiệt hại gián tiếp vô hạn.

### Nhiệm vụ 2: Xây dựng khung tiêu chuẩn dịch vụ SLA 4 cấp độ khả thi
Thiết lập bảng phân loại sự cố (Khẩn cấp, Cao, Trung bình, Thấp) kèm thời gian phản hồi và thời gian xử lý thực tế.

### Nhiệm vụ 3: Áp dụng căn cứ pháp luật Việt Nam và thông lệ quốc tế để đàm phán Mức trần trách nhiệm
Dẫn chiếu Điều 301 Luật Thương mại về mức phạt 8% và điều khoản giới hạn trách nhiệm bồi thường thiệt hại.

### Nhiệm vụ 4: Soạn thảo kịch bản đối thoại bảo vệ phương án sửa đổi trước Hội đồng Pháp chế Ngân hàng
Lời thoại sắc sảo, đĩnh đạc chứng minh rằng một cam kết khả thi và minh bạch sẽ bảo vệ an toàn cho cả hai bên tốt hơn một cam kết vượt quá năng lực thực tế.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Báo cáo phân tích rủi ro pháp lý và điểm nghẽn SLA trong dự thảo ngân hàng.
- Phần 2: Ma trận phân loại sự cố và thời gian khắc phục chuẩn ITIL 4 cấp độ.
- Phần 3: Lập luận pháp lý về Mức trần trách nhiệm (Liability Cap) và Luật Thương mại.
- Phần 4: Kịch bản đàm phán đối thoại chuyên sâu với Ban Pháp chế Ngân hàng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Kiến thức pháp lý thương mại và công nghệ thông tin xuất sắc (3.5 điểm)
- Hiểu đúng và dẫn chứng chính xác Điều 301 Luật Thương mại Việt Nam về giới hạn phạt 8% (2.0 điểm).
- Phân biệt rành mạch giữa thiệt hại trực tiếp và thiệt hại gián tiếp (Consequential Damages) (1.5 điểm).

2. Tiêu chí 2: Thiết kế khung SLA khoa học và bảo vệ nguồn lực (3.5 điểm)
- Ma trận 4 cấp độ sự cố có tiêu chí định lượng rõ ràng, phù hợp năng lực kỹ thuật thực tế (2.0 điểm).
- Cơ chế tính thời gian gián đoạn loại trừ các trường hợp bất khả kháng hoặc lỗi từ phía ngân hàng (1.5 điểm).

3. Tiêu chí 3: Bản lĩnh đàm phán đối tác chiến lược cấp cao (3.0 điểm)
- Phong thái tự tin, tôn trọng pháp luật và quy chuẩn quản trị rủi ro ngân hàng (1.5 điểm).
- Khẳng định FPT là đối tác chia sẻ rủi ro lâu dài chứ không phải nhà thầu nhận bừa để lấy việc (1.5 điểm).

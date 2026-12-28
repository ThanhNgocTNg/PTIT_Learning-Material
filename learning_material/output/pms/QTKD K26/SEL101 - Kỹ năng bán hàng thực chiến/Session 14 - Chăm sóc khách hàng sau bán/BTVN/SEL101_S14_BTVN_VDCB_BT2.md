# Bài tập về nhà: Tính toán chỉ số CLV, CAC và tỷ lệ khách hàng rời bỏ Churn Rate tại chuỗi phòng tập California Fitness

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S14_L01_BTVN_VDCB_BT2
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 14 - Chăm sóc khách hàng sau bán
- **Lesson:** Lesson 2: Giữ chân khách hàng
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Dễ
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
California Fitness kinh doanh các gói thẻ hội viên tập luyện thể hình, yoga và bơi lội từ 12 đến 36 tháng.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Phân tích Dữ liệu Khách hàng (CRM Analyst)

Ban Giám đốc chuỗi phòng tập California Fitness nhận thấy chi phí tìm kiếm khách hàng mới ngày càng tăng cao, trong khi tỷ lệ hội viên không gia hạn thẻ sau năm đầu tiên lên đến 35%. Bạn được giao nhiệm vụ tính toán các chỉ số tài chính khách hàng nền tảng bao gồm Tỷ lệ rời bỏ (Churn Rate), Chi phí thu hút khách hàng mới (CAC) và Giá trị vòng đời khách hàng (CLV) để đề xuất biện pháp giữ chân hội viên.

## 4. Dữ liệu / Thông tin đầu vào
| Chỉ số tài chính & vận hành | Giá trị năm trước | Giá trị năm nay | Đơn vị tính |
| :--- | :--- | :--- | :--- |
| **Tổng số hội viên đầu năm (S)** | 50.000 | 52.000 | Hội viên |
| **Số hội viên không tái tục thẻ trong năm (L)** | 16.000 | 18.200 | Hội viên |
| **Tổng chi phí tiếp thị & hoa hồng bán thẻ mới (Sales & Marketing Cost)** | 25.000.000.000 | 30.000.000.000 | VNĐ |
| **Số hội viên mới ký hợp đồng trong năm (N)** | 18.000 | 17.500 | Hội viên |
| **Doanh thu trung bình trên mỗi hội viên/năm (ARPU)** | 14.000.000 | 15.000.000 | VNĐ |
| **Biên lợi nhuận gộp (Gross Margin %)** | 40% | 40% | % |
| **Thời gian gắn bó trung bình của hội viên (Customer Lifespan: t = 1 / Churn)** | 3,125 | 2,857 | Năm |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Tính toán chỉ số Churn Rate, CAC và CLV năm nay
Áp dụng các công thức chuẩn mực đã học tại bài đọc:
- Churn Rate (%) = (Số hội viên rời bỏ L / Tổng số hội viên đầu năm S) × 100
- CAC = Tổng chi phí Sales & Marketing / Số hội viên mới N
- Customer Lifespan (t) = 1 / Churn Rate
- CLV = Doanh thu trung bình/năm (ARPU) × Thời gian gắn bó trung bình (Customer Lifespan) × Biên lợi nhuận gộp (%).

### Nhiệm vụ 2: Đánh giá tỷ lệ CLV / CAC và đề xuất giải pháp cải thiện
So sánh tỷ lệ CLV/CAC năm nay với chuẩn mực ngành dịch vụ thể thao (>= 3.0) và đưa ra 2 giải pháp chăm sóc khách hàng nhằm nâng cao tỷ lệ tái tục thẻ của hội viên.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Bảng tính toán chi tiết 4 chỉ số: Churn Rate, CAC, CLV và tỷ lệ CLV/CAC.
- Phần 2: Báo cáo nhận định hiệu quả tài chính và 2 giải pháp giữ chân hội viên thực tế.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Tính toán chính xác các công thức tài chính CRM (5.0 điểm)
- Tính đúng Churn Rate năm nay = 18.200 / 52.000 = 35,0% (1.5 điểm).
- Tính đúng CAC = 30.000.000.000 / 17.500 = 1.714.286 VNĐ/hội viên mới (1.5 điểm).
- Tính đúng CLV = 15.000.000 × 2,857 × 40% ≈ 17.142.000 VNĐ (hoặc 15.000.000 × (1 / 0,35) × 40% ≈ 17.142.857 VNĐ) và Tỷ lệ CLV / CAC = 17.142.857 / 1.714.286 ≈ 10,0 lần (2.0 điểm).

2. Tiêu chí 2: Đề xuất giải pháp giữ chân hội viên gắn liền với thực tế (5.0 điểm)
- Phân tích đúng nguyên nhân vì sao tỷ lệ rời bỏ 35% là mức báo động cần can thiệp (2.5 điểm).
- Đưa ra giải pháp kích hoạt thói quen tập luyện trong 30 ngày đầu để giảm tỷ lệ bỏ dở (2.5 điểm).

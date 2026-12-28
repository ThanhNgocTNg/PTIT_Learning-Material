# Bài tập về nhà: Thiết lập phễu bán hàng Sales Pipeline và chấm điểm Lead Scoring trên Base CRM

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S16_L01_BTVN_VDCB_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 16 - Ứng dụng công nghệ trong bán hàng
- **Lesson:** Lesson 1: CRM & quản lý khách hàng
- **Mức độ:** Mức 1: Vận dụng cơ bản (VDCB) - Dễ
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Base.vn cung cấp nền tảng quản trị doanh nghiệp toàn diện bao gồm Base CRM, Base Wework, Base HRM cho hơn 9.000 khách hàng doanh nghiệp tại Việt Nam.

## 3. Tình huống
**Vai trò của sinh viên:** Chuyên viên Vận hành Bán hàng (Sales Operations Executive)

Một công ty dịch vụ logistics tiếp nhận hàng trăm đầu mối khách hàng tiềm năng (Leads) mỗi ngày từ website và mạng xã hội. Nhằm giúp nhân viên tập trung vào những khách hàng tiềm năng nhất, công ty triển khai phần mềm Base CRM. Bạn được giao nhiệm vụ thiết lập cấu trúc Phễu bán hàng (Sales Pipeline) 5 giai đoạn và áp dụng thang điểm Chấm điểm Tiềm năng (Lead Scoring) để phân loại khách hàng tự động theo 3 nhóm: Hot Lead (>= 60 điểm), Warm Lead (40 - 59 điểm) và Cold Lead (< 40 điểm).

## 4. Dữ liệu / Thông tin đầu vào
| Tiêu chí chấm điểm Lead Scoring | Dữ liệu nhân khẩu học & Hành vi tương tác | Điểm số quy định |
| :--- | :--- | :--- |
| **Quy mô doanh nghiệp của Lead** | Doanh nghiệp từ 50 nhân sự trở lên | +30 điểm |
| **Chức danh người để lại thông tin** | Giám đốc điều hành (CEO) / Giám đốc Vận hành (COO) | +25 điểm |
| **Hành vi tương tác trên Website** | Tải tài liệu Báo cáo ngành & Xem trang Bảng giá phần mềm | +20 điểm |
| **Địa chỉ hòm thư điện tử** | Email tên miền doanh nghiệp (@congty.com) | +15 điểm |
| **Hòm thư cá nhân miễn phí** | Email cá nhân (@gmail.com, @yahoo.com) | -10 điểm |
| **Không nghe máy sau 2 lần gọi** | Nhân viên gọi điện không bắt máy | -15 điểm |

**Quy định phân luồng hành động theo thang điểm:**
- **Hot Lead (Tổng điểm >= 60):** Chuyển ngay cho chuyên viên bán hàng liên hệ tư vấn trực tiếp trong vòng 2 giờ làm việc.
- **Warm Lead (Tổng điểm từ 40 đến 59):** Gửi email cung cấp tài liệu case study và mời tham dự webinar chuyên đề.
- **Cold Lead (Tổng điểm < 40):** Lưu trữ trên hệ thống, đưa vào chuỗi email marketing nuôi dưỡng tự động hàng tháng.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Thiết lập cấu trúc 5 giai đoạn chuẩn của Phễu bán hàng trên Base CRM
Mô tả mục tiêu và tiêu chí vượt cổng của 5 giai đoạn: (1) Tiếp nhận Lead -> (2) Đủ điều kiện (SQL) -> (3) Demo giải pháp -> (4) Báo giá & Đàm phán -> (5) Ký hợp đồng thành công (Closed-Won).

### Nhiệm vụ 2: Áp dụng thang điểm Lead Scoring để phân loại và xử lý khách hàng mẫu
Tính tổng điểm cho một khách hàng mẫu: CEO công ty quy mô 100 nhân sự (+55 điểm), sử dụng email doanh nghiệp (+15 điểm), đã xem trang bảng giá (+20 điểm). Xác định tổng điểm, phân loại nhóm Lead (Hot/Warm/Cold) và chỉ định hành động tác nghiệp cụ thể của nhân viên bán hàng.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Khung 5 giai đoạn Phễu bán hàng (Pipeline) trên hệ thống Base CRM.
- Phần 2: Bảng tính điểm khách hàng mẫu, phân loại nhóm Lead và quy định hành động tương ứng.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Thiết kế cấu trúc phễu bán hàng khoa học, logic (5.0 điểm)
- Các giai đoạn trong Pipeline phân định rành mạch tiêu chí qua cổng (Stage Gates) (2.5 điểm).
- Mỗi giai đoạn gắn liền với hành động cụ thể của nhân viên bán hàng (2.5 điểm).

2. Tiêu chí 2: Cơ chế chấm điểm Lead Scoring thực tế, chuẩn xác (5.0 điểm)
- Tính đúng tổng điểm khách hàng mẫu: 30 + 25 + 20 + 15 = 90 điểm (2.5 điểm).
- Phân loại chính xác là Hot Lead (>= 60 điểm) và chỉ định hành động liên hệ tư vấn trực tiếp trong vòng 2 giờ làm việc (2.5 điểm).

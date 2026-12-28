# Bài tập về nhà: Phân tích tiêu chí chuyển đổi qua từng cổng kiểm soát từ MQL sang SQL tại TopCV

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S16_L01_BTVN_PT_BT1
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 16 - Ứng dụng công nghệ trong bán hàng
- **Lesson:** Lesson 1: CRM & quản lý khách hàng
- **Mức độ:** Mức 3: Phân tích (PT) - Khá
- **Thời gian làm bài dự kiến:** 45 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
TopCV là nền tảng công nghệ tuyển dụng thông minh hàng đầu Việt Nam phục vụ hơn 200.000 doanh nghiệp nhà tuyển dụng.

## 3. Tình huống
**Vai trò của sinh viên:** Trưởng bộ phận Vận hành Doanh thu (Revenue Operations Lead / RevOps)

Tại TopCV, mâu thuẫn muôn thuở giữa bộ phận Marketing và bộ phận Bán hàng (Sales) đang bùng phát: Marketing báo cáo mang về 3.000 Lead mỗi tháng (MQL - Marketing Qualified Leads) từ các chiến dịch tải Báo cáo Thị trường Tuyển dụng; trong khi đội ngũ Bán hàng than phiền rằng 80% số lead này là sinh viên, ứng viên tìm việc hoặc các doanh nghiệp siêu nhỏ không có ngân sách tuyển dụng, khiến tỷ lệ chuyển đổi thành Khách hàng đủ chuẩn bán hàng (SQL - Sales Qualified Leads) chỉ đạt 8%. Bạn được giao nhiệm vụ phân tích các tiêu chí chuyển đổi qua cổng kiểm soát (Stage Gate Criteria) theo khung B.A.N.T để chuẩn hóa luồng bàn giao MQL - SQL.

## 4. Dữ liệu / Thông tin đầu vào
| Khung tiêu chuẩn B.A.N.T | Tiêu chí Lead thô của Marketing (MQL) | Tiêu chí đủ chuẩn Bán hàng tiếp nhận (SQL) | Tỷ lệ rớt phễu hiện tại (%) |
| :--- | :--- | :--- | :--- |
| **B - Budget (Ngân sách)** | Bất kỳ ai để lại thông tin tải tài liệu | Doanh nghiệp có ngân sách tuyển dụng tối thiểu 15 triệu/quý | 45% (Không có ngân sách) |
| **A - Authority (Thẩm quyền)** | Chuyên viên nhân sự, thực tập sinh, sinh viên | Trưởng phòng Nhân sự (HRM), Giám đốc tuyển dụng, CEO | 30% (Không có quyền quyết định) |
| **N - Need (Nhu cầu tuyển dụng)** | Tò mò đọc báo cáo xu hướng lương | Đang có nhu cầu cấp bách tuyển dụng từ 3 vị trí nhân sự trở lên trong 30 ngày | 15% (Chưa có nhu cầu thực tế) |
| **T - Timeline (Tiến độ triển khai)** | Không xác định thời gian | Có kế hoạch giải ngân và đăng tin tuyển dụng trong vòng 14 ngày tới | 10% (Chỉ khảo sát cho tương lai xa) |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Bóc tách nguyên nhân gây đứt gãy luồng chuyển đổi MQL sang SQL
Chỉ ra vì sao việc chỉ chạy theo số lượng lead tải tài liệu miễn phí mà không lọc qua bộ tiêu chuẩn B.A.N.T gây lãng phí nguồn lực đội Sales.

### Nhiệm vụ 2: Thiết lập định nghĩa rõ ràng về MQL và SQL được hai bên thống nhất
Quy định rõ ngưỡng thông tin bắt buộc phải có trước khi hệ thống CRM tự động phân bổ lead về cho nhân viên kinh doanh.

### Nhiệm vụ 3: Xây dựng Thỏa thuận Hợp tác Dịch vụ Nội bộ (Internal SLA) giữa Marketing và Sales
Cam kết: Marketing lọc đủ tiêu chí B.A.N.T đạt chuẩn SQL; Sales cam kết liên hệ SQL trong vòng tối đa 30 phút sau khi nhận lead.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Cơ sở lý luận về MQL, SQL và Khung tiêu chuẩn chất lượng B.A.N.T.
- Phần 2: Phân tích thực trạng đứt gãy luồng lead tại TopCV và số liệu rớt phễu.
- Phần 3: Bản Thỏa thuận SLA chuẩn hóa cổng kiểm soát bàn giao chìa khóa trao tay.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Nắm vững và vận dụng xuất sắc khung tiêu chuẩn B.A.N.T (5.0 điểm)
- Hiểu đúng và phân tích sắc sảo 4 yếu tố Budget, Authority, Need, Timeline trong sàng lọc lead B2B (2.5 điểm).
- Chỉ rõ nguyên nhân gốc rễ của mâu thuẫn Marketing - Sales xuất phát từ việc thiếu thống nhất tiêu chí cổng (2.5 điểm).

2. Tiêu chí 2: Thiết kế quy chuẩn SLA thực thi hiệu quả trên nền tảng CRM (5.0 điểm)
- Quy định rõ ràng điều kiện bắt buộc để một Lead được công nhận là SQL (2.5 điểm).
- Cơ chế SLA phản hồi trong 30 phút giúp tăng tỷ lệ chốt đơn lên gấp 3 lần so với liên hệ chậm trễ (2.5 điểm).

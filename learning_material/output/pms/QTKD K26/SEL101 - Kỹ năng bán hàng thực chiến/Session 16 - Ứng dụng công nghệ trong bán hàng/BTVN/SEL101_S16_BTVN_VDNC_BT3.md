# Bài tập về nhà: Áp dụng mô hình Dự báo Doanh số theo Trọng số xác suất Weighted Pipeline tại Sunhouse

## 1. Thông tin bài tập
- **Mã bài tập:** SEL101_S16_L01_BTVN_VDNC_BT3
- **Học phần:** SEL101 - Kỹ năng bán hàng thực chiến
- **Session:** Session 16 - Ứng dụng công nghệ trong bán hàng
- **Lesson:** Lesson 3: Quản lý số liệu & báo cáo bán hàng
- **Mức độ:** Mức 2: Vận dụng nâng cao (VDNC) - Trung bình
- **Thời gian làm bài dự kiến:** 60 phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
Sunhouse phân phối thiết bị gia dụng và điện gia dụng thông qua hệ thống kênh phân phối dự án B2B và chuỗi đại lý lớn.

## 3. Tình huống
**Vai trò của sinh viên:** Trưởng phòng Phân tích Kế hoạch Kinh doanh (Sales Planning & Forecasting Manager)

Dự báo doanh số thiếu chính xác là nguyên nhân trực tiếp dẫn đến việc nhà máy sản xuất thừa tồn kho hoặc thiếu hàng phục vụ thị trường mùa vụ cao điểm Tết. Nếu chỉ cộng dồn tổng giá trị tất cả các cơ hội kinh doanh đang chào bán mà không tính đến xác suất thành công của từng giai đoạn, doanh số dự báo sẽ bị 'ảo' và phóng đại gấp đôi thực tế. Bạn hãy áp dụng Mô hình Dự báo Doanh số theo Trọng số xác suất của Phễu bán hàng (Weighted Pipeline Forecasting) để tính toán doanh số kỳ vọng thực tế cho Quý 4 của Sunhouse.

## 4. Dữ liệu / Thông tin đầu vào
| Giai đoạn trong Phễu bán hàng (Pipeline Stages) | Xác suất chốt đơn thành công (%) | Số lượng cơ hội (Deals) | Tổng giá trị danh nghĩa chưa tính trọng số (VND) | Doanh số dự báo có trọng số (Weighted Value) |
| :--- | :--- | :--- | :--- | :--- |
| **Giai đoạn 1: Tiếp cận & Khảo sát nhu cầu** | 10% | 40 hợp đồng | 20.000.000.000 đ | ? |
| **Giai đoạn 2: Trình bày giải pháp & Báo giá** | 50% | 25 hợp đồng | 15.000.000.000 đ | ? |
| **Giai đoạn 3: Đàm phán điều khoản thương mại** | 75% | 15 hợp đồng | 12.000.000.000 đ | ? |
| **Giai đoạn 4: Chờ phê duyệt & Ký hợp đồng** | 90% | 10 hợp đồng | 8.000.000.000 đ | ? |
| **Tổng cộng toàn bộ Phễu bán hàng** | - | **90 hợp đồng** | **55.000.000.000 đ** | **?** |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
Sinh viên hoàn thành các nhiệm vụ trọng tâm sau:

### Nhiệm vụ 1: Tính toán Doanh số dự báo có trọng số cho từng giai đoạn và tổng phễu
Áp dụng công thức: Weighted Value = Tổng giá trị danh nghĩa * Xác suất chốt đơn của giai đoạn đó.

### Nhiệm vụ 2: So sánh đối chiếu giữa Doanh số danh nghĩa và Doanh số trọng số
Chỉ ra sự chênh lệch lớn giữa con số 55 tỷ đồng danh nghĩa và con số thực tế có thể thu hồi, giải thích tác động của sự chênh lệch này đến kế hoạch nhập nguyên vật liệu của nhà máy.

### Nhiệm vụ 3: Đề xuất 2 biện pháp gia tăng tốc độ luân chuyển dòng phễu (Pipeline Velocity)
Xác định công thức: Tốc độ phễu = (Số cơ hội * Tỷ lệ chốt * Giá trị trung bình) / Thời gian chu kỳ bán hàng và đề xuất cách rút ngắn thời gian chốt ở Giai đoạn 2 và 3.

## 6. Yêu cầu sản phẩm đầu ra
- **Hình thức nộp bài:** Sinh viên nộp bài làm dưới dạng tệp văn bản (Word .docx, PDF .pdf, Excel .xlsx hoặc Markdown .md) theo quy định của hệ thống LMS.
- **Cấu trúc sản phẩm bắt buộc:**
- Phần 1: Khung lý thuyết và công thức toán học mô hình Weighted Pipeline Forecasting.
- Phần 2: Bảng tính toán chi tiết doanh số kỳ vọng từng giai đoạn và phân tích độ lệch rủi ro.
- Phần 3: Chiến lược tối ưu hóa Tốc độ luân chuyển phễu bán hàng (Pipeline Velocity) tại Sunhouse.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm tổng: 10.0 điểm. Toàn bộ tiêu chí chấm điểm được phân rã chi tiết dưới đây:

1. Tiêu chí 1: Tính toán chính xác, khoa học các giá trị tài chính dự báo (5.0 điểm)
- Tính đúng từng giai đoạn: GĐ1 = 2 tỷ; GĐ2 = 4.5 tỷ; GĐ3 = 7.2 tỷ; GĐ4 = 7.2 tỷ (2.5 điểm).
- Tính đúng Tổng doanh số trọng số kỳ vọng = 2.0 + 4.5 + 7.2 + 7.2 = 20.900.000.000 VNĐ (đạt 38% so với danh nghĩa 55 tỷ) (2.5 điểm).

2. Tiêu chí 2: Phân tích sâu sắc bài toán vận hành và tối ưu hóa phễu (5.0 điểm)
- Cảnh báo rủi ro tồn kho nếu Ban Giám đốc sản xuất theo con số danh nghĩa 55 tỷ thay vì 20.9 tỷ (2.5 điểm).
- Vận dụng chuẩn xác công thức Pipeline Velocity để thúc đẩy rút ngắn thời gian đàm phán hợp đồng (2.5 điểm).

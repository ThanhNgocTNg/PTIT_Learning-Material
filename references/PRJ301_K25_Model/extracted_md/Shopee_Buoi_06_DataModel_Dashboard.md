BUỔI 6 – MÔ HÌNH DỮ LIỆU & DASHBOARD BI

Hướng dẫn thực hiện · PRJ303 · Shopee Việt Nam · Ngành Thương mại điện tử

Trọng tâm: Trực quan hóa & BI · Mẫu báo cáo nộp cuối buổi: 03_Mau_bao_cao_tien_do/Phien_06_Mo_hinh_du_lieu_va_Dashboard.docx

1. Mục tiêu

Biến kết quả phân tích thành công cụ ra quyết định dùng thường xuyên.

Thiết kế mô hình dữ liệu dạng sao và bộ measure bám cây KPI.

Kiểm tra dashboard với người dùng thật (usability test).

2. Yêu cầu

| # | Yêu cầu | Tiêu chí đạt |
| 1 | Mô hình dữ liệu | Lược đồ sao: ≥ 2 fact, ≥ 4 dimension, có Dim_Date; quan hệ đúng chiều |
| 2 | Measures | ≥ 12 measure bám cây KPI; có so sánh cùng kỳ, lũy kế, % thay đổi |
| 3 | Dashboard v1 | ≥ 3 trang: Tổng quan điều hành · Phân tích chuyên sâu vấn đề chính · Theo dõi vận hành/cảnh báo |
| 4 | Trải nghiệm | Bộ lọc, drill-down, tooltip, định dạng VNĐ, màu nhất quán, ngưỡng cảnh báo |
| 5 | Usability test | Người dùng thử trả lời 3 câu hỏi; ghi lại chỗ khó dùng |

3. Hướng dẫn thực hiện

Bước 1 – Xác định người dùng. Dashboard cho ít nhất 2 cấp người dùng. Gợi ý cho Shopee:

| Người dùng | Câu hỏi họ cần dashboard trả lời |
| CEO | Doanh thu, lợi nhuận, xu hướng và các nguồn bào mòn lợi nhuận |
| Giám đốc Marketing | CAC, giá trị vòng đời, hiệu quả từng chiến dịch, cohort |
| Trưởng Vận hành | Chất lượng giao hàng theo hãng/vùng, hoàn hàng, cảnh báo hằng ngày |

Bước 2 – Thiết kế mô hình dữ liệu (BI dẫn dắt). Gợi ý từ từ điển dữ liệu: Bảng sự kiện (fact): order_items (doanh thu, số lượng), orders, shipments, returns, reviews, web_traffic_daily, marketing_spend_daily. Bảng chiều (dimension): customers, products, suppliers, vouchers, cộng thêm một bảng Dim_Date tự tạo (ngày, tuần, tháng, quý, năm, ngày lễ/Tết, ngày đôi).

Tạo Dim_Date (ngày, tuần, tháng, quý, năm, thứ, ngày lễ/Tết, mùa cao điểm). Dùng dữ liệu đã làm sạch từ buổi 4. Kiểm tra: tổng doanh thu/số lượng trên dashboard khớp với số liệu đã kiểm chứng ở buổi 5.

Bước 3 – Measures. Tạo chỉ số (measure) cho các KPI ở buổi 3. Có thể nhờ AI viết công thức, nhưng người làm phải giải thích được công thức tính gì, trên dữ liệu nào. Mỗi measure ghi vào bảng định nghĩa: tên, công thức, ý nghĩa, định dạng.

Bước 4 – Dựng dashboard. Nguyên tắc: mỗi trang trả lời một nhóm câu hỏi của một người dùng; KPI quan trọng nhất ở góc trên bên trái; so sánh với mục tiêu/cùng kỳ; dùng màu để báo hiệu (đỏ = cần hành động), không để trang trí.

Bước 5 – Usability test chéo (30 phút). Một bạn nhóm khác đóng vai CEO, dùng dashboard trả lời 3 câu hỏi do nhóm đặt ra. Đo thời gian, ghi chỗ khó hiểu, sửa ngay.

4. Đầu ra

| Đầu ra | Hình thức | Người chủ trì | Hạn nộp |
| Sơ đồ mô hình dữ liệu | Ảnh chụp model view | BI | Cuối buổi 6 |
| Bảng định nghĩa measure | Mẫu buổi 6 – phần B | BI | Cuối buổi 6 |
| Dashboard v1 | File .pbix/link + ảnh chụp | BI | Cuối buổi 6 · bản v1 nộp trước buổi 7 |
| Kết quả usability test | Mẫu buổi 6 – phần D | BI | Cuối buổi 6 |

Tự kiểm tra trước khi nộp:

☐  Số liệu tổng trên dashboard khớp với số đã kiểm chứng

☐  Có Dim_Date và quan hệ 1–nhiều đúng chiều

☐  Mỗi trang có tiêu đề nói lên thông điệp chính

☐  Đã sửa ít nhất 2 điểm sau usability test
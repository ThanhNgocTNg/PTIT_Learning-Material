BUỔI 5 – PHÂN TÍCH KHÁM PHÁ & CHẨN ĐOÁN VỚI AI

Hướng dẫn thực hiện · PRJ303 · Shopee Việt Nam · Ngành Thương mại điện tử

Trọng tâm: Phân tích dữ liệu kinh doanh với AI · Mẫu báo cáo nộp cuối buổi: 03_Mau_bao_cao_tien_do/Phien_05_Insight_log.docx

1. Mục tiêu

Từ triệu chứng tìm ra nguyên nhân gốc rễ bằng dữ liệu.

Kiểm chứng (hoặc bác bỏ) các giả thuyết ở buổi 3.

Định lượng tác động tài chính của từng vấn đề.

2. Yêu cầu

| # | Yêu cầu | Tiêu chí đạt |
| 1 | Insight log | ≥ 5 insight; mỗi thành viên ≥ 1 insight do mình phân tích |
| 2 | Chiều sâu | ≥ 3 insight ở mức chẩn đoán (vì sao), không chỉ mô tả (cái gì) |
| 3 | Kỹ thuật | ≥ 1 phân tích dạng cohort/retention, RFM, phễu, Pareto, trước/sau, phân tích văn bản bằng AI hoặc dự báo |
| 4 | Tác động tài chính | Mỗi vấn đề ước tính được 'mất bao nhiêu tiền/năm' hoặc 'cơ hội bao nhiêu' |
| 5 | Phương pháp rõ ràng | Mỗi con số có mô tả cách tính (dữ liệu dùng, lọc/nối/gộp, công thức) đủ để làm lại |

3. Hướng dẫn thực hiện

Bước 1 – Bắt đầu từ câu hỏi, không từ biểu đồ. Mỗi thành viên nhận 1–2 giả thuyết từ buổi 3. Các hướng câu hỏi gợi ý cho Shopee:

| Hướng câu hỏi | Kỹ thuật gợi ý | Bảng dữ liệu chính |
| Lợi nhuận đang bị bào mòn ở đâu? | Thác nước (waterfall) từ doanh thu đến lợi nhuận, theo tháng | orders, order_items, shipments, returns, vouchers |
| Kênh/chiến dịch thu hút khách nào hiệu quả thật? | Cohort theo kênh và voucher đơn đầu; so sánh CAC với giá trị vòng đời | customers, orders, vouchers, marketing_spend_daily |
| Chất lượng giao hàng ra sao? | Tỉ lệ trễ/thất bại theo hãng × vùng × tháng | shipments, orders |
| Sản phẩm/nhà cung cấp nào gây hoàn hàng và đánh giá xấu? | Pareto; phân tích nội dung đánh giá bằng AI | returns, reviews, products, suppliers |
| Phễu mua hàng có điểm bất thường? | Phễu phiên → giỏ hàng → thanh toán → đơn, theo ngày và nền tảng | web_traffic_daily, orders |
| Nhóm khách nào cần giữ chân? | RFM, retention theo cohort | customers, orders |

Bước 2 – Quy trình phân tích chẩn đoán cho mỗi câu hỏi:

1. Đo tổng thể: chỉ số đó thay đổi thế nào theo thời gian (tháng/tuần)? Có điểm gãy không?

2. Tách theo chiều: khu vực, kênh, cửa hàng/chi nhánh, sản phẩm, nhân sự, đối tác, nhóm khách… Chiều nào cho khác biệt lớn nhất?

3. Đối chiếu thời điểm: điểm gãy có trùng sự kiện nào trong đề bài/phỏng vấn (đổi chính sách, chiến dịch, mở điểm mới, nâng cấp hệ thống…)?

4. Loại trừ giải thích khác: mùa vụ? tăng trưởng chung? thay đổi cơ cấu? So sánh với nhóm đối chứng.

5. Định lượng: nếu vấn đề không xảy ra, kết quả sẽ là bao nhiêu? Chênh lệch = tác động.

Bước 3 – Dùng AI đúng cách. Mô tả câu hỏi + cấu trúc bảng cho AI để nó phân tích trên dữ liệu đã làm sạch. Yêu cầu AI nêu rõ từng bước: dùng bảng nào, nối theo cột nào, lọc điều kiện gì, công thức chỉ số là gì. Đọc lại và kiểm tra hợp lý (tổng có khớp không, mẫu số có đúng không); khi nghi ngờ, kiểm tra chéo bằng một cách tính khác. Với dữ liệu văn bản (đánh giá, khiếu nại, phản hồi), dùng AI gom chủ đề và cảm xúc trên mẫu đã ẩn danh, rồi đếm lại trên toàn bộ dữ liệu.

Bước 4 – Ghi insight log theo cấu trúc: Câu hỏi → Phương pháp → Kết quả (số + biểu đồ) → Kết luận → Hàm ý hành động → Độ tin cậy & giới hạn.

Bước 5 – Phiên phản biện (30 phút). Mỗi nhóm trình bày 1 insight mạnh nhất; nhóm khác hỏi: "Có cách giải thích nào khác không?".

4. Đầu ra

| Đầu ra | Hình thức | Người chủ trì | Hạn nộp |
| Insight log ≥ 5 insight | Mẫu buổi 5 | Data + BI (mỗi người ≥ 1) | Cuối buổi 5 (bản đầu) |
| Mô tả phương pháp/prompt/file làm việc | Thư mục chung | Người làm insight | Cuối buổi 5 |
| SP4 – Báo cáo insight hoàn chỉnh | Word/PDF | Data + BI | Trước buổi 7 |

Tự kiểm tra trước khi nộp:

☐  Mỗi insight có số liệu + biểu đồ + hàm ý hành động

☐  ≥ 3 insight trả lời câu hỏi 'vì sao'

☐  Có ước tính tác động tài chính

☐  Mọi con số làm lại được theo phương pháp đã mô tả
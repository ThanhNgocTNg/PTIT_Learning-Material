BUỔI 1 – KHỞI ĐỘNG DỰ ÁN, LẬP NHÓM, LÀM QUEN DỮ LIỆU

Hướng dẫn thực hiện · PRJ303 · Shopee Việt Nam · Ngành Thương mại điện tử

Trọng tâm: Khởi động dự án, làm việc nhóm, tự học · Mẫu báo cáo nộp cuối buổi: 03_Mau_bao_cao_tien_do/Phien_01_Khoi_dong_Team_Charter.docx

Trước khi bắt đầu: tổng quan 10 buổi

Bộ hướng dẫn gồm 10 tài liệu, mỗi tài liệu ứng với một buổi. Mỗi buổi gồm 4 phần: Mục tiêu – Yêu cầu – Hướng dẫn thực hiện – Đầu ra, kèm danh sách tự kiểm tra. Cuối mỗi buổi, nhóm nộp báo cáo buổi theo mẫu tương ứng trong thư mục 03_Mau_bao_cao_tien_do.

Nguyên tắc chung

Mỗi buổi trên lớp gồm: phần nhắc lại kiến thức (20–30 phút) → workshop nhóm có giảng viên hướng dẫn → stand-up cuối buổi (mỗi nhóm báo cáo nhanh: đã làm gì, vướng gì, việc tiếp theo).

Phần lớn khối lượng phân tích và xây dựng làm ngoài giờ; thời gian trên lớp dùng để hướng dẫn, gỡ vướng, review.

Mọi thành viên phải hiểu toàn bộ dự án, không chỉ phần mình.

Mỗi tuần, mỗi sinh viên viết nhật ký học tập ½–1 trang.

Dữ liệu của nhóm: thư mục datasets gồm 11 bảng: customers, products, suppliers, orders, order_items, shipments, returns, reviews, vouchers, web_traffic_daily, marketing_spend_daily.

| Buổi | Chủ đề | Đầu ra chính | Mẫu báo cáo |
| 1 | Khởi động, Team Charter, làm quen dữ liệu | Team Charter, kế hoạch, bảng làm quen dữ liệu | Phien_01 |
| 2 | Phân tích hiện trạng AS-IS | Stakeholder map, BPMN AS-IS, pain point | Phien_02 |
| 3 | Nghiên cứu thị trường, chiến lược số & KPI | Thị trường & benchmark, trưởng thành số, cây KPI, giả thuyết | Phien_03 |
| 4 | Chất lượng & làm sạch dữ liệu · Checkpoint 1 | SP3 | Phien_04 |
| 5 | Phân tích chẩn đoán với AI | Insight log → SP4 | Phien_05 |
| 6 | Mô hình dữ liệu & dashboard | Dashboard v1 → SP5 | Phien_06 |
| 7 | TO-BE, luồng xử lý giải pháp & thiết kế AI Agent · Checkpoint 2 | TO-BE, SP6 nháp, Agent Design Canvas | Phien_07 |
| 8 | Xây & kiểm thử Agent, mô phỏng giải pháp, lộ trình & ROI | SP6, SP7, SP2, SP8 | Phien_08 |
| 9 | Demo Day – bảo vệ | Bài bảo vệ | Phien_09 |
| 10 | Tổng kết | Bản cuối, SP9, đánh giá đồng đẳng | Phien_10 |

1. Mục tiêu

Hiểu yêu cầu dự án, cách đánh giá và bối cảnh của Shopee Việt Nam.

Lập nhóm, phân vai, thống nhất cách làm việc (Team Charter).

Nạp được dữ liệu và có cái nhìn đầu tiên về từng bảng.

2. Yêu cầu

| # | Yêu cầu | Tiêu chí đạt |
| 1 | Team Charter 1–2 trang | Có mục tiêu nhóm, 5 vai trò, quy tắc giao tiếp, lịch họp, cách xử lý xung đột, chữ ký cả nhóm |
| 2 | Kế hoạch dự án | Bảng công việc/Gantt bám 10 buổi, mỗi việc có người phụ trách và hạn |
| 3 | Bảng làm quen dữ liệu | Đủ 11 bảng: số dòng, khoảng thời gian, khóa chính, 1–2 điểm lạ |
| 4 | 10 câu hỏi ban đầu | Câu hỏi cụ thể về doanh nghiệp, có thể trả lời bằng dữ liệu hoặc phỏng vấn |
| 5 | Không gian làm việc chung | Thư mục chung (Drive/OneDrive/GitHub) và bảng công việc (Trello/Notion…), mời giảng viên |

3. Hướng dẫn thực hiện

Bước 1 – Đọc đề (30 phút, cả nhóm). Mỗi người đọc 01_Ho_so_moi_tu_van_RFP, gạch chân: (a) mục tiêu của ban lãnh đạo, (b) các triệu chứng họ nhắc tới, (c) các nhận định có thể sai cần kiểm chứng. Thảo luận 10 phút để thống nhất cách hiểu.

Bước 2 – Phân vai (15 phút). Chọn 5 vai trò: Trưởng nhóm & Chiến lược số, BA, Data, BI, AI Agent (mô tả ở mục 9 đề bài). Mỗi người thêm 1 vai trò hỗ trợ.

Bước 3 – Team Charter (30 phút). Điền mẫu báo cáo buổi 1, phần A. Thống nhất: kênh liên lạc, thời gian phản hồi tối đa, lịch họp cố định hằng tuần, cách ra quyết định, cách xử lý khi có thành viên chậm việc.

Bước 4 – Làm quen dữ liệu (60 phút, Data dẫn dắt, cả nhóm cùng làm).

1. Mở datasets/data_dictionary.md và datasets/ERD.md, vẽ lại sơ đồ quan hệ bằng tay để hiểu cách các bảng nối với nhau.

2. Chọn công cụ và đưa dữ liệu vào: công cụ AI có khả năng đọc/phân tích file, AI Agent, Power BI/Power Query, Google Sheets, CSDL… đều được. Các bảng lớn nhất là order_items (526.209 dòng), orders (302.084 dòng), shipments (290.339 dòng), nên hãy thử trước xem công cụ có xử lý trọn vẹn được không (không bị cắt bớt dòng).

3. Với từng bảng: đếm dòng (đối chiếu với từ điển dữ liệu để chắc chắn không mất dòng), xem 20 dòng đầu, xác định khoảng thời gian của cột ngày, ghi lại điểm lạ đầu tiên nhìn thấy.

4. Thống nhất trong nhóm: mọi người hiểu mỗi dòng của từng bảng đại diện cho cái gì (một đơn hàng? một dòng hàng? một lần giao?) và các bảng nối với nhau qua cột nào. Đây là nguyên lý nền tảng cho mọi phân tích sau này, dù dùng công cụ gì.

Bước 5 – 10 câu hỏi ban đầu (20 phút). Mỗi người viết 2 câu hỏi; gộp, bỏ trùng, xếp ưu tiên.

Bước 6 – Kế hoạch dự án (20 phút, Trưởng nhóm). Lập bảng công việc theo 10 buổi (xem các buổi trong tài liệu này), gán người phụ trách và hạn.

Ngoài giờ: mỗi người viết nhật ký học tập tuần 1 theo mẫu "Đã học gì – Tự học thế nào – Khó khăn – Sẽ thử gì".

💡 Mẹo dùng AI: dán phần mô tả bảng (không dán dữ liệu cá nhân) vào trợ lý AI và nhờ nó gợi ý 10 câu hỏi kinh doanh, rồi so với câu hỏi của nhóm. Ghi lại prompt vào prompt log.

4. Đầu ra

| Đầu ra | Hình thức | Người chủ trì | Hạn nộp |
| Team Charter | Mẫu buổi 1 – phần A | Trưởng nhóm | Cuối buổi 1 |
| Kế hoạch dự án | Link bảng công việc + ảnh chụp | Trưởng nhóm | Cuối buổi 1 |
| Bảng làm quen dữ liệu | Mẫu buổi 1 – phần C | Data | Cuối buổi 1 |
| 10 câu hỏi ban đầu | Mẫu buổi 1 – phần D | BA | Cuối buổi 1 |

Tự kiểm tra trước khi nộp:

☐  Cả 5 thành viên đã ký Team Charter

☐  Đã đưa đủ 11 bảng vào công cụ của nhóm, số dòng khớp với từ điển dữ liệu

☐  Giảng viên đã được mời vào thư mục chung và bảng công việc

☐  Mỗi người đã có nhật ký học tập tuần 1
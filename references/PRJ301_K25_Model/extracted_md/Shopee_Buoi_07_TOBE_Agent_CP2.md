BUỔI 7 – QUY TRÌNH TO-BE, LUỒNG XỬ LÝ GIẢI PHÁP & THIẾT KẾ AI AGENT · CHECKPOINT 2

Hướng dẫn thực hiện · PRJ303 · Shopee Việt Nam · Ngành Thương mại điện tử

Trọng tâm: Phân tích nghiệp vụ, thiết kế giải pháp, AI Agent · Mẫu báo cáo nộp cuối buổi: 03_Mau_bao_cao_tien_do/Phien_07_TOBE_va_Thiet_ke_Agent_Checkpoint2.docx

1. Mục tiêu

Chuyển insight thành giải pháp: quy trình mới có BI và AI Agent.

Chọn đúng bài toán cho AI Agent (giá trị × khả thi × rủi ro).

Vẽ luồng xử lý của từng giải pháp để mô phỏng giải pháp sẽ vận hành thế nào trong thực tế.

Báo cáo tiến độ tại Checkpoint 2.

2. Yêu cầu

| # | Yêu cầu | Tiêu chí đạt |
| 1 | Quy trình TO-BE | 1–2 quy trình BPMN cho điểm nghẽn chính; bảng so sánh AS-IS vs TO-BE (thời gian, chi phí, rủi ro) |
| 2 | Yêu cầu & user story | ≥ 8 yêu cầu (MoSCoW), ≥ 6 user story có tiêu chí chấp nhận Given–When–Then |
| 3 | Chọn use case agent | Chấm ≥ 3 phương án theo giá trị, khả thi, rủi ro; gắn với pain point đã chứng minh ở SP4 |
| 4 | Agent Design Canvas | Người dùng, nhiệm vụ, đầu vào/đầu ra, công cụ & tích hợp, nguồn tri thức, bộ nhớ, guardrails, chỉ số thành công |
| 5 | Luồng xử lý giải pháp (SP6 bản nháp) | Kiến trúc tổng thể + luồng xử lý dữ liệu + luồng vận hành AI Agent + luồng cảnh báo/dashboard; đúng ký hiệu, có nhánh ngoại lệ và điểm con người phê duyệt |
| 6 | Checkpoint 2 | 8 phút: top insight, dashboard v1, luồng xử lý giải pháp, thiết kế agent |

3. Hướng dẫn thực hiện

Bước 1 – Vẽ TO-BE (BA dẫn dắt, 40 phút). Chọn 1–2 quy trình AS-IS có điểm nghẽn đã được chứng minh ở buổi 5. Vẽ lại quy trình mới: bước nào tự động hóa, bước nào có dashboard/cảnh báo hỗ trợ, bước nào AI Agent đảm nhận, con người vẫn quyết định ở đâu.

Bước 2 – Chọn use case cho AI Agent (AI Agent dẫn dắt). Gợi ý cho Shopee:

Agent cảnh báo vận chuyển: phát hiện tuyến/hãng giao trễ và tự đề xuất đổi hãng

Agent CSKH xử lý câu hỏi tình trạng đơn, khiếu nại giao hàng/đổi trả

Agent chấm rủi ro đơn COD trước khi xác nhận

Chấm từng phương án: Giá trị (giải pháp gắn với vấn đề tốn bao nhiêu tiền?), Khả thi (làm được trong 2 tuần với nền tảng đã học?), Rủi ro (sai thì hậu quả gì?). Tránh agent "cho có" như chatbot hỏi đáp chung chung không dùng dữ liệu của doanh nghiệp.

Bước 3 – Agent Design Canvas. Điền đủ các ô trong mẫu báo cáo: người dùng, nhiệm vụ, trigger, đầu vào/đầu ra, công cụ tích hợp, nguồn dữ liệu, guardrails, điểm con người phê duyệt, chỉ số thành công.

Bước 3b – Vẽ luồng xử lý giải pháp (cả nhóm, 40 phút; AI Agent + BI chủ trì). Mục đích: mô phỏng giải pháp chạy thế nào trong vận hành hằng ngày trước khi xây. Vẽ 4 sơ đồ:

| Sơ đồ | Thể hiện điều gì | Ký hiệu gợi ý |
| 1. Kiến trúc tổng thể | Các thành phần: nguồn dữ liệu → xử lý/làm sạch → nơi lưu → dashboard, AI Agent, kênh thông báo → người dùng; mũi tên là dòng dữ liệu | Sơ đồ khối/kiến trúc |
| 2. Luồng xử lý dữ liệu | Dữ liệu thô → kiểm tra chất lượng → làm sạch → tính chỉ số → cập nhật dashboard/agent; tần suất chạy; xử lý khi dữ liệu lỗi | Flowchart hoặc sơ đồ luồng dữ liệu (DFD) |
| 3. Luồng vận hành AI Agent | Trigger → các bước → gọi công cụ/dữ liệu → điểm quyết định (hình thoi) → nhánh ngoại lệ (thiếu dữ liệu, ngoài phạm vi, nghi ngờ tấn công, yêu cầu dữ liệu cá nhân) → con người phê duyệt → kết quả | Flowchart chuẩn |
| 4. Luồng cảnh báo & ra quyết định | Ai xem dashboard khi nào; chỉ số vượt ngưỡng nào thì cảnh báo ai; người nhận làm gì; kết quả được ghi nhận lại ở đâu | Swimlane theo phòng ban |

Nguyên tắc: mỗi sơ đồ có điểm bắt đầu/kết thúc, mỗi hình thoi quyết định có đủ các nhánh, ghi rõ ai/hệ thống nào thực hiện mỗi bước. Công cụ gợi ý: draw.io, Lucidchart, Miro, Visio, Whimsical, hoặc nhờ AI sinh sơ đồ (ví dụ bằng Mermaid) rồi chỉnh lại. Sơ đồ phải khớp với quy trình TO-BE ở Bước 1.

Bước 4 – Yêu cầu & user story. Ví dụ: "Là [vai trò], tôi muốn [chức năng] để [giá trị]." Tiêu chí chấp nhận: "Given [bối cảnh], When [hành động], Then [kết quả đo được]."

Bước 5 – Checkpoint 2 (8 phút + 3 phút góp ý). Trình bày 3 insight mạnh nhất (có số tiền), demo nhanh dashboard v1, luồng xử lý giải pháp và thiết kế agent. Giảng viên chốt phạm vi agent để vừa sức.

4. Đầu ra

| Đầu ra | Hình thức | Người chủ trì | Hạn nộp |
| SP4 + SP5 v1 | Đã nộp trước buổi | Data, BI | Trước buổi 7 |
| TO-BE + so sánh AS-IS/TO-BE | Mẫu buổi 7 – phần A | BA | Cuối buổi 7 |
| Yêu cầu & user story | Mẫu buổi 7 – phần B | BA | Cuối buổi 7 |
| Agent Design Canvas + sơ đồ luồng | Mẫu buổi 7 – phần C, D | AI Agent | Cuối buổi 7 |
| SP6 bản nháp – luồng xử lý giải pháp | Mẫu buổi 7 – phần F + file sơ đồ | AI Agent + BI | Cuối buổi 7 |
| Góp ý Checkpoint 2 | Mẫu buổi 7 – phần E | Trưởng nhóm | Cuối buổi 7 |

Tự kiểm tra trước khi nộp:

☐  Use case agent gắn với 1 pain point có số liệu ở SP4

☐  TO-BE thể hiện rõ vị trí của agent và dashboard

☐  Có guardrails cho tình huống ngoài phạm vi và dữ liệu cá nhân

☐  4 sơ đồ luồng có đủ nhánh ngoại lệ và khớp với TO-BE

☐  Phạm vi agent đã được giảng viên chốt
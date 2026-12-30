# Bài tập về nhà: Nhận diện rủi ro và sáng tạo cơ chế kiểm soát nhân sự làm việc từ xa Base.vn

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S10_L02_BTVN_ST_BT3

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 10 - Kiểm soát và xử lý vấn đề trong quản trị

- **Lesson:** Lesson 2: Quy trình và các loại hình kiểm soát

- **Mức độ:** Mức 4: Sáng tạo (ST) - GOOD

- **Thời gian làm bài dự kiến:** 55 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Công ty Cổ phần Base Enterprise (Base.vn) - nền tảng công nghệ quản trị doanh nghiệp hàng đầu Việt Nam - đang áp dụng chính sách làm việc linh hoạt kết hợp (Hybrid Work): Khối Lập trình Phần mềm và Phát triển Sản phẩm (R&amp;D) gồm 150 kỹ sư công nghệ cao được phép làm việc từ xa (Remote Work) 3 ngày mỗi tuần để tăng tính sáng tạo và cân bằng cuộc sống.

Tuy nhiên, sau một thời gian áp dụng, một số vấn đề quản trị phát sinh: Tiến độ bàn giao các tính năng phần mềm mới bị trễ hạn từ 2 đến 3 tuần so với lộ trình; một số kỹ sư phản hồi tin nhắn công việc rất chậm trễ (mất 2 - 3 tiếng mới trả lời trên Slack); và có hiện tượng nghi ngờ một vài nhân sự bị "chiếm đoạt thời gian" (nhận thêm việc ngoài của công ty khác trong giờ làm việc). Ban Lãnh đạo nhận được đề xuất từ một nhà quản lý: Hãy cài đặt phần mềm gián điệp theo dõi màn hình, tự động chụp ảnh màn hình 10 phút một lần và theo dõi vị trí GPS của nhân viên từ xa.

## 3. Tình huống

Sinh viên trong vai trò Giám đốc Nhân sự &amp; Vận hành Tổ chức (Head of People &amp; Operations) của Base.vn, kiên quyết phản bác đề xuất cài phần mềm theo dõi xâm phạm quyền riêng tư và nhận trách nhiệm xây dựng một Cơ chế Kiểm soát Làm việc từ xa Thông minh, Dựa trên Kết quả (Outcome-based Remote Control System).

Thách thức quản trị là phải giải quyết bài toán: Làm thế nào để kiểm soát chặt chẽ tiến độ, hiệu suất và kỷ luật làm việc của đội ngũ nhân sự từ xa mà không cần dùng đến các biện pháp giám sát vi mô độc hại, duy trì văn hóa tin cậy và tôn trọng lẫn nhau.

## 4. Dữ liệu / Thông tin đầu vào

Bảng đối chiếu hai phương thức kiểm soát làm việc từ xa:

| Khía cạnh quản trị kiểm soát | Phương thức Giám sát Vi mô (Cài phần mềm theo dõi) | Phương thức Kiểm soát Dựa trên Kết quả (Outcome-based) |
| --- | --- | --- |
| **Công cụ đo lường chính** | Tự động chụp màn hình, đếm số lần gõ phím, theo dõi webcam | Khối lượng công việc bàn giao trên Jira/Base Wework, tiến độ Sprint |
| **Tâm lý của kỹ sư phần mềm** | Cảm thấy bị sỉ nhục, tìm cách cài phần mềm giả lập cử động chuột | Cảm thấy được tôn trọng, tự giác chịu trách nhiệm về sản phẩm |
| **Tính xác thực của hiệu suất** | Đo lường thời gian có mặt ảo, không phản ánh chất lượng code | Đo lường sản phẩm bàn giao thực tế chạy được và không có bug |
| **Rủi ro pháp lý &amp; Nhân sự** | Vi phạm bảo mật thông tin cá nhân, nhân sự giỏi lập tức bỏ việc | Không có rủi ro pháp lý, tăng khả năng thu hút nhân tài toàn cầu |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên môn sau:

### Nhiệm vụ 1: Nhận diện hiện trạng và phân tích rủi ro của phương thức giám sát vi mô

Chỉ ra 3 tác hại quản trị nghiêm trọng nếu Base.vn áp dụng phần mềm chụp màn hình và theo dõi máy tính từ xa (phá hủy văn hóa tin cậy, kích hoạt hành vi đối phó giả tạo thời gian, và làn sóng nghỉ việc của các kỹ sư công nghệ hàng đầu).

### Nhiệm vụ 2: Sáng tạo cơ chế kiểm soát làm việc từ xa dựa trên mô hình Agile/Scrum

Thiết kế hệ thống kiểm soát tiến độ làm việc từ xa dựa trên khung quản trị dự án Agile:

- Cơ chế họp Daily Stand-up 15 phút mỗi sáng trực tuyến: Báo cáo 3 câu hỏi (Hôm qua làm gì? Hôm nay làm gì? Đang gặp khó khăn gì?).

- Cơ chế kiểm soát theo chu kỳ Sprint 2 tuần trên phần mềm quản trị dự án: Đánh giá dựa trên tổng điểm Story Points bàn giao thực tế.

- Quy tắc Cam kết Phản hồi (Communication SLA): Quy định khung giờ vàng bắt buộc có mặt trực tuyến (Core hours từ 9h30 - 11h30 và 14h00 - 16h00) và cam kết phản hồi tin nhắn trong vòng tối đa 30 phút.

### Nhiệm vụ 3: Đánh giá đánh đổi chiến lược giữa kiểm soát thời gian và kiểm soát giá trị đầu ra

Phân tích sự đánh đổi chiến lược: Kiểm soát thời gian (Input control) tạo ra ảo giác yên tâm cho nhà quản lý nhưng không tạo ra giá trị kinh tế; ngược lại, Kiểm soát kết quả đầu ra (Output control) đòi hỏi năng lực định nghĩa mục tiêu rõ ràng nhưng mang lại hiệu suất làm việc thực chất.

### Nhiệm vụ 4: Thiết lập chính sách khen thưởng và chế tài xử lý vi phạm tiến độ

Xây dựng quy chế khen thưởng và chế tài minh bạch: Thưởng năng suất theo Sprint cho các đội nhóm hoàn thành vượt mức cam kết; và cơ chế cảnh báo 2 lần nếu trễ hạn giao nộp tính năng, trường hợp vi phạm lần 3 sẽ bị thu hồi quyền làm việc từ xa và buộc phải quay lại làm việc trực tiếp tại văn phòng 100% thời gian.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản quy chế quản trị và kiểm soát nhân sự làm việc từ xa (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Báo cáo phân tích rủi ro của phương thức giám sát phần mềm vi mô.

- Bản thiết kế cơ chế kiểm soát làm việc từ xa theo mô hình Agile/Scrum.

- Phân tích đánh đổi giữa kiểm soát đầu vào thời gian và kiểm soát đầu ra giá trị.

- Quy chế khen thưởng và chế tài xử lý vi phạm cam kết tiến độ.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Nhận diện chính xác tác hại của giám sát vi mô (2.5 điểm)**

Phân tích sắc sảo 3 hệ lụy: Tê liệt văn hóa tin cậy, xuất hiện các thủ thuật đối phó máy móc (mouse jiggler), và làn sóng chảy máu chất xám kỹ sư giỏi (1.5 điểm).

- Vạch rõ sự xâm phạm quyền riêng tư của người lao động (1.0 điểm).

- **Tiêu chí 2: Tính sáng tạo của hệ thống kiểm soát Agile/Scrum (3.0 điểm)**

Thiết kế đầy đủ 3 thành phần kiểm soát khoa học: Họp Daily Stand-up 15 phút (1.0 điểm), Kiểm soát theo Story Points của chu kỳ Sprint (1.0 điểm), và Khung giờ vàng Core-hours kèm SLA phản hồi 30 phút (1.0 điểm).

- **Tiêu chí 3: Phân tích sâu sắc bài toán đánh đổi quản trị (2.5 điểm)**

Lập luận sắc bén: Công ty công nghệ trả lương cho các dòng code chất lượng và tính năng giải quyết vấn đề của khách hàng chứ không trả tiền cho thời gian di chuột trên màn hình (1.5 điểm).

- Khẳng định Output Control là chuẩn mực tất yếu của tương lai làm việc số (1.0 điểm).

- **Tiêu chí 4: Tính hoàn thiện của quy chế khen thưởng và chế tài (2.0 điểm)**

Xây dựng được chế tài rõ ràng: Thưởng vượt tiến độ và thu hồi quyền làm việc từ xa nếu vi phạm cam kết tiến độ 3 lần (1.25 điểm).

- Không sử dụng từ cấm, định dạng chuẩn Markdown (0.75 điểm).
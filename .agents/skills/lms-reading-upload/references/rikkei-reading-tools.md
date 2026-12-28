# Rikkei MCP: đăng bài đọc

Nguồn: kết quả `initialize` và `tools/list` trực tiếp từ MCP `rikkei`, kiểm tra ngày 08/12/2026. Kiểm tra kết nối không gọi `tools/call` và không ghi học liệu. Thông tin dưới đây là schema/mô tả công cụ tại thời điểm kiểm tra; đối chiếu lại khi sử dụng.

## Đọc và chọn đích

- `lms_find_courses({search})`: tìm theo tên/mã, trả tối đa 20 môn, có `id`, `name`, `courseCode`, `totalSessions`, `total`; có cả môn ẩn. Tìm cụ thể và kiểm tra `total` để tránh bỏ qua kết quả phù hợp ngoài giới hạn.
- `lms_get_course_outline({courseId})`: lấy buổi và bài với ID, vị trí, `approvalStatus`, `hasReading`. Dùng trước khi tạo hoặc cập nhật. ID khóa học/buổi/bài có dạng 24 ký tự hex; luôn lấy từ kết quả thật.
- `lms_get_lesson_content({lessonId,maxChars?})`: chỉ trả nội dung dạng text, không trả đầy đủ HTML hoặc câu hỏi/đáp án. `maxChars` từ 1.000 đến 100.000, mặc định 20.000; kiểm tra `truncated`. Kết quả này hỗ trợ đối chiếu nội dung, không phải bản sao lưu nguyên trạng hoặc bằng chứng giao diện/tương tác hoạt động.
- `lms_whoami({})`: kiểm tra quyền và phạm vi khi cần giải thích việc truy cập bị từ chối. Không in thông tin cá nhân không cần thiết.

## Tạo bài và ghi nội dung

- `lms_create_lesson({sessionId,name,description?})` tạo một bài mới; description tối đa 2.000 ký tự. Chỉ dùng khi yêu cầu thực sự cần tạo mới và đã kiểm tra trùng. Theo mô tả công cụ: bài mới ở trạng thái `PENDING` để ADMIN/MANAGER duyệt, nhưng môn mở có thể tự duyệt ngay. Không coi `PENDING` là cơ chế nháp áp dụng cho mọi môn; xác định tác động hiển thị trước khi tạo.
- `lms_set_lesson_reading({lessonId,content,format?,pdfUrl?,questions?})` **ghi đè** bài đọc. `content` bắt buộc, dài 1–1.000.000 ký tự. `format` mặc định `markdown`; với HTML phải truyền `format: "html"` rõ ràng.
- HTML được lọc theo allowlist. Danh sách allowlist và khả năng chạy script/CSS không được công cụ này mô tả đầy đủ; không suy diễn rằng giao diện HTML tương tác đã thiết kế sẽ được giữ nguyên.
- Ảnh phải dùng URL công khai. Danh sách công cụ đã kiểm tra không chứng minh có khả năng tải thư mục/tài nguyên HTML; không đưa đường dẫn cục bộ vào content và không tự công khai tài nguyên ở dịch vụ khác.
- Bài đọc dạng **folder HTML không sửa được** qua `lms_set_lesson_reading`. Nếu mục tiêu là giữ nguyên bộ HTML/CSS/JavaScript, kiểm tra khả năng MCP khác được cung cấp thực tế; nếu chưa có, báo thiếu khả năng và xin lựa chọn thay vì âm thầm chuyển thành bài tĩnh.
- Bỏ qua `pdfUrl` thì giữ PDF cũ; URL được truyền phải dùng http/https. Bỏ qua `questions` thì giữ câu hỏi cũ. Không truyền chuỗi rỗng hoặc mảng rỗng để biểu diễn "giữ nguyên". Chỉ gửi các trường này khi người dùng yêu cầu thay đổi.
- Câu hỏi hỗ trợ `SINGLE_CHOICE`, `MULTIPLE_CHOICE`, `TEXT`. Trắc nghiệm cần ít nhất hai lựa chọn và ít nhất một `isCorrect: true`; không tự thêm câu hỏi khi chỉ được yêu cầu đăng phần đọc.
- Schema ghi đã kiểm tra không có version/ETag/idempotency key hoặc tham số nháp/công khai. Không bịa các trường đó. Khi phản hồi ghi không rõ, đọc lại trước khi quyết định thử lại; không thể dùng text bị cắt để kết luận toàn bộ nội dung đã khớp.

## Phạm vi xác minh

Sau khi đăng được yêu cầu: đọc lại outline và nội dung bài để xác nhận vị trí, trạng thái và text. Nếu không có công cụ trả đầy đủ HTML hay preview, báo rõ chưa xác minh giao diện học viên và chưa có bản sao lưu HTML nguyên trạng của nội dung cũ. Không dựng link LMS từ endpoint API hoặc ID; chỉ trả link được kết nối cung cấp hoặc đã xác minh.

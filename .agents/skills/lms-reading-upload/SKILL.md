---
name: lms-reading-upload
description: Upload or update course readings on an LMS through a connected MCP when the user explicitly requests an LMS upload. Use for Vietnamese requests such as "up bài đọc lên LMS" or "đăng bài đọc vào khóa học". Designing, revising, exporting, or packaging readings alone does not authorize an upload.
---

# Đăng bài đọc lên LMS qua MCP

## Kết nối Rikkei đã được người dùng chỉ định

- MCP mặc định: `rikkei`; endpoint: `https://lmsapi.rikkeiedu.com/v1/mcp/hub`.
- Thông tin xác thực được quản lý riêng trong cấu hình MCP của công cụ đang chạy, hoặc biến môi trường `LMS_TOKEN` khi dùng script. Token cũ đã hết hạn hoặc chưa có thì hỏi người phụ trách. Không sao chép header Authorization hoặc token vào skill, tài liệu, nội dung LMS hay log.
- Ưu tiên công cụ do MCP `rikkei` cung cấp; chỉ chuyển LMS khi người dùng yêu cầu. Không cần hỏi lại tên/URL MCP này. Mã khóa học và vị trí đăng phải được xác định cho từng yêu cầu.
- Nếu đã có cấu hình nhưng phiên chưa có công cụ `rikkei`, yêu cầu tải lại kết nối MCP hoặc khởi động lại ứng dụng để nạp cấu hình; phân biệt đã cấu hình với đã kết nối thành công. Không tự đoán tên công cụ từ tên server.
- Trước khi đăng qua Rikkei, đọc [công cụ bài đọc và giới hạn đã xác minh](references/rikkei-reading-tools.md), rồi đối chiếu schema hiện tại. Công cụ ghi HTML đã lọc không đồng nghĩa hỗ trợ nguyên gói HTML tương tác.

- Môn đã phát hành cho lớp: nội dung gắn qua MCP có thể không tới sinh viên; phải soạn khối nội dung và phát hành lại trên giao diện web của LMS. Kiểm tra trạng thái môn trước và báo người phụ trách bước cần làm trên web.
- LMS giới hạn tốc độ gọi (lỗi 429); giãn khoảng một giây giữa các lần gọi.
- Bản HTML tương tác đưa lên LMS dưới dạng thư mục HTML. Không thay nó bằng `lms_set_lesson_reading`, vì lệnh này ghi đè bằng nội dung đã lọc.

## Phạm vi và điều kiện đăng

- Đây là bước riêng với việc thiết kế bài đọc. Chỉ gọi công cụ ghi lên LMS khi người dùng yêu cầu rõ ràng đăng, up, tải lên hoặc cập nhật bài đọc trên LMS trong phạm vi công việc hiện tại.
- Yêu cầu tạo skill, cấu hình MCP, thiết kế/sửa giao diện, xuất HTML/ZIP, kiểm tra kết nối hoặc chuẩn bị để đăng không phải yêu cầu đăng bài. Không tự đăng sau khi hoàn tất thiết kế; không tạo lịch, đồng bộ nền hay theo dõi thư mục.
- Người dùng có thể yêu cầu bằng ngôn ngữ tự nhiên; không bắt buộc gõ tên skill. Khi nội dung, đích đến và thao tác đã rõ trong cuộc trao đổi, thực hiện trong phạm vi đó, không hỏi xác nhận lại theo thói quen.
- Chỉ thao tác các bài được yêu cầu. Đăng toàn khóa chỉ khi người dùng yêu cầu toàn khóa; cập nhật bài có sẵn chỉ khi người dùng yêu cầu cập nhật/thay thế bài đó. Không tự xóa, đổi quyền, đổi điểm số, gửi thông báo hay sửa cấu hình khóa học.

## Xác định kết nối và đích đến

1. Khám phá công cụ MCP thực sự có trong phiên và đọc schema/mô tả trước khi gọi. Tên công cụ, endpoint, ID và cấu trúc payload phải lấy từ kết nối thật; không đoán theo một nhà cung cấp LMS cụ thể.
2. Dùng thao tác chỉ đọc để kiểm tra tài khoản, LMS, khóa học, chương/buổi và bài đích. Đối chiếu mã khóa học, tên và ID do LMS trả về; không lấy kết quả tìm kiếm đầu tiên khi có nhiều đích phù hợp.
3. Đọc lại ngữ cảnh, file và kết nối sẵn có trước khi hỏi. Nếu thiếu dữ liệu quyết định, hỏi gộp tên/URL LMS hoặc MCP, khóa học/chương/bài đích và file nguồn cần đăng. Không hỏi người dùng gửi mật khẩu hoặc token vào chat hay lưu chúng trong skill, HTML hoặc log.
4. Nếu không có MCP phù hợp, báo rõ phần kết nối còn thiếu và tiếp tục chuẩn bị nội dung có thể làm độc lập. Không tuyên bố đã kết nối hay đã đăng. Không thay MCP bằng thao tác trình duyệt hoặc API trực tiếp trừ khi người dùng cho phép cách thay thế đó.

## Chuẩn bị bài đọc phù hợp LMS

- Đọc đúng phiên bản nguồn người dùng chỉ định. Với một bộ bài, lập ánh xạ file nguồn → tiêu đề → khóa học/chương/bài đích; kiểm tra số lượng và thứ tự. Không mặc định lấy tất cả HTML trong workspace hoặc chọn bản mới nhất chỉ theo thời gian sửa.
- Kiểm tra khả năng thực tế của LMS/MCP: bài nội dung HTML, tệp đính kèm, gói HTML, iframe hoặc SCORM là các hình thức khác nhau. Dùng loại mà LMS hỗ trợ và phù hợp yêu cầu; không gọi ZIP HTML là SCORM và không xem việc đính kèm HTML là đã tích hợp bài đọc tương tác.
- Giữ tiêu đề, thứ tự, nội dung tiếng Việt, bảng, hình, CSS và tương tác của bản được duyệt. Kiểm tra đường dẫn ảnh/font/script trong môi trường LMS; tải các tài nguyên phụ thuộc qua khả năng upload được hỗ trợ và dùng URL/ID thực do LMS trả về. Đường dẫn ổ đĩa cục bộ không phải URL cho học viên.
- Đọc giới hạn bộ lọc HTML, JavaScript, iframe, CSP, dung lượng và loại tệp từ công cụ hoặc tài liệu đi kèm kết nối. Không tự vô hiệu hóa bảo vệ LMS. Nếu LMS không giữ được tương tác thiết yếu, chuẩn bị phương án khả thi rồi hỏi người dùng chọn trước khi đăng phiên bản bị giảm chức năng.
- Với bài mới, dùng nháp/ẩn nếu LMS hỗ trợ và người dùng chưa yêu cầu công khai cho học viên. Nếu công cụ chỉ tạo bài hiển thị ngay, nói rõ tác động đó và hỏi trước khi ghi, trừ khi yêu cầu đã cho phép hiển thị/công khai. Với cập nhật, giữ trạng thái hiển thị hiện tại trừ khi có yêu cầu đổi.

## Ghi, tránh trùng và xử lý kết quả không chắc chắn

1. Trước khi tạo, đọc danh sách bài trong đúng vị trí và kiểm tra ID, tiêu đề hoặc mã nguồn đã biết để phát hiện bài có sẵn. Trùng tên không tự động cho phép ghi đè: khi yêu cầu chưa xác định tạo thêm hay cập nhật, làm rõ trước thao tác ghi.
2. Khi cập nhật, đọc phiên bản hiện tại, lưu nội dung/trạng thái cần khôi phục nếu công cụ cho phép và chỉ gửi trường cần sửa. Dùng version/ETag nếu được hỗ trợ; không ghi đè thay đổi đồng thời chưa được xem xét.
3. Gọi MCP bằng ID thật và payload đã kiểm tra. Giữ operation ID, resource ID, upload ID hoặc idempotency key do API hỗ trợ; một lần gọi được chấp nhận chưa chứng minh bài đã tạo xong.
4. Nếu timeout, mất phản hồi hoặc trạng thái không chắc chắn, kiểm tra operation/resource trước khi gửi lại. Không lặp mù thao tác tạo bài hay upload tài nguyên. Chỉ thử lại khi xác định lần trước chưa ghi, hoặc API bảo đảm idempotency với cùng khóa. Nếu vẫn không xác định được, dừng phần bị ảnh hưởng và báo cần kiểm tra; không tự xóa để làm lại.
5. Với nhiều bài, giữ kết quả từng bài. Khi một bài lỗi hoặc chưa rõ trạng thái, dừng các thao tác ghi còn lại, báo bài đã xong/chưa xong và tiếp tục từ phần thiếu sau khi xử lý nguyên nhân; không đăng lại cả lô.

## Xác minh và bàn giao

- Đọc lại bài từ LMS qua MCP: kiểm tra ID, đúng khóa học/chương, tiêu đề, nội dung, tài nguyên và trạng thái nháp/công khai. Nếu MCP hỗ trợ preview/render, kiểm tra hiển thị và tương tác quan trọng tại đó. Nếu chỉ xác minh được dữ liệu, nêu rõ chưa kiểm tra giao diện học viên.
- Báo ngắn gọn từng bài đã xác minh với liên kết thật, vị trí và trạng thái; tách rõ kết quả chưa xác minh hoặc thất bại. Không dựng URL từ ID nếu kết nối không cung cấp hoặc tài liệu không xác nhận cấu trúc URL.
- Nếu chỉ chuẩn bị, kết luận là "Đã chuẩn bị, chưa đăng lên LMS". Nếu chỉ upload tài nguyên mà chưa tạo bài, báo đúng trạng thái đó. Không coi kiểm tra cú pháp, tạo file cục bộ hoặc HTTP thành công đơn lẻ là hoàn thành đăng bài.

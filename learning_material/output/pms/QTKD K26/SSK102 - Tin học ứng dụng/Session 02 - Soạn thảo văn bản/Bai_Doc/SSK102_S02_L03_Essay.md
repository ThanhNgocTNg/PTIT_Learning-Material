# SSK102 - Session 02 - Lesson 03: Soạn thảo văn bản trực tuyến (Lark Doc)

## Câu 1: Ghi nhớ kiến trúc khối và lệnh kích hoạt trong Lark Docs (Bloom Level 1 - Nhớ)
- **Mục tiêu:** Kiểm tra khả năng nhớ đặc trưng cấu trúc khối (Block-based) và lệnh thao tác nhanh trên Lark Docs.
- **Đề bài:** Trình bày khái niệm "Khối" (Block) trong Lark Docs và nêu ký tự phím tắt để mở menu chèn nhanh các định dạng, bảng biểu và công cụ tương tác trên một dòng trống.
- **Đáp án mẫu:**
    - Khái niệm Khối (Block): Trong Lark Docs, mỗi đoạn văn, tiêu đề, hình ảnh, bảng biểu hay danh sách công việc đều là một "Khối" độc lập. Người dùng có thể dễ dàng kéo thả biểu tượng `::` (sáu dấu chấm) ở đầu khối để hoán đổi vị trí các phần nội dung một cách linh hoạt.
    - Ký tự phím tắt mở menu chèn nhanh: Gõ ký tự gạch chéo **`/`** (Slash command) tại đầu dòng trống để kích hoạt menu chèn nhanh Heading, Checklist, Bảng, Callout box, Tệp đính kèm hoặc Mindnote.
- **Thang điểm (10 điểm):**
    - Giải thích đúng bản chất kiến trúc khối (Block-based): 6 điểm.
    - Nêu đúng ký tự phím tắt gạch chéo `/`: 4 điểm.

## Câu 2: Phân biệt các vai trò trong Ma trận phân quyền Lark Docs (Bloom Level 2 - Hiểu)
- **Mục tiêu:** Hiểu rõ các cấp độ quyền truy cập và áp dụng nguyên tắc đặc quyền tối thiểu (Least Privilege).
- **Đề bài:** Nêu và phân biệt quyền hạn giữa 3 vai trò: Can Edit (Chỉnh sửa), Can Comment (Nhận xét) và Can View (Chỉ xem) khi chia sẻ tài liệu Lark Docs. Khi nào nên cấp quyền Can Comment thay vì Can Edit?
- **Đáp án mẫu:**
    - 1. **Can Edit (Có thể chỉnh sửa):** Toàn quyền thêm bớt nội dung, tạo khối mới, chỉnh sửa định dạng và giải quyết bình luận trong tài liệu.
    - 2. **Can Comment (Có thể nhận xét):** Được đọc nội dung bài viết, tạo các bình luận nhận xét bên lề và đề xuất sửa đổi; **không** được phép xóa hoặc gõ đè trực tiếp lên câu chữ gốc của tài liệu.
    - 3. **Can View (Chỉ xem):** Chỉ được đọc nội dung trên màn hình, không thể bình luận và không thể chỉnh sửa.
    - Tình huống cấp quyền Can Comment: Áp dụng khi gửi tài liệu cho giảng viên hướng dẫn, người phản biện hoặc bạn bè đọc soát lỗi chính tả để bảo vệ tính toàn vẹn của văn bản gốc, tránh việc người xem vô ý gõ đè hoặc xóa mất nội dung.
- **Thang điểm (10 điểm):**
    - Nêu đúng và phân biệt rõ 3 cấp độ quyền: 6 điểm.
    - Giải thích thuyết phục tình huống nên dùng Can Comment theo nguyên tắc bảo vệ văn bản: 4 điểm.

## Câu 3: Kỹ thuật giao việc trực tiếp bằng cú pháp @mention trên Lark Docs (Bloom Level 1 - Nhớ)
- **Mục tiêu:** Ghi nhớ thao tác gắn thẻ thành viên và cơ chế tự động hóa giao việc từ tài liệu sang Lark Tasks.
- **Đề bài:** Nêu các bước để giao một đầu việc cụ thể cho một thành viên trong nhóm kèm theo thời hạn hoàn thành ngay bên trong tài liệu Lark Docs.
- **Đáp án mẫu:**
    - Bước 1: Tạo một khối danh sách công việc (Checklist) bằng cách gõ `/` rồi chọn Checklist (hoặc nhấn `[]`).
    - Bước 2: Nhập nội dung công việc cần thực hiện.
    - Bước 3: Gõ cú pháp **`@`** kèm tên của thành viên trong tổ chức (ví dụ: `@Nguyễn Văn An`).
    - Bước 4: Gõ tiếp cú pháp **`@`** kèm mốc thời hạn hoàn thành (ví dụ: `@Tomorrow` hoặc `@2026-09-25`).
    - Cơ chế đồng bộ: Hệ thống Lark sẽ tự động trích xuất đầu việc này thành một nhiệm vụ trong ứng dụng **Lark Tasks** của thành viên đó và gửi thông báo nhắc lịch định kỳ qua Lark Chat.
- **Thang điểm (10 điểm):**
    - Nêu đúng thao tác tạo checklist và cú pháp `@tên`: 4 điểm.
    - Nêu đúng cú pháp `@ngày hạn`: 3 điểm.
    - Nêu được cơ chế tự động đồng bộ sang Lark Tasks/Lark Chat: 3 điểm.

## Câu 4: Khôi phục dữ liệu bằng Lịch sử phiên bản (Bloom Level 2 - Hiểu)
- **Mục tiêu:** Hiểu cách thức hoạt động của Version History trên Lark Docs và cách ứng phó khi tài liệu bị sửa sai.
- **Đề bài:** Khi một thành viên trong nhóm chỉnh sửa làm sai lệch cấu trúc tài liệu dự án trên Lark Docs, bạn sẽ sử dụng tính năng Lịch sử phiên bản (Version History) như thế nào để đối soát và khôi phục lại trạng thái ban đầu?
- **Đáp án mẫu:**
    - Bước 1: Nhấp vào biểu tượng menu `...` (Thêm) ở góc trên bên phải màn hình tài liệu Lark Docs ➔ Chọn **Lịch sử phiên bản (Version History)**.
    - Bước 2: Ở bảng điều khiển danh sách các mốc thời gian, nhấp chọn các mốc thời gian trước thời điểm xảy ra sai sót để quan sát bản xem trước.
    - Bước 3: Nhận diện nội dung thay đổi qua màu sắc đại diện của từng thành viên.
    - Bước 4: Nhấp vào nút **Khôi phục (Restore)** để đưa toàn bộ tài liệu quay về nguyên trạng tại mốc thời gian đó; hoặc bôi đen sao chép riêng đoạn văn bản cần thiết dán trở lại bản hiện hành.
- **Thang điểm (10 điểm):**
    - Nêu đúng vị trí mở Version History: 3 điểm.
    - Giải thích được cơ chế đối chiếu mốc thời gian và màu sắc thành viên: 3 điểm.
    - Nêu đúng thao tác bấm Khôi phục (Restore) hoặc sao chép đoạn: 4 điểm.

## Câu 5: Bản chất của các thiết lập hạn chế tải xuống và in ấn (Bloom Level 2 - Hiểu)
- **Mục tiêu:** Hiểu đúng phạm vi và giới hạn của các biện pháp bảo mật kiểm soát hành vi người dùng trong nền tảng đám mây.
- **Đề bài:** Khi người quản trị bật tùy chọn "Chặn tải xuống, in ấn và sao chép" (Disable download, print, and copy) trên Lark Docs, tính năng này có thể ngăn chặn hoàn toàn việc rò rỉ dữ liệu ra bên ngoài không? Tại sao?
- **Đáp án mẫu:**
    - Câu trả lời: **Không thể ngăn chặn hoàn toàn 100% việc rò rỉ dữ liệu**.
    - Giải thích bản chất:
        - Tính năng này chỉ là một **biện pháp hỗ trợ kiểm soát hành vi người dùng trong phạm vi nền tảng**, giúp ngăn chặn việc các thành viên vô ý tải bản sao về máy hoặc bôi đen copy chữ.
        - Tuy nhiên, tính năng này **không thể ngăn chặn** các hành vi phát tán thông tin ngoài tầm kiểm soát của phần mềm, ví dụ như: Người xem có thể dùng điện thoại di động chụp ảnh lại màn hình máy tính, sử dụng phần mềm quay màn hình từ bên ngoài, hoặc ghi chép lại nội dung ra giấy.
        - Kết luận quản trị: Do đó, ngoài thiết lập kỹ thuật, tổ chức cần kết hợp với quy chế bảo mật thông tin nội bộ và chỉ chia sẻ tài nguyên cho những nhân sự thực sự đáng tin cậy.
- **Thang điểm (10 điểm):**
    - Trả lời đúng không thể ngăn chặn hoàn toàn: 3 điểm.
    - Phân tích đúng phạm vi hỗ trợ trong nền tảng vs các hành vi ngoài nền tảng (chụp ảnh màn hình, quay video): 5 điểm.
    - Đưa ra nhận thức quản trị đúng đắn: 2 điểm.

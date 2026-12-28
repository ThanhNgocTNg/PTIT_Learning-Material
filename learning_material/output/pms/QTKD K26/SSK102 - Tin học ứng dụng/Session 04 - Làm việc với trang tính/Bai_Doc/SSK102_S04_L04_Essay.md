# SSK102 - Session 04 - Lesson 04: Các nền tảng làm việc trực tuyến (Lark Sheet)

## Câu 1: Ghi nhớ mục đích của tính năng bảo vệ dải ô (Bloom Level 1 - Nhớ)
- **Mục tiêu:** Kiểm tra khả năng ghi nhớ mục đích và phạm vi chức năng của tính năng bảo vệ dải ô trên bảng tính cộng tác đám mây (Lark Sheets / Google Sheets).
- **Đề bài:** Trình bày mục đích chính của tính năng "Bảo vệ dải ô" (Protected Ranges) và giải thích tại sao tính năng này không được coi là một biện pháp bảo mật dữ liệu tuyệt đối.
- **Đáp án mẫu:**
    - Mục đích chính: Dùng để hạn chế quyền chỉnh sửa, bảo vệ tính toàn vẹn của các ô chứa công thức tính toán và dữ liệu gốc quan trọng, chỉ cho phép những tài khoản được chỉ định (như Trưởng phòng, người lập bảng) chỉnh sửa; ngăn chặn các thành viên khác vô ý gõ đè số thô hoặc xóa mất hàm tính toán.
    - Giới hạn bảo mật: Tính năng này chỉ kiểm soát quyền nhập liệu trong nền tảng; người dùng có quyền Xem (Viewer) vẫn có thể đọc được dữ liệu số liệu bên trong ô và vẫn có thể sao chép hoặc xuất dữ liệu nếu không bị khóa quyền tải. Do đó đây là công cụ bảo vệ tính toàn vẹn công thức, không phải cơ chế bảo mật chống lộ thông tin tuyệt đối.
- **Thang điểm (10 điểm):**
    - Trình bày đúng mục đích bảo vệ tính toàn vẹn công thức/dữ liệu: 6 điểm.
    - Giải thích rõ bản chất kiểm soát chỉnh sửa vs bảo mật chống lộ thông tin: 4 điểm.

## Câu 2: Phân biệt Bộ lọc thông thường và Chế độ xem bộ lọc cá nhân (Bloom Level 2 - Hiểu)
- **Mục tiêu:** Hiểu rõ bản chất và sự khác biệt giữa hai cơ chế lọc dữ liệu khi nhiều người cùng làm việc trên bảng tính trực tuyến.
- **Đề bài:** Giải thích sự khác nhau giữa việc sử dụng Bộ lọc thông thường (Regular Filter) và Chế độ xem bộ lọc cá nhân (Filter Views) khi nhiều thành viên cùng mở một tệp bảng tính trong thời gian thực.
- **Đáp án mẫu:**
    - Bộ lọc thông thường (Regular Filter): Khi một người áp dụng bộ lọc hoặc sắp xếp, thay đổi hiển thị này sẽ áp dụng ngay lập tức lên màn hình của **tất cả mọi người** đang cùng mở tệp. Điều này làm ẩn đi các hàng dữ liệu mà đồng nghiệp đang quan sát hoặc nhập liệu, gây gián đoạn công việc của cả nhóm.
    - Chế độ xem bộ lọc cá nhân (Filter Views): Khởi tạo một "lớp hiển thị độc lập". Mọi thao tác lọc hoặc sắp xếp dữ liệu chỉ hiển thị duy nhất trên màn hình của người tạo ra bộ lọc đó. Màn hình của các thành viên khác vẫn giữ nguyên trạng thái đầy đủ ban đầu, giúp mọi người cùng phân tích dữ liệu theo góc nhìn riêng mà không ảnh hưởng lẫn nhau.
- **Thang điểm (10 điểm):**
    - Giải thích rõ nhược điểm gây gián đoạn của bộ lọc thông thường khi làm việc nhóm: 5 điểm.
    - Giải thích rõ cơ chế hiển thị độc lập của Filter Views: 5 điểm.

## Câu 3: Kỹ thuật kiểm tra lịch sử chỉnh sửa cấp ô (Bloom Level 1 - Nhớ)
- **Mục tiêu:** Ghi nhớ thao tác truy vết lịch sử thay đổi giá trị của một ô tính cụ thể trên bảng tính trực tuyến.
- **Đề bài:** Khi phát hiện một con số trong bảng tính bị thay đổi bất thường mà không rõ nguyên nhân, người dùng cần thực hiện thao tác gì để truy vết ai đã sửa ô đó và sửa vào thời điểm nào?
- **Đáp án mẫu:**
    - Thao tác thực hiện: Nhấp chuột phải vào đúng ô tính cần kiểm tra ➔ Chọn dòng **Hiển thị lịch sử chỉnh sửa (Show edit history)** trong menu ngữ cảnh.
    - Thông tin nhận được: Bảng thông báo sẽ hiển thị chi tiết tên/tài khoản người đã thực hiện sửa đổi, mốc thời gian chính xác, giá trị cũ trước khi sửa và giá trị mới sau khi sửa.
- **Thang điểm (10 điểm):**
    - Nêu đúng thao tác nhấp chuột phải chọn Show edit history: 5 điểm.
    - Nêu đúng các thông tin nhận được (người sửa, thời gian, giá trị cũ và mới): 5 điểm.

## Câu 4: Kỹ thuật thảo luận và giao việc trên ô tính bằng cú pháp @mention (Bloom Level 1 - Nhớ)
- **Mục tiêu:** Ghi nhớ thao tác chèn bình luận và giao việc đối soát số liệu trực tiếp tại ô tính trong môi trường làm việc số.
- **Đề bài:** Trình bày các bước để chèn bình luận và nhắc tên (`@mention`) đồng nghiệp để giao việc đối soát số liệu trực tiếp tại một ô tính trên Lark Sheets / Google Sheets.
- **Đáp án mẫu:**
    - Bước 1: Chọn ô tính có số liệu cần thảo luận.
    - Bước 2: Nhấn tổ hợp phím tắt `Ctrl + Alt + M` (hoặc nhấp chuột phải chọn Thêm bình luận/Comment).
    - Bước 3: Gõ cú pháp **`@`** kèm tên hoặc email của thành viên phụ trách (ví dụ: `@Nguyễn Văn An Kiểm tra lại đơn giá ô này nhé`).
    - Bước 4: Tích chọn ô Giao việc (nếu có) và nhấn nút Gửi bình luận. Hệ thống sẽ tự động gửi thông báo trực tiếp đến ứng dụng của người được nhắc tên.
- **Thang điểm (10 điểm):**
    - Nêu đúng thao tác mở bình luận (phím tắt `Ctrl + Alt + M` hoặc chuột phải): 4 điểm.
    - Nêu đúng cú pháp `@tên`/email và cơ chế gửi thông báo trực tiếp: 6 điểm.

## Câu 5: Hiểu nguyên tắc bảo toàn dữ liệu trước khi chia sẻ bảng tính (Bloom Level 2 - Hiểu)
- **Mục tiêu:** Hiểu rõ tầm quan trọng của việc chuẩn bị và bảo vệ bảng tính trước khi chuyển giao cho nhiều người cùng nhập liệu.
- **Đề bài:** Tại sao người quản trị bảng tính cần chủ động thiết lập Data Validation (Dropdown) và khóa Protected Ranges trước khi chia sẻ bảng tính cho nhiều người cùng làm việc?
- **Đáp án mẫu:**
    - 1. Ngăn chặn sai lệch chuẩn hóa dữ liệu: Data Validation bắt buộc người nhập chỉ được chọn các mã danh mục chuẩn hóa (như mã phòng ban, mã sản phẩm), loại bỏ triệt để các lỗi gõ sai chính tả hoặc định dạng tự do làm hỏng hàm tra cứu VLOOKUP.
    - 2. Bảo vệ các công thức tính toán tự động: Khóa Protected Ranges cho các cột công thức (tiền thưởng, thuế, tổng doanh thu) ngăn ngừa việc người nhập liệu vô tình gõ đè số thô hoặc bấm phím xóa làm mất hàm tính, bảo đảm toàn bộ báo cáo tổng hợp cuối kỳ luôn chính xác.
    - 3. Tiết kiệm thời gian và chi phí rà soát lỗi: Giúp quy trình vận hành dữ liệu diễn ra trơn tru, người quản lý không phải mất nhiều giờ ngồi dò tìm từng ô bị lỗi do thao tác bất cẩn của người dùng khác.
- **Thang điểm (10 điểm):**
    - Phân tích vai trò của Data Validation trong chuẩn hóa dữ liệu: 4 điểm.
    - Phân tích vai trò của Protected Ranges trong bảo vệ công thức: 4 điểm.
    - Nêu được lợi ích quản trị và tiết kiệm thời gian vận hành: 2 điểm.

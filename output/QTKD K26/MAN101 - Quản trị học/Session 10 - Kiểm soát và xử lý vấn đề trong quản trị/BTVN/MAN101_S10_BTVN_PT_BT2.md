# Bài tập về nhà: Phân tích lỗ hổng thiếu kiểm soát đồng thời gây sụp đổ Ngân hàng Barings

## 1. Thông tin bài tập

- **Mã bài tập:** MAN101_S10_L02_BTVN_VDNC_BT2

- **Học phần:** MAN101 - Quản trị học

- **Session:** Session 10 - Kiểm soát và xử lý vấn đề trong quản trị

- **Lesson:** Lesson 2: Quy trình và các loại hình kiểm soát

- **Mức độ:** Mức 3: Vận dụng nâng cao (VDNC) - FAIR

- **Thời gian làm bài dự kiến:** 55 phút

- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh

Ngân hàng Barings (Barings Bank) từng là ngân hàng thương mại lâu đời và danh giá nhất nước Anh với hơn 233 năm lịch sử, từng tài trợ cho cuộc chiến chống Napoleon và là ngân hàng phục vụ Hoàng gia Anh. Thế nhưng, vào ngày 26 tháng 2 năm 1995, toàn bộ đế chế tài chính này đã sụp đổ hoàn toàn và bị thâu tóm với mức giá tượng trưng đúng 1 Bảng Anh bởi Tập đoàn ING Hà Lan.

Nguyên nhân trực tiếp xuất phát từ các giao dịch chứng khoán phái sinh trái phép đầy mạo hiểm của một nhà giao dịch duy nhất mới 28 tuổi tên là Nick Leeson - Tổng Giám đốc chi nhánh Barings Futures Singapore (BFS). Tổng số lỗ lũy kế mà Nick Leeson gây ra lên tới 827 triệu Bảng Anh (tương đương 1.4 tỷ USD thời điểm đó), vượt quá toàn bộ vốn điều lệ và quỹ dự trữ của cả ngân hàng Barings.

## 3. Tình huống

Sinh viên trong vai trò Trưởng Ban Kiểm toán và Tuân thủ Hoạt động Ngân hàng Quốc tế, thực hiện giải phẫu bài học kinh điển này dưới lăng kính của Lý thuyết Kiểm soát nội bộ trong Quản trị học.

Lỗ hổng cốt tử nằm ở chỗ: Ban Lãnh đạo cấp cao tại London đã vi phạm nguyên tắc kiểm soát căn bản nhất trong quản trị tài chính - Nguyên tắc Phân tách Trách nhiệm (Segregation of Duties). Nick Leeson được bổ nhiệm đồng thời vừa làm Trưởng Bộ phận Giao dịch tự doanh (Front Office - người trực tiếp thực hiện các lệnh mua bán tạo ra lợi nhuận), vừa kiêm nhiệm luôn chức vụ Trưởng Bộ phận Thanh toán bù trừ và Lưu ký (Back Office - người kiểm soát, ghi nhận kế toán và đối chiếu các khoản lỗ lãi thực tế).

## 4. Dữ liệu / Thông tin đầu vào

Bảng phân tích cơ chế kiểm soát bị tê liệt và diễn biến các khoản lỗ tại Barings Singapore:

| Hạng mục kiểm soát nội bộ | Thực tế diễn ra tại Barings Singapore | Chuẩn mực quản trị kiểm soát bắt buộc |
| --- | --- | --- |
| **Phân tách trách nhiệm (Segregation of Duties)** | Nick Leeson nắm toàn quyền cả thực hiện giao dịch và xác nhận kế toán | Bộ phận Giao dịch và Bộ phận Kế toán kiểm soát phải độc lập hoàn toàn |
| **Tài khoản ghi nhận sai sót (Error Account 88888)** | Leeson dùng tài khoản bí mật 88888 để giấu toàn bộ các khoản giao dịch lỗ | Các giao dịch phát sinh lỗ vượt hạn mức phải báo cáo tức thời về trụ sở chính |
| **Kiểm soát đồng thời (Concurrent Control)** | Ban lãnh đạo London chỉ nhìn vào báo cáo lợi nhuận ảo cuối tháng | Giám sát vị thế rủi ro thời gian thực (Real-time risk monitoring) |
| **Thái độ của Hội đồng Quản trị** | Khen thưởng và chi trả tiền thưởng khổng lồ vì thấy Leeson "làm ra nhiều tiền" | Đặt nghi vấn và tiến hành thanh tra khi lợi nhuận cao bất thường |

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành

Sinh viên hoàn thành 4 nhiệm vụ chuyên môn sau:

### Nhiệm vụ 1: Nhận diện hiện trạng và phân tích nguyên tắc Phân tách nhiệm vụ

Định nghĩa khoa học về Nguyên tắc Phân tách Trách nhiệm (Segregation of Duties) trong hệ thống kiểm soát nội bộ. Phân tích việc kiêm nhiệm cả chức năng giao dịch (Front Office) và chức năng thanh toán kế toán (Back Office) của Nick Leeson đã tạo ra lỗ hổng kiểm soát sai sót cốt tử như thế nào.

### Nhiệm vụ 2: Mổ xẻ chuỗi nhân quả và sự tê liệt của Kiểm soát đồng thời

Phân tích tại sao hệ thống kiểm soát của Barings hoàn toàn bất lực trong việc phát hiện tài khoản bí mật 88888? Giải thích sự khác biệt giữa việc chỉ kiểm soát phản hồi thụ động qua báo cáo tài chính cuối kỳ (Feedback Control) và sự thiếu vắng hoàn toàn cơ chế kiểm soát đồng thời thời gian thực (Concurrent Control).

### Nhiệm vụ 3: Đánh giá đánh đổi chiến lược giữa lòng tham lợi nhuận và kỷ luật rủi ro

Phân tích tâm lý quản trị của Hội đồng Quản trị Barings: Khi một cá nhân mang lại lợi nhuận cao bất thường, ban lãnh đạo thường có xu hướng nhắm mắt làm ngơ trước các cảnh báo vi phạm quy trình kiểm soát. Phân tích sự đánh đổi giữa việc theo đuổi lợi nhuận đột biến ngắn hạn và sự an toàn trường tồn của tổ chức.

### Nhiệm vụ 4: Thiết lập mô hình 3 tuyến phòng thủ (Three Lines of Defense)

Thiết kế mô hình "3 Tuyến Phòng thủ Kiểm soát Rủi ro" chuẩn mực cho một tổ chức tài chính hoặc tập đoàn kinh tế hiện đại nhằm ngăn chặn tuyệt đối sự cố nghiêm trọng tương tự Barings:

- Tuyến 1: Kiểm soát tại chỗ của các đơn vị tác nghiệp kinh doanh.

- Tuyến 2: Khối Quản trị Rủi ro và Tuân thủ độc lập.

- Tuyến 3: Khối Kiểm toán Nội bộ độc lập báo cáo trực tiếp lên Ủy ban Kiểm toán.

## 6. Yêu cầu sản phẩm đầu ra

- **Hình thức nộp:** 01 Bản báo cáo phân tích sự cố quản trị rủi ro kiểm soát nội bộ (văn bản Markdown).

- **Cấu trúc sản phẩm:**

Luận giải nguyên tắc Phân tách Trách nhiệm và sai lầm sai sót cốt tử của Barings.

- Phân tích sự thiếu vắng của cơ chế Kiểm soát đồng thời thời gian thực.

- Phân tích đánh đổi giữa lợi nhuận đột biến và kỷ luật tuân thủ an toàn.

- Bản thiết kế Mô hình 3 Tuyến phòng thủ kiểm soát hiện đại.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)

Toàn bộ kết quả bài làm được chấm theo thang điểm 10.0 với danh sách tiêu chí phân cấp như sau:

- **Tiêu chí 1: Năng lực nhận diện nguyên tắc Segregation of Duties (3.0 điểm)**

Định nghĩa chính xác nguyên tắc phân tách trách nhiệm trong quản trị kiểm soát nội bộ (1.5 điểm).

- Phân tích sâu sắc cơ chế "vừa đá bóng vừa thổi còi": Trao cho Leeson quyền tự nhập lệnh và tự phê duyệt đối chiếu sổ sách cho phép Leeson giấu các khoản lỗ khổng lồ vào tài khoản 88888 mà không ai hay biết (1.5 điểm).

- **Tiêu chí 2: Độ sâu phân tích sự tê liệt của Kiểm soát đồng thời (2.5 điểm)**

Chỉ ra sự khác biệt bản chất: Kiểm soát phản hồi quá muộn màng khi tiền đã mất trắng; thiếu công cụ kiểm soát đồng thời giám sát hạn mức ký quỹ (Margin limit) từng phút (1.5 điểm).

- Vạch rõ sự lơ là tắc trách của cấp quản lý London (1.0 điểm).

- **Tiêu chí 3: Phân tích tâm lý học quản trị và đánh đổi chiến lược (2.5 điểm)**

Phân tích sắc sảo cái bẫy "lợi nhuận làm mờ mắt kiểm soát": Ban lãnh đạo phớt lờ cảnh báo kiểm toán nội bộ vì sợ làm gián đoạn dòng tiền thưởng của Leeson (1.5 điểm).

- Rút ra bài học: Lợi nhuận bất thường luôn đi kèm rủi ro bất thường (1.0 điểm).

- **Tiêu chí 4: Thiết kế hoàn chỉnh Mô hình 3 Tuyến phòng thủ (2.0 điểm)**

Trình bày rõ ràng cấu trúc và chức năng độc lập của Tuyến 1 (Tác nghiệp), Tuyến 2 (Quản trị rủi ro &amp; Tuân thủ), và Tuyến 3 (Kiểm toán nội bộ) (1.25 điểm).

- Không sử dụng từ cấm, định dạng chuẩn Markdown (0.75 điểm).
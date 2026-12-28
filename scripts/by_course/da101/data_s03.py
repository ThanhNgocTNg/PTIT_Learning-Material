# -*- coding: utf-8 -*-
"""
Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản
- DA101_S03_Exit_Quiz.xlsx (45 câu: 18x10, 15x11, 12x6)
"""

from quiz_engine import build_exit_quiz

S03_DIR = r"Session 03 - Thực hành thu thập và làm sạch dữ liệu cơ bản\Quiz"

S03_EXIT = [
    # ================= 18 CÂU VẬN DỤNG (difficulty = 10) =================
    (
        10,
        "Khi tải tệp `coolmate_multichannel_orders_dirty.csv` lên Google Sheets bằng `File -> Import`, toàn bộ 10 cột bị dồn chung vào duy nhất cột A ngăn cách bởi dấu chấm phẩy `;`. Bạn cần chỉnh tùy chọn nào trong hộp thoại Import?",
        [
            "Đổi mục Separator type từ Detect automatically sang Custom và nhập dấu `;`",
            "Đổi mục Import location từ Replace current sheet sang Append to current sheet",
            "Tích bật Convert text to numbers để hệ thống tự chia bảng thành 10 cột riêng",
            "Đổi tên tệp CSV sang đuôi `.docx` rồi tải lại vào cùng trang tính đó",
        ],
        [
            "Đúng. Vì tệp CSV xuất từ hệ thống châu Âu/Windows Việt Nam hay dùng dấu `;`, chỉ định Custom `;` sẽ tách chuẩn đủ 10 cột.",
            "Sai. Vì Import location chỉ quyết định vị trí dán bảng vào sheet mới hay sheet hiện tại, không tách dấu phân cách cột.",
            "Sai. Vì Convert text to numbers chỉ ép kiểu dữ liệu từng ô sau khi đã tách cột, không xử lý ký tự phân tách cột.",
            "Sai. Vì Google Sheets không nhập bảng dữ liệu chuẩn bằng cách đổi thủ công phần mở rộng tệp sang `.docx`.",
        ],
    ),
    (
        10,
        "Trong bài thực hành làm sạch đơn hàng đa kênh, bạn phát hiện 25 dòng có trạng thái thanh toán là `N/A` hoặc `-` thay vì để trống. Để lọc nhanh đồng thời cả ô rỗng, `N/A` và `-` bằng Filter trên cột này, thao tác chuẩn là gì?",
        [
            "Mở phễu Filter -> bấm Clear -> chỉ tích chọn lại `(Blanks)`, `N/A` và `-` rồi nhấn OK",
            "Bấm Sort A->Z trên cột Trạng thái rồi tự cuộn chuột tìm từng ô một trong 2.000 dòng",
            "Bật Conditional Formatting tô đỏ chữ `N/A` là bảng tính tự động ẩn các dòng còn lại",
            "Dùng phím Ctrl+F gõ `N/A` rồi nhấn Delete để xóa luôn cả dòng dữ liệu đơn hàng đó",
        ],
        [
            "Đúng. Vì nhấn Clear rồi chọn đúng 3 giá trị khuyết (`(Blanks)`, `N/A`, `-`) giúp cô lập lập tức toàn bộ các dòng lỗi thiếu trạng thái.",
            "Sai. Vì Sort A->Z đưa ký tự `-`, chữ `N/A` và ô trống về ba vị trí tách rời nhau trong bảng, rất bất tiện kiểm tra.",
            "Sai. Vì Conditional Formatting chỉ đổi màu ô, không tự ẩn dòng trừ khi kết hợp thêm lệnh Filter by color.",
            "Sai. Vì Ctrl+F chỉ tìm từng ô đơn lẻ và không đồng thời xử lý cả ô rỗng lẫn dấu `-`.",
        ],
    ),
    (
        10,
        "Trong phiên thực hành, bạn cần kiểm tra xem cột `Kenh_Ban` (đáng lẽ chỉ có 4 kênh chuẩn) đang chứa bao nhiêu biến thể chính tả sai. Thao tác nhanh nhất trên giao diện Google Sheets không cần viết hàm là gì?",
        [
            "Bật Filter và bấm biểu tượng phễu cột `Kenh_Ban` để xem danh sách giá trị duy nhất",
            "Bôi đen cả cột `Kenh_Ban` rồi bấm nút Bold để các từ viết sai tự nổi bật lên",
            "Chạy Remove duplicates trực tiếp trên cột `Kenh_Ban` rồi đếm số dòng còn lại",
            "Bấm View -> Gridlines để hiện đường kẻ lưới giúp phân biệt các chữ viết sai",
        ],
        [
            "Đúng. Vì hộp thoại danh sách của Filter tự động gom và liệt kê toàn bộ các giá trị duy nhất theo thứ tự A–Z để kiểm kê lỗi chính tả trong vài giây.",
            "Sai. Vì in đậm chữ hoàn toàn không phân nhóm hay chỉ ra các biến thể chính tả sai trong cột.",
            "Sai. Vì chạy Remove duplicates chỉ trên cột `Kenh_Ban` sẽ xóa mất gần toàn bộ đơn hàng của bảng thực hành.",
            "Sai. Vì đường kẻ lưới chỉ phục vụ hiển thị ô tính, không thống kê danh sách giá trị trong cột.",
        ],
    ),
    (
        10,
        "Thực hành làm sạch cột `So_Dien_Thoai` có các bản ghi chứa khoảng trắng xen giữa như `'0912 345 678'` cần đồng nhất về chuỗi liền `'0912345678'` bằng công cụ cơ bản. Thao tác Find & Replace chuẩn là gì?",
        [
            "Chọn cột So_Dien_Thoai -> Ctrl+H -> Find nhập 1 dấu cách, Replace để trống -> Replace all",
            "Chọn toàn tệp -> Ctrl+H -> Find nhập 1 dấu cách, Replace nhập số 0 -> Replace all",
            "Chọn cột So_Dien_Thoai -> Ctrl+H -> tích Match entire cell contents -> Replace all",
            "Chọn cột So_Dien_Thoai -> Format -> Number -> chọn kiểu Currency để ghép số liền",
        ],
        [
            "Đúng. Vì giới hạn vùng đúng cột số điện thoại và thay dấu cách bằng rỗng sẽ nối liền 10 chữ số mà vẫn giữ định dạng chuỗi nếu cột là Plain text.",
            "Sai. Vì chạy trên toàn tệp sẽ phá hỏng dấu cách của tên khách hàng và thay bằng số 0 sẽ làm sai hoàn toàn số điện thoại.",
            "Sai. Vì tích Match entire cell contents sẽ không tìm thấy dấu cách nằm xen giữa dãy chữ số.",
            "Sai. Vì định dạng Currency làm mất chữ số 0 đầu tiên và thêm ký hiệu tiền tệ sai bản chất số điện thoại.",
        ],
    ),
    (
        10,
        "Trong phòng thực hành, bạn vừa dùng Filter lọc ra 18 dòng đơn hàng rác (`Test Order`) để xóa bỏ trên tab `02_Clean_Data`. Thao tác xóa đúng trên Google Sheets để không xóa nhầm các dòng hợp lệ bị ẩn xen giữa là gì?",
        [
            "Chọn đúng các số thứ tự dòng đang hiển thị (màu xanh) -> chuột phải -> Delete selected rows",
            "Bôi đen từ ô đầu đến ô cuối vùng lọc rồi nhấn phím Backspace trên bàn phím",
            "Tắt bộ lọc Filter trước rồi nhấn Ctrl+A và chọn Delete rows trên toàn bộ trang tính",
            "Kéo thả chuột chọn cả cột A rồi chọn Clear column để làm sạch mã đơn thử nghiệm",
        ],
        [
            "Đúng. Vì trong chế độ Filter của Google Sheets, thao tác Delete selected rows trên các chỉ số hàng đang lọc chỉ xóa đúng những hàng hiển thị.",
            "Sai. Vì nhấn Backspace chỉ xóa rỗng nội dung các ô chứ không xóa dòng, để lại 18 dòng trống cắt ngang bảng dữ liệu.",
            "Sai. Vì tắt Filter rồi Ctrl+A xóa dòng sẽ xóa sạch toàn bộ bảng dữ liệu hợp lệ.",
            "Sai. Vì xóa cột A làm mất toàn bộ mã đơn hàng của cả những đơn hàng thật không phải Test Order.",
        ],
    ),
    (
        10,
        "Bạn đang thực hành dọn bảng `02_Clean_Data` có 1.000 dòng và muốn tô màu cam tự động cho toàn bộ ô trong cột `Chiet_Khau` (`G2:G1000`) nếu mức chiết khấu vượt quá 50% (`0.5`). Quy tắc Conditional Formatting chuẩn là gì?",
        [
            "Apply to range `G2:G1000`, chọn quy tắc 'Greater than' và nhập giá trị `0.5`",
            "Apply to range `G2:G1000`, chọn quy tắc 'Less than' và nhập giá trị `0.5`",
            "Apply to range `G1:G1000`, chọn quy tắc 'Is equal to' và nhập chữ `50%`",
            "Apply to range `A2:G1000`, chọn quy tắc 'Is not empty' và chọn màu nền cam",
        ],
        [
            "Đúng. Vì trong bảng tính phần trăm lưu dưới dạng thập phân (`50% = 0.5`), quy tắc Greater than `0.5` trên `G2:G1000` bắt đúng các đơn chiết khấu bất thường.",
            "Sai. Vì Less than `0.5` sẽ tô màu toàn bộ các mức chiết khấu hợp lệ nhỏ hơn 50%.",
            "Sai. Vì Is equal to chỉ bắt đúng mức bằng 50% mà bỏ sót các mức lỗi nghiêm trọng hơn như 60% hay 85%.",
            "Sai. Vì Is not empty trên `A2:G1000` sẽ tô cam cả bảng dữ liệu hợp lệ.",
        ],
    ),
    (
        10,
        "Khi thực hành thu thập dữ liệu khảo sát bằng Google Forms liên kết tự động sang Google Sheets, tab `Form Responses 1` liên tục nhận câu trả lời mới. Cách làm sạch an toàn nhất là gì?",
        [
            "Giữ nguyên `Form Responses 1` làm Raw và tạo tab mới lấy bản sao để làm sạch",
            "Xóa trực tiếp các cột câu hỏi và sửa tiêu đề ngay trên tab `Form Responses 1`",
            "Gộp ô và chèn dòng tổng cộng ngay giữa các dòng phản hồi trên `Form Responses 1`",
            "Chạy Remove duplicates trực tiếp ngay trên tab `Form Responses 1` mỗi 5 phút",
        ],
        [
            "Đúng. Vì `Form Responses 1` là vùng đổ dữ liệu tự động từ Google Forms; tách riêng bản sao giúp bảo toàn dữ liệu gốc và không làm vỡ liên kết biểu mẫu.",
            "Sai. Vì sửa hoặc xóa cột trực tiếp trên tab liên kết biểu mẫu dễ gây lệch trường khi có phản hồi mới gửi vào.",
            "Sai. Vì chèn dòng tổng cộng hoặc gộp ô vào tab nhận dữ liệu Forms sẽ phá vỡ cấu trúc bảng phản hồi tự động.",
            "Sai. Vì xóa trực tiếp trên tab gốc làm mất khả năng đối chiếu lịch sử nộp bài thực tế của người tham gia khảo sát.",
        ],
    ),
    (
        10,
        "Trong bài thực hành, cột `Thanh_Pho` của Coolmate có 3 cách viết sai: `'TP HCM'`, `'Tp.HCM'`, `'Hồ Chí Minh'` cần chuẩn hóa toàn bộ về `'TP.HCM'`. Để tránh đổi nhầm chữ `'Hồ Chí Minh'` thành `'TP.TP.HCM'`, lưu ý quan trọng khi chạy Find & Replace là gì?",
        [
            "Tích chọn 'Match entire cell contents' và kiểm tra lại danh sách Filter sau mỗi lượt",
            "Bỏ tích 'Match entire cell contents' để công cụ tự đoán phần chuỗi cần thay thế",
            "Thay thế đồng thời cả 3 chuỗi trong cùng một ô Find bằng cách ngăn cách dấu cách",
            "Tắt bộ lọc trên cột khác rồi chạy Replace all trên toàn bộ tệp bảng tính (All sheets)",
        ],
        [
            "Đúng. Vì bật Match entire cell contents đảm bảo chỉ thay thế các ô khớp trọn vẹn từng biến thể, không thay lồng vào giá trị đã chuẩn hóa.",
            "Sai. Vì không khớp toàn ô có thể thay chuỗi con `'HCM'` bên trong `'TP.HCM'` thành `'TP.TP.HCM'`.",
            "Sai. Vì ô Find thông thường hiểu chuỗi nhập vào là một cụm nguyên văn chứ không tự tách thành 3 cụm tìm kiếm riêng.",
            "Sai. Vì chạy All sheets sẽ ghi đè luôn cả tab `01_Raw_Data` gốc cần được bảo toàn.",
        ],
    ),
    (
        10,
        "Bạn cần kiểm chứng nhanh xem bảng `02_Clean_Data` sau khi làm sạch còn ô trống nào ở cột bắt buộc `Order_ID` (`A2:A1500`) hay không bằng một hàm đếm cơ bản. Cặp công thức nào đối chiếu trực tiếp được điều này?",
        [
            "Dùng `=COUNTBLANK(A2:A1500)` để đếm trực tiếp số ô rỗng trong cột mã đơn",
            "Dùng `=SUM(A2:A1500)` vì nếu có ô trống thì hàm SUM sẽ tự báo lỗi #VALUE!",
            "Dùng `=AVERAGE(A2:A1500)` để xem trung bình số ký tự của mã đơn hàng",
            "Dùng `=MAX(A2:A1500)` để tìm mã đơn hàng bị bỏ trống ở dòng cuối cùng",
        ],
        [
            "Đúng. Vì `COUNTBLANK` đếm chính xác số ô trống trong phạm vi; kết quả bằng `0` xác nhận cột `Order_ID` đã đầy đủ 100%.",
            "Sai. Vì `Order_ID` là chuỗi văn bản nên `SUM` luôn trả về `0` bất kể có ô trống hay không.",
            "Sai. Vì `AVERAGE` không tính trung bình độ dài chuỗi và báo lỗi `#DIV/0!` trên cột toàn văn bản.",
            "Sai. Vì `MAX` tìm giá trị số lớn nhất và bỏ qua các ô văn bản cũng như ô trống.",
        ],
    ),
    (
        10,
        "Trong bài thực hành làm sạch cơ bản, bạn thấy bảng có 12 cột nhưng 2 cột cuối là `Ghi_Chu_Tam` hoàn toàn trống rỗng từ dòng 2 đến dòng cuối. Cách kiểm tra chắc chắn trước khi ẩn hoặc loại bỏ cột thừa là gì?",
        [
            "Dùng `=COUNTA(K2:K2000)` hoặc mở phễu Filter kiểm tra xác nhận 100% là `(Blanks)`",
            "Nhìn lướt nhanh 20 dòng đầu tiên trên màn hình thấy trống thì xóa ngay lập tức",
            "Bôi đen dòng 1 và bấm Delete để xem Google Sheets có hiện cảnh báo dữ liệu không",
            "Sắp xếp riêng cột K theo thứ tự Z->A để đẩy các giá trị không rỗng sang cột khác",
        ],
        [
            "Đúng. Vì `COUNTA = 0` hoặc danh sách Filter chỉ có duy nhất `(Blanks)` xác nhận tuyệt đối không có dữ liệu ẩn ở dòng sâu bên dưới.",
            "Sai. Vì dữ liệu quan trọng hoàn toàn có thể xuất hiện từ dòng 500 trở đi; nhìn lướt 20 dòng đầu dễ xóa nhầm dữ liệu thật.",
            "Sai. Vì xóa tên tiêu đề dòng 1 không đưa ra cảnh báo về dữ liệu nằm ở các hàng bên dưới.",
            "Sai. Vì sắp xếp chỉ đảo vị trí trong cùng cột chứ không đẩy giá trị sang cột khác, và sort riêng 1 cột còn gây lệch bảng.",
        ],
    ),
    (
        10,
        "Khi thực hành chuẩn hóa cột `Email_Khach_Hang`, bạn muốn kiểm tra nhanh các ô nhập sai cấu trúc email (thiếu ký tự `@`) bằng tính năng tô màu tự động mà không cần cài tiện ích mở rộng. Quy tắc Conditional Formatting nào đáp ứng được?",
        [
            "Chọn cột Email -> Format cells if: 'Text does not contain' -> nhập ký tự `@`",
            "Chọn cột Email -> Format cells if: 'Text contains' -> nhập ký tự `@`",
            "Chọn cột Email -> Format cells if: 'Greater than' -> nhập ký tự `@`",
            "Chọn cột Email -> Format cells if: 'Is valid date' -> chọn màu nền đỏ",
        ],
        [
            "Đúng. Vì mọi địa chỉ email hợp lệ đều bắt buộc chứa `@`, nên quy tắc 'Text does not contain `@`' khoanh vùng tức thì các email lỗi cú pháp.",
            "Sai. Vì 'Text contains `@`' sẽ tô màu toàn bộ các email đúng thay vì các email thiếu `@`.",
            "Sai. Vì 'Greater than' là phép so sánh số học, không dùng để kiểm tra sự tồn tại của ký tự `@` trong chuỗi.",
            "Sai. Vì 'Is valid date' kiểm tra định dạng ngày tháng chứ không kiểm tra định dạng địa chỉ email.",
        ],
    ),
    (
        10,
        "Bạn muốn cài Data Validation cho cột `Diem_Danh_Gia` trên bảng khảo sát sản phẩm sao cho chỉ cho phép nhập số nguyên từ `1` đến `5`. Thiết lập nào trong hộp thoại Data Validation là chính xác nhất?",
        [
            "Criteria chọn 'Is between', nhập `1` và `5`, kèm tùy chọn 'Reject the input'",
            "Criteria chọn 'Greater than', nhập `5`, kèm tùy chọn 'Show a warning'",
            "Criteria chọn 'Text is exactly', nhập `1-5`, kèm tùy chọn 'Reject the input'",
            "Criteria chọn 'Is valid email', nhập `1` đến `5`, kèm tùy chọn 'Show a warning'",
        ],
        [
            "Đúng. Vì điều kiện 'Is between 1 and 5' (hoặc Dropdown `1, 2, 3, 4, 5`) cùng chế độ Reject chặn đứng mọi điểm số ngoài thang 1–5 như `0` hay `9`.",
            "Sai. Vì 'Greater than 5' chặn hết các điểm hợp lệ 1–5 và lại cho phép nhập điểm vô lý như 10 hay 100.",
            "Sai. Vì 'Text is exactly 1-5' chỉ cho phép gõ đúng 3 ký tự chuỗi `'1-5'`, không cho nhập số điểm cụ thể.",
            "Sai. Vì 'Is valid email' chỉ kiểm tra cấu trúc email, hoàn toàn không liên quan đến thang điểm số.",
        ],
    ),
    (
        10,
        "Trong buổi thực hành, bạn cần đếm số bản ghi duy nhất theo `Order_ID` trong cột `A2:A800` trước và sau khi dùng `Remove duplicates` để đối chiếu vào phiếu báo cáo. Hàm Google Sheets nào trả về trực tiếp số lượng mã duy nhất?",
        [
            "Hàm `=COUNTUNIQUE(A2:A800)` đếm số giá trị khác nhau duy nhất trong vùng chọn",
            "Hàm `=SUM(A2:A800)` cộng toàn bộ các mã đơn hàng duy nhất ở cột A",
            "Hàm `=COUNT(A2:A800)` đếm tất cả các chuỗi mã đơn không bị trùng lặp",
            "Hàm `=AVERAGE(A2:A800)` tính số lượng trung bình của mỗi mã đơn hàng",
        ],
        [
            "Đúng. Vì `COUNTUNIQUE` là hàm chuyên dụng của Google Sheets đếm chính xác số giá trị không trùng lặp trong vùng dữ liệu cả số lẫn chữ.",
            "Sai. Vì `SUM` chỉ cộng giá trị số và trả về 0 với cột mã đơn dạng văn bản.",
            "Sai. Vì `COUNT` chỉ đếm ô chứa số (bỏ qua mã dạng chữ như `CM001`) và cũng không loại bỏ giá trị trùng lặp.",
            "Sai. Vì `AVERAGE` tính trung bình cộng số học, không đếm số mã định danh duy nhất.",
        ],
    ),
    (
        10,
        "Khi mở bảng dữ liệu thực hành 900 dòng, bạn phát hiện cột `Gia_Tri_Don` đang hiển thị dạng `2.5E+06` do độ rộng cột quá hẹp hoặc định dạng khoa học. Để hiển thị rõ ràng con số đầy đủ dạng `2,500,000` mà vẫn giữ kiểu số tính toán được, thao tác chuẩn là gì?",
        [
            "Chọn cột -> Format -> Number -> Custom number format `#,##0` và kéo rộng cột",
            "Chọn cột -> Format -> Number -> Plain text để tắt chế độ ký hiệu khoa học",
            "Dùng Find & Replace thay chữ `E+06` thành 6 chữ số `0` trên toàn bộ cột số",
            "Gõ tay lại toàn bộ 900 ô giá trị kèm dấu phẩy vào một trang tính trống mới",
        ],
        [
            "Đúng. Vì định dạng số `#,##0` kết hợp nới rộng cột hiển thị đủ chữ số phân cách nghìn rõ ràng mà vẫn bảo toàn bản chất kiểu Number.",
            "Sai. Vì chuyển sang Plain text biến dữ liệu số thành văn bản, làm hỏng khả năng tính toán SUM/AVERAGE sau đó.",
            "Sai. Vì giá trị thực bên trong ô là số `2500000` chứ không lưu chuỗi `E+06`, nên Find & Replace không xử lý đúng bản chất định dạng.",
            "Sai. Vì gõ tay lại 900 ô vừa tốn thời gian cực lớn vừa tạo nguy cơ sai số nhập liệu cao.",
        ],
    ),
    (
        10,
        "Bạn muốn kiểm tra xem trong cột `Ngay_Giao_Hang` (cột D) có đơn hàng nào vô lý có ngày giao xảy ra TRƯỚC `Ngay_Dat_Hang` (cột C) hay không bằng Conditional Formatting trên vùng `D2:D500`. Công thức tùy chỉnh chuẩn là gì?",
        [
            "Chọn `D2:D500` -> Custom formula is `=D2<C2` để tô sáng mọi đơn giao trước ngày đặt",
            "Chọn `D2:D500` -> Custom formula is `=D2>C2` để tô sáng mọi đơn giao trước ngày đặt",
            "Chọn `D2:D500` -> Custom formula is `=SUM(D2:C2)<0` để tìm ngày giao bất hợp lệ",
            "Chọn `D2:D500` -> Custom formula is `=$D$2<$C$2` để kiểm tra riêng từng dòng",
        ],
        [
            "Đúng. Vì ngày trong bảng tính lưu theo số thứ tự tăng dần; công thức tương đối `=D2<C2` đối chiếu từng dòng để bắt đúng lỗi ngày giao sớm hơn ngày đặt.",
            "Sai. Vì `=D2>C2` là trạng thái hợp lệ (giao sau ngày đặt), sẽ tô nhầm toàn bộ đơn hàng đúng.",
            "Sai. Vì `SUM(D2:C2)` cộng hai số ngày dương lớn hơn 45.000 nên không bao giờ nhỏ hơn 0.",
            "Sai. Vì khóa cứng `$D$2<$C$2` khiến toàn bộ 499 dòng chỉ kiểm tra duy nhất điều kiện của dòng 2.",
        ],
    ),
    (
        10,
        "Trong bài thực hành làm sạch dữ liệu khách hàng, bạn thấy cột `Gioi_Tinh` chứa 5 giá trị: `'Nam'`, `'Nữ'`, `'nam'`, `'M'`, `'F'`. Nếu bảng có 2.000 dòng, cách làm nhanh và an toàn nhất để đưa về chuẩn `'Nam'` và `'Nữ'` là gì?",
        [
            "Khoanh vùng cột `Gioi_Tinh`, bật 'Match entire cell contents' rồi Replace `M`->`Nam`, `F`->`Nữ`, `nam`->`Nam`",
            "Bật Filter chọn tất cả các dòng có chữ `M` và `F` rồi bấm xóa vĩnh viễn các khách hàng đó",
            "Dùng Find & Replace toàn trang tính đổi tất cả chữ `M` thành `Nam` và chữ `F` thành `Nữ`",
            "Đổi tên cột `Gioi_Tinh` thành `Ghi_Chu` để không cần chuẩn hóa 5 giá trị khác nhau này nữa",
        ],
        [
            "Đúng. Vì khoanh đúng cột và tích Match entire cell contents ngăn thay nhầm chữ `M` trong `Nam` thành `NaNam`, chuẩn hóa trọn vẹn 2.000 dòng trong 1 phút.",
            "Sai. Vì khách hàng ghi `M`/`F` là dữ liệu hợp lệ chỉ khác quy ước ký hiệu; xóa đi làm mất dữ liệu khách hàng thật.",
            "Sai. Vì thay chữ `M` trên toàn trang tính không khớp toàn ô sẽ phá hỏng hàng loạt từ tiếng Việt và mã đơn có chữ M/F.",
            "Sai. Vì đổi tên cột chỉ né tránh lỗi mà không giải quyết được sự phân mảnh danh mục khi phân tích theo giới tính.",
        ],
    ),
    (
        10,
        "Khi thực hành thu thập dữ liệu giá sản phẩm đối thủ từ 3 website bán lẻ vào Google Sheets để so sánh, bạn cần bổ sung thêm 2 cột siêu dữ liệu (metadata) nào để bảng dữ liệu có giá trị kiểm chứng về sau?",
        [
            "Cột `Ngay_Thu_Thap` và cột `Nguon_URL` (hoặc tên sàn) để truy vết thời điểm và nguồn",
            "Cột `Mau_Sac_Logo` và cột `Ten_May_Tinh` của người trực tiếp mở trình duyệt web",
            "Cột `Tong_Cong_Tam` và cột `Ghi_Chu_Trang_Tri` để chèn hình ảnh minh họa vào bảng",
            "Cột `So_Thu_Tu_Ngau_Nhien` và cột `Mat_Khau_Dang_Nhap` tài khoản quản trị nội bộ",
        ],
        [
            "Đúng. Vì giá bán lẻ trực tuyến biến động theo ngày và theo sàn; lưu ngày thu thập cùng nguồn giúp tái kiểm chứng và so sánh theo thời gian.",
            "Sai. Vì màu logo hay tên máy tính cá nhân không mang giá trị xác thực dữ liệu thị trường.",
            "Sai. Vì không chèn cột tổng cộng hay trang trí vào bảng dữ liệu thu thập chuẩn phân tích.",
            "Sai. Vì không bao giờ lưu mật khẩu đăng nhập vào bảng tính dữ liệu phân tích vì vi phạm nghiêm trọng an toàn thông tin.",
        ],
    ),
    (
        10,
        "Trong lúc dọn bảng dữ liệu đa kênh, bạn phát hiện một số dòng ở cột `Gia_Ban` hiển thị chuỗi `'0'` màu xanh có dấu nháy đơn phía trước (`'0`) và một số ô khác bị gõ chữ `'O'` viết hoa. Làm thế nào để sửa triệt để cả hai dạng lỗi này?",
        [
            "Thay chữ `'O'` bằng số `0` trên cột Gia_Ban, rồi định dạng cột sang kiểu Number",
            "Bấm căn lề phải cho cả cột Gia_Ban để chữ `'O'` tự chuyển thành chữ số `0` chuẩn",
            "Chạy Remove duplicates trên cột Gia_Ban để tự động xóa hết các ô chứa chữ `'O'`",
            "Tăng cỡ chữ lên 14 để mắt thường dễ phân biệt chữ `'O'` với số `0` khi báo cáo",
        ],
        [
            "Đúng. Vì dùng Find & Replace trên cột Gia_Ban thay chữ cái `O` thành `0` và áp lại kiểu Number giúp toàn bộ cột đồng nhất về số học.",
            "Sai. Vì căn lề phải chỉ thay đổi vị trí chữ hiển thị, chữ cái `O` vẫn là ký tự văn bản và gây lỗi khi nhân tính doanh thu.",
            "Sai. Vì Remove duplicates không chuyển đổi ký tự sai mà còn xóa nhầm hàng trăm đơn hàng có cùng giá bán hợp lệ.",
            "Sai. Vì phóng to cỡ chữ không sửa được lỗi kiểu dữ liệu khiến công thức tính toán sai lệch.",
        ],
    ),
    # ================= 15 CÂU PHÂN TÍCH (difficulty = 11) =================
    (
        11,
        "Trong buổi thực hành, sinh viên A chạy `Remove duplicates` chọn toàn bộ 9 cột trên bảng 600 dòng và báo cáo 'Đã hết trùng lặp'. Tuy nhiên, khi dùng `=COUNTUNIQUE(A2:A580)` lại chỉ ra 565 mã `Order_ID` (lệch 14 dòng so với 579 dòng dữ liệu). Nguyên nhân hợp lý nhất là gì?",
        [
            "Có những dòng trùng `Order_ID` nhưng khác giá trị ở ít nhất 1 cột khác nên chưa bị xóa",
            "Hàm `COUNTUNIQUE` bị lỗi tự động bỏ qua 14 dòng cuối cùng của bảng dữ liệu thực hành",
            "Công cụ `Remove duplicates` trên Google Sheets chỉ xóa tối đa 20 dòng trong mỗi lần chạy",
            "Dòng tiêu đề ở hàng 1 đã bị hàm `COUNTUNIQUE` đếm lặp lại tới 14 lần liên tiếp",
        ],
        [
            "Đúng. Vì khi chọn tất cả 9 cột, chỉ dòng giống hệt cả 9 cột mới bị xóa; các bản ghi cùng `Order_ID` nhưng khác sản phẩm, trạng thái hoặc lỗi nhập lệch 1 ô vẫn còn lại.",
            "Sai. Vì `COUNTUNIQUE(A2:A580)` quét đủ 579 ô từ dòng 2 đến dòng 580 mà không tự bỏ sót dòng cuối.",
            "Sai. Vì Remove duplicates không giới hạn 20 dòng; nó xử lý toàn bộ vùng dữ liệu được chọn.",
            "Sai. Vì phạm vi `A2:A580` bắt đầu từ dòng 2 nên không hề bao gồm dòng tiêu đề ở hàng 1.",
        ],
    ),
    (
        11,
        "Sinh viên B lọc cột `Trang_Thai` để chỉ xem các đơn `'Hoàn thành'` (hiển thị 320 dòng trên tổng 400 dòng), sau đó viết công thức `=SUM(F2:F401)` ngay bên dưới để tính doanh thu đơn hoàn thành. Tại sao kết quả ra cao hơn thực tế?",
        [
            "Hàm `SUM` cộng cả các dòng đang bị Filter ẩn đi chứ không chỉ cộng 320 dòng hiện",
            "Bộ lọc Filter tự động nhân đôi giá trị tiền của các đơn hàng có trạng thái Hoàn thành",
            "Hàm `SUM` luôn tự cộng thêm giá trị số thứ tự dòng vào kết quả tổng doanh thu",
            "Cột F chứa dòng tiêu đề ở ô F1 nên hàm `SUM(F2:F401)` bị tính thừa dòng tiêu đề",
        ],
        [
            "Đúng. Vì `SUM` tính tổng toàn bộ vùng `F2:F401` bất kể dòng bị ẩn bởi Filter; muốn tính riêng vùng đang lọc phải dùng `SUBTOTAL(109, ...)` hoặc `SUMIF`.",
            "Sai. Vì Filter chỉ ẩn hiển thị các hàng không khớp điều kiện chứ không bao giờ nhân đôi giá trị ô.",
            "Sai. Vì `SUM` chỉ cộng giá trị số nằm trong các ô được chỉ định, không cộng số thứ tự dòng.",
            "Sai. Vì phạm vi `F2:F401` không chứa ô tiêu đề F1 và ngay cả khi chứa chữ thì `SUM` cũng bỏ qua chuỗi văn bản.",
        ],
    ),
    (
        11,
        "Sau khi nhập tệp `coolmate_multichannel_orders_dirty.csv` vào Google Sheets, sinh viên C thấy toàn bộ cột `Ten_Khach_Hang` bị lỗi phông tiếng Việt dạng `Nguyá»…n VÄƒn An`. Nguyên nhân kỹ thuật và cách xử lý dứt điểm là gì?",
        [
            "Tệp CSV lệch bảng mã UTF-8 (thường do mở lưu lại bằng Excel ANSI); cần mở lại đúng UTF-8",
            "Google Sheets không hỗ trợ lưu trữ ký tự tiếng Việt có dấu trong tệp CSV nhập vào",
            "Cột `Ten_Khach_Hang` đang để định dạng Number nên tự động mã hóa tên thành ký tự lạ",
            "Do quên bấm Freeze 1 row trước khi tải tệp CSV lên nên dòng chữ bên dưới bị lỗi phông",
        ],
        [
            "Đúng. Vì hiện tượng chữ `á»…`, `Äƒ` là lỗi giải mã UTF-8 sang Windows-1252/ANSI kinh điển; cần nhập trực tiếp tệp gốc chuẩn UTF-8 vào Google Sheets.",
            "Sai. Vì Google Sheets hỗ trợ mặc định hoàn hảo chuẩn mã hóa tiếng Việt UTF-8.",
            "Sai. Vì định dạng Number không biến chuỗi tên tiếng Việt thành ký tự mã hóa Mojibake như `Äƒ`.",
            "Sai. Vì Freeze 1 row chỉ cố định hàng hiển thị, hoàn toàn không ảnh hưởng tới bảng mã ký tự của tệp CSV.",
        ],
    ),
    (
        11,
        "Trong lúc dọn bảng dữ liệu, một sinh viên dùng `Find & Replace` thay dấu phẩy `,` thành rỗng trên cột `Dia_Chi` (vốn lưu `'12 Lê Lợi, Q1, TP.HCM'`) vì nhầm tưởng đó là cột `Doanh_Thu`. Nếu phát hiện ra sau 3 thao tác khác, cách khắc phục an toàn nhất là gì?",
        [
            "Nhấn `Ctrl + Z` hoàn tác các bước hoặc sao chép lại đúng cột `Dia_Chi` từ tab `01_Raw_Data`",
            "Dùng Find & Replace thay tất cả dấu cách trong cột `Dia_Chi` thành dấu phẩy `,` để bù lại",
            "Xóa hẳn cột `Dia_Chi` đi vì báo cáo doanh thu không cần giữ lại thông tin địa chỉ khách",
            "Đóng trình duyệt ngay lập tức mà không lưu để Google Sheets tự hủy tệp đang mở",
        ],
        [
            "Đúng. Vì tab `01_Raw_Data` được giữ nguyên vẹn chính là để đối chiếu và khôi phục an toàn từng cột khi thao tác nhầm (cùng với Version History / Undo).",
            "Sai. Vì thay mọi dấu cách thành dấu phẩy sẽ biến `'12 Lê Lợi'` thành `'12,Lê,Lợi'`, làm hỏng hoàn toàn dữ liệu địa chỉ.",
            "Sai. Vì xóa cột dữ liệu gốc có giá trị là cách né tránh sai lầm thay vì khôi phục dữ liệu đúng từ bản gốc.",
            "Sai. Vì Google Sheets tự động lưu liên tục lên đám mây theo từng giây, đóng trình duyệt không hoàn tác được thao tác đã lưu.",
        ],
    ),
    (
        11,
        "Khi áp dụng Conditional Formatting để tô đỏ ô trống (`Is empty`) cho vùng `A2:H500`, bạn nhận thấy toàn bộ các dòng từ 501 đến 1000 không tô, nhưng trong vùng `A2:H500` có 10 ô nhìn bằng mắt tưởng trống lại KHÔNG được tô đỏ. Nguyên nhân kỹ thuật là gì?",
        [
            "10 ô đó thực chất chứa ký tự khoảng trắng ẩn (`' '`) nên hệ thống hiểu là không rỗng",
            "Conditional Formatting trên Google Sheets chỉ tô màu tối đa 50 ô trong một bảng tính",
            "10 ô đó đang nằm ở chế độ căn lề phải nên quy tắc `Is empty` bỏ qua không kiểm tra",
            "Độ rộng cột của 10 ô đó quá nhỏ nên màu nền đỏ bị che khuất không nhìn thấy được",
        ],
        [
            "Đúng. Vì ô chứa 1 hay nhiều dấu cách (`' '`) có độ dài ký tự > 0 nên không thỏa điều kiện `Is empty`, dù mắt thường nhìn thấy trắng tinh.",
            "Sai. Vì Conditional Formatting hoạt động trên hàng chục nghìn ô mà không có giới hạn 50 ô.",
            "Sai. Vì căn lề ô hoàn toàn không ảnh hưởng đến việc kiểm tra ô có rỗng hay không.",
            "Sai. Vì màu nền ô vẫn hiển thị bình thường ngay cả khi cột hẹp, không thể bị ẩn đi trừ khi cột có độ rộng bằng 0.",
        ],
    ),
    (
        11,
        "Bạn tạo bộ lọc Filter trên bảng dữ liệu 500 dòng, chọn lọc cột `Khu_Vuc = Hà Nội` (ra 180 dòng), rồi áp dụng tiếp bộ lọc cột `Kenh_Ban = Shopee` (ra 65 dòng). Quan hệ logic giữa hai điều kiện lọc đồng thời này trên Google Sheets là gì?",
        [
            "Quan hệ VÀ (AND): chỉ giữ các đơn đồng thời thuộc Hà Nội VÀ bán qua Shopee",
            "Quan hệ HOẶC (OR): giữ mọi đơn thuộc Hà Nội HOẶC bất kỳ đơn nào bán qua Shopee",
            "Điều kiện lọc thứ hai tự động xóa bỏ điều kiện lọc đầu tiên ở cột Khu vực",
            "Hệ thống cộng gộp 180 dòng với 65 dòng thành 245 dòng hiển thị trên màn hình",
        ],
        [
            "Đúng. Vì đặt Filter trên nhiều cột khác nhau luôn giao nhau theo logic AND, thu hẹp dần tập bản ghi thỏa mãn đồng thời mọi điều kiện.",
            "Sai. Vì logic OR chỉ xảy ra khi chọn nhiều giá trị trong cùng một cột (ví dụ Hà Nội hoặc Đà Nẵng), không phải giữa hai cột khác nhau.",
            "Sai. Vì Google Sheets duy trì đồng thời cả hai biểu tượng phễu xanh trên cột Khu_Vuc và Kenh_Ban.",
            "Sai. Vì 65 dòng là tập con của 180 dòng chứ không phải phép cộng tách biệt lên 245 dòng.",
        ],
    ),
    (
        11,
        "Trong thực hành làm sạch, một cột `Gia_Goc` có tổng là `150.000.000` ở tab `01_Raw_Data`. Sau khi bạn xóa 15 dòng trùng lặp và chuẩn hóa định dạng chuỗi tiền tệ ở 20 dòng bị lỗi căn lề trái, tổng cột `Gia_Goc` ở `02_Clean_Data` lại TĂNG lên `158.000.000`. Giải thích nào hợp lý nhất?",
        [
            "20 ô chuỗi lỗi ở Raw bị hàm SUM bỏ qua nay chuyển thành số, lớn hơn phần giảm do xóa 15 dòng trùng",
            "Thao tác Remove duplicates luôn tự động cộng thêm 5% giá trị vào các dòng còn lại",
            "Google Sheets đã tính nhầm hai lần các ô vừa được chuyển từ văn bản sang kiểu số",
            "Chắc chắn đã xảy ra lỗi dán trùng dữ liệu vì sau khi xóa trùng thì tổng luôn phải giảm",
        ],
        [
            "Đúng. Vì ở Raw, 20 ô lưu dạng văn bản (`'450.000đ'`) không được hàm SUM tính vào tổng 150 triệu; khi sửa về số, phần giá trị khôi phục lớn hơn phần loại trừ từ 15 dòng trùng.",
            "Sai. Vì Remove duplicates chỉ xóa bản ghi dư thừa chứ không bao giờ chỉnh sửa hay cộng thêm giá trị ô.",
            "Sai. Vì hàm SUM chỉ cộng đúng một lần giá trị số thực trong mỗi ô của cột.",
            "Sai. Vì nhận định 'xóa trùng thì tổng luôn giảm' chỉ đúng khi tab Raw không có lỗi ô số bị lưu dưới dạng văn bản.",
        ],
    ),
    (
        11,
        "Tại sao khi làm sạch cột `Ma_Khach_Hang` và `Ten_San_Pham` bằng `Data -> Data cleanup -> Trim whitespace`, công cụ này rất hữu ích nhưng KHÔNG giải quyết được lỗi viết hoa/thường không nhất quán như `'Áo thun'` và `'ÁO THUN'`?",
        [
            "Trim whitespace chỉ xóa dấu cách thừa đầu/cuối và dấu cách kép, không đổi chữ hoa/thường",
            "Trim whitespace chỉ hoạt động được trên các cột dữ liệu kiểu số và ngày tháng chuẩn",
            "Trim whitespace tự động xóa toàn bộ mọi dấu cách kể cả dấu cách hợp lệ giữa các từ",
            "Trim whitespace chỉ áp dụng được cho dòng tiêu đề đầu tiên của trang tính",
        ],
        [
            "Đúng. Vì Trim whitespace xử lý triệt để khoảng trắng thừa (leading, trailing, multiple internal spaces) nhưng giữ nguyên dạng chữ hoa/thường của ký tự.",
            "Sai. Vì Trim whitespace là công cụ chuyên xử lý chuỗi văn bản, không phải chỉ dành cho số hay ngày tháng.",
            "Sai. Vì Trim whitespace vẫn giữ đúng 1 dấu cách chuẩn giữa hai từ hợp lệ, chỉ rút gọn các dấu cách thừa.",
            "Sai. Vì công cụ áp dụng cho toàn bộ vùng ô dữ liệu mà người dùng bôi đen chọn.",
        ],
    ),
    (
        11,
        "Một sinh viên thiết lập Data Validation cho cột `Kenh_Ban` (đã có sẵn 500 dòng dữ liệu từ trước) với danh sách Dropdown gồm 4 kênh chuẩn và bật `Reject the input`. Sau khi nhấn Done, 18 ô đang ghi sai `'Shopee_VN'` ở dữ liệu cũ vẫn nằm nguyên trong cột. Vì sao?",
        [
            "Data Validation chỉ chặn thao tác nhập mới và gắn tam giác đỏ lên dữ liệu sai đã có sẵn",
            "Quy tắc Data Validation bị lỗi không lưu được vì cột đã có sẵn quá 100 dòng dữ liệu",
            "Chữ `'Shopee_VN'` tự động được Google Sheets thêm vào danh sách hợp lệ của Dropdown",
            "Tùy chọn `Reject the input` chỉ có hiệu lực sau khi tải lại tệp sang máy tính dưới dạng Excel",
        ],
        [
            "Đúng. Vì Data Validation không tự động xóa hay sửa dữ liệu cũ đã tồn tại trước khi đặt luật; nó đánh dấu cảnh báo góc ô để người dùng lọc và sửa lại.",
            "Sai. Vì Data Validation hoạt động ổn định trên hàng chục nghìn dòng dữ liệu có sẵn.",
            "Sai. Vì Google Sheets không tự thêm giá trị sai vào danh sách hợp lệ; ngược lại nó gắn cảnh báo `Invalid` ở góc trên bên phải ô.",
            "Sai. Vì `Reject the input` có hiệu lực ngay tức thì trên Google Sheets đối với mọi lần gõ hoặc sửa giá trị mới.",
        ],
    ),
    (
        11,
        "Trong bài thực hành, bảng đơn hàng có cột `Don_Gia` và cột `So_Luong` đều sạch, nhưng khi sinh viên kiểm tra cột `Thanh_Tien` có sẵn từ tệp CSV gốc thì phát hiện 12 dòng có `Thanh_Tien` khác với `Don_Gia * So_Luong`. Nguyên nhân nghiệp vụ cần kiểm tra trước khi sửa đè cột `Thanh_Tien` là gì?",
        [
            "Kiểm tra xem đơn hàng có áp dụng chiết khấu, mã giảm giá hoặc phí vận chuyển gộp vào không",
            "Lập tức xóa cả 12 dòng đó vì mọi phép tính lệch nhau đều chắc chắn là đơn hàng giả mạo",
            "Đổi giá trị `So_Luong` của 12 dòng đó thành 1 để `Thanh_Tien` khớp lại với `Don_Gia`",
            "Bỏ qua không kiểm tra vì chênh lệch ở 12 dòng trên 1.000 dòng không đáng kể gì",
        ],
        [
            "Đúng. Vì trong thực tế thương mại điện tử, `Thanh_Tien` thường đã trừ voucher giảm giá hoặc cộng phí ship; cần đối chiếu công thức nghiệp vụ trước khi kết luận là lỗi.",
            "Sai. Vì xóa bỏ 12 đơn hàng có mã giảm giá sẽ làm sai lệch doanh thu thực tế và bỏ lỡ dữ liệu khuyến mãi.",
            "Sai. Vì sửa sai `So_Luong` thực bán sẽ làm hỏng cả dữ liệu tồn kho lẫn thống kê sản lượng.",
            "Sai. Vì 12 đơn hàng giá trị lớn có thể tạo ra chênh lệch tài chính rất lớn và cần được xác minh minh bạch.",
        ],
    ),
    (
        11,
        "Khi đối chiếu hai bảng `01_Raw_Data` và `02_Clean_Data` trong bài thực hành, bạn thấy cột `Ngay_Dat` ở dòng 15 là `'04/07/2025'` ở bảng gốc, nhưng sau khi nhập với Locale US (`MM/DD/YYYY`) đã bị hệ thống hiểu thành ngày 7 tháng 4 thay vì ngày 4 tháng 7. Dấu hiệu nào giúp phát hiện nhanh lỗi đảo ngày-tháng này?",
        [
            "Các ngày từ 13 trở đi (như `'25/07/2025'`) bị căn lề trái dạng chuỗi còn ngày 1–12 căn lề phải",
            "Toàn bộ cột ngày tháng tự động đổi sang màu chữ đỏ nhạt trên giao diện Google Sheets",
            "Các ngày bị đảo tự động đổi năm từ 2025 thành năm 1900 ở tất cả các dòng trong cột",
            "Hàm `COUNTBLANK` trả về số lượng đúng bằng số dòng bị hiểu nhầm ngày và tháng",
        ],
        [
            "Đúng. Vì theo chuẩn Mỹ `MM/DD/YYYY`, tháng không thể là 25 nên `'25/07/2025'` bị kẹt thành chuỗi căn lề trái, còn `'04/07/2025'` bị hiểu sai thành tháng 4 ngày 7 và căn lề phải!",
            "Sai. Vì Google Sheets không đổi màu chữ đỏ đối với các ô ngày tháng bị hiểu lệch Locale.",
            "Sai. Vì năm 2025 vẫn giữ nguyên là 2025; sự sai lệch xảy ra ở việc tráo đổi vị trí giữa ngày và tháng.",
            "Sai. Vì các ô đó đều chứa dữ liệu nên `COUNTBLANK` vẫn trả về 0, không phát hiện được lỗi Locale.",
        ],
    ),
    (
        11,
        "Một sinh viên muốn loại bỏ các dòng đơn hàng bị lỗi `So_Luong <= 0`, nên đã lọc ra các dòng đó rồi bấm `Hide rows` (Ẩn dòng) thay vì xóa hoặc tách riêng. Khi chuyển sang tạo báo cáo tổng hợp trên tab khác trỏ về toàn bộ cột dữ liệu, rủi ro nào sẽ xảy ra?",
        [
            "Các dòng bị ẩn vẫn tồn tại trong vùng dữ liệu nên hàm SUM và Pivot Table vẫn tính vào",
            "Lệnh Hide rows tự động xóa vĩnh viễn các dòng đó sau khi đóng trình duyệt 5 phút",
            "Hàm SUM và Pivot Table luôn tự động loại bỏ hoàn toàn mọi dòng đang ở trạng thái ẩn",
            "Các dòng bị ẩn tự động đổi giá trị âm thành giá trị dương tương ứng khi tính toán",
        ],
        [
            "Đúng. Vì `Hide rows` chỉ che khuất hiển thị bằng mắt thường; các hàm `SUM`, `AVERAGE`, `COUNTIF` và Pivot Table vẫn đọc trọn vẹn dữ liệu trong các dòng ẩn.",
            "Sai. Vì ẩn dòng không bao giờ xóa dữ liệu khỏi trang tính dù đóng trình duyệt bao lâu.",
            "Sai. Vì chỉ có các hàm chuyên biệt như `SUBTOTAL(109, ...)` mới bỏ qua dòng ẩn thủ công, còn `SUM` và Pivot Table vẫn tính đủ.",
            "Sai. Vì ẩn dòng không hề thay đổi dấu hay giá trị của dữ liệu bên trong ô.",
        ],
    ),
    (
        11,
        "Trong quá trình thực hành gộp dữ liệu từ 2 tệp CSV (`Shopee.csv` và `Website.csv`), bạn phát hiện cột `Trang_Thai` của Shopee dùng nhãn `'Hoàn tất'` còn Website dùng nhãn `'Thành công'`. Nếu không đồng bộ trước khi lọc hoặc tổng hợp, hệ quả phân tích nào xảy ra?",
        [
            "Doanh thu đơn hoàn thành bị xé lẻ làm hai dòng riêng, gây sai số khi lọc điều kiện đơn",
            "Google Sheets tự động hiểu tiếng Việt đồng nghĩa và gộp chung hai nhãn thành một nhóm",
            "Tệp `Website.csv` sẽ bị xóa sạch ngay khi dán vào phía dưới tệp `Shopee.csv`",
            "Cột `Doanh_Thu` tự động nhân đôi vì có hai nhãn trạng thái mang nghĩa tích cực",
        ],
        [
            "Đúng. Vì máy tính so khớp chính xác chuỗi ký tự; hai từ đồng nghĩa khác chữ sẽ bị tách thành hai nhóm độc lập và làm sót đơn khi dùng `SUMIF(..., \"Hoàn thành\", ...)`.",
            "Sai. Vì bảng tính không tự suy luận ngữ nghĩa đồng nghĩa tiếng Việt giữa `'Hoàn tất'` và `'Thành công'`.",
            "Sai. Vì việc dán nối tiếp dữ liệu không làm xóa dữ liệu của tệp Website.",
            "Sai. Vì hai nhãn nằm trên các dòng đơn hàng khác nhau nên không làm nhân đôi doanh thu mà làm phân mảnh tổng hợp.",
        ],
    ),
    (
        11,
        "Bạn kiểm tra cột `Ten_San_Pham` bằng Filter và thấy xuất hiện hai mục nhìn giống hệt nhau: `'Áo Polo Coolmate'` và `'Áo Polo  Coolmate'` (có 2 dấu cách ở giữa). Nếu chỉ dùng mắt nhìn lướt mà không sửa, tại sao thao tác nhóm dữ liệu vẫn bị sai?",
        [
            "Khác nhau dù chỉ 1 dấu cách thừa ở giữa vẫn tạo ra 2 mã nhóm sản phẩm hoàn toàn tách biệt",
            "Dấu cách kép ở giữa khiến Google Sheets báo lỗi #NAME! cho toàn bộ cột tên sản phẩm",
            "Dấu cách kép làm chuỗi đó tự động chuyển sang kiểu dữ liệu ngày tháng không tổng hợp được",
            "Không ảnh hưởng gì vì Filter và Pivot Table tự động rút gọn dấu cách kép thành 1 dấu cách",
        ],
        [
            "Đúng. Vì mọi ký tự khoảng trắng đều có mã riêng; khác độ dài 1 dấu cách khiến 1 sản phẩm bị tách thành 2 dòng trên báo cáo bán hàng.",
            "Sai. Vì chuỗi văn bản có dấu cách thừa không phải công thức nên không gây lỗi `#NAME!`.",
            "Sai. Vì khoảng trắng thừa không biến tên sản phẩm thành kiểu ngày tháng.",
            "Sai. Vì Filter và Pivot Table phân biệt tuyệt đối từng khoảng trắng; cần dùng `Trim whitespace` hoặc hàm `TRIM` để rút gọn.",
        ],
    ),
    (
        11,
        "Khi hoàn tất làm sạch tệp dữ liệu thực hành 1.200 dòng, bạn phát hiện vẫn còn 8 dòng có `Gia_Ban` cao bất thường gấp 10 lần bình thường (ví dụ áo thun ghi `2.990.000đ` thay vì `299.000đ`). Cách xử lý chuẩn đạo đức và nghiệp vụ dữ liệu nhất là gì?",
        [
            "Gắn cờ kiểm tra, đối soát lại chứng từ/giá niêm yết gốc rồi ghi rõ vào Cleaning Log nếu sửa",
            "Tự ý chia 10 cho cả 8 ô mà không đối chiếu nguồn gốc và không ghi chú gì vào báo cáo",
            "Để nguyên giá trị `2.990.000đ` vào báo cáo tổng vì càng cao thì doanh thu nhìn càng đẹp",
            "Xóa bí mật cả 8 dòng đó khỏi cả tab `01_Raw_Data` lẫn tab `02_Clean_Data` cho gọn bảng",
        ],
        [
            "Đúng. Vì mọi giá trị ngoại lai nghi lỗi gõ thừa số 0 đều phải được xác minh theo bảng giá/hóa đơn gốc và lưu vết minh bạch trong nhật ký làm sạch.",
            "Sai. Vì tự ý sửa số liệu tài chính mà không kiểm chứng (lỡ đó là đơn bán sỉ 10 chiếc) và không lưu vết sẽ gây rủi ro sai lệch báo cáo.",
            "Sai. Vì giữ nguyên lỗi làm phồng ảo doanh thu là hành vi sai lệch số liệu quản trị nghiêm trọng.",
            "Sai. Vì tuyệt đối không bao giờ được sửa hay xóa dữ liệu trên tab `01_Raw_Data` gốc.",
        ],
    ),
    # ================= 12 CÂU SÁNG TẠO (difficulty = 6) =================
    (
        6,
        "Bạn được giao thiết kế quy trình kiểm toán nhanh (5 phút) để chấm độ sạch của một bảng dữ liệu bán hàng vừa được đồng nghiệp dọn xong trên Google Sheets. Trình tự 4 bước kiểm tra chéo hiệu quả nhất là gì?",
        [
            "Kiểm bảng phẳng -> Soi nhãn/Blanks trong Filter -> Chạy COUNTBLANK & COUNTUNIQUE -> Soi Min/Max cột số",
            "Chỉ nhìn màu nền đẹp hay xấu -> Kiểm tra cỡ chữ -> Đếm tổng số tab -> Đánh giá đạt chuẩn ngay lập tức",
            "Xóa tab Raw để nhẹ tệp -> Chạy Find & Replace dấu cách toàn tệp -> Tắt bộ lọc -> Xuất tệp PDF nộp ngay",
            "Chuyển hết mọi cột sang Plain text -> Gộp ô dòng tiêu đề -> Chèn dòng Tổng cuối bảng -> Lưu tệp xong",
        ],
        [
            "Đúng. Vì 4 bước này quét trọn 4 trụ cột chất lượng dữ liệu: cấu trúc bảng, tính nhất quán danh mục, độ đầy đủ/trùng lặp và tính hợp lệ miền giá trị số.",
            "Sai. Vì màu sắc hay cỡ chữ chỉ là hình thức trình bày, không đánh giá được tính chính xác và toàn vẹn của dữ liệu.",
            "Sai. Vì xóa tab Raw và thay dấu cách toàn tệp là thao tác phá hủy dữ liệu chứ không phải kiểm toán.",
            "Sai. Vì chuyển hết sang Plain text và gộp ô sẽ phá hỏng bảng sạch đã làm trước đó.",
        ],
    ),
    (
        6,
        "Để theo dõi và cô lập các dòng đơn hàng bị lỗi (như âm số lượng, sai trạng thái, thiếu mã đơn) trong bài thực hành mà KHÔNG xóa mất dấu vết kiểm toán, giải pháp tổ chức trang tính nào chuyên nghiệp nhất?",
        [
            "Tách các dòng lỗi sang tab riêng `02b_Quarantine_Errors` kèm cột lý do, giữ `02_Clean_Data` sạch 100%",
            "Giữ nguyên các dòng lỗi xen lẫn trong `02_Clean_Data` và chỉ tô nền vàng để mọi người tự né",
            "Xóa sạch dòng lỗi khỏi cả `01_Raw_Data` và `02_Clean_Data` để không ai thấy dữ liệu xấu",
            "Đổi giá trị tất cả các dòng lỗi thành số `1` để công thức chạy qua mà không hiện cảnh báo",
        ],
        [
            "Đúng. Vì vùng cách ly lỗi (`Quarantine`) vừa giúp `02_Clean_Data` tinh khiết cho phân tích vừa lưu đầy đủ bằng chứng để phản hồi lại bộ phận vận hành sửa nguồn.",
            "Sai. Vì giữ dòng lỗi xen lẫn trong bảng sạch khiến hàm tính toán và Pivot Table vẫn tính nhầm các dòng tô vàng.",
            "Sai. Vì xóa khỏi tab gốc làm mất dấu vết truy nguyên và không còn dữ liệu để đối soát với hệ thống bán hàng.",
            "Sai. Vì thay bừa bằng số `1` tạo ra dữ liệu giả mạo làm sai lệch số liệu thống kê thực tế.",
        ],
    ),
    (
        6,
        "Trong dự án thực hành đa kênh của Coolmate, mỗi ngày hệ thống xuất ra 1 tệp CSV mới thường bị dính 3 lỗi kinh điển: khoảng trắng thừa, viết sai tên tỉnh và trùng mã đơn. Cách xây dựng bảng kiểm soát bán tự động trên Google Sheets để giảm thao tác lặp là gì?",
        [
            "Xây SOP 5 bước chuẩn kèm tab Danh mục chuẩn, quy tắc Conditional Formatting và công thức đối soát dòng",
            "Mỗi ngày tuyển thêm một thực tập sinh mới tự nghĩ cách sửa khác nhau cho đa dạng góc nhìn",
            "Bỏ qua việc làm sạch hằng ngày và dồn cuối năm mới mở ra sửa một lần duy nhất cho tiết kiệm",
            "Tắt toàn bộ quy tắc Data Validation để dán dữ liệu vào không bị hiện bất kỳ dấu cảnh báo nào",
        ],
        [
            "Đúng. Vì SOP chuẩn hóa kết hợp danh mục đối chiếu, tô màu cảnh báo lỗi và chỉ số đối soát giúp quy trình làm sạch lặp lại nhanh, đồng đều và ít sai sót.",
            "Sai. Vì mỗi người sửa một kiểu sẽ phá vỡ tính nhất quán của chuỗi dữ liệu theo thời gian.",
            "Sai. Vì dồn lỗi cả năm khiến sai sót tích tụ khổng lồ, mất ngữ cảnh đối soát và mọi báo cáo tháng/quý đều sai.",
            "Sai. Vì tắt cảnh báo chỉ giấu lỗi đi chứ không hề làm dữ liệu sạch hơn.",
        ],
    ),
    (
        6,
        "Bạn xây dựng một 'Bảng tóm tắt chất lượng dữ liệu' (Data Quality Scorecard) nhỏ trên tab `03_Data_Log` để báo cáo giảng viên sau khi dọn tệp `coolmate_multichannel_orders_dirty.csv`. Nhóm 4 chỉ số nào phản ánh rõ nét nhất hiệu quả làm sạch?",
        [
            "Số dòng trước/sau, số bản ghi trùng đã xóa, số ô thiếu/không hợp lệ đã xử lý, tỷ lệ dữ liệu sạch (%)",
            "Tổng số màu sắc đã dùng, số lần bấm lưu tệp, thời gian mở trình duyệt và tên phông chữ sử dụng",
            "Số lượng ô đã được gộp lại, số dòng trống đã chèn thêm và kích thước đường viền khung bảng",
            "Mật khẩu tài khoản Google, dung lượng ổ cứng máy tính và tốc độ mạng Wi-Fi phòng thực hành",
        ],
        [
            "Đúng. Vì 4 chỉ số định lượng này chứng minh rõ ràng quy mô dữ liệu bị ảnh hưởng, các hạng mục đã khắc phục và mức độ tin cậy của tập dữ liệu sau làm sạch.",
            "Sai. Vì màu sắc hay số lần lưu không phản ánh chất lượng dữ liệu kinh doanh sau xử lý.",
            "Sai. Vì gộp ô và chèn dòng trống là thao tác vi phạm chuẩn bảng phân tích chứ không phải chỉ số chất lượng.",
            "Sai. Vì thông số thiết bị cá nhân không liên quan gì đến nghiệm thu chất lượng bộ dữ liệu.",
        ],
    ),
    (
        6,
        "Nhóm bạn cần thu thập và gộp dữ liệu bán hàng của 5 cửa hàng, nhưng phát hiện mỗi cửa hàng lưu `Ma_Don` theo kiểu riêng (`CH1-001`, `001`, `HD001`) dễ bị trùng mã `001` khi ghép chung. Giải pháp thiết kế khóa định danh chuẩn trước khi gộp là gì?",
        [
            "Quy chuẩn thêm tiền tố mã cửa hàng thống nhất (như `HN01_0001`, `HCM02_0001`) để đảm bảo duy nhất toàn chuỗi",
            "Để nguyên mã `001` trùng nhau rồi chạy Remove duplicates xóa bớt đơn của 4 cửa hàng sau",
            "Xóa bỏ hoàn toàn cột `Ma_Don` của cả 5 cửa hàng để khỏi phải lo vấn đề trùng mã đơn hàng",
            "Đổi toàn bộ mã đơn hàng thành ngày đặt hàng để mọi đơn trong cùng một ngày có chung một mã",
        ],
        [
            "Đúng. Vì tiền tố theo mã cửa hàng tạo khóa chính duy nhất (Global Primary Key) toàn chuỗi, giúp ghép bảng không đụng mã và truy vết ngay nguồn cửa hàng.",
            "Sai. Vì xóa các đơn trùng mã `001` giữa các cửa hàng khác nhau sẽ xóa nhầm hàng loạt đơn hàng thật của 4 cửa hàng kia.",
            "Sai. Vì xóa cột `Ma_Don` làm mất khóa định danh duy nhất, không thể đối soát giao dịch hay tính số đơn hàng.",
            "Sai. Vì nhiều đơn hàng xảy ra trong cùng một ngày nên ngày đặt hàng không thể làm khóa định danh đơn hàng.",
        ],
    ),
    (
        6,
        "Khi bàn giao biểu mẫu nhập liệu Google Sheets cho đội ngũ kho vận (những người hay thao tác nhanh trên điện thoại và dễ gõ sai), thiết kế giao diện bảng nhập nào giúp hạn chế lỗi đầu vào tối đa?",
        [
            "Cố định tiêu đề, dùng Dropdown cho mọi cột danh mục, đặt Valid date/Number > 0 và tô màu vùng chỉ được phép nhập",
            "Tạo 35 cột nhập liệu tự do không đặt bất kỳ ràng buộc nào để nhân viên kho gõ tự nhiên nhất",
            "Yêu cầu nhân viên kho tự gõ công thức phức tạp vào mỗi ô trước khi nhập số lượng hàng xuất",
            "Cho phép nhân viên kho sửa trực tiếp cả vùng công thức tổng hợp lẫn cột danh mục sản phẩm gốc",
        ],
        [
            "Đúng. Vì trực quan hóa vùng nhập, dùng Dropdown chọn nhanh trên điện thoại và khóa chặt kiểm tra kiểu dữ liệu giảm tối đa lỗi chính tả và gõ nhầm.",
            "Sai. Vì 35 cột tự do trên màn hình điện thoại nhỏ chắc chắn tạo ra tỷ lệ lỗi nhập liệu rất cao.",
            "Sai. Vì ép nhân viên vận hành viết công thức gây tốn thời gian và rất dễ hỏng cấu trúc bảng tính.",
            "Sai. Vì cho phép sửa vùng công thức và danh mục gốc dễ dẫn đến lỗi dây chuyền cho toàn bộ hệ thống báo cáo.",
        ],
    ),
    (
        6,
        "Trong thực hành kiểm tra bảng đơn hàng 2.000 dòng, bạn muốn một công thức Conditional Formatting duy nhất bôi màu CẢ DÒNG (từ cột A đến cột H) mỗi khi cột Trạng thái (cột G) ghi `'Đã hủy'` để dễ quan sát toàn bộ thông tin đơn hủy. Công thức chuẩn cho vùng `A2:H2000` là gì?",
        [
            "Dùng công thức tùy chỉnh `=$G2=\"Đã hủy\"` để khóa cột `$G` và cho số dòng tự chạy theo từng hàng",
            "Dùng công thức tùy chỉnh `=G2=\"Đã hủy\"` không có dấu `$` vì Google Sheets tự khóa cột G",
            "Dùng công thức tùy chỉnh `=$G$2=\"Đã hủy\"` khóa cả cột lẫn dòng để áp dụng cho mọi hàng",
            "Dùng công thức tùy chỉnh `=G$2=\"Đã hủy\"` để khóa dòng 2 và cho tên cột tự chạy ngang",
        ],
        [
            "Đúng. Vì khóa tuyệt đối cột `$G` và để tương đối hàng `2` (`=$G2=\"Đã hủy\"`) giúp mọi ô từ A đến H trên cùng 1 hàng đều đối chiếu đúng ô ở cột G của hàng đó.",
            "Sai. Vì thiếu `$` trước G làm ô B2 kiểm tra cột H, ô C2 kiểm tra cột I..., dẫn tới chỉ tô đúng cột A và sai hết các cột sau.",
            "Sai. Vì khóa cứng `$G$2` khiến toàn bộ 1.999 hàng đều bị tô hoặc không tô chỉ dựa vào mỗi trạng thái của dòng 2.",
            "Sai. Vì `G$2` lại khóa cứng dòng 2 và dịch chuyển cột, sai hoàn toàn mục tiêu tô màu theo từng dòng.",
        ],
    ),
    (
        6,
        "Bạn phát hiện bộ phận chăm sóc khách hàng thường xuyên gõ lẫn số điện thoại có mã vùng `+84`, `84` và `0` đầu (ví dụ `+84912345678`, `84912345678`, `0912345678`). Ở cấp độ chuẩn hóa cơ bản trước khi học hàm nâng cao, quy trình nào xử lý gọn và an toàn nhất?",
        [
            "Đặt cột Plain text, lọc nhóm đầu `+84` và `84` bằng Filter rồi chuẩn hóa đầu số về `0` thống nhất",
            "Chuyển cột sang kiểu Number rồi trừ đi `84000000000` cho toàn bộ mọi dòng trong cột số điện thoại",
            "Xóa sạch toàn bộ khách hàng có đầu số `+84` vì cho rằng đó là số điện thoại khách hàng nước ngoài",
            "Giữ nguyên 3 định dạng đầu số và chấp nhận một khách hàng bị tính thành 3 khách hàng khác nhau",
        ],
        [
            "Đúng. Vì giữ kiểu Plain text để không mất số `0`, lọc cô lập đúng nhóm đầu `+84`/`84` để chuyển về đầu `0` giúp đồng nhất định danh khách hàng an toàn.",
            "Sai. Vì trừ `84000000000` cho cả các số đã bắt đầu bằng `0` sẽ tạo ra hàng loạt số âm khổng lồ phá hỏng toàn bộ cột.",
            "Sai. Vì `+84` chính là mã quốc gia Việt Nam; xóa đi sẽ làm mất lượng lớn khách hàng nội địa hợp lệ.",
            "Sai. Vì để 1 khách thành 3 bản ghi sẽ làm sai lệch hoàn toàn chỉ số số khách hàng mới, tần suất mua và CAC.",
        ],
    ),
    (
        6,
        "Một cửa hàng muốn thiết lập quy tắc Data Validation cho cột `Ma_Don_Hang` (`A2:A1000`) sao cho hệ thống TỪ CHỐI NGAY lập tức nếu nhân viên nhập trùng một mã đơn đã tồn tại phía trên trong cột A. Công thức tùy chỉnh (Custom formula is) nào thực hiện được điều này?",
        [
            "Chọn `A2:A1000` -> Custom formula is `=COUNTIF($A$2:$A$1000, A2)=1` và bật Reject the input",
            "Chọn `A2:A1000` -> Custom formula is `=COUNTIF($A$2:$A$1000, A2)>1` và bật Reject the input",
            "Chọn `A2:A1000` -> Custom formula is `=SUM($A$2:$A$1000)=1` và bật Reject the input",
            "Chọn `A2:A1000` -> Custom formula is `=ISBLANK(A2)` và bật Reject the input",
        ],
        [
            "Đúng. Vì Data Validation chấp nhận giá trị khi công thức trả về TRUE; `=COUNTIF($A$2:$A$1000, A2)=1` đảm bảo mỗi mã đơn chỉ được xuất hiện duy nhất 1 lần.",
            "Sai. Vì điều kiện `>1` ngược hoàn toàn: nó chỉ cho phép nhập khi mã đã bị trùng và chặn hết mọi mã duy nhất hợp lệ.",
            "Sai. Vì `SUM` trên cột mã văn bản luôn bằng 0, làm công thức luôn FALSE và chặn mọi thao tác nhập liệu.",
            "Sai. Vì `ISBLANK(A2)` chỉ cho phép ô trống và từ chối mọi mã đơn hàng mà nhân viên nhập vào.",
        ],
    ),
    (
        6,
        "Trong thực hành chuẩn hóa tệp đơn hàng nhiều trang tính, bạn muốn thiết kế một quy tắc kiểm tra chéo (Reconciliation Check) đơn giản đặt ở đầu tab `03_Data_Log` để bất kỳ ai cũng thấy ngay dữ liệu sạch đã khớp sổ sách kế toán chưa. Thiết kế nào tối ưu nhất?",
        [
            "Đặt bảng so sánh Số dòng, Số mã đơn duy nhất và Tổng doanh thu giữa Raw, Clean và phần Loại trừ (hủy/trùng)",
            "Chỉ ghi một câu nhận xét chủ quan: 'Em đã làm sạch rất kỹ toàn bộ tệp dữ liệu rồi'",
            "Chụp một tấm ảnh màn hình 10 dòng đầu tiên của bảng `02_Clean_Data` dán vào tab báo cáo",
            "Liệt kê lại toàn bộ tên 100 khách hàng đầu tiên trong bảng theo thứ tự bảng chữ cái A–Z",
        ],
        [
            "Đúng. Vì phương trình đối soát (Clean + Loại trừ hợp lệ + Lỗi kiểu số khôi phục = Raw) chứng minh bằng con số minh bạch rằng không có bản ghi nào biến mất vô cớ.",
            "Sai. Vì nhận xét cảm tính không có con số đối chiếu không đủ độ tin cậy trong quy trình phân tích dữ liệu chuyên nghiệp.",
            "Sai. Vì ảnh chụp 10 dòng đầu không đại diện cho chất lượng của hàng nghìn dòng còn lại bên dưới.",
            "Sai. Vì liệt kê tên khách hàng không kiểm chứng được sự cân khớp về số lượng đơn hàng hay tổng doanh thu.",
        ],
    ),
    (
        6,
        "Sau khi hoàn tất buổi thực hành làm sạch dữ liệu cơ bản cho Coolmate, bạn phát hiện 45% lỗi bẩn đến từ một nguồn duy nhất: nhân viên bán hàng qua tin nhắn Facebook gõ tay đơn hàng vào Google Sheets mà không qua hệ thống POS. Đề xuất cải tiến gốc rễ nào có giá trị thực tiễn cao nhất?",
        [
            "Chuẩn hóa biểu mẫu nhập đơn Facebook bằng Google Form/Data Validation bắt buộc chọn từ danh mục chuẩn",
            "Ngừng hoàn toàn việc bán hàng qua kênh Facebook để bảng dữ liệu luôn sạch đẹp từ đầu",
            "Tăng gấp đôi thời gian làm sạch thủ công của đội dữ liệu vào mỗi sáng thứ Hai hằng tuần",
            "Gộp tất cả đơn bán trên Facebook vào chung một dòng tổng cuối tháng để khỏi phải sửa từng đơn",
        ],
        [
            "Đúng. Vì chặn lỗi ngay tại nguồn phát sinh (upstream) bằng biểu mẫu chuẩn hóa giúp giảm mạnh 45% khối lượng dọn dẹp lặp lại mà vẫn giữ trọn kênh bán hàng.",
            "Sai. Vì đóng một kênh bán hàng đang tạo doanh thu chỉ vì dữ liệu bẩn là quyết định phi kinh doanh.",
            "Sai. Vì chấp nhận tăng giờ công dọn rác thủ công hằng tuần chỉ xử lý phần ngọn, tốn chi phí và dễ sai sót.",
            "Sai. Vì gộp thành 1 dòng tổng làm mất toàn bộ chi tiết sản phẩm, khách hàng và khung giờ mua của kênh Facebook.",
        ],
    ),
    (
        6,
        "Khi xây dựng bộ quy tắc đặt tên tệp và lưu phiên bản cho dự án thực hành làm sạch dữ liệu theo nhóm 4 sinh viên trên Google Drive, quy chuẩn nào tránh tình trạng ghi đè nhầm và mất bản sạch?",
        [
            "Dùng 1 tệp Google Sheets đặt tên chuẩn chung, khóa tab Raw và dùng Version History đánh dấu các mốc",
            "Mỗi thành viên tải tệp về máy, sửa riêng rồi gửi 4 tệp tên `Final_v1`, `Final_v2`, `Final_Chot` qua chat",
            "Cùng nhau sửa trực tiếp trên tab `01_Raw_Data` cùng lúc mà không cần tạo tab `02_Clean_Data` riêng biệt",
            "Tắt tính năng lưu tự động trên Google Sheets rồi chép tệp dữ liệu sang USB cá nhân của nhóm trưởng",
        ],
        [
            "Đúng. Vì làm việc trên một nguồn chân lý duy nhất (Single Source of Truth), bảo vệ tab Raw và gắn nhãn các mốc Version History giúp phối hợp trơn tru, truy vết rõ.",
            "Sai. Vì phát tán nhiều tệp rời dễ gây xung đột phiên bản, thất lạc chỉnh sửa và nhầm lẫn tệp chốt cuối cùng.",
            "Sai. Vì sửa trực tiếp trên tab gốc làm mất bản sao lưu nguyên bản để đối chiếu.",
            "Sai. Vì Google Sheets lưu đám mây tự động liên tục (không có nút tắt) và lưu rời vào USB dễ mất dữ liệu cục bộ.",
        ],
    ),
]


def run():
    p1, c1 = build_exit_quiz(f"{S03_DIR}\\DA101_S03_Exit_Quiz.xlsx", S03_EXIT, counts=(10, 13, 11, 11), seed=3039)
    print("S03 DONE:", dict(c1))


if __name__ == "__main__":
    run()

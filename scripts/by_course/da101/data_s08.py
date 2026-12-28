# -*- coding: utf-8 -*-
"""
Session 08 - Kiểm tra giữa môn (Ôn tập tổng hợp S01-S07)
Enterprise context: FPT Long Châu (longchau_midterm_raw_sales.csv)
45 unique questions: 18x diff=10 (Vận dụng), 15x diff=11 (Phân tích), 12x diff=6 (Sáng tạo)
"""

S08_EXIT_QUESTIONS = [
    # ==================== 18 CÂU VẬN DỤNG (difficulty = 10) ====================
    (
        10,
        "Tại chuỗi nhà thuốc FPT Long Châu, chuyên viên dữ liệu nhận tệp `longchau_midterm_raw_sales.csv` từ hệ thống POS. Thao tác nào cần thực hiện ngay sau khi nhập tệp vào trang tính `01_Raw_Data` trên Google Sheets?",
        [
            "Nhân bản tab gốc sang trang tính `02_Clean_Data` để thao tác làm sạch an toàn",
            "Xóa trực tiếp các dòng đơn hủy trên tab `01_Raw_Data` để giảm dung lượng tệp",
            "Gộp các ô tiêu đề theo từng khu vực trên tab `01_Raw_Data` để dễ quan sát bảng",
            "Tạo ngay biểu đồ cột tổng hợp doanh thu trên tab `01_Raw_Data` trước khi lọc lỗi",
        ],
        [
            "Đúng. Vì luôn giữ nguyên trang dữ liệu gốc và nhân bản sang `02_Clean_Data` giúp đối chiếu và khôi phục khi cần.",
            "Sai. Vì chỉnh sửa trực tiếp trên `01_Raw_Data` làm mất dấu vết dữ liệu nguyên bản và không thể kiểm chứng lại.",
            "Sai. Vì thao tác gộp ô trên dòng tiêu đề phá vỡ cấu trúc bảng chuẩn và gây lỗi cho hàm lẫn Pivot Table.",
            "Sai. Vì vẽ biểu đồ khi chưa làm sạch dữ liệu trùng lặp và sai định dạng sẽ cho ra kết quả sai lệch hoàn toàn.",
        ],
    ),
    (
        10,
        "Bảng đơn hàng FPT Long Châu có 1.200 dòng nên khi cuộn xuống dưới, tên các cột bị khuất khiến người phân tích dễ nhầm cột `Revenue` với `COGS`. Thao tác nào trên Google Sheets xử lý đúng vấn đề này?",
        [
            "Vào trình đơn View chọn Freeze rồi cố định 1 row để giữ nguyên dòng tiêu đề",
            "Tô màu nền đậm cho dòng tiêu đề rồi gộp toàn bộ tiêu đề thành một khối chung",
            "Chèn thêm một dòng tiêu đề lặp lại sau mỗi 50 bản ghi để dễ theo dõi số liệu",
            "Bật chức năng Hide row cho các dòng đơn hàng đầu tiên để kéo dữ liệu gần tiêu đề",
        ],
        [
            "Đúng. Vì lệnh View → Freeze → 1 row cố định dòng tiêu đề trên cùng mà vẫn giữ nguyên cấu trúc bảng phân tích.",
            "Sai. Vì tô màu không ngăn tiêu đề bị cuộn khuất, còn gộp ô tiêu đề làm hỏng khả năng lọc và chạy hàm.",
            "Sai. Vì chèn dòng tiêu đề lặp giữa bảng làm đứt gãy vùng dữ liệu liên tục khi sắp xếp hoặc tạo Pivot Table.",
            "Sai. Vì ẩn dòng dữ liệu đầu chỉ che khuất bản ghi chứ không giữ cố định tiêu đề khi cuộn xuống cuối bảng.",
        ],
    ),
    (
        10,
        "Trong cột `City` của tập dữ liệu FPT Long Châu xuất hiện đồng thời các cách viết `HCM`, `TP.HCM` và `TP HCM`. Để đồng nhất toàn bộ thành `TP. Hồ Chí Minh` mà không thay nhầm chuỗi con trong tên khác, bạn cần bật tùy chọn nào trong hộp thoại Find and Replace?",
        [
            "Bật tùy chọn Match entire cell contents để chỉ thay thế ô khớp chính xác toàn bộ",
            "Bật tùy chọn Search using regular expressions rồi để trống toàn bộ ký tự thay thế",
            "Bật tùy chọn Also search within formulas để tự động đổi luôn tên của trang tính",
            "Bật tùy chọn Match case nhưng tắt toàn bộ giới hạn vùng chọn trên bảng tính hiện tại",
        ],
        [
            "Đúng. Vì Match entire cell contents đảm bảo chỉ các ô có nội dung khớp hoàn toàn với từ khóa mới bị thay thế.",
            "Sai. Vì để trống ô thay thế sẽ xóa trắng dữ liệu, còn biểu thức chính quy không tự ngăn lỗi khớp chuỗi con nếu viết sai.",
            "Sai. Vì tìm trong công thức không liên quan đến việc ngăn thay thế nhầm chuỗi con và cũng không đổi tên tab.",
            "Sai. Vì Match case chỉ phân biệt chữ hoa chữ thường chứ không ngăn việc thay nhầm chuỗi con nằm trong cụm từ dài hơn.",
        ],
    ),
    (
        10,
        "Khi nhập tệp CSV doanh thu FPT Long Châu có lẫn ngày dạng văn bản `15/03/2025` và mã sản phẩm `00452` bắt đầu bằng số 0, bạn nên chọn tùy chọn `Convert text to numbers, dates, and formulas` là gì để tự kiểm soát quá trình làm sạch?",
        [
            "Chọn No để giữ nguyên giá trị thô ban đầu rồi chủ động chuẩn hóa định dạng sau",
            "Chọn Yes để Google Sheets tự xóa toàn bộ số 0 đứng đầu của mọi mã sản phẩm",
            "Chọn Yes rồi chuyển ngay Locale sang định dạng khác để ép đổi toàn bộ ngày tháng",
            "Chọn No rồi gõ tay lại từng mã sản phẩm và từng ngày bán trên cột dữ liệu gốc",
        ],
        [
            "Đúng. Vì chọn No khi Import giữ nguyên dữ liệu thô, tránh mất số 0 đầu mã SKU và tránh hệ thống tự đảo ngày tháng sai Locale.",
            "Sai. Vì chọn Yes khiến Google Sheets tự động cắt mất số 0 ở đầu mã sản phẩm `00452` thành số `452`.",
            "Sai. Vì đổi Locale sau khi đã tự động ép kiểu dễ gây hiểu nhầm giữa ngày và tháng với các ngày nhỏ hơn hoặc bằng 12.",
            "Sai. Vì nhập tay hàng nghìn bản ghi vừa tốn thời gian vừa dễ phát sinh sai sót chủ quan thay vì dùng công thức chuẩn hóa.",
        ],
    ),
    (
        10,
        "Bộ phận vận hành FPT Long Châu cần kiểm tra nhanh các mã đơn hàng bị trùng lặp ở cột `A` (`A2:A1500`) bằng màu nền đỏ tự động qua Conditional Formatting. Công thức tùy chỉnh nào thực hiện đúng yêu cầu?",
        [
            "Nhập công thức tùy chỉnh =COUNTIF($A$2:$A$1500, A2)>1 cho vùng cột mã đơn hàng",
            "Nhập công thức tùy chỉnh =SUMIF($A$2:$A$1500, A2)>1 cho vùng cột mã đơn hàng",
            "Nhập công thức tùy chỉnh =COUNTA($A$2:$A$1500, A2)>1 cho vùng cột mã đơn hàng",
            "Nhập công thức tùy chỉnh =COUNT($A$2:$A$1500, A2)>1 cho vùng cột mã đơn hàng",
        ],
        [
            "Đúng. Vì COUNTIF đếm số lần xuất hiện của giá trị tại ô A2 trong toàn vùng cố định và đánh dấu khi lớn hơn 1.",
            "Sai. Vì SUMIF dùng để tính tổng giá trị số theo điều kiện chứ không đếm số lần xuất hiện của mã đơn dạng chuỗi.",
            "Sai. Vì COUNTA đếm tổng số ô không rỗng trong vùng truyền vào chứ không đếm theo tiêu chí trùng giá trị với A2.",
            "Sai. Vì COUNT chỉ đếm các ô chứa giá trị số học và không hỗ trợ tham số điều kiện so sánh từng mã đơn.",
        ],
    ),
    (
        10,
        "Để ngăn nhân viên chi nhánh FPT Long Châu nhập sai trạng thái đơn hàng ngoài 3 giá trị chuẩn `Hoàn thành`, `Đang giao`, `Đã hủy`, bạn cần thiết lập quy tắc Data Validation như thế nào trên cột `Order_Status`?",
        [
            "Tạo quy tắc Dropdown gồm 3 trạng thái chuẩn và bật chế độ Reject the input",
            "Tạo quy tắc Text contains chữ Hoàn và bật chế độ Show a warning khi nhập sai",
            "Tạo quy tắc Is valid date và bật chế độ tự động xóa dòng nếu giá trị bị bỏ trống",
            "Tạo quy tắc Greater than 0 để hệ thống chỉ cho phép nhập số thứ tự của trạng thái",
        ],
        [
            "Đúng. Vì Dropdown kết hợp Reject the input khóa chặt danh sách giá trị hợp lệ và chặn hoàn toàn mọi ký tự nhập sai chuẩn.",
            "Sai. Vì Text contains chỉ lọc một chuỗi và Show a warning vẫn cho phép người dùng lưu giá trị sai vào bảng.",
            "Sai. Vì cột trạng thái đơn hàng là dữ liệu phân loại dạng văn bản chứ không phải kiểu ngày tháng.",
            "Sai. Vì trạng thái đơn hàng cần nhãn văn bản dễ hiểu thay vì ép nhập số lớn hơn 0 gây khó đọc và dễ nhầm mã.",
        ],
    ),
    (
        10,
        "Cột `Customer_Name` trong bảng đơn hàng FPT Long Châu có nhiều tên bị dính khoảng trắng thừa và viết hoa lộn xộn như `" + "  nGuyễn   văn   AN  " + "`. Công thức Google Sheets nào chuẩn hóa ô `C2` thành `Nguyễn Văn An` trong một bước?",
        [
            "Dùng công thức lồng nhau =PROPER(TRIM(C2)) để xóa khoảng trắng và viết hoa chữ đầu",
            "Dùng công thức lồng nhau =UPPER(TRIM(C2)) để xóa khoảng trắng và giữ chữ đầu viết hoa",
            "Dùng công thức lồng nhau =LOWER(SPLIT(C2, \" \")) để chuẩn hóa toàn bộ chữ cái họ tên",
            "Dùng công thức lồng nhau =LEFT(TRIM(C2), 15) để cắt gọn khoảng trắng hai đầu họ tên",
        ],
        [
            "Đúng. Vì TRIM loại bỏ khoảng trắng thừa ở đầu, cuối và giữa từ, sau đó PROPER chuyển chữ cái đầu mỗi từ thành chữ hoa.",
            "Sai. Vì UPPER chuyển toàn bộ chuỗi thành chữ IN HOA hoàn toàn (`NGUYỄN VĂN AN`) chứ không phải viết hoa chữ cái đầu.",
            "Sai. Vì SPLIT tách chuỗi sang nhiều cột ngang còn LOWER chuyển toàn bộ thành chữ thường không đúng quy chuẩn tên riêng.",
            "Sai. Vì LEFT chỉ cắt lấy 15 ký tự đầu tiên nên sẽ làm cụt tên khách hàng dài và không sửa lỗi viết hoa lộn xộn.",
        ],
    ),
    (
        10,
        "Mỗi mã giao dịch của FPT Long Châu có cấu trúc cố định `LC-HCM-202505-0089` tại ô `A2`. Để trích ra đúng mã khu vực 3 ký tự `HCM` nằm ở giữa chuỗi, công thức nào là chính xác?",
        [
            "Sử dụng hàm trích chuỗi =MID(A2, 4, 3) bắt đầu từ vị trí thứ 4 và lấy đúng 3 ký tự",
            "Sử dụng hàm trích chuỗi =MID(A2, 3, 4) bắt đầu từ vị trí thứ 3 và lấy đúng 4 ký tự",
            "Sử dụng hàm trích chuỗi =LEFT(A2, 6) để lấy trọn vẹn phần mã khu vực từ bên trái sang",
            "Sử dụng hàm trích chuỗi =RIGHT(A2, 3) để lấy đúng ba ký tự mã khu vực tính từ bên phải",
        ],
        [
            "Đúng. Vì `L`(1), `C`(2), `-`(3) nên ký tự `H` bắt đầu ở vị trí thứ 4 và cần trích đúng 3 ký tự là `HCM`.",
            "Sai. Vì bắt đầu ở vị trí thứ 3 và lấy 4 ký tự sẽ trả về `-HCM` bị dính dấu gạch nối thừa.",
            "Sai. Vì LEFT(A2, 6) trả về `LC-HCM` gồm cả tiền tố hệ thống và dấu gạch nối chứ không riêng mã khu vực.",
            "Sai. Vì RIGHT(A2, 3) trả về `089` là ba chữ số cuối của số thứ tự đơn hàng chứ không phải mã khu vực.",
        ],
    ),
    (
        10,
        "Cột `Unit_Price` nhập từ hệ thống cũ đang ở dạng văn bản `" + " 125.000đ " + "` tại ô `F2` nên hàm `SUM` trả về kết quả bằng 0. Công thức nào chuyển đổi chính xác ô `F2` thành số học `125000`?",
        [
            "Dùng =VALUE(SUBSTITUTE(SUBSTITUTE(TRIM(F2), \"đ\", \"\"), \".\", \"\")) để bỏ ký tự thừa",
            "Dùng =TRIM(UPPER(F2)) để làm sạch khoảng trắng rồi định dạng lại cột thành kiểu Currency",
            "Dùng =COUNT(F2) kết hợp với lệnh đổi màu chữ sang xanh để bảng tính nhận diện kiểu số",
            "Dùng =TEXT(F2, \"#,##0\") để ép chuỗi đơn giá có ký tự chữ sang định dạng số có dấu phẩy",
        ],
        [
            "Đúng. Vì TRIM xóa khoảng trắng, hai lần SUBSTITUTE gỡ bỏ chữ `đ` và dấu `.`, rồi VALUE chuyển chuỗi chữ số sang số thực.",
            "Sai. Vì TRIM và UPPER vẫn giữ nguyên ký tự `đ` và dấu chấm ngăn cách nên giá trị vẫn là văn bản, không cộng được.",
            "Sai. Vì hàm COUNT chỉ đếm ô số (trả về 0 với văn bản) và việc đổi màu chữ không làm thay đổi kiểu dữ liệu lưu trữ.",
            "Sai. Vì hàm TEXT chuyển đổi giá trị sang chuỗi văn bản hiển thị chứ không biến chuỗi chứa chữ thành số học.",
        ],
    ),
    (
        10,
        "Trong bảng đơn hàng FPT Long Châu, cột `Order_Date` tại ô `B2` chứa ngày hợp lệ `2025-05-18`. Để tạo cột phụ `Order_Month` lấy ra số tháng phục vụ tổng hợp doanh thu theo tháng, công thức nào là đúng?",
        [
            "Nhập công thức =MONTH(B2) để trích xuất chính xác giá trị số nguyên của tháng bán hàng",
            "Nhập công thức =DAY(B2) để trích xuất giá trị thứ tự tháng từ chuỗi ngày bán hàng chuẩn",
            "Nhập công thức =MID(B2, 6, 2) để cắt trực tiếp hai chữ số tháng trên giá trị số serial",
            "Nhập công thức =DATEVALUE(B2) để chuyển đổi trực tiếp ô ngày chuẩn thành số tháng bán",
        ],
        [
            "Đúng. Vì hàm MONTH nhận vào một ô ngày chuẩn và trả về số nguyên từ 1 đến 12 tương ứng với tháng của ngày đó.",
            "Sai. Vì hàm DAY trả về ngày trong tháng (18) chứ không trả về tháng (5).",
            "Sai. Vì ngày chuẩn trên Google Sheets được lưu dưới dạng số serial (ví dụ 45795) nên hàm MID sẽ cắt sai chữ số.",
            "Sai. Vì DATEVALUE dùng để chuyển chuỗi văn bản dạng ngày sang số serial ngày, không dùng để trích xuất riêng số tháng.",
        ],
    ),
    (
        10,
        "Sau khi dùng cột công thức chuẩn hóa sạch toàn bộ tên sản phẩm ở cột `H`, chuyên viên muốn thay thế dữ liệu bẩn ở cột `D` rồi xóa cột phụ `H` mà không bị lỗi tham chiếu `#REF!`. Thao tác nào đúng?",
        [
            "Sao chép cột H rồi dán vào cột D bằng lệnh Paste Values Only trước khi xóa cột phụ H",
            "Cắt trực tiếp cột H bằng Ctrl + X rồi dán đè thẳng lên cột D để tự chuyển thành giá trị",
            "Xóa ngay cột D bẩn trước rồi mới đổi tiêu đề cột H thành tên cột sản phẩm chuẩn ban đầu",
            "Sao chép cột H và dán thông thường bằng Ctrl + V vào cột D rồi ẩn cột H để tránh báo lỗi",
        ],
        [
            "Đúng. Vì Paste Values Only (Ctrl + Shift + V) chỉ dán giá trị tĩnh đã tính xong, cắt đứt phụ thuộc công thức trước khi xóa cột phụ.",
            "Sai. Vì lệnh cắt dán công thức vẫn giữ nguyên công thức phụ thuộc ô gốc nên khi ghi đè cột gốc sẽ phát sinh lỗi vòng lặp.",
            "Sai. Vì xóa cột gốc D trong khi cột H đang tham chiếu tới D sẽ làm toàn bộ cột H lập tức báo lỗi `#REF!`.",
            "Sai. Vì dán Ctrl + V sẽ dán công thức bị dịch chuyển tham chiếu cột sang cột khác, dẫn đến dữ liệu sai hoàn toàn.",
        ],
    ),
    (
        10,
        "Tại FPT Long Châu, cột `D` chứa kênh bán (`Offline`, `App`, `Web`), cột `G` chứa trạng thái (`Hoàn thành`, `Đã hủy`), cột `I` chứa doanh thu. Công thức nào tính tổng doanh thu các đơn `Hoàn thành` trên kênh `App`?",
        [
            "Dùng =SUMIFS(I2:I1000, D2:D1000, \"App\", G2:G1000, \"Hoàn thành\") với vùng tổng đứng đầu",
            "Dùng =SUMIFS(D2:D1000, \"App\", G2:G1000, \"Hoàn thành\", I2:I1000) với vùng tổng đứng cuối",
            "Dùng =SUMIF(I2:I1000, D2:D1000, \"App\", G2:G1000, \"Hoàn thành\") để cộng hai điều kiện",
            "Dùng =COUNTIFS(I2:I1000, D2:D1000, \"App\", G2:G1000, \"Hoàn thành\") để cộng tổng tiền đơn",
        ],
        [
            "Đúng. Vì SUMIFS hỗ trợ nhiều điều kiện và bắt buộc đặt tham số vùng tính tổng (`sum_range`) ở vị trí đầu tiên.",
            "Sai. Vì thứ tự đặt `sum_range` ở cuối cùng là cú pháp sai của SUMIFS (thường bị nhầm với hàm SUMIF một điều kiện).",
            "Sai. Vì hàm SUMIF chỉ hỗ trợ duy nhất một điều kiện lọc, không thể truyền hai cặp điều kiện cùng lúc.",
            "Sai. Vì COUNTIFS chỉ đếm số lượng bản ghi thỏa mãn điều kiện chứ không cộng tổng giá trị doanh thu.",
        ],
    ),
    (
        10,
        "Tháng 5/2025, kênh Online của FPT Long Châu đạt tổng doanh thu thuần `480.000.000đ` từ `1.600` đơn hàng thành công (ngoài ra có `150` đơn bị khách hủy). Giá trị đơn hàng trung bình (AOV) đạt bao nhiêu?",
        [
            "Đạt 300.000đ bằng cách lấy 480.000.000đ chia cho đúng 1.600 đơn hàng thành công",
            "Đạt 274.286đ bằng cách lấy 480.000.000đ chia cho tổng 1.750 đơn gồm cả đơn bị hủy",
            "Đạt 331.034đ bằng cách lấy 480.000.000đ chia cho hiệu của đơn thành công trừ đơn hủy",
            "Đạt 320.000đ bằng cách lấy 480.000.000đ chia cho 1.500 đơn sau khi loại ngẫu nhiên mẫu",
        ],
        [
            "Đúng. Vì AOV được tính bằng Tổng doanh thu thuần chia cho Tổng số đơn hàng thành công: 480.000.000 / 1.600 = 300.000đ.",
            "Sai. Vì gộp cả 150 đơn đã hủy vào mẫu số sẽ làm kéo tụt AOV thực tế của các đơn hàng tạo ra doanh thu.",
            "Sai. Vì trừ thêm số đơn hủy khỏi số đơn thành công là tính trùng hai lần, làm sai lệch mẫu số thực tế.",
            "Sai. Vì loại bớt mẫu số một cách tùy tiện không tuân theo công thức chuẩn của chỉ số AOV.",
        ],
    ),
    (
        10,
        "Một nhóm thực phẩm chức năng tại FPT Long Châu đạt doanh thu thuần `600` triệu đồng, giá vốn hàng bán (COGS) là `390` triệu đồng, chi phí Marketing và vận hành là `90` triệu đồng. Tỷ suất lợi nhuận gộp (Gross Margin) là bao nhiêu?",
        [
            "Đạt 35,0% từ phép tính (600 trừ 390) chia 600 rồi nhân với 100 phần trăm",
            "Đạt 20,0% từ phép tính (600 trừ 390 trừ 90) chia 600 rồi nhân với 100 phần trăm",
            "Đạt 65,0% từ phép tính lấy giá vốn 390 chia doanh thu 600 rồi nhân với 100 phần trăm",
            "Đạt 53,8% từ phép tính lấy lợi nhuận gộp 210 chia cho giá vốn 390 rồi nhân 100 phần trăm",
        ],
        [
            "Đúng. Vì Lợi nhuận gộp = 600 - 390 = 210 triệu; Gross Margin = 210 / 600 × 100% = 35,0%.",
            "Sai. Vì 20,0% là Tỷ suất lợi nhuận ròng (Net Margin) sau khi đã trừ thêm chi phí Marketing và vận hành.",
            "Sai. Vì 65,0% là tỷ trọng giá vốn trên doanh thu (COGS Ratio), không phải tỷ suất lợi nhuận gộp.",
            "Sai. Vì chia lợi nhuận gộp cho giá vốn là tỷ lệ cộng giá (Markup), không phải tỷ suất lợi nhuận gộp trên doanh thu.",
        ],
    ),
    (
        10,
        "Chiến dịch quảng cáo ứng dụng Long Châu tháng 4 chi tiêu `75.000.000đ` Marketing, thu hút `50.000` lượt truy cập và mang về `500` khách hàng mới phát sinh đơn đầu tiên. Tỷ lệ chuyển đổi (CVR) và CAC lần lượt là bao nhiêu?",
        [
            "Tỷ lệ chuyển đổi CVR đạt 1,0% và chi phí thu hút một khách hàng mới CAC là 150.000đ",
            "Tỷ lệ chuyển đổi CVR đạt 1,5% và chi phí thu hút một khách hàng mới CAC là 1.500đ",
            "Tỷ lệ chuyển đổi CVR đạt 10,0% và chi phí thu hút một khách hàng mới CAC là 15.000đ",
            "Tỷ lệ chuyển đổi CVR đạt 0,1% và chi phí thu hút một khách hàng mới CAC là 750.000đ",
        ],
        [
            "Đúng. Vì CVR = 500 / 50.000 × 100% = 1,0% và CAC = 75.000.000 / 500 = 150.000đ mỗi khách hàng mới.",
            "Sai. Vì 1.500đ là chi phí trên mỗi lượt truy cập (CPC) chứ không phải chi phí thu hút một khách hàng mới (CAC).",
            "Sai. Vì tính sai hàng thập phân ở cả hai phép chia tỷ lệ chuyển đổi và chi phí thu hút khách hàng.",
            "Sai. Vì nhầm mẫu số khi tính cả tỷ lệ chuyển đổi lẫn chi phí thu hút khách hàng mới.",
        ],
    ),
    (
        10,
        "Doanh thu nhóm dược mỹ phẩm tại một chi nhánh FPT Long Châu tăng từ `200` triệu đồng trong Quý 1 lên `250` triệu đồng trong Quý 2. Tốc độ tăng trưởng theo quý (QoQ Growth Rate) là bao nhiêu?",
        [
            "Tăng trưởng đạt 25,0% theo công thức lấy (250 trừ 200) chia cho kỳ gốc 200 triệu",
            "Tăng trưởng đạt 20,0% theo công thức lấy (250 trừ 200) chia cho kỳ mới 250 triệu",
            "Tăng trưởng đạt 125,0% theo công thức lấy trực tiếp kỳ mới 250 chia cho kỳ gốc 200",
            "Tăng trưởng đạt 50,0% bằng cách lấy chênh lệch tuyệt đối 50 triệu đổi sang phần trăm",
        ],
        [
            "Đúng. Vì Growth Rate = (Kỳ này - Kỳ trước) / Kỳ trước × 100% = (250 - 200) / 200 × 100% = +25,0%.",
            "Sai. Vì chia cho giá trị kỳ mới (250) làm sai kỳ gốc so sánh, dẫn tới con số thấp hơn thực tế.",
            "Sai. Vì 125% là tỷ lệ đạt được so với kỳ gốc, chưa trừ đi 100% nền gốc để ra phần tăng thêm.",
            "Sai. Vì 50 triệu là mức tăng tuyệt đối tính bằng đơn vị tiền tệ, không thể gán ngang thành 50%.",
        ],
    ),
    (
        10,
        "Khi tính cột tỷ suất lợi nhuận `=F2/E2` cho 50 chi nhánh FPT Long Châu, có 2 chi nhánh mới khai trương chưa có doanh thu (`E2 = 0`) làm xuất hiện lỗi `#DIV/0!` khiến hàm `AVERAGE` cả cột bị lỗi theo. Công thức nào khắc phục chuẩn?",
        [
            "Bọc phép chia bằng hàm =IFERROR(F2/E2, 0) để thay lỗi chia cho 0 bằng giá trị 0",
            "Bọc phép chia bằng hàm =SUMIF(F2/E2, \">0\") để tự động bỏ qua mọi ô bị chia cho 0",
            "Gõ trực tiếp chữ \"Không có\" vào ô E2 để phép chia tự động bỏ qua các chi nhánh mới",
            "Xóa hoàn toàn dòng dữ liệu của hai chi nhánh mới khai trương khỏi toàn bộ tập dữ liệu",
        ],
        [
            "Đúng. Vì IFERROR bắt lỗi `#DIV/0!` khi mẫu số bằng 0 và trả về giá trị thay thế an toàn, giúp bảng báo cáo sạch lỗi.",
            "Sai. Vì SUMIF không dùng để bắt lỗi phép chia trực tiếp và sẽ báo lỗi cú pháp khi truyền biểu thức `F2/E2` làm vùng.",
            "Sai. Vì thay số 0 bằng văn bản khiến phép chia phát sinh lỗi `#VALUE!`, không xử lý được tình trạng hỏng công thức.",
            "Sai. Vì xóa bản ghi chi nhánh mới làm mất thông tin danh mục cửa hàng đang hoạt động của doanh nghiệp.",
        ],
    ),
    (
        10,
        "Trong bảng KPI bán hàng FPT Long Châu, chuyên viên muốn đếm số đơn hàng có mã đơn dạng chuỗi ở cột `A` (`A2:A500`). Hàm nào trả về đúng tổng số mã đơn không bị bỏ sót ô văn bản?",
        [
            "Dùng hàm =COUNTA(A2:A500) vì hàm này đếm tất cả các ô không rỗng gồm cả văn bản",
            "Dùng hàm =COUNT(A2:A500) vì hàm này đếm chính xác mọi mã đơn hàng có chứa chữ cái",
            "Dùng hàm =SUM(A2:A500) vì hàm này tự động chuyển mã đơn thành số lượng bản ghi đếm",
            "Dùng hàm =AVERAGE(A2:A500) vì hàm này đếm số lượng đơn hàng khi chia cho giá trị 1",
        ],
        [
            "Đúng. Vì COUNTA đếm mọi ô có dữ liệu (cả chuỗi mã đơn như `LC-001` lẫn số), tránh bị trả về 0 như hàm COUNT.",
            "Sai. Vì hàm COUNT chỉ đếm các ô có giá trị kiểu số thuần túy, sẽ trả về 0 đối với cột mã đơn dạng văn bản.",
            "Sai. Vì hàm SUM dùng để cộng tổng giá trị số học chứ không đếm số lượng dòng văn bản.",
            "Sai. Vì AVERAGE tính trung bình cộng các ô số, không thể đếm số dòng chuỗi văn bản.",
        ],
    ),

    # ==================== 15 CÂU PHÂN TÍCH (difficulty = 11) ====================
    (
        11,
        "Một thực tập sinh tại FPT Long Châu báo cáo: \"Tệp bán hàng có 14.500 dòng giao dịch và doanh thu tháng 5 là 3,2 tỷ đồng\". Vì sao nhận định này mới dừng ở mức Information chứ chưa phải Insight?",
        [
            "Vì chỉ mô tả sự kiện đã xảy ra chứ chưa chỉ ra nguyên nhân gốc rễ và hướng hành động",
            "Vì dữ liệu mới lấy trong một tháng nên chưa đủ thời gian tối thiểu một năm để tính toán",
            "Vì số liệu chưa được chuyển đổi sang đơn vị tiền tệ quốc tế để so sánh với đối thủ",
            "Vì báo cáo mới trình bày dưới dạng câu văn ngắn mà chưa gắn thêm biểu đồ 3D minh họa",
        ],
        [
            "Đúng. Vì Information chỉ trả lời \"Cái gì đang xảy ra?\", còn Insight phải giải thích nguyên nhân sâu xa và gợi mở hành động tạo giá trị.",
            "Sai. Vì vẫn có thể rút ra Insight giá trị từ dữ liệu một tháng nếu phân tích sâu theo phân khúc, khung giờ hoặc hành vi khách.",
            "Sai. Vì đơn vị tiền tệ không quyết định bản chất giữa Information và Insight trong phân tích nội địa.",
            "Sai. Vì biểu đồ 3D thuộc dạng Chart Junk gây nhiễu và không phải điều kiện biến Information thành Insight.",
        ],
    ),
    (
        11,
        "Khi chạy tính năng `Remove duplicates` trên bảng đơn hàng FPT Long Châu, một bạn chỉ tích chọn duy nhất cột `Customer_ID` thay vì `Order_ID` khiến số lượng đơn hàng giảm đột ngột từ `1.800` xuống còn `620`. Nguyên nhân gốc rễ của sai sót này là gì?",
        [
            "Một khách hàng có thể mua nhiều đơn khác nhau nên lọc theo Customer_ID đã xóa nhầm đơn thật",
            "Tính năng Remove duplicates trên Google Sheets tự động xóa toàn bộ dòng không có doanh thu",
            "Cột Customer_ID chứa chữ cái in hoa nên hệ thống hiểu nhầm toàn bộ khách hàng là một người",
            "Bảng dữ liệu thiếu dòng tổng cộng ở cuối nên hệ thống cắt bớt các dòng vượt quá 1.000 bản ghi",
        ],
        [
            "Đúng. Vì trong bảng giao dịch, khóa định danh duy nhất là `Order_ID`; lọc trùng theo `Customer_ID` xóa sạch các lần mua lặp lại hợp lệ của khách.",
            "Sai. Vì Remove duplicates chỉ so sánh giá trị giống nhau ở các cột được tích chọn, không xóa dựa trên mức doanh thu.",
            "Sai. Vì Remove duplicates phân biệt chính xác từng mã khác nhau bất kể định dạng chữ hoa hay số.",
            "Sai. Vì Google Sheets không yêu cầu dòng tổng cộng và cũng không có giới hạn xóa dữ liệu ở mốc 1.000 bản ghi.",
        ],
    ),
    (
        11,
        "Bảng bán hàng FPT Long Châu có cột `Order_Date` chứa đồng thời chuỗi `03/08/2025` (ý nghĩa 3 tháng 8 theo chuẩn Việt Nam) và `15/08/2025`. Khi tệp đang cài Locale `United States`, lỗi ngầm nguy hiểm nào xảy ra?",
        [
            "Ngày 03/08 bị hiểu nhầm thành 8 tháng 3 (kiểu ngày), còn 15/08 bị giữ nguyên dạng văn bản",
            "Cả hai ngày đều tự động chuyển thành ngày 1 tháng 1 năm 2025 và báo lỗi tràn bộ nhớ bảng",
            "Hệ thống tự động xóa toàn bộ các dòng có ngày lớn hơn 12 khỏi bảng dữ liệu mà không báo trước",
            "Cả hai ngày vẫn được hiểu chính xác là tháng 8 nhưng tự động cộng thêm 7 giờ múi giờ quốc tế",
        ],
        [
            "Đúng. Vì Locale US đọc theo `MM/DD/YYYY`: `03/08` hợp lệ nên bị hiểu sai thành ngày 8 tháng 3, còn `15/08` không có tháng 15 nên biến thành text.",
            "Sai. Vì Google Sheets không tự đặt lại về 01/01/2025 và cũng không gây lỗi tràn bộ nhớ khi khác Locale.",
            "Sai. Vì hệ thống không tự ý xóa dòng dữ liệu; nó chỉ lưu các giá trị không khớp định dạng ngày thành chuỗi văn bản.",
            "Sai. Vì Locale US hoàn toàn không tự hiểu `03/08` là tháng 8, nên sẽ làm sai lệch nghiêm trọng báo cáo theo tháng.",
        ],
    ),
    (
        11,
        "Khi dùng hàm `SUMIFS` tính doanh thu theo kênh tại ô `B2` rồi kéo công thức xuống `B3:B6`, doanh thu các kênh phía dưới bị thiếu hụt nghiêm trọng dù tên kênh khớp hoàn toàn. Nguyên nhân kỹ thuật phổ biến nhất là gì?",
        [
            "Người viết quên khóa cố định vùng bằng dấu $ khiến vùng tham chiếu bị trượt dần xuống dưới",
            "Hàm SUMIFS chỉ tính đúng cho dòng đầu tiên và không hỗ trợ thao tác kéo công thức hàng loạt",
            "Các kênh từ dòng B3 trở xuống bắt buộc phải viết bằng tiếng Anh thì hàm mới nhận điều kiện",
            "Số lượng dòng dữ liệu vượt quá 500 bản ghi nên hàm SUMIFS tự động cắt bớt phần đầu của bảng",
        ],
        [
            "Đúng. Vì dùng tham chiếu tương đối (`I2:I1000` thay vì `$I$2:$I$1000`) khiến mỗi lần kéo xuống 1 dòng, vùng tính trượt đi mất dần các dòng đầu.",
            "Sai. Vì SUMIFS hoàn toàn hỗ trợ kéo công thức hàng loạt miễn là vùng dữ liệu được khóa tham chiếu tuyệt đối hợp lý.",
            "Sai. Vì SUMIFS hỗ trợ đầy đủ chuỗi tiếng Việt có dấu chỉ cần khớp chính xác ký tự với dữ liệu nguồn.",
            "Sai. Vì hàm SUMIFS xử lý tốt hàng chục nghìn dòng dữ liệu và không tự cắt bớt phần đầu bảng.",
        ],
    ),
    (
        11,
        "Chuyên viên chạy `=SUMIF(C2:C500, \"Hà Nội\", F2:F500)` cho tập dữ liệu FPT Long Châu nhưng tổng trả về thấp hơn thực tế 18%, dù bảng không thiếu dòng nào. Kiểm tra trực quan thấy nhiều ô cột `C` vẫn hiện chữ `Hà Nội`. Nguyên nhân nào hợp lý nhất?",
        [
            "Một số ô cột C chứa khoảng trắng thừa ở cuối chuỗi như \"Hà Nội \" nên không khớp điều kiện",
            "Hàm SUMIF không cộng các giao dịch diễn ra vào ngày cuối tuần trong cùng khu vực Hà Nội",
            "Cột doanh thu F được tô màu nền vàng nên hàm SUMIF bỏ qua các ô đã đổi định dạng màu sắc",
            "Dấu ngoặc kép quanh chữ Hà Nội làm hàm chỉ cộng những đơn hàng có giá trị nhỏ hơn 1 triệu",
        ],
        [
            "Đúng. Vì khoảng trắng thừa (leading/trailing spaces) mắt thường khó thấy nhưng khiến chuỗi khác hoàn toàn với `\"Hà Nội\"`, cần chuẩn hóa bằng TRIM.",
            "Sai. Vì SUMIF chỉ xét điều kiện tại cột C và không hề quan tâm tới ngày giao dịch của đơn hàng.",
            "Sai. Vì định dạng màu nền hay phông chữ hoàn toàn không ảnh hưởng đến phép tính của hàm SUMIF.",
            "Sai. Vì dấu ngoặc kép là cú pháp chuẩn bắt buộc cho điều kiện văn bản và không đặt bất kỳ ngưỡng giá trị nào.",
        ],
    ),
    (
        11,
        "Quý 2/2025, FPT Long Châu chạy khuyến mãi giảm giá sâu 25% toàn ngành vitamin: Doanh thu tăng `22%`, số đơn hàng tăng `40%`, nhưng lợi nhuận ròng giảm `12%`. Phân tích nào giải thích chính xác nghịch lý này?",
        [
            "Chiết khấu sâu làm giảm AOV và bào mòn biên lợi nhuận mạnh hơn mức tăng của sản lượng bán",
            "Số lượng đơn hàng tăng cao hơn doanh thu chứng tỏ công thức tính doanh thu đã bị cộng sai",
            "Lợi nhuận ròng giảm vì tỷ lệ chuyển đổi CVR luôn tỷ lệ nghịch với tổng số lượng đơn hàng bán ra",
            "Kết quả này bất hợp lý về toán học vì doanh thu tăng chắc chắn phải kéo theo lợi nhuận tăng",
        ],
        [
            "Đúng. Vì tăng trưởng doanh thu chủ yếu nhờ giảm giá mạnh kéo biên lợi nhuận xuống thấp, trong khi chi phí cố định và vận hành đơn tăng theo 40% lượng đơn.",
            "Sai. Vì khi AOV giảm do giảm giá 25%, tốc độ tăng số đơn (+40%) cao hơn tốc độ tăng doanh thu (+22%) là hoàn toàn nhất quán.",
            "Sai. Vì CVR không có quy luật luôn tỷ lệ nghịch với số lượng đơn hàng; đây là tác động của cấu trúc giá và biên lợi nhuận.",
            "Sai. Vì tăng doanh thu bằng chiết khấu quá sâu hoàn toàn có thể làm giảm lợi nhuận nếu biên gộp không đủ bù chi phí.",
        ],
    ),
    (
        11,
        "Trong bảng `longchau_midterm_raw_sales.csv`, chuyên viên phát hiện 8 dòng có `Quantity = -2` và `Revenue = -450.000`. Nếu vội vàng xóa bỏ toàn bộ 8 dòng này mà không đối chiếu nghiệp vụ, rủi ro phân tích nào sẽ xảy ra?",
        [
            "Có thể xóa nhầm bản ghi hoàn trả hàng hợp lệ làm phóng đại giả tạo doanh thu thuần thực tế",
            "Hàm SUM trên cột doanh thu sẽ lập tức trả về lỗi #NAME? vì thiếu các số âm cân bằng bảng",
            "Tệp Google Sheets sẽ tự động khóa quyền chỉnh sửa và hủy toàn bộ công thức ở các tab khác",
            "Tỷ lệ chuyển đổi CVR sẽ tự động tăng gấp đôi do hệ thống chia tổng đơn hàng cho số dòng âm",
        ],
        [
            "Đúng. Vì số lượng và doanh thu âm trong dữ liệu POS bán lẻ thường đại diện cho giao dịch trả hàng/hoàn tiền; xóa mù quáng sẽ làm doanh thu thuần bị thổi phồng.",
            "Sai. Vì hàm SUM vẫn hoạt động bình thường với toàn số dương và không phát sinh lỗi `#NAME?`.",
            "Sai. Vì việc xóa dòng dữ liệu không kích hoạt cơ chế khóa trang tính hay phá hủy công thức ở tab độc lập.",
            "Sai. Vì xóa 8 dòng không tự động làm CVR tăng gấp đôi theo bất kỳ cơ chế chia số dòng âm nào.",
        ],
    ),
    (
        11,
        "So sánh hai chiến dịch thu hút khách hàng mới của FPT Long Châu: Chiến dịch A có `CAC = 80.000đ` với `AOV = 180.000đ` (biên gộp 25%); Chiến dịch B có `CAC = 140.000đ` với `AOV = 650.000đ` (biên gộp 35%). Đánh giá hiệu quả ngắn hạn trên đơn đầu tiên nào là chuẩn xác?",
        [
            "Chiến dịch B hiệu quả hơn vì lợi nhuận gộp đơn đầu 227.500đ vượt xa CAC, còn A đang lỗ",
            "Chiến dịch A hiệu quả hơn vì chi phí CAC 80.000đ thấp hơn nhiều so với mức 140.000đ của B",
            "Hai chiến dịch hòa vốn ngang nhau vì cả hai đều có giá trị AOV lớn hơn chi phí CAC bỏ ra",
            "Chiến dịch A tối ưu hơn vì luôn cần ưu tiên giảm tuyệt đối chi phí Marketing xuống mức thấp nhất",
        ],
        [
            "Đúng. Vì Chiến dịch B tạo lợi nhuận gộp 650.000 × 35% = 227.500đ > CAC 140.000đ (lãi +87.500đ), còn A chỉ tạo 180.000 × 25% = 45.000đ < CAC 80.000đ (lỗ -35.000đ).",
            "Sai. Vì chỉ nhìn CAC thấp mà bỏ qua AOV và biên lợi nhuận gộp sẽ dẫn đến đánh giá sai hiệu quả sinh lời thực tế.",
            "Sai. Vì phải so sánh CAC với lợi nhuận gộp thu về chứ không so sánh trực tiếp với doanh thu AOV chưa trừ giá vốn.",
            "Sai. Vì cắt giảm chi phí Marketing tuyệt đối nhưng kéo về đơn hàng biên gộp thấp vẫn gây lỗ cho doanh nghiệp.",
        ],
    ),
    (
        11,
        "Khi kiểm tra cột `Order_ID` có 2 dòng hoàn toàn giống nhau từng cột (`LC-9021`, cùng ngày, cùng khách, cùng số tiền `420.000đ`), nhưng lại có 2 dòng khác cùng mã `LC-9022` có hai sản phẩm khác nhau (`Vitamin C` và `Omega 3`). Bạn nên xử lý trùng lặp như thế nào?",
        [
            "Chỉ xóa dòng trùng hoàn toàn ở mọi cột đối với LC-9021, giữ lại hai dòng sản phẩm của LC-9022",
            "Xóa trùng theo duy nhất cột Order_ID cho toàn bảng để mỗi mã đơn chỉ còn tối đa đúng một dòng",
            "Giữ nguyên cả hai cặp dòng không xóa gì để bảo toàn toàn bộ số bản ghi gốc của hệ thống POS",
            "Gộp hai dòng của LC-9022 bằng lệnh Merge cells để tổng hợp hai sản phẩm vào chung một ô",
        ],
        [
            "Đúng. Vì `LC-9021` là trùng bản ghi toàn phần do lỗi xuất dữ liệu, còn `LC-9022` là một đơn hàng chứa nhiều dòng chi tiết sản phẩm (Order Line Items) hợp lệ.",
            "Sai. Vì xóa trùng chỉ theo cột `Order_ID` sẽ làm mất mất một sản phẩm hợp lệ và hụt doanh thu của đơn `LC-9022`.",
            "Sai. Vì giữ nguyên bản ghi trùng toàn phần `LC-9021` sẽ cộng đúp doanh thu `420.000đ` gây sai lệch báo cáo.",
            "Sai. Vì Merge cells phá vỡ chuẩn bảng dữ liệu phân tích và làm hỏng mọi công thức tổng hợp sau đó.",
        ],
    ),
    (
        11,
        "Một bảng dữ liệu nhân sự - bán hàng FPT Long Châu có 3 ô trống ở cột `Discount` (Chiết khấu) và 5 ô trống ở cột `Region` (Khu vực). Vì sao KHÔNG được áp dụng cùng một cách điền số `0` cho cả hai cột này?",
        [
            "Cột Discount trống có thể hiểu là chiết khấu 0đ sau khi kiểm chứng, còn Region là dữ liệu phân loại",
            "Cột Region chỉ chấp nhận ký tự chữ in hoa nên Google Sheets cấm tuyệt đối việc gõ số 0 vào ô",
            "Điền số 0 vào cột Discount sẽ làm tăng giả tạo tổng doanh thu thuần lên gấp đôi mức thực tế",
            "Mọi ô trống trong tập dữ liệu đều bắt buộc phải xóa cả dòng chứ không bao giờ được điền giá trị",
        ],
        [
            "Đúng. Vì mỗi trường dữ liệu có bản chất khác nhau: số `0` có nghĩa định lượng với chiết khấu (không giảm giá), nhưng vô nghĩa với trường phân loại khu vực (cần đối chiếu mã cửa hàng hoặc gắn `Chưa xác định`).",
            "Sai. Vì Google Sheets không cấm nhập số 0 vào cột văn bản, vấn đề nằm ở sai bản chất ngữ nghĩa dữ liệu.",
            "Sai. Vì chiết khấu bằng 0 nghĩa là không giảm giá, hoàn toàn không tự nhân đôi doanh thu thuần.",
            "Sai. Vì xóa dòng tùy tiện khi chỉ thiếu một trường phụ như chiết khấu hoặc khu vực có thể làm mất dữ liệu doanh thu quan trọng.",
        ],
    ),
    (
        11,
        "Trong công thức `=SUMIFS(G2:G100, C2:C95, \"Miền Nam\", D2:D100, \"Hoàn thành\")` trên Google Sheets, hệ thống lập tức trả về lỗi `#VALUE!`. Nguyên nhân trực tiếp gây ra lỗi này là gì?",
        [
            "Kích thước số dòng giữa vùng điều kiện C2:C95 không khớp với vùng tổng G2:G100 và D2:D100",
            "Tên khu vực Miền Nam có dấu tiếng Việt nên công thức SUMIFS không thể so sánh chuỗi ký tự",
            "Vùng tổng G2:G100 đứng ở vị trí đầu tiên là sai thứ tự tham số chuẩn của hàm SUMIFS",
            "Số lượng điều kiện trong công thức ít hơn 3 tiêu chí nên hàm không kích hoạt được phép cộng",
        ],
        [
            "Đúng. Vì hàm SUMIFS yêu cầu tất cả các vùng (`sum_range` và mọi `criteria_range`) phải có kích thước số dòng bằng nhau tuyệt đối; `C2:C95` lệch 5 dòng nên báo `#VALUE!`.",
            "Sai. Vì Google Sheets hỗ trợ đầy đủ tiếng Việt có dấu trong chuỗi điều kiện của SUMIFS.",
            "Sai. Vì đặt `sum_range` (`G2:G100`) ở vị trí đầu tiên hoàn toàn đúng cú pháp chuẩn của SUMIFS.",
            "Sai. Vì SUMIFS hoạt động từ 1 điều kiện trở lên, không yêu cầu tối thiểu 3 tiêu chí.",
        ],
    ),
    (
        11,
        "Ban lãnh đạo FPT Long Châu muốn phân biệt rõ đâu là `Metric` theo dõi vận hành và đâu là `KPI` cốt lõi của quý. Dấu hiệu nào giúp phân tách chính xác một KPI ra khỏi tập hợp các Metric thông thường?",
        [
            "KPI gắn trực tiếp với mục tiêu chiến lược trọng tâm và đi kèm ngưỡng đích đo lường cụ thể",
            "KPI luôn phải là chỉ số tính bằng đơn vị tiền tệ lớn hơn 1 tỷ đồng mới được xếp hạng",
            "KPI chỉ xuất hiện trong báo cáo tài chính cuối năm, còn Metric chỉ dùng cho báo cáo ngày",
            "KPI bắt buộc được tính bằng Pivot Table còn Metric thông thường chỉ tính bằng phép cộng",
        ],
        [
            "Đúng. Vì mọi KPI đều là Metric, nhưng KPI là tập con trọng yếu nhất gắn chặt với mục tiêu chiến lược và có Target (ngưỡng mục tiêu) rõ ràng để đánh giá đạt/không đạt.",
            "Sai. Vì nhiều KPI cực kỳ quan trọng đo bằng tỷ lệ phần trăm như CVR, Tỷ suất lợi nhuận gộp hay Tỷ lệ giữ chân khách hàng.",
            "Sai. Vì KPI có thể theo dõi theo tuần, tháng, quý tùy nhịp điều hành, không chỉ riêng báo cáo cuối năm.",
            "Sai. Vì công cụ tính toán không phải tiêu chí phân biệt giữa Metric và KPI.",
        ],
    ),
    (
        11,
        "Khi sử dụng lệnh `Data → Split text to columns` trên cột `A` (chứa chuỗi `Thuốc kê đơn - Kháng sinh`) mà cột `B` liền kề đang chứa dữ liệu `Doanh thu`, hậu quả kỹ thuật nào sẽ xảy ra nếu không chèn cột trống trước?",
        [
            "Phần chuỗi tách ra ở mảnh thứ hai sẽ ghi đè trực tiếp và làm mất dữ liệu đang có ở cột B",
            "Google Sheets tự động chèn thêm cột trống bên phải cột A để bảo vệ nguyên vẹn dữ liệu cột B",
            "Lệnh tách cột bị vô hiệu hóa hoàn toàn và tự động chuyển chuỗi sang định dạng ngày tháng",
            "Phần chuỗi tách ra sẽ được đẩy xuống các dòng trống ở tận cuối bảng sau dòng cuối cùng",
        ],
        [
            "Đúng. Vì Split text to columns đổ các phần tách sang các cột liền kề bên phải và ghi đè lên nội dung đang có nếu không chèn cột trống trước.",
            "Sai. Vì công cụ này không tự chèn thêm cột trống để bảo vệ dữ liệu bên phải.",
            "Sai. Vì công cụ vẫn thực thi bình thường và không chuyển đổi chuỗi văn bản sang kiểu ngày tháng.",
            "Sai. Vì tách cột luôn phân bổ theo chiều ngang sang các cột bên phải, không bao giờ đẩy xuống dưới dòng cuối.",
        ],
    ),
    (
        11,
        "Chuyên viên tính tốc độ tăng trưởng doanh thu tháng 5 so với tháng 4 của 4 nhóm hàng. Nhóm Thiết bị y tế có doanh thu tháng 4 là `10` triệu và tháng 5 là `25` triệu (`+150%`); Nhóm Thuốc kê đơn tăng từ `800` triệu lên `920` triệu (`+15%`). Kết luận vội vàng nào dễ mắc sai lầm nhất?",
        [
            "Kết luận Thiết bị y tế đóng góp doanh thu tăng thêm lớn hơn Thuốc kê đơn chỉ vì % cao hơn",
            "Ghi nhận Thiết bị y tế tăng trưởng tương đối nhanh nhưng quy mô đóng góp tiền mặt còn nhỏ",
            "Báo cáo song song cả mức tăng tuyệt đối bằng tiền và tỷ lệ phần trăm tăng trưởng cho từng nhóm",
            "Kiểm tra thêm biến động giá vốn và số đơn hàng để giải thích nguyên nhân tăng của cả hai nhóm",
        ],
        [
            "Đúng. Vì Thiết bị y tế chỉ tăng thêm +15 triệu trên nền nhỏ, trong khi Thuốc kê đơn mang về thêm +120 triệu (gấp 8 lần); chỉ nhìn % mà bỏ qua nền gốc là bẫy phân tích điển hình.",
            "Sai. Vì đây là cách đánh giá cân bằng, nhìn nhận đúng cả tốc độ tương đối lẫn quy mô tuyệt đối.",
            "Sai. Vì trình bày song song số tuyệt đối và % tăng trưởng là chuẩn mực giúp tránh hiểu lầm về quy mô.",
            "Sai. Vì kiểm tra thêm cơ cấu đơn hàng và giá vốn là bước phân tích sâu rất cần thiết.",
        ],
    ),
    (
        11,
        "Trong bảng `longchau_midterm_raw_sales.csv`, cột `Channel` có 4 giá trị `Web`, `App`, `Offline`, `Telesale`. Khi viết công thức tính tổng doanh thu của riêng 2 kênh Online (`Web` và `App`), vì sao công thức `=SUMIFS(F2:F500, D2:D500, \"Web\", D2:D500, \"App\")` luôn trả về `0`?",
        [
            "Vì SUMIFS áp dụng phép VÀ nên không có dòng đơn hàng nào đồng thời vừa là Web vừa là App",
            "Vì Google Sheets cấm tuyệt đối việc gọi lại cùng một cột điều kiện hai lần trong mọi hàm",
            "Vì kênh Web và App phải được ghép lại bằng dấu gạch ngang trong cột D trước khi chạy hàm",
            "Vì hàm SUMIFS chỉ hỗ trợ tính tổng cho kênh bán hàng truyền thống Offline mà không tính Online",
        ],
        [
            "Đúng. Vì nhiều điều kiện trong một hàm SUMIFS hoạt động theo logic AND (đồng thời thỏa mãn); để tính điều kiện OR (`Web` hoặc `App`) phải cộng hai hàm SUMIF/SUMIFS riêng biệt.",
            "Sai. Vì vẫn có thể gọi cùng một cột hai lần khi lọc khoảng số hoặc khoảng ngày (ví dụ `>=01/05` và `<=31/05`).",
            "Sai. Vì không nên gộp hai kênh khác nhau vào cùng một chuỗi trong cột dữ liệu chuẩn chỉ để né công thức.",
            "Sai. Vì hàm SUMIFS xử lý bình đẳng mọi giá trị văn bản và không phân biệt loại kênh kinh doanh.",
        ],
    ),

    # ==================== 12 CÂU SÁNG TẠO (difficulty = 6) ====================
    (
        6,
        "Bạn được giao xây dựng tệp kiểm tra giữa kỳ phân tích doanh thu quý 1 của FPT Long Châu trên Google Sheets cho phòng Kinh doanh tái sử dụng hàng tháng. Kiến trúc phân tầng các tab nào là tối ưu và chuyên nghiệp nhất?",
        [
            "Tách 4 tab độc lập: 01_Raw_Data, 02_Clean_Data, 03_KPI_Summary và 04_Executive_Report",
            "Gộp dữ liệu thô, cột công thức nháp và bảng KPI vào chung một tab duy nhất để khỏi chuyển trang",
            "Tạo riêng 30 tab tương ứng với 30 ngày trong tháng rồi nhập tay lại tổng doanh thu vào tab cuối",
            "Chỉ lưu duy nhất tab kết quả cuối cùng và xóa sạch dữ liệu thô sau mỗi lần tính xong để nhẹ tệp",
        ],
        [
            "Đúng. Vì kiến trúc 4 tầng tách bạch dữ liệu gốc, dữ liệu sạch, lớp tính toán KPI và lớp trình bày giúp minh bạch, dễ kiểm toán và tái sử dụng định kỳ.",
            "Sai. Vì dồn tất cả vào một tab làm bảng tính rối rắm, dễ sửa nhầm dữ liệu thô và khó mở rộng khi dữ liệu mới đổ về.",
            "Sai. Vì chia lẻ theo 30 tab ngày khiến việc tổng hợp công thức xuyên tháng trở nên phức tạp và cực kỳ dễ sót vùng dữ liệu.",
            "Sai. Vì xóa dữ liệu thô làm mất hoàn toàn khả năng truy vết và kiểm tra khi ban lãnh đạo cần đối chiếu số liệu gốc.",
        ],
    ),
    (
        6,
        "Dữ liệu đơn hàng FPT Long Châu có cột `Order_Date_Raw` bị trộn 2 định dạng chuỗi `2025/05/19` và `19-05-2025`. Giải pháp nào thiết kế quy trình chuẩn hóa toàn bộ cột về ngày chuẩn một cách an toàn và ít rủi ro nhất?",
        [
            "Kiểm tra mẫu định dạng, tách năm-tháng-ngày theo từng nhóm rồi tái tạo ngày chuẩn bằng hàm DATE",
            "Chọn cả cột rồi bấm đổi định dạng hiển thị sang dd/mm/yyyy để hệ thống tự hiểu đúng toàn bộ ngày",
            "Xóa toàn bộ các dòng có dấu gạch ngang và chỉ giữ lại các dòng có dấu gạch chéo để tính mẫu",
            "Dùng Find and Replace đổi dấu gạch ngang thành dấu gạch chéo rồi tin chắc mọi ngày đều đúng",
        ],
        [
            "Đúng. Vì tái tạo ngày bằng hàm `DATE(năm, tháng, ngày)` dựa trên cấu trúc từng định dạng đảm bảo 100% giá trị thành ngày chuẩn không phụ thuộc Locale.",
            "Sai. Vì đổi định dạng hiển thị không thể chuyển đổi chuỗi văn bản sang kiểu ngày số học và không sửa được ngày bị đảo tháng.",
            "Sai. Vì xóa bỏ một nhóm định dạng sẽ làm mất một phần lớn dữ liệu giao dịch thực tế của doanh nghiệp.",
            "Sai. Vì đổi dấu `-` thành `/` vẫn giữ nguyên thứ tự `DD/MM/YYYY` trái ngược `YYYY/MM/DD`, khiến hệ thống hiểu sai hoặc giữ nguyên dạng text.",
        ],
    ),
    (
        6,
        "Giám đốc chuỗi FPT Long Châu yêu cầu một quy trình kiểm soát đầu vào để giảm tỷ lệ lỗi nhập liệu tại 120 nhà thuốc ngay từ khâu thu thập trên Google Sheets. Tổ hợp giải pháp phòng ngừa nào hiệu quả nhất?",
        [
            "Chuẩn hóa bảng mẫu 1 dòng Header, gắn Data Validation Dropdown cho cột danh mục và kiểm soát kiểu số",
            "Gửi tệp trắng cho 120 nhà thuốc tự thiết kế cột riêng rồi cuối tháng cử nhóm dữ liệu đi sửa thủ công",
            "Yêu cầu các nhà thuốc xuất báo cáo sang tệp ảnh chụp màn hình rồi gửi qua nhóm chat để tránh bị sửa",
            "Khóa toàn bộ trang tính không cho bất kỳ ai nhập liệu và chỉ ước lượng doanh thu dựa trên tháng trước",
        ],
        [
            "Đúng. Vì thiết kế mẫu chuẩn hóa kết hợp Data Validation (Dropdown, Greater than 0, Is valid date) chặn triệt để lỗi nhập liệu ngay tại đầu nguồn.",
            "Sai. Vì để 120 cửa hàng tự thiết kế cấu trúc bảng sẽ tạo ra 120 định dạng không đồng nhất, tốn chi phí làm sạch khổng lồ.",
            "Sai. Vì gửi ảnh chụp màn hình biến dữ liệu có cấu trúc thành phi cấu trúc, không thể tổng hợp hay tính công thức tự động.",
            "Sai. Vì ước lượng dựa trên tháng trước thay cho dữ liệu thực tế sẽ làm sai lệch toàn bộ quyết định tồn kho và kinh doanh.",
        ],
    ),
    (
        6,
        "Khi thiết kế bảng tổng hợp chỉ số cho 3 phòng ban Sales, Finance và Marketing của FPT Long Châu từ cùng một bảng dữ liệu sạch, cách tổ chức nhóm chỉ số nào giúp ban giám đốc đọc nhanh mối liên kết kinh doanh nhất?",
        [
            "Nhóm theo chuỗi giá trị: Marketing (Traffic, CVR, CAC) đến Sales (Orders, AOV, Revenue) rồi Finance (Margin)",
            "Sắp xếp ngẫu nhiên toàn bộ 18 chỉ số theo thứ tự bảng chữ cái A đến Z trong một danh sách kéo dài",
            "Chỉ giữ lại duy nhất một chỉ số Tổng doanh thu chung cho cả ba phòng ban để bảng thật ngắn gọn",
            "Đưa toàn bộ dữ liệu giao dịch từng đơn hàng kèm 15 cột phụ lên trang báo cáo tổng hợp cho giám đốc",
        ],
        [
            "Đúng. Vì sắp xếp theo phễu tạo giá trị từ thu hút khách hàng → chuyển đổi bán hàng → hiệu quả lợi nhuận tài chính giúp nhìn rõ nguyên nhân - kết quả giữa các bộ phận.",
            "Sai. Vì xếp theo bảng chữ cái làm đứt gãy mạch logic kinh doanh, khiến người đọc khó liên kết giữa chi phí Marketing và lợi nhuận cuối cùng.",
            "Sai. Vì chỉ nhìn tổng doanh thu sẽ che khuất rủi ro chi phí CAC tăng vọt hoặc biên lợi nhuận bị âm.",
            "Sai. Vì đưa hàng nghìn dòng giao dịch thô lên trang báo cáo điều hành gây quá tải thông tin, đi ngược mục tiêu tổng hợp KPI.",
        ],
    ),
    (
        6,
        "Kết quả giữa kỳ cho thấy kênh App của FPT Long Châu có CVR thấp (`0,6%` so với mức chuẩn `1,8%` của Web) nhưng AOV lại cao hơn Web `35%`, đặc biệt ở nhóm khách mua định kỳ thuốc mãn tính. Đề xuất ưu tiên nào tối ưu hóa tăng trưởng bền vững nhất?",
        [
            "Tối ưu trải nghiệm giỏ hàng và quy trình thanh toán trên App để nâng CVR, tận dụng sẵn lợi thế AOV cao",
            "Giảm ngay 40% giá bán toàn bộ thuốc trên App để hạ AOV xuống ngang bằng với kênh Web hiện tại",
            "Ngừng hoàn toàn kênh App và dồn toàn bộ ngân sách sang duy trì kênh bán trực tiếp tại nhà thuốc",
            "Tăng gấp ba lần ngân sách chạy quảng cáo kéo Traffic vào App trước khi sửa lỗi rớt chuyển đổi",
        ],
        [
            "Đúng. Vì App đã có lợi thế AOV cao và nhóm khách trung thành rõ nét; khơi thông nút thắt chuyển đổi (CVR) sẽ nhân mạnh doanh thu và lợi nhuận mà không cần đốt thêm chi phí quảng cáo.",
            "Sai. Vì chủ động kéo giảm AOV bằng giảm giá sâu sẽ phá hủy điểm mạnh biên lợi nhuận của kênh App.",
            "Sai. Vì đóng kênh có AOV cao hơn 35% và gắn với nhu cầu mua lặp lại thuốc mãn tính là quyết định đánh mất động lực tăng trưởng.",
            "Sai. Vì đổ thêm ngân sách quảng cáo vào phễu đang rò rỉ chuyển đổi (CVR 0,6%) sẽ đẩy chi phí CAC tăng vọt gây lãng phí.",
        ],
    ),
    (
        6,
        "Bạn cần thiết kế một cột kiểm tra tự động `Data_Audit_Flag` trên tab `02_Clean_Data` của FPT Long Châu để cảnh báo ngay nếu một dòng có `Order_Status = \"Hoàn thành\"` nhưng `Quantity <= 0` hoặc `Revenue <= 0`. Thiết kế công thức nào chặt chẽ nhất?",
        [
            "Dùng =IF(AND(G2=\"Hoàn thành\", OR(E2<=0, I2<=0)), \"LỖI_LOGIC\", \"HỢP_LỆ\") cho từng dòng",
            "Dùng =IF(OR(G2=\"Hoàn thành\", E2<=0, I2<=0), \"LỖI_LOGIC\", \"HỢP_LỆ\") cho toàn bộ các dòng",
            "Dùng =SUMIF(G2:G100, \"Hoàn thành\", I2:I100) để tự động gắn cờ lỗi logic vào cột kiểm tra",
            "Dùng =IF(G2=\"Hoàn thành\", \"HỢP_LỆ\", \"LỖI_LOGIC\") để bỏ qua mọi đơn hàng không hoàn thành",
        ],
        [
            "Đúng. Vì kết hợp `AND` (trạng thái Hoàn thành) với `OR` (số lượng <= 0 hoặc doanh thu <= 0) bắt chính xác mọi mâu thuẫn logic mà không gắn nhầm đơn hủy hợp lệ.",
            "Sai. Vì dùng `OR` cho cả trạng thái Hoàn thành sẽ khiến 100% đơn hoàn thành hợp lệ cũng bị gắn cờ `LỖI_LOGIC`.",
            "Sai. Vì SUMIF trả về một con số tổng doanh thu chung chứ không tạo cờ phân loại kiểm tra theo từng bản ghi.",
            "Sai. Vì công thức này không hề kiểm tra số lượng hay doanh thu âm, đồng thời gắn lỗi nhầm cho các đơn đang giao hoặc đã hủy bình thường.",
        ],
    ),
    (
        6,
        "Khi bàn giao tệp làm sạch dữ liệu giữa kỳ FPT Long Châu cho đồng nghiệp kiểm toán chéo, bạn nên bổ sung bảng tài liệu nhỏ nào ngay trong trang tính để chứng minh tính minh bạch của quá trình làm sạch?",
        [
            "Lập bảng Nhật ký Làm sạch ghi rõ số dòng gốc, số dòng lỗi đã xử lý theo từng loại và quy tắc áp dụng",
            "Chụp ảnh màn hình toàn bộ 2.000 dòng đã xóa rồi dán đè lên các cột trống phía bên phải bảng sạch",
            "Đổi màu ngẫu nhiên từng ô đã sửa mà không cần ghi chú lý do để đồng nghiệp tự đoán công thức",
            "Xóa toàn bộ công thức chuẩn hóa và ẩn tab 01_Raw_Data để đồng nghiệp chỉ nhìn thấy bảng kết quả",
        ],
        [
            "Đúng. Vì Nhật ký Làm sạch (Data Cleaning Log) minh bạch hóa số lượng bản ghi trước/sau, quy tắc xử lý lỗi và giúp đối chiếu kiểm toán nhanh chóng, tin cậy.",
            "Sai. Vì dán hàng loạt ảnh chụp vào bảng tính gây nặng tệp và không thể kiểm chứng bằng công thức đối chiếu.",
            "Sai. Vì đổi màu không có chú giải quy tắc tạo ra sự mơ hồ và không đáp ứng tiêu chuẩn tài liệu hóa dữ liệu.",
            "Sai. Vì che giấu dữ liệu gốc đi ngược nguyên tắc minh bạch và tái lập trong phân tích dữ liệu chuyên nghiệp.",
        ],
    ),
    (
        6,
        "Một chi nhánh FPT Long Châu đạt tăng trưởng doanh thu `+18%` nhưng số lượng khách hàng mới giảm `-10%`. Để xây dựng kế hoạch phân tích tiếp theo nhằm đánh giá tính bền vững, bạn cần đề xuất tách sâu bộ chỉ số nào?",
        [
            "Tách doanh thu theo khách hàng mới và khách hàng quay lại, đối chiếu cùng tần suất mua và AOV",
            "Chỉ tiếp tục theo dõi duy nhất tổng doanh thu tháng vì mức tăng 18% đã chứng minh mọi mặt đều tốt",
            "Đổi công thức tính doanh thu sang cộng gộp cả đơn hủy để bù đắp lại mức giảm số khách hàng mới",
            "Xóa nhóm khách hàng cũ khỏi bảng phân tích để tập trung xem xét duy nhất các giao dịch dưới 50.000đ",
        ],
        [
            "Đúng. Vì doanh thu tăng khi khách mới giảm cho thấy động lực đang đến từ khách cũ tăng AOV hoặc tần suất; tách nhóm giúp đánh giá rủi ro cạn nguồn khách tương lai.",
            "Sai. Vì bỏ qua tín hiệu sụt giảm khách mới -10% có thể khiến doanh thu lao dốc ở các quý sau khi tệp khách cũ bão hòa.",
            "Sai. Vì cộng đơn hủy vào doanh thu là hành vi bóp méo số liệu tài chính nghiêm trọng.",
            "Sai. Vì loại bỏ khách hàng cũ sẽ làm mất đúng nhóm đang gánh doanh thu chính của chi nhánh.",
        ],
    ),
    (
        6,
        "Phòng Marketing FPT Long Châu muốn so sánh công bằng hiệu quả giữa 4 kênh quảng cáo có ngân sách chênh lệch lớn (từ `15` triệu đến `250` triệu đồng). Bộ tiêu chí đánh giá chuẩn hóa nào bạn nên thiết kế để ra quyết định phân bổ ngân sách?",
        [
            "Kết hợp các chỉ số tỷ lệ như CVR, CAC và ROAS/Lợi nhuận gộp trên chi phí quảng cáo kèm quy mô đơn",
            "Chỉ xếp hạng theo tổng số lượt truy cập Traffic để dồn toàn bộ ngân sách vào kênh nhiều lượt xem nhất",
            "Chỉ xếp hạng theo tổng doanh thu tuyệt đối mà không chia cho mức ngân sách quảng cáo đã chi của kênh",
            "Chọn kênh có tổng chi phí quảng cáo thấp nhất để đảm bảo tiết kiệm tối đa ngân sách cho doanh nghiệp",
        ],
        [
            "Đúng. Vì các chỉ số tỷ lệ hiệu suất (CVR, CAC, ROAS/Gross Profit per Ad Spend) chuẩn hóa sự chênh lệch ngân sách, kết hợp quy mô đơn giúp phân bổ vốn chính xác.",
            "Sai. Vì lượt truy cập cao nhưng không chuyển đổi thành đơn hàng (Traffic rác) sẽ gây lãng phí vô ích.",
            "Sai. Vì kênh chi 250 triệu chắc chắn dễ tạo doanh thu tuyệt đối cao hơn kênh chi 15 triệu dù hiệu suất trên từng đồng vốn có thể kém hơn.",
            "Sai. Vì kênh chi thấp nhất có thể quy mô quá nhỏ hoặc CAC cao, không tối ưu tổng lợi nhuận cho doanh nghiệp.",
        ],
    ),
    (
        6,
        "Trong tình huống dữ liệu tên sản phẩm FPT Long Châu xuất hiện 12 biến thể viết tắt khác nhau (`Vit C 500mg`, `Vitamin C 500`, `VTM C 500mg`...), giải pháp hệ thống nào giúp chuẩn hóa lâu dài mà không phải chạy `Find and Replace` thủ công mỗi tuần?",
        [
            "Xây dựng bảng ánh xạ chuẩn (Mapping Table) kết hợp hàm tra cứu và gắn mã SKU chuẩn định danh",
            "Mỗi tuần mở lại hộp thoại Find and Replace gõ tay lần lượt 12 cặp từ khóa trên từng trang tính mới",
            "Đổi toàn bộ 12 biến thể thành một nhãn chung là Khác để rút ngắn thời gian làm sạch hàng tuần",
            "Xóa bớt cột tên sản phẩm khỏi báo cáo bán hàng và chỉ giữ lại cột tổng số tiền của từng hóa đơn",
        ],
        [
            "Đúng. Vì bảng ánh xạ chuẩn kết hợp mã SKU duy nhất giúp tự động hóa chuẩn hóa dữ liệu lặp lại, dễ bảo trì khi có biến thể mới phát sinh.",
            "Sai. Vì thao tác thủ công 12 lần mỗi tuần tốn thời gian, dễ bỏ sót biến thể mới và khó kiểm soát chất lượng.",
            "Sai. Vì gom tất cả vào nhóm Khác làm mất hoàn toàn khả năng phân tích hiệu quả kinh doanh theo từng sản phẩm.",
            "Sai. Vì bỏ cột tên sản phẩm khiến doanh nghiệp không thể biết mặt hàng nào bán chạy hay tồn kho cao.",
        ],
    ),
    (
        6,
        "Để tối ưu quy trình 4 bước phân tích dữ liệu (Đặt câu hỏi → Thu thập & Làm sạch → Phân tích & Tính chỉ số → Trình bày & Đề xuất) cho bài kiểm tra giữa kỳ 90 phút, cách phân bổ tư duy nào tránh lãng phí thời gian nhất?",
        [
            "Xác định rõ 3 câu hỏi kinh doanh và danh sách KPI cần trả lời trước khi bắt tay vào làm sạch cột dữ liệu",
            "Dành 70 phút trang trí màu sắc bảng dữ liệu thô rồi mới đọc yêu cầu để xem cần tính chỉ số kinh doanh gì",
            "Tính hàng loạt mọi công thức có thể nghĩ ra trên mọi cột trước rồi cuối giờ mới chọn đại vài số viết nhận xét",
            "Bỏ qua hoàn toàn bước làm sạch dữ liệu để có trọn 90 phút vẽ thật nhiều biểu đồ từ trang 01_Raw_Data",
        ],
        [
            "Đúng. Vì bắt đầu từ câu hỏi kinh doanh rõ ràng giúp tập trung làm sạch đúng các trường cốt lõi, chọn đúng KPI cần thiết và ra đề xuất trúng đích trong thời gian giới hạn.",
            "Sai. Vì trang trí bảng thô trước khi hiểu mục tiêu không tạo giá trị phân tích và làm cạn thời gian cho các bước trọng tâm.",
            "Sai. Vì tính toán dàn trải không định hướng dẫn đến quá tải số liệu thừa nhưng lại thiếu bằng chứng cho bài toán chính.",
            "Sai. Vì bỏ qua làm sạch dữ liệu vi phạm nguyên tắc Garbage In - Garbage Out, khiến mọi biểu đồ phía sau đều vô giá trị.",
        ],
    ),
    (
        6,
        "Khi tổng hợp dữ liệu bán hàng FPT Long Châu từ 3 miền (Bắc, Trung, Nam), miền Bắc lưu doanh thu theo đơn vị `Nghìn đồng` (ví dụ `450`), trong khi miền Trung và Nam lưu theo `Đồng` (ví dụ `450000`). Quy trình xử lý nào đảm bảo chuẩn hóa nhất quán trước khi tính KPI toàn quốc?",
        [
            "Tạo cột quy đổi thống nhất về đơn vị Đồng bằng công thức nhân 1.000 riêng cho bản ghi miền Bắc rồi kiểm chứng AOV",
            "Cộng trực tiếp toàn bộ cột doanh thu cả ba miền lại với nhau rồi chia trung bình để làm mượt chênh lệch",
            "Loại bỏ toàn bộ dữ liệu miền Bắc khỏi báo cáo toàn quốc vì khác đơn vị tính với hai miền còn lại",
            "Định dạng lại cột miền Bắc bằng cách thêm ba chữ số 0 vào chuỗi hiển thị Custom Number Format",
        ],
        [
            "Đúng. Vì quy đổi giá trị thực về cùng một đơn vị đo (Đồng) theo điều kiện vùng rồi kiểm chứng lại biên độ AOV đảm bảo tổng hợp chính xác toàn quốc.",
            "Sai. Vì cộng lẫn lộn nghìn đồng với đồng làm doanh thu miền Bắc bị nhỏ đi 1.000 lần, phá hỏng toàn bộ KPI quốc gia.",
            "Sai. Vì loại bỏ cả một khu vực kinh doanh trọng điểm khiến báo cáo toàn quốc thiếu hụt và sai lệch nghiêm trọng.",
            "Sai. Vì Custom Number Format chỉ thay đổi cách hiển thị bên ngoài, giá trị số thực bên trong ô vẫn là 450 nên hàm SUM vẫn tính sai.",
        ],
    ),
]

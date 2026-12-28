# -*- coding: utf-8 -*-
"""
Session 04 - Làm sạch dữ liệu nâng cao
- DA101_S04_L01_Quiz.xlsx (5 câu)
- DA101_S04_L02_Quiz.xlsx (5 câu)
- DA101_S04_L03_Quiz.xlsx (5 câu)
- DA101_S04_Exit_Quiz.xlsx (45 câu: 18x10, 15x11, 12x6)
"""

from quiz_engine import build_lesson_quiz, build_exit_quiz

S04_DIR = r"Session 04 - Làm sạch dữ liệu nâng cao\Quiz"

S04_L01 = [
    # Q1 - Thông hiểu
    (
        "Trong Google Sheets, một ngày hợp lệ như `15/03/2025` thực chất được lưu trữ bên trong dưới dạng số thứ tự (serial number) để có thể tính toán. Bộ ba hàm nào dùng để trích xuất lần lượt ngày, tháng và năm từ ô `A2`?",
        [
            "Hàm `=DAY(A2)`, hàm `=MONTH(A2)` và hàm `=YEAR(A2)` tương ứng",
            "Hàm `=LEFT(A2,2)`, hàm `=MID(A2,4,2)` và hàm `=RIGHT(A2,4)`",
            "Hàm `=DATE(A2)`, hàm `=TIME(A2)` và hàm `=WEEKDAY(A2)` tương ứng",
            "Hàm `=VALUE(A2)`, hàm `=TEXT(A2)` và hàm `=TODAY(A2)` tương ứng",
        ],
    ),
    # Q2 - Vận dụng
    (
        "Cột `Ngay_Ban` của Biti's Hunter chứa chuỗi văn bản chuẩn ISO `'2025-04-18'` đang căn lề trái nên không nhóm được theo tháng. Công thức nào chuyển trực tiếp chuỗi văn bản trong ô `A2` sang giá trị ngày chuẩn Google Sheets?",
        [
            "Sử dụng công thức `=DATEVALUE(A2)` rồi áp định dạng hiển thị ngày chuẩn",
            "Sử dụng công thức `=UPPER(A2)` rồi đổi màu chữ sang đen đậm để nhận ngày",
            "Sử dụng công thức `=PROPER(A2)` rồi bấm căn lề phải trên thanh công cụ",
            "Sử dụng công thức `=LEN(A2)` rồi định dạng kết quả sang kiểu Custom date",
        ],
    ),
    # Q3 - Vận dụng
    (
        "Ô `B2` lưu ngày đặt hàng hợp lệ `2025-05-20` và ô `C2` lưu ngày giao hàng `2025-05-24`. Công thức nào tính chính xác số ngày giao hàng thực tế của đơn này trên Google Sheets?",
        [
            "Công thức `=C2-B2` định dạng kiểu Number sẽ trả về kết quả đúng là `4`",
            "Công thức `=DAY(C2)+DAY(B2)` định dạng kiểu Number để cộng hai ngày",
            "Công thức `=MONTH(C2)-MONTH(B2)` để tính số ngày chênh lệch đơn hàng",
            "Công thức `=DATEVALUE(C2)+DATEVALUE(B2)` để đo thời gian vận chuyển",
        ],
    ),
    # Q4 - Phân tích
    (
        "Khi mở tệp giao dịch có Locale là `United States`, chuyên viên thấy ô `A2` chứa chuỗi `'25/04/2025'` căn lề trái và khi viết `=MONTH(A2)` thì Google Sheets trả về lỗi `#VALUE!`. Nguyên nhân gốc rễ của lỗi này là gì?",
        [
            "Locale US đọc theo `MM/DD/YYYY` nên không có tháng 25, khiến ô bị lưu thành chuỗi",
            "Hàm `MONTH` trên Google Sheets không hỗ trợ các ngày thuộc năm 2025 trở về sau",
            "Dấu gạch chéo `/` là ký tự cấm trong mọi định dạng ngày tháng của Google Sheets",
            "Cột A bị khóa quyền chỉnh sửa nên hàm `MONTH` không đọc được giá trị bên trong",
        ],
    ),
    # Q5 - Phân tích
    (
        "Trong bảng dữ liệu giao dịch xuất từ hai hệ thống khác nhau, nửa đầu cột `Ngay_Ban` ở định dạng `DD/MM/YYYY` còn nửa sau ở định dạng `MM/DD/YYYY` khiến ngày `06/08/2025` bị lẫn lộn tháng 6 và tháng 8. Cách kiểm soát an toàn nhất trước khi chạy công thức là gì?",
        [
            "Kiểm tra nguồn xuất từng phần, thống nhất Locale tệp và tái tạo ngày bằng hàm `DATE`",
            "Chỉ đổi định dạng hiển thị Format -> Number -> Date trên cột cũ là hết lẫn lộn",
            "Dùng hàm `TRIM` xóa khoảng trắng là các ngày bị đảo tháng sẽ tự quay về đúng chuẩn",
            "Sắp xếp cột `Ngay_Ban` từ A đến Z để Google Sheets tự nhận diện và sửa lỗi tháng",
        ],
    ),
]

S04_L02 = [
    # Q1 - Thông hiểu
    (
        "Khi muốn tách cột `Ma_SKU` dạng `BT-HN-42` thành 3 cột riêng biệt (`BT`, `HN`, `42`), điểm khác biệt cốt lõi giữa lệnh `Data -> Split text to columns` và hàm `=SPLIT(A2, \"-\")` là gì?",
        [
            "Split text to columns tách tĩnh một lần đè cột bên phải; `SPLIT` tách động bằng công thức",
            "Split text to columns chỉ tách được số; hàm `SPLIT` chỉ tách được chữ viết hoa",
            "Hàm `SPLIT` xóa vĩnh viễn ô gốc `A2`; còn Split text to columns luôn giữ nguyên ô `A2`",
            "Split text to columns tự động cập nhật khi sửa dữ liệu mới; hàm `SPLIT` thì không",
        ],
    ),
    # Q2 - Vận dụng
    (
        "Mã sản phẩm giày Biti's Hunter tại ô `A2` có cấu trúc cố định `BTH-NAM-42-DEN`. Công thức nào trích xuất chính xác nhóm giới tính `NAM` (3 ký tự bắt đầu từ vị trí thứ 5)?",
        [
            "Công thức `=MID(A2, 5, 3)` trích 3 ký tự kể từ vị trí ký tự thứ 5",
            "Công thức `=LEFT(A2, 5)` trích 5 ký tự đầu tiên tính từ bên trái",
            "Công thức `=RIGHT(A2, 3)` trích 3 ký tự cuối cùng tính từ bên phải",
            "Công thức `=MID(A2, 3, 5)` trích 5 ký tự kể từ vị trí ký tự thứ 3",
        ],
    ),
    # Q3 - Vận dụng
    (
        "Bạn có cột `Ho_Dem` ở ô `A2` (`Nguyễn Văn`) và cột `Ten` ở ô `B2` (`Minh`). Công thức nào ghép thành họ tên đầy đủ `Nguyễn Văn Minh` có đúng 1 dấu cách ở giữa?",
        [
            "Công thức `=A2 & \" \" & B2` hoặc `=TEXTJOIN(\" \", TRUE, A2, B2)`",
            "Công thức `=A2 + \" \" + B2` hoặc `=SUM(A2, B2)` để cộng hai chuỗi",
            "Công thức `=SPLIT(A2, B2)` để nối hai cột họ đệm và tên lại với nhau",
            "Công thức `=LEFT(A2, B2)` để ghép ký tự từ cột A sang cột B tự động",
        ],
    ),
    # Q4 - Phân tích
    (
        "Chuyên viên viết `=SPLIT(A2, \"-\")` tại ô `B2` để tách chuỗi `BT-HN-42` thành 3 ô `B2:D2`, nhưng nhận ngay lỗi `#REF! Array result was not expanded because it would overwrite data in C2`. Nguyên nhân trực tiếp là gì?",
        [
            "Ô `C2` đang chứa sẵn dữ liệu nên mảng kết quả tách từ `SPLIT` không thể tràn sang",
            "Dấu gạch ngang `-` không được phép dùng làm ký tự phân tách trong hàm `SPLIT`",
            "Ô `A2` quá ngắn nên hàm `SPLIT` không đủ ký tự để chia thành 3 cột kết quả",
            "Hàm `SPLIT` bắt buộc phải viết chữ thường và không được đặt trong cột `B`",
        ],
    ),
    # Q5 - Phân tích
    (
        "Cột `Ma_Don` có độ dài thay đổi không đồng đều như `HN-2025-09` và `TPHCM-2025-1042`. Tại sao dùng `=LEFT(A2, 2)` để lấy tên tỉnh sẽ bị sai ở dòng thứ hai, và hàm nào xử lý linh hoạt hơn?",
        [
            "`LEFT(A2, 2)` cắt cố định 2 ký tự nên ra `TP` thiếu chữ; nên dùng `SPLIT` theo dấu `-`",
            "`LEFT(A2, 2)` chỉ đọc được chữ số nên báo lỗi; nên đổi sang hàm `RIGHT(A2, 2)`",
            "`LEFT(A2, 2)` luôn xóa mất dấu gạch ngang; nên đổi sang dùng hàm `UPPER(A2)`",
            "`LEFT(A2, 2)` không hỗ trợ chữ in hoa; nên đổi sang dùng hàm `LOWER(A2)` trước",
        ],
    ),
]

S04_L03 = [
    # Q1 - Thông hiểu
    (
        "Trong bộ hàm làm sạch chuỗi trên Google Sheets (`TRIM`, `UPPER`, `LOWER`, `PROPER`), cặp công dụng chuẩn xác cho tên khách hàng và địa chỉ email lần lượt là gì?",
        [
            "`PROPER` viết hoa chữ cái đầu mỗi từ cho tên; `LOWER` chuyển toàn bộ chữ thường cho email",
            "`UPPER` viết thường toàn bộ cho tên khách; `PROPER` viết hoa toàn bộ cho địa chỉ email",
            "`TRIM` viết hoa chữ cái đầu mỗi từ cho tên; `UPPER` xóa khoảng trắng thừa trong email",
            "`LOWER` viết hoa chữ cái đầu mỗi từ cho tên; `VALUE` chuyển đổi chữ thường cho email",
        ],
    ),
    # Q2 - Vận dụng
    (
        "Ô `A2` chứa tên khách hàng bị gõ lộn xộn với nhiều dấu cách thừa: `'   nguyễn   văn   AN  '`. Công thức lồng hàm nào chuẩn hóa gọn nhất về `'Nguyễn Văn An'`?",
        [
            "Công thức `=PROPER(TRIM(A2))` xóa khoảng trắng thừa rồi viết hoa đầu mỗi từ",
            "Công thức `=UPPER(TRIM(A2))` xóa khoảng trắng thừa rồi viết hoa toàn bộ từ",
            "Công thức `=LOWER(PROPER(A2))` đổi chữ thường sau khi viết hoa chữ cái đầu",
            "Công thức `=VALUE(TRIM(A2))` xóa khoảng trắng thừa rồi ép chuỗi về kiểu số",
        ],
    ),
    # Q3 - Vận dụng
    (
        "Cột `Gia_Ban` xuất từ hệ thống cũ chứa chuỗi văn bản `'1.250.000đ'` tại ô `B2`. Công thức nào loại bỏ đồng thời chữ `'đ'`, dấu chấm phân cách nghìn và chuyển hẳn sang kiểu số `1250000`?",
        [
            "Công thức `=VALUE(SUBSTITUTE(SUBSTITUTE(TRIM(B2), \"đ\", \"\"), \".\", \"\"))`",
            "Công thức `=PROPER(SUBSTITUTE(B2, \"đ\", \"0\"))` để chuyển đổi về dạng tiền số",
            "Công thức `=TRIM(UPPER(B2))` để tự động xóa ký hiệu tiền tệ và chuyển sang số",
            "Công thức `=SPLIT(B2, \".\")` để gộp tất cả các nhóm chữ số thành một số nguyên",
        ],
    ),
    # Q4 - Phân tích
    (
        "Sau khi dùng cột phụ `E` viết công thức `=PROPER(TRIM(A2))` để làm sạch tên khách hàng ở cột `A`, một sinh viên xóa ngay cột `A` gốc mà chưa dán giá trị (`Paste values only`). Chuyện gì lập tức xảy ra ở cột `E`?",
        [
            "Toàn bộ cột `E` báo lỗi `#REF!` vì công thức bị mất ô tham chiếu gốc vừa xóa",
            "Cột `E` tự động chuyển thành giá trị tĩnh an toàn và không bị ảnh hưởng gì",
            "Cột `E` tự động khôi phục lại cột `A` bị xóa sau khoảng 5 giây đồng bộ đám mây",
            "Cột `E` chỉ đổi toàn bộ chữ có dấu thành chữ không dấu còn nội dung vẫn giữ nguyên",
        ],
    ),
    # Q5 - Phân tích
    (
        "Chuyên viên chạy `=VALUE(\"1,250,000 VNĐ\")` để đổi chuỗi giá tiền sang số nhưng nhận lỗi `#VALUE!`. Nguyên nhân cốt lõi và bước phải bổ sung trước khi gọi `VALUE` là gì?",
        [
            "`VALUE` không tự loại bỏ chữ `' VNĐ'`; cần dùng `SUBSTITUTE` xóa chữ `' VNĐ'` trước",
            "`VALUE` chỉ chuyển được số nhỏ hơn 1 triệu; cần chia chuỗi làm hai phần trước",
            "`VALUE` không chấp nhận chữ in hoa; cần bọc hàm `LOWER` cho chuỗi `' VNĐ'` trước",
            "`VALUE` chỉ dùng được cho ngày tháng; phải đổi sang dùng hàm `DATEVALUE` thay thế",
        ],
    ),
]

S04_EXIT = [
    # ================= 18 CÂU VẬN DỤNG (difficulty = 10) =================
    (
        10,
        "Trong bảng đơn hàng Biti's Hunter, ô `B2` chứa ngày giao dịch hợp lệ `2025-09-14`. Để tạo cột `Nam_Thang` phục vụ tổng hợp báo cáo theo tháng dạng `2025-09`, công thức nào cho kết quả chuẩn xác?",
        [
            "Công thức `=TEXT(B2, \"yyyy-mm\")` hoặc ghép `=YEAR(B2) & \"-\" & TEXT(MONTH(B2), \"00\")`",
            "Công thức `=YEAR(B2) + MONTH(B2)` để cộng giá trị năm và tháng thành mã kỳ",
            "Công thức `=DAY(B2) & \"-\" & YEAR(B2)` để ghép ngày và năm thành nhãn tháng",
            "Công thức `=DATEVALUE(B2)` vì hàm này tự động rút gọn ngày thành dạng năm-tháng",
        ],
        [
            "Đúng. Vì `TEXT(B2, \"yyyy-mm\")` định dạng chuẩn 4 chữ số năm và 2 chữ số tháng (`2025-09`), sắp xếp tăng dần rất chính xác.",
            "Sai. Vì `YEAR(B2) + MONTH(B2)` thực hiện phép cộng số học ra `2034`, hoàn toàn sai ý nghĩa mã tháng.",
            "Sai. Vì công thức lấy nhầm `DAY(B2)` (ngày 14) thay vì `MONTH(B2)` (tháng 9).",
            "Sai. Vì `DATEVALUE` chuyển chuỗi văn bản thành số serial ngày nguyên vẹn, không rút gọn thành chuỗi năm-tháng.",
        ],
    ),
    (
        10,
        "Một tệp đơn hàng có 3 cột số tách rời: `Nam` (`C2 = 2025`), `Thang` (`D2 = 7`), `Ngay` (`E2 = 28`). Hàm nào tái tạo chính xác giá trị ngày tháng chuẩn Google Sheets từ 3 cột này?",
        [
            "Hàm `=DATE(C2, D2, E2)` theo đúng thứ tự đối số Năm, Tháng, Ngày",
            "Hàm `=DATE(E2, D2, C2)` theo thứ tự quen thuộc Ngày, Tháng, Năm của Việt Nam",
            "Hàm `=DATEVALUE(C2, D2, E2)` để ghép trực tiếp 3 ô số thành giá trị ngày",
            "Hàm `=DAY(C2) & MONTH(D2) & YEAR(E2)` để tạo ra đối tượng ngày tính toán được",
        ],
        [
            "Đúng. Vì cú pháp chuẩn toàn cầu của hàm `DATE` luôn là `DATE(year, month, day)` bất kể cài đặt Locale.",
            "Sai. Vì đảo ngược Ngày lên đầu sẽ khiến hàm hiểu năm là 28 và ngày là 2025, trả về kết quả ngày hoàn toàn sai.",
            "Sai. Vì `DATEVALUE` chỉ nhận duy nhất 1 tham số là chuỗi ngày văn bản, truyền 3 tham số sẽ báo lỗi `#N/A`.",
            "Sai. Vì toán tử `&` nối thành chuỗi văn bản chứ không tạo kiểu dữ liệu Date, hơn nữa các ô C2/D2/E2 là số nguyên chứ không phải ngày.",
        ],
    ),
    (
        10,
        "Cột `Ma_Van_Don` của hãng giao hàng có dạng cố định 12 ký tự như `GHN202504198`, trong đó 3 ký tự đầu là mã đối tác vận chuyển (`GHN`, `GHT`, `VTP`). Công thức nào tách nhanh mã đối tác từ ô `A2`?",
        [
            "Công thức `=LEFT(A2, 3)` trích chính xác 3 ký tự đầu tiên từ bên trái",
            "Công thức `=RIGHT(A2, 3)` trích 3 ký tự cuối cùng của mã vận đơn gốc",
            "Công thức `=MID(A2, 3, 1)` trích duy nhất 1 ký tự tại vị trí số 3",
            "Công thức `=SPLIT(A2, 3)` cắt chuỗi thành 3 phần bằng nhau tự động",
        ],
        [
            "Đúng. Vì mã đối tác luôn nằm cố định ở 3 ký tự đầu tiên bên trái nên `=LEFT(A2, 3)` trả về chính xác `GHN`, `GHT`, `VTP`.",
            "Sai. Vì `RIGHT(A2, 3)` lấy ra 3 chữ số cuối (`198`) thay vì mã đối tác ở đầu chuỗi.",
            "Sai. Vì `MID(A2, 3, 1)` chỉ lấy đúng 1 chữ cái thứ ba (`N`) chứ không lấy đủ 3 ký tự đầu.",
            "Sai. Vì đối số thứ hai của `SPLIT` là ký tự phân cách (delimiter), truyền số `3` sẽ tách tại chữ số `3` nếu có chứ không cắt 3 ký tự đầu.",
        ],
    ),
    (
        10,
        "Mã sản phẩm giày tại ô `A2` có dạng `BTH-0045-41` và luôn kết thúc bằng 2 chữ số kích cỡ giày (`39`, `40`, `41`, `42`). Công thức nào lấy ra phần kích cỡ giày ở cuối chuỗi?",
        [
            "Công thức `=RIGHT(A2, 2)` trích 2 ký tự cuối cùng tính từ phía bên phải",
            "Công thức `=LEFT(A2, 2)` trích 2 ký tự đầu tiên tính từ phía bên trái",
            "Công thức `=MID(A2, 2, 2)` trích 2 ký tự nằm sát ngay sau ký tự đầu tiên",
            "Công thức `=TRIM(A2)` cắt bỏ các ký tự chữ ở đầu để giữ lại 2 chữ số cuối",
        ],
        [
            "Đúng. Vì kích cỡ luôn có đúng 2 chữ số nằm ở cuối mã nên `=RIGHT(A2, 2)` trích ra chính xác `41` (có thể bọc `VALUE` nếu muốn kiểu số).",
            "Sai. Vì `LEFT(A2, 2)` lấy ra chữ `BT` ở đầu chuỗi mã sản phẩm.",
            "Sai. Vì `MID(A2, 2, 2)` lấy ra hai chữ cái `TH` ở vị trí thứ 2 và 3.",
            "Sai. Vì `TRIM` chỉ xóa dấu cách thừa, hoàn toàn không cắt bỏ ký tự chữ cái hay dấu gạch ngang.",
        ],
    ),
    (
        10,
        "Một ô `A2` lưu chuỗi gộp `'Nguyễn Lan | Hà Nội | 0988111222'`. Khi dùng lệnh `Data -> Split text to columns` trên cột A để tách thành 3 cột riêng, bạn cần chọn tùy chọn Separator nào?",
        [
            "Chọn Custom rồi nhập ký tự dấu gạch đứng `|` để tách đúng 3 trường",
            "Chọn Space để tách theo mọi dấu cách thành hơn 6 cột rời rạc khác nhau",
            "Chọn Comma (dấu phẩy) vì Google Sheets mặc định tách mọi chuỗi bằng dấu phẩy",
            "Chọn Semicolon (dấu chấm phẩy) để tự động nhận diện dấu gạch đứng `|`",
        ],
        [
            "Đúng. Vì ký tự phân tách giữa 3 thuộc tính là `|`, chọn Custom và nhập `|` sẽ tách gọn ra 3 cột (sau đó dùng TRIM dọn dấu cách hai đầu).",
            "Sai. Vì tách theo Space sẽ xé rời cả họ, tên đệm, tên và chữ 'Hà', 'Nội' sang quá nhiều cột sai cấu trúc.",
            "Sai. Vì trong chuỗi không có dấu phẩy nào nên chọn Comma sẽ không tách được dữ liệu.",
            "Sai. Vì Semicolon chỉ tách tại dấu `;`, không nhận diện dấu gạch đứng `|`.",
        ],
    ),
    (
        10,
        "Hệ thống thương mại điện tử xuất mã đơn hàng lẫn lộn chữ hoa và chữ thường như `'bth0012'`, `'Bth0012'`, `'BTH0012'` kèm dấu cách thừa ở cuối. Công thức chuẩn hóa toàn bộ cột `Ma_Don` (`A2`) về chuẩn in hoa sạch là gì?",
        [
            "Công thức `=UPPER(TRIM(A2))` xóa dấu cách thừa và in hoa toàn bộ mã",
            "Công thức `=LOWER(TRIM(A2))` xóa dấu cách thừa và viết thường toàn bộ",
            "Công thức `=PROPER(TRIM(A2))` chỉ viết hoa duy nhất chữ cái đầu tiên",
            "Công thức `=VALUE(TRIM(A2))` xóa dấu cách thừa và ép kiểu về số nguyên",
        ],
        [
            "Đúng. Vì chuẩn mã định danh/SKU là chữ in hoa sạch không dấu cách thừa; `=UPPER(TRIM(A2))` đưa cả 3 biến thể về duy nhất `'BTH0012'`.",
            "Sai. Vì `LOWER` đưa về chữ thường `'bth0012'`, không đúng yêu cầu chuẩn in hoa toàn bộ.",
            "Sai. Vì `PROPER` tạo ra `'Bth0012'` thay vì chuẩn in hoa toàn bộ `'BTH0012'`.",
            "Sai. Vì chuỗi chứa chữ cái `'BTH'` không phải số nên `VALUE` sẽ báo lỗi `#VALUE!`.",
        ],
    ),
    (
        10,
        "Cột `Email` của khách hàng bị gõ lẫn chữ hoa như `'  Minh.Tran@Gmail.COM '` gây lỗi không khớp khi đối chiếu với hệ thống gửi email tự động. Công thức chuẩn hóa email chuẩn thực tế là gì?",
        [
            "Công thức `=LOWER(TRIM(A2))` để xóa dấu cách hai đầu và đưa về chữ thường",
            "Công thức `=PROPER(TRIM(A2))` để viết hoa chữ cái đầu tên miền Gmail",
            "Công thức `=UPPER(TRIM(A2))` để viết in hoa toàn bộ địa chỉ thư điện tử",
            "Công thức `=SUBSTITUTE(A2, \"@\", \"\")` để làm gọn địa chỉ email khách hàng",
        ],
        [
            "Đúng. Vì chuẩn lưu trữ và đối khớp email trong cơ sở dữ liệu là chữ thường không khoảng trắng thừa (`minh.tran@gmail.com`).",
            "Sai. Vì `PROPER` biến email thành `'Minh.Tran@Gmail.Com'`, không phải chuẩn chữ thường đồng bộ.",
            "Sai. Vì chuẩn email trong hệ thống CRM/Marketing luôn dùng chữ thường (`LOWER`), không viết hoa toàn bộ.",
            "Sai. Vì xóa ký tự `@` làm hỏng hoàn toàn cấu trúc địa chỉ email hợp lệ.",
        ],
    ),
    (
        10,
        "Ô `C2` chứa số điện thoại bị gõ lẫn dấu chấm phân cách `'0912.345.678'`. Hàm nào thay thế toàn bộ dấu chấm thành rỗng để tạo ra chuỗi sạch `'0912345678'` mà vẫn giữ nguyên chữ số `0` đầu tiên?",
        [
            "Công thức `=SUBSTITUTE(C2, \".\", \"\")` trả về chuỗi sạch vẫn giữ số `0` đầu",
            "Công thức `=VALUE(SUBSTITUTE(C2, \".\", \"\"))` để ép chuỗi thành kiểu số nguyên",
            "Công thức `=TRIM(C2)` vì hàm TRIM tự động xóa cả dấu chấm lẫn dấu cách",
            "Công thức `=RIGHT(C2, 10)` để cắt bỏ toàn bộ dấu chấm nằm bên trong chuỗi",
        ],
        [
            "Đúng. Vì `SUBSTITUTE` trả về kết quả kiểu chuỗi văn bản `'0912345678'`, xóa sạch dấu chấm và bảo toàn số `0` ở đầu.",
            "Sai. Vì bọc thêm `VALUE` sẽ chuyển sang kiểu số `912345678` và làm mất chữ số `0` đầu tiên của số điện thoại.",
            "Sai. Vì `TRIM` chỉ xóa khoảng trắng thừa, hoàn toàn không xóa ký tự dấu chấm `.`.",
            "Sai. Vì `RIGHT(C2, 10)` cắt 10 ký tự cuối là `'12.345.678'`, vừa mất đầu số `09` vừa còn nguyên dấu chấm.",
        ],
    ),
    (
        10,
        "Bảng địa chỉ khách hàng có 3 cột rời: `So_Nha` (`A2 = \"25 Lê Lợi\"`), `Quan` (`B2 = \"Quận 1\"`), `Thanh_Pho` (`C2 = \"TP.HCM\"`). Công thức nào ghép gọn thành `'25 Lê Lợi, Quận 1, TP.HCM'` và tự bỏ qua nếu có ô trống?",
        [
            "Công thức `=TEXTJOIN(\", \", TRUE, A2:C2)` nối bằng dấu phẩy và bỏ qua ô rỗng",
            "Công thức `=A2 & \", \" & B2 & \", \" & C2` vì toán tử `&` tự động ẩn dấu phẩy dư",
            "Công thức `=SPLIT(A2:C2, \", \")` để gom 3 ô địa chỉ vào chung một chuỗi đầy đủ",
            "Công thức `=SUM(A2:C2)` để cộng gộp toàn bộ 3 cột địa chỉ thành một ô duy nhất",
        ],
        [
            "Đúng. Vì `TEXTJOIN` với tham số `ignore_empty = TRUE` nối mượt bằng `\", \"` và tự loại bỏ dấu phẩy thừa nếu một ô bị trống.",
            "Sai. Vì toán tử `&` không tự bỏ qua ô trống; nếu `B2` trống sẽ tạo chuỗi lỗi dấu phẩy kép `'25 Lê Lợi, , TP.HCM'`.",
            "Sai. Vì `SPLIT` dùng để tách 1 chuỗi thành nhiều cột chứ không phải ghép nhiều cột lại.",
            "Sai. Vì `SUM` chỉ cộng giá trị số học, không dùng để nối chuỗi văn bản.",
        ],
    ),
    (
        10,
        "Một ô `D2` chứa chuỗi giá sản phẩm bị thừa khoảng trắng và ký hiệu tiền tệ `'  899,000 VND '`. Sau khi viết công thức chuẩn hóa ra kiểu số `899000` ở cột `E2:E500`, thao tác cuối cùng để cố định kết quả và có thể xóa cột `D` cũ là gì?",
        [
            "Copy vùng `E2:E500` (`Ctrl+C`) -> Paste special -> Values only (`Ctrl+Shift+V`)",
            "Bấm Delete trực tiếp trên cột `D` ngay lập tức để cột `E` tự khóa lại giá trị số",
            "Định dạng cột `E` thành Plain text để cố định các công thức không bị thay đổi nữa",
            "Tắt trình duyệt web rồi mở lại để Google Sheets tự chuyển công thức thành số tĩnh",
        ],
        [
            "Đúng. Vì `Paste values only (Ctrl+Shift+V)` thay thế công thức động bằng giá trị số tĩnh đã tính xong, ngắt phụ thuộc vào cột `D` gốc.",
            "Sai. Vì xóa cột `D` khi cột `E` vẫn còn công thức tham chiếu `D2` sẽ khiến toàn bộ cột `E` vỡ lỗi `#REF!`.",
            "Sai. Vì đổi định dạng sang Plain text không ngắt liên kết công thức và còn làm hỏng kiểu số của cột `E`.",
            "Sai. Vì đóng và mở lại trình duyệt giữ nguyên toàn bộ công thức động, không bao giờ tự đổi thành giá trị tĩnh.",
        ],
    ),
    (
        10,
        "Trong dữ liệu xuất kho Biti's Hunter, ô `A2` lưu chuỗi ngày-giờ `'2025-05-12 14:35:20'`. Bạn chỉ muốn trích phần năm (`2025`) để thống kê theo năm bằng hàm ngày tháng chuẩn. Công thức nào trả về kết quả đúng?",
        [
            "Công thức `=YEAR(A2)` (nếu ô là kiểu Date/Datetime) trả về số nguyên `2025`",
            "Công thức `=RIGHT(A2, 4)` trả về trực tiếp 4 chữ số của năm giao dịch",
            "Công thức `=MONTH(A2)` trả về giá trị năm 2025 của mốc thời gian giao dịch",
            "Công thức `=DAY(A2)` trả về tổng số ngày đã trôi qua trong năm giao dịch",
        ],
        [
            "Đúng. Vì với giá trị kiểu Date/Datetime hợp lệ, `=YEAR(A2)` đọc chính xác thành phần năm là `2025` bỏ qua phần giờ phút giây.",
            "Sai. Vì nếu `A2` là chuỗi `'2025-05-12 14:35:20'` thì `RIGHT(A2, 4)` trả về `'5:20'`, còn nếu là Date số serial thì trả về 4 chữ số thập phân vô nghĩa.",
            "Sai. Vì `MONTH(A2)` trả về tháng `5` chứ không phải năm `2025`.",
            "Sai. Vì `DAY(A2)` trả về ngày trong tháng (`12`), không phải năm hay tổng số ngày trong năm.",
        ],
    ),
    (
        10,
        "Chuỗi mã chi nhánh ở ô `A2` có dạng `'CH_HCM_Q1_05'`. Công thức `=MID(A2, 4, 3)` sẽ trả về kết quả chính xác nào sau đây?",
        [
            "Trả về chuỗi `'HCM'` gồm 3 ký tự bắt đầu từ vị trí thứ 4 của mã",
            "Trả về chuỗi `'CH_'` gồm 3 ký tự đầu tiên tính từ bên trái của mã",
            "Trả về chuỗi `'_Q1'` gồm 3 ký tự nằm ở phần gần cuối của mã",
            "Trả về chuỗi `'HCM_'` gồm 4 ký tự bắt đầu từ vị trí thứ 3 của mã",
        ],
        [
            "Đúng. Vì vị trí 1=`C`, 2=`H`, 3=`_`, 4=`H`, 5=`C`, 6=`M`; lấy từ vị trí 4 với độ dài 3 ký tự cho đúng `'HCM'`.",
            "Sai. Vì `'CH_'` bắt đầu từ vị trí 1 (`=LEFT(A2, 3)`), không phải vị trí 4.",
            "Sai. Vì `'_Q1'` nằm ở vị trí 7 đến 9 (`=MID(A2, 7, 3)`).",
            "Sai. Vì đối số thứ ba là độ dài `3` ký tự chứ không phải `4` ký tự, và điểm bắt đầu là vị trí 4.",
        ],
    ),
    (
        10,
        "Cột `Ten_San_Pham` bị dính ký tự xuống dòng ẩn hoặc dấu gạch ngang kép `--` khiến tên bị xấu như `'Giày--Biti's--Hunter'`. Công thức nào đổi mọi chuỗi `'--'` thành 1 dấu cách `' '` gọn gàng?",
        [
            "Công thức `=SUBSTITUTE(A2, \"--\", \" \")` thay tất cả `'--'` bằng 1 dấu cách",
            "Công thức `=TRIM(A2)` tự động xóa toàn bộ dấu gạch ngang kép trong chuỗi",
            "Công thức `=PROPER(A2)` tự động đổi mọi dấu gạch ngang thành dấu cách chuẩn",
            "Công thức `=SPLIT(A2, \"--\")` để giữ nguyên tên trong duy nhất 1 ô không gạch",
        ],
        [
            "Đúng. Vì `SUBSTITUTE` tìm và thay thế toàn bộ các cụm `'--'` thành dấu cách `' '` ngay trong cùng 1 ô (trả về `'Giày Biti's Hunter'`).",
            "Sai. Vì `TRIM` chỉ xử lý ký tự khoảng trắng, hoàn toàn không đụng tới dấu gạch ngang `-`.",
            "Sai. Vì `PROPER` chỉ điều chỉnh chữ hoa/thường sau các ký tự phân tách, giữ nguyên dấu `'--'`.",
            "Sai. Vì `SPLIT` tách chuỗi sang 3 ô ngang riêng biệt chứ không thay thế và giữ lại trong 1 ô.",
        ],
    ),
    (
        10,
        "Bạn có cột `So_Luong_Tho` chứa chuỗi kèm đơn vị như `'12 đôi'`, `'5 đôi'`, `'20 đôi'`. Để lấy đúng con số kiểu Number phục vụ tính tổng tồn kho, công thức gọn và chuẩn xác nhất cho ô `B2` là gì?",
        [
            "Công thức `=VALUE(TRIM(SUBSTITUTE(B2, \"đôi\", \"\")))` trả về số nguyên chuẩn",
            "Công thức `=LEFT(B2, 2)` vì mọi đơn hàng đều có đúng 2 chữ số số lượng",
            "Công thức `=UPPER(B2)` để xóa đơn vị chữ thường `'đôi'` khỏi ô số lượng",
            "Công thức `=DAY(B2)` để trích xuất phần số đứng trước chữ `'đôi'` trong ô",
        ],
        [
            "Đúng. Vì `SUBSTITUTE` bỏ chữ `'đôi'`, `TRIM` dọn dấu cách thừa và `VALUE` chuyển chắc chắn chuỗi `'12'` hay `'5'` về số nguyên, đúng với cả số 1, 2 hay 3 chữ số.",
            "Sai. Vì với `'5 đôi'`, `LEFT(B2, 2)` trả về `'5 '` (chuỗi có dấu cách), còn với `'120 đôi'` lại cắt mất chữ số `0` thành `'12'`!",
            "Sai. Vì `UPPER` chỉ biến `'đôi'` thành `'ĐÔI'`, không hề xóa chữ hay đổi về kiểu số.",
            "Sai. Vì hàm `DAY` chỉ hoạt động với dữ liệu ngày tháng hợp lệ, áp dụng lên `'12 đôi'` sẽ báo lỗi `#VALUE!`.",
        ],
    ),
    (
        10,
        "Một ô `A2` lưu chuỗi số có dấu cách ở giữa như `'1 500 000'` khiến Google Sheets hiểu là văn bản. Tại sao hàm `=TRIM(A2)` không chuyển được chuỗi này thành `'1500000'`, và phải thay bằng hàm nào?",
        [
            "`TRIM` vẫn giữ 1 dấu cách giữa các từ; cần dùng `=VALUE(SUBSTITUTE(A2, \" \", \"\"))`",
            "`TRIM` chỉ hoạt động với chữ cái tiếng Anh; cần dùng hàm `=LOWER(A2)` thay thế",
            "`TRIM` tự động thêm dấu phẩy vào số; cần dùng hàm `=SPLIT(A2, \" \")` để cộng",
            "`TRIM` làm mất chữ số 0 ở cuối; cần dùng hàm `=RIGHT(A2, 7)` để giữ nguyên số",
        ],
        [
            "Đúng. Vì `TRIM` chỉ rút gọn nhiều dấu cách liền kề thành 1 dấu cách giữa các phần tử chứ không xóa hết dấu cách; phải dùng `SUBSTITUTE(A2, \" \", \"\")` rồi bọc `VALUE`.",
            "Sai. Vì `TRIM` hoạt động tốt với mọi ký tự số và tiếng Việt, chỉ là bản chất của nó không xóa dấu cách đơn bên trong chuỗi.",
            "Sai. Vì `TRIM` không bao giờ thêm dấu phẩy vào chuỗi số.",
            "Sai. Vì `TRIM` không bao giờ xóa chữ số `0`, nó chỉ xử lý ký tự khoảng trắng.",
        ],
    ),
    (
        10,
        "Trong bài làm sạch nâng cao, bạn muốn kiểm tra xem ô `A2` chứa ngày `'2025-06-30'` đã thực sự là kiểu số/ngày (Date) hay vẫn đang bị kẹt ở dạng văn bản (Text) bằng một hàm logic. Công thức kiểm chứng nhanh nhất là gì?",
        [
            "Dùng `=ISNUMBER(A2)` (trả về `TRUE` nếu là ngày chuẩn, `FALSE` nếu là văn bản)",
            "Dùng `=UPPER(A2)` (nếu đổi sang chữ in hoa thì chắc chắn là kiểu ngày chuẩn)",
            "Dùng `=TRIM(A2)` (nếu giữ nguyên độ dài ký tự thì chắc chắn là kiểu ngày chuẩn)",
            "Dùng `=PROPER(A2)` (trả về `TRUE` nếu là ngày hợp lệ và `FALSE` nếu là chữ)",
        ],
        [
            "Đúng. Vì Google Sheets lưu ngày tháng hợp lệ dưới dạng số serial (ví dụ `45838`), nên `ISNUMBER(A2)` là thước đo tuyệt đối phân biệt Date thật với chuỗi Text giả ngày.",
            "Sai. Vì `UPPER` không trả về kết quả kiểm tra kiểu dữ liệu mà biến giá trị số thành chuỗi số serial.",
            "Sai. Vì `TRIM` luôn trả về chuỗi văn bản và không cho biết ô gốc ban đầu là Date hay Text.",
            "Sai. Vì `PROPER` là hàm định dạng chữ hoa đầu từ, không trả về giá trị logic TRUE/FALSE.",
        ],
    ),
    (
        10,
        "Hệ thống POS ghi nhận mã hóa đơn theo mẫu `'HD-20250415-089'`. Bạn muốn tách nhanh phần ngày `'20250415'` (8 ký tự bắt đầu từ vị trí thứ 4) bằng hàm xử lý chuỗi. Công thức nào chính xác?",
        [
            "Công thức `=MID(A2, 4, 8)` trả về đúng chuỗi 8 chữ số `'20250415'`",
            "Công thức `=MID(A2, 3, 8)` trả về đúng chuỗi 8 chữ số `'20250415'`",
            "Công thức `=LEFT(A2, 8)` trả về đúng chuỗi 8 chữ số `'20250415'`",
            "Công thức `=RIGHT(A2, 8)` trả về đúng chuỗi 8 chữ số `'20250415'`",
        ],
        [
            "Đúng. Vì `H`(1), `D`(2), `-`(3), `2`(4)... nên bắt đầu từ vị trí 4 lấy 8 ký tự cho chính xác `'20250415'`.",
            "Sai. Vì bắt đầu từ vị trí 3 sẽ lấy dính dấu gạch ngang phía trước thành `'-2025041'`.",
            "Sai. Vì `LEFT(A2, 8)` lấy 8 ký tự từ đầu chuỗi thành `'HD-20250'`.",
            "Sai. Vì `RIGHT(A2, 8)` lấy 8 ký tự từ cuối chuỗi thành `'0415-089'`.",
        ],
    ),
    (
        10,
        "Một chuyên viên muốn chuyển chuỗi `\"2025-11-05\"` ở ô `A2` thành ngày chuẩn rồi kiểm tra ngay đó là tháng mấy trong cùng một công thức lồng duy nhất. Cách viết nào hợp lệ trên Google Sheets?",
        [
            "Công thức `=MONTH(DATEVALUE(A2))` chuyển sang ngày chuẩn rồi trích số tháng `11`",
            "Công thức `=DATEVALUE(MONTH(A2))` trích tháng trước rồi chuyển sang số ngày chuẩn",
            "Công thức `=DAY(UPPER(A2))` in hoa chuỗi ngày rồi trích xuất số tháng giao dịch",
            "Công thức `=VALUE(LEFT(A2, 2))` cắt 2 chữ số đầu rồi ép về kiểu số tháng nguyên",
        ],
        [
            "Đúng. Vì hàm bên trong `DATEVALUE(A2)` chuyển chuỗi ISO sang giá trị Date chuẩn trước, sau đó hàm `MONTH(...)` bên ngoài trích chính xác số `11`.",
            "Sai. Vì `MONTH(A2)` trả về số `11`, truyền số `11` vào `DATEVALUE(11)` sẽ báo lỗi `#VALUE!` vì `DATEVALUE` yêu cầu chuỗi ngày.",
            "Sai. Vì `DAY` trích ngày chứ không trích tháng, và `UPPER` không có tác dụng với chuỗi số ngày.",
            "Sai. Vì `LEFT(A2, 2)` cắt ra `'20'` (hai chữ số đầu của năm 2025) chứ không phải tháng 11.",
        ],
    ),
    # ================= 15 CÂU PHÂN TÍCH (difficulty = 11) =================
    (
        11,
        "Một chuyên viên chạy công thức `=LEFT(A2, 2)` trên ô `A2` chứa ngày hợp lệ `15/03/2025` (kiểu Date chuẩn, hiển thị `15/03/2025`) với kỳ vọng lấy ra số ngày `15`, nhưng kết quả lại hiện ra `'45'`! Nguyên nhân bản chất của hiện tượng này là gì?",
        [
            "Ngày chuẩn lưu ngầm là số serial `45731` nên `LEFT` cắt 2 ký tự đầu ra `'45'`; phải dùng `DAY(A2)`",
            "Hàm `LEFT` trên Google Sheets tự động nhân 3 giá trị ngày `15` lên thành `45`",
            "Ô `A2` bị hỏng định dạng năm nên hệ thống cộng `15 + 30` thành kết quả `45`",
            "Hàm `LEFT` chỉ đọc được phần giờ phút ẩn phía sau ngày nên trả về số `45` phút",
        ],
        [
            "Đúng. Vì Google Sheets lưu ngày `15/03/2025` dưới dạng số thứ tự `45731` tính từ mốc `30/12/1899`; hàm chuỗi `LEFT` đọc số serial đó nên lấy 2 ký tự đầu là `'45'`!",
            "Sai. Vì `LEFT` là hàm cắt chuỗi thuần túy, không bao giờ tự nhân 3 giá trị số.",
            "Sai. Vì định dạng ô `A2` không hề hỏng; lỗi nằm ở việc dùng nhầm hàm xử lý chuỗi lên dữ liệu kiểu Date.",
            "Sai. Vì ô ngày không có giờ phút ẩn nào là 45; số `'45'` chính là hai chữ số đầu của số serial `45731`.",
        ],
    ),
    (
        11,
        "Khi dùng `=SPLIT(A2, \"-\")` để tách chuỗi `'BTH-NAM-42'` ở `A2`, kết quả trả ra ở cột D là chữ `'42'` nhưng khi cộng tổng hoặc lọc theo điều kiện số `>=40` ở một số trường hợp với hàm `MID`/`RIGHT`, người dùng phát hiện hàm `RIGHT(A2, 2)` trả về chuỗi `'42'` căn lề trái chứ không phải số `42`. Điều gì xảy ra nếu đem so sánh `=RIGHT(A2, 2)=42`?",
        [
            "Trả về `FALSE` vì `RIGHT` luôn trả về kiểu chuỗi `'42'`, khác kiểu với số `42`; cần bọc `VALUE`",
            "Trả về `TRUE` trong mọi công thức so sánh vì Google Sheets không phân biệt chữ `'42'` và số `42`",
            "Trả về lỗi `#DIV/0!` vì không thể đặt dấu bằng sau hàm trích xuất chuỗi `RIGHT`",
            "Tự động đổi ô `A2` thành số nguyên `42` ngay sau khi người dùng nhấn phím Enter",
        ],
        [
            "Đúng. Vì mọi hàm cắt chuỗi (`LEFT`, `RIGHT`, `MID`) luôn trả về kiểu Text; trong phép so sánh trực tiếp `\"42\"=42` trả về `FALSE` nên bắt buộc bọc `VALUE(RIGHT(A2, 2))` khi cần số.",
            "Sai. Vì trong phép so sánh `=`, chuỗi `\"42\"` khác hoàn toàn số `42` và trả về `FALSE` (cũng gây lỗi không khớp trong `VLOOKUP`/`COUNTIF` ở nhiều tình huống).",
            "Sai. Vì so sánh chuỗi với số không bao giờ gây lỗi chia cho 0 `#DIV/0!`.",
            "Sai. Vì công thức tại một ô không bao giờ tự sửa đổi giá trị của ô nguồn `A2`.",
        ],
    ),
    (
        11,
        "Tệp bán hàng Biti's Hunter có cột `Ngay_Dat` lẫn lộn 2 kiểu chuỗi: `'2025/04/18'` và `'18-04-2025'`. Nếu bạn đổi Locale trang tính sang `United States` rồi chạy `=DATEVALUE(A2)` cho cả cột, điều gì sẽ xảy ra ở dòng `'18-04-2025'`?",
        [
            "Dòng `'18-04-2025'` báo lỗi `#VALUE!` vì Locale US mong đợi tháng đứng trước ngày",
            "Cả hai dòng đều chuyển thành ngày `18/04/2025` hoàn hảo không phát sinh bất kỳ lỗi nào",
            "Dòng `'18-04-2025'` tự động chuyển thành ngày 18 tháng 4 năm 1900 do lỗi thế kỷ",
            "Dòng `'2025/04/18'` báo lỗi `#NAME!` còn dòng `'18-04-2025'` chạy bình thường",
        ],
        [
            "Đúng. Vì theo Locale US (`MM-DD-YYYY`), vị trí đầu tiên là tháng; giá trị `18` vượt quá 12 tháng nên `DATEVALUE` lập tức trả về lỗi `#VALUE!`.",
            "Sai. Vì `DATEVALUE` phụ thuộc trực tiếp vào cài đặt Locale của bảng tính nên không thể hiểu chuẩn `DD-MM-YYYY` khi đang ở Locale US.",
            "Sai. Vì `DATEVALUE` không tự đổi sang năm 1900 mà trả về thẳng lỗi `#VALUE!` khi không phân tích được chuỗi.",
            "Sai. Vì định dạng `YYYY/MM/DD` theo chuẩn ISO được `DATEVALUE` nhận diện tốt ở Locale US; chính định dạng `DD-MM-YYYY` mới là dòng báo lỗi `#VALUE!`.",
        ],
    ),
    (
        11,
        "Chuyên viên muốn chuẩn hóa cột tên sản phẩm bị dư dấu cách và viết sai hoa thường, nhưng lại viết công thức `=PROPER(A2)` cho `'  giày   hunter  '` mà quên lồng hàm `TRIM`. Hậu quả nào vẫn còn tồn tại sau khi chạy công thức?",
        [
            "Tên đã viết hoa đầu từ nhưng vẫn còn dấu cách thừa đầu/cuối và 3 dấu cách ở giữa",
            "Hàm `PROPER` báo lỗi `#VALUE!` vì gặp quá nhiều khoảng trắng ở đầu chuỗi gốc",
            "Hàm `PROPER` tự động xóa toàn bộ khoảng trắng thừa giống hệt như khi có lồng `TRIM`",
            "Chữ `'giày'` không được viết hoa chữ `'G'` vì phía trước nó có chứa ký tự khoảng trắng",
        ],
        [
            "Đúng. Vì `PROPER` giữ nguyên toàn bộ khoảng trắng gốc (kết quả `'  Giày   Hunter  '`), khiến tên này vẫn bị tách thành nhóm riêng khi lọc hoặc tạo Pivot Table.",
            "Sai. Vì `PROPER` xử lý bình thường mọi chuỗi có khoảng trắng mà không báo lỗi `#VALUE!`.",
            "Sai. Vì `PROPER` không hề có tính năng rút gọn khoảng trắng; bắt buộc phải lồng `=PROPER(TRIM(A2))`.",
            "Sai. Vì `PROPER` vẫn viết hoa chữ `'G'` sau khoảng trắng, vấn đề còn sót lại chính là các khoảng trắng thừa gây phân mảnh dữ liệu.",
        ],
    ),
    (
        11,
        "Khi làm sạch cột `Gia_Tien` chứa cả dấu chấm phân cách nghìn (`'1.250.000đ'`) trên trang tính đang cài đặt Locale `United States` (dùng dấu chấm `.` làm dấu thập phân), chuyện gì xảy ra nếu bạn chỉ dùng `=VALUE(SUBSTITUTE(B2, \"đ\", \"\"))` mà quên xóa dấu chấm `.`?",
        [
            "Trả về lỗi `#VALUE!` vì chuỗi `'1.250.000'` có tới hai dấu chấm thập phân bất hợp lệ",
            "Trả về đúng số nguyên `1250000` vì `VALUE` tự hiểu dấu chấm là phân cách hàng nghìn",
            "Trả về số thập phân `1.25` vì `VALUE` tự cắt bỏ phần `.000` phía sau dấu chấm thứ hai",
            "Trả về số `1250` vì Google Sheets tự động chia cho 1.000 khi gặp chữ `'đ'` ở cuối",
        ],
        [
            "Đúng. Vì ở Locale US dấu `.` là dấu thập phân; một số không thể có hai dấu thập phân (`1.250.000`) nên `VALUE` báo lỗi `#VALUE!` — thậm chí với `'450.000'` (1 dấu chấm) nó còn hiểu nhầm thành số `450` nhỏ hơn 1.000 lần!",
            "Sai. Vì chỉ ở các Locale dùng `.` làm phân cách nghìn (như Vietnam/Germany) thì dấu chấm mới là hàng nghìn; ở Locale US nó là dấu thập phân.",
            "Sai. Vì một chuỗi có 2 dấu chấm không hợp lệ về cú pháp số ở Locale US nên báo lỗi `#VALUE!` ngay lập tức.",
            "Sai. Vì chữ `'đ'` đã bị `SUBSTITUTE` xóa trước khi vào `VALUE`, không có cơ chế tự chia 1.000 do chữ `'đ'`.",
        ],
    ),
    (
        11,
        "Một ô `B2` có giá trị chuỗi `'450.000'` (450 nghìn đồng) trên trang tính đang đặt Locale `United States`. Nếu bạn chạy `=VALUE(B2)` mà không xóa dấu chấm `.`, hậu quả cực kỳ nguy hiểm nào âm thầm xảy ra mà KHÔNG hiện bất kỳ mã lỗi nào?",
        [
            "Hệ thống hiểu dấu chấm là thập phân nên chuyển thành số `450`, làm hụt giá trị 1.000 lần",
            "Hệ thống tự động nhân lên 1.000 lần thành `450000000` khiến doanh thu tăng vọt ảo",
            "Hệ thống giữ nguyên dạng văn bản căn lề trái nên hàm SUM bỏ qua hoàn toàn giá trị ô",
            "Hệ thống đổi giá trị thành ngày `04/05/2000` do nhầm định dạng ngày tháng chuẩn Mỹ",
        ],
        [
            "Đúng. Vì `'450.000'` chỉ có 1 dấu chấm nên hoàn toàn hợp lệ về mặt cú pháp số thập phân ở Locale US (`450.000 = 450`), gây sai lệch âm thầm gấp 1.000 lần không báo lỗi!",
            "Sai. Vì dấu chấm thập phân làm giảm giá trị từ 450.000 xuống 450 chứ không nhân lên 1.000 lần.",
            "Sai. Vì `VALUE(\"450.000\")` chuyển thành công sang kiểu số `450` căn lề phải nên hàm SUM vẫn cộng số sai này vào tổng.",
            "Sai. Vì chuỗi `450.000` không khớp mẫu ngày tháng nên `VALUE` không chuyển thành ngày.",
        ],
    ),
    (
        11,
        "Trong bảng dữ liệu nhân viên, cột `Ho_Ten` chứa `'Nguyễn Thị Thu Hà'` và `'Lê An'`. Sinh viên muốn tách riêng tên gọi (`Hà`, `An`) bằng `=MID(A2, 16, 5)` dựa vào dòng đầu tiên. Khi kéo công thức xuống dòng thứ hai (`'Lê An'`), điều gì sẽ xảy ra?",
        [
            "Trả về chuỗi rỗng vì `'Lê An'` chỉ có 5 ký tự, vị trí thứ 16 vượt quá độ dài chuỗi",
            "Tự động lấy ra chữ `'An'` vì hàm `MID` luôn tìm từ cuối cùng trong họ tên tiếng Việt",
            "Báo lỗi `#REF!` vì vị trí 16 nằm ngoài độ dài văn bản của tên khách hàng thứ hai",
            "Trả về toàn bộ chuỗi `'Lê An'` vì Google Sheets tự thu hẹp vị trí bắt đầu về 1",
        ],
        [
            "Đúng. Vì họ tên người Việt có độ dài và số từ khác nhau, cố định vị trí `16` bằng `MID` bị hỏng ở các tên ngắn hơn và trả về rỗng; cần dùng kỹ thuật tách theo dấu cách cuối.",
            "Sai. Vì `MID` cắt máy móc theo chỉ số vị trí ký tự từ trái sang phải, không hiểu cấu trúc từ hay tên gọi.",
            "Sai. Vì `MID` khi vị trí bắt đầu vượt độ dài chuỗi trả về chuỗi rỗng `\"\"` chứ không báo lỗi `#REF!`.",
            "Sai. Vì `MID` không bao giờ tự điều chỉnh tham số bắt đầu từ 16 về 1.",
        ],
    ),
    (
        11,
        "Một chuyên viên chạy `Data -> Split text to columns` trên cột `B` (cột `Dia_Chi` cần tách thành 3 phần) trong khi cột `C` (`Doanh_Thu`) và cột `D` (`Loi_Nhuan`) đang nằm ngay sát bên phải có đầy đủ dữ liệu. Sự cố nghiêm trọng nào sẽ xảy ra ngay lập tức?",
        [
            "Hai phần tách thêm sẽ ghi đè thẳng lên dữ liệu cũ ở cột `C` và cột `D`, làm mất số liệu",
            "Google Sheets tự động chèn thêm 2 cột trống vào giữa `B` và `C` để bảo vệ dữ liệu cũ",
            "Lệnh Split text to columns tự động báo lỗi `#REF!` giống hàm `SPLIT` và không ghi đè",
            "Hai phần tách thêm sẽ tự động nhảy xuống dòng trống ở cuối cùng của bảng tính",
        ],
        [
            "Đúng. Vì khác với hàm `SPLIT` (báo lỗi `#REF!` để bảo vệ ô có sẵn), công cụ menu `Split text to columns` ghi đè trực tiếp lên các cột kề phải nếu bạn quên chèn cột trống trước!",
            "Sai. Vì `Split text to columns` KHÔNG tự động chèn thêm cột trống; người làm sạch bắt buộc phải tự chèn đủ cột trống bên phải trước khi tách.",
            "Sai. Vì chỉ hàm động `=SPLIT(...)` mới hiện lỗi `#REF!` chống ghi đè, còn menu `Split text to columns` sẽ ghi đè thẳng tay.",
            "Sai. Vì dữ liệu tách luôn chảy theo chiều ngang sang các cột bên phải trên cùng dòng, không bao giờ nhảy xuống cuối bảng.",
        ],
    ),
    (
        11,
        "Bạn có chuỗi `'Biti's Hunter X'` ở ô `A2` và dùng hàm `=PROPER(A2)`. Kết quả trả về lại là `'Biti'S Hunter X'` (chữ `'S'` sau dấu nháy đơn bị viết in hoa bất thường). Tại sao hàm `PROPER` hoạt động như vậy?",
        [
            "`PROPER` coi mọi ký tự không phải chữ cái (như dấu `'`) là điểm ngắt từ nên viết hoa ký tự liền sau",
            "Ô `A2` bị lỗi bảng mã Unicode nên chữ `'s'` tự động biến đổi sang chữ `'S'` in hoa",
            "Hàm `PROPER` luôn tự động viết in hoa chữ cái thứ 6 trong mọi tên thương hiệu nước ngoài",
            "Do quên lồng hàm `TRIM` ở bên ngoài nên dấu nháy đơn không được hệ thống bỏ qua",
        ],
        [
            "Đúng. Vì quy tắc thuật toán của `PROPER` là viết hoa chữ cái đầu tiên sau bất kỳ ký tự phi chữ cái nào (dấu cách, gạch ngang, dấu `'`), nên cần dùng thêm `SUBSTITUTE` đổi `'S` về `'s` nếu gặp thương hiệu như Biti's.",
            "Sai. Vì đây không phải lỗi bảng mã Unicode mà là hành vi chuẩn thiết kế của hàm `PROPER`.",
            "Sai. Vì `PROPER` không đếm vị trí thứ 6 mà dựa vào ranh giới ký tự phi chữ cái.",
            "Sai. Vì `TRIM` chỉ xóa dấu cách thừa, hoàn toàn không thay đổi cách `PROPER` xử lý dấu nháy đơn `'`.",
        ],
    ),
    (
        11,
        "Chuyên viên chạy `=SUBSTITUTE(A2, \"HN\", \"Hà Nội\")` trên cột `Dia_Chi` chứa cả `'HN'` lẫn `'TNHH ABC, HN'`. Kết quả ở dòng `'TNHH ABC, HN'` bị lỗi thành `'TNHH ABC, Hà Nội'` hay thậm chí nếu có `'KHN'` sẽ thành `'KHà Nội'`. Bản chất hạn chế của `SUBSTITUTE` so với quy tắc khớp toàn ô là gì?",
        [
            "`SUBSTITUTE` thay thế mọi chuỗi con khớp ký tự ở bất kỳ vị trí nào trong ô và phân biệt hoa/thường",
            "`SUBSTITUTE` chỉ thay thế được đúng 1 lần duy nhất ở đầu ô và bỏ qua các phần phía sau",
            "`SUBSTITUTE` luôn tự động chuyển đổi kết quả sang kiểu số nguyên sau khi thay thế xong",
            "`SUBSTITUTE` không hoạt động được với chuỗi thay thế có chứa dấu tiếng Việt như `'Hà Nội'`",
        ],
        [
            "Đúng. Vì `SUBSTITUTE` (khi bỏ qua tham số thứ 4 `occurrence`) thay mọi chuỗi con khớp chính xác hoa/thường ở mọi vị trí bên trong ô, nên cần cẩn trọng với từ viết tắt ngắn như `HN`, `NA`, `BT`.",
            "Sai. Vì mặc định `SUBSTITUTE` thay thế TẤT CẢ các lần xuất hiện trừ khi người dùng truyền thêm tham số thứ 4 để giới hạn lần xuất hiện.",
            "Sai. Vì `SUBSTITUTE` luôn trả về kết quả kiểu chuỗi văn bản (Text).",
            "Sai. Vì `SUBSTITUTE` hỗ trợ hoàn hảo toàn bộ chuỗi tiếng Việt có dấu Unicode.",
        ],
    ),
    (
        11,
        "Trong bảng giao dịch, ô `A2` chứa chuỗi `' 12/05/2025 '` (có khoảng trắng hai đầu do xuất từ phần mềm cũ). Khi viết `=DATEVALUE(A2)`, một số hệ thống hoặc tình huống chuỗi kèm ký tự ẩn không in được (`CHAR(160)` non-breaking space từ web) khiến `TRIM` thường không xóa được và `DATEVALUE` vẫn báo lỗi `#VALUE!`. Công cụ bổ trợ nào xử lý triệt để ký tự khoảng trắng web ẩn này?",
        [
            "Dùng `SUBSTITUTE(A2, CHAR(160), \" \")` kết hợp `TRIM` trước khi chuyển sang ngày/số",
            "Dùng `UPPER(A2)` hai lần liên tiếp để xóa các ký tự khoảng trắng ẩn từ trang web",
            "Dùng `PROPER(A2)` để chuyển ký tự `CHAR(160)` thành dấu gạch chéo `/` chuẩn",
            "Bấm tăng cỡ chữ lên 16 để các ký tự khoảng trắng ẩn tự biến mất khỏi chuỗi văn bản",
        ],
        [
            "Đúng. Vì `TRIM` chỉ xóa dấu cách chuẩn `CHAR(32)` mà bỏ qua khoảng trắng không ngắt `CHAR(160)` khi copy từ web; thay `CHAR(160)` bằng `\" \"` rồi `TRIM` sẽ dọn sạch triệt để.",
            "Sai. Vì `UPPER` chỉ đổi chữ cái sang in hoa, hoàn toàn không loại bỏ `CHAR(160)`.",
            "Sai. Vì `PROPER` không chuyển đổi ký tự khoảng trắng ẩn thành dấu gạch chéo.",
            "Sai. Vì thay đổi cỡ chữ chỉ ảnh hưởng hiển thị, không xóa bỏ bất kỳ ký tự ẩn nào trong ô.",
        ],
    ),
    (
        11,
        "Khi dùng hàm `=SPLIT(A2, \"-\")` tách cột `Ma_SKU` (`BTH-NAM-42-DEN`), dòng 5 lại có mã bị thiếu mất 1 dấu gạch ngang (`BTH-NAM-42`). Hệ quả cấu trúc bảng nào xảy ra trên dòng 5 sau khi tách?",
        [
            "Dòng 5 chỉ sinh 3 cột thay vì 4 cột, khiến cột Màu sắc ở dòng 5 bị trống hoặc lệch cột",
            "Hàm `SPLIT` tự động điền chữ `'DEN'` vào cột thứ 4 của dòng 5 dựa trên các dòng phía trên",
            "Google Sheets tự động xóa luôn dòng 5 khỏi bảng dữ liệu để đảm bảo số cột bằng nhau",
            "Hàm `SPLIT` báo lỗi `#DIV/0!` cho toàn bộ cả 500 dòng trong trang tính thực hành",
        ],
        [
            "Đúng. Vì `SPLIT` tách thuần túy theo số dấu `-` thực có; nếu thiếu một phân đoạn ở giữa thì toàn bộ các phần phía sau bị dịch trái sang sai cột (ví dụ kích cỡ `42` nhảy sang cột Giới tính)!",
            "Sai. Vì `SPLIT` không có trí tuệ tự điền giá trị thiếu từ các dòng lân cận.",
            "Sai. Vì hàm không bao giờ tự xóa dòng dữ liệu gốc của bảng tính.",
            "Sai. Vì mỗi dòng chạy độc lập nên không làm lỗi `#DIV/0!` toàn bảng, nhưng chính việc không báo lỗi khiến sự lệch cột trở nên rất nguy hiểm.",
        ],
    ),
    (
        11,
        "Một chuyên viên muốn tính tổng tiền ở cột `F` sau khi làm sạch bằng hàm `=SUBSTITUTE(E2, \"đ\", \"\")` (với `E2 = \"250000đ\"`), nhưng kết quả `=SUM(F2:F100)` vẫn ra `0` dù các ô cột `F` đều hiển thị `'250000'`. Lỗi thiếu bước nào đã xảy ra?",
        [
            "Thiếu hàm `VALUE(...)` (hoặc nhân `*1`) nên đầu ra của `SUBSTITUTE` vẫn là chuỗi Text",
            "Hàm `SUM` không thể cộng các số chẵn hàng trăm nghìn trong Google Sheets",
            "Hàm `SUBSTITUTE` đã xóa luôn cả chữ số `250000` chỉ còn hiển thị hình ảnh giả",
            "Phạm vi `F2:F100` chưa bật Filter nên hàm `SUM` luôn trả về kết quả bằng `0`",
        ],
        [
            "Đúng. Vì mọi hàm xử lý chuỗi (`SUBSTITUTE`, `TRIM`, `LEFT`, `RIGHT`, `MID`) luôn xuất kết quả dạng Text căn lề trái; phải bọc `VALUE(...)` để ép sang Number thì `SUM` mới cộng được.",
            "Sai. Vì `SUM` cộng chính xác mọi giá trị số học bất kể lớn nhỏ miễn là đúng kiểu Number.",
            "Sai. Vì chữ số `250000` vẫn nằm nguyên trong ô nhưng mang kiểu dữ liệu chuỗi (Text) nên bị `SUM` bỏ qua.",
            "Sai. Vì hàm `SUM` hoạt động hoàn toàn độc lập với việc bảng có bật Filter hay không.",
        ],
    ),
    (
        11,
        "So sánh hai cách ghép cột `Ma_Tinh` (`A2`) và `Ma_Don` (`B2`): dùng `=A2 & \"-\" & B2` và dùng `=TEXTJOIN(\"-\", TRUE, A2, B2)`. Trong trường hợp một số dòng bị trống `A2`, ưu điểm rõ rệt của `TEXTJOIN` là gì?",
        [
            "`TEXTJOIN` bỏ qua ô trống nên không tạo ra dấu gạch ngang thừa `'-DH001'` ở đầu mã",
            "`TEXTJOIN` tự động điền tên tỉnh `'Hà Nội'` vào các ô `A2` bị bỏ trống trước khi ghép",
            "`TEXTJOIN` chuyển đổi luôn mã kết quả thành kiểu số nguyên để tính tổng được",
            "`TEXTJOIN` tự động xóa luôn dòng dữ liệu nào có ô `A2` đang bị bỏ trống trong bảng",
        ],
        [
            "Đúng. Vì khi đặt `ignore_empty = TRUE`, `TEXTJOIN` chỉ chèn dấu `-` giữa các ô có dữ liệu, tránh tạo chuỗi xấu `'-DH001'` như toán tử `&`.",
            "Sai. Vì `TEXTJOIN` chỉ bỏ qua ô trống chứ không tự suy đoán hay điền dữ liệu thay thế.",
            "Sai. Vì kết quả của `TEXTJOIN` luôn là chuỗi văn bản (Text).",
            "Sai. Vì công thức không có quyền xóa bản ghi trong bảng dữ liệu.",
        ],
    ),
    (
        11,
        "Bạn dùng công thức `=DATE(VALUE(RIGHT(A2,4)), VALUE(MID(A2,4,2)), VALUE(LEFT(A2,2)))` để cứu cột ngày bị lưu chuỗi cứng `'25/08/2025'`. Nếu gặp một dòng bị nhập thiếu số `0` dạng `'5/8/2025'`, tại sao công thức cắt vị trí cố định này bị gãy?",
        [
            "Độ dài ngày và tháng đổi từ 2 chữ số sang 1 chữ số khiến `LEFT/MID` cắt dính cả dấu `/`",
            "Hàm `DATE` không hỗ trợ ngày hoặc tháng nhỏ hơn 10 trong lịch dương tiêu chuẩn",
            "Hàm `VALUE` không thể chuyển được chữ số `5` và chữ số `8` sang kiểu số nguyên",
            "Năm `2025` chỉ có 4 chữ số nên hàm `RIGHT(A2,4)` bị lấy thừa thêm dấu gạch chéo `/`",
        ],
        [
            "Đúng. Vì với `'5/8/2025'`, `LEFT(A2,2)` cắt ra `'5/'` và `MID(A2,4,2)` cắt ra `'20'`, gây lỗi `#VALUE!` hoặc ngày sai; nên dùng `SPLIT(A2, \"/\")` để lấy động 3 phần bất kể 1 hay 2 chữ số!",
            "Sai. Vì hàm `DATE(2025, 8, 5)` hỗ trợ hoàn toàn chuẩn xác mọi ngày tháng từ 1 đến 9.",
            "Sai. Vì `VALUE(\"5\")` và `VALUE(\"8\")` đều chuyển sang số nguyên hợp lệ, chỉ lỗi khi chuỗi bị cắt dính dấu `/`.",
            "Sai. Vì 4 ký tự cuối của `'5/8/2025'` vẫn đúng là `'2025'`, lỗi xảy ra ở hai hàm `LEFT` và `MID`.",
        ],
    ),
    # ================= 12 CÂU SÁNG TẠO (difficulty = 6) =================
    (
        6,
        "Cột `Ngay_Ban` của Biti's Hunter chứa lẫn chuỗi dạng `'5/8/2025'` (1 chữ số) và `'25/11/2025'` (2 chữ số) theo chuẩn Việt Nam trên trang tính đang đặt Locale US. Công thức linh hoạt nào chuyển đổi chuẩn xác 100% cả hai dạng sang Date thật?",
        [
            "Tách 3 cột bằng `=SPLIT(A2, \"/\")` (ra Ngày, Tháng, Năm) rồi ghép lại bằng `=DATE(Nam, Thang, Ngay)`",
            "Dùng `=DATE(RIGHT(A2,4), MID(A2,4,2), LEFT(A2,2))` vì công thức này tự co giãn theo số chữ số",
            "Dùng `=DATEVALUE(A2)` trực tiếp trên Locale US vì `DATEVALUE` tự nhận diện ngày của Việt Nam",
            "Dùng `=VALUE(SUBSTITUTE(A2, \"/\", \"\"))` để biến ngày tháng thành số nguyên 8 chữ số tính toán",
        ],
        [
            "Đúng. Vì `SPLIT(A2, \"/\")` tách chuẩn xác 3 thành phần bất kể ngày/tháng có 1 hay 2 chữ số, sau đó `DATE(year, month, day)` tạo ngày chuẩn bất chấp cài đặt Locale!",
            "Sai. Vì `LEFT/MID` cắt theo vị trí cố định sẽ vỡ ngay ở `'5/8/2025'` do cắt dính dấu `/`.",
            "Sai. Vì ở Locale US, `DATEVALUE(\"25/11/2025\")` báo lỗi `#VALUE!` còn `DATEVALUE(\"5/8/2025\")` bị hiểu đảo thành ngày 8 tháng 5!",
            "Sai. Vì số nguyên `25112025` không phải kiểu Date nên không thể dùng `MONTH`, `YEAR` hay trừ hai ngày cho nhau.",
        ],
    ),
    (
        6,
        "Chuỗi giá tiền bẩn trong tệp xuất từ sàn TMĐT chứa đủ loại rác: `'  1.450.000 vnđ '`, `'890.000Đ'`, `' 650.000 VNĐ'`. Để viết MỘT công thức duy nhất xử lý sạch cả chữ hoa/thường lẫn dấu chấm và khoảng trắng về kiểu Number, thiết kế nào thông minh nhất?",
        [
            "Đưa hết về chữ thường bằng `LOWER`, xóa `'vnđ'`, `'đ'`, `'.'`, `' '` bằng `SUBSTITUTE` rồi bọc `VALUE`",
            "Viết riêng 4 trang tính khác nhau cho 4 kiểu viết hoa/thường của đơn vị tiền tệ để xử lý lẻ",
            "Dùng `=LEFT(A2, 7)` rồi áp định dạng tiền tệ Currency lên kết quả để thành kiểu số chuẩn",
            "Dùng `=PROPER(TRIM(A2))` rồi sao chép dán giá trị là toàn bộ tự động biến thành kiểu số",
        ],
        [
            "Đúng. Vì chuẩn hóa `LOWER` trước giúp chỉ cần xóa 1 dạng chữ thường `'vnđ'` và `'đ'` thay vì phải viết hàng loạt `SUBSTITUTE` phân biệt `VNĐ/vnđ/Đ/đ`, cực gọn và chống sót!",
            "Sai. Vì tách thành 4 trang tính gây rườm rà, khó bảo trì và mất tính thống nhất của pipeline làm sạch.",
            "Sai. Vì độ dài con số thay đổi (`1.450.000` vs `650.000`) nên `LEFT(A2, 7)` cắt sai giá trị và kết quả vẫn là chuỗi Text.",
            "Sai. Vì `PROPER(TRIM(...))` vẫn giữ nguyên chữ `'Vnđ'` và dấu chấm, không chuyển được sang kiểu số.",
        ],
    ),
    (
        6,
        "Bạn nhận cột `Thong_Tin_SP` dạng `'BTH-42 | Giày Hunter Nam | 899.000đ'` cần chuẩn hóa thành 3 cột sạch riêng biệt: `Ma_SKU` (chữ in hoa), `Ten_SP` (viết hoa đầu từ sạch khoảng trắng) và `Gia_Ban` (số nguyên). Thiết kế chuỗi bước xử lý trên Google Sheets nào tối ưu nhất?",
        [
            "Chèn cột trống -> Tách bằng `SPLIT(A2, \"|\")` -> Chuẩn hóa từng cột bằng `UPPER/PROPER/VALUE+SUBSTITUTE` -> Paste values only",
            "Dùng hàm `PROPER` cho toàn bộ chuỗi gốc trước -> Không cần tách cột -> Áp định dạng tiền tệ cho cả ô",
            "Chạy `Split text to columns` ngay đè lên các cột bên phải -> Sau đó xóa cột gốc rồi mới sửa lỗi",
            "Tách bằng dấu cách Space -> Xóa tất cả các cột có chữ số -> Giữ lại mỗi cột tên giày đầu tiên",
        ],
        [
            "Đúng. Vì tách cột trước khi áp đúng hàm đặc thù cho từng kiểu trường (Mã -> `UPPER`, Tên -> `PROPER(TRIM)`, Giá -> `VALUE(SUBSTITUTE)`) rồi dán giá trị tĩnh là quy trình chuẩn công nghiệp.",
            "Sai. Vì để gộp 3 thuộc tính trong 1 ô khiến không thể tính tổng giá bán hay phân nhóm theo mã SKU.",
            "Sai. Vì chạy `Split text to columns` mà không chèn cột trống sẽ ghi đè mất dữ liệu các cột kế bên.",
            "Sai. Vì tách theo dấu cách sẽ xé nát tên sản phẩm thành nhiều cột rời rạc và xóa mất mã lẫn giá bán.",
        ],
    ),
    (
        6,
        "Để xây dựng cột khóa định danh ghép chuẩn `Ma_Kenh_Nam_Thang` dạng `'SHOPEE_2025_04'` từ cột `Kenh` (`A2 = \" shopee \"`) và cột ngày hợp lệ `Ngay_Ban` (`B2 = 2025-04-18`), công thức tích hợp chuẩn hóa ngay trong 1 bước là gì?",
        [
            "Công thức `=UPPER(TRIM(A2)) & \"_\" & TEXT(B2, \"yyyy_mm\")` tạo khóa sạch đồng nhất",
            "Công thức `=A2 & \"_\" & YEAR(B2) & \"_\" & MONTH(B2)` để giữ nguyên mọi khoảng trắng gốc",
            "Công thức `=LOWER(A2) & DAY(B2)` để ghép tên kênh viết thường với số ngày trong tháng",
            "Công thức `=SPLIT(A2, \"_\") & DATEVALUE(B2)` để tạo khóa nối giữa kênh và ngày bán",
        ],
        [
            "Đúng. Vì `UPPER(TRIM(A2))` dọn dấu cách và in hoa thành `'SHOPEE'`, còn `TEXT(B2, \"yyyy_mm\")` tạo `'2025_04'` có số `0` đệm chuẩn xác (`04` thay vì `4`).",
            "Sai. Vì giữ dấu cách thừa và không đệm số `0` trước tháng 4 (`' shopee _2025_4'`) khiến khóa bị lệch độ dài và sai thứ tự sắp xếp.",
            "Sai. Vì dùng `LOWER` sai yêu cầu in hoa và lấy nhầm `DAY(B2)` thay vì năm và tháng.",
            "Sai. Vì `SPLIT` dùng để tách chứ không ghép, và `DATEVALUE` trên ô đã là Date sẽ báo lỗi `#VALUE!`.",
        ],
    ),
    (
        6,
        "Cột `Ten_Khach_Hang` chứa dữ liệu lẫn cả tên người bình thường (`'nguyễn văn an'`) lẫn tên công ty viết tắt (`'công ty tnhh abc'`). Nếu áp dụng `=PROPER(TRIM(A2))`, chữ `'tnhh'` bị thành `'Tnhh'` và `'abc'` thành `'Abc'`. Giải pháp nâng cao nào xử lý đẹp cả hai trường hợp?",
        [
            "Chạy `PROPER(TRIM(A2))` rồi bọc thêm `SUBSTITUTE` khôi phục các từ viết tắt phổ biến như `\"Tnhh\"`->`\"TNHH\"`",
            "Chuyển toàn bộ cột họ tên khách hàng sang `UPPER` viết in hoa toàn bộ để không bị sai chữ viết tắt",
            "Chuyển toàn bộ cột họ tên khách hàng sang `LOWER` viết thường toàn bộ cho thống nhất tuyệt đối",
            "Xóa toàn bộ các đơn hàng của khách hàng doanh nghiệp để chỉ giữ lại khách hàng cá nhân đơn giản",
        ],
        [
            "Đúng. Vì kết hợp `PROPER(TRIM(...))` để chuẩn hóa đại đa số từ rồi lồng `SUBSTITUTE` cho các cụm viết tắt chuẩn (`TNHH`, `CP`, `TP.HCM`) vừa tự động vừa chuẩn ngôn ngữ Việt.",
            "Sai. Vì viết in hoa toàn bộ tên cá nhân khiến báo cáo chăm sóc khách hàng và gửi email cá nhân hóa thiếu tự nhiên.",
            "Sai. Vì viết thường toàn bộ danh từ riêng là sai quy chuẩn chính tả tiếng Việt.",
            "Sai. Vì xóa đơn hàng khách doanh nghiệp sẽ làm mất nguồn doanh thu B2B rất quan trọng của công ty.",
        ],
    ),
    (
        6,
        "Trong quá trình dọn dữ liệu 5.000 dòng, bạn phát hiện một số công thức `=DATEVALUE(A2)` trả về lỗi `#VALUE!` do có vài ô ngày gốc bị ghi chữ `'Chưa xác định'`. Để công thức không làm bẩn cả cột bằng mã lỗi `#VALUE!` mà hiển thị rõ ràng nhãn `'LỖI_NGÀY'` nhằm dễ lọc xử lý, bạn nên bọc thêm hàm nào?",
        [
            "Bọc `=IFERROR(DATEVALUE(A2), \"LỖI_NGÀY\")` để bắt gọn mọi dòng lỗi vào một nhãn duy nhất",
            "Bọc `=TRIM(DATEVALUE(A2))` để tự động xóa hết các mã lỗi `#VALUE!` khỏi cột kết quả",
            "Bọc `=UPPER(DATEVALUE(A2))` để đổi lỗi `#VALUE!` thành ngày hiện tại của hệ thống",
            "Bọc `=VALUE(DATEVALUE(A2))` để ép chuỗi `'Chưa xác định'` biến thành ngày `01/01/2025`",
        ],
        [
            "Đúng. Vì `IFERROR` bẫy chính xác mọi giá trị không chuyển đổi được sang nhãn `'LỖI_NGÀY'`, giúp lọc nhanh 100% các bản ghi cần đối soát mà bảng vẫn gọn gàng.",
            "Sai. Vì `TRIM` không bẫy được lỗi `#VALUE!`; truyền lỗi vào `TRIM` vẫn trả ra nguyên lỗi `#VALUE!`.",
            "Sai. Vì `UPPER` không chặn lỗi `#VALUE!` và không có khả năng trả về ngày hiện tại.",
            "Sai. Vì lồng `VALUE` bên ngoài lỗi `#VALUE!` vẫn trả về `#VALUE!`, không thể ép chữ `'Chưa xác định'` thành ngày.",
        ],
    ),
    (
        6,
        "Cột `Ma_Don_Goc` chứa các mã có độ dài khác nhau nhưng luôn nằm giữa hai dấu gạch ngang như `'VN-DH202509-HN'` và `'VN-DH99-TPHCM'`. Làm thế nào để trích xuất chính xác phần giữa (`DH202509`, `DH99`) vào duy nhất 1 cột mà không làm tràn sang nhiều cột bên cạnh?",
        [
            "Dùng công thức `=INDEX(SPLIT(A2, \"-\"), 2)` để tách trong bộ nhớ và lấy đúng phần tử thứ 2",
            "Dùng công thức `=MID(A2, 4, 8)` để cắt cố định 8 ký tự cho mọi dòng mã đơn hàng",
            "Dùng công thức `=LEFT(A2, 8)` rồi xóa 3 ký tự đầu tiên bằng công cụ Find & Replace",
            "Dùng công thức `=RIGHT(A2, 6)` vì mọi mã đơn hàng luôn dài chính xác 6 ký tự chuẩn",
        ],
        [
            "Đúng. Vì `INDEX(SPLIT(A2, \"-\"), 2)` tận dụng `SPLIT` linh hoạt theo dấu `-` bất kể độ dài rồi chọn đúng phần tử thứ 2 ngay trong 1 ô duy nhất, không lo tràn lỗi `#REF!`!",
            "Sai. Vì ở dòng `'VN-DH99-TPHCM'`, `MID(A2, 4, 8)` sẽ lấy lấn sang phần tỉnh thành `'DH99-TPH'`.",
            "Sai. Vì độ dài phần giữa không cố định nên cắt 8 ký tự từ trái sẽ lấy thiếu ở mã dài và thừa ở mã ngắn.",
            "Sai. Vì phần mã nằm ở giữa chứ không phải cuối chuỗi, và độ dài cũng không cố định 6 ký tự.",
        ],
    ),
    (
        6,
        "Bạn muốn thiết kế một công thức tự động chuẩn hóa cột `Ho_Ten` và đồng thời tạo cột kiểm tra nhanh `Trang_Thai_Sach` báo `'OK'` nếu ô đã hết dấu cách đầu/cuối và không còn dấu cách kép. Công thức kiểm tra nào phát hiện chính xác những ô CHƯA sạch khoảng trắng?",
        [
            "Dùng `=IF(A2=TRIM(A2), \"OK\", \"CẦN_DỌN\")` để so sánh chuỗi gốc với bản đã `TRIM`",
            "Dùng `=IF(UPPER(A2)=A2, \"OK\", \"CẦN_DỌN\")` để kiểm tra xem chuỗi có dấu cách kép không",
            "Dùng `=IF(ISNUMBER(A2), \"OK\", \"CẦN_DỌN\")` để kiểm tra họ tên có khoảng trắng thừa không",
            "Dùng `=IF(LEFT(A2,1)=\"A\", \"OK\", \"CẦN_DỌN\")` để kiểm tra khoảng trắng ở hai đầu chuỗi",
        ],
        [
            "Đúng. Vì nếu ô gốc `A2` sạch khoảng trắng hoàn toàn thì `A2` phải trùng khớp tuyệt đối với `TRIM(A2)`; bất kỳ sai khác nào đều lập tức bị gắn cờ `'CẦN_DỌN'`!",
            "Sai. Vì so sánh với `UPPER(A2)` chỉ kiểm tra xem chuỗi có viết in hoa hết hay không, không kiểm tra dấu cách thừa.",
            "Sai. Vì họ tên là văn bản nên `ISNUMBER(A2)` luôn trả về `FALSE` bất kể sạch hay bẩn.",
            "Sai. Vì kiểm tra chữ cái đầu có phải `'A'` không liên quan gì đến khoảng trắng thừa ở đầu, giữa hay cuối chuỗi.",
        ],
    ),
    (
        6,
        "Để đảm bảo các hàm xử lý chuỗi và ngày tháng trong tab `02_Clean_Data` không làm nặng trang tính 20.000 dòng và tránh mất dữ liệu khi xóa các cột nháp, quy trình khép kín chuẩn SOP sau khi viết xong công thức là gì?",
        [
            "Kiểm tra 0 lỗi `#VALUE!/#REF!` -> Đối chiếu mẫu với Raw -> Copy -> Paste values only -> Xóa cột nháp -> Áp định dạng chuẩn",
            "Viết xong công thức ở dòng 2 -> Xóa ngay cột gốc trước khi sao chép công thức xuống dòng 20.000",
            "Giữ nguyên song song cả 15 cột nháp công thức động và ẩn chúng đi vĩnh viễn không dán giá trị",
            "Chuyển toàn bộ 20.000 dòng đã làm sạch thành ảnh chụp màn hình gửi báo cáo nhằm làm nhẹ tệp",
        ],
        [
            "Đúng. Vì nghiệm thu 0 lỗi và đối chiếu mẫu trước khi `Paste values only` giúp khóa chặt dữ liệu sạch, nhẹ hiệu năng và loại bỏ gọn các cột trung gian mà không vỡ `#REF!`.",
            "Sai. Vì xóa cột gốc trước khi kéo và dán giá trị tĩnh sẽ phá hủy toàn bộ công thức bằng lỗi `#REF!`.",
            "Sai. Vì giữ hàng trăm nghìn công thức chuỗi động trên 20.000 dòng làm Google Sheets tính toán lại liên tục gây giật lag nặng.",
            "Sai. Vì chuyển bảng sang ảnh chụp làm mất hoàn toàn khả năng tính toán, lọc và vẽ Pivot Table.",
        ],
    ),
    (
        6,
        "Cột `Ma_Khach_Hang` yêu cầu chuẩn cố định 8 ký tự dạng `'KH000045'`, nhưng dữ liệu nhập thô hiện đang chỉ lưu các số thứ tự ngắn như `7`, `45`, `1205`. Công thức Google Sheets nào đệm số `0` tự động và thêm tiền tố `'KH'` gọn gàng nhất?",
        [
            "Công thức `=\"KH\" & TEXT(A2, \"000000\")` tự động đệm đủ 6 chữ số sau tiền tố `KH`",
            "Công thức `=\"KH0000\" & A2` vì mọi số thứ tự đều chỉ có đúng 2 chữ số như `45`",
            "Công thức `=PROPER(\"kh\" & A2)` để tự động chèn đủ số `0` vào giữa mã khách hàng",
            "Công thức `=LEFT(\"KH000000\", 8) + A2` để cộng trực tiếp số thứ tự vào chuỗi tiền tố",
        ],
        [
            "Đúng. Vì `TEXT(A2, \"000000\")` tự động đệm đúng số lượng chữ số `0` cần thiết (`7` -> `000007`, `45` -> `000045`, `1205` -> `001205`), tạo mã đồng nhất đúng 8 ký tự!",
            "Sai. Vì ghép cứng `\"KH0000\" & A2` sẽ cho ra độ dài lệch nhau (`KH00007` 7 ký tự, `KH00001205` 10 ký tự).",
            "Sai. Vì `PROPER` chỉ viết hoa chữ cái đầu, không hề có chức năng đệm số `0`.",
            "Sai. Vì dùng dấu `+` cộng chuỗi `'KH000000'` với số sẽ lập tức báo lỗi `#VALUE!`.",
        ],
    ),
    (
        6,
        "Một bộ dữ liệu đa quốc gia chứa cột `Ngay_Giao` theo chuẩn Mỹ `'03/25/2025'` xen kẽ với cột `Gia_USD` dạng `'$1,250.50'`. Trước khi làm sạch bằng `DATEVALUE` và `VALUE`, thiết lập môi trường đầu tiên bạn cần kiểm tra trên Google Sheets là gì?",
        [
            "Kiểm tra `File -> Settings -> Locale` đặt về `United States` để khớp định dạng `MM/DD/YYYY` và dấu thập phân `.`",
            "Đổi `File -> Settings -> Locale` sang `Vietnam` để tự động quy đổi đô la Mỹ sang tiền đồng Việt Nam",
            "Đổi múi giờ (Time zone) sang Châu Âu để mọi ký hiệu đô la `$` tự động biến mất khỏi cột giá",
            "Chuyển ngôn ngữ trình duyệt sang tiếng Anh mà không cần quan tâm đến cài đặt Locale của trang tính",
        ],
        [
            "Đúng. Vì Locale quyết định trực tiếp cách Google Sheets phân tích ngày (`MM/DD` vs `DD/MM`) và dấu thập phân (`.` vs `,`); đặt khớp `United States` giúp `DATEVALUE` và `VALUE` chạy mượt mà.",
            "Sai. Vì đổi Locale không bao giờ tự quy đổi tỷ giá USD sang VNĐ mà còn khiến `'03/25/2025'` và `'$1,250.50'` bị lỗi phân tích nghiêm trọng.",
            "Sai. Vì múi giờ không xóa ký hiệu tiền tệ `$` và không điều chỉnh quy tắc dấu thập phân của trang tính.",
            "Sai. Vì ngôn ngữ giao diện trình duyệt khác với cài đặt Locale của từng tệp Google Sheets.",
        ],
    ),
    (
        6,
        "Cột `Ghi_Chu_Don` chứa dòng chữ lẫn lộn mã giảm giá như `'Khách quen - Mã: SALE20 - Giao giờ hành chính'`. Nếu cấu trúc luôn có cụm `'Mã: '` đứng trước mã dài đúng 6 ký tự, thiết kế công thức kết hợp nào trích xuất chính xác `'SALE20'` bất kể đoạn văn phía trước dài hay ngắn?",
        [
            "Dùng `=MID(A2, FIND(\"Mã: \", A2) + 4, 6)` định vị động vị trí `'Mã: '` rồi lấy 6 ký tự sau đó",
            "Dùng `=MID(A2, 18, 6)` vì ở dòng ví dụ đầu tiên chữ `'SALE20'` nằm đúng tại vị trí thứ 18",
            "Dùng `=RIGHT(A2, 6)` để cắt lấy 6 ký tự nằm ở cuối cùng của toàn bộ câu ghi chú đơn hàng",
            "Dùng `=UPPER(TRIM(A2))` để tự động lọc riêng những từ viết in hoa trong câu ghi chú ra ngoài",
        ],
        [
            "Đúng. Vì `FIND(\"Mã: \", A2)` xác định động tọa độ bắt đầu của `'Mã: '` bất kể đoạn văn trước dài bao nhiêu, cộng 4 ký tự độ dài nhãn `'Mã: '` để `MID` lấy trọn vẹn 6 ký tự `'SALE20'`!",
            "Sai. Vì nếu dòng khác ghi `'Khách VIP thân thiết - Mã: SALE20'` thì vị trí thứ 18 sẽ bị trượt hoàn toàn sai chữ.",
            "Sai. Vì `RIGHT(A2, 6)` lấy ra chữ `' chính'` ở cuối câu thay vì mã giảm giá nằm ở giữa.",
            "Sai. Vì `UPPER(TRIM(A2))` in hoa toàn bộ cả câu ghi chú chứ không trích riêng mã khuyến mãi.",
        ],
    ),
]


def run():
    p1, c1 = build_lesson_quiz(f"{S04_DIR}\\DA101_S04_L01_Quiz.xlsx", S04_L01, seed=4041)
    p2, c2 = build_lesson_quiz(f"{S04_DIR}\\DA101_S04_L02_Quiz.xlsx", S04_L02, seed=4042)
    p3, c3 = build_lesson_quiz(f"{S04_DIR}\\DA101_S04_L03_Quiz.xlsx", S04_L03, seed=4043)
    p4, c4 = build_exit_quiz(f"{S04_DIR}\\DA101_S04_Exit_Quiz.xlsx", S04_EXIT, counts=(11, 10, 12, 12), seed=4049)
    print("S04 DONE:", dict(c1), dict(c2), dict(c3), dict(c4))


if __name__ == "__main__":
    run()

# -*- coding: utf-8 -*-
"""
Session 02 - Tổ chức và làm sạch dữ liệu
- DA101_S02_L01_Quiz.xlsx (5 câu)
- DA101_S02_L02_Quiz.xlsx (5 câu)
- DA101_S02_L03_Quiz.xlsx (5 câu)
- DA101_S02_Exit_Quiz.xlsx (45 câu: 18x10, 15x11, 12x6)
"""

from quiz_engine import build_lesson_quiz, build_exit_quiz

S02_DIR = r"Session 02 - Tổ chức và làm sạch dữ liệu\Quiz"

S02_L01 = [
    # Q1 - Thông hiểu
    (
        "Trong một bảng quản lý đơn hàng chuẩn trên Google Sheets của Coolmate, mỗi dòng thể hiện một đơn hàng cụ thể và mỗi cột thể hiện một thuộc tính như Ngày đặt, Kênh bán, Doanh thu. Ba thành phần cấu trúc tương ứng là gì?",
        [
            "Dòng là Bản ghi (Record), cột là Trường (Field), dòng 1 là Tiêu đề (Header)",
            "Dòng là Trường (Field), cột là Bản ghi (Record), dòng cuối là Tiêu đề (Header)",
            "Dòng là Chỉ số (Metric), cột là Khóa ngoại, dòng 2 là Dòng tổng cộng chuẩn",
            "Dòng là Bảng tính (Sheet), cột là Bộ lọc (Filter), dòng 1 là Dòng ghi chú",
        ],
    ),
    # Q2 - Vận dụng
    (
        "Khi nhập tệp CSV giao dịch bán lẻ vào Google Sheets để bắt đầu quy trình làm sạch, nguyên tắc tổ chức trang tính bắt buộc nào cần thực hiện ngay trước khi sửa bất kỳ ô dữ liệu nào?",
        [
            "Giữ nguyên tab gốc 01_Raw_Data và nhân bản sang tab 02_Clean_Data để sửa",
            "Sửa trực tiếp trên tab gốc và xóa luôn tệp CSV tải lên để tiết kiệm dung lượng",
            "Gộp 3 dòng đầu tiên làm tiêu đề trang trí rồi mới chèn thêm dòng tổng cộng",
            "Chuyển toàn bộ cột số tiền sang định dạng văn bản thuần để không bị đổi số",
        ],
    ),
    # Q3 - Vận dụng
    (
        "Một bảng dữ liệu nhân sự lưu cột 'Số điện thoại' như `0912345678` nhưng khi nhập vào Google Sheets lại bị mất số `0` ở đầu thành `912345678`. Kiểu dữ liệu và cách lưu chuẩn cho cột này là gì?",
        [
            "Định dạng Plain text (Văn bản thuần) vì số điện thoại là mã định danh",
            "Định dạng Currency (Tiền tệ) để hệ thống tự thêm dấu phân cách hàng nghìn",
            "Định dạng Number (Số nguyên) vì số điện thoại chỉ chứa các chữ số 0–9",
            "Định dạng Date (Ngày tháng) để giữ đủ 10 ký tự cố định không bị rút gọn",
        ],
    ),
    # Q4 - Phân tích
    (
        "Nhân viên vận hành tạo bảng báo cáo bán hàng có gộp ô (Merge cells) ở cột 'Khu vực' cho các dòng chung miền Bắc và chèn dòng 'Tổng miền' xen giữa bảng. Khi áp dụng Sort hoặc Pivot Table, lỗi cấu trúc nào sẽ phát sinh?",
        [
            "Sắp xếp sai lệch bản ghi, mất nhãn khu vực và cộng trùng dòng Tổng miền",
            "Google Sheets tự động tách ô gộp và bỏ qua hoàn toàn các dòng Tổng miền",
            "Chỉ ảnh hưởng màu nền ô còn kết quả hàm SUM và bộ lọc vẫn đúng hoàn toàn",
            "Hệ thống tự động chuyển đổi bảng dữ liệu sang định dạng tệp PDF chỉ đọc",
        ],
    ),
    # Q5 - Phân tích
    (
        "Trong Google Sheets, cột 'Đơn giá' có các ô nằm căn lề phải (như `250000`) xen lẫn các ô căn lề trái (như `250.000đ`). Dấu hiệu căn lề mặc định này tiết lộ vấn đề kiểu dữ liệu nghiêm trọng nào?",
        [
            "Các ô căn lề trái đang bị hiểu là văn bản nên hàm SUM sẽ bỏ qua chúng",
            "Các ô căn lề phải đang bị lỗi định dạng nên không thể thực hiện phép nhân",
            "Cột Đơn giá đang bị khóa quyền chỉnh sửa bởi quản trị viên hệ thống",
            "Sự khác biệt căn lề chỉ mang tính thẩm mỹ và không ảnh hưởng công thức",
        ],
    ),
]

S02_L02 = [
    # Q1 - Thông hiểu
    (
        "Trong quá trình kiểm tra tệp dữ liệu đơn hàng trước phân tích, các giá trị như `'HN'`, `'Ha Noi'`, `'Hà Nội'` và `'ha noi'` cùng xuất hiện trong cột Tỉnh/Thành. Đây là biểu hiện đặc trưng của nhóm lỗi dữ liệu nào?",
        [
            "Lỗi không nhất quán (Inconsistent Data) về quy ước chính tả và chữ hoa",
            "Lỗi dữ liệu thiếu (Missing Data) do người nhập bỏ trống thông tin địa chỉ",
            "Lỗi trùng lặp bản ghi (Duplicate Records) do hệ thống ghi nhận đơn hai lần",
            "Lỗi dữ liệu không hợp lệ (Invalid Data) vì Hà Nội không thuộc Việt Nam",
        ],
    ),
    # Q2 - Vận dụng
    (
        "Khi kiểm tra 5.000 dòng đơn hàng thời trang, chuyên viên phát hiện hai dòng có cùng `Order_ID = CM20250411`, giống hệt tên khách, ngày đặt, sản phẩm và giá trị tiền. Đây là lỗi gì và tác hại trực tiếp là gì?",
        [
            "Lỗi trùng lặp bản ghi, gây tính thừa doanh thu và sai số lượng đơn hàng",
            "Lỗi sai kiểu dữ liệu, khiến Google Sheets báo lỗi công thức không chạy được",
            "Lỗi thiếu dữ liệu, làm giảm tổng doanh thu thực tế của tháng đang báo cáo",
            "Lỗi giá trị ngoại lai, chứng tỏ khách hàng mua đơn có giá trị quá lớn",
        ],
    ),
    # Q3 - Vận dụng
    (
        "Cột 'Số lượng mua' xuất hiện giá trị `-3`, còn cột 'Tuổi khách hàng' xuất hiện giá trị `215`. Hai sai sót này thuộc nhóm lỗi dữ liệu nào trong 5 nhóm lỗi phổ biến?",
        [
            "Dữ liệu không hợp lệ (Invalid Data) vi phạm quy tắc logic nghiệp vụ thực tế",
            "Dữ liệu thiếu (Missing Data) do cảm biến ghi nhận bị ngắt kết nối tạm thời",
            "Dữ liệu không nhất quán (Inconsistent) do viết tắt khác nhau giữa các kênh",
            "Dữ liệu trùng lặp (Duplicates) do nhập tệp CSV hai lần liên tiếp vào bảng",
        ],
    ),
    # Q4 - Phân tích
    (
        "Tệp khách hàng có 120 ô trống ở cột 'Mã giảm giá' và 15 ô trống ở cột 'Doanh thu'. Tại sao chuyên viên không được áp dụng cùng một cách xử lý (như xóa dòng) cho cả hai loại ô trống này?",
        [
            "Trống mã giảm giá có thể hợp lệ (không dùng mã), còn trống doanh thu là lỗi",
            "Ô trống mã giảm giá luôn gây lỗi công thức SUM, còn trống doanh thu thì không",
            "Phải xóa toàn bộ 135 dòng trống để bảng dữ liệu đẹp và gọn hơn khi báo cáo",
            "Cả hai cột đều phải điền tự động bằng số 0 mà không cần kiểm tra nguồn gốc",
        ],
    ),
    # Q5 - Phân tích
    (
        "Một bảng dữ liệu có hai dòng mang cùng mã `Order_ID = DH099`, nhưng dòng 1 là sản phẩm Áo Polo (299.000đ) và dòng 2 là Quần Short (249.000đ). Nếu vội kết luận đây là lỗi trùng lặp và xóa dòng 2 thì sai lầm nghiệp vụ gì xảy ra?",
        [
            "Xóa nhầm dòng chi tiết sản phẩm trong cùng một đơn hàng nhiều món",
            "Xóa đúng bản ghi trùng lặp nên giúp tổng doanh thu chính xác hơn hẳn",
            "Làm thay đổi kiểu dữ liệu của cột mã đơn hàng từ văn bản sang số thực",
            "Giúp cột Order_ID tự động chuyển sang trạng thái đã sắp xếp tăng dần",
        ],
    ),
]

S02_L03 = [
    # Q1 - Thông hiểu
    (
        "Trên Google Sheets, công cụ nào cho phép thiết lập danh sách thả xuống (Dropdown) như `Hoàn thành, Đang giao, Đã hủy` và chặn người dùng nhập sai ngay từ lúc gõ dữ liệu vào ô?",
        [
            "Data Validation (Xác thực dữ liệu) kết hợp tùy chọn Reject the input",
            "Conditional Formatting (Định dạng có điều kiện) với màu nền cảnh báo",
            "Remove Duplicates (Xóa trùng lặp) trong nhóm tính năng Data cleanup",
            "Create a filter (Tạo bộ lọc) trên hàng tiêu đề của bảng tính làm việc",
        ],
    ),
    # Q2 - Vận dụng
    (
        "Chuyên viên muốn chuẩn hóa toàn bộ chữ `'HN'` thành `'Hà Nội'` ở cột Thành phố bằng `Find and Replace (Ctrl + H)`, nhưng lo ngại từ `'TNHH'` hoặc `'KHN01'` cũng bị thay nhầm thành `'TNHà NộiH'`. Tùy chọn nào bắt buộc phải tích chọn?",
        [
            "Match entire cell contents (Khớp toàn bộ nội dung ô) và chọn đúng vùng cột",
            "Search using regular expressions trên toàn bộ mọi trang tính trong tệp",
            "Also search within formulas để tự động đổi cả công thức trên các tab khác",
            "Match case trên toàn bộ bảng tính mà không cần giới hạn phạm vi cột",
        ],
    ),
    # Q3 - Vận dụng
    (
        "Để tự động tô màu đỏ các ô bị trùng lặp trong cột mã đơn hàng `A2:A500` nhằm kiểm tra trực quan trước khi xóa, chuyên viên nên dùng công thức tùy chỉnh nào trong Conditional Formatting?",
        [
            "=COUNTIF($A$2:$A$500, A2)>1 áp dụng cho vùng dữ liệu A2:A500",
            "=SUMIF($A$2:$A$500, A2)>1 áp dụng cho vùng dữ liệu A2:A500",
            "=AVERAGE($A$2:$A$500)=A2 áp dụng cho vùng dữ liệu A2:A500",
            "=ISBLANK($A$2:$A$500) áp dụng cho vùng dữ liệu A2:A500",
        ],
    ),
    # Q4 - Phân tích
    (
        "Một bạn chỉ bôi đen duy nhất cột `Doanh_Thu` (cột E) rồi chọn `Sort range A -> Z` thay vì chọn toàn bộ bảng `A1:H500`. Hậu quả phá hủy dữ liệu nghiêm trọng nào sẽ xảy ra ngay lập tức?",
        [
            "Chỉ cột Doanh thu đảo thứ tự, làm lệch hoàn toàn dữ liệu với các cột còn lại",
            "Google Sheets tự động mở rộng vùng chọn sang toàn bộ 8 cột trước khi sắp xếp",
            "Các dòng dữ liệu có giá trị trống sẽ tự động bị xóa vĩnh viễn khỏi bảng tính",
            "Công thức ở dòng tiêu đề bị chuyển xuống dòng cuối cùng của trang tính",
        ],
    ),
    # Q5 - Phân tích
    (
        "Khi sử dụng `Data -> Data cleanup -> Remove duplicates` trên bảng có 8 cột (trong đó có `Order_ID` ở cột A và `Product_SKU` ở cột D), việc tích chọn 'Select all' khác gì so với chỉ tích chọn duy nhất cột `Order_ID`?",
        [
            "Select all chỉ xóa dòng giống hệt cả 8 cột; chọn Order_ID xóa mọi dòng trùng mã",
            "Select all xóa sạch toàn bộ bảng dữ liệu; chọn Order_ID chỉ tô màu cảnh báo",
            "Cả hai lựa chọn luôn cho kết quả số dòng bị xóa giống hệt nhau trong mọi bảng",
            "Chỉ chọn Order_ID sẽ giữ lại dòng trùng cuối cùng thay vì dòng xuất hiện đầu",
        ],
    ),
]

S02_EXIT = [
    # ================= 18 CÂU VẬN DỤNG (difficulty = 10) =================
    (
        10,
        "Khi nhập tệp `coolmate_raw_orders.csv` có nhiều lỗi định dạng ngày và số vào Google Sheets để tự kiểm tra và làm sạch thủ công, thiết lập 'Convert text to numbers, dates, and formulas' trong hộp thoại Import nên chọn thế nào?",
        [
            "Chọn No để giữ nguyên trạng dữ liệu thô, tránh hệ thống tự chuyển sai ngày",
            "Chọn Yes để Google Sheets tự động sửa hết mọi lỗi chính tả và trùng lặp",
            "Chọn Separator là Space để tách mọi từ trong tên sản phẩm sang cột riêng",
            "Chọn Insert new sheet rồi xóa ngay toàn bộ dòng tiêu đề ở hàng đầu tiên",
        ],
        [
            "Đúng. Vì chọn No giữ nguyên bản dữ liệu gốc, giúp ngăn Google Sheets hiểu nhầm ngày DD/MM thành MM/DD theo Locale.",
            "Sai. Vì thiết lập Import không thể tự sửa lỗi chính tả, dữ liệu không nhất quán hay xóa dòng trùng lặp.",
            "Sai. Vì tệp CSV phân cách bằng dấu phẩy; chọn dấu cách sẽ làm vỡ tung cấu trúc cột của bảng dữ liệu.",
            "Sai. Vì dòng tiêu đề (Header) là thành phần bắt buộc để định danh các trường dữ liệu trong bảng chuẩn.",
        ],
    ),
    (
        10,
        "Một bảng dữ liệu bán hàng có 1.200 dòng khiến người xem liên tục bị khuất dòng tiêu đề cột khi kéo chuột xuống dưới. Thao tác chuẩn trên Google Sheets để luôn hiển thị dòng 1 là gì?",
        [
            "Chọn View -> Freeze -> 1 row để cố định dòng tiêu đề đầu tiên khi cuộn",
            "Chọn Format -> Merge cells trên toàn bộ dòng 1 để làm nổi bật tiêu đề",
            "Chèn thêm dòng tiêu đề lặp lại sau mỗi 50 dòng dữ liệu trong bảng tính",
            "Sử dụng Data -> Create a filter để tự động ẩn toàn bộ 1.000 dòng phía dưới",
        ],
        [
            "Đúng. Vì chức năng Freeze 1 row khóa cố định dòng tiêu đề trên cùng mà không làm thay đổi cấu trúc dữ liệu bảng.",
            "Sai. Vì gộp ô dòng tiêu đề phá vỡ cấu trúc bảng chuẩn và không giúp dòng tiêu đề đứng yên khi cuộn trang.",
            "Sai. Vì lặp lại dòng tiêu đề xen giữa bảng làm hỏng thao tác Sort, Filter và Pivot Table.",
            "Sai. Vì Create a filter dùng để lọc và sắp xếp dữ liệu chứ không có chức năng cố định dòng tiêu đề khi cuộn.",
        ],
    ),
    (
        10,
        "Cột 'Mã bưu chính' có các giá trị `00120`, `04500`, `08910` cần giữ nguyên chữ số `0` đứng đầu để đối khớp với hệ thống giao vận. Cách nhập và định dạng chuẩn trên Google Sheets là gì?",
        [
            "Đặt định dạng cột là Plain text hoặc thêm dấu nháy đơn trước khi nhập",
            "Đặt định dạng cột là Automatic để bảng tính tự đoán chiều dài mã chuẩn",
            "Đặt định dạng cột là Financial để tự động thêm hai chữ số thập phân sau",
            "Nhân toàn bộ cột mã bưu chính với 10 để giữ lại độ dài đủ 5 ký tự số",
        ],
        [
            "Đúng. Vì định dạng Plain text (hoặc dấu `'`) lưu mã định danh dưới dạng chuỗi nên không làm rơi chữ số 0 ở đầu.",
            "Sai. Vì chế độ Automatic tự hiểu chuỗi toàn chữ số là kiểu Number và lập tức cắt bỏ các số 0 đứng đầu.",
            "Sai. Vì định dạng Financial biến mã bưu chính thành giá trị tiền tệ có dấu phẩy và thập phân, sai bản chất mã.",
            "Sai. Vì nhân 10 làm thay đổi hoàn toàn giá trị mã bưu chính thực tế và làm hỏng đối chiếu giao vận.",
        ],
    ),
    (
        10,
        "Chuyên viên muốn nhanh chóng tìm tất cả các đơn hàng bị bỏ trống cột 'Khu vực giao hàng' trong bảng 3.000 dòng để gửi lại bộ phận vận hành bổ sung. Cách làm nhanh và an toàn nhất là gì?",
        [
            "Bật Filter cho cả bảng, mở phễu cột Khu vực và chỉ tích chọn (Blanks)",
            "Cuộn chuột đọc thủ công từng dòng từ dòng 2 đến dòng 3.001 rồi ghi ra giấy",
            "Chạy Remove duplicates trên cột Khu vực để hệ thống gom các ô bị trống",
            "Xóa ngay cột Khu vực vì có chứa ô trống không thể giữ lại trong bảng",
        ],
        [
            "Đúng. Vì bộ lọc Filter với tùy chọn (Blanks) lọc tức thì 100% các bản ghi thiếu khu vực mà không làm xáo trộn bảng.",
            "Sai. Vì rà soát thủ công 3.000 dòng cực kỳ tốn thời gian và rất dễ bỏ sót nhiều dòng dữ liệu trống.",
            "Sai. Vì Remove duplicates dùng để xóa bản ghi trùng lặp, hoàn toàn không dùng để liệt kê danh sách các dòng bị trống.",
            "Sai. Vì xóa cả cột Khu vực sẽ làm mất dữ liệu hợp lệ của phần lớn đơn hàng còn lại trong bảng.",
        ],
    ),
    (
        10,
        "Bảng giao dịch của một chuỗi bán lẻ có cột 'Số lượng' bị lẫn một số giá trị âm (`-1`, `-4`) do lỗi đồng bộ máy quét. Quy tắc Conditional Formatting nào giúp tự động bôi đỏ các ô lỗi này?",
        [
            "Chọn cột Số lượng -> Format cells if: Less than -> nhập giá trị 0",
            "Chọn cột Số lượng -> Format cells if: Is not empty -> chọn màu đỏ",
            "Chọn cột Số lượng -> Format cells if: Greater than -> nhập giá trị 0",
            "Chọn cột Số lượng -> Format cells if: Text contains -> nhập chữ âm",
        ],
        [
            "Đúng. Vì điều kiện Less than 0 phát hiện chính xác mọi số lượng âm bất hợp lệ trong cột định lượng.",
            "Sai. Vì Is not empty sẽ bôi đỏ toàn bộ các ô có dữ liệu, bao gồm cả hàng nghìn đơn hàng hợp lệ.",
            "Sai. Vì Greater than 0 sẽ tô màu toàn bộ các đơn hàng có số lượng dương hợp lệ thay vì tô màu lỗi.",
            "Sai. Vì giá trị `-1`, `-4` là số âm chứ không chứa chữ 'âm' nên điều kiện Text contains không bắt được.",
        ],
    ),
    (
        10,
        "Bộ phận nhập liệu thường xuyên gõ sai tên 4 kênh bán hàng (`Shopee`, `Lazada`, `TikTok Shop`, `Website`) thành nhiều kiểu viết tắt khác nhau. Công cụ nào ngăn lỗi này tái diễn ở các dòng nhập mới?",
        [
            "Thiết lập Data Validation dạng Dropdown gồm 4 kênh và bật Reject input",
            "Bật Filter và sắp xếp cột Kênh bán hàng theo thứ tự bảng chữ cái A–Z",
            "Tô màu vàng bằng Conditional Formatting cho những ô có chứa chữ Shopee",
            "Chạy Find and Replace một lần duy nhất cho các ô trống bên dưới bảng",
        ],
        [
            "Đúng. Vì Data Validation dạng Dropdown kèm Reject input bắt buộc người nhập chọn đúng 1 trong 4 giá trị chuẩn.",
            "Sai. Vì Filter và Sort chỉ sắp xếp lại dữ liệu đã nhập, hoàn toàn không chặn được thao tác gõ sai mới.",
            "Sai. Vì Conditional Formatting chỉ đổi màu hiển thị chứ không ngăn cản người dùng nhập chuỗi sai quy ước.",
            "Sai. Vì Find and Replace chỉ sửa dữ liệu hiện có, không thiết lập được rào chắn kiểm soát cho các dòng nhập về sau.",
        ],
    ),
    (
        10,
        "Trong bảng đơn hàng Coolmate, cột 'Trạng thái' đang lẫn lộn `'Hoan thanh'`, `'hoàn thành'` và `'Done'`. Quy trình chuẩn hóa nhanh toàn bộ về `'Hoàn thành'` bằng công cụ cơ bản trên Google Sheets là gì?",
        [
            "Lọc danh sách giá trị duy nhất trong Filter rồi dùng Find & Replace từng biến thể",
            "Xóa hết mọi dòng có chữ 'Done' và 'Hoan thanh' khỏi bảng đơn hàng gốc",
            "Dùng công cụ Remove duplicates trên cột Trạng thái để giữ lại 1 dòng duy nhất",
            "Áp dụng định dạng Currency lên cột Trạng thái để đồng bộ chữ viết tiếng Việt",
        ],
        [
            "Đúng. Vì xem danh sách giá trị trong Filter giúp nhận diện đủ các biến thể lỗi, sau đó Find & Replace chuẩn hóa gọn về 1 chuẩn.",
            "Sai. Vì các đơn hàng ghi 'Done' hoặc 'Hoan thanh' vẫn là đơn hoàn thành thật; xóa đi sẽ làm mất doanh thu lớn.",
            "Sai. Vì chạy Remove duplicates chỉ trên cột Trạng thái sẽ xóa sạch gần hết bảng, chỉ chừa lại vài dòng đại diện.",
            "Sai. Vì định dạng Currency dành cho số tiền tệ, không có tác dụng chuẩn hóa chính tả chuỗi văn bản.",
        ],
    ),
    (
        10,
        "Một bảng tính đang lưu tên khách hàng và địa chỉ trong cùng một cột `KhachHang_DiaChi` (ví dụ: `Nguyễn An - Quận 1, TP.HCM`). Việc để chung như vậy vi phạm nguyên tắc tổ chức bảng chuẩn nào?",
        [
            "Nguyên tắc tính nguyên tử: mỗi cột chỉ nên lưu một thuộc tính duy nhất",
            "Nguyên tắc cố định tiêu đề: dòng đầu tiên bắt buộc phải viết in hoa toàn bộ",
            "Nguyên tắc bảo mật: bảng tính không được phép chứa họ tên khách hàng Việt Nam",
            "Nguyên tắc phân trang: mỗi trang tính chỉ được phép chứa tối đa 5 cột dữ liệu",
        ],
        [
            "Đúng. Vì gộp nhiều thuộc tính vào cùng 1 cột khiến việc lọc, nhóm và tổng hợp theo quận/thành phố trở nên bất khả thi.",
            "Sai. Vì tên tiêu đề không bắt buộc viết in hoa toàn bộ, lỗi ở đây nằm ở việc trộn lẫn hai trường dữ liệu.",
            "Sai. Vì vấn đề cấu trúc là trộn hai thuộc tính vào 1 cột chứ không phải quy định cấm lưu tên khách hàng.",
            "Sai. Vì Google Sheets không giới hạn bảng chuẩn ở 5 cột; số cột phụ thuộc vào các thuộc tính cần phân tích.",
        ],
    ),
    (
        10,
        "Chuyên viên kiểm tra cột `Don_Gia` và thấy 5 ô chứa chuỗi `'299,000 VND'` căn lề trái trong khi 995 ô còn lại là số `299000` căn lề phải. Cách xử lý cơ bản nào sửa được 5 ô này về đúng kiểu số?",
        [
            "Dùng Find and Replace bỏ chữ ' VND' và dấu phẩy trên cột Don_Gia rồi kiểm tra căn lề",
            "Bấm nút Align Right trên thanh công cụ để ép 5 ô đó căn lề phải giống các ô khác",
            "Đổi màu chữ của 5 ô đó sang màu đen để đồng bộ với 995 ô số còn lại",
            "Dùng Data Validation đặt điều kiện lớn hơn 0 là 5 ô tự biến thành số ngay",
        ],
        [
            "Đúng. Vì xóa ký tự văn bản ' VND' giúp Google Sheets nhận diện lại giá trị là kiểu Number thực sự và tính toán được.",
            "Sai. Vì nút Align Right chỉ thay đổi hiển thị bề ngoài, bản chất ô vẫn là chuỗi Text nên hàm SUM vẫn bỏ qua.",
            "Sai. Vì thay đổi màu chữ không làm chuyển đổi kiểu dữ liệu từ văn bản sang số học.",
            "Sai. Vì Data Validation chỉ gắn cảnh báo đỏ lên ô đã nhập sai chứ không tự động chuyển đổi chuỗi thành số.",
        ],
    ),
    (
        10,
        "Khi đặt Data Validation cho cột `Ngay_Dat_Hang` nhằm ngăn nhân viên gõ nhầm chuỗi văn bản như `'30/02/2025'` hoặc `'hom qua'`, tiêu chí (Criteria) nào phù hợp nhất trong Google Sheets?",
        [
            "Chọn tiêu chí Is valid date và bật tùy chọn Reject the input khi nhập sai",
            "Chọn tiêu chí Text contains và nhập dấu gạch chéo '/' làm điều kiện bắt buộc",
            "Chọn tiêu chí Greater than 0 để đảm bảo mọi ô ngày đều là số nguyên dương",
            "Chọn tiêu chí Dropdown rồi gõ thủ công đủ 365 ngày của cả năm vào danh sách",
        ],
        [
            "Đúng. Vì Is valid date tự động kiểm tra tính hợp lệ thực sự của ngày dương lịch (chặn cả ngày 30/02 không tồn tại).",
            "Sai. Vì Text contains '/' vẫn cho phép nhập ngày vô lý như '99/99/2025' hoặc 'abc/def'.",
            "Sai. Vì Greater than 0 cho phép nhập mọi con số bất kỳ như `5` hay `100` thay vì kiểm tra chuẩn ngày.",
            "Sai. Vì gõ tay 365 ngày vừa mất thời gian vừa không dùng được cho năm sau và rất bất tiện khi nhập liệu.",
        ],
    ),
    (
        10,
        "Một chuyên viên muốn sắp xếp bảng đơn hàng 500 dòng theo thứ tự ưu tiên: trước tiên theo `Khu_Vuc` từ A–Z, trong cùng khu vực thì xếp `Doanh_Thu` từ cao xuống thấp. Công cụ nào đáp ứng đúng yêu cầu này?",
        [
            "Chọn cả bảng -> Data -> Sort range -> Advanced range sorting options (2 cấp)",
            "Bấm Sort A->Z trên cột Khu_Vuc rồi bấm tiếp Sort Z->A trên cột Doanh_Thu bằng phễu",
            "Chỉ chọn riêng cột Doanh_Thu rồi chọn Sort sheet Z->A để giữ nguyên cột Khu_Vuc",
            "Dùng Find and Replace để đổi tên các khu vực theo thứ tự doanh thu cao dần",
        ],
        [
            "Đúng. Vì Advanced range sorting options cho phép thêm nhiều tầng sắp xếp đồng thời (Add another sort column) chuẩn xác.",
            "Sai. Vì sắp xếp bằng phễu lần thứ hai sẽ ghi đè thứ tự sắp xếp của cột đầu tiên, làm mất nhóm theo Khu vực.",
            "Sai. Vì chỉ chọn riêng cột Doanh_Thu để sort sẽ làm lệch khớp hoàn toàn dữ liệu giữa các cột trong cùng bản ghi.",
            "Sai. Vì Find and Replace dùng để thay thế nội dung ô chứ không phải công cụ sắp xếp bảng dữ liệu.",
        ],
    ),
    (
        10,
        "Trong một bảng quản lý kho hàng, cột `Ton_Kho` không được phép chứa số âm. Khi cấu hình Data Validation cho cột này, điều kiện số học chuẩn xác nhất cần chọn là gì?",
        [
            "Greater than or equal to 0 vì tồn kho có thể bằng 0 khi hết hàng nhưng không âm",
            "Greater than 100 để đảm bảo mọi sản phẩm trong kho luôn có số lượng rất dồi dào",
            "Less than or equal to 0 để hệ thống luôn tự động ghi nhận trạng thái thiếu hàng",
            "Equal to 0 để không cho phép bất kỳ nhân viên kho nào nhập số lượng tồn mới",
        ],
        [
            "Đúng. Vì sản phẩm hết hàng có tồn kho hợp lệ bằng 0, chỉ các giá trị nhỏ hơn 0 mới là lỗi vô lý.",
            "Sai. Vì quy tắc Greater than 100 sẽ chặn nhầm toàn bộ các mặt hàng có tồn kho hợp lệ từ 0 đến 100.",
            "Sai. Vì Less than or equal to 0 lại chặn mất mọi giá trị tồn kho dương hợp lệ và cho phép nhập số âm.",
            "Sai. Vì Equal to 0 khiến không thể nhập được số lượng hàng đang thực tế có trong kho.",
        ],
    ),
    (
        10,
        "Bảng dữ liệu khách hàng có 2.000 dòng, trong đó có những dòng bị lặp toàn bộ thông tin do lỗi xuất tệp 2 lần từ CRM. Thao tác chuẩn trên Google Sheets để xóa sạch các bản ghi trùng hệt nhau này là gì?",
        [
            "Chọn cả bảng -> Data -> Data cleanup -> Remove duplicates -> tích Header & Select all",
            "Chọn cột Tên khách -> bấm Delete để xóa bớt các tên khách hàng bị xuất hiện nhiều lần",
            "Dùng Conditional Formatting tô màu đỏ rồi để nguyên vì hệ thống tự bỏ qua khi tính SUM",
            "Bật Filter -> bỏ tích dòng đầu tiên -> sao chép sang một tệp tài liệu văn bản mới",
        ],
        [
            "Đúng. Vì Remove duplicates với tùy chọn Data has header row và Select all xóa chính xác các dòng trùng khít 100% mà giữ lại 1 bản chuẩn.",
            "Sai. Vì hai khách hàng khác nhau hoàn toàn có thể trùng họ tên; xóa theo tên sẽ làm mất dữ liệu khách thật.",
            "Sai. Vì tô màu bằng Conditional Formatting chỉ có tác dụng hiển thị trực quan, các hàm tính toán vẫn cộng cả dòng trùng.",
            "Sai. Vì Filter không tự động khử các bản ghi trùng lặp giống nhau hoàn toàn trong bảng tính.",
        ],
    ),
    (
        10,
        "Để phát hiện ngay các ô bị bỏ trống trong bảng 10 cột và 800 dòng bằng màu vàng nổi bật mà không làm ẩn các dòng khác, chuyên viên nên cấu hình công cụ nào?",
        [
            "Conditional Formatting trên vùng dữ liệu với quy tắc 'Is empty' tô nền màu vàng",
            "Data Validation trên vùng dữ liệu với quy tắc 'Is empty' bật chế độ Reject input",
            "Create a filter rồi lần lượt bấm từng cột để xóa sạch tất cả các dòng có ô trống",
            "Find and Replace tìm chuỗi 'empty' và thay thế bằng chữ 'thiếu dữ liệu' màu vàng",
        ],
        [
            "Đúng. Vì quy tắc 'Is empty' trong Conditional Formatting tự động tô sáng mọi ô rỗng trên toàn bảng để dễ rà soát.",
            "Sai. Vì Data Validation không tự động tô màu nền vàng cho các ô trống đã tồn tại trước đó trong bảng.",
            "Sai. Vì xóa sạch mọi dòng có ô trống có thể làm mất cả các đơn hàng hợp lệ chỉ trống cột Ghi chú không bắt buộc.",
            "Sai. Vì ô trống thực sự không chứa chữ 'empty' nên Find and Replace tìm chữ này sẽ trả về 0 kết quả.",
        ],
    ),
    (
        10,
        "Một bảng dữ liệu sản phẩm dùng tên cột tiếng Việt dài có dấu cách và ký tự đặc biệt như `'Doanh thu (VNĐ) - Đã trừ KM!!!'`. Khuyến nghị đặt tên Header chuẩn để thuận tiện phân tích lâu dài là gì?",
        [
            "Ngắn gọn, nhất quán, không dấu cách thừa hoặc dùng gạch dưới như `Doanh_Thu_Thuan`",
            "Viết thành cả một đoạn văn 3 dòng mô tả chi tiết công thức tính ngay trong ô tiêu đề",
            "Để trống hoàn toàn dòng 1 để khi nhìn vào bảng không bị rối mắt bởi chữ tiêu đề",
            "Đặt trùng tên `'Du_Lieu'` cho tất cả các cột để bảng tính trông gọn gàng đồng bộ",
        ],
        [
            "Đúng. Vì tên Header gọn, rõ nghĩa và duy nhất giúp tránh nhầm lẫn khi tạo Filter, Pivot Table hoặc đồng bộ hệ thống khác.",
            "Sai. Vì tiêu đề dài 3 dòng gây khó đọc, dễ vỡ bố cục bảng và gây lỗi khi xuất sang công cụ BI khác.",
            "Sai. Vì để trống Header làm mất định danh cột và khiến các công cụ Remove duplicates, Pivot Table hoạt động sai.",
            "Sai. Vì các cột trùng tên khiến Pivot Table không phân biệt được trường nào là doanh thu, số lượng hay chi phí.",
        ],
    ),
    (
        10,
        "Trong bảng khảo sát khách hàng, cột `Nam_Sinh` xuất hiện giá trị `1995`, `2001`, nhưng có một ô ghi `2099`. Phân loại lỗi của giá trị `2099` và bước đầu tiên cần làm là gì?",
        [
            "Lỗi giá trị không hợp lệ (Invalid); cần kiểm tra nguồn gốc hoặc gắn cờ ngoại lệ",
            "Lỗi sai kiểu dữ liệu (Data Type); cần đổi định dạng ô sang kiểu tiền tệ VNĐ",
            "Lỗi trùng lặp bản ghi (Duplicate); cần chạy Remove duplicates cho cột Nam_Sinh",
            "Lỗi thiếu dữ liệu (Missing); cần dùng hàm AVERAGE tính năm sinh trung bình",
        ],
        [
            "Đúng. Vì năm sinh 2099 nằm ở tương lai nên vô lý về logic thực tế; cần đối soát lại hồ sơ gốc hoặc đánh dấu không hợp lệ.",
            "Sai. Vì `2099` vẫn là kiểu số nguyên hợp lệ về mặt kỹ thuật, lỗi nằm ở tính hợp lý nghiệp vụ của giá trị.",
            "Sai. Vì `2099` không phải lỗi trùng lặp bản ghi và chạy Remove duplicates trên cột năm sinh sẽ phá hủy bảng khách hàng.",
            "Sai. Vì ô đang có giá trị `2099` chứ không bị trống nên không phải lỗi thiếu dữ liệu.",
        ],
    ),
    (
        10,
        "Khi sử dụng Google Sheets làm việc nhóm, bạn muốn tạm thời lọc ra các đơn hàng khu vực Đà Nẵng để tự kiểm tra mà không làm thay đổi màn hình hiển thị của 4 đồng nghiệp đang cùng mở tệp. Tính năng nào hỗ trợ việc này?",
        [
            "Dùng Filter views (Chế độ xem bộ lọc) thay vì bật Filter mặc định dùng chung",
            "Xóa tạm các dòng không phải Đà Nẵng rồi bấm Ctrl+Z sau khi kiểm tra xong",
            "Tắt quyền truy cập của 4 đồng nghiệp trong 30 phút để một mình lọc dữ liệu",
            "Ẩn thủ công từng dòng bằng lệnh Hide rows để đồng nghiệp không bị ảnh hưởng",
        ],
        [
            "Đúng. Vì Filter views tạo khung lọc cá nhân độc lập trên cùng tệp mà không làm thay đổi chế độ xem của người khác.",
            "Sai. Vì xóa dữ liệu trên tệp dùng chung cực kỳ nguy hiểm và dễ làm mất dữ liệu vĩnh viễn khi nhiều người cùng sửa.",
            "Sai. Vì thu hồi quyền truy cập làm gián đoạn công việc cả nhóm khi Google Sheets đã có sẵn Filter views.",
            "Sai. Vì lệnh Hide rows tác động trực tiếp lên trang tính chung nên vẫn làm ẩn dòng trên màn hình của đồng nghiệp.",
        ],
    ),
    (
        10,
        "Trong quy trình làm sạch tệp bán hàng cơ bản, chuyên viên muốn đổi nhanh toàn bộ dấu chấm phân cách nghìn sai chuẩn ở một cột chuỗi `'1.250.000'` thành `'1250000'` bằng Find & Replace. Lưu ý bắt buộc khi bấm Replace all là gì?",
        [
            "Đặt phạm vi Search là 'Specific range' đúng cột đó để không xóa nhầm dấu chấm cột khác",
            "Đặt phạm vi Search là 'All sheets' để dọn sạch mọi dấu chấm trong cả tệp báo cáo",
            "Bật tùy chọn 'Match case' để phân biệt dấu chấm viết hoa và dấu chấm viết thường",
            "Bật tùy chọn 'Match entire cell contents' để tìm dấu chấm nằm giữa chuỗi số",
        ],
        [
            "Đúng. Vì giới hạn Specific range tránh xóa nhầm dấu chấm trong cột Email, mã SKU hoặc số thập phân ở các cột khác.",
            "Sai. Vì chọn All sheets sẽ phá hỏng cả tab 01_Raw_Data gốc và xóa dấu chấm trong địa chỉ email, website.",
            "Sai. Vì dấu chấm là ký tự dấu câu, không có chữ hoa hay chữ thường nên Match case không giải quyết rủi ro.",
            "Sai. Vì bật Match entire cell contents sẽ chỉ khớp ô chứa đúng duy nhất 1 dấu chấm `.`, bỏ qua toàn bộ `'1.250.000'`.",
        ],
    ),
    # ================= 15 CÂU PHÂN TÍCH (difficulty = 11) =================
    (
        11,
        "Chuyên viên chạy lệnh `Remove duplicates` trên bảng 1.500 dòng đơn hàng nhưng quên không tích chọn ô `Data has header row`. Kết quả có thể gặp rủi ro nào sau đây?",
        [
            "Dòng tiêu đề bị coi như dữ liệu thường và có thể bị ảnh hưởng nếu trùng nhãn",
            "Google Sheets tự động xóa luôn dòng tiêu đề đầu tiên trong mọi trường hợp",
            "Lệnh Remove duplicates không xóa được bất kỳ dòng dữ liệu trùng nào phía dưới",
            "Toàn bộ cột số tiền bị chuyển thành chữ in hoa và mất định dạng tiền tệ",
        ],
        [
            "Đúng. Vì không khai báo Header khiến Google Sheets xử lý dòng 1 chung với tập dữ liệu, dễ gây hiển thị tên cột dạng Column A/B và rủi ro trùng nhãn.",
            "Sai. Vì dòng 1 là dòng đầu tiên nên sẽ không bị xóa tự động trừ khi có dòng trùng phía trên, nhưng việc chọn cột theo tên sẽ mất đi.",
            "Sai. Vì các dòng trùng phía dưới vẫn bị xóa, nhưng người thao tác rất dễ chọn nhầm cột vì không hiển thị tên tiêu đề.",
            "Sai. Vì Remove duplicates không tác động lên chữ hoa/thường hay định dạng tiền tệ của các cột.",
        ],
    ),
    (
        11,
        "Tại sao trong một bảng dữ liệu giao dịch bán lẻ chuẩn phân tích, việc chèn thêm một dòng 'TỔNG CỘNG' ngay ở dòng cuối cùng dính liền với dữ liệu (`A501:H501`) lại là một lỗi thiết kế phổ biến gây nguy hiểm?",
        [
            "Khi Sort, Filter hoặc Pivot Table chọn cả bảng sẽ tính cộng gộp luôn dòng Tổng",
            "Google Sheets không cho phép viết hàm SUM ở dòng thứ 501 của trang tính",
            "Dòng TỔNG CỘNG sẽ làm hỏng toàn bộ quy tắc Data Validation ở phía trên",
            "Chèn dòng TỔNG CỘNG làm tăng dung lượng tệp vượt ngưỡng cho phép của Google",
        ],
        [
            "Đúng. Vì dòng Tổng cộng liền kề bị nhận diện như một bản ghi thường, khiến tổng doanh thu bị nhân đôi khi tạo Pivot Table hoặc Sort.",
            "Sai. Vì Google Sheets hoàn toàn cho phép viết hàm SUM ở bất kỳ dòng nào, vấn đề là sai chuẩn tổ chức bảng phân tích.",
            "Sai. Vì dòng tổng ở cuối không làm xóa quy tắc Data Validation của các ô phía trên.",
            "Sai. Vì một dòng công thức tổng không ảnh hưởng đáng kể tới dung lượng giới hạn của Google Sheets.",
        ],
    ),
    (
        11,
        "Một chuyên viên phát hiện cột `Gia_Ban` có 40 ô chứa giá trị `0`. Trước khi quyết định xóa 40 dòng này vì cho là dữ liệu lỗi, chuyên viên cần đối chiếu thêm thông tin nào để tránh kết luận sai?",
        [
            "Kiểm tra cột Loại đơn hoặc Ghi chú xem có phải hàng tặng kèm hay mẫu thử không",
            "Kiểm tra xem màu nền của 40 ô đó có trùng màu với các ô giá bán khác không",
            "Kiểm tra tên tệp CSV gốc xem có chứa dấu gạch dưới hay khoảng trắng không",
            "Kiểm tra phông chữ của cột Gia_Ban xem có đang dùng Arial cỡ chữ 10 không",
        ],
        [
            "Đúng. Vì giá bán bằng 0 hoàn toàn có thể là đơn quà tặng khuyến mãi, hàng mẫu hoặc đơn bảo hành đổi mới hợp lệ.",
            "Sai. Vì màu nền ô không cung cấp bằng chứng nghiệp vụ để xác định một đơn hàng giá 0 đồng là lỗi hay quà tặng.",
            "Sai. Vì tên tệp CSV không liên quan đến bản chất nghiệp vụ của các dòng có giá bán bằng 0 bên trong bảng.",
            "Sai. Vì phông chữ trình bày không ảnh hưởng tới giá trị và ý nghĩa kinh doanh của đơn hàng.",
        ],
    ),
    (
        11,
        "Khi kiểm tra dữ liệu khách hàng Coolmate, chuyên viên thấy cùng một khách hàng có hai dòng: dòng 1 ghi `0987654321 - Nguyen Van A`, dòng 2 ghi `0987654321 - Nguyễn Văn A`. Nếu chạy `Remove duplicates` chọn tất cả các cột, điều gì xảy ra?",
        [
            "Không xóa được dòng trùng nào vì khác dấu tiếng Việt nên hai dòng không giống hệt",
            "Xóa tự động dòng 2 vì Google Sheets luôn bỏ qua dấu tiếng Việt khi so sánh",
            "Tự động gộp thông tin hai dòng thành một dòng duy nhất có đủ dấu tiếng Việt",
            "Xóa sạch cả hai dòng để cảnh báo người dùng nhập lại hồ sơ khách hàng mới",
        ],
        [
            "Đúng. Vì Remove duplicates so khớp chính xác chuỗi ký tự; chỉ cần khác dấu tiếng Việt hoặc thừa 1 dấu cách thì hai dòng được coi là khác nhau.",
            "Sai. Vì Google Sheets phân biệt rõ ký tự có dấu và không dấu khi so sánh trùng lặp.",
            "Sai. Vì Remove duplicates chỉ giữ lại dòng đầu và xóa dòng sau khi trùng khớp hoàn toàn, không có chức năng gộp dữ liệu.",
            "Sai. Vì công cụ Remove duplicates luôn giữ lại ít nhất một bản ghi đầu tiên khi phát hiện trùng, không xóa cả hai.",
        ],
    ),
    (
        11,
        "Một bảng dữ liệu có cột `Khu_Vuc` gồm các giá trị `'Hà Nội'`, `'Hà Nội '` (thừa 1 dấu cách cuối) và `' Hà Nội'`. Khi bật Filter hoặc tính tổng theo khu vực mà chưa làm sạch khoảng trắng, hậu quả nào sẽ xuất hiện?",
        [
            "Hệ thống tách thành 3 nhóm Hà Nội riêng biệt khiến số liệu bị phân mảnh sai",
            "Hệ thống tự động bỏ qua khoảng trắng thừa và gom chung vào 1 nhóm Hà Nội",
            "Google Sheets báo lỗi #VALUE! trên toàn bộ cột Khu_Vuc không thể lọc được",
            "Bộ lọc Filter sẽ tự động xóa bỏ các dòng có chứa khoảng trắng ở đầu hoặc cuối",
        ],
        [
            "Đúng. Vì máy tính coi dấu cách là một ký tự riêng biệt, nên 3 chuỗi khác độ dài sẽ bị tách thành 3 danh mục hoàn toàn riêng lẻ.",
            "Sai. Vì Google Sheets không tự động cắt khoảng trắng thừa khi lọc Filter hoặc tạo Pivot Table.",
            "Sai. Vì chuỗi có dấu cách thừa vẫn là văn bản hợp lệ nên không phát sinh lỗi #VALUE!, khiến lỗi này rất dễ bị bỏ sót.",
            "Sai. Vì Filter chỉ hiển thị danh sách giá trị để chọn chứ không bao giờ tự xóa dữ liệu của người dùng.",
        ],
    ),
    (
        11,
        "Nhân viên bán hàng lưu báo cáo doanh thu dạng bảng chéo (Cross-tab): cột A là Tên sản phẩm, các cột B đến M là `Tháng 1`, `Tháng 2`, ..., `Tháng 12`. Tại sao cấu trúc 'bảng ngang' này gây khó khăn khi cần tổng hợp đa chiều bằng Pivot Table?",
        [
            "Không có một cột 'Tháng' duy nhất để lọc, nhóm theo quý hoặc tính động theo kỳ",
            "Google Sheets chỉ cho phép Pivot Table đọc bảng có tối đa 6 cột dữ liệu ngang",
            "Cấu trúc bảng ngang không thể tính được tổng doanh thu từng sản phẩm bằng SUM",
            "Bảng ngang bắt buộc phải lưu toàn bộ con số doanh thu dưới dạng văn bản thuần",
        ],
        [
            "Đúng. Vì dữ liệu chuẩn phân tích (Tidy Data) cần 1 cột `Thang` và 1 cột `Doanh_Thu` để Pivot Table dễ nhóm theo tháng, quý, năm.",
            "Sai. Vì Pivot Table hỗ trợ hàng trăm cột, nhưng bảng ngang khiến mỗi tháng thành một trường rời rạc khó tổng hợp thời gian.",
            "Sai. Vì hàm SUM theo hàng vẫn tính được tổng từng sản phẩm, hạn chế nằm ở khả năng phân tích đa chiều linh hoạt.",
            "Sai. Vì các ô doanh thu trong bảng ngang vẫn là kiểu số bình thường.",
        ],
    ),
    (
        11,
        "Một chuyên viên bật `Create a filter` cho vùng `A1:F500`, sau đó thêm mới một cột `G` (`Ghi_Chu`) ở sát bên phải mà không tắt đi bật lại bộ lọc. Nếu thực hiện `Sort A->Z` trên cột `A`, rủi ro nào sẽ xảy ra?",
        [
            "Cột G không nằm trong vùng lọc nên đứng yên, bị lệch hoàn toàn với cột A–F",
            "Cột G tự động được mở rộng vào bộ lọc và sắp xếp đồng bộ với 6 cột trước",
            "Google Sheets hiện thông báo chặn hoàn toàn thao tác sắp xếp trên cột A",
            "Toàn bộ dữ liệu ở cột G sẽ bị xóa trắng ngay sau khi cột A sắp xếp xong",
        ],
        [
            "Đúng. Vì phạm vi Filter đang khóa cứng tại `A1:F500`, mọi cột thêm ngoài phạm vi sẽ không di chuyển theo khi sắp xếp, làm hỏng khớp dòng.",
            "Sai. Vì bộ lọc hiện hữu không luôn tự mở rộng bao trùm cột thêm sau; cần bỏ lọc (Remove filter) và tạo lại cho toàn bảng `A1:G500`.",
            "Sai. Vì Google Sheets vẫn thực thi lệnh sắp xếp vùng `A1:F500` bình thường mà không cảnh báo lệch cột G.",
            "Sai. Vì dữ liệu cột G không bị xóa mà bị gắn nhầm vào các bản ghi sai ở cột A–F.",
        ],
    ),
    (
        11,
        "Trong quá trình kiểm tra chất lượng dữ liệu, chuyên viên phát hiện một tệp đơn hàng có 5% dòng bị thiếu `Email_Khach_Hang` nhưng đầy đủ `Order_ID`, `Ngay_Dat`, `San_Pham` và `Doanh_Thu`. Với mục tiêu tính tổng doanh thu theo sản phẩm, cách xử lý nào chuẩn xác nhất?",
        [
            "Giữ nguyên các dòng đó để tính doanh thu và chỉ ghi nhận thiếu Email ở báo cáo lỗi",
            "Xóa sạch toàn bộ 5% dòng thiếu Email để bảng dữ liệu đạt tỷ lệ đầy đủ 100%",
            "Điền bừa một địa chỉ email giả vào 5% dòng đó rồi mới tính tổng doanh thu",
            "Thay giá trị Doanh_Thu của 5% dòng thiếu Email thành 0 để tránh sai số báo cáo",
        ],
        [
            "Đúng. Vì thiếu Email không ảnh hưởng đến tính hợp lệ tài chính của đơn hàng; xóa đi sẽ làm thất thoát 5% doanh thu thật.",
            "Sai. Vì xóa toàn bộ dòng chỉ vì thiếu một trường không liên quan trực tiếp đến phép tính gây sai lệch nghiêm trọng kết quả kinh doanh.",
            "Sai. Vì bịa đặt dữ liệu giả làm nhiễm bẩn tập dữ liệu khách hàng cho các chiến dịch Email Marketing sau này.",
            "Sai. Vì gán doanh thu bằng 0 cho các đơn hàng thực bán sẽ làm báo cáo doanh thu bị hụt sai nghiêm trọng.",
        ],
    ),
    (
        11,
        "Khi rà soát tệp khách hàng, chuyên viên dùng Conditional Formatting với công thức `=COUNTIF($B$2:$B$1000, B2)>1` áp dụng cho `B2:B1000` (cột `Email`), nhưng lại viết nhầm thành `=COUNTIF(B2:B1000, B2)>1` (quên dấu `$`). Lỗi nào sẽ xảy ra?",
        [
            "Vùng đếm bị trượt dần xuống dưới nên các dòng trùng xuất hiện sau bị bỏ sót",
            "Công thức báo lỗi #REF! khiến toàn bộ cột Email bị đổi thành chữ màu đỏ",
            "Công thức chỉ kiểm tra duy nhất ô B2 và bỏ qua hoàn toàn các ô từ B3 đến B1000",
            "Không có sự khác biệt nào vì Conditional Formatting tự động khóa địa chỉ tuyệt đối",
        ],
        [
            "Đúng. Vì thiếu khóa `$`, khi kiểm tra dòng B50 vùng đếm bị trượt thành `B50:B1048`, nên dòng trùng thứ hai ở dưới không nhìn thấy dòng đầu ở trên.",
            "Sai. Vì tham chiếu tương đối không tạo lỗi #REF! mà âm thầm cho kết quả tô màu thiếu sót rất khó nhận ra.",
            "Sai. Vì công thức vẫn áp dụng chạy từng dòng xuống B1000 nhưng vùng tham chiếu bị trượt lệch dần.",
            "Sai. Vì Conditional Formatting dịch chuyển tham chiếu tương đối giống hệt khi kéo công thức thông thường.",
        ],
    ),
    (
        11,
        "Một chuyên viên đặt quy tắc Data Validation dạng Dropdown cho cột `Trang_Thai` với lựa chọn `Show a warning` (Hiển thị cảnh báo) thay vì `Reject the input` (Từ chối nhập). Khác biệt vận hành thực tế giữa hai chế độ là gì?",
        [
            "Show a warning vẫn cho phép lưu giá trị sai kèm tam giác đỏ; Reject chặn hẳn",
            "Show a warning tự động xóa dữ liệu sai; Reject chỉ gửi email nhắc nhở quản lý",
            "Show a warning chỉ áp dụng cho cột số; Reject chỉ áp dụng cho cột văn bản",
            "Hai chế độ hoàn toàn giống nhau và chỉ khác màu sắc của hộp thoại thông báo",
        ],
        [
            "Đúng. Vì Show a warning chỉ gắn dấu cảnh báo góc ô nhưng dữ liệu bẩn vẫn lọt vào bảng; Reject bắt buộc sửa đúng mới cho lưu.",
            "Sai. Vì cả hai chế độ đều không tự gửi email và Show a warning không tự xóa giá trị người dùng vừa nhập.",
            "Sai. Vì cả hai chế độ đều dùng được cho mọi loại quy tắc Data Validation (Dropdown, Number, Date, Custom formula).",
            "Sai. Vì khác biệt cốt lõi là khả năng chặn cứng dữ liệu bẩn ngay từ đầu nguồn hay chỉ cảnh báo mềm.",
        ],
    ),
    (
        11,
        "Khi kiểm tra bảng lương nhân viên, chuyên viên phát hiện một dòng có mức lương `150.000.000 VNĐ` trong khi phần lớn nhân viên nhận từ 10–25 triệu VNĐ. Tại sao chưa thể lập tức coi đây là lỗi nhập dư một số 0 và sửa thành 15 triệu?",
        [
            "Giá trị ngoại lai có thể là dữ liệu thật (như Giám đốc) nên cần xác minh nguồn",
            "Mọi số lớn hơn 100 triệu trong Google Sheets luôn là dữ liệu chính xác tuyệt đối",
            "Sửa từ 150 triệu thành 15 triệu sẽ làm thay đổi kiểu dữ liệu sang văn bản",
            "Giá trị ngoại lai không bao giờ ảnh hưởng đến mức lương trung bình của công ty",
        ],
        [
            "Đúng. Vì Outlier có thể là lỗi gõ thừa số 0 hoặc là trường hợp đặc biệt có thật (lãnh đạo cấp cao); luôn cần đối soát chứng từ gốc.",
            "Sai. Vì số lớn vẫn hoàn toàn có thể phát sinh từ lỗi gõ thừa chữ số 0 của nhân viên nhập liệu.",
            "Sai. Vì sửa một giá trị số sang giá trị số khác không làm thay đổi kiểu dữ liệu của ô.",
            "Sai. Vì giá trị ngoại lai quá lớn kéo lệch mạnh chỉ số trung bình cộng (AVERAGE) của cả tập dữ liệu.",
        ],
    ),
    (
        11,
        "Trong tệp đơn hàng xuất từ 2 chi nhánh, chi nhánh A ghi đơn vị `Doanh_Thu` là VNĐ (`450000`), còn chi nhánh B ghi đơn vị là nghìn đồng (`450`). Khi ghép chung 1 cột mà chưa kiểm tra, dấu hiệu nào giúp chuyên viên phát hiện lỗi không nhất quán đơn vị này?",
        [
            "Sắp xếp cột Doanh_Thu tăng dần hoặc lọc theo chi nhánh sẽ thấy lệch bậc 1.000 lần",
            "Chạy Remove duplicates trên cột Doanh_Thu sẽ tự động báo lỗi lệch đơn vị tiền",
            "Kiểm tra căn lề vì dữ liệu nghìn đồng luôn tự động căn lề trái trong bảng tính",
            "Bật Freeze 1 row sẽ tự động đánh dấu màu cam những dòng có đơn vị nghìn đồng",
        ],
        [
            "Đúng. Vì Sort tăng/giảm dần hoặc lọc đối chiếu giá trị min/max giữa hai chi nhánh lập tức làm lộ độ chênh bất thường gấp 1.000 lần.",
            "Sai. Vì Remove duplicates chỉ so sánh giá trị giống nhau hoàn toàn, không phát hiện được sai khác đơn vị tính.",
            "Sai. Vì cả `450000` và `450` đều là kiểu số nên đều tự động căn lề phải như nhau.",
            "Sai. Vì Freeze 1 row chỉ cố định dòng tiêu đề, hoàn toàn không kiểm tra giá trị dữ liệu bên dưới.",
        ],
    ),
    (
        11,
        "Một chuyên viên muốn dùng Find & Replace để thay chữ `'Nam'` thành `'Miền Nam'` trong cột `Vung_Mien`. Nếu không giới hạn vùng tìm kiếm mà áp dụng toàn trang tính, lỗi dây chuyền nào rất dễ xảy ra?",
        [
            "Các ô như 'Việt Nam', 'Nguyễn Hoài Nam' hay cột Giới tính 'Nam' bị đổi sai hết",
            "Chỉ duy nhất cột Vung_Mien thay đổi vì Find & Replace tự hiểu ngữ cảnh địa lý",
            "Các công thức có chứa hàm SUM sẽ tự động đổi thành hàm SUMIF trên toàn tệp",
            "Google Sheets sẽ tự động tạo thêm một bản sao lưu mới trước khi thay thế",
        ],
        [
            "Đúng. Vì Find & Replace thay thế cơ học mọi chuỗi ký tự `'Nam'` ở mọi cột (Họ tên, Giới tính, Quốc gia) nếu không khoanh vùng và khớp toàn ô.",
            "Sai. Vì Find & Replace so khớp chuỗi thuần túy, không hiểu ngữ cảnh địa lý hay tên riêng.",
            "Sai. Vì chuỗi `'Nam'` không xuất hiện trong tên hàm SUM nên không làm đổi công thức SUM.",
            "Sai. Vì Google Sheets không tự tạo bản sao tab mới khi chạy Find & Replace; đó là lý do luôn phải làm trên tab `02_Clean_Data`.",
        ],
    ),
    (
        11,
        "Tệp dữ liệu bán hàng có 3 dòng trống hoàn toàn xen giữa dòng 150 và dòng 154. Nếu chuyên viên đặt con trỏ tại ô `A2` và nhấn `Ctrl + A` rồi chọn `Create a filter`, sự cố cấu trúc nào sẽ xảy ra?",
        [
            "Vùng chọn chỉ dừng ở dòng 149, bỏ sót toàn bộ dữ liệu từ dòng 154 trở xuống",
            "Google Sheets tự động xóa 3 dòng trống và nối liền hai bảng dữ liệu lại với nhau",
            "Bộ lọc tự động chia bảng thành 2 trang tính riêng biệt để xử lý độc lập",
            "Toàn bộ công thức ở phía dưới dòng 154 bị khóa và không cho phép chỉnh sửa",
        ],
        [
            "Đúng. Vì phím tắt `Ctrl + A` dừng lại tại ranh giới dòng trống liên tiếp, khiến Filter bỏ quên phần dữ liệu bên dưới.",
            "Sai. Vì `Ctrl + A` chỉ chọn khối dữ liệu liền kề chứ không bao giờ tự động xóa dòng trống.",
            "Sai. Vì Create a filter không có tính năng tự tách trang tính khi gặp dòng trống.",
            "Sai. Vì dòng trống không khóa quyền chỉnh sửa công thức mà làm ngắt mạch nhận diện phạm vi bảng chuẩn.",
        ],
    ),
    (
        11,
        "Sau khi hoàn thành làm sạch trên tab `02_Clean_Data`, chuyên viên đối chiếu tổng số dòng thấy giảm từ 2.000 dòng xuống còn 1.940 dòng. Bước kiểm chứng chất lượng bắt buộc trước khi chuyển sang bước phân tích là gì?",
        [
            "Đối soát nhật ký làm sạch xem đúng 60 dòng giảm đi là dòng trùng hoặc đơn hủy lỗi",
            "Chấp nhận ngay con số 1.940 vì bảng dữ liệu càng ít dòng thì càng sạch sẽ hơn",
            "Xóa luôn tab 01_Raw_Data để tránh đồng nghiệp phát hiện số dòng bị chênh lệch",
            "Sao chép ngẫu nhiên 60 dòng bất kỳ dán vào cuối bảng để đủ lại 2.000 dòng ban đầu",
        ],
        [
            "Đúng. Vì mọi thay đổi số lượng bản ghi đều phải truy vết được lý do cụ thể (bao nhiêu dòng trùng, bao nhiêu dòng lỗi) để đảm bảo toàn vẹn dữ liệu.",
            "Sai. Vì giảm dòng mà không rõ nguyên nhân có thể do thao tác xóa nhầm dữ liệu hợp lệ gây hụt doanh thu.",
            "Sai. Vì tuyệt đối phải giữ nguyên `01_Raw_Data` làm bằng chứng đối chiếu gốc trong suốt dự án.",
            "Sai. Vì sao chép ngẫu nhiên tạo ra 60 bản ghi trùng giả mạo, làm hỏng hoàn toàn tính trung thực của dữ liệu.",
        ],
    ),
    # ================= 12 CÂU SÁNG TẠO (difficulty = 6) =================
    (
        6,
        "Bạn được giao thiết kế quy trình chuẩn hóa bảng nhập đơn hàng hàng ngày cho 15 nhân viên bán hàng dùng chung một tệp Google Sheets. Bộ thiết lập phòng ngừa lỗi ngay từ đầu nào hiệu quả nhất?",
        [
            "Khóa dòng tiêu đề, đặt Data Validation cho Kênh/Trạng thái/Ngày/Số và tô màu lỗi",
            "Để trang tính trắng hoàn toàn không ràng buộc để nhân viên tự sáng tạo cách ghi",
            "Yêu cầu mỗi nhân viên tự tạo một tệp riêng đặt tên cột theo thói quen cá nhân",
            "Chỉ cho phép nhập toàn bộ thông tin đơn hàng vào duy nhất một cột ghi chú dài",
        ],
        [
            "Đúng. Vì kết hợp Freeze tiêu đề, Data Validation chặn nhập sai ngay đầu vào và Conditional Formatting cảnh báo giúp dữ liệu sạch tự động.",
            "Sai. Vì thiếu ràng buộc trên tệp 15 người dùng chung chắc chắn sinh ra hàng loạt lỗi sai định dạng và thiếu nhất quán.",
            "Sai. Vì 15 tệp với 15 cấu trúc cột khác nhau sẽ biến khâu tổng hợp dữ liệu cuối tuần thành ác mộng.",
            "Sai. Vì dồn hết vào 1 cột ghi chú phá hủy hoàn toàn cấu trúc bản ghi – trường dữ liệu chuẩn phân tích.",
        ],
    ),
    (
        6,
        "Một cửa hàng thời trang nhận bảng dữ liệu bẩn 3.000 dòng gồm: 2 dòng tiêu đề gộp ô, 40 dòng trùng hoàn toàn, cột `Trang_Thai` viết lộn xộn và 12 dòng có `So_Luong` âm. Thứ tự thực hiện quy trình làm sạch nào hợp lý và an toàn nhất?",
        [
            "Nhân bản Raw -> Bỏ gộp ô và chuẩn hóa 1 dòng Header -> Xóa trùng -> Chuẩn hóa nhãn -> Xử lý số âm",
            "Xóa trực tiếp trên Raw -> Sắp xếp cột Số lượng riêng -> Sau đó mới bỏ gộp ô tiêu đề",
            "Tô màu hết toàn bộ bảng -> Bật Filter trên dòng gộp ô -> Tính tổng doanh thu trước",
            "Đổi tên cột trước -> Xóa sạch toàn bộ dòng có chữ thường -> Không cần kiểm tra số âm",
        ],
        [
            "Đúng. Vì phải bảo vệ bản gốc trước, sửa cấu trúc bảng phẳng (1 dòng Header không merge) để các công cụ Remove duplicates và Filter hoạt động chính xác.",
            "Sai. Vì sửa trực tiếp lên Raw làm mất bản gốc và sắp xếp riêng 1 cột sẽ phá nát toàn bộ liên kết giữa các trường.",
            "Sai. Vì Filter và các công cụ làm sạch hoạt động lỗi khi hàng tiêu đề vẫn đang bị gộp ô.",
            "Sai. Vì xóa toàn bộ dòng chữ thường sẽ xóa nhầm dữ liệu thật, còn bỏ qua số âm sẽ làm sai lệch sản lượng và doanh thu.",
        ],
    ),
    (
        6,
        "Bạn cần tạo một hệ thống cảnh báo trực quan tự động trên cột `Order_ID` và cột `Revenue` để quản lý liếc mắt là phát hiện ngay cả 3 lỗi: ô trống, mã đơn trùng và doanh thu âm. Phương án kết hợp quy tắc nào tối ưu nhất?",
        [
            "Tạo 3 quy tắc Conditional Formatting tách biệt với mã màu rõ ràng cho từng loại lỗi",
            "Gộp 3 lỗi vào một cột ghi chú rồi yêu cầu nhân viên tự gõ chữ 'LỖI' mỗi cuối ngày",
            "Xóa ngay toàn bộ bảng mỗi khi phát hiện có một trong ba lỗi xuất hiện trong tệp",
            "Chỉ cài đặt cảnh báo cho lỗi doanh thu âm và bỏ qua lỗi trùng mã đơn hàng",
        ],
        [
            "Đúng. Vì thiết lập 3 quy tắc độc lập (Is empty, `=COUNTIF(...)>1`, Less than 0) tự động bắt lỗi theo thời gian thực và phân loại rõ ràng.",
            "Sai. Vì kiểm tra và gõ tay cuối ngày rất tốn công, dễ bỏ sót và không mang tính tự động hóa.",
            "Sai. Vì xóa cả bảng làm mất toàn bộ dữ liệu kinh doanh hợp lệ.",
            "Sai. Vì bỏ qua lỗi trùng mã đơn hàng vẫn có thể làm đội khống doanh thu nghiêm trọng không kém số âm.",
        ],
    ),
    (
        6,
        "Để xây dựng danh sách Dropdown trong Data Validation cho cột `Ten_San_Pham` sao cho khi công ty ra mắt 10 sản phẩm mới, bạn không phải mở lại từng quy tắc để gõ tay danh sách. Thiết kế nào chuyên nghiệp nhất?",
        [
            "Tạo tab riêng `DM_San_Pham` rồi chọn 'Dropdown (from a range)' trỏ tới cột danh mục đó",
            "Gõ trực tiếp tên 50 sản phẩm vào hộp thoại Dropdown và sửa tay mỗi khi có hàng mới",
            "Không dùng Data Validation nữa mà để nhân viên tự gõ tên sản phẩm mới cho linh hoạt",
            "Tạo hẳn 10 trang tính mới riêng biệt cho 10 sản phẩm mới vừa ra mắt trong tháng",
        ],
        [
            "Đúng. Vì dùng 'Dropdown (from a range)' liên kết với bảng danh mục chuẩn giúp cập nhật tập trung 1 nơi và tự động đồng bộ toàn tệp.",
            "Sai. Vì gõ cứng danh sách thủ công dễ sai chính tả và tốn công bảo trì khi danh mục sản phẩm thay đổi thường xuyên.",
            "Sai. Vì bỏ Data Validation sẽ làm phát sinh trở lại hàng loạt biến thể tên sản phẩm không nhất quán.",
            "Sai. Vì tách mỗi sản phẩm thành một trang tính phá vỡ cấu trúc bảng tổng hợp tập trung.",
        ],
    ),
    (
        6,
        "Một doanh nghiệp bán lẻ chuẩn bị hợp nhất 4 tệp dữ liệu bán hàng từ 4 chi nhánh vào một bảng tổng trên Google Sheets. Trước khi dán nối tiếp dữ liệu, bước thiết kế khung chuẩn hóa nào giúp tránh sai lệch cột?",
        [
            "Chốt thứ tự cột, tên Header, kiểu dữ liệu, đơn vị tính giống hệt nhau và thêm cột `Chi_Nhanh`",
            "Dán ngẫu nhiên 4 bảng cạnh nhau theo chiều ngang để dễ nhìn đối chiếu bằng mắt",
            "Xóa bỏ dòng tiêu đề của cả 4 bảng rồi dán đè liên tiếp không cần đánh dấu chi nhánh",
            "Chỉ lấy 2 cột Ngày và Doanh thu, bỏ hết mã đơn hàng để ghép bảng cho nhanh gọn",
        ],
        [
            "Đúng. Vì đồng bộ lược đồ cột và bổ sung cột định danh `Chi_Nhanh` giúp nối dọc (append) thành một bảng Tidy Data sạch, phân tích được theo chi nhánh.",
            "Sai. Vì dán ngang 4 bảng tạo ra cấu trúc lặp cột, không thể dùng chung một bộ lọc Filter hay một Pivot Table.",
            "Sai. Vì không thêm cột `Chi_Nhanh` sẽ làm mất hoàn toàn khả năng phân tích hiệu suất riêng từng chi nhánh.",
            "Sai. Vì bỏ mã đơn hàng làm mất khả năng phát hiện đơn trùng lặp và không tính được số đơn hàng hay AOV.",
        ],
    ),
    (
        6,
        "Bạn nhận bàn giao tệp dữ liệu khách hàng 5.000 dòng chứa rất nhiều dòng bị thiếu `So_Dien_Thoai` hoặc `Ngay_Sinh`. Để vừa giữ toàn vẹn lịch sử giao dịch vừa minh bạch chất lượng dữ liệu với sếp, cách thiết kế báo cáo làm sạch nào chuẩn nhất?",
        [
            "Tạo bảng nhật ký Data Cleaning Log ghi rõ loại lỗi, số lượng, cách xử lý và lý do",
            "Âm thầm xóa mọi dòng thiếu thông tin mà không cần báo cáo số liệu chênh lệch",
            "Tự ý điền ngày sinh 01/01/2000 cho mọi ô trống để nhìn bảng không còn khoảng trắng",
            "Trả nguyên tệp bẩn về cho bộ phận bán hàng và từ chối thực hiện phân tích doanh thu",
        ],
        [
            "Đúng. Vì Data Cleaning Log đảm bảo tính minh bạch, khả năng kiểm toán và giúp lãnh đạo hiểu rõ giới hạn độ tin cậy của dữ liệu.",
            "Sai. Vì âm thầm xóa dữ liệu làm méo số liệu thực tế và vi phạm tính trung thực trong phân tích dữ liệu.",
            "Sai. Vì điền ngày sinh giả `01/01/2000` làm lệch hoàn toàn phân bổ độ tuổi khách hàng khi phân khúc thị trường.",
            "Sai. Vì thiếu số điện thoại hay ngày sinh không ngăn cản việc phân tích doanh thu, sản phẩm hay kênh bán hàng.",
        ],
    ),
    (
        6,
        "Trong bảng theo dõi giao hàng có cột `Phi_Ship` đang chứa lẫn số (`30000`), chuỗi có đơn vị (`30.000đ`) và chữ (`Miễn phí`). Phương án chuẩn hóa toàn diện cột này để sẵn sàng tính tổng chi phí vận chuyển là gì?",
        [
            "Đổi 'Miễn phí' thành số 0, xóa ký tự 'đ' và dấu chấm thừa, rồi định dạng kiểu Number",
            "Đổi toàn bộ số 30000 sang chuỗi '30.000đ' để đồng bộ hình thức chữ viết đẹp mắt",
            "Xóa toàn bộ các dòng đơn hàng ghi chữ 'Miễn phí' để cột chỉ còn lại các số dương",
            "Giữ nguyên chữ 'Miễn phí' vì hàm SUM tự động quy đổi chữ này thành giá trị 30000",
        ],
        [
            "Đúng. Vì quy đổi 'Miễn phí' về `0` và làm sạch chuỗi tiền tệ về số thuần giúp cột đồng nhất 100% kiểu số, tính SUM và AVERAGE chính xác.",
            "Sai. Vì đổi tất cả sang chuỗi văn bản khiến không thể thực hiện bất kỳ phép toán cộng hay trung bình nào.",
            "Sai. Vì xóa đơn hàng miễn phí vận chuyển sẽ làm mất toàn bộ dữ liệu doanh số và đơn lượng của các đơn khuyến mãi đó.",
            "Sai. Vì hàm SUM bỏ qua ô văn bản (coi như không cộng), không hề quy đổi chữ thành 30000, và sẽ làm sai mẫu số của hàm AVERAGE.",
        ],
    ),
    (
        6,
        "Một nhóm phân tích cần bảo vệ tab `01_Raw_Data` trên Google Sheets dùng chung để không ai vô tình sửa hay xóa dữ liệu gốc trong quá trình làm sạch trên tab `02_Clean_Data`. Thiết lập bảo vệ tối ưu nhất là gì?",
        [
            "Dùng tính năng Protect sheet (Bảo vệ trang tính) khóa chỉnh sửa tab `01_Raw_Data`",
            "Đổi màu chữ toàn bộ tab `01_Raw_Data` sang màu trắng để không ai nhìn thấy dữ liệu",
            "Xóa tab `01_Raw_Data` ngay sau khi đã nhân bản xong sang tab `02_Clean_Data`",
            "Chỉ viết một dòng nhắc nhở nhỏ ở ô Z100 mong mọi người không gõ nhầm vào tab gốc",
        ],
        [
            "Đúng. Vì Protect sheet trên Google Sheets cho phép khóa quyền sửa tab gốc (chỉ chủ sở hữu sửa hoặc hiện cảnh báo) rất an toàn và chuyên nghiệp.",
            "Sai. Vì đổi màu chữ sang trắng không ngăn được việc gõ đè mà còn gây khó khăn khi cần đối chiếu lại dữ liệu gốc.",
            "Sai. Vì xóa tab gốc vi phạm nguyên tắc bảo toàn dữ liệu nguyên bản để đối soát khi phát hiện sai sót.",
            "Sai. Vì ghi chú ở ô Z100 rất dễ bị bỏ qua và không tạo rào chắn kỹ thuật ngăn thao tác gõ nhầm.",
        ],
    ),
    (
        6,
        "Một bảng dữ liệu đơn hàng chi tiết cho phép 1 `Order_ID` xuất hiện nhiều dòng nếu khách mua nhiều sản phẩm khác nhau (`Product_SKU`). Làm thế nào để thiết lập kiểm tra trùng lặp chính xác mà không xóa nhầm sản phẩm hợp lệ?",
        [
            "Kiểm tra trùng dựa trên tổ hợp khóa (`Order_ID` + `Product_SKU`) hoặc toàn bộ dòng",
            "Chỉ chọn duy nhất cột `Order_ID` trong Remove duplicates để mỗi mã còn đúng 1 dòng",
            "Chỉ chọn duy nhất cột `Product_SKU` trong Remove duplicates để mỗi sản phẩm còn 1 dòng",
            "Sắp xếp cột `Doanh_Thu` rồi xóa tất cả các dòng có giá trị tiền trùng khớp nhau",
        ],
        [
            "Đúng. Vì trong bảng chi tiết dòng hàng (Order Line Items), khóa định danh duy nhất là tổ hợp `Order_ID` và `Product_SKU`, không phải riêng `Order_ID`.",
            "Sai. Vì chọn riêng `Order_ID` sẽ xóa mất các sản phẩm thứ 2, thứ 3 mà khách đã mua trong cùng một đơn hàng.",
            "Sai. Vì chọn riêng `Product_SKU` sẽ xóa sạch lịch sử bán hàng, chỉ giữ lại mỗi sản phẩm đúng 1 đơn hàng duy nhất.",
            "Sai. Vì rất nhiều đơn hàng hợp lệ khác nhau có cùng mức giá tiền, xóa theo doanh thu trùng sẽ phá hủy toàn bộ dữ liệu.",
        ],
    ),
    (
        6,
        "Bạn thiết kế bộ tiêu chí nghiệm thu 'Dữ liệu Đạt chuẩn Sạch' (Clean Data Checklist) trước khi bàn giao bảng cho bước phân tích chỉ số. Bộ 4 tiêu chí cốt lõi nào đầy đủ và thực chất nhất?",
        [
            "Bảng phẳng 1 Header không merge, đúng kiểu dữ liệu, hết trùng lặp và nhãn nhất quán",
            "Tô màu cầu vồng mọi cột, chèn dòng Tổng cuối bảng, chữ in đậm và ẩn cột gốc",
            "Xóa toàn bộ ô trống ở mọi cột, rút gọn còn 100 dòng và chuyển hết về chữ thường",
            "Gộp các cột ngày tháng và tên khách thành 1 ô, sắp xếp ngẫu nhiên và khóa bộ lọc",
        ],
        [
            "Đúng. Vì 4 tiêu chí cấu trúc phẳng, đúng kiểu (Number/Date/Text), khử trùng lặp hợp lý và đồng nhất danh mục đảm bảo dữ liệu sẵn sàng phân tích.",
            "Sai. Vì tô màu cầu vồng hay chèn dòng Tổng cuối bảng là lỗi thiết kế gây rối thị giác và làm sai lệch công thức tổng hợp.",
            "Sai. Vì xóa mù quáng mọi dòng có ô trống và cắt bớt còn 100 dòng làm hủy hoại tính đại diện và trung thực của tập dữ liệu.",
            "Sai. Vì gộp nhiều thuộc tính vào 1 ô vi phạm nguyên tắc tính nguyên tử của bảng dữ liệu chuẩn.",
        ],
    ),
    (
        6,
        "Một cửa hàng mỹ phẩm bán trên 3 sàn TMĐT, mỗi sàn xuất ra tên cột khác nhau (`Tong_Tien`, `Order_Total`, `Gia_Tri_Don`) và thứ tự cột đảo lộn. Cách xây dựng quy trình chuẩn hóa lặp lại hàng tuần hiệu quả nhất là gì?",
        [
            "Tạo 1 bảng mẫu chuẩn (Master Schema) quy ước tên và thứ tự cột để ánh xạ đầu vào",
            "Mỗi tuần để nguyên tên cột khác nhau của 3 sàn rồi dùng máy tính bỏ túi cộng tay",
            "Chỉ phân tích dữ liệu của 1 sàn lớn nhất và bỏ qua hoàn toàn dữ liệu 2 sàn còn lại",
            "Đổi tên tất cả các cột thành `Cot_1`, `Cot_2`, `Cot_3` để không phải nhớ ý nghĩa cột",
        ],
        [
            "Đúng. Vì xây dựng Master Schema và bảng ánh xạ cột (Column Mapping) giúp chuẩn hóa nhanh, nhất quán hàng tuần mà không lo lệch trường.",
            "Sai. Vì cộng thủ công bằng máy tính bỏ túi tốn nhiều thời gian, dễ sai sót và không phân tích sâu được theo sản phẩm hay ngày.",
            "Sai. Vì bỏ qua 2 sàn còn lại làm bức tranh kinh doanh đa kênh bị thiếu hụt nghiêm trọng.",
            "Sai. Vì đặt tên vô nghĩa như `Cot_1`, `Cot_2` gây nhầm lẫn lớn khi kiểm toán và xây dựng công thức.",
        ],
    ),
    (
        6,
        "Khi bàn giao tệp dữ liệu bán hàng đã làm sạch cho đồng nghiệp làm báo cáo quản trị, cách đặt tên các tab trang tính nào thể hiện tư duy tổ chức chuyên nghiệp và dễ truy vết nhất?",
        [
            "Đánh số thứ tự quy trình rõ ràng: `01_Raw_Data`, `02_Clean_Data`, `03_Data_Log`",
            "Giữ nguyên tên mặc định của hệ thống: `Sheet1`, `Copy of Sheet1`, `Sheet4`",
            "Đặt tên theo cảm hứng từng ngày như `Sua_lan_1`, `Cuoi_cung_that`, `Moi_nhat`",
            "Gộp tất cả bảng thô, bảng sạch và ghi chú lỗi đặt cạnh nhau trên duy nhất 1 tab",
        ],
        [
            "Đúng. Vì đánh số theo luồng xử lý (01 -> 02 -> 03) giúp bất kỳ ai mở tệp đều hiểu ngay đâu là dữ liệu gốc, dữ liệu sạch và nhật ký kiểm soát.",
            "Sai. Vì tên mặc định không cho biết vai trò của từng trang tính và dễ khiến đồng nghiệp lấy nhầm tab dữ liệu thô để báo cáo.",
            "Sai. Vì đặt tên cảm tính kiểu 'Cuoi_cung_that' gây hoang mang về phiên bản chuẩn xác nhất.",
            "Sai. Vì đặt dồn tất cả trên 1 tab dễ gây xung đột khi chèn/xóa dòng và làm rối phạm vi bảng dữ liệu.",
        ],
    ),
]


def run():
    p1, c1 = build_lesson_quiz(f"{S02_DIR}\\DA101_S02_L01_Quiz.xlsx", S02_L01, seed=2021)
    p2, c2 = build_lesson_quiz(f"{S02_DIR}\\DA101_S02_L02_Quiz.xlsx", S02_L02, seed=2022)
    p3, c3 = build_lesson_quiz(f"{S02_DIR}\\DA101_S02_L03_Quiz.xlsx", S02_L03, seed=2023)
    p4, c4 = build_exit_quiz(f"{S02_DIR}\\DA101_S02_Exit_Quiz.xlsx", S02_EXIT, counts=(12, 10, 12, 11), seed=2029)
    print("S02 DONE:", dict(c1), dict(c2), dict(c3), dict(c4))


if __name__ == "__main__":
    run()

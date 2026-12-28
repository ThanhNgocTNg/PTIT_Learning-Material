# -*- coding: utf-8 -*-
"""
Session 09 - Bảng tổng hợp (Pivot table)
Enterprise context: Vinamilk (vinamilk_regional_sales_2025.csv)
- S09_L01_QUESTIONS: 5 questions (Q1 Thông hiểu, Q2-Q3 Vận dụng, Q4-Q5 Phân tích)
- S09_L02_QUESTIONS: 5 questions (Q1 Thông hiểu, Q2-Q3 Vận dụng, Q4-Q5 Phân tích)
- S09_EXIT_QUESTIONS: 45 unique questions (18x diff=10, 15x diff=11, 12x diff=6)
"""

S09_L01_QUESTIONS = [
    # Q1: Thông hiểu
    (
        "Phòng Kinh doanh Vinamilk cần tổng hợp nhanh doanh thu của 18.000 dòng đơn hàng theo 6 khu vực và 5 dòng sữa mà không phải viết hàng loạt công thức `SUMIFS` thủ công. Vì sao Pivot Table trên Google Sheets là lựa chọn phù hợp nhất?",
        [
            "Cho phép kéo thả tự động gom nhóm và tổng hợp linh hoạt theo nhiều chiều dữ liệu",
            "Tự động kết nối trực tiếp vào máy chủ ngân hàng để thu hồi công nợ của từng đại lý",
            "Tự động xóa bỏ mọi dòng dữ liệu bị sai chính tả ngay bên trong bảng gốc 01_Raw_Data",
            "Chuyển đổi toàn bộ tệp bảng tính sang định dạng trang trình chiếu để gửi đi thuyết trình",
        ],
    ),
    # Q2: Vận dụng
    (
        "Để xây dựng bảng Pivot Table hiển thị tổng doanh thu của Vinamilk theo từng `Region` (Hàng) đối chiếu với từng `Channel` (Cột), chuyên viên cần kéo các trường vào đúng vùng nào trong Pivot table editor?",
        [
            "Đặt Region vào Rows, Channel vào Columns và Revenue vào vùng Values chọn hàm SUM",
            "Đặt Revenue vào Rows, Region vào Values chọn hàm SUM và Channel vào vùng Filters",
            "Đặt Channel vào Values chọn hàm COUNT, Revenue vào Columns và Region vào vùng Filters",
            "Đặt cả ba trường Region, Channel và Revenue vào chung vùng Rows rồi tắt vùng Values",
        ],
    ),
    # Q3: Vận dụng
    (
        "Trong bảng giao dịch Vinamilk, mỗi đơn hàng có một mã duy nhất dạng chuỗi ở cột `Order_ID` (ví dụ `VNM-2025-0012`). Khi kéo `Order_ID` vào vùng `Values` để đếm số đơn hàng theo từng khu vực, cần chọn phương thức tổng hợp (Summarize by) nào?",
        [
            "Chọn phương thức COUNTA hoặc COUNTUNIQUE thay vì hàm COUNT chỉ đếm riêng ô chứa số",
            "Chọn phương thức SUM để cộng dồn toàn bộ các chữ số nằm ở cuối mỗi mã đơn hàng đó",
            "Chọn phương thức AVERAGE để tính giá trị trung bình của toàn bộ danh sách mã đơn hàng",
            "Chọn phương thức MEDIAN để xác định mã đơn nằm ở đúng vị trí trung tâm của khu vực",
        ],
    ),
    # Q4: Phân tích
    (
        "Khi chuyên viên nhấn `Insert → Pivot table` trên tab `02_Clean_Data` của Vinamilk nhưng Google Sheets báo lỗi không tạo được bảng tổng hợp và thông báo thiếu tiêu đề cột. Nguyên nhân kỹ thuật nào có khả năng cao nhất?",
        [
            "Trong vùng dữ liệu chọn có ít nhất một cột bị bỏ trống ô tiêu đề ở dòng 1 hoặc có ô gộp",
            "Bảng dữ liệu sạch của Vinamilk vượt quá giới hạn tối đa 1.000 dòng của công cụ Pivot Table",
            "Cột doanh thu chưa được tô màu nền xanh đậm nên hệ thống không nhận diện được cột số liệu",
            "Các dòng đơn hàng chưa được sắp xếp sẵn theo thứ tự doanh thu từ cao xuống thấp trước đó",
        ],
    ),
    # Q5: Phân tích
    (
        "Một thực tập sinh kéo trường `Order_ID` (có 12.000 mã khác nhau) vào vùng `Columns` của Pivot Table thay vì vùng `Values`. Hậu quả nào sẽ lập tức xảy ra trên báo cáo Vinamilk?",
        [
            "Bảng tổng hợp giãn ngang ra hàng nghìn cột rời rạc khiến báo cáo không thể đọc hoặc lỗi tràn cột",
            "Hệ thống tự động gom 12.000 mã đơn hàng thành đúng 4 quý kinh doanh để hiển thị gọn trên màn hình",
            "Pivot Table tự động tính tổng doanh thu trung bình cho từng đại lý và ẩn toàn bộ mã đơn hàng đi",
            "Bảng gốc 02_Clean_Data lập tức bị xóa toàn bộ 12.000 dòng giao dịch do quá tải bộ nhớ trình duyệt",
        ],
    ),
]

S09_L02_QUESTIONS = [
    # Q1: Thông hiểu
    (
        "Trong Pivot Table báo cáo sản lượng sữa Vinamilk theo 8 vùng kinh doanh, tính năng `Show as → % of grand total` tại vùng `Values` mang lại giá trị phân tích trực tiếp nào cho người quản lý?",
        [
            "Hiển thị tỷ trọng đóng góp phần trăm của từng vùng so với tổng doanh thu toàn hệ thống",
            "Tự động tính tốc độ tăng trưởng doanh thu tháng này so với tháng trước của từng khu vực",
            "Chuyển toàn bộ số liệu doanh thu sang tỷ suất lợi nhuận gộp sau khi trừ giá vốn hàng bán",
            "Lọc giữ lại duy nhất các vùng đạt mức doanh thu vượt quá 50% tổng chỉ tiêu kế hoạch năm",
        ],
    ),
    # Q2: Vận dụng
    (
        "Bảng Pivot Table của Vinamilk đang tổng hợp cả đơn `Hoàn thành` và `Đã hủy`. Để báo cáo chỉ tính doanh thu thực tế của các đơn `Hoàn thành` mà không làm thay đổi dữ liệu gốc, bạn thực hiện thao tác nào?",
        [
            "Kéo trường Order_Status vào vùng Filters rồi chỉ tích chọn duy nhất giá trị Hoàn thành",
            "Xóa trực tiếp các dòng có nhãn Đã hủy ngay trên kết quả hiển thị của bảng Pivot Table",
            "Kéo trường Order_Status vào vùng Values rồi đổi phương thức tổng hợp sang hàm MIN",
            "Tô chữ màu trắng cho dòng Đã hủy trong Pivot Table để che khuất số liệu khỏi bảng in",
        ],
    ),
    # Q3: Vận dụng
    (
        "Để xếp hạng 10 dòng sản phẩm sữa Vinamilk từ doanh thu cao nhất xuống thấp nhất trong Pivot Table có `Product_Line` ở `Rows` và `SUM of Revenue` ở `Values`, bạn cần thiết lập mục sắp xếp như thế nào?",
        [
            "Tại mục Product_Line trong Rows, chọn Sort by là SUM of Revenue và Order là Descending",
            "Tại mục Product_Line trong Rows, chọn Sort by là Product_Line và Order là Ascending",
            "Tại mục Filters, bật bộ lọc theo điều kiện lớn hơn 0 rồi chọn sắp xếp theo bảng chữ cái",
            "Bôi đen cột tổng doanh thu trong Pivot Table rồi cắt dán thủ công từng dòng theo thứ tự giảm",
        ],
    ),
    # Q4: Phân tích
    (
        "Bảng tổng hợp đa chiều Pivot Table của Vinamilk đặt `Product_Line` ở `Rows`, `Quarter` (`Q1`–`Q4`) ở `Columns` và `SUM of Revenue` chọn `Show as → % of column`. Con số `38%` tại giao điểm dòng `Sữa tươi tiệt trùng` và cột `Q3` mang ý nghĩa gì?",
        [
            "Riêng trong Quý 3, dòng Sữa tươi tiệt trùng chiếm 38% tổng doanh thu của toàn bộ các dòng sữa",
            "Quý 3 đóng góp 38% vào tổng doanh thu cả bốn quý của riêng dòng Sữa tươi tiệt trùng",
            "Doanh thu dòng Sữa tươi tiệt trùng trong Quý 3 tăng trưởng thêm 38% so với kết quả của Quý 2",
            "Biên lợi nhuận ròng của dòng Sữa tươi tiệt trùng trong Quý 3 đạt chính xác mức 38% trên doanh thu",
        ],
    ),
    # Q5: Phân tích
    (
        "Khi đối chiếu Pivot Table doanh thu đa chiều của Vinamilk giữa `Miền Bắc` và `Miền Nam` theo 4 quý, tổng doanh thu toàn quốc tăng `+14%` ở Q4, nhưng riêng kênh `Siêu thị` tại Miền Bắc lại giảm `-19%`. Phát hiện này cho thấy ưu thế cốt lõi nào của phân tích đa chiều?",
        [
            "Phát hiện sớm điểm sụt giảm cục bộ bị che lấp phía sau con số tăng trưởng tổng hợp toàn hệ thống",
            "Chứng minh rằng số liệu tổng hợp toàn quốc chắc chắn bị lỗi công thức vì có một nhóm đi ngược chiều",
            "Giúp loại bỏ hoàn toàn nhu cầu làm sạch dữ liệu đầu vào nhờ cơ chế tự động bù trừ giữa các khu vực",
            "Khẳng định kênh Siêu thị tại Miền Bắc không còn đóng góp doanh thu và cần đóng cửa ngay lập tức",
        ],
    ),
]

S09_EXIT_QUESTIONS = [
    # ==================== 18 CÂU VẬN DỤNG (difficulty = 10) ====================
    (
        10,
        "Chuyên viên dữ liệu Vinamilk muốn tạo Pivot Table từ bảng `02_Clean_Data` (`A1:L2500`) sang một trang tính riêng biệt để không đè lên dữ liệu sạch. Thao tác chuẩn trên Google Sheets là gì?",
        [
            "Đặt con trỏ trong vùng bảng sạch, chọn Insert rồi Pivot table và chọn mục New sheet",
            "Đặt con trỏ tại ô trống ngoài bảng, chọn Format rồi Pivot table và chọn mục Existing sheet",
            "Bôi đen riêng cột doanh thu, chọn Data rồi Split text to columns và chọn mục New sheet",
            "Mở một tệp Google Sheets khác hoàn toàn rồi sao chép tay từng tiêu đề sang trang tính mới",
        ],
        [
            "Đúng. Vì đặt con trỏ trong bảng sạch rồi chọn Insert → Pivot table → New sheet giúp Google Sheets tự nhận diện toàn vùng liên tục và tách sang tab báo cáo sạch sẽ.",
            "Sai. Vì lệnh Pivot table nằm trong trình đơn Insert chứ không nằm trong Format, và đặt ngoài bảng khiến hệ thống không tự nhận vùng dữ liệu.",
            "Sai. Vì Split text to columns dùng để tách chuỗi văn bản chứ không tạo bảng tổng hợp Pivot Table.",
            "Sai. Vì tạo tệp mới và sao chép tay làm mất liên kết động với bảng dữ liệu sạch `02_Clean_Data`.",
        ],
    ),
    (
        10,
        "Trong báo cáo khu vực của Vinamilk, quản lý cần biết giá trị trung bình mỗi đơn hàng theo từng kênh phân phối (`Siêu thị`, `Tạp hóa`, `Online`). Khi kéo `Revenue` vào `Values` của Pivot Table, cần chọn phương thức tổng hợp nào?",
        [
            "Chọn hàm AVERAGE trong mục Summarize by của trường Revenue tại vùng Values",
            "Chọn hàm SUM trong mục Summarize by rồi chia nhẩm bằng tay cho số kênh phân phối",
            "Chọn hàm COUNT trong mục Summarize by để xem giá trị trung bình của các đơn hàng",
            "Chọn hàm MAX trong mục Summarize by để lấy ra giá trị đại diện trung tâm của kênh",
        ],
        [
            "Đúng. Vì trong bảng dữ liệu mỗi dòng là một đơn hàng, chọn `Summarize by → AVERAGE` trên cột `Revenue` trả về ngay giá trị đơn hàng trung bình theo từng kênh.",
            "Sai. Vì chia tổng doanh thu cho số kênh phân phối (3 kênh) cho ra doanh thu trung bình mỗi kênh chứ không phải mỗi đơn hàng.",
            "Sai. Vì COUNT chỉ đếm số lượng dòng có giá trị số chứ không tính trung bình cộng doanh thu.",
            "Sai. Vì MAX chỉ trả về giá trị của một đơn hàng lớn nhất duy nhất chứ không phải mức trung bình.",
        ],
    ),
    (
        10,
        "Phòng bán hàng Vinamilk muốn biết có bao nhiêu **đại lý khác nhau** đã phát sinh đơn hàng trong từng tháng (biết một đại lý mua lặp lại nhiều lần trong cùng tháng). Khi kéo `Dealer_ID` vào `Values`, phương thức tổng hợp nào trả về kết quả chính xác?",
        [
            "Chọn COUNTUNIQUE để đếm chính xác số mã đại lý không trùng lặp trong từng tháng",
            "Chọn COUNTA để đếm toàn bộ số lần mã đại lý xuất hiện trong các dòng giao dịch tháng",
            "Chọn SUM để cộng toàn bộ mã số đại lý lại rồi chia cho tổng số ngày trong tháng đó",
            "Chọn COUNT để đếm số đại lý vì hàm COUNT tự động loại bỏ toàn bộ mã đại lý bị lặp lại",
        ],
        [
            "Đúng. Vì COUNTUNIQUE đếm số giá trị phân biệt (distinct count), nên một đại lý mua 10 đơn trong tháng chỉ được tính là 1 đại lý duy nhất.",
            "Sai. Vì COUNTA đếm tổng số dòng giao dịch không rỗng, tức là đếm số đơn hàng chứ không phải số đại lý duy nhất.",
            "Sai. Vì mã đại lý là định danh (ID), không thể thực hiện phép cộng SUM để tìm số lượng đại lý.",
            "Sai. Vì hàm COUNT chỉ đếm ô số học và hoàn toàn không tự loại bỏ giá trị trùng lặp.",
        ],
    ),
    (
        10,
        "Để xem đồng thời cả **Tổng doanh thu** (`SUM`) và **Tỷ trọng đóng góp %** (`% of grand total`) của từng dòng sản phẩm Vinamilk trên cùng một bảng Pivot Table, chuyên viên cần thao tác như thế nào?",
        [
            "Kéo trường Revenue vào vùng Values hai lần: lần một giữ Default, lần hai đổi Show as sang % of grand total",
            "Tạo hai tệp Google Sheets riêng biệt rồi dùng công thức liên kết hai cột sang một trang tính thứ ba",
            "Kéo trường Revenue vào vùng Rows một lần và vào vùng Columns một lần để hiển thị song song hai cột",
            "Chỉ kéo Revenue vào Values một lần rồi gõ trực tiếp công thức chia phần trăm đè vào cột kế bên trong bảng",
        ],
        [
            "Đúng. Vì Pivot Table cho phép thêm cùng một trường số liệu nhiều lần vào vùng `Values` với các chế độ `Show as` khác nhau (giá trị tuyệt đối cạnh tỷ trọng %).",
            "Sai. Vì tách sang hai tệp riêng biệt cực kỳ rườm rà và không cần thiết khi Pivot Table hỗ trợ đa trường Values.",
            "Sai. Vì kéo trường định lượng doanh thu vào Rows hoặc Columns sẽ tạo ra hàng nghìn nhãn giá trị rời rạc, sai bản chất tổng hợp.",
            "Sai. Vì viết công thức thủ công ngay bên cạnh sẽ không tự co giãn khi bảng Pivot thay đổi số dòng do lọc dữ liệu.",
        ],
    ),
    (
        10,
        "Trong Pivot Table của Vinamilk có cột `Order_Date` định dạng ngày chuẩn ở vùng `Rows` (gồm 365 ngày rời rạc trong năm 2025). Thao tác nhanh nào trong Pivot Table giúp gom 365 ngày thành 12 tháng (`Month`) hoặc 4 quý (`Quarter`)?",
        [
            "Nhấn chuột phải vào một ô ngày trong Pivot Table chọn Create pivot date group rồi chọn Year-Month hoặc Quarter",
            "Dùng lệnh Find and Replace ngay trên bảng Pivot Table để sửa từng ngày trong tháng 1 thành nhãn Tháng 1",
            "Xóa toàn bộ cột Order_Date khỏi bảng dữ liệu sạch rồi nhập lại bằng tay tên tháng cho 20.000 dòng đơn hàng",
            "Kéo cột Order_Date sang vùng Values rồi đổi phương thức tổng hợp từ SUM sang hàm AVERAGE để tự gom tháng",
        ],
        [
            "Đúng. Vì tính năng `Create pivot date group` trên Google Sheets cho phép gom nhóm tự động ngày chuẩn thành Năm, Quý, Tháng ngay trong Pivot Table mà không cần sửa nguồn.",
            "Sai. Vì bảng Pivot Table là kết quả tự động tính toán, không thể dùng Find and Replace để ghi đè nhãn ngày trực tiếp.",
            "Sai. Vì xóa cột ngày gốc làm mất chi tiết phân tích theo ngày và gõ tay 20.000 dòng cực kỳ tốn công, dễ sai sót.",
            "Sai. Vì kéo cột ngày vào Values và lấy AVERAGE chỉ tính ra một con số trung bình serial ngày vô nghĩa.",
        ],
    ),
    (
        10,
        "Ban lãnh đạo Vinamilk chỉ muốn xem nhóm **Top 5 tỉnh thành** đóng góp doanh thu cao nhất trong tổng số 63 tỉnh thành trên Pivot Table. Cách thiết lập nào gọn và chuẩn nhất trên Google Sheets?",
        [
            "Sắp xếp Province giảm dần theo SUM of Revenue và dùng bộ lọc điều kiện hoặc lọc Top theo ngưỡng phù hợp",
            "Xóa vĩnh viễn dữ liệu của 58 tỉnh thành có doanh thu thấp hơn khỏi tab 02_Clean_Data để bảng gọn",
            "Kéo trường Province sang vùng Columns rồi ẩn thủ công 58 cột tỉnh thành nằm ở phía bên phải bảng",
            "Giữ nguyên thứ tự A đến Z của 63 tỉnh thành rồi tô màu đỏ vào 5 dòng bất kỳ nằm ở đầu bảng",
        ],
        [
            "Đúng. Vì sắp xếp giảm dần theo `SUM of Revenue` kết hợp bộ lọc trong Pivot Table giúp hiển thị ngay nhóm dẫn đầu mà vẫn bảo toàn 100% dữ liệu sạch.",
            "Sai. Vì xóa dữ liệu 58 tỉnh thành khỏi bảng sạch làm mất thông tin toàn quốc và phá hỏng các phân tích khác.",
            "Sai. Vì đẩy 63 tỉnh sang Columns làm bảng tràn ngang rất xấu, còn ẩn cột thủ công sẽ sai lệch ngay khi thứ hạng thay đổi.",
            "Sai. Vì xếp theo A-Z rồi tô 5 dòng đầu chỉ là 5 tỉnh có tên bắt đầu bằng chữ cái đầu chứ không phải Top 5 doanh thu.",
        ],
    ),
    (
        10,
        "Chuyên viên muốn biết đơn hàng lớn nhất và nhỏ nhất của mỗi nhóm sữa Vinamilk để kiểm tra biên độ giá trị đơn. Phương thức tổng hợp nào trong vùng `Values` đáp ứng yêu cầu này?",
        [
            "Thêm Revenue hai lần vào Values, lần đầu chọn hàm MAX và lần thứ hai chọn hàm MIN",
            "Thêm Revenue hai lần vào Values, lần đầu chọn hàm SUM và lần thứ hai chọn hàm COUNT",
            "Thêm Revenue vào Filters rồi nhập thủ công giá trị lớn nhất và nhỏ nhất vào ô lọc",
            "Thêm Revenue vào Rows rồi bật tùy chọn Show totals để hiển thị giá trị cực đại ở cuối",
        ],
        [
            "Đúng. Vì hàm MAX trả về giá trị đơn hàng cao nhất và hàm MIN trả về giá trị đơn hàng thấp nhất trong từng nhóm sản phẩm.",
            "Sai. Vì SUM và COUNT chỉ cho biết tổng doanh thu và số dòng chứ không thể hiện đơn lớn nhất hay nhỏ nhất.",
            "Sai. Vì Filters dùng để lọc loại bỏ bản ghi theo điều kiện chứ không tính toán giá trị lớn nhất và nhỏ nhất.",
            "Sai. Vì Show totals chỉ tính dòng tổng cộng cuối bảng, không tìm ra đơn lớn nhất và nhỏ nhất của từng nhóm.",
        ],
    ),
    (
        10,
        "Khi tạo Pivot Table phân cấp 2 tầng ở vùng `Rows` cho Vinamilk (tầng trên là `Region`, tầng dưới là `Province`), chuyên viên muốn tắt bớt các dòng tổng phụ trung gian cho bảng đỡ rối khi copy đi vẽ biểu đồ. Cần bỏ tích tùy chọn nào?",
        [
            "Bỏ tích hộp kiểm Show totals tại trường Region hoặc trường con tương ứng trong vùng Rows",
            "Xóa hoàn toàn trường Region khỏi vùng Rows để bảng chỉ còn duy nhất một cột tổng chung",
            "Bỏ tích hộp kiểm Repeat row labels rồi chuyển toàn bộ các trường sang vùng Filters của bảng",
            "Chọn toàn bộ dòng tổng phụ trên kết quả bảng Pivot rồi nhấn phím Delete để xóa thủ công",
        ],
        [
            "Đúng. Vì bỏ tích `Show totals` trong Pivot table editor tắt gọn các dòng subtotal/Grand Total đúng cách mà không phá cấu trúc Pivot.",
            "Sai. Vì xóa trường Region sẽ làm mất chiều phân cấp khu vực mà báo cáo đang cần đối chiếu.",
            "Sai. Vì đẩy các trường sang Filters sẽ làm bảng tổng hợp biến mất hết các dòng chi tiết.",
            "Sai. Vì Pivot Table là vùng công thức động; nhấn phím Delete trên một vài dòng trong bảng không thể xóa được dòng tổng phụ.",
        ],
    ),
    (
        10,
        "Trong bảng Pivot Table doanh thu Vinamilk theo kênh, bạn muốn lọc nhanh chỉ giữ lại các dòng sản phẩm có chứa cụm từ `Sữa chua` trong tên sản phẩm mà không phải tích tay từng mã vị. Trong vùng `Filters`, bạn nên chọn cách lọc nào?",
        [
            "Chọn Filter by condition rồi chọn quy tắc Text contains và nhập cụm từ Sữa chua",
            "Chọn Filter by condition rồi chọn quy tắc Greater than và nhập cụm từ Sữa chua",
            "Chọn Filter by values rồi bỏ tích toàn bộ danh sách sản phẩm và nhấn nút OK lưu lại",
            "Chọn Filter by condition rồi chọn quy tắc Is empty để hiển thị các dòng tên Sữa chua",
        ],
        [
            "Đúng. Vì `Filter by condition → Text contains → " + "\"Sữa chua\"" + "` tự động giữ lại mọi dòng sản phẩm chứa chuỗi này kể cả khi dữ liệu mới phát sinh thêm hương vị mới.",
            "Sai. Vì `Greater than` là toán tử so sánh định lượng dùng cho số hoặc ngày, không dùng để tìm chuỗi con trong tên sản phẩm.",
            "Sai. Vì bỏ tích toàn bộ danh sách trong `Filter by values` sẽ làm bảng Pivot Table trống rỗng hoàn toàn.",
            "Sai. Vì `Is empty` chỉ lọc các ô bị bỏ trống dữ liệu chứ không lọc nhóm sản phẩm Sữa chua.",
        ],
    ),
    (
        10,
        "Để tính tỷ suất lợi nhuận gộp (`Gross_Margin = SUM(Gross_Profit) / SUM(Revenue)`) ngay bên trong Pivot Table của Vinamilk mà không bị sai lệch do lấy trung bình cộng các tỷ lệ từng dòng, bạn nên dùng tính năng nào trong vùng `Values`?",
        [
            "Nhấn Add tại Values chọn Calculated field rồi nhập công thức =Gross_Profit/Revenue",
            "Kéo cột Gross_Margin có sẵn vào Values rồi chọn phương thức tổng hợp SUM để cộng tỷ lệ",
            "Kéo cột Gross_Margin có sẵn vào Values rồi chọn phương thức tổng hợp AVERAGE cho các dòng",
            "Kéo cả Gross_Profit và Revenue vào chung vùng Filters để hệ thống tự chia tỷ suất lợi nhuận",
        ],
        [
            "Đúng. Vì `Calculated field` tính tỷ số từ tổng tử số chia tổng mẫu số (`SUM(Gross_Profit)/SUM(Revenue)`), cho ra tỷ suất lợi nhuận có trọng số chính xác tuyệt đối.",
            "Sai. Vì cộng dồn phần trăm (`SUM`) của từng đơn hàng sẽ tạo ra con số hàng nghìn phần trăm hoàn toàn vô nghĩa.",
            "Sai. Vì lấy `AVERAGE` trực tiếp trên cột phần trăm của từng dòng là trung bình không trọng số, sẽ sai lệch mạnh khi giá trị các đơn hàng chênh lệch nhau.",
            "Sai. Vì vùng Filters chỉ dùng để lọc dữ liệu đầu vào, không có chức năng thực hiện phép chia tạo chỉ số mới.",
        ],
    ),
    (
        10,
        "Tại Vinamilk, bảng Pivot Table đang có `Channel` ở `Rows` và `Quarter` ở `Columns`. Khi bạn muốn biết **trong từng kênh bán hàng**, tỷ trọng doanh thu phân bổ qua 4 quý (tổng hàng ngang của mỗi kênh bằng 100%), bạn chọn chế độ `Show as` nào?",
        [
            "Chọn Show as là % of row để mỗi dòng kênh bán hàng có tổng bốn quý bằng đúng 100%",
            "Chọn Show as là % of column để mỗi cột quý kinh doanh có tổng các kênh bằng đúng 100%",
            "Chọn Show as là % of grand total để chia mỗi ô cho tổng doanh thu cả năm toàn hệ thống",
            "Chọn Show as là Default để hệ thống tự hiển thị tỷ trọng phần trăm theo cả hàng và cột",
        ],
        [
            "Đúng. Vì `% of row` chia giá trị từng quý cho tổng doanh thu của chính hàng (kênh bán hàng) đó, giúp nhìn rõ tính mùa vụ theo quý trong nội bộ từng kênh.",
            "Sai. Vì `% of column` lại tính cơ cấu tỷ trọng giữa các kênh trong cùng một quý (tổng cột dọc bằng 100%).",
            "Sai. Vì `% of grand total` chia cho tổng cả năm của toàn bộ các kênh nên tổng hàng ngang của một kênh không bằng 100%.",
            "Sai. Vì chế độ `Default` chỉ hiển thị giá trị số tuyệt đối (doanh thu bằng tiền) chứ không hiển thị tỷ lệ phần trăm.",
        ],
    ),
    (
        10,
        "Sau khi hoàn thành Pivot Table trên tab `03_Analysis_Pivot`, bộ phận kinh doanh Vinamilk bổ sung thêm `300` dòng đơn hàng mới của tháng 12 vào cuối tab `02_Clean_Data` (từ dòng `2501` đến `2800`). Để Pivot Table cập nhật đủ 300 dòng mới này, bạn cần làm gì?",
        [
            "Mở Pivot table editor và điều chỉnh lại vùng Data range mở rộng đến dòng 2800 (hoặc cả cột)",
            "Xóa hoàn toàn tab 03_Analysis_Pivot và tạo lại từ đầu toàn bộ cấu hình Rows, Columns, Values",
            "Đóng trình duyệt rồi mở lại tệp Google Sheets vì vùng cố định A1:L2500 tự động giãn tới 2800",
            "Dán trực tiếp 300 dòng đơn hàng mới vào cuối bảng kết quả trên tab 03_Analysis_Pivot hiện tại",
        ],
        [
            "Đúng. Vì chỉ cần sửa ô `Data range` trong Pivot table editor từ `02_Clean_Data!A1:L2500` thành `02_Clean_Data!A1:L2800` (hoặc `A:L`), toàn bộ cấu hình Pivot sẽ tự cập nhật tức thì.",
            "Sai. Vì không cần mất công xóa và dựng lại từ đầu toàn bộ Pivot Table khi chỉ cần mở rộng tham số `Data range`.",
            "Sai. Vì nếu phạm vi cũ đang khóa cứng ở dòng 2500 thì tải lại trang không tự mở rộng vùng sang dòng 2800.",
            "Sai. Vì dán dữ liệu giao dịch vào cuối tab báo cáo Pivot sẽ phá vỡ bố cục và không được tính vào bảng tổng hợp.",
        ],
    ),
    (
        10,
        "Khi trình bày bảng Pivot Table có 2 tầng dòng (`Region` và `Product_Line`) của Vinamilk để người khác có thể sao chép bảng đi lọc tiếp mà không bị trống tên khu vực ở các dòng con, bạn nên bật tùy chọn nào trong Pivot table editor?",
        [
            "Tích chọn Repeat row labels tại trường Region để lặp lại đầy đủ tên khu vực trên mọi dòng",
            "Tắt toàn bộ tiêu đề cột của bảng Pivot Table để các dòng con tự động dịch sang bên trái",
            "Kéo trường Region từ vùng Rows xuống vùng Values để hệ thống hiển thị tên khu vực ở cột số",
            "Bật tùy chọn Show totals ở cả ba vùng để hệ thống tự động điền tên khu vực vào các ô trống",
        ],
        [
            "Đúng. Vì tùy chọn `Repeat row labels` lấp đầy tên khu vực cho mọi dòng sản phẩm thuộc khu vực đó, giúp bảng rõ ràng và dễ tái sử dụng làm nguồn dữ liệu phụ.",
            "Sai. Vì tắt tiêu đề cột làm người xem không hiểu ý nghĩa các cột và không giải quyết việc trống nhãn khu vực ở dòng con.",
            "Sai. Vì kéo trường phân loại Region vào Values chỉ trả về số đếm COUNTA chứ không lặp lại tên khu vực.",
            "Sai. Vì Show totals chỉ thêm dòng tổng cộng ở cuối mỗi nhóm chứ không lặp lại nhãn nhóm cho từng dòng con.",
        ],
    ),
    (
        10,
        "Chuyên viên muốn kiểm tra nhanh chi tiết tất cả các đơn hàng gốc cấu thành nên con số `1,45 tỷ` tại ô giao điểm giữa `Miền Trung` và `Sữa bột` trên bảng Pivot Table Vinamilk. Thao tác nào trên Google Sheets thực hiện nhanh nhất?",
        [
            "Nhấp đúp chuột (Double-click) trực tiếp vào ô giá trị 1,45 tỷ để mở tab chi tiết tự động",
            "Nhấn chuột phải vào ô 1,45 tỷ rồi chọn Delete value để hệ thống hiển thị danh sách đơn gốc",
            "Kéo thả ô 1,45 tỷ sang một tab mới để tách riêng toàn bộ dòng giao dịch của khu vực đó",
            "Đổi phương thức tổng hợp của ô đó từ SUM sang TEXT để hiện toàn bộ mã đơn trong cùng ô",
        ],
        [
            "Đúng. Vì tính năng Drill-down (nhấp đúp chuột vào một ô giá trị trong Pivot Table) tự động sinh ra một trang tính mới trích lọc đúng các dòng gốc tạo nên con số đó.",
            "Sai. Vì không thể xóa giá trị từng ô trong Pivot Table và thao tác xóa không hiển thị chi tiết bản ghi gốc.",
            "Sai. Vì kéo thả ô giá trị từ bảng Pivot không trích xuất được các dòng dữ liệu nguồn tương ứng.",
            "Sai. Vì vùng Values không có phương thức tổng hợp TEXT để ghép toàn bộ danh sách mã đơn vào một ô.",
        ],
    ),
    (
        10,
        "Phòng Kế hoạch Vinamilk cần báo cáo Pivot Table cho phép lãnh đạo chọn nhanh từng `Khu vực` ngay trên giao diện trang báo cáo mà không cần mở bảng `Pivot table editor` phức tạp bên phải. Công cụ hỗ trợ nào trên Google Sheets đáp ứng tốt nhất?",
        [
            "Chèn bộ lọc trực quan Slicer (Data → Add a slicer) gắn với trường Region trên trang báo cáo",
            "Chèn thêm cột ghi chú bằng tay bên cạnh bảng Pivot để người xem tự gõ tên khu vực cần lọc",
            "Khóa quyền chỉnh sửa toàn bộ trang tính để lãnh đạo chỉ xem được duy nhất khu vực Miền Nam",
            "Tạo 63 tệp Google Sheets tách biệt cho 63 tỉnh thành rồi gửi 63 đường dẫn khác nhau qua email",
        ],
        [
            "Đúng. Vì `Slicer` (Data → Add a slicer) tạo nút bộ lọc nổi trực quan, cho phép lãnh đạo lọc tương tác đồng thời cả Pivot Table và biểu đồ trên trang báo cáo.",
            "Sai. Vì cột ghi chú nhập tay không có kết nối lọc tự động tới bảng Pivot Table.",
            "Sai. Vì khóa trang tính không giúp lãnh đạo chuyển đổi linh hoạt giữa các khu vực theo nhu cầu xem báo cáo.",
            "Sai. Vì chia thành 63 tệp rời rạc gây phân mảnh, khó bảo trì và đi ngược mục tiêu tổng hợp tương tác của Pivot Table.",
        ],
    ),
    (
        10,
        "Khi kéo trường `Quantity` (Số lượng thùng sữa bán ra) và `Revenue` (Doanh thu) vào vùng `Values` của Pivot Table Vinamilk với `Product_Line` ở `Rows`, bảng kết quả mặc định hiển thị hai cột song song. Nếu muốn hiển thị tên từng chỉ số xếp theo từng hàng dưới mỗi sản phẩm, bạn đổi thiết lập `Values` thành gì?",
        [
            "Đổi tùy chọn Values từ Show as Columns sang Show as Rows trong bảng Pivot table editor",
            "Xóa trường Quantity khỏi vùng Values rồi kéo trường đó lên đặt tại vùng Filters của bảng",
            "Sao chép toàn bộ bảng Pivot Table rồi dán chuyển vị (Paste transposed) sang một tab khác",
            "Gộp hai cột Quantity và Revenue thành một chuỗi duy nhất trên bảng gốc 02_Clean_Data",
        ],
        [
            "Đúng. Vì Pivot table editor cho phép chọn hiển thị các trường Values theo cột (`Columns`) hoặc xếp chồng theo dòng (`Rows`) cực kỳ linh hoạt.",
            "Sai. Vì đưa Quantity sang Filters sẽ làm mất cột số lượng thùng bán ra trên báo cáo.",
            "Sai. Vì Paste transposed tạo bản sao tĩnh, làm mất khả năng cập nhật động của Pivot Table.",
            "Sai. Vì gộp hai chỉ số định lượng thành một chuỗi văn bản sẽ phá hỏng hoàn toàn khả năng tính toán số học.",
        ],
    ),
    (
        10,
        "Trong bảng Pivot Table so sánh hiệu quả các đại lý Vinamilk, bạn cần lọc chỉ hiển thị những đại lý có tổng doanh thu đạt từ `500.000.000đ` trở lên. Bạn cần cấu hình quy tắc nào trong mục `Filters`?",
        [
            "Thêm Dealer_Name vào Filters hoặc lọc theo điều kiện tùy chỉnh dựa trên ngưỡng 500.000.000đ",
            "Thêm Order_Date vào Filters rồi chọn quy tắc Greater than 500.000.000đ cho ngày bán",
            "Đổi định dạng cột doanh thu sang màu xanh cho mọi số lớn hơn 500 triệu mà không cần lọc",
            "Sắp xếp tên đại lý từ Z đến A vì các đại lý doanh thu cao luôn nằm ở đầu bảng chữ cái Z",
        ],
        [
            "Đúng. Vì thiết lập bộ lọc theo điều kiện/ngưỡng doanh thu trên Pivot Table giúp thu gọn báo cáo tập trung vào nhóm đại lý trọng điểm từ 500 triệu trở lên.",
            "Sai. Vì cột Order_Date chứa dữ liệu ngày tháng chứ không phải doanh thu nên không thể so sánh với 500 triệu.",
            "Sai. Vì chỉ đổi màu định dạng không ẩn đi các đại lý dưới ngưỡng 500 triệu khỏi bảng tổng hợp.",
            "Sai. Vì tên đại lý theo thứ tự bảng chữ cái không liên quan gì đến quy mô doanh thu của đại lý đó.",
        ],
    ),
    (
        10,
        "Chuyên viên đang kiểm tra doanh thu Vinamilk theo `Region` (Rows) và `Channel` (Columns). Một số giao điểm không phát sinh giao dịch (ví dụ `Tây Nguyên` chưa bán trên kênh `Xuất khẩu`) đang hiển thị ô trống gây khó nhìn khi trình bày. Cách xử lý phù hợp là gì?",
        [
            "Hiểu rõ ô trống nghĩa là không có giao dịch phát sinh và giữ cấu trúc sạch hoặc xử lý hiển thị khi trình bày báo cáo",
            "Gõ trực tiếp số 0 đè lên các ô trống ngay bên trong bảng kết quả Pivot Table để lấp đầy bảng",
            "Thêm các dòng giao dịch ảo có doanh thu bằng 1 đồng vào bảng gốc để xóa hết các ô trống trong Pivot",
            "Xóa hoàn toàn cột Xuất khẩu khỏi dữ liệu sạch dù các khu vực khác đang có doanh thu rất cao",
        ],
        [
            "Đúng. Vì ô trống trong Pivot Table phản ánh trung thực không có bản ghi giao dịch tại giao điểm đó; không sửa đè lên vùng Pivot động mà xử lý ở lớp trình bày hoặc ghi chú rõ ràng.",
            "Sai. Vì gõ trực tiếp giá trị vào bên trong vùng kết quả của Pivot Table sẽ làm hỏng cấu trúc hoặc báo lỗi không thể ghi đè vùng Pivot.",
            "Sai. Vì chèn dữ liệu giả 1 đồng sẽ làm sai lệch số lượng đơn hàng (`COUNTA`) và kéo sai giá trị trung bình (`AVERAGE`/`AOV`).",
            "Sai. Vì xóa cả kênh Xuất khẩu sẽ làm mất doanh thu thật của các vùng kinh doanh khác.",
        ],
    ),

    # ==================== 15 CÂU PHÂN TÍCH (difficulty = 11) ====================
    (
        11,
        "Trong bảng Pivot Table doanh thu theo tỉnh thành của Vinamilk, chuyên viên thấy xuất hiện cùng lúc 3 dòng riêng biệt: `Hồ Chí Minh`, `Ho Chi Minh` và `TP. HCM`. Hiện tượng này phản ánh lỗi ở khâu nào và cần khắc phục ở đâu?",
        [
            "Phản ánh dữ liệu cột tỉnh thành chưa được chuẩn hóa nhất quán và phải sửa tại bảng 02_Clean_Data",
            "Phản ánh lỗi phần mềm của công cụ Pivot Table và cần cài đặt lại trình duyệt Chrome ngay lập tức",
            "Phản ánh hệ thống tự tách thành phố lớn thành 3 quận nên chỉ cần giữ nguyên cả ba dòng trên bảng",
            "Phản ánh lỗi chọn sai hàm tổng hợp nên chỉ cần đổi từ SUM sang COUNTA là ba dòng tự gộp lại",
        ],
        [
            "Đúng. Vì Pivot Table gom nhóm theo đúng từng chuỗi ký tự chính xác; dữ liệu bẩn chưa chuẩn hóa sẽ tách cùng một thành phố thành nhiều dòng, cần làm sạch tại nguồn `02_Clean_Data`.",
            "Sai. Vì đây không phải lỗi trình duyệt hay lỗi Pivot Table mà là hậu quả tất yếu của dữ liệu đầu vào thiếu đồng nhất.",
            "Sai. Vì đây là cùng một thành phố viết theo 3 cách khác nhau, giữ nguyên sẽ chia cắt doanh thu thực tế làm sai thứ hạng.",
            "Sai. Vì đổi hàm tổng hợp từ SUM sang COUNTA không hề gộp các nhãn chữ khác nhau ở cột Rows lại thành một.",
        ],
    ),
    (
        11,
        "Khi tạo Pivot Table trên tab `02_Clean_Data` của Vinamilk, cột `SUM of Revenue` ở bảng tổng hợp lại hiển thị bằng `0` cho tất cả các dòng sản phẩm dù bảng gốc nhìn thấy đầy đủ các số doanh thu như `15.200.000`. Nguyên nhân kỹ thuật khả dĩ nhất là gì?",
        [
            "Cột Revenue trong bảng nguồn đang bị lưu ở kiểu chuỗi văn bản nên hàm SUM của Pivot không cộng được",
            "Bảng Pivot Table mặc định ẩn giá trị doanh thu khi tổng số tiền vượt quá mức 10 triệu đồng mỗi dòng",
            "Người làm đã đặt tên tab 02_Clean_Data có chứa dấu gạch dưới nên Pivot Table từ chối đọc số tiền",
            "Đơn vị tiền tệ Đồng quá lớn nên hàm SUM trong Pivot Table tự quy tròn toàn bộ giá trị về số 0",
        ],
        [
            "Đúng. Vì nếu cột doanh thu chứa ký tự ẩn, khoảng trắng hoặc bị lưu dưới dạng Text, Pivot Table dùng `SUM` sẽ bỏ qua mọi giá trị văn bản và trả về 0.",
            "Sai. Vì Pivot Table xử lý chính xác các con số hàng nghìn tỷ đồng mà không hề ẩn giá trị lớn.",
            "Sai. Vì dấu gạch dưới trong tên trang tính hoàn toàn hợp lệ và là quy chuẩn đặt tên khuyên dùng.",
            "Sai. Vì Google Sheets hỗ trợ tính toán chính xác số nguyên lên tới 15 chữ số, không làm tròn tiền Đồng về 0.",
        ],
    ),
    (
        11,
        "Một chuyên viên muốn tính Tỷ suất lợi nhuận gộp theo từng kênh của Vinamilk bằng cách tạo cột `Margin_Pct = Profit / Revenue` trên từng dòng đơn hàng ở `02_Clean_Data`, rồi kéo `Margin_Pct` vào `Values` của Pivot Table chọn `AVERAGE`. Kết quả kênh Siêu thị ra `28%`, nhưng thực tế `Tổng Lợi nhuận / Tổng Doanh thu` lại chỉ là `21%`. Vì sao có độ lệch 7 điểm phần trăm này?",
        [
            "Vì AVERAGE trên từng dòng gán trọng số ngang nhau cho đơn nhỏ biên cao và đơn lớn biên thấp",
            "Vì Pivot Table bị lỗi làm tròn số khi xử lý cột chứa ký hiệu phần trăm ở dữ liệu nguồn",
            "Vì kênh Siêu thị có nhiều hơn 100 đơn hàng nên hàm AVERAGE tự động cộng thêm 7% sai số",
            "Vì công thức Tổng Lợi nhuận chia Tổng Doanh thu là sai, phải tin theo kết quả 28% của AVERAGE",
        ],
        [
            "Đúng. Vì trung bình cộng của các tỷ lệ (Average of Ratios) không xét tới quy mô doanh thu từng đơn (sai bẫy trung bình không trọng số); tỷ suất thực của kênh bắt buộc phải tính qua Calculated Field `=Profit/Revenue`.",
            "Sai. Vì đây là sai lầm toán học về trung bình có trọng số, không phải lỗi làm tròn phần mềm.",
            "Sai. Vì hàm AVERAGE không bao giờ tự cộng thêm sai số khi vượt quá 100 dòng.",
            "Sai. Vì trong tài chính kinh doanh, biên lợi nhuận của kênh bắt buộc bằng Tổng lợi nhuận chia Tổng doanh thu (21%).",
        ],
    ),
    (
        11,
        "Bảng Pivot Table của Vinamilk hiển thị một dòng có nhãn trống `(blank)` ở cột `Rows` kèm doanh thu `0đ` hoặc số liệu lạ khi bạn chọn vùng nguồn là cả cột `A:L`. Nguyên nhân của dòng `(blank)` này là gì và xử lý ra sao?",
        [
            "Do vùng nguồn A:L quét cả các dòng trống phía dưới bảng dữ liệu; cần lọc bỏ ô rỗng (Is not empty) ở Filters",
            "Do hệ thống tự tạo một dòng dự phòng cho doanh thu tháng sau nên bắt buộc phải giữ lại trong báo cáo",
            "Do có lỗi mất kết nối mạng khi tạo bảng nên cần đóng tài khoản Google và đăng nhập lại từ đầu",
            "Do công thức SUM trong Pivot Table luôn sinh thêm một dòng trống cố định để cân bằng định dạng in",
        ],
        [
            "Đúng. Vì chọn nguyên cột `A:L` giúp tự cập nhật khi thêm dòng mới nhưng đồng thời quét cả các dòng trống cuối sheet thành nhóm `(blank)`; chỉ cần thêm bộ lọc `Filter by condition → Is not empty` để loại bỏ gọn gàng.",
            "Sai. Vì Pivot Table không tự tạo dòng dự phòng tương lai; dòng `(blank)` hoàn toàn xuất phát từ các ô trống trong vùng nguồn.",
            "Sai. Vì lỗi mạng không tạo ra nhãn `(blank)` bên trong Pivot Table.",
            "Sai. Vì hàm SUM không sinh dòng trống cố định để cân bằng định dạng in.",
        ],
    ),
    (
        11,
        "Khi xây dựng Pivot Table so sánh doanh thu giữa `5 dòng sản phẩm` và `3 kênh bán hàng` của Vinamilk, hai chuyên viên bố trí khác nhau: Bạn A đặt `Product_Line` ở `Rows` và `Channel` ở `Columns`; Bạn B đặt cả `Product_Line` và `Channel` chồng vào `Rows` và để trống `Columns`. So sánh nào đúng về hiệu quả đọc bảng?",
        [
            "Cách của bạn A tạo ma trận đối chiếu ngang-dọc gọn gàng dễ so sánh chéo giữa các kênh cùng lúc",
            "Cách của bạn A hoàn toàn sai vì Pivot Table không cho phép điền đồng thời cả Rows và Columns",
            "Cách của bạn B cho ra tổng doanh thu toàn hệ thống lớn hơn cách của bạn A do có nhiều dòng hơn",
            "Cách của bạn B luôn bắt buộc dùng khi số lượng kênh bán hàng ít hơn hoặc bằng 3 giá trị phân loại",
        ],
        [
            "Đúng. Vì với chiều thứ hai chỉ có 3 giá trị gọn (`Channel`), đặt lên `Columns` tạo bảng ma trận 5×3 giúp so sánh chéo trực quan ngay lập tức giữa các kênh trên cùng một dòng sản phẩm.",
            "Sai. Vì bảng chéo (Cross-tab) dùng đồng thời cả `Rows` và `Columns` chính là sức mạnh cốt lõi của Pivot Table.",
            "Sai. Vì tổng doanh thu toàn hệ thống của hai cách bố trí là hoàn toàn bằng nhau, chỉ khác hình thức hiển thị.",
            "Sai. Vì khi số lượng danh mục nhỏ (2–5 nhóm) như 3 kênh thì đặt lên `Columns` lại càng thuận tiện đọc hơn là kéo dài xuống `Rows`.",
        ],
    ),
    (
        11,
        "Trong bảng Pivot Table doanh thu Vinamilk theo tháng (`Columns`) và vùng (`Rows`), quản lý thấy tổng doanh thu cả năm bằng `84 tỷ` nhưng khi cộng lại bảng nguồn `02_Clean_Data` chỉ thấy `42 tỷ` (đúng bằng một nửa). Lỗi dữ liệu nguồn nào gây ra việc gấp đôi chính xác này?",
        [
            "Bảng dữ liệu nguồn bị chèn sẵn dòng Tổng cộng ở cuối bảng hoặc toàn bộ bản ghi đã bị nhân đôi",
            "Pivot Table tự động nhân đôi kết quả khi bật đồng thời cả hai tùy chọn Show totals ở Rows và Columns",
            "Đơn vị hiển thị của Pivot Table mặc định tính theo nửa năm nên tự nhân hệ số 2 cho báo cáo cả năm",
            "Người dùng đã chọn hàm COUNTA thay vì SUM nên kết quả doanh thu bị phóng đại chính xác gấp đôi",
        ],
        [
            "Đúng. Vì nếu bảng nguồn chứa sẵn dòng Tổng cộng (`Total = 42 tỷ`) nằm trong vùng chọn của Pivot Table (hoặc bị trùng 100% bản ghi), Pivot Table sẽ cộng cả chi tiết lẫn dòng tổng thành 84 tỷ.",
            "Sai. Vì `Show totals` chỉ tính dòng Grand Total ở biên bảng chứ không nhân đôi giá trị các ô dữ liệu nguồn.",
            "Sai. Vì Pivot Table không bao giờ tự nhân thêm hệ số 2 cho dữ liệu gốc.",
            "Sai. Vì COUNTA đếm số dòng chứ không bao giờ biến tổng tiền 42 tỷ thành chính xác 84 tỷ.",
        ],
    ),
    (
        11,
        "So sánh doanh thu Vinamilk qua Pivot Table cho thấy: `Miền Nam` đạt `18 tỷ` (chiếm `45%` tổng doanh thu, biên lợi nhuận `18%`), `Miền Bắc` đạt `12 tỷ` (chiếm `30%`, biên lợi nhuận `30%`). Xét về đóng góp **lợi nhuận gộp tuyệt đối**, nhận định phân tích nào là chính xác?",
        [
            "Miền Bắc tạo ra lợi nhuận gộp 3,60 tỷ cao hơn cả Miền Nam là 3,24 tỷ dù doanh thu thấp hơn",
            "Miền Nam chắc chắn mang lại lợi nhuận gộp cao hơn vì doanh thu 18 tỷ vượt trội so với 12 tỷ",
            "Hai miền mang lại lợi nhuận gộp bằng nhau vì tỷ trọng doanh thu và biên lợi nhuận bù trừ nhau",
            "Không thể so sánh lợi nhuận gộp giữa hai miền vì thiếu số lượng nhân viên bán hàng của từng miền",
        ],
        [
            "Đúng. Vì Lợi nhuận gộp Miền Bắc = 12 × 30% = 3,60 tỷ đồng, cao hơn Miền Nam = 18 × 18% = 3,24 tỷ đồng; đây là ví dụ điển hình của việc cần phân tích đa chỉ số thay vì chỉ nhìn doanh thu.",
            "Sai. Vì biên lợi nhuận của Miền Nam thấp hơn đáng kể (18% so với 30%), kéo lợi nhuận tuyệt đối thấp hơn Miền Bắc.",
            "Sai. Vì 3,60 tỷ và 3,24 tỷ chênh lệch nhau 360 triệu đồng chứ không bằng nhau.",
            "Sai. Vì đã có đầy đủ Doanh thu và Biên lợi nhuận gộp của cả hai miền để tính chính xác lợi nhuận gộp tuyệt đối.",
        ],
    ),
    (
        11,
        "Một chuyên viên đặt trường `Customer_Segment` (3 nhóm) ở `Rows`, trường `Sales_Rep` (85 nhân viên) ở `Columns` trên Pivot Table của Vinamilk. Vì sao thiết kế bố cục này bị đánh giá kém hiệu quả về mặt phân tích?",
        [
            "Chiều có 85 giá trị đặt ở Columns gây cuộn ngang quá dài, nên đảo Sales_Rep xuống Rows và Segment lên Columns",
            "Vì Google Sheets không cho phép đặt trường chứa tên người vào bất kỳ vùng nào của Pivot Table",
            "Vì số lượng nhóm ở Rows luôn bắt buộc phải lớn hơn đúng 10 lần số lượng nhóm ở Columns",
            "Vì đặt Sales_Rep ở Columns sẽ khiến hàm SUM tự động chuyển sang tính giá trị nhỏ nhất MIN",
        ],
        [
            "Đúng. Vì nguyên tắc tổ chức Pivot Table là đặt chiều có ít danh mục (3 nhóm khách) lên `Columns` và chiều có nhiều giá trị (85 nhân viên) xuống `Rows` để đọc tự nhiên theo chiều dọc.",
            "Sai. Vì Google Sheets hoàn toàn cho phép kéo cột tên nhân viên vào Rows hoặc Columns, vấn đề nằm ở trải nghiệm đọc bảng.",
            "Sai. Vì không có quy tắc toán học nào bắt buộc tỷ lệ 10 lần giữa số dòng và số cột.",
            "Sai. Vì vị trí Rows hay Columns không làm thay đổi phép tính SUM trong vùng Values.",
        ],
    ),
    (
        11,
        "Khi sử dụng bảng Pivot Table của Vinamilk để xem xu hướng 12 tháng, cột `Month_Name` (`Tháng 1`, `Tháng 2`, ..., `Tháng 12`) bị sắp xếp theo thứ tự `Tháng 1`, `Tháng 10`, `Tháng 11`, `Tháng 12`, `Tháng 2`... Nguyên nhân gốc rễ của hiện tượng này là gì?",
        [
            "Vì Month_Name là chuỗi văn bản nên hệ thống sắp xếp theo thứ tự từ điển chữ cái chứ không theo số thứ tự",
            "Vì doanh thu của các tháng 10, 11 và 12 cao hơn tháng 2 nên Pivot Table tự đẩy lên nằm ngay sau tháng 1",
            "Vì dữ liệu gốc của Vinamilk bị thiếu toàn bộ giao dịch từ tháng 3 đến tháng 9 trong năm báo cáo",
            "Vì hàm sắp xếp Ascending trên Google Sheets luôn đảo ngược thứ tự các tháng chẵn xuống cuối bảng",
        ],
        [
            "Đúng. Vì sắp xếp theo chuỗi văn bản (Alphabetical sort) so sánh từng ký tự từ trái sang phải nên `" + "\"10\"" + "` đứng trước `" + "\"2\"" + "`; cần dùng cột ngày gốc (pivot date group) hoặc số tháng `1..12` / định dạng `2025-01`..`2025-12`.",
            "Sai. Vì hiện tượng xảy ra khi đang sắp xếp `Ascending` theo tên tháng chứ không phải sắp theo doanh thu.",
            "Sai. Vì các tháng 2–9 vẫn tồn tại đầy đủ ở phía sau `Tháng 12` chứ không bị thiếu dữ liệu.",
            "Sai. Vì hàm sắp xếp không phân biệt tháng chẵn hay tháng lẻ, nó chỉ so sánh chuỗi ký tự.",
        ],
    ),
    (
        11,
        "Trong bảng Pivot Table so sánh hai nhóm sản phẩm của Vinamilk (`Sữa hạt` và `Sữa đặc`) qua 4 quý, chuyên viên thấy `Sữa hạt` tăng trưởng `+45%` từ Q1 đến Q4 còn `Sữa đặc` giữ ổn định `+3%`. Tuy nhiên, bảng Pivot đang để chế độ `Show as → % of column` cho thấy tỷ trọng `Sữa hạt` mới tăng từ `4%` lên `5,5%`. Nhận định sâu sắc nào là đúng?",
        [
            "Sữa hạt là động lực tăng trưởng tiềm năng có tốc độ cao nhưng hiện vẫn chiếm quy mô nhỏ trong cơ cấu tổng",
            "Số liệu tỷ trọng % of column bị sai vì tăng trưởng 45% bắt buộc phải làm tỷ trọng tăng thêm 45 điểm phần trăm",
            "Sữa đặc đang sụt giảm nghiêm trọng về doanh thu tuyệt đối nên cần ngừng sản xuất ngay để chuyển sang Sữa hạt",
            "Không nên tiếp tục đầu tư vào Sữa hạt vì tỷ trọng 5,5% chứng tỏ sản phẩm này hoàn toàn thất bại trên thị trường",
        ],
        [
            "Đúng. Vì kết hợp góc nhìn tốc độ tăng trưởng (+45%) với cơ cấu tỷ trọng (4% → 5,5%) cho thấy Sữa hạt đang tăng nhanh trên nền nhỏ (tiềm năng mở rộng), còn Sữa đặc vẫn là trụ cột ổn định.",
            "Sai. Vì tốc độ tăng trưởng của riêng một sản phẩm (+45% so với chính nó) hoàn toàn khác với sự thay đổi điểm phần trăm trong tổng cơ cấu.",
            "Sai. Vì Sữa đặc vẫn tăng trưởng dương +3% trên quy mô doanh thu nền rất lớn, không hề sụt giảm.",
            "Sai. Vì một danh mục mới đạt tốc độ tăng 45% trong năm là tín hiệu tăng trưởng tích cực chứ không phải thất bại.",
        ],
    ),
    (
        11,
        "Một chuyên viên tạo Pivot Table trên dữ liệu Vinamilk nhưng quên lọc cột `Order_Status` (chứa 85% `Hoàn thành`, 10% `Đã hủy`, 5% `Hoàn trả`). Khi nhìn vào bảng `SUM of Revenue` theo khu vực, sai lệch nghiêm trọng nhất là gì?",
        [
            "Doanh thu thực của mọi khu vực bị thổi phồng do cộng gộp cả giá trị đơn đã hủy và đơn hoàn trả",
            "Bảng Pivot Table tự động trừ đi 15% tổng doanh thu nhưng lại làm sai tên các khu vực kinh doanh",
            "Khu vực có nhiều đơn hoàn thành nhất sẽ bị hiển thị giá trị âm ở cột tổng cộng Grand Total",
            "Pivot Table không chịu hiển thị kết quả vì phát hiện có hơn một trạng thái trong cùng cột dữ liệu",
        ],
        [
            "Đúng. Vì nếu không lọc trạng thái `Order_Status = " + "\"Hoàn thành\"" + "` tại vùng `Filters`, Pivot Table sẽ cộng dồn toàn bộ giá trị đơn hủy/hoàn trả vào doanh thu, gây sai lệch lớn đặc biệt ở các khu vực có tỷ lệ hủy cao.",
            "Sai. Vì Pivot Table không tự biết loại bỏ đơn hủy nếu người phân tích không cấu hình bộ lọc Filters.",
            "Sai. Vì đơn hoàn thành có doanh thu dương nên không bao giờ làm Grand Total thành số âm.",
            "Sai. Vì Pivot Table vẫn chạy và hiển thị bình thường mọi bản ghi trong vùng dữ liệu bất kể có bao nhiêu trạng thái.",
        ],
    ),
    (
        11,
        "Trong cuộc họp Vinamilk, một bảng Pivot Table hiển thị `COUNT of Order_ID` bằng `0` cho toàn bộ 6 khu vực, trong khi `SUM of Revenue` lại lên đến hàng chục tỷ đồng. Tại sao lại xuất hiện nghịch lý kỳ lạ này?",
        [
            "Vì cột Order_ID chứa mã dạng văn bản (có chữ cái) mà hàm COUNT chỉ đếm ô số, cần đổi sang COUNTA",
            "Vì doanh thu hàng chục tỷ đồng được tạo ra từ không đơn hàng nào do lỗi mất dữ liệu kết nối máy chủ",
            "Vì Pivot Table không cho phép hiển thị đồng thời hai cột số lượng đơn và tổng doanh thu cạnh nhau",
            "Vì hàm COUNT trong Pivot Table tự động chia số lượng đơn cho 10.000 rồi làm tròn xuống thành số 0",
        ],
        [
            "Đúng. Vì mã đơn dạng chuỗi (`VNM-001`) không phải số học thuần túy nên `COUNT` trả về 0; đổi phương thức tổng hợp sang `COUNTA` hoặc `COUNTUNIQUE` sẽ trả về ngay số đơn chính xác.",
            "Sai. Vì các dòng giao dịch vẫn tồn tại đầy đủ (bằng chứng là `SUM of Revenue` ra hàng chục tỷ), lỗi chỉ nằm ở việc chọn hàm `COUNT`.",
            "Sai. Vì Pivot Table hỗ trợ đặt rất nhiều chỉ số song song trong vùng `Values`.",
            "Sai. Vì hàm COUNT đếm nguyên số ô định lượng, không bao giờ chia cho 10.000.",
        ],
    ),
    (
        11,
        "Bạn có bảng Pivot Table Vinamilk với `Region` ở `Rows`, `SUM of Revenue` và `COUNTA of Order_ID` ở `Values`. Nếu muốn tìm xem **khu vực nào có hiệu quả khai thác giá trị trên mỗi đơn hàng (AOV) tốt nhất**, bạn nên bổ sung phân tích nào?",
        [
            "Tạo Calculated field =Revenue/Order_ID hoặc dùng AVERAGE of Revenue để so sánh AOV giữa các vùng",
            "Chỉ nhìn vào khu vực có tổng doanh thu cao nhất vì khu vực đó chắc chắn luôn có AOV cao nhất",
            "Cộng cột SUM of Revenue với cột COUNTA of Order_ID lại để tạo thành một chỉ số điểm hiệu suất chung",
            "Sắp xếp cột COUNTA of Order_ID tăng dần vì khu vực ít đơn nhất luôn có chất lượng bán hàng kém nhất",
        ],
        [
            "Đúng. Vì AOV = Tổng doanh thu / Tổng số đơn (tương đương `AVERAGE of Revenue` nếu mỗi dòng là 1 đơn chuẩn, hoặc Calculated Field khi tổng hợp từ nhiều dòng chi tiết) giúp đo trực tiếp giá trị bình quân mỗi đơn.",
            "Sai. Vì một khu vực có thể đạt tổng doanh thu lớn nhờ số lượng đơn rất đông nhưng AOV mỗi đơn lại thấp hơn khu vực khác.",
            "Sai. Vì cộng tiền (đồng) với số lượng đơn hàng (đơn) là sai hoàn toàn về đơn vị đo lường.",
            "Sai. Vì khu vực ít đơn hơn vẫn có thể phục vụ các đơn đại lý quy mô lớn với AOV rất cao.",
        ],
    ),
    (
        11,
        "Khi phân tích báo cáo Pivot Table Vinamilk cho thấy kênh `Online` có doanh thu Q4 tăng `+60%` so với Q3, nhưng tỷ lệ hoàn trả đơn tăng từ `3%` lên `14%`. Nếu chỉ dừng lại ở Pivot Table doanh thu tổng, rủi ro ra quyết định nào sẽ phát sinh?",
        [
            "Đánh giá quá lạc quan hiệu quả kênh Online mà bỏ sót chi phí logistics hoàn đơn và rủi ro chất lượng giao hàng",
            "Đánh giá quá bi quan kênh Online vì doanh thu tăng 60% đã đủ chứng minh vận hành không có bất kỳ lỗi nào",
            "Bỏ sót cơ hội tăng giá bán sản phẩm lên gấp đôi trên kênh Online ngay trong tháng đầu tiên của quý tới",
            "Nhầm lẫn kênh Online với kênh Siêu thị do cả hai kênh đều sử dụng chung đơn vị đo doanh thu bằng tiền Đồng",
        ],
        [
            "Đúng. Vì doanh thu gộp tăng mạnh nhưng tỷ lệ hoàn trả nhảy vọt lên 14% sẽ ăn mòn biên lợi nhuận qua chi phí giao hoàn hai chiều và báo hiệu trục trặc vận hành/đóng gói.",
            "Sai. Vì tăng trưởng nóng đi kèm hoàn đơn 14% là dấu hiệu cảnh báo nghiêm trọng chứ không phải vận hành không lỗi.",
            "Sai. Vì tăng giá gấp đôi khi tỷ lệ hoàn trả đang vọt lên 14% sẽ càng đẩy khách hàng rời bỏ kênh Online.",
            "Sai. Vì sử dụng chung đơn vị tiền Đồng không hề gây nhầm lẫn giữa hai kênh bán hàng độc lập.",
        ],
    ),
    (
        11,
        "Trong bảng Pivot Table so sánh hiệu suất 5 dòng sữa Vinamilk theo 4 quý, cột `Grand Total` ở cuối cho thấy tổng cả năm ổn định, nhưng xem chi tiết theo từng quý thấy `Sữa chua uống` bùng nổ ở Q2–Q3 (`+80%`) rồi giảm mạnh ở Q4 (`-45%`). Nguyên nhân nghiệp vụ và bài học phân tích nào phù hợp nhất?",
        [
            "Sản phẩm chịu tính mùa vụ cao theo thời tiết nóng mùa hè; phân tích theo kỳ giúp tránh lập tồn kho đều cả năm",
            "Bảng Pivot Table đang tính sai quý Q4 vì sản phẩm bán chạy mùa hè không bao giờ được phép giảm vào mùa đông",
            "Nên bỏ hẳn chiều Quý khỏi Pivot Table và chỉ báo cáo tổng cả năm để biểu đồ trông ổn định hơn trước lãnh đạo",
            "Cần cắt giảm toàn bộ ngân sách sản xuất Sữa chua uống từ năm sau vì quý Q4 sụt giảm mạnh tới 45%",
        ],
        [
            "Đúng. Vì đồ uống mát như sữa chua uống có tính mùa vụ rõ rệt theo thời tiết; tách Pivot theo Quý giúp phát hiện chu kỳ mùa vụ để tối ưu kế hoạch tồn kho và khuyến mãi từng mùa.",
            "Sai. Vì biến động giảm vào mùa lạnh Q4 là đặc trưng tự nhiên của ngành đồ uống giải khát, không phải lỗi Pivot Table.",
            "Sai. Vì che giấu biến động mùa vụ bằng con số tổng cả năm sẽ dẫn tới tình trạng thiếu hàng mùa hè và tồn kho ứ đọng mùa đông.",
            "Sai. Vì cắt giảm sản xuất dựa riêng trên quý thấp điểm Q4 sẽ làm mất toàn bộ doanh thu bùng nổ của mùa cao điểm Q2–Q3.",
        ],
    ),

    # ==================== 12 CÂU SÁNG TẠO (difficulty = 6) ====================
    (
        6,
        "Giám đốc Kinh doanh Vinamilk cần một trang `03_Analysis_Pivot` trả lời trọn vẹn 3 câu hỏi: (1) Vùng nào gánh doanh thu chính? (2) Dòng sữa nào tăng trưởng nhanh nhất theo quý? (3) Kênh nào có biên lợi nhuận tốt nhất? Cách tổ chức nào khoa học và dễ bảo trì nhất?",
        [
            "Xây dựng 3 bảng Pivot Table độc lập xếp gọn theo chiều dọc hoặc khu vực rõ ràng, mỗi bảng trả lời 1 câu hỏi và dùng chung Slicer",
            "Nhồi tất cả 6 chiều dữ liệu (Vùng, Tỉnh, Kênh, Quý, Sản phẩm, Trạng thái) vào chung một Pivot Table khổng lồ duy nhất",
            "Tạo 15 bảng Pivot Table nhỏ lặp đi lặp lại cùng một cặp chiều dữ liệu nhưng thay đổi màu sắc tiêu đề khác nhau",
            "Không dùng Pivot Table mà gõ tay toàn bộ 200 công thức SUMIFS lồng nhau trên cùng một trang tính dài",
        ],
        [
            "Đúng. Vì mỗi bảng Pivot Table tập trung trả lời sắc nét 1 câu hỏi kinh doanh, bố trí gọn (tránh xếp chồng dọc đè lên nhau khi giãn dòng hoặc bố trí khoảng cách an toàn) và liên kết chung Slicer là chuẩn thiết kế báo cáo chuyên nghiệp.",
            "Sai. Vì nhồi 6 chiều vào cùng 1 Pivot Table tạo ra ma trận rối mù hàng nghìn ô, không ai đọc nổi thông điệp chính.",
            "Sai. Vì lặp lại 15 bảng dư thừa chỉ làm nặng trang tính và gây phân tán sự chú ý của lãnh đạo.",
            "Sai. Vì viết tay 200 hàm SUMIFS vừa tốn công, dễ lệch vùng vừa mất tính linh hoạt kéo thả đa chiều của Pivot Table.",
        ],
    ),
    (
        6,
        "Khi bố trí hai bảng Pivot Table trên cùng một tab `03_Analysis_Pivot` của Vinamilk, vì sao việc đặt Bảng 2 ngay bên dưới Bảng 1 (cách 2 dòng) tiềm ẩn rủi ro lỗi `#REF!`, và cách sắp xếp tối ưu hơn là gì?",
        [
            "Khi Bảng 1 thêm danh mục mới sẽ giãn dòng đè vào Bảng 2 gây lỗi #REF!; nên đặt hai bảng cạnh nhau theo chiều ngang hoặc tách tab",
            "Google Sheets cấm hoàn toàn tạo hai bảng Pivot Table trong cùng một tệp trang tính nên bắt buộc phải tách ra hai tệp độc lập",
            "Đặt Bảng 2 bên dưới Bảng 1 sẽ làm hàm SUM của Bảng 2 tự động cộng gộp cả số liệu tổng của Bảng 1 vào kết quả tính toán chung",
            "Đặt hai bảng gần nhau làm định dạng màu nền của Bảng 1 tự động xóa mất toàn bộ dòng tiêu đề cột của Bảng 2 ở phía bên dưới",
        ],
        [
            "Đúng. Vì bảng Pivot có số dòng giãn nở động theo dữ liệu nguồn (ví dụ thêm tỉnh/sản phẩm mới); nếu Bảng 1 mở rộng chạm vào Bảng 2 phía dưới sẽ lập tức báo lỗi `#REF!` (overwrite), nên đặt cạnh nhau có cột đệm hoặc tách rõ khoảng trống lớn/tab riêng.",
            "Sai. Vì Google Sheets hoàn toàn cho phép tạo nhiều Pivot Table trong cùng một tệp và thậm chí cùng một trang tính.",
            "Sai. Vì hai bảng Pivot đọc từ vùng nguồn `02_Clean_Data` độc lập, không tự cộng gộp kết quả của nhau.",
            "Sai. Vì màu nền định dạng không bao giờ tự xóa tiêu đề cột của bảng khác.",
        ],
    ),
    (
        6,
        "Từ Pivot Table đa chiều Vinamilk, bạn phát hiện: Kênh `Tạp hóa truyền thống` chiếm `55%` doanh thu toàn hệ thống nhưng tốc độ tăng trưởng gần như đi ngang (`+1%`), trong khi kênh `Chuỗi siêu thị & Minimart` chiếm `28%` và tăng trưởng mạnh `+26%` kèm biên lợi nhuận cao hơn `4` điểm phần trăm. Đề xuất chiến lược nào cân bằng tốt nhất?",
        [
            "Duy trì ổn định mạng lưới Tạp hóa để giữ dòng tiền trụ cột, đồng thời dồn nguồn lực mở rộng danh mục biên cao tại Chuỗi siêu thị & Minimart",
            "Cắt bỏ hoàn toàn kênh Tạp hóa truyền thống ngay trong quý tới để chuyển 100% nhân sự sang phục vụ kênh Siêu thị",
            "Giảm nguồn hàng giao cho kênh Siêu thị để ép người tiêu dùng quay lại mua sữa ở các cửa hàng Tạp hóa truyền thống",
            "Giữ nguyên tỷ lệ đầu tư như cũ suốt 5 năm tới mà không điều chỉnh vì tổng doanh thu toàn hệ thống vẫn dương",
        ],
        [
            "Đúng. Vì Tạp hóa (55% quy mô) là nguồn doanh thu nền tảng cần bảo vệ (Cash Cow), còn Chuỗi siêu thị & Minimart (+26%, biên cao hơn) là động lực tăng trưởng cần ưu tiên đầu tư mở rộng.",
            "Sai. Vì từ bỏ kênh chiếm 55% doanh thu sẽ gây sụt giảm dòng tiền nghiêm trọng trước khi kênh mới đủ sức thay thế.",
            "Sai. Vì hạn chế kênh đang tăng trưởng nhanh và có biên lợi nhuận cao sẽ đẩy khách hàng sang tay đối thủ cạnh tranh.",
            "Sai. Vì không tái phân bổ nguồn lực theo xu hướng dịch chuyển kênh sẽ khiến doanh nghiệp bỏ lỡ làn sóng tăng trưởng bán lẻ hiện đại.",
        ],
    ),
    (
        6,
        "Phòng Supply Chain Vinamilk yêu cầu một bảng Pivot Table dùng làm đầu vào tự động cho biểu đồ xu hướng 12 tháng của Top 3 dòng sản phẩm. Để biểu đồ vẽ từ Pivot Table không bị hỏng bố cục do dòng `Grand Total` làm chênh lệch trục tung, bạn nên cấu hình bảng Pivot như thế nào?",
        [
            "Đặt Month ở Rows, Product_Line (lọc Top 3) ở Columns, tắt Show totals ở cả Rows và Columns rồi nối biểu đồ",
            "Bật tối đa mọi dòng Show totals ở cả Rows và Columns rồi dùng tẩy xóa thủ công cột Grand Total trên biểu đồ",
            "Đặt 12 tháng thành 12 bảng Pivot Table riêng lẻ rồi chụp ảnh ghép lại thành một biểu đồ đường duy nhất",
            "Giữ nguyên cả 15 dòng sản phẩm và dòng Grand Total trên cùng biểu đồ đường để lãnh đạo tự nhìn và bỏ qua đường tổng",
        ],
        [
            "Đúng. Vì tắt `Show totals` ngay trong cấu hình Pivot Table (hoặc loại trừ vùng Grand Total) đảm bảo dữ liệu nuôi biểu đồ sạch tuyệt đối, giữ tỷ lệ trục tung chuẩn xác cho 3 dòng sản phẩm.",
            "Sai. Vì không có công cụ tẩy xóa thủ công cột Grand Total trên biểu đồ khi vùng nguồn vẫn bao gồm dòng tổng.",
            "Sai. Vì tách thành 12 bảng rời và chụp ảnh làm mất tính tự động cập nhật và không thể hiện đường xu hướng liền mạch.",
            "Sai. Vì đường Grand Total có giá trị lớn hơn hẳn sẽ nén bẹp toàn bộ 15 đường sản phẩm xuống sát đáy biểu đồ, không đọc nổi xu hướng.",
        ],
    ),
    (
        6,
        "Bạn muốn thiết kế một bảng Pivot Table kiểm tra chất lượng dữ liệu nhanh (Data Quality Audit Pivot) cho tệp `vinamilk_regional_sales_2025.csv` ngay sau khi làm sạch để chắc chắn không còn sót lỗi chính tả tên khu vực, ngày sai năm hay số âm. Cấu hình nhanh nào kiểm chứng hiệu quả nhất?",
        [
            "Tạo bảng rà soát danh sách giá trị duy nhất của Region/Channel ở Rows kết hợp MIN, MAX của Revenue và Order_Date ở Values",
            "Chỉ kiểm tra duy nhất một con số tổng doanh thu toàn bảng rồi kết luận 100% bảng dữ liệu đã sạch không còn lỗi",
            "Đọc lướt bằng mắt thường từng dòng từ dòng 1 đến dòng 15.000 rồi ghi chú những ô cảm thấy khác thường ra giấy",
            "Bật bộ lọc ẩn toàn bộ các dòng có doanh thu dưới 1 triệu để bảng dữ liệu trông gọn gàng hơn trước khi báo cáo",
        ],
        [
            "Đúng. Vì kéo các trường phân loại vào `Rows` lộ diện ngay mọi nhãn sai chính tả/dư khoảng trắng, còn xem `MIN`/`MAX` của ngày và tiền ở `Values` phát hiện tức thì giá trị âm hoặc năm sai lệch.",
            "Sai. Vì tổng doanh thu vẫn có thể trông hợp lý ngay cả khi tên khu vực bị tách thành 3 biến thể lỗi chính tả hoặc có đơn bị ghi sai năm.",
            "Sai. Vì rà bằng mắt thường trên 15.000 dòng cực kỳ chậm và gần như chắc chắn sẽ bỏ sót lỗi ẩn.",
            "Sai. Vì ẩn các dòng nhỏ không phải làm sạch dữ liệu mà còn gây sai lệch báo cáo.",
        ],
    ),
    (
        6,
        "Dữ liệu bán hàng Vinamilk có 250 mã SKU chi tiết, nhưng Giám đốc điều hành chỉ muốn xem báo cáo Pivot Table tổng hợp ở cấp 5 **Nhóm ngành hàng** (`Sữa nước`, `Sữa bột`, `Sữa chua`, `Sữa đặc`, `Đồ uống thực vật`). Giải pháp thiết kế dữ liệu nào bền vững nhất trước khi dựng Pivot?",
        [
            "Bổ sung cột chuẩn hóa Product_Category ánh xạ 250 mã SKU vào 5 nhóm ngành trên bảng sạch rồi kéo cột này vào Rows",
            "Gom nhóm thủ công bằng chuột 250 mã SKU trực tiếp trên bảng Pivot mỗi khi có đợt báo cáo tháng mới",
            "Xóa cột mã SKU gốc khỏi dữ liệu rồi gõ đè tên 5 nhóm ngành lên để không phải quản lý chi tiết từng mã",
            "Để nguyên 250 dòng SKU trên báo cáo gửi Giám đốc và đề nghị Giám đốc tự cộng nhẩm theo từng nhóm ngành",
        ],
        [
            "Đúng. Vì bổ sung cột `Product_Category` (qua bảng tra cứu chuẩn) ngay tại `02_Clean_Data` giúp vừa giữ nguyên độ chi tiết 250 SKU cho cấp vận hành, vừa tạo Pivot 5 nhóm gọn gàng, tự động cho ban giám đốc.",
            "Sai. Vì gom nhóm thủ công lặp lại hàng tháng rất tốn thời gian và dễ bỏ sót mỗi khi doanh nghiệp ra mắt SKU mới.",
            "Sai. Vì xóa mã SKU gốc làm mất hoàn toàn khả năng phân tích sâu chi tiết từng sản phẩm khi cần truy vết.",
            "Sai. Vì buộc Giám đốc điều hành tự cộng nhẩm từ bảng 250 dòng đi ngược hoàn toàn vai trò tổng hợp của người phân tích dữ liệu.",
        ],
    ),
    (
        6,
        "Khi xây dựng bộ báo cáo tổng hợp đa chiều cho Vinamilk, bạn cần so sánh doanh thu giữa **Quý 4/2025** và **Quý 3/2025** kèm cột **% tăng trưởng QoQ** cho từng khu vực. Vì Pivot Table mặc định chưa hiện sẵn cột tỷ lệ tăng trưởng tùy biến theo đúng định dạng bạn muốn, cách kết hợp kỹ thuật nào thông minh và tự động nhất?",
        [
            "Dùng Pivot Table tổng hợp doanh thu Q3 và Q4 theo khu vực, rồi đặt cột công thức IFERROR((Q4-Q3)/Q3,0) kế bên để tính tỷ lệ",
            "Tính nhẩm bằng máy tính cầm tay mức chênh lệch của từng khu vực rồi gõ cứng con số phần trăm trực tiếp vào slide thuyết trình",
            "Sửa trực tiếp số doanh thu Quý 4 trên bảng dữ liệu gốc thành phần trăm tăng trưởng để Pivot Table tự động hiển thị tỷ lệ",
            "Bỏ qua việc tính tốc độ tăng trưởng QoQ vì cho rằng bảng Pivot Table đã có sẵn hai cột doanh thu Q3 và Q4 là hoàn toàn đầy đủ",
        ],
        [
            "Đúng. Vì kết hợp sức mạnh tổng hợp tự động của Pivot Table với cột công thức tính QoQ bọc `IFERROR` ở lớp trình bày/tính toán kế bên mang lại độ chính xác cao, dễ định dạng mũi tên tăng/giảm và tự động cập nhật.",
            "Sai. Vì tính nhẩm và gõ cứng rất dễ sai sót và không tự cập nhật khi dữ liệu nguồn thay đổi.",
            "Sai. Vì ghi đè số doanh thu gốc bằng phần trăm phá hủy hoàn toàn dữ liệu chuẩn ban đầu.",
            "Sai. Vì không tính sẵn % tăng trưởng buộc người đọc phải tự chia nhẩm từng dòng, giảm mạnh tốc độ ra quyết định.",
        ],
    ),
    (
        6,
        "Ban quản trị vùng của Vinamilk phản ánh rằng bảng Pivot Table 63 tỉnh × 12 tháng quá dày đặc con số, rất khó nhận ra ngay những tỉnh nào đang sụt giảm bất thường. Cải tiến trực quan nào ngay trên bảng Pivot Table giúp nổi bật tức thì các điểm nóng?",
        [
            "Áp dụng Conditional Formatting dạng Color scale hoặc quy tắc tô màu cảnh báo kết hợp sắp xếp giảm dần theo doanh thu",
            "Phóng to cỡ chữ lên 24pt cho toàn bộ 756 ô số liệu và in đậm nghiêng gạch chân tất cả các dòng",
            "Xóa bớt các cột tháng lẻ (1, 3, 5, 7, 9, 11) để giảm một nửa số lượng con số trên màn hình",
            "Đổi toàn bộ đơn vị tiền tệ sang chữ viết tắt bằng lời thay vì chữ số để bảng trông mềm mại hơn",
        ],
        [
            "Đúng. Vì Conditional Formatting (bảng màu heatmap/ngưỡng cảnh báo) kết hợp sắp xếp thứ hạng biến ma trận số khô khan thành bản đồ nhiệt giúp mắt người quét ra ngay tỉnh tăng mạnh hoặc sụt giảm sâu.",
            "Sai. Vì phóng to và in đậm tất cả mọi ô làm mất hoàn toàn điểm nhấn thị giác và bảng bị tràn màn hình nghiêm trọng.",
            "Sai. Vì xóa các tháng lẻ làm đứt gãy chuỗi thời gian và che khuất các biến động diễn ra trong tháng bị xóa.",
            "Sai. Vì chuyển số sang chữ viết bằng lời làm mất hoàn toàn khả năng so sánh định lượng nhanh.",
        ],
    ),
    (
        6,
        "Trong phân tích giỏ hàng đại lý Vinamilk bằng Pivot Table, bạn cần phân loại 500 đại lý thành 3 hạng (`Kim cương >= 2 tỷ`, `Vàng 500 triệu – <2 tỷ`, `Bạc < 500 triệu`) để báo cáo cơ cấu doanh thu theo hạng đại lý. Quy trình nào xây dựng chuẩn xác nhất?",
        [
            "Tổng hợp tổng doanh thu cả năm của từng đại lý qua Pivot, gắn hạng bằng công thức IF lồng nhau rồi lập bảng tổng hợp theo 3 hạng",
            "Gắn hạng trực tiếp theo giá trị của từng đơn hàng lẻ trên bảng giao dịch chi tiết rồi dùng Pivot đếm số dòng theo hạng đại lý",
            "Chia đều danh sách 500 đại lý thành 3 phần bằng nhau theo thứ tự bảng chữ cái rồi lần lượt gán nhãn Kim cương, Vàng, Bạc",
            "Chọn ngẫu nhiên 50 đại lý quen tên để gắn hạng Kim cương rồi tự động gộp toàn bộ 450 đại lý còn lại vào nhóm đại lý hạng Bạc",
        ],
        [
            "Đúng. Vì hạng đại lý được xác định dựa trên **tổng doanh thu tích lũy cả năm của mỗi đại lý** (không phải từng đơn lẻ); tổng hợp theo đại lý trước, phân hạng bằng `IF` rồi tổng hợp lại theo 3 hạng mới chính xác.",
            "Sai. Vì một đại lý Kim cương mua 100 đơn nhỏ 30 triệu sẽ bị phân nhầm 100% vào hạng Bạc nếu xét theo từng đơn lẻ.",
            "Sai. Vì chia theo bảng chữ cái không phản ánh doanh số thực tế của đại lý.",
            "Sai. Vì gắn hạng theo cảm tính chủ quan vi phạm nguyên tắc phân tích dựa trên dữ liệu.",
        ],
    ),
    (
        6,
        "Tại Vinamilk, dữ liệu doanh thu và chi phí khuyến mãi nằm ở hai cột khác nhau trên bảng `02_Clean_Data`. Giám đốc yêu cầu báo cáo Pivot Table tìm ra **những khu vực đang chi khuyến mãi quá mức** (tỷ lệ `Promo_Cost / Revenue > 12%`). Thiết kế nào trả lời trực diện nhất?",
        [
            "Dựng Pivot Table theo Region gồm SUM(Revenue), SUM(Promo_Cost) và Calculated field =Promo_Cost/Revenue, sắp xếp giảm dần theo tỷ lệ khuyến mãi",
            "Dựng Pivot Table chỉ chứa cột SUM(Promo_Cost) sắp xếp giảm dần rồi kết luận khu vực chi nhiều tiền nhất là lãng phí nhất",
            "Dựng Pivot Table chỉ chứa cột SUM(Revenue) sắp xếp tăng dần rồi cắt toàn bộ ngân sách khuyến mãi ở khu vực nhỏ nhất",
            "Tạo biểu đồ tròn chỉ hiển thị số lượng nhân sự marketing của từng khu vực để ước lượng mức độ lãng phí khuyến mãi",
        ],
        [
            "Đúng. Vì tỷ lệ khuyến mãi trên doanh thu (`Calculated field = Promo_Cost/Revenue`) chuẩn hóa theo quy mô từng vùng, giúp chỉ đích danh khu vực vượt ngưỡng 12% một cách công bằng.",
            "Sai. Vì khu vực doanh thu 50 tỷ chi 4 tỷ khuyến mãi (8%) vẫn hiệu quả hơn nhiều khu vực doanh thu 10 tỷ chi 2 tỷ (20%).",
            "Sai. Vì khu vực doanh thu nhỏ có thể đang chi tỷ lệ khuyến mãi rất thấp hoặc mới mở thị trường, không thể kết luận lãng phí.",
            "Sai. Vì số lượng nhân sự không đo lường được tỷ lệ chi phí khuyến mãi trên doanh thu.",
        ],
    ),
    (
        6,
        "Để đảm bảo người kế nhiệm tại Vinamilk hiểu ngay logic của tab `03_Analysis_Pivot` chỉ trong 60 giây mà không cần gọi điện hỏi lại, bạn nên hoàn thiện các yếu tố trình bày nào quanh bảng Pivot Table?",
        [
            "Đặt tiêu đề rõ phạm vi dữ liệu & bộ lọc đang áp dụng, định dạng tiền tệ/phần trăm nhất quán và kèm khung ghi chú 3 phát hiện chính",
            "Ẩn toàn bộ lưới bảng tính, đổi tên mọi cột thành mã ký hiệu viết tắt nội bộ và khóa khung ghi chú lại",
            "Để nguyên tiêu đề mặc định của Google Sheets (như SUM of Revenue), giữ 6 chữ số thập phân và không viết chú thích nào",
            "Chèn thêm 10 trang văn bản lý thuyết về lịch sử hình thành bảng tính vào ngay phía trên bảng Pivot Table",
        ],
        [
            "Đúng. Vì tiêu đề rõ ngữ cảnh/bộ lọc (ví dụ: *Đơn hoàn thành năm 2025*), định dạng số chuẩn gọn (không thừa thập phân) và tóm tắt phát hiện chính giúp báo cáo tự giải thích và chuyên nghiệp.",
            "Sai. Vì dùng mã viết tắt khó hiểu và giấu chú thích làm tăng rào cản giao tiếp, dễ gây hiểu nhầm số liệu.",
            "Sai. Vì để nhãn kỹ thuật thô và 6 số thập phân gây rối mắt, thiếu chuyên nghiệp khi gửi báo cáo quản trị.",
            "Sai. Vì nhồi văn bản lý thuyết không liên quan làm loãng báo cáo và mất thời gian của người đọc.",
        ],
    ),
    (
        6,
        "Phòng Kinh doanh Vinamilk cần tự động cập nhật bảng Pivot Table hàng tuần mỗi khi dán thêm dữ liệu mới vào `02_Clean_Data` mà không phải mở Pivot table editor sửa lại `Data range` thủ công. Cách thiết lập vùng nguồn nào giải quyết trọn vẹn bài toán này?",
        [
            "Thiết lập Data range bằng tham chiếu nguyên cột (02_Clean_Data!A:L) kết hợp thêm Filter loại bỏ dòng trống (Is not empty)",
            "Cố định Data range đúng bằng số dòng tuần đầu tiên (A1:L500) rồi mỗi tuần xóa bớt dữ liệu cũ để nhường chỗ cho dữ liệu mới",
            "Tạo trước 52 bảng Pivot Table riêng cho 52 tuần trong năm rồi cuối năm cộng thủ công toàn bộ 52 bảng lại",
            "Chuyển toàn bộ dữ liệu sang định dạng PDF mỗi tuần rồi nhập lại vào Google Sheets để tạo bảng tổng hợp mới",
        ],
        [
            "Đúng. Vì tham chiếu nguyên cột (`02_Clean_Data!A:L`) tự động bao phủ mọi bản ghi mới bổ sung hàng tuần, còn bộ lọc `Is not empty` ở `Filters` giữ bảng sạch không bị hiện dòng `(blank)` thừa.",
            "Sai. Vì xóa dữ liệu cũ để giữ giới hạn 500 dòng sẽ làm mất toàn bộ lịch sử so sánh lũy kế theo tháng và quý.",
            "Sai. Vì quản lý 52 bảng rời rạc cực kỳ phức tạp và không tạo được cái nhìn xu hướng liên tục.",
            "Sai. Vì xuất PDF rồi chuyển ngược lại bảng tính làm mất cấu trúc dữ liệu và dễ phát sinh lỗi định dạng nghiêm trọng.",
        ],
    ),
]

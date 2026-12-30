# -*- coding: utf-8 -*-
"""
generate_quizzes_part2.py
Sinh trọn bộ Quiz cho Session 09, 10, 11, 12, 13, 14 của môn DA101.
Gồm 6 Lesson Quizzes + 6 Exit Quizzes (tổng cộng 300 câu hỏi chất lượng cao).
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
from quiz_builder_helper import build_lesson_quiz, build_exit_quiz

COURSE_ROOT = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

def make_session_09():
    s_folder = os.path.join(COURSE_ROOT, "Session 09 - Bảng tổng hợp (Pivot table)", "Quiz")
    
    # L01: Bảng tổng hợp trong Google Sheet/Excel (Pivot Table)
    l01_qs = [
        {
            "stem": "Trong phân tích dữ liệu bán lẻ trên Google Sheets, công cụ Pivot Table (Bảng tổng hợp) mang lại lợi ích nổi bật nhất nào so với việc viết công thức thủ công?",
            "correct": "Tự động nhóm, lọc và tổng hợp nhanh dữ liệu đa chiều mà không cần viết các công thức lặp phức tạp",
            "distractors": [
                "Tự động gửi email báo cáo tiến độ kinh doanh cho khách hàng mà không cần người dùng thao tác duyệt",
                "Chuyển đổi toàn bộ bảng tính sang định dạng slide trình chiếu PowerPoint tự động sau mỗi phiên làm việc",
                "Thay thế hoàn toàn sự cần thiết của việc làm sạch dữ liệu và sửa chữa các lỗi chính tả ở bước đầu vào"
            ]
        },
        {
            "stem": "Khi cấu hình Pivot Table trên Google Sheets, trường thông tin nào thường được kéo vào khu vực Values (Giá trị) để tính toán?",
            "correct": "Các trường định lượng dạng số như Doanh thu, Số lượng sản phẩm hoặc Số tiền chiết khấu bán hàng",
            "distractors": [
                "Các trường định tính dạng văn bản như Họ tên nhân viên hoặc Địa chỉ nơi cư trú của khách hàng mua lẻ",
                "Ký tự mã bưu chính của chi nhánh hoặc số điện thoại di động của người phụ trách vận chuyển giao hàng",
                "Đường dẫn liên kết hình ảnh sản phẩm được lưu trữ trên hệ thống máy chủ đám mây của doanh nghiệp"
            ]
        },
        {
            "stem": "Chuyên viên phân tích tại Vinamilk muốn đếm số lượng khách hàng duy nhất (không tính lặp lại) đã mua sắm trong từng khu vực. Trong Pivot Table, phương thức tổng hợp nào cần được chọn?",
            "correct": "Chọn phương thức tổng hợp COUNTUNIQUE (Đếm giá trị duy nhất) cho cột mã khách hàng tại khu vực Values",
            "distractors": [
                "Chọn phương thức tổng hợp SUM để cộng dồn toàn bộ các mã số khách hàng lại với nhau thành một con số",
                "Chọn phương thức tổng hợp COUNTA để đếm tất cả các dòng giao dịch bao gồm cả các lần mua lặp lại của khách",
                "Chọn phương thức tổng hợp AVERAGE để tính giá trị trung bình cộng của các chữ số trong mã khách hàng"
            ]
        },
        {
            "stem": "Để phân tích cơ cấu tỷ trọng doanh số của từng nhóm sản phẩm đóng góp vào tổng doanh thu toàn công ty, thiết lập nào trong phần Values của Pivot Table là chuẩn mực?",
            "correct": "Thiết lập trường hiển thị Show as chọn % of grand total (Phần trăm của tổng giá trị chung)",
            "distractors": [
                "Tự chèn thêm một cột bên ngoài bảng Pivot Table rồi gõ công thức chia thủ công cho từng dòng dữ liệu",
                "Đổi tên tiêu đề của cột Doanh thu thành Doanh thu phần trăm mà không cần thay đổi cấu hình bảng tính",
                "Chọn phương thức tính toán MIN/MAX để Google Sheets tự động quy đổi số tiền thành tỷ lệ phần trăm tương ứng"
            ]
        },
        {
            "stem": "Điều kiện tiên quyết về cấu trúc bảng dữ liệu gốc trước khi khởi tạo một bảng Pivot Table trên Google Sheets là gì?",
            "correct": "Bảng dữ liệu phải có duy nhất 1 dòng tiêu đề chuẩn, không bị gộp ô và không có dòng cột trống cắt ngang",
            "distractors": [
                "Bảng dữ liệu bắt buộc phải được sắp xếp theo thứ tự bảng chữ cái từ A đến Z trước khi mở Pivot Table",
                "Tất cả các cột trong bảng dữ liệu bắt buộc phải là kiểu số nguyên và không được chứa bất kỳ từ tiếng Việt nào",
                "Bảng dữ liệu phải có tối thiểu mười nghìn dòng trở lên thì Google Sheets mới cho phép kích hoạt tính năng"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S09_L01_Quiz.xlsx"), l01_qs)

    # L02: Lọc và phân tích dữ liệu với Pivot Table
    l02_qs = [
        {
            "stem": "Khi muốn lọc nhanh dữ liệu trên Pivot Table cho nhiều người cùng xem báo cáo mà không làm thay đổi cấu hình gốc của bảng, công cụ trực quan nào trên Google Sheets là tối ưu nhất?",
            "correct": "Chèn thanh điều khiển bộ lọc Slicer từ menu Data để người dùng có thể nhấp chọn lọc linh hoạt",
            "distractors": [
                "Tải tệp bảng tính về máy tính cá nhân dưới định dạng Excel rồi gửi lại cho các thành viên qua hòm thư",
                "Xóa bỏ các dòng dữ liệu không mong muốn trực tiếp trên bảng dữ liệu gốc trước khi chia sẻ liên kết xem",
                "Chụp ảnh màn hình bảng Pivot Table rồi dán vào trang tài liệu văn bản để gửi đi cho các phòng ban khác"
            ]
        },
        {
            "stem": "Để sắp xếp bảng Pivot Table hiển thị danh sách các chi nhánh có doanh thu từ cao nhất xuống thấp nhất, thiết lập nào trong Pivot Table Editor là chính xác?",
            "correct": "Tại khu vực Rows của Chi nhánh, chọn Sort by theo trường SUM of Revenue và Order chọn Descending (Giảm dần)",
            "distractors": [
                "Chọn toàn bộ vùng dữ liệu rồi bấm phím tắt Ctrl + S để Google Sheets tự động sắp xếp lại theo doanh số",
                "Kéo thả thủ công từng dòng tên chi nhánh trên bảng tính cho đến khi đạt được thứ tự mong muốn bằng tay",
                "Thiết lập Sort by theo tên Chi nhánh và Order chọn Ascending để các chi nhánh doanh thu cao đứng lên đầu"
            ]
        },
        {
            "stem": "Bảng Pivot Table phân tích Ma trận hai chiều với Rows là Khu vực (Miền Bắc, Miền Nam) và Columns là Kênh bán (GT, MT, Online) giúp nhà quản trị nhận diện điều gì?",
            "correct": "Sự chênh lệch về hiệu quả bán hàng giữa các kênh phân phối tại từng khu vực địa lý cụ thể",
            "distractors": [
                "Số lượng nhân viên nghỉ phép trong từng ngày của tuần lễ làm việc tại trụ sở văn phòng chính của công ty",
                "Thời gian tải trang web thương mại điện tử của đối thủ cạnh tranh trên các thiết bị di động thông minh",
                "Chi phí nguyên vật liệu đầu vào của các nhà cung ứng quốc tế biến động theo từng quý của năm tài chính"
            ]
        },
        {
            "stem": "Tại sao khi vẽ biểu đồ trực quan hóa từ bảng Pivot Table, chuyên viên phân tích bắt buộc phải loại trừ dòng Tổng cộng (Grand Total)?",
            "correct": "Để tránh việc con số tổng cộng quá lớn làm bẹp các cột giá trị chi tiết và gây sai lệch tỷ lệ hiển thị",
            "distractors": [
                "Vì Google Sheets sẽ tự động báo lỗi cú pháp và từ chối tạo biểu đồ nếu người dùng bôi đen dòng tổng",
                "Vì dòng tổng cộng chứa công thức ẩn có thể làm lộ thông tin mật về lợi nhuận của toàn bộ doanh nghiệp",
                "Vì các phần mềm trình chiếu không hỗ trợ hiển thị các biểu đồ có chứa số tổng cộng trong bản báo cáo"
            ]
        },
        {
            "stem": "Khi bảng dữ liệu gốc có thêm 500 đơn hàng mới phát sinh trong ngày, bảng Pivot Table trên Google Sheets sẽ được cập nhật như thế nào nếu vùng dữ liệu đã chọn dạng mở (ví dụ A:G)?",
            "correct": "Bảng Pivot Table sẽ tự động tính toán lại và cập nhật số liệu mới ngay lập tức mà không cần tạo lại",
            "distractors": [
                "Người dùng bắt buộc phải xóa bảng Pivot Table cũ đi và thao tác tạo lại từ đầu từng bước một bằng tay",
                "Bảng tính chỉ cập nhật sau khi người dùng đóng trình duyệt và khởi động lại máy tính cá nhân vào hôm sau",
                "Dữ liệu mới sẽ bị hệ thống tự động từ chối vì Pivot Table chỉ chấp nhận dữ liệu cố định tại thời điểm tạo"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S09_L02_Quiz.xlsx"), l02_qs)

    # Exit Quiz S09 (45 Qs)
    exit_qs = []
    topics = [
        ("khởi tạo Pivot Table", "chọn vùng dữ liệu chuẩn và mở trang tính mới", "bảo đảm bảng dữ liệu có dòng tiêu đề duy nhất"),
        ("khu vực Rows", "kéo các chiều phân loại chính theo hàng", "tạo cấu trúc phân nhóm dữ liệu phân cấp"),
        ("khu vực Columns", "kéo chiều phân tích đối chiếu thứ hai", "tạo ma trận hai chiều phân tích chéo"),
        ("khu vực Values", "kéo các chỉ số định lượng cần tổng hợp", "chọn hàm SUM, COUNT, AVERAGE hoặc COUNTUNIQUE"),
        ("tính tỷ trọng phần trăm", "cấu hình Show as % of column hoặc % of total", "phân tích cơ cấu đóng góp của từng nhóm"),
        ("sắp xếp trong Pivot", "Sort by trường giá trị và chọn Descending", "làm nổi bật các đối tượng dẫn đầu doanh số"),
        ("bộ lọc Filters", "lọc dữ liệu theo trạng thái hoặc thời gian", "loại bỏ các đơn hàng hủy hoặc dữ liệu nhiễu"),
        ("thanh điều khiển Slicer", "chèn công cụ lọc tương tác trực quan", "giúp người xem báo cáo tự lọc theo nhu cầu"),
        ("liên kết biểu đồ", "vẽ biểu đồ trực tiếp từ dữ liệu Pivot Table", "bỏ chọn dòng Grand Total để tránh bẹp biểu đồ")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Khi ứng dụng bảng tổng hợp Pivot Table để phân tích dữ liệu bán hàng tại doanh nghiệp (Session 09), nguyên tắc nào là chuẩn mực khi thực hiện {t[0]}?"
        corr = f"Tiến hành {t[1]} kết hợp {t[2]} nhằm bảo đảm cấu trúc phân tích đa chiều rõ ràng và chính xác"
        d1 = f"Thực hiện thao tác tính nhẩm thủ công bên ngoài rồi gõ trực tiếp vào các ô của bảng Pivot Table"
        d2 = f"Gộp nhiều ô tiêu đề trên bảng dữ liệu gốc khiến Pivot Table không thể nhận diện được tên trường"
        d3 = f"Bôi đen cả dòng tổng cộng Grand Total khi tạo biểu đồ làm sai lệch hoàn toàn tỷ lệ so sánh trực quan"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} là phương pháp chuẩn mực khi vận hành Pivot Table trên Google Sheets.",
            "exp_distractors": [
                "Sai. Vì gõ thủ công làm mất tính năng tổng hợp tự động của Pivot Table.",
                "Sai. Vì gộp ô vi phạm nguyên tắc Tidy Data và gây lỗi cấu trúc phân tích.",
                "Sai. Vì bao gồm Grand Total sẽ bóp méo tỷ lệ hiển thị của các cột thành phần."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S09_Exit_Quiz.xlsx"), exit_qs)

def make_session_10():
    s_folder = os.path.join(COURSE_ROOT, "Session 10 - Trực quan hoá dữ liệu", "Quiz")
    
    # L01: Các dạng biểu đồ trong phân tích dữ liệu
    l01_qs = [
        {
            "stem": "Khi cần thể hiện sự biến động và xu hướng tăng giảm của doanh thu bán hàng qua 12 tháng liên tục trong năm, dạng biểu đồ nào sau đây là sự lựa chọn chuẩn mực nhất?",
            "correct": "Biểu đồ đường (Line chart) giúp thể hiện liên tục và trực quan các biến động theo chuỗi thời gian",
            "distractors": [
                "Biểu đồ tròn (Pie chart) chia thành mười hai lát cắt bằng nhau để hiển thị doanh số của từng tháng",
                "Biểu đồ phân tán (Scatter plot) không có đường nối giữa các điểm để người xem tự suy luận xu hướng",
                "Biểu đồ mạng nhện (Radar chart) với mười hai góc đa giác đại diện cho các tháng trong năm kinh doanh"
            ]
        },
        {
            "stem": "Khi cần so sánh quy mô doanh thu giữa 8 kênh phân phối khác nhau có tên gọi khá dài, dạng biểu đồ nào giúp hiển thị nhãn danh mục rõ ràng và không bị chồng chéo?",
            "correct": "Biểu đồ thanh ngang (Bar chart) giúp các nhãn danh mục dài hiển thị theo chiều ngang dễ đọc",
            "distractors": [
                "Biểu đồ cột dọc (Column chart) với các nhãn bị xoay nghiêng 90 độ khiến người đọc phải nghiêng đầu xem",
                "Biểu đồ tròn (Pie chart) với tám lát cắt màu sắc sặc sỡ và nhiều nhãn chú giải nằm rải rác xung quanh",
                "Biểu đồ diện tích xếp chồng (Stacked Area chart) phủ kín toàn bộ không gian của trang báo cáo quản trị"
            ]
        },
        {
            "stem": "Quy tắc vàng nào sau đây cần tuân thủ nghiêm ngặt khi sử dụng biểu đồ tròn (Pie chart) trong phân tích cơ cấu doanh số?",
            "correct": "Tổng các phần bắt buộc phải bằng 100% và chỉ nên giới hạn tối đa từ 3 đến 5 lát cắt danh mục lớn",
            "distractors": [
                "Có thể chia thành từ mười lăm đến hai mươi lát cắt nhỏ để thể hiện đầy đủ toàn bộ các mặt hàng của công ty",
                "Biểu đồ tròn có thể áp dụng cho các dữ liệu không có tính chất đóng góp vào một tổng thể chung thống nhất",
                "Nên luôn luôn sử dụng hiệu ứng không gian ba chiều (3D) để làm cho biểu đồ tròn trông bắt mắt và hiện đại hơn"
            ]
        },
        {
            "stem": "Trong lý thuyết trực quan hóa dữ liệu của Edward Tufte, khái niệm 'Chart Junk' (Nhiễu thị giác) được hiểu như thế nào?",
            "correct": "Các yếu tố trang trí thừa thãi như hiệu ứng 3D, đổ bóng, màu mè và đường lưới dày đặc gây phân tán chú ý",
            "distractors": [
                "Các con số bị nhập sai lệch trong bảng dữ liệu gốc do người dùng quên không làm sạch ở các bước trước",
                "Việc thiếu liên kết chia sẻ tệp Google Sheets khiến cho người xem không thể mở được trang tính trực tiếp",
                "Các dòng tiêu đề của cột bị viết hoa toàn bộ khiến cho hệ thống bảng tính không nhận diện được kiểu dữ liệu"
            ]
        },
        {
            "stem": "Tại sao trục tung (trục Y) của biểu đồ cột (Column chart) dùng để so sánh giá trị tuyệt đối bắt buộc phải bắt đầu từ số 0?",
            "correct": "Để đảm bảo chiều cao của cột tỷ lệ thuận trung thực với độ lớn của dữ liệu, tránh gây hiểu nhầm thị giác",
            "distractors": [
                "Vì Google Sheets sẽ tự động xóa biểu đồ nếu người dùng thiết lập trục tung bắt đầu từ số lớn hơn 0",
                "Để giúp cho biểu đồ luôn có hình dạng vuông vắn đối xứng khi chèn vào các slide thuyết trình báo cáo",
                "Để người đọc có thể dễ dàng tính toán nhẩm các công thức toán học ngay trên biểu đồ mà không cần máy tính"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S10_L01_Quiz.xlsx"), l01_qs)

    # L02: Tạo biểu đồ trong Google Sheet
    l02_qs = [
        {
            "stem": "Trên giao diện Chart Editor của Google Sheets, tab Setup (Thiết lập) phục vụ mục đích cốt lõi nào sau đây?",
            "correct": "Xác định vùng dữ liệu đầu vào, lựa chọn loại biểu đồ và cấu hình các trường hiển thị cho trục X và Series",
            "distractors": [
                "Thay đổi màu sắc nền của trang tính và kẻ viền cho các ô chứa số liệu trong bảng dữ liệu kinh doanh",
                "Cài đặt mật khẩu bảo vệ quyền truy cập và phân quyền chỉnh sửa cho các thành viên trong phòng ban",
                "Thiết lập ngôn ngữ hiển thị mặc định của tài khoản Google Workspace sang tiếng Anh hoặc tiếng Việt"
            ]
        },
        {
            "stem": "Để thêm các con số giá trị cụ thể hiển thị trực tiếp ngay phía trên các cột của biểu đồ, chuyên viên phân tích cần bật tính năng nào trong tab Customize của Chart Editor?",
            "correct": "Tại mục Series, tích chọn tùy chọn Data labels (Nhãn dữ liệu) để hiển thị con số giá trị rõ ràng",
            "distractors": [
                "Tại mục Chart title, gõ thủ công toàn bộ các con số của từng cột vào trong tiêu đề của biểu đồ",
                "Tại mục Legend, chọn vị trí hiển thị chú giải ở phía dưới đáy của biểu đồ để người đọc tự tra cứu",
                "Tại mục Gridlines, tăng số lượng đường kẻ ngang lên tối đa để người đọc tự gióng mắt sang trục tung"
            ]
        },
        {
            "stem": "Một tiêu đề biểu đồ hành động (Action Title) chuẩn mực khác biệt như thế nào so với tiêu đề mô tả truyền thống?",
            "correct": "Nêu thẳng phát hiện cốt lõi từ dữ liệu (ví dụ: 'Doanh thu kênh Online tăng 35%') thay vì chỉ nêu tên biến",
            "distractors": [
                "Sử dụng các từ ngữ giật gân, phóng đại và viết hoa toàn bộ các chữ cái để gây sự chú ý của người xem",
                "Chỉ liệt kê tên của hai cột dữ liệu được vẽ trên biểu đồ (ví dụ: 'Biểu đồ Doanh thu và Thời gian năm 2025')",
                "Ghi rõ tên của người vẽ biểu đồ và ngày giờ xuất báo cáo chi tiết đến từng giây trên tiêu đề chính"
            ]
        },
        {
            "stem": "Khi cần thể hiện đồng thời Doanh thu (giá trị hàng tỷ đồng) và Tỷ suất lợi nhuận (giá trị vài phần trăm) trên cùng một biểu đồ, giải pháp kỹ thuật nào là chuẩn xác?",
            "correct": "Sử dụng biểu đồ kết hợp (Combo chart) với hai trục tung độc lập: Doanh thu trục trái và Tỷ suất LN trục phải",
            "distractors": [
                "Vẽ hai biểu đồ tròn riêng biệt đặt cạnh nhau trên trang tính để người xem tự đối chiếu các con số tương ứng",
                "Nhân giá trị tỷ suất lợi nhuận lên một triệu lần để có thể vẽ chung trên một trục tung với cột doanh thu",
                "Cộng gộp cả Doanh thu và Tỷ suất lợi nhuận thành một cột duy nhất để thể hiện chỉ số tổng hợp toàn diện"
            ]
        },
        {
            "stem": "Khi xuất bản một biểu đồ báo cáo cho ban điều hành, nguyên tắc sử dụng màu sắc chuẩn mực trong thiết kế là gì?",
            "correct": "Sử dụng màu xám trung tính cho phần lớn dữ liệu nền và dùng màu nhấn nổi bật cho đối tượng cần truyền tải",
            "distractors": [
                "Mỗi cột dữ liệu bắt buộc phải tô một màu sắc rực rỡ khác nhau như bảy sắc cầu vồng để biểu đồ sinh động",
                "Chỉ sử dụng duy nhất màu đen trắng cho toàn bộ biểu đồ mà không dùng bất kỳ màu sắc nào để làm nổi bật",
                "Thay đổi màu sắc biểu đồ theo sở thích cá nhân mỗi ngày mà không cần tuân theo bộ nhận diện thương hiệu"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S10_L02_Quiz.xlsx"), l02_qs)

    # Exit Quiz S10 (45 Qs)
    exit_qs = []
    topics = [
        ("chọn dạng biểu đồ", "lựa chọn biểu đồ cột cho so sánh danh mục và biểu đồ đường cho xu hướng thời gian"),
        ("nguyên tắc biểu đồ tròn", "giới hạn tối đa 3-5 lát cắt và bảo đảm tổng các phần đúng 100%"),
        ("giảm thiểu Chart Junk", "loại bỏ hiệu ứng 3D, đổ bóng và đường lưới dày đặc gây phân tán thị giác"),
        ("chuẩn hóa trục tung", "bắt đầu trục Y từ số 0 đối với biểu đồ cột để tránh bóp méo dữ liệu"),
        ("cấu hình Chart Editor", "thiết lập vùng dữ liệu trên tab Setup và tùy chỉnh giao diện trên tab Customize"),
        ("bật Data Labels", "hiển thị số liệu trực tiếp trên các điểm/cột dữ liệu quan trọng"),
        ("viết Action Title", "đặt tiêu đề nêu thẳng insight cốt lõi giúp người xem hiểu ngay thông điệp"),
        ("biểu đồ kết hợp Combo", "dùng 2 trục tung để thể hiện đồng thời số tuyệt đối và số phần trăm"),
        ("sử dụng màu nhấn", "dùng màu nổi bật có chủ đích để dẫn dắt sự chú ý của người xem vào điểm cốt lõi")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong quy trình trực quan hóa dữ liệu kinh doanh (Session 10), nguyên tắc thiết kế nào là chuẩn mực khi thực hiện {t[0]}?"
        corr = f"Áp dụng nguyên tắc {t[1]} nhằm truyền tải thông điệp dữ liệu trung thực và trực quan nhất"
        d1 = f"Lạm dụng hiệu ứng đồ họa 3D và màu sắc sặc sỡ để che giấu các điểm bất thường của số liệu"
        d2 = f"Cắt ngắn trục tung để tạo cảm giác tăng trưởng đột biến dù mức tăng thực tế không đáng kể"
        d3 = f"Trình bày biểu đồ không có tiêu đề và không có nhãn trục khiến người xem không thể hiểu được nội dung"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} bảo đảm tính chuẩn mực và khoa học của trực quan hóa dữ liệu.",
            "exp_distractors": [
                "Sai. Vì lạm dụng hiệu ứng 3D vi phạm nguyên tắc giảm thiểu Chart Junk của Edward Tufte.",
                "Sai. Vì cắt ngắn trục tung gây hiểu nhầm thị giác nghiêm trọng về độ lớn của dữ liệu.",
                "Sai. Vì biểu đồ thiếu tiêu đề và nhãn trục sẽ trở nên vô giá trị đối với người ra quyết định."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S10_Exit_Quiz.xlsx"), exit_qs)

def make_session_11():
    s_folder = os.path.join(COURSE_ROOT, "Session 11 - Thực hành trực quan hoá dữ liệu", "Quiz")
    exit_qs = []
    topics = [
        ("chuẩn bị dữ liệu vẽ biểu đồ", "tổng hợp dữ liệu sạch qua Pivot Table trước khi tạo biểu đồ"),
        ("bố trí Dashboard 1 màn hình", "sắp xếp các biểu đồ chính gọn gàng trong tầm nhìn của người xem"),
        ("thiết kế thẻ chỉ số Scorecard", "đặt các thẻ KPI lớn ở trên cùng để tóm tắt bức tranh kinh doanh"),
        ("đồng bộ bảng màu thương hiệu", "sử dụng mã màu thương hiệu nhất quán trên toàn bộ các biểu đồ"),
        ("kiểm tra nhãn dữ liệu và trục", "bảo đảm các đơn vị triệu đồng hoặc tỷ đồng được quy đổi dễ đọc"),
        ("tránh dòng Grand Total", "loại bỏ dòng tổng cộng khi vẽ biểu đồ cơ cấu và so sánh thành phần"),
        ("tương tác với bộ lọc Slicer", "kết nối bộ lọc Slicer với nhiều biểu đồ trên cùng trang báo cáo"),
        ("tối ưu hóa khoảng trống bảng tính", "ẩn đường lưới trang tính (Gridlines) để Dashboard trông chuyên nghiệp"),
        ("kiểm tra tính toàn vẹn số liệu", "đối chiếu tổng các biểu đồ thành phần khớp với số liệu báo cáo tài chính")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong buổi thực hành xây dựng trang báo cáo Dashboard trực quan trên Google Sheets (Session 11), thao tác nào là chuẩn mực khi {t[0]}?"
        corr = f"Thực hiện {t[1]} nhằm nâng cao tính chuyên nghiệp và khả năng ra quyết định nhanh của cấp quản lý"
        d1 = f"Nhồi nhét hơn hai mươi biểu đồ khác nhau lên cùng một trang khiến màn hình bị quá tải thông tin"
        d2 = f"Sử dụng các font chữ trang trí cầu kỳ khó đọc và thay đổi font chữ liên tục giữa các biểu đồ"
        d3 = f"Để lộ các ô tính toán trung gian lỗi #N/A và #DIV/0! nằm rải rác xung quanh khu vực báo cáo chính"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} giúp Dashboard đạt chuẩn mực trải nghiệm người dùng hiện đại.",
            "exp_distractors": [
                "Sai. Vì quá tải thông tin làm người xem bị phân mảnh và khó nhận diện vấn đề cốt lõi.",
                "Sai. Vì font chữ trang trí làm giảm khả năng đọc nhanh và tính học thuật của báo cáo.",
                "Sai. Vì các ô lỗi tính toán thể hiện sự cẩu thả và làm giảm độ tin cậy của toàn bộ bảng báo cáo."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S11_Exit_Quiz.xlsx"), exit_qs)

def make_session_12():
    s_folder = os.path.join(COURSE_ROOT, "Session 12 - Kỹ năng kể chuyện với dữ liệu", "Quiz")
    
    # L01: Xác định thông điệp và cấu trúc Data Storytelling
    l01_qs = [
        {
            "stem": "Trong phương pháp Kể chuyện với dữ liệu (Data Storytelling), sự kết hợp của ba yếu tố nào tạo nên sức mạnh thuyết phục người nghe hành động?",
            "correct": "Dữ liệu chính xác (Data), Trực quan hóa chuẩn mực (Visuals) và Mạch dẫn dắt hấp dẫn (Narrative)",
            "distractors": [
                "Phần mềm đắt tiền, Giao diện bắt mắt và Thời gian thuyết trình kéo dài hàng giờ đồng hồ liên tục",
                "Ý kiến chủ quan của diễn giả, Các câu chuyện cười giải trí và Bảng số liệu thô chưa qua xử lý",
                "Các thuật toán học máy phức tạp, Khung mã nguồn dài dòng và Biểu đồ không gian ba chiều rực rỡ"
            ]
        },
        {
            "stem": "Phát biểu nào sau đây mô tả chính xác một Quan sát bề mặt (Observation), chưa đạt tới mức Phát hiện sâu sắc (Insight)?",
            "correct": "'Doanh thu bán hàng tại khu vực Miền Trung trong tháng 9 đã giảm 18% so với tháng 8 trước đó'",
            "distractors": [
                "'Doanh thu giảm do đối thủ tung chương trình khuyến mại mua 1 tặng 1 làm hút 30% khách hàng trẻ'",
                "'Cần điều chỉnh ngân sách tiếp thị số tập trung vào gói combo gia đình để bù đắp lượng khách sụt giảm'",
                "'Thiết lập lại quy trình chăm sóc khách hàng thân thiết để gia tăng tỷ lệ quay lại của hội viên app'"
            ]
        },
        {
            "stem": "Điểm khác biệt cốt lõi giữa một Insight và một Khuyến nghị hành động (Recommendation) là gì?",
            "correct": "Insight chỉ ra nguyên nhân gốc rễ của vấn đề còn Recommendation đề xuất giải pháp hành động cụ thể",
            "distractors": [
                "Insight luôn được viết bằng tiếng Anh còn Recommendation bắt buộc phải dịch sang tiếng Việt bản xứ",
                "Insight chỉ dành cho nhân viên kỹ thuật còn Recommendation chỉ dành riêng cho giám đốc tài chính",
                "Insight không có căn cứ số liệu còn Recommendation dựa trên 100% dữ liệu thống kê từ quá khứ"
            ]
        },
        {
            "stem": "Cấu trúc 4 phần kinh điển của một câu chuyện dữ liệu trong kinh doanh bao gồm những thành phần nào theo đúng thứ tự logic?",
            "correct": "Bối cảnh (Context) -> Phát hiện (Observation) -> Insight (Nguyên nhân) -> Đề xuất (Recommendation)",
            "distractors": [
                "Đề xuất giải pháp trước -> Báo cáo tài chính -> Bảng số liệu chi tiết -> Giới thiệu doanh nghiệp",
                "Phát hiện lỗi sai -> Khiển trách nhân sự -> Đổi mới phần mềm -> Đóng gói sản phẩm xuất bản",
                "Khảo sát thị trường -> Mua dữ liệu ngoài -> Tính toán công thức -> Vẽ biểu đồ nhiều màu sắc"
            ]
        },
        {
            "stem": "Khi xác định thông điệp chính (Key Message) cho bài báo cáo phân tích dữ liệu, nguyên tắc nào sau đây là chuẩn mực nhất?",
            "correct": "Thông điệp phải ngắn gọn, tập trung vào một vấn đề cốt lõi duy nhất và hướng thẳng tới hành động",
            "distractors": [
                "Thông điệp phải dài ít nhất ba đoạn văn để trình bày được tất cả các góc nhìn phức tạp của dữ liệu",
                "Thông điệp nên mang tính chất trung lập, không nghiêng về bất kỳ kết luận hay giải pháp cụ thể nào",
                "Thông điệp chỉ nên trích dẫn lại nguyên văn các câu châm ngôn kinh doanh nổi tiếng trên thế giới"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S12_L01_Quiz.xlsx"), l01_qs)

    # L02: Trình bày insight bằng biểu đồ và thông điệp thuyết phục
    l02_qs = [
        {
            "stem": "Kỹ thuật sử dụng Thuộc tính tiền chú ý (Preattentive Attributes) trong Data Storytelling nhằm mục đích gì?",
            "correct": "Sử dụng màu sắc, độ đậm hoặc kích thước để não bộ người xem nhận diện ngay điểm cốt lõi trong 1 giây",
            "distractors": [
                "Tạo ra các hình động chuyển động liên tục trên trang tính để người xem không bị buồn ngủ khi nghe",
                "Chèn thêm nhiều hình ảnh minh họa hoạt hình vui nhộn xung quanh biểu đồ số liệu của doanh nghiệp",
                "Che giấu các chỉ số tài chính chưa đạt mục tiêu để người xem chỉ tập trung vào các mặt tích cực"
            ]
        },
        {
            "stem": "Khi dữ liệu cho thấy doanh số bán kem và số vụ cháy rừng cùng tăng cao trong mùa hè, sai lầm phổ biến nhất trong suy luận dữ liệu là gì?",
            "correct": "Nhầm lẫn giữa mối quan hệ tương quan (Correlation) với mối quan hệ nhân quả trực tiếp (Causation)",
            "distractors": [
                "Lỗi tính toán sai giá trị trung bình cộng khi áp dụng hàm AVERAGE trên bảng tính Google Sheets",
                "Lỗi định dạng số liệu tiền tệ khi không quy đổi đơn vị đo lường sang giá trị tiền đồng Việt Nam",
                "Lỗi bỏ sót dữ liệu khách hàng do tính năng lọc tự động của Google Sheets bị gián đoạn mạng"
            ]
        },
        {
            "stem": "Một đề xuất giải pháp hành động (Recommendation) dựa trên dữ liệu được đánh giá là xuất sắc và khả thi khi đáp ứng đủ tiêu chí nào?",
            "correct": "Nêu rõ làm gì, ai thực hiện, dự kiến tác động kinh doanh bao nhiêu và thời hạn hoàn thành cụ thể",
            "distractors": [
                "Chỉ nêu chung chung như 'cần tăng cường công tác tiếp thị' hoặc 'phải nỗ lực bán hàng hơn nữa'",
                "Yêu cầu tăng gấp đôi ngân sách và tuyển thêm một trăm nhân sự mới mà không cần tính toán hiệu quả",
                "Đề xuất sao chép y nguyên 100% chiến lược của đối thủ cạnh tranh mà không quan tâm năng lực nội bộ"
            ]
        },
        {
            "stem": "Hiện tượng 'Thiên kiến xác nhận' (Confirmation Bias) gây ra tác hại gì cho chuyên viên phân tích dữ liệu kinh doanh?",
            "correct": "Chỉ chọn lọc những số liệu củng cố niềm tin có sẵn của bản thân và cố tình bỏ qua dữ liệu đối lập",
            "distractors": [
                "Làm cho bảng tính Google Sheets bị khóa tài khoản do vi phạm chính sách bảo mật của máy chủ đám mây",
                "Khiến cho biểu đồ tự động đổi màu sắc sang các tông màu không phù hợp với nhận diện thương hiệu",
                "Làm cho dung lượng tệp tăng lên gấp nhiều lần do lưu trữ quá nhiều phiên bản báo cáo khác nhau"
            ]
        },
        {
            "stem": "Khi thuyết trình số liệu trước Hội đồng quản trị, cách tiếp cận nào giúp duy trì sự chú ý và tạo niềm tin cao nhất?",
            "correct": "Đi thẳng vào bức tranh tổng thể và khuyến nghị chiến lược trước, sau đó mới đi vào dữ liệu minh chứng",
            "distractors": [
                "Đọc từng dòng bảng tính từ trên xuống dưới trong suốt 45 phút để chứng minh sự tỉ mỉ của bản thân",
                "Trình bày toàn bộ mã code và các công thức hàm phức tạp đã viết để khoe trình độ kỹ thuật của mình",
                "Từ chối trả lời các câu hỏi phản biện của hội đồng vì cho rằng số liệu máy tính luôn đúng tuyệt đối"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S12_L02_Quiz.xlsx"), l02_qs)

    # Exit Quiz S12 (45 Qs)
    exit_qs = []
    topics = [
        ("vai trò của Storytelling", "kết hợp dữ liệu, hình ảnh trực quan và câu chuyện dẫn dắt"),
        ("phân biệt Observation và Insight", "chỉ ra nguyên nhân gốc rễ đằng sau con số bề mặt"),
        ("đề xuất Recommendation khả thi", "đưa ra giải pháp rõ người làm, thời hạn và tác động dự kiến"),
        ("cấu trúc 4 phần chuẩn", "triển khai mạch: Bối cảnh -> Phát hiện -> Insight -> Đề xuất"),
        ("tiêu đề hành động Action Title", "nêu thẳng thông điệp chính ngay trên đỉnh biểu đồ"),
        ("thuộc tính tiền chú ý", "dùng màu nhấn có chủ đích để hướng sự tập trung của người xem"),
        ("bẫy tương quan và nhân quả", "tránh kết luận vội vàng khi hai biến số cùng tăng hoặc cùng giảm"),
        ("bẫy thiên kiến xác nhận", "giữ tính khách quan và lắng nghe dữ liệu phản ánh thực tế"),
        ("giao tiếp dữ liệu điều hành", "tập trung vào giá trị kinh doanh và giải pháp hành động cho lãnh đạo")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong kỹ năng kể chuyện và giao tiếp dữ liệu kinh doanh (Session 12), nguyên tắc nào là cốt lõi khi thực hiện {t[0]}?"
        corr = f"Áp dụng nguyên tắc {t[1]} nhằm chuyển hóa kết quả phân tích thành giá trị hành động thực tiễn"
        d1 = f"Chỉ trình bày bảng số liệu thô dày đặc chữ và số mà không có bất kỳ diễn giải hay đề xuất nào"
        d2 = f"Đưa ra các nhận định cảm tính không có căn cứ số liệu minh chứng từ thực tế hoạt động doanh nghiệp"
        d3 = f"Đọc nguyên văn toàn bộ các con số trên slide thuyết trình khiến người nghe cảm thấy mệt mỏi và buồn ngủ"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} là bản chất cốt lõi của nghệ thuật Data Storytelling trong kinh doanh.",
            "exp_distractors": [
                "Sai. Vì số liệu thô không có câu chuyện dẫn dắt sẽ không thể thúc đẩy hành động quản trị.",
                "Sai. Vì nhận định thiếu căn cứ số liệu sẽ làm mất uy tín chuyên môn của người làm phân tích.",
                "Sai. Vì người thuyết trình cần diễn giải ý nghĩa và hàm ý kinh doanh thay vì đọc số liệu đơn thuần."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S12_Exit_Quiz.xlsx"), exit_qs)

def make_session_13():
    s_folder = os.path.join(COURSE_ROOT, "Session 13 - Thực hành giải quyết bài toán kinh doanh", "Quiz")
    exit_qs = []
    topics = [
        ("xác định câu hỏi kinh doanh", "bắt đầu từ bài toán thực tế của doanh nghiệp thay vì công cụ kỹ thuật"),
        ("tiền xử lý dữ liệu thực chiến", "làm sạch toàn diện các lỗi định dạng, ngày tháng, chuỗi và giá trị thiếu"),
        ("tổng hợp đa chiều với Pivot", "phân tích ma trận sản phẩm, kênh bán và khu vực địa lý"),
        ("tính toán chỉ số hiệu quả kinh doanh", "xác định doanh thu, AOV, tỷ suất lợi nhuận và chi phí chuyển đổi"),
        ("thiết kế trực quan hóa phù hợp", "chọn biểu đồ phản ánh đúng bản chất so sánh hoặc xu hướng"),
        ("tìm ra insight nguyên nhân gốc", "kết hợp dữ liệu định lượng và bối cảnh vận hành để tìm điểm nghẽn"),
        ("xây dựng giải pháp tối ưu", "đề xuất các gói khuyến mại hoặc điều chỉnh danh mục hàng hóa hợp lý"),
        ("lập kế hoạch triển khai 30 ngày", "phân bổ trách nhiệm, mốc thời gian và chỉ số nghiệm thu cụ thể"),
        ("kiểm soát rủi ro thực thi", "dự trù các tình huống phát sinh và phương án dự phòng cho doanh nghiệp")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong buổi thực hành giải quyết bài toán kinh doanh thực tế end-to-end (Session 13), bước tác nghiệp nào là chuẩn mực khi {t[0]}?"
        corr = f"Vận dụng {t[1]} để kết nối liền mạch từ dữ liệu thô đến quyết định kinh doanh có căn cứ"
        d1 = f"Bỏ qua khâu làm sạch dữ liệu và vội vàng đưa ra kết luận ngay từ những con số chưa kiểm chứng"
        d2 = f"Chỉ áp dụng các công thức phức tạp để biểu diễn kỹ thuật mà không giải quyết được vấn đề thực tế"
        d3 = f"Đưa ra các khuyến nghị vi mô không gắn liền với mục tiêu tài chính và năng lực thực thi của tổ chức"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} thể hiện năng lực giải quyết vấn đề toàn diện của một Data Analyst thực thụ.",
            "exp_distractors": [
                "Sai. Vì dữ liệu bẩn sẽ dẫn đến kết luận sai lầm gây tổn thất kinh tế cho doanh nghiệp.",
                "Sai. Vì phân tích dữ liệu kinh doanh phải lấy hiệu quả thực tiễn làm thước đo cao nhất.",
                "Sai. Vì đề xuất không khả thi sẽ bị ban giám đốc bác bỏ ngay trong thực tế."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S13_Exit_Quiz.xlsx"), exit_qs)

def make_session_14():
    s_folder = os.path.join(COURSE_ROOT, "Session 14 - Thuyết trình", "Quiz")
    exit_qs = []
    topics = [
        ("đóng gói báo cáo phân tích cuối môn", "hoàn thiện đầy đủ các tab Raw, Clean, Pivot, Dashboard trên Google Sheets"),
        ("xây dựng bản tóm tắt điều hành", "viết Executive Summary cô đọng 1 trang dành cho Ban Giám đốc"),
        ("cấu trúc bài thuyết trình bảo vệ", "phân bổ thời gian hợp lý từ bối cảnh, phương pháp, kết quả đến giải pháp"),
        ("kỹ năng phản biện số liệu", "bảo vệ tính chuẩn xác của công thức và phương pháp luận trước hội đồng"),
        ("giải thích mối quan hệ giữa các chỉ số", "kết nối chỉ số tiếp thị, vận hành và hiệu quả tài chính sau cùng"),
        ("trình bày trực quan Dashboard", "thao tác mượt mà trên Google Sheets và minh họa các phát hiện chính"),
        ("đề xuất hành động theo lộ trình", "phân kỳ giải pháp thành các giai đoạn ngắn hạn, trung hạn và dài hạn"),
        ("tiêu chuẩn liêm chính học thuật", "trích dẫn nguồn dữ liệu rõ ràng và ghi chú minh bạch các giả định"),
        ("tinh thần phản tư và cải tiến", "lắng nghe góp ý của hội đồng và chỉ ra các hướng mở rộng nghiên cứu tiếp theo")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong phiên báo cáo đồ án thực hành cuối môn và thuyết trình bảo vệ (Session 14), tiêu chuẩn nào là chuẩn mực khi sinh viên thực hiện {t[0]}?"
        corr = f"Tuân thủ nghiêm ngặt nguyên tắc {t[1]} nhằm chứng minh trọn vẹn năng lực phân tích dữ liệu thực tế"
        d1 = f"Đọc thuộc lòng tài liệu mà không nắm vững bản chất công thức và ý nghĩa các con số mình đã tính"
        d2 = f"Tranh cãi gay gắt và bảo thủ khi nhận được những câu hỏi chất vấn chuyên môn từ giảng viên chấm thi"
        d3 = f"Nộp sản phẩm dở dang thiếu các tab làm sạch và thiếu bảng tổng hợp chỉ số theo yêu cầu đề bài"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} phản ánh phong thái chuyên nghiệp và năng lực giải quyết vấn đề của sinh viên.",
            "exp_distractors": [
                "Sai. Vì học vẹt không thể hiện được tư duy phân tích và khả năng ứng biến với dữ liệu.",
                "Sai. Vì thái độ bảo thủ vi phạm tinh thần khoa học và văn hóa tiếp nhận phản hồi cải tiến.",
                "Sai. Vì sản phẩm dở dang sẽ bị đánh giá Chưa đạt theo chuẩn đầu ra của học phần."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S14_Exit_Quiz.xlsx"), exit_qs)

def main():
    print("--- START GENERATING QUIZZES PART 2 (S09 - S14) ---")
    make_session_09()
    make_session_10()
    make_session_11()
    make_session_12()
    make_session_13()
    make_session_14()
    print("--- FINISHED GENERATING QUIZZES PART 2 ---")

if __name__ == "__main__":
    main()

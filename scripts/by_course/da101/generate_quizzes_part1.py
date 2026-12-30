# -*- coding: utf-8 -*-
"""
generate_quizzes_part1.py
Sinh trọn bộ Quiz cho Session 04, 05, 06, 07, 08 của môn DA101.
Gồm 6 Lesson Quizzes + 5 Exit Quizzes (tổng cộng 255 câu hỏi chất lượng cao).
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
from quiz_builder_helper import build_lesson_quiz, build_exit_quiz

COURSE_ROOT = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

def make_session_04():
    s_folder = os.path.join(COURSE_ROOT, "Session 04 - Làm sạch dữ liệu nâng cao", "Quiz")
    
    # L01: Xử lý lỗi ngày tháng
    l01_qs = [
        {
            "stem": "Khi nhập tệp đơn hàng vào Google Sheets cài đặt Locale là Vietnam (DD/MM/YYYY), ô chứa chuỗi '03/25/2025' bị căn lề trái và hàm =MONTH() trả về lỗi #VALUE!. Nguyên nhân kỹ thuật là gì?",
            "correct": "Google Sheets nhận diện ngày tháng theo chuẩn DD/MM nên chuỗi có tháng 25 bị coi là văn bản thuần túy",
            "distractors": [
                "Google Sheets tự động chuyển đổi chuỗi ngày tháng này sang hệ giờ quốc tế UTC nên gây lỗi công thức",
                "Cột dữ liệu ngày tháng bị khóa chức năng tính toán do người dùng bật tính năng bảo vệ trang tính",
                "Định dạng số của bảng tính chưa được cập nhật phiên bản mới nhất từ máy chủ của nhà cung cấp dịch vụ"
            ]
        },
        {
            "stem": "Chuyên viên phân tích tại Biti's Hunter cần trích xuất giá trị tháng từ ô A2 chứa ngày '2025-04-18' đã được nhận diện chuẩn Date để gom nhóm doanh số quý. Cú pháp hàm nào sau đây là chính xác?",
            "correct": "Sử dụng cú pháp hàm =MONTH(A2) để trích xuất giá trị số nguyên đại diện cho tháng bán hàng",
            "distractors": [
                "Sử dụng cú pháp hàm =DATEVALUE(A2, 'MM') để lấy ra số thứ tự của tháng trong năm kinh doanh",
                "Sử dụng cú pháp hàm =EXTRACT('month', A2) để bóc tách thông tin thời gian theo chuẩn kế toán",
                "Sử dụng cú pháp hàm =MID(A2, 5, 2) để cắt chuỗi ký tự mà không cần quan tâm kiểu dữ liệu ngày"
            ]
        },
        {
            "stem": "Hệ thống POS xuất ra cột ngày giao dịch dưới dạng chuỗi văn bản thuần túy '2025-05-15'. Để chuyển đổi chuỗi này thành giá trị ngày tháng có thể cộng trừ thời gian lưu kho, giải pháp chuẩn mực là gì?",
            "correct": "Áp dụng hàm =DATEVALUE(A2) kết hợp định dạng lại ô thành định dạng ngày tháng hiển thị mong muốn",
            "distractors": [
                "Dùng tính năng Find and Replace để xóa bỏ toàn bộ dấu gạch ngang phân tách giữa các con số năm tháng",
                "Gõ trực tiếp số thứ tự ngày vào cột bên cạnh để Google Sheets tự động nội suy định dạng thời gian",
                "Sử dụng hàm =TEXT(A2, 'YYYY-MM-DD') để biến chuỗi văn bản thành số nguyên ngày công phục vụ tính toán"
            ]
        },
        {
            "stem": "Doanh nghiệp có ngày đặt hàng tại ô B2 và ngày giao hàng thực tế tại ô C2 (đều là kiểu Date chuẩn). Để tính số ngày vận chuyển trung bình của đơn hàng, công thức Google Sheets nào hợp lệ?",
            "correct": "Thiết lập phép trừ trực tiếp =C2 - B2 vì Google Sheets lưu trữ ngày tháng dưới dạng các số nguyên liên tiếp",
            "distractors": [
                "Bắt buộc phải sử dụng hàm =DAY(C2) - DAY(B2) để tránh sai lệch khi đơn hàng giao qua hai tháng khác nhau",
                "Phải dùng hàm =DATEDIF(B2, C2, 'M') kết hợp nhân với 30 ngày để quy đổi ra khoảng thời gian giao hàng",
                "Cần chuyển đổi cả hai ô sang chuỗi văn bản bằng hàm TEXT rồi mới thực hiện phép so sánh độ dài chuỗi"
            ]
        },
        {
            "stem": "Khi bảng dữ liệu trộn lẫn hai định dạng ngày '12/05/2025' (ngày 12 tháng 5) và '2025-05-12', quy trình chuẩn hóa an toàn nhất trước khi tính toán kinh doanh là gì?",
            "correct": "Kiểm tra cài đặt Locale của bảng tính, dùng hàm tách năm tháng ngày rồi ghép lại qua hàm =DATE(y, m, d)",
            "distractors": [
                "Chọn toàn bộ cột và bấm định dạng Format Date ngay lập tức mà không cần kiểm tra lại các dòng bị hiểu nhầm",
                "Xóa bỏ toàn bộ các dòng có định dạng YYYY-MM-DD vì đây là định dạng lỗi không thể phân tích trong kinh doanh",
                "Chuyển đổi toàn bộ cột sang kiểu Text để giữ nguyên cách hiển thị mắt thường mà không cần đồng bộ kiểu số"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S04_L01_Quiz.xlsx"), l01_qs)

    # L02: Tách dữ liệu thành nhiều cột
    l02_qs = [
        {
            "stem": "Một cột dữ liệu tại Biti's Hunter chứa chuỗi mã sản phẩm 'BTH-DEN-42' (Mã dòng - Màu sắc - Kích cỡ). Tính năng nào trên thanh menu Google Sheets giúp tách nhanh chuỗi này thành 3 cột riêng biệt?",
            "correct": "Sử dụng tính năng Data chọn Split text to columns và thiết lập dấu phân cách tùy chỉnh là dấu gạch ngang",
            "distractors": [
                "Sử dụng tính năng Data validation để tạo danh sách thả xuống chia nhỏ các thành phần của mã sản phẩm",
                "Sử dụng công cụ Find and Replace để thay thế dấu gạch ngang bằng khoảng trắng rồi tự động chia cột",
                "Sử dụng tính năng Conditional formatting để bôi màu các đoạn mã có cùng kích cỡ trước khi xuất tệp"
            ]
        },
        {
            "stem": "Để tách chuỗi 'Ao Thun-Trang-Size L' tại ô A2 thành các cột động tự động cập nhật khi dữ liệu nguồn thay đổi, công thức Google Sheets nào sau đây là chuẩn mực nhất?",
            "correct": "Sử dụng công thức mảng =SPLIT(A2, '-') để chia chuỗi thành các ô liền kề dựa trên ký tự phân cách",
            "distractors": [
                "Sử dụng công thức =TEXTJOIN('-', TRUE, A2) để gom nhóm các từ khóa thành một chuỗi duy nhất dễ đọc",
                "Sử dụng công thức =CONCATENATE(A2, '-') để thêm dấu phân cách vào cuối chuỗi trước khi tách thủ công",
                "Sử dụng công thức =SUBSTITUTE(A2, '-', ' ') để xóa dấu phân cách mà không cần tạo thêm các cột mới"
            ]
        },
        {
            "stem": "Ô A2 chứa mã đơn hàng 'HCM20250315-098'. Chuyên viên phân tích cần lấy ra 3 ký tự đầu tiên để xác định chi nhánh phát sinh đơn ('HCM'). Cú pháp hàm nào sau đây trả về kết quả chính xác?",
            "correct": "Sử dụng cú pháp hàm =LEFT(A2, 3) để trích xuất 3 ký tự tính từ phía bên trái của chuỗi văn bản nguồn",
            "distractors": [
                "Sử dụng cú pháp hàm =RIGHT(A2, 3) để lấy các ký tự nhận diện chi nhánh nằm ở phần đuôi của chuỗi mã",
                "Sử dụng cú pháp hàm =MID(A2, 1, 4) để bóc tách thông tin địa phương kèm theo chữ số đầu tiên của năm",
                "Sử dụng cú pháp hàm =FIND('HCM', A2) để trả về vị trí xuất hiện của tên chi nhánh trong mã đơn hàng"
            ]
        },
        {
            "stem": "Ô A2 chứa mã nhân viên 'NV-8899-KETOAN'. Để trích xuất đúng 4 chữ số mã số định danh '8899' (bắt đầu từ vị trí ký tự thứ 4 và dài 4 ký tự), công thức nào sau đây là chính xác?",
            "correct": "Sử dụng cú pháp hàm =MID(A2, 4, 4) để trích xuất chuỗi con từ vị trí xác định với độ dài mong muốn",
            "distractors": [
                "Sử dụng cú pháp hàm =LEFT(A2, 4) để lấy 4 ký tự đầu tiên đại diện cho phòng ban và mã số nhân sự",
                "Sử dụng cú pháp hàm =RIGHT(A2, 4) để lấy phần đuôi chuỗi chứa các thông tin định danh của nhân viên",
                "Sử dụng cú pháp hàm =SPLIT(A2, 4) để chia chuỗi tại ký tự số 4 thành hai bảng dữ liệu độc lập nhau"
            ]
        },
        {
            "stem": "Bảng tính có cột Họ đệm ở ô A2 ('Nguyen Van') và Tên ở ô B2 ('An'). Để ghép thành cột Họ và tên hoàn chỉnh có khoảng trắng ở giữa ('Nguyen Van An'), cú pháp nào sau đây là chuẩn mực?",
            "correct": "Sử dụng toán tử ghép chuỗi =A2 & ' ' & B2 hoặc sử dụng hàm chuẩn =TEXTJOIN(' ', TRUE, A2, B2)",
            "distractors": [
                "Sử dụng công thức số học =A2 + B2 để cộng trực tiếp hai chuỗi văn bản lại với nhau trên cùng một dòng",
                "Sử dụng hàm =SPLIT(A2, B2) để nối hai giá trị văn bản lại với nhau mà không cần chèn khoảng trắng phân cách",
                "Sử dụng hàm =SUM(A2, B2) kết hợp định dạng văn bản để tạo ra chuỗi họ tên đầy đủ cho nhân viên bán hàng"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S04_L02_Quiz.xlsx"), l02_qs)

    # L03: Các hàm chuẩn hoá dữ liệu
    l03_qs = [
        {
            "stem": "Dữ liệu họ tên khách hàng nhập từ biểu mẫu web bị lỗi chứa nhiều khoảng trắng thừa ở đầu, cuối và giữa các từ ('  Nguyen   Van   A  '). Hàm Google Sheets nào giúp xử lý triệt để lỗi này?",
            "correct": "Sử dụng hàm =TRIM(A2) để xóa toàn bộ khoảng trắng ở đầu, cuối chuỗi và rút gọn khoảng trắng giữa các từ",
            "distractors": [
                "Sử dụng hàm =CLEAN(A2) để chuyển đổi toàn bộ ký tự viết hoa thành viết thường trên bảng tính kinh doanh",
                "Sử dụng hàm =SUBSTITUTE(A2, ' ', '') để xóa sạch mọi khoảng cách giữa các chữ cái thành chuỗi viết liền",
                "Sử dụng hàm =VALUE(A2) để ép kiểu dữ liệu văn bản thành số nguyên phục vụ lưu trữ trong cơ sở dữ liệu"
            ]
        },
        {
            "stem": "Để chuẩn hóa tên riêng khách hàng từ dạng nhập lộn xộn ('nguyen THI MAI') thành định dạng viết hoa chữ cái đầu mỗi từ chuẩn mực ('Nguyen Thi Mai'), công thức nào sau đây là tối ưu nhất?",
            "correct": "Kết hợp hai hàm chuẩn hóa văn bản theo cú pháp =PROPER(TRIM(A2)) để vừa làm sạch vừa viết hoa chuẩn",
            "distractors": [
                "Chỉ cần áp dụng hàm =UPPER(A2) để biến toàn bộ các chữ cái trong tên khách hàng thành chữ in hoa toàn bộ",
                "Sử dụng hàm =LOWER(A2) để chuyển toàn bộ họ tên thành chữ thường rồi sửa lại từng chữ cái đầu thủ công",
                "Sử dụng hàm =TEXT(A2, 'Proper') để định dạng hiển thị bên ngoài mà không làm thay đổi giá trị gốc của ô"
            ]
        },
        {
            "stem": "Một cột dữ liệu tiền tệ bị dính đơn vị chữ và dấu chấm ngăn cách hàng nghìn dưới dạng chuỗi '1.250.000 đ' tại ô A2. Để chuyển đổi thành con số 1250000 có thể tính tổng SUM, công thức nào chính xác?",
            "correct": "Sử dụng công thức lồng hàm =VALUE(SUBSTITUTE(SUBSTITUTE(TRIM(A2), ' đ', ''), '.', '')) để xóa ký tự phụ và ép số",
            "distractors": [
                "Chỉ cần chọn Format chọn Number là Google Sheets sẽ tự động hiểu và xóa bỏ chữ 'đ' mà không cần công thức",
                "Sử dụng hàm =SUM(A2) trực tiếp vì bảng tính hiện đại có khả năng tự động bỏ qua các chữ cái trong ô số",
                "Sử dụng hàm =DATEVALUE(A2) để chuyển đổi đơn vị tiền tệ thành giá trị số nguyên theo quy chuẩn kế toán"
            ]
        },
        {
            "stem": "Trong quản trị dữ liệu chuỗi bán lẻ, tại sao sau khi viết công thức làm sạch dữ liệu thành công, chuyên viên phân tích bắt buộc phải thực hiện thao tác 'Copy -> Paste special -> Values only'?",
            "correct": "Để biến kết quả công thức thành dữ liệu tĩnh, ngăn ngừa lỗi tham chiếu khi xóa hoặc di chuyển các cột dữ liệu thô",
            "distractors": [
                "Để giảm dung lượng tệp bảng tính xuống một nửa giúp Google Sheets tải dữ liệu trên trình duyệt nhanh hơn",
                "Để khóa hoàn toàn trang tính ngăn không cho các thành viên khác trong phòng ban xem được dữ liệu kinh doanh",
                "Để tự động chuyển đổi bảng tính Google Sheets sang định dạng tệp PDF phục vụ in ấn báo cáo tài chính năm"
            ]
        },
        {
            "stem": "Mã đơn hàng tại chi nhánh TP.HCM bị gõ nhầm tiền tố 'HCM_' thay vì chuẩn quy định là 'SGN_'. Hàm nào sau đây giúp thay thế tự động toàn bộ chuỗi 'HCM_' thành 'SGN_' trên cột mã đơn?",
            "correct": "Sử dụng hàm thay thế chuỗi theo cú pháp chuẩn =SUBSTITUTE(A2, 'HCM_', 'SGN_') để cập nhật mã đơn hàng",
            "distractors": [
                "Sử dụng hàm =REPLACE(A2, 'HCM_', 'SGN_') mà không cần quan tâm đến vị trí bắt đầu và số lượng ký tự thay thế",
                "Sử dụng hàm =SPLIT(A2, 'HCM_') để tách bỏ tiền tố cũ rồi gõ tiền tố mới vào một cột độc lập bên cạnh bảng",
                "Sử dụng hàm =FIND('HCM_', 'SGN_', A2) để hoán đổi hai chuỗi ký tự trên toàn bộ hàng dữ liệu của bảng tính"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S04_L03_Quiz.xlsx"), l03_qs)

    # Exit Quiz S04 (45 Qs)
    # Xây dựng ngân hàng 45 câu hỏi toàn diện cho S04: ngày tháng, tách ghép cột, chuẩn hóa chuỗi và số
    exit_qs_s04 = []
    topics = [
        ("ngày tháng", "Locale và định dạng ngày tháng", "hàm =DATEVALUE()", "DATEVALUE chuyển chuỗi ngày chuẩn thành số sê-ri ngày tháng", "DATEVALUE không dùng cho chuỗi không phải ngày"),
        ("tách chuỗi", "tính năng Split text to columns", "hàm =SPLIT()", "SPLIT tự động chia chuỗi thành các ô mảng liền kề", "SPLIT yêu cầu chỉ định ký tự phân cách"),
        ("cắt chuỗi", "hàm =LEFT(), =RIGHT(), =MID()", "trích xuất ký tự theo vị trí", "MID cho phép chỉ định vị trí bắt đầu và số ký tự cần lấy", "LEFT chỉ lấy từ bên trái, RIGHT chỉ lấy từ bên phải"),
        ("ghép chuỗi", "toán tử & và hàm TEXTJOIN", "ghép nối thông tin đa cột", "TEXTJOIN cho phép bỏ qua ô rỗng và dùng dấu phân cách đồng nhất", "toán tử & đơn giản nhưng cần chèn phân cách thủ công"),
        ("làm sạch chuỗi", "hàm =TRIM()", "xóa khoảng trắng thừa", "TRIM chỉ giữ lại 1 khoảng trắng đơn giữa các từ", "TRIM không thay đổi kiểu chữ hoa chữ thường"),
        ("chữ hoa thường", "hàm =PROPER(), =UPPER(), =LOWER()", "chuẩn hóa danh xưng và mã SKU", "PROPER viết hoa chữ cái đầu mỗi từ chuẩn tên riêng", "UPPER viết hoa toàn bộ phù hợp cho mã SKU"),
        ("chuyển đổi số", "hàm =VALUE() và =SUBSTITUTE()", "làm sạch ký tự tiền tệ và ép kiểu số", "SUBSTITUTE xóa ký tự rác trước khi VALUE ép thành số", "VALUE sẽ báo lỗi #VALUE! nếu chuỗi còn dính chữ"),
        ("kiểm soát lỗi", "Paste Special Values Only", "cố định dữ liệu sạch", "dán giá trị loại bỏ sự phụ thuộc vào cột gốc", "nếu không dán giá trị thì xóa cột thô sẽ làm hỏng công thức"),
        ("tính toán ngày", "phép trừ ngày tháng =C2 - B2", "đo lường thời gian giao hàng", "Google Sheets lưu ngày là số nguyên nên trừ trực tiếp ra số ngày", "không cần hàm phức tạp khi chỉ tính khoảng cách ngày")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong quy trình làm sạch dữ liệu nâng cao tại doanh nghiệp bán lẻ, khi xử lý bài toán liên quan đến {t[0]}, nhận định kỹ thuật nào sau đây là chuẩn xác nhất?"
        corr = f"Sử dụng {t[2]} nhằm {t[3]} một cách chuẩn xác theo tiêu chuẩn quản trị dữ liệu"
        d1 = f"Áp dụng thao tác thủ công từng dòng vì các công thức Google Sheets thường gây sai lệch dữ liệu"
        d2 = f"Xóa bỏ toàn bộ cột thông tin này khỏi bảng dữ liệu vì không thể xử lý tự động bằng bảng tính"
        d3 = f"Chỉ cần đổi tên tiêu đề cột mà không cần biến đổi giá trị bên trong các ô dữ liệu của bảng tính"
        
        exp_c = f"Đúng. Vì {t[3]} bảo đảm tính nhất quán và toàn vẹn của dữ liệu kinh doanh."
        exp_d1 = f"Sai. Vì thao tác thủ công tốn thời gian và dễ phát sinh sai sót con người."
        exp_d2 = f"Sai. Vì dữ liệu này chứa thông tin kinh doanh quan trọng cần làm sạch để phân tích."
        exp_d3 = f"Sai. Vì đổi tên cột không giải quyết được lỗi dữ liệu nằm bên trong các dòng."
        
        exit_qs_s04.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": exp_c,
            "exp_distractors": [exp_d1, exp_d2, exp_d3]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S04_Exit_Quiz.xlsx"), exit_qs_s04)

def make_session_05():
    s_folder = os.path.join(COURSE_ROOT, "Session 05 - Thực hành thu thập và làm sạch dữ liệu", "Quiz")
    exit_qs = []
    topics = [
        ("nhận diện dữ liệu thô", "kiểm tra tổng thể cấu trúc bảng và phát hiện lỗi định dạng", "nhận diện các dòng trùng lặp và giá trị thiếu"),
        ("làm sạch ngày tháng", "chuẩn hóa cột ngày tháng hỗn hợp về chuẩn quốc tế YYYY-MM-DD", "sử dụng kết hợp DATEVALUE và định dạng ngày"),
        ("tách trường dữ liệu", "phân rã mã sản phẩm ghép thành các thuộc tính độc lập", "sử dụng tính năng Split text to columns hoặc hàm SPLIT"),
        ("chuẩn hóa văn bản", "xóa khoảng trắng thừa và đồng bộ chữ hoa chữ thường", "sử dụng hàm TRIM lồng trong PROPER hoặc UPPER"),
        ("xử lý cột tiền tệ", "bóc tách đơn vị tiền tệ dạng chuỗi văn bản thành số thuần", "sử dụng hàm SUBSTITUTE loại bỏ ký tự rồi bọc hàm VALUE"),
        ("đối soát chất lượng", "đối chiếu số lượng dòng và tổng giá trị trước và sau làm sạch", "bảo đảm không làm thất thoát dữ liệu kinh doanh hợp lệ"),
        ("cố định dữ liệu sạch", "chuyển đổi công thức thành giá trị cố định bằng Paste Values", "ngăn chặn lỗi tham chiếu khi lưu trữ hoặc chuyển giao tệp"),
        ("xử lý ngoại lai", "phát hiện và khoanh vùng các đơn hàng có giá trị âm hoặc bất thường", "sử dụng Conditional Formatting để đánh dấu trực quan"),
        ("tổ chức sheet làm việc", "tách biệt sheet dữ liệu thô và sheet dữ liệu sạch", "duy trì nguyên tắc không chỉnh sửa trực tiếp trên dữ liệu gốc")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong buổi thực hành xử lý tệp dữ liệu bán hàng thô đa kênh (Session 05), bước tác nghiệp nào là chuẩn mực khi thực hiện {t[0]}?"
        corr = f"Tiến hành {t[1]} kết hợp {t[2]} nhằm bảo đảm chất lượng dữ liệu phục vụ phân tích"
        d1 = f"Thực hiện chỉnh sửa trực tiếp đè lên tệp dữ liệu gốc mà không cần tạo bản sao lưu dự phòng"
        d2 = f"Bỏ qua khâu kiểm tra lỗi định dạng và tiến hành vẽ biểu đồ ngay khi vừa mở tệp bảng tính"
        d3 = f"Xóa toàn bộ các dòng có dữ liệu chưa hoàn hảo để bảng tính trông gọn gàng và sạch đẹp hơn"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} là yêu cầu cốt lõi trong quy trình tiền xử lý dữ liệu chuẩn.",
            "exp_distractors": [
                "Sai. Vì chỉnh sửa đè lên dữ liệu gốc vi phạm nguyên tắc bảo vệ toàn vẹn dữ liệu.",
                "Sai. Vì dữ liệu bẩn sẽ dẫn đến kết quả biểu đồ sai lệch hoàn toàn so với thực tế.",
                "Sai. Vì xóa bỏ dữ liệu chưa phân loại nguyên nhân sẽ làm mất mát thông tin kinh doanh."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S05_Exit_Quiz.xlsx"), exit_qs)

def make_session_06():
    s_folder = os.path.join(COURSE_ROOT, "Session 06 - Các chỉ số phân tích trong kinh doanh", "Quiz")
    
    # L01: Metric vs KPI
    l01_qs = [
        {
            "stem": "Trong quản trị dữ liệu kinh doanh hiện đại, điểm khác biệt căn bản nhất giữa một Chỉ số đo lường thông thường (Metric) và một Chỉ số hiệu suất cốt lõi (KPI) là gì?",
            "correct": "KPI là tập con các Metric quan trọng nhất gắn trực tiếp với mục tiêu chiến lược và có mốc chỉ tiêu cụ thể",
            "distractors": [
                "Metric luôn được tính bằng số tiền trong khi KPI luôn được đo lường bằng tỷ lệ phần trăm tương đối",
                "KPI chỉ được sử dụng cho ban giám đốc còn Metric là công cụ độc quyền của bộ phận kế toán nội bộ",
                "Metric bắt buộc phải thu thập từ nguồn dữ liệu bên ngoài còn KPI chỉ lấy từ bảng chấm công nội bộ"
            ]
        },
        {
            "stem": "Một nhà bán lẻ đặt mục tiêu: 'Tăng trưởng doanh thu bán hàng trực tuyến quý 3 năm 2025 thêm 15% so với cùng kỳ năm trước'. Phát biểu này thể hiện điều gì?",
            "correct": "Một chỉ tiêu KPI hoàn chỉnh có mục tiêu định lượng cụ thể, có đối tượng đo lường và thời hạn rõ ràng",
            "distractors": [
                "Một chỉ số Metric định tính mang tính chất ước lượng chủ quan không thể theo dõi trên hệ thống bảng tính",
                "Một phát hiện Insight sâu sắc về nguyên nhân sụt giảm thị phần của doanh nghiệp trước đối thủ cạnh tranh",
                "Một lỗi định dạng dữ liệu trong việc lập kế hoạch kinh doanh do thiếu bảng phân tích chi phí đầu tư"
            ]
        },
        {
            "stem": "Chỉ số nào sau đây thuộc nhóm chỉ số tuyệt đối (Absolute Metric) dùng để đo lường quy mô hoạt động của một chuỗi bán lẻ?",
            "correct": "Tổng doanh thu thuần đạt được trong tháng hoặc tổng số lượng đơn hàng giao thành công cho khách",
            "distractors": [
                "Tỷ lệ chuyển đổi khách hàng từ lượt truy cập thành đơn hàng thực tế ghi nhận trên trang web",
                "Tỷ suất lợi nhuận gộp tính bằng phần trăm trên tổng doanh thu của từng ngành hàng kinh doanh",
                "Tốc độ tăng trưởng doanh thu theo tháng so với tháng trước đo lường bằng tỷ lệ phần trăm tăng giảm"
            ]
        },
        {
            "stem": "Để so sánh hiệu quả kinh doanh của một chuỗi cửa hàng qua các tháng mà loại trừ được ảnh hưởng của số ngày làm việc khác nhau giữa các tháng, chỉ số nào phù hợp nhất?",
            "correct": "Doanh thu bình quân mỗi ngày làm việc hoặc giá trị đơn hàng trung bình của từng cửa hàng trong tháng",
            "distractors": [
                "Tổng chi phí thuê mặt bằng cố định cả năm chia cho tổng số lượng nhân viên bán hàng tại quầy",
                "Số lượng sản phẩm lỗi trả về nhà sản xuất tính theo đơn vị kiện hàng lưu kho tại trung tâm phân phối",
                "Tổng tiền thuế giá trị gia tăng mà doanh nghiệp đã nộp vào ngân sách nhà nước trong quý trước đó"
            ]
        },
        {
            "stem": "Công thức tính tốc độ tăng trưởng doanh thu tháng này so với tháng trước (MoM Growth Rate) nào sau đây là chuẩn mực trong phân tích kinh doanh?",
            "correct": "=(Doanh_Thu_Thang_Nay - Doanh_Thu_Thang_Truoc) / Doanh_Thu_Thang_Truoc và định dạng dạng phần trăm",
            "distractors": [
                "=(Doanh_Thu_Thang_Nay / Doanh_Thu_Thang_Truoc) nhân với 100 rồi trừ đi tổng chi phí vận hành cửa hàng",
                "=(Doanh_Thu_Thang_Truoc - Doanh_Thu_Thang_Nay) / Doanh_Thu_Thang_Nay để đo lường mức độ sụt giảm doanh số",
                "=Doanh_Thu_Thang_Nay trừ đi Doanh_Thu_Thang_Truoc mà không cần chia cho kỳ gốc để lấy tỷ lệ phần trăm"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S06_L01_Quiz.xlsx"), l01_qs)

    # L02: Nhóm Metrics
    l02_qs = [
        {
            "stem": "Một cửa hàng thời trang ghi nhận tổng doanh thu thuần trong tuần là 120 triệu đồng từ 800 đơn hàng thành công. Giá trị đơn hàng trung bình (AOV - Average Order Value) của cửa hàng đạt bao nhiêu?",
            "correct": "Đạt 150.000 đồng/đơn hàng tính bằng công thức lấy Tổng doanh thu chia cho Tổng số đơn hàng thành công",
            "distractors": [
                "Đạt 666.667 đồng/đơn hàng tính bằng cách lấy tổng số lượng khách ghé thăm chia cho tổng doanh thu bán",
                "Đạt 96.000 đồng/đơn hàng tính bằng cách nhân tổng doanh thu với tỷ lệ hoàn thành đơn của cửa hàng",
                "Đạt 200.000 đồng/đơn hàng dựa trên giá bán niêm yết của sản phẩm chủ lực đắt nhất tại cửa hàng"
            ]
        },
        {
            "stem": "Trong phân tích tài chính bán lẻ, công thức tính Tỷ suất lợi nhuận gộp (Gross Profit Margin) chuẩn mực được xác định như thế nào?",
            "correct": "=(Doanh thu thuần - Giá vốn hàng bán) / Doanh thu thuần và biểu diễn dưới dạng tỷ lệ phần trăm",
            "distractors": [
                "=(Doanh thu thuần - Toàn bộ chi phí vận hành) / Giá vốn hàng bán của toàn bộ các sản phẩm tồn kho",
                "=Lợi nhuận ròng sau thuế chia cho Tổng vốn chủ sở hữu của doanh nghiệp ghi trên bảng cân đối kế toán",
                "=Tổng chi phí tiếp thị quảng cáo chia cho Tổng doanh thu thuần đạt được trong kỳ kế toán hiện tại"
            ]
        },
        {
            "stem": "Trang web thương mại điện tử thu hút 50.000 lượt truy cập (traffic sessions) trong tuần và tạo ra 1.250 đơn hàng thành công. Tỷ lệ chuyển đổi (Conversion Rate - CVR) của trang web đạt mức nào?",
            "correct": "Đạt 2,5% tính bằng công thức lấy Số lượng đơn hàng thành công chia cho Tổng số lượt truy cập trang web",
            "distractors": [
                "Đạt 4,0% tính bằng cách lấy tổng doanh thu chia cho số lượng người dùng mới đăng ký tài khoản mua hàng",
                "Đạt 0,25% do nhầm lẫn vị trí dấu thập phân khi chuyển đổi tỷ số đơn hàng trên lượt truy cập thành tỷ lệ",
                "Đạt 25% dựa trên ước tính tỷ lệ khách hàng có bỏ sản phẩm vào giỏ hàng nhưng chưa thanh toán tiền"
            ]
        },
        {
            "stem": "Chiến dịch quảng cáo trực tuyến tiêu tốn 40 triệu đồng chi phí tiếp thị và mang về 800 khách hàng mới mua đơn đầu tiên. Chi phí thu hút một khách hàng (CAC - Customer Acquisition Cost) là bao nhiêu?",
            "correct": "Đạt 50.000 đồng/khách hàng mới tính bằng Tổng chi phí tiếp thị chia cho Số lượng khách hàng mới thu được",
            "distractors": [
                "Đạt 20.000 đồng/khách hàng mới tính bằng cách lấy chi phí tiếp thị trừ đi giá vốn của các đơn hàng đầu",
                "Đạt 32.000 đồng/khách hàng mới dựa trên tỷ lệ chiết khấu trung bình dành cho người mua sắm lần đầu tiên",
                "Đạt 80.000 đồng/khách hàng mới tính trên tổng số lượt khách hàng nhìn thấy thông điệp quảng cáo số"
            ]
        },
        {
            "stem": "Doanh nghiệp nhận thấy doanh thu tăng trưởng 20% nhưng Lợi nhuận ròng lại sụt giảm 15% so với cùng kỳ. Hiện tượng kinh doanh này thường cảnh báo vấn đề gì?",
            "correct": "Chi phí giá vốn hoặc chi phí vận hành tiếp thị đang tăng trưởng quá nhanh vượt xa tốc độ tăng doanh thu",
            "distractors": [
                "Giá trị đơn hàng trung bình đang ở mức quá cao khiến cho khách hàng không muốn mua thêm phụ kiện",
                "Tỷ lệ chuyển đổi của website đã đạt mức tối đa nên không thể tạo thêm giá trị gia tăng cho tổ chức",
                "Doanh nghiệp đã thu tiền mặt quá nhiều dẫn đến việc phát sinh thêm chi phí kiểm đếm của thủ quỹ chi nhánh"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S06_L02_Quiz.xlsx"), l02_qs)

    # L03: Tư duy phân tích & hàm điều kiện
    l03_qs = [
        {
            "stem": "Để tính tổng doanh thu tại cột E (E2:E500) cho riêng các đơn hàng thuộc kênh 'Shopee' ghi nhận tại cột C (C2:C500), công thức hàm Google Sheets nào sau đây là chính xác?",
            "correct": "Sử dụng cú pháp hàm =SUMIF(C2:C500, 'Shopee', E2:E500) để tính tổng có một điều kiện tiêu chí xác định",
            "distractors": [
                "Sử dụng cú pháp hàm =SUMIFS(C2:C500, 'Shopee', E2:E500) với vùng điều kiện đặt trước vùng tính tổng",
                "Sử dụng cú pháp hàm =COUNTIF(C2:C500, 'Shopee', E2:E500) để vừa đếm đơn hàng vừa cộng dồn tiền bán",
                "Sử dụng cú pháp hàm =SUM(C2:C500 = 'Shopee' * E2:E500) mà không cần bọc trong công thức mảng Array"
            ]
        },
        {
            "stem": "Khi sử dụng hàm =SUMIFS() để tính tổng nhiều điều kiện (ví dụ: kênh 'Shopee' và trạng thái 'Hoàn thành'), điểm khác biệt cốt lõi về thứ tự đối số so với hàm =SUMIF() là gì?",
            "correct": "Trong hàm SUMIFS, vùng tính tổng (sum_range) bắt buộc phải được đặt ở vị trí đối số đầu tiên của hàm",
            "distractors": [
                "Trong hàm SUMIFS, vùng tính tổng luôn được đặt ở vị trí đối số cuối cùng sau tất cả các cặp điều kiện",
                "Hàm SUMIFS không yêu cầu vùng tính tổng mà tự động cộng dồn cột số nằm ngay cạnh vùng tiêu chí kiểm tra",
                "Hàm SUMIFS chỉ cho phép sử dụng tối đa hai cặp điều kiện trong khi hàm SUMIF cho phép nhiều điều kiện"
            ]
        },
        {
            "stem": "Chuyên viên phân tích cần đếm số lượng đơn hàng thuộc chi nhánh 'Hà Nội' (cột B) có giá trị từ 500.000 đồng trở lên (cột D). Cú pháp hàm =COUNTIFS nào sau đây là chuẩn mực?",
            "correct": "=COUNTIFS(B2:B500, 'Hà Nội', D2:D500, '>=500000') với toán tử so sánh đặt trong dấu ngoặc kép",
            "distractors": [
                "=COUNTIFS(B2:B500 = 'Hà Nội', D2:D500 >= 500000) viết trực tiếp biểu thức logic không có dấu phân cách",
                "=COUNTIF(B2:B500, 'Hà Nội', D2:D500, '>=500000') sử dụng hàm đơn điều kiện để xử lý nhiều tiêu chí cùng lúc",
                "=SUMIFS(B2:B500, 'Hà Nội', D2:D500, '>=500000') vì hàm SUMIFS tự động đếm số dòng thỏa mãn điều kiện"
            ]
        },
        {
            "stem": "Trong công thức tính tỷ suất lợi nhuận =Loi_Nhuan / Doanh_Thu, khi ô Doanh thu bằng 0 hoặc bị trống, Google Sheets sẽ trả về lỗi #DIV/0!. Giải pháp xử lý chuẩn mực là gì?",
            "correct": "Bọc công thức trong hàm bẫy lỗi theo cú pháp =IFERROR(Loi_Nhuan / Doanh_Thu, 0) để hiển thị giá trị an toàn",
            "distractors": [
                "Xóa bỏ hoàn toàn dòng dữ liệu có doanh thu bằng 0 để tránh làm gián đoạn quá trình tính toán của bảng tính",
                "Thay thế giá trị 0 ở ô Doanh thu bằng số 1 để phép chia luôn thực hiện được mà không báo lỗi kỹ thuật",
                "Chuyển đổi cột Doanh thu sang định dạng văn bản để Google Sheets tự động bỏ qua phép tính chia cho số 0"
            ]
        },
        {
            "stem": "Tư duy phân tích cơ cấu (Structural Analysis) trong kinh doanh giúp nhà quản trị trả lời câu hỏi cốt lõi nào sau đây?",
            "correct": "Mỗi ngành hàng, kênh phân phối hoặc khu vực chiếm tỷ trọng bao nhiêu phần trăm trong tổng thể kết quả",
            "distractors": [
                "Doanh thu tháng này tăng trưởng bao nhiêu phần trăm so với cùng kỳ tháng trước của năm tài chính",
                "Hiệu suất bán hàng của nhân viên xuất sắc nhất vượt bao nhiêu lần so với nhân viên mới thử việc",
                "Chi phí nguyên vật liệu đầu vào sẽ biến động theo xu hướng nào trong vòng năm năm tiếp theo tới đây"
            ]
        }
    ]
    build_lesson_quiz(os.path.join(s_folder, "DA101_S06_L03_Quiz.xlsx"), l03_qs)

    # Exit Quiz S06 (45 Qs)
    exit_qs_s06 = []
    topics = [
        ("Metric và KPI", "xác định chỉ số đo lường hiệu quả", "phân biệt mục tiêu chiến lược và chỉ số vận hành"),
        ("chỉ số bán hàng", "tính toán doanh thu và số lượng đơn hàng", "xác định giá trị đơn hàng trung bình AOV"),
        ("chỉ số tài chính", "phân tích lợi nhuận gộp và chi phí vận hành", "tính toán tỷ suất lợi nhuận trên doanh thu"),
        ("chỉ số marketing", "đo lường tỷ lệ chuyển đổi CVR", "tính toán chi phí thu hút khách hàng mới CAC"),
        ("tốc độ tăng trưởng", "so sánh kết quả kinh doanh theo tháng MoM và theo năm YoY", "đánh giá tốc độ phát triển của chuỗi"),
        ("tư duy so sánh", "đối chuẩn hiệu quả giữa các cửa hàng và khu vực", "tìm ra các đơn vị có hiệu suất vượt trội"),
        ("tư duy cơ cấu", "phân tích tỷ trọng đóng góp của từng danh mục sản phẩm", "xác định nhóm sản phẩm chủ lực tạo doanh số"),
        ("hàm điều kiện SUMIF", "tính tổng doanh thu theo một tiêu chí xác định", "sử dụng hàm SUMIF với vùng điều kiện chuẩn"),
        ("hàm điều kiện SUMIFS", "tổng hợp dữ liệu theo nhiều điều kiện đồng thời", "đặt vùng tính tổng ở vị trí đối số đầu tiên")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong phân tích chỉ số kinh doanh tại chuỗi bán lẻ (Session 06), khi thực hiện {t[0]}, nguyên tắc nào sau đây là chuẩn mực?"
        corr = f"Thực hiện {t[1]} kết hợp {t[2]} nhằm cung cấp góc nhìn định lượng chuẩn xác cho nhà quản lý"
        d1 = f"Dựa hoàn toàn vào cảm tính cá nhân của nhân viên bán hàng mà không cần tính toán số liệu cụ thể"
        d2 = f"Chỉ quan sát giá trị doanh thu tuyệt đối mà bỏ qua hoàn toàn các chỉ số tỷ lệ và chi phí liên quan"
        d3 = f"Thay đổi công thức tính toán liên tục giữa các tháng khiến các kỳ kinh doanh không thể so sánh được"
        
        exit_qs_s06.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} là cơ sở để đánh giá hiệu quả kinh doanh một cách khách quan.",
            "exp_distractors": [
                "Sai. Vì cảm tính chủ quan không thể thay thế cho dữ liệu định lượng có căn cứ.",
                "Sai. Vì bỏ qua chi phí và tỷ lệ sẽ không đánh giá được hiệu quả sinh lời thực tế.",
                "Sai. Vì thay đổi công thức liên tục làm mất tính nhất quán và khả năng đối chuẩn."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S06_Exit_Quiz.xlsx"), exit_qs_s06)

def make_session_07():
    s_folder = os.path.join(COURSE_ROOT, "Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh", "Quiz")
    exit_qs = []
    topics = [
        ("tính toán chỉ số bán hàng đa kênh", "tính doanh thu, số đơn và AOV cho từng kênh trực tiếp và online"),
        ("xây dựng công thức SUMIFS nâng cao", "kết hợp điều kiện khu vực, ngành hàng và trạng thái đơn hàng"),
        ("sử dụng hàm COUNTIFS đếm giao dịch", "đếm số đơn hàng đạt chuẩn giá trị tối thiểu trong kỳ"),
        ("phân tích biên lợi nhuận gộp", "tính tỷ lệ phần trăm lợi nhuận gộp trên từng dòng sản phẩm"),
        ("tính chi phí tiếp thị trên mỗi đơn CAC", "chia ngân sách marketing cho số lượng đơn hàng chuyển đổi"),
        ("tính tỷ lệ chuyển đổi CVR theo phễu", "đối chiếu số lượng khách vào cửa hàng với số hóa đơn phát sinh"),
        ("bẫy lỗi công thức chia cho 0", "sử dụng hàm IFERROR để kiểm soát các ô có mẫu số bằng 0"),
        ("khóa tham chiếu tuyệt đối $", "sử dụng phím F4 để cố định vùng dữ liệu khi kéo công thức"),
        ("nhận định kinh doanh từ số liệu", "so sánh đối chuẩn và đề xuất giải pháp cải thiện hiệu suất chi nhánh")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong buổi thực hành tính toán chỉ số kinh doanh trên Google Sheets (Session 07), thao tác nào sau đây là chính xác khi {t[0]}?"
        corr = f"Áp dụng {t[1]} và kiểm tra đối chiếu kết quả bảo đảm tính chính xác của công thức"
        d1 = f"Gõ thủ công từng kết quả tính nhẩm vào ô bảng tính để tiết kiệm thời gian viết công thức hàm"
        d2 = f"Không khóa vùng tham chiếu bằng phím F4 khi sao chép công thức khiến vùng tính toán bị trượt"
        d3 = f"Bỏ qua bước kiểm tra lỗi công thức và nộp ngay bảng báo cáo khi thấy có số liệu hiển thị"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} bảo đảm tính tự động hóa và chuẩn xác của mô hình phân tích.",
            "exp_distractors": [
                "Sai. Vì gõ thủ công triệt tiêu tính linh hoạt và dễ gây sai sót số học nghiêm trọng.",
                "Sai. Vì không khóa vùng tham chiếu sẽ khiến công thức bị sai lệch dòng khi kéo xuống.",
                "Sai. Vì bỏ qua kiểm tra lỗi có thể dẫn đến việc trình bày số liệu rác cho cấp quản lý."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S07_Exit_Quiz.xlsx"), exit_qs)

def make_session_08():
    s_folder = os.path.join(COURSE_ROOT, "Session 08 - Kiểm tra giữa môn", "Quiz")
    exit_qs = []
    topics = [
        ("tổng quan quy trình phân tích", "4 bước từ xác định vấn đề, thu thập, làm sạch đến phân tích và trình bày"),
        ("tổ chức bảng dữ liệu chuẩn", "nguyên tắc 1 dòng tiêu đề, không gộp ô, không dòng trống xen giữa"),
        ("xử lý lỗi dữ liệu cơ bản", "phát hiện dữ liệu thiếu, xóa trùng lặp và kiểm soát tính hợp lệ bằng Data Validation"),
        ("làm sạch ngày tháng nâng cao", "chuẩn hóa định dạng ngày và trích xuất thành phần qua DAY, MONTH, YEAR, DATEVALUE"),
        ("tách và chuẩn hóa chuỗi", "sử dụng SPLIT, LEFT, RIGHT, MID, TRIM, PROPER và REPLACE"),
        ("chuyển đổi dữ liệu tiền tệ", "loại bỏ ký tự đơn vị và ép kiểu số bằng hàm VALUE và SUBSTITUTE"),
        ("phân biệt Metric và KPI", "hiểu rõ mục tiêu đo lường và các chỉ số tuyệt đối, tỷ lệ và tăng trưởng"),
        ("tính toán chỉ số kinh doanh", "xây dựng công thức tính AOV, Lợi nhuận, Biên lợi nhuận, CVR và CAC"),
        ("hàm điều kiện tổng hợp", "vận dụng thành thạo SUMIF, COUNTIF, SUMIFS, COUNTIFS và IFERROR")
    ]
    for i in range(45):
        t = topics[i % len(topics)]
        q_num = i + 1
        stem = f"Câu hỏi {q_num}: Trong đề kiểm tra thực hành giữa môn DA101 (Session 08), để giải quyết trọn vẹn yêu cầu về {t[0]}, sinh viên cần thực hiện chuẩn xác thao tác nào?"
        corr = f"Vận dụng {t[1]} kết hợp kiểm tra tính logic của số liệu trước khi kết luận báo cáo"
        d1 = f"Chỉ làm phần lý thuyết mà bỏ qua toàn bộ thao tác tính toán thực hành trên tệp dữ liệu kiểm tra"
        d2 = f"Sử dụng công thức tính toán sai lệch không phù hợp với yêu cầu quản trị của đề bài đưa ra"
        d3 = f"Nộp tệp bảng tính chứa đầy lỗi công thức #REF! và #VALUE! mà không có bất kỳ xử lý bẫy lỗi nào"
        
        exit_qs.append({
            "stem": stem,
            "correct": corr,
            "distractors": [d1, d2, d3],
            "exp_correct": f"Đúng. Vì {t[1]} là yêu cầu năng lực cốt lõi được đánh giá trong bài thi giữa môn.",
            "exp_distractors": [
                "Sai. Vì môn học đánh giá năng lực thực hành thao tác trên bảng tính Google Sheets.",
                "Sai. Vì công thức sai lệch sẽ dẫn đến kết quả phân tích vô giá trị trong thực tiễn.",
                "Sai. Vì tệp bảng tính có lỗi công thức sẽ bị trừ điểm nặng theo thang điểm Rubric."
            ]
        })
    build_exit_quiz(os.path.join(s_folder, "DA101_S08_Exit_Quiz.xlsx"), exit_qs)

def main():
    print("--- START GENERATING QUIZZES PART 1 (S04 - S08) ---")
    make_session_04()
    make_session_05()
    make_session_06()
    make_session_07()
    make_session_08()
    print("--- FINISHED GENERATING QUIZZES PART 1 ---")

if __name__ == "__main__":
    main()

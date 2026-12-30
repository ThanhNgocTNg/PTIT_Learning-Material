# -*- coding: utf-8 -*-
"""
generate_data_s05.py
Authoring full 45 questions for Session 05 Exit Quiz (Biti's Hunter data cleaning project).
Strict adherence to:
- 18 diff 10, 15 diff 11, 12 diff 6
- max(lens)/min(lens) <= 1.25
- 180 unique options, no distractor cloning
- Distinct explanations starting with "Đúng. Vì " and "Sai. Vì "
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import sys
import os
import pprint

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da101"))
from quiz_engine import validate_item, build_exit_quiz

questions = [
    # ==================== 18 CÂU VẬN DỤNG (difficulty = 10) ====================
    (
        10,
        "Khi làm sạch tệp dữ liệu bán hàng Quý 1/2025 của Biti's Hunter trên Google Sheets, thao tác nào giúp loại bỏ các dòng bị ghi nhận trùng lặp hoàn toàn theo mã đơn hàng `Order_ID`?",
        [
            "Chọn toàn bộ bảng dữ liệu, vào menu Data chọn Data cleanup rồi chọn Remove duplicates và tích chọn duy nhất cột Order_ID",
            "Dùng chuột bôi đen toàn bộ các ô bị trùng lặp rồi bấm phím Delete trên bàn phím để xóa sạch dữ liệu của các dòng đó",
            "Sắp xếp bảng dữ liệu theo thứ tự ngày tháng rồi xóa thủ công toàn bộ các dòng chẵn xuất hiện trong toàn bộ bảng tính",
            "Tô màu nền đỏ cảnh báo cho toàn bộ cột Order_ID rồi ẩn các dòng có màu đỏ khỏi tầm nhìn của người xem bảng tính"
        ],
        [
            "Đúng. Vì tính năng Data cleanup -> Remove duplicates cho phép chỉ định cột khóa chính (Order_ID) để giữ lại 1 bản ghi duy nhất và xóa bỏ các bản ghi lặp lại.",
            "Sai. Vì phím Delete chỉ xóa nội dung ô thành ô trống chứ không xóa bỏ cấu trúc dòng, để lại các dòng rỗng nguy hiểm.",
            "Sai. Vì xóa máy móc các dòng chẵn sẽ phá hủy dữ liệu hợp lệ và không giải quyết được bản chất trùng lặp theo mã đơn.",
            "Sai. Vì ẩn dòng chỉ là giải pháp che giấu hiển thị tạm thời, các bản ghi trùng lặp vẫn tồn tại và làm sai lệch phép tính tổng."
        ]
    ),
    (
        10,
        "Cột `Customer_Name` trong tệp xuất thô của Biti's Hunter bị dính khoảng trắng thừa ở cả đầu chuỗi, cuối chuỗi và giữa các từ. Hàm nào giải quyết triệt để lỗi này?",
        [
            "Sử dụng hàm =TRIM(A2) để tự động cắt bỏ khoảng trắng ở đầu, cuối và chuẩn hóa khoảng trắng giữa các từ về đúng một dấu cách",
            "Sử dụng hàm =CLEAN(A2) để xóa bỏ toàn bộ dấu cách và ghép các từ trong tên khách hàng thành một khối chữ viết liền nhau",
            "Sử dụng hàm =SUBSTITUTE(A2, \" \", \"\") để xóa sạch toàn bộ mọi khoảng cách nhằm giúp tên khách hàng hiển thị thật gọn gàng",
            "Sử dụng hàm =EXACT(A2, \" \") để tự động dò tìm và hoán đổi các khoảng trắng thừa thành các dấu gạch dưới ngăn cách tên"
        ],
        [
            "Đúng. Vì hàm TRIM chuẩn hóa chuỗi văn bản bằng cách loại bỏ khoảng trắng dư thừa ở hai đầu và rút gọn khoảng trắng liên tiếp giữa các từ về đúng một dấu cách chuẩn.",
            "Sai. Vì hàm CLEAN dùng để xóa các ký tự không in được (non-printable characters ASCII 0–31), không có chức năng chuẩn hóa khoảng trắng thông thường.",
            "Sai. Vì xóa toàn bộ khoảng trắng sẽ làm dính liền họ và tên (ví dụ: 'NguyenVanAn'), làm hỏng hoàn toàn định dạng văn bản.",
            "Sai. Vì hàm EXACT dùng để so sánh sự trùng khớp phân biệt hoa thường giữa hai chuỗi, không phải hàm chỉnh sửa văn bản."
        ]
    ),
    (
        10,
        "Để chuyển đổi tên khách hàng Biti's Hunter từ dạng gõ tùy tiện (`nguyễn văn an` hoặc `NGUYỄN VĂN AN`) về dạng viết hoa chữ cái đầu mỗi từ chuẩn mực, bạn dùng công thức nào?",
        [
            "Sử dụng công thức =PROPER(TRIM(A2)) để vừa làm sạch khoảng trắng thừa vừa tự động viết hoa chữ cái đầu tiên của từng từ",
            "Sử dụng công thức =UPPER(TRIM(A2)) để biến đổi toàn bộ các chữ cái trong tên khách hàng thành dạng chữ in hoa hoàn toàn",
            "Sử dụng công thức =LOWER(TRIM(A2)) để chuyển đổi toàn bộ các chữ cái trong tên khách hàng về dạng chữ viết thường đồng nhất",
            "Sử dụng công thức =CAPITALIZE(A2) để hệ thống bảng tính tự động nhận diện danh từ riêng và định dạng lại phông chữ hiển thị"
        ],
        [
            "Đúng. Vì hàm PROPER viết hoa ký tự đầu của mỗi từ và viết thường các ký tự còn lại, kết hợp TRIM tạo thành chuẩn xử lý họ tên chuyên nghiệp.",
            "Sai. Vì hàm UPPER viết hoa toàn bộ ký tự, phù hợp cho mã SKU hoặc mã đơn hơn là tên người.",
            "Sai. Vì hàm LOWER chuyển toàn bộ thành chữ thường, không đúng chuẩn mực hiển thị họ tên tiếng Việt.",
            "Sai. Vì Google Sheets không có hàm nào tên là CAPITALIZE."
        ]
    ),
    (
        10,
        "Mã sản phẩm Biti's Hunter đang bị gõ lẫn lộn chữ hoa và chữ thường (`dsm074700`, `Dsm074700`). Bạn cần đồng bộ toàn bộ về chữ in hoa để khớp với bảng mã SKU gốc, công thức nào đúng?",
        [
            "Sử dụng công thức =UPPER(TRIM(B2)) để loại bỏ khoảng trắng vô tình có và chuyển toàn bộ chuỗi ký tự thành chữ in hoa chuẩn",
            "Sử dụng công thức =PROPER(B2) để chỉ viết hoa ký tự đầu tiên và giữ nguyên các chữ cái phía sau ở dạng chữ viết thường",
            "Sử dụng công thức =EXACT(B2, UPPER(B2)) để chuyển đổi mã sản phẩm sang định dạng chữ in hoa một cách trực tiếp trên ô",
            "Sử dụng công thức =TEXT(B2, \"AAAAAA\") để định dạng lại mã sản phẩm thành chuỗi chữ cái in hoa cố định sáu ký tự liên tiếp"
        ],
        [
            "Đúng. Vì UPPER chuyển toàn bộ ký tự trong chuỗi thành chữ in hoa, kết hợp TRIM đảm bảo mã SKU chuẩn xác tuyệt đối khi làm khóa tra cứu VLOOKUP/XLOOKUP.",
            "Sai. Vì PROPER sẽ tạo ra 'Dsm074700', chỉ viết hoa chữ cái đầu và viết thường các chữ sau, không đúng chuẩn mã SKU kỹ thuật.",
            "Sai. Vì EXACT trả về kết quả logic TRUE/FALSE để so sánh chuỗi, không biến đổi được giá trị chuỗi.",
            "Sai. Vì định dạng 'AAAAAA' trong hàm TEXT không dùng để viết hoa chuỗi ký tự văn bản."
        ]
    ),
    (
        10,
        "Cột `SKU_Combo` chứa mã dạng `HUNTER-BLACK-42` (Dòng sản phẩm - Màu sắc - Kích cỡ). Cách nào nhanh và chuẩn nhất trên Google Sheets để phân rã chuỗi này thành 3 cột độc lập?",
        [
            "Chọn cột dữ liệu, vào Data chọn Split text to columns, chọn Separator là Custom rồi nhập dấu gạch ngang (-) vào ô tùy chọn",
            "Dùng công cụ Find and Replace để tìm kiếm toàn bộ dấu gạch ngang (-) và thay thế bằng dấu cách trắng rồi để nguyên một cột",
            "Gõ tay lại toàn bộ giá trị của từng thuộc tính sang 3 cột mới bên cạnh cho toàn bộ hàng trăm bản ghi của bảng dữ liệu xuất thô",
            "Chèn thêm 3 cột rỗng rồi dùng chuột kéo sao chép nguyên vẹn nội dung của cột SKU_Combo ban đầu sang cả 3 cột vừa tạo mới"
        ],
        [
            "Đúng. Vì công cụ Split text to columns (hoặc hàm SPLIT) với ký tự phân tách tùy biến '-' sẽ tự động tách chuỗi thành 3 cột riêng biệt theo đúng cấu trúc dữ liệu.",
            "Sai. Vì thay bằng dấu cách chỉ biến đổi văn bản bên trong 1 ô, không tách được thành các trường dữ liệu độc lập.",
            "Sai. Vì nhập thủ công cực kỳ chậm, tốn công sức và dễ mắc lỗi gõ sai nghiêm trọng.",
            "Sai. Vì kéo sao chép chỉ nhân bản nguyên chuỗi cũ sang 3 cột chứ không phân rã được từng thành phần thuộc tính."
        ]
    ),
    (
        10,
        "Dữ liệu ngày đặt hàng của Biti's Hunter bị lưu dưới dạng chuỗi văn bản (`'15/01/2025'`) khiến không thể sắp xếp theo trình tự thời gian. Hàm nào giúp chuyển đổi chuỗi này về số sê-ri ngày chuẩn?",
        [
            "Sử dụng hàm =DATEVALUE(C2) kết hợp định dạng ô thành Date (Format -> Number -> Date) để nhận diện số sê-ri ngày chuẩn",
            "Sử dụng hàm =TIMEVALUE(C2) để chuyển đổi ngày tháng thành thời gian tính theo giờ, phút và giây chuẩn mực quốc tế",
            "Sử dụng hàm =DAY(C2) & \"/\" & MONTH(C2) & \"/\" & YEAR(C2) để ghép lại chuỗi ký tự ngày tháng theo định dạng mong muốn",
            "Sử dụng hàm =VALUE(C2) mà không cần quan tâm đến định dạng phân cách ngày tháng được thiết lập trên trang tính"
        ],
        [
            "Đúng. Vì DATEVALUE nhận diện chuỗi ngày tháng hợp lệ và chuyển thành số sê-ri ngày trong hệ thống, sau đó chỉ cần chọn Format -> Date để hiển thị đẹp mắt.",
            "Sai. Vì TIMEVALUE dùng để trích xuất phần thập phân đại diện cho thời gian trong ngày (giờ:phút:giây), không áp dụng cho ngày tháng.",
            "Sai. Vì các hàm DAY, MONTH, YEAR sẽ báo lỗi #VALUE! nếu ô nguồn ban đầu không phải là ngày hợp lệ.",
            "Sai. Vì VALUE thường thất bại hoặc gây lỗi #VALUE! khi chuỗi chứa dấu gạch chéo ngày tháng nếu không cấu hình Locale tương thích."
        ]
    ),
    (
        10,
        "Cột `Total_Amount` trong tệp xuất thô của Biti's Hunter bị xuất dạng văn bản kèm chữ `đ` và dấu chấm (`'950.000 đ'`). Quy trình công thức nào chuyển đổi giá trị này thành số thuần?",
        [
            "Dùng công thức =VALUE(SUBSTITUTE(SUBSTITUTE(D2, \" đ\", \"\"), \".\", \"\")) để loại bỏ ký hiệu đơn vị và dấu chấm phân cách",
            "Dùng công thức =NUMBERVALUE(D2) trực tiếp mà không cần loại bỏ ký tự chữ đ hay các khoảng trắng nằm ở phần đuôi của chuỗi",
            "Dùng công thức =INT(D2) để hệ thống bảng tính tự động cắt bỏ phần chữ cái và làm tròn giá trị tiền tệ xuống số nguyên gần nhất",
            "Dùng công thức =TEXT(D2, \"#,##0\") để chuyển đổi chuỗi văn bản thành số tiền tệ hiển thị trên trang tính của Google Sheets"
        ],
        [
            "Đúng. Vì lồng hai hàm SUBSTITUTE giúp loại bỏ sạch chữ ' đ' và dấu chấm ngăn cách hàng nghìn, sau đó bọc hàm VALUE sẽ chuyển chuỗi số sạch thành giá trị định lượng tính toán được.",
            "Sai. Vì NUMBERVALUE sẽ báo lỗi #VALUE! nếu chuỗi chứa chữ cái 'đ' không thuộc quy ước định dạng số.",
            "Sai. Vì hàm INT yêu cầu đối số đầu vào phải là giá trị số, nếu truyền vào chuỗi chứa chữ cái sẽ lập tức báo lỗi #VALUE!.",
            "Sai. Vì hàm TEXT chuyển đổi số thành chuỗi văn bản chứ không phải chuyển chuỗi thành số."
        ]
    ),
    (
        10,
        "Cột `Customer_Contact` chứa chuỗi `Nguyễn An - 0988123456 - Hà Nội`. Bạn muốn dùng hàm trích xuất riêng số điện thoại dài 10 chữ số nằm ở giữa, giải pháp nào chính xác?",
        [
            "Sử dụng hàm =MID(E2, FIND(\"0\", E2), 10) để định vị chữ số 0 đầu tiên của số điện thoại và trích xuất đúng 10 ký tự liên tiếp",
            "Sử dụng hàm =LEFT(E2, 10) để cắt lấy 10 ký tự đầu tiên nằm ở phía bên trái của chuỗi thông tin liên hệ khách hàng",
            "Sử dụng hàm =RIGHT(E2, 10) để cắt lấy 10 ký tự cuối cùng nằm ở phía bên phải của chuỗi thông tin liên hệ khách hàng",
            "Sử dụng hàm =SPLIT(E2, \"-\") rồi xóa bỏ thủ công hai cột họ tên và địa chỉ ở hai bên để giữ lại cột số điện thoại ở giữa"
        ],
        [
            "Đúng. Vì số điện thoại Việt Nam bắt đầu bằng '0' và có độ dài 10 ký tự, kết hợp FIND('0', E2) tìm vị trí bắt đầu và MID trích xuất 10 ký tự là giải pháp gọn gàng, tự động.",
            "Sai. Vì LEFT(E2, 10) sẽ cắt phải phần họ tên khách hàng chứ không phải số điện thoại ở giữa.",
            "Sai. Vì RIGHT(E2, 10) sẽ cắt phải phần địa chỉ 'Hà Nội' ở cuối chuỗi.",
            "Sai. Vì xóa thủ công hai cột tạo ra thao tác thừa và phá vỡ tính tự động hóa của trang tính."
        ]
    ),
    (
        10,
        "Sau khi áp dụng hàng loạt công thức làm sạch trên tab `02_Clean_Data`, bước bắt buộc nào cần thực hiện trước khi khóa sổ dữ liệu hoặc chuyển giao tệp cho người khác?",
        [
            "Chọn toàn bộ vùng dữ liệu công thức, bấm Copy rồi chọn Paste special -> Values only để chuyển công thức thành giá trị tĩnh",
            "Đổi màu nền của toàn bộ bảng tính sang màu xám đậm và khóa màn hình máy tính lại trước khi gửi tệp qua thư điện tử",
            "Xóa bỏ vĩnh viễn tab chứa dữ liệu thô ban đầu 01_Raw_Data để giảm bớt dung lượng lưu trữ của tệp bảng tính Google Sheets",
            "Nhân đôi toàn bộ các giá trị số tiền trong bảng để tạo khoản dự phòng hao hụt dữ liệu trong quá trình truyền tải tệp tin"
        ],
        [
            "Đúng. Vì Paste special -> Values only giúp cố định dữ liệu thành giá trị thuần túy, tránh rủi ro phát sinh lỗi #REF! hoặc công thức tự tính toán lại khi dữ liệu nguồn thay đổi.",
            "Sai. Vì đổi màu nền không có tác dụng bảo vệ tính toàn vẹn của cấu trúc dữ liệu và công thức.",
            "Sai. Vì xóa tab dữ liệu thô vi phạm nghiêm trọng nguyên tắc bảo toàn dữ liệu gốc, làm mất khả năng đối soát nguồn.",
            "Sai. Vì nhân đôi giá trị số tiền là hành vi bóp méo dữ liệu kinh doanh nghiêm trọng."
        ]
    ),
    (
        10,
        "Để đối soát nhanh xem quá trình làm sạch có làm thất thoát dòng dữ liệu nào ngoài ý muốn hay không, hàm nào được dùng để đếm số lượng bản ghi trên hai tab?",
        [
            "Sử dụng hàm =COUNTA(A2:A) ở cả hai tab để so sánh tổng số dòng chứa dữ liệu thực tế trước và sau khi làm sạch",
            "Sử dụng hàm =COUNT(A2:A) để đếm số dòng chứa mã đơn hàng có chứa cả chữ cái và số trên bảng dữ liệu thô ban đầu",
            "Sử dụng hàm =SUM(A2:A) để cộng dồn toàn bộ các mã đơn hàng lại với nhau thành một con số tổng duy nhất để đối chiếu",
            "Sử dụng hàm =COUNTBLANK(A2:A) rồi kết luận bảng dữ liệu nào có nhiều ô trống hơn thì bảng đó có chất lượng tốt hơn"
        ],
        [
            "Đúng. Vì COUNTA đếm tất cả các ô không rỗng (chứa văn bản, số, ngày tháng), giúp xác định chính xác số lượng bản ghi có mặt trên từng tab để đối chiếu chênh lệch.",
            "Sai. Vì hàm COUNT chỉ đếm các ô chứa giá trị số thuần túy; nếu cột Order_ID chứa chữ cái (như 'HD001') thì COUNT sẽ trả về 0.",
            "Sai. Vì mã đơn hàng không phải là số tiền để cộng dồn bằng hàm SUM.",
            "Sai. Vì nhiều ô trống chứng tỏ dữ liệu bị khuyết thiếu nghiêm trọng, không thể kết luận chất lượng tốt hơn."
        ]
    ),
    (
        10,
        "Trên bảng dữ liệu xuất thô của Biti's Hunter, cột `Order_Note` có nhiều ô bị để trống. Thao tác xử lý nào chuẩn mực nhất để bảng dữ liệu đạt chuẩn hoàn thiện (No Blank Cells)?",
        [
            "Sử dụng công thức =IF(ISBLANK(F2), \"Không có ghi chú\", TRIM(F2)) để điền nhãn mặc định minh bạch cho các ô bị thiếu",
            "Xóa bỏ hoàn toàn toàn bộ những dòng đơn hàng có ô ghi chú bị để trống ra khỏi bảng dữ liệu kinh doanh của doanh nghiệp",
            "Gõ ngẫu nhiên tên một chi nhánh cửa hàng vào các ô trống để bảng tính trông đầy đặn và không còn khoảng trống nào",
            "Để nguyên toàn bộ các ô trống và tô màu vàng dạ quang vào từng ô trống để cấp quản lý tự vào điền tay khi rảnh rỗi"
        ],
        [
            "Đúng. Vì điền giá trị mặc định có nghĩa như 'Không có ghi chú' giúp chuẩn hóa dữ liệu, loại bỏ ô trống mà không làm mất bản ghi đơn hàng hợp lệ.",
            "Sai. Vì việc khách hàng không để lại ghi chú là hoàn toàn bình thường, xóa đơn hàng này sẽ làm mất mát doanh thu thực tế.",
            "Sai. Vì tự ý bịa đặt tên chi nhánh vi phạm nghiêm trọng tính trung thực của dữ liệu phân tích.",
            "Sai. Vì tô màu thủ công không giải quyết được vấn đề xử lý dữ liệu và gây rối mắt người xem."
        ]
    ),
    (
        10,
        "Để ngăn chặn nhân viên nhập liệu tiếp tục gõ sai trạng thái đơn hàng của Biti's Hunter trong tương lai, bạn nên thiết lập tính năng nào trên cột `Status`?",
        [
            "Thiết lập Data validation với tiêu chí List of items gồm các giá trị chuẩn: Hoàn thành, Đã hủy, Hoàn trả và từ chối nhập sai",
            "Bật chế độ Conditional formatting để mỗi khi gõ sai trạng thái thì toàn bộ màn hình bảng tính sẽ tự động tắt phụt",
            "Khóa hoàn toàn quyền truy cập internet của nhân viên nhập liệu để bắt buộc họ phải viết tay thông tin đơn hàng ra sổ giấy",
            "Chèn một biểu đồ hình tròn khổng lồ che kín cột Status để không ai có thể nhìn thấy hoặc chỉnh sửa các ô trạng thái đó"
        ],
        [
            "Đúng. Vì Data validation (Xác thực dữ liệu) tạo danh sách thả xuống giới hạn người dùng chỉ được chọn các giá trị chuẩn mực, chặn đứng lỗi chính tả ngay từ đầu nguồn.",
            "Sai. Vì Conditional formatting chỉ thay đổi định dạng màu sắc hiển thị, không thể ngăn chặn hành động gõ sai giá trị.",
            "Sai. Vì cắt mạng internet là giải pháp cực đoan, phi lý và không liên quan đến kỹ thuật quản trị dữ liệu trên bảng tính.",
            "Sai. Vì che biểu đồ lên dữ liệu làm hỏng giao diện làm việc và gây cản trở hoàn toàn quy trình vận hành."
        ]
    ),
    (
        10,
        "Khi kiểm tra cột `Quantity` (Số lượng mua) trong tệp đơn hàng Biti's Hunter, công cụ nào giúp khoanh vùng tức thì các đơn hàng có số lượng âm hoặc bằng 0 bất thường?",
        [
            "Sử dụng Conditional formatting với quy tắc 'Less than or equal to 0' và áp dụng định dạng tô màu đỏ nhạt cho các ô vi phạm",
            "Sử dụng hàm =DELETE(Quantity <= 0) để tự động xóa sạch các ô có số lượng bất thường khỏi bảng dữ liệu kinh doanh",
            "Sử dụng tính năng Print Preview để phóng to trang tính lên 500% rồi dò bằng mắt thường từng con số trên trang in",
            "Đổi màu chữ của toàn bộ bảng tính sang màu trắng tàng hình để không ai nhìn thấy các số lượng bị âm trên báo cáo"
        ],
        [
            "Đúng. Vì Conditional formatting giúp làm nổi bật trực quan các ngoại lệ dữ liệu (giá trị <= 0) để chuyên viên phát hiện và xử lý ngay lập tức.",
            "Sai. Vì Google Sheets không có hàm nào tên là DELETE.",
            "Sai. Vì dò bằng mắt thường trên hàng nghìn dòng rất chậm, mệt mỏi và dễ bỏ sót lỗi.",
            "Sai. Vì đổi màu chữ trắng để che giấu số âm là hành vi gian lận số liệu, phá vỡ tính chính xác của phân tích."
        ]
    ),
    (
        10,
        "Cột `Province` xuất hiện các biến thể: `HN`, `Hà nội`, `TP. Hà Nội`, `Hà Nội `. Cách chuẩn hóa đồng bộ nào nhanh chóng và khoa học nhất trên trang tính?",
        [
            "Lập bảng tra cứu ánh xạ biến thể sang chuẩn 'Hà Nội' rồi dùng XLOOKUP, hoặc kết hợp Trim với tính năng Find & Replace có chọn lọc",
            "Xóa bỏ hoàn toàn cột Province và không theo dõi dữ liệu địa lý bán hàng của Biti's Hunter theo từng tỉnh thành nữa",
            "Gõ tay lại toàn bộ các ô có chữ HN thành Hà Nội bằng cách bấm đúp chuột vào từng dòng suốt toàn bộ tệp dữ liệu thô",
            "Tự động gán toàn bộ các đơn hàng có biến thể bất thường sang tỉnh Cà Mau để bảng tính đạt tính đồng nhất nhanh nhất"
        ],
        [
            "Đúng. Vì xây dựng bảng tra cứu ánh xạ (Lookup Mapping Table) kết hợp XLOOKUP hoặc Find & Replace có kiểm soát là phương pháp chuẩn hóa dữ liệu phân loại có tính hệ thống cao.",
            "Sai. Vì xóa cột địa lý làm mất hoàn toàn khả năng phân tích doanh thu theo vùng miền của doanh nghiệp.",
            "Sai. Vì gõ tay từng ô rất tốn thời gian và dễ tiếp tục phát sinh lỗi chính tả mới.",
            "Sai. Vì gán bừa sang tỉnh khác làm sai lệch nghiêm trọng báo cáo phân bố thị trường."
        ]
    ),
    (
        10,
        "Khi sao chép dữ liệu từ trang web quản trị của Biti's Hunter dán vào Google Sheets, hàm TRIM thông thường đôi khi không xóa được khoảng trắng ở cuối. Nguyên nhân và giải pháp là gì?",
        [
            "Do khoảng trắng là mã Non-breaking space (CHAR 160); cần dùng =SUBSTITUTE(A2, CHAR(160), \" \") trước khi bọc hàm TRIM",
            "Do chuột máy tính bị liệt nút cuộn nên phần mềm bảng tính không nhận diện được lệnh cắt bỏ khoảng trắng của hàm TRIM",
            "Do Google Sheets bị quá tải bộ nhớ đệm nên bắt buộc phải khởi động lại máy tính mới xóa được các khoảng trắng cứng đầu",
            "Do văn bản chứa chữ tiếng Việt có dấu nên hàm TRIM tự động bỏ qua toàn bộ các khoảng trắng xuất hiện trong chuỗi"
        ],
        [
            "Đúng. Vì dữ liệu trích xuất từ web thường chứa ký tự ngắt không ngắt (Non-breaking space, mã ASCII 160 hay `&nbsp;`), hàm TRIM chuẩn chỉ xóa mã 32 nên cần dùng SUBSTITUTE đổi mã 160 thành mã 32 trước.",
            "Sai. Vì chuột máy tính không ảnh hưởng đến thuật toán xử lý chuỗi ký tự của các hàm toán học trên trang tính.",
            "Sai. Vì đây là đặc tính xử lý mã ký tự ASCII của phần mềm, không liên quan đến bộ nhớ đệm máy tính.",
            "Sai. Vì hàm TRIM hoạt động bình thường với chuỗi tiếng Việt có dấu, nguyên nhân chỉ nằm ở mã ký tự khoảng trắng đặc biệt."
        ]
    ),
    (
        10,
        "Khi thực hiện phân rã cột `Full_Address` dạng `Số nhà - Phường - Quận - Tỉnh` bằng hàm SPLIT trên Google Sheets, công thức nào được viết chính xác?",
        [
            "Sử dụng công thức =SPLIT(G2, \"-\") để phân tách chuỗi thành các cột độc lập dựa trên dấu gạch ngang phân cách giữa các thành phần",
            "Sử dụng công thức =CUT(G2, \"-\") để cắt bỏ toàn bộ các dấu gạch ngang và ghép toàn bộ địa chỉ lại thành một khối chữ liền mạch",
            "Sử dụng công thức =DIVIDE(G2, \"-\") để thực hiện phép chia đại số giữa số nhà với tên phường và tên quận huyện trong ô",
            "Sử dụng công thức =SEPARATE(G2, \"-\") để bảng tính tự động mở thêm một tệp dữ liệu mới cho từng thành phần địa chỉ được tách"
        ],
        [
            "Đúng. Vì hàm SPLIT trong Google Sheets nhận đối số chuỗi văn bản và ký tự phân cách delimiter (ở đây là '-') để tự động tràn (spill) kết quả sang các cột liền kề.",
            "Sai. Vì Google Sheets không có hàm nào tên là CUT.",
            "Sai. Vì DIVIDE là phép chia số học, không dùng cho chuỗi ký tự văn bản.",
            "Sai. Vì Google Sheets không có hàm nào tên là SEPARATE."
        ]
    ),
    (
        10,
        "Bạn cần lọc ra danh sách các đơn hàng Biti's Hunter có giá trị `Total_Amount >= 1.500.000` thuộc khu vực `Hà Nội` để kiểm tra thủ công. Công cụ nào thao tác nhanh nhất?",
        [
            "Bật tính năng Create a filter trên thanh công cụ, lọc cột Province là Hà Nội và lọc cột Total_Amount theo điều kiện >= 1500000",
            "Dùng công cụ Find and Replace để tìm kiếm số 1500000 và thay thế toàn bộ bằng chữ Đơn hàng giá trị cao trên toàn trang tính",
            "Tự tạo một cột mới rồi gõ tay thủ công chữ 'Đạt' hoặc 'Không đạt' cho từng dòng sau khi nhẩm tính giá trị của từng đơn hàng",
            "Xóa bỏ toàn bộ các dòng có giá trị nhỏ hơn 1.500.000 ra khỏi bảng tính để chỉ còn lại các đơn hàng thỏa mãn điều kiện đề ra"
        ],
        [
            "Đúng. Vì công cụ Filter (Tạo bộ lọc) cho phép kết hợp lọc theo điều kiện văn bản (Province = Hà Nội) và điều kiện số học (Total_Amount >= 1.500.000) cực kỳ trực quan và tức thì.",
            "Sai. Vì Find and Replace làm thay đổi nội dung dữ liệu số gốc thành văn bản, phá hỏng cấu trúc tính toán.",
            "Sai. Vì gõ tay thủ công rất chậm chạp và không tận dụng được sức mạnh tự động hóa của bảng tính.",
            "Sai. Vì xóa các dòng khác sẽ làm mất dữ liệu kinh doanh của doanh nghiệp."
        ]
    ),
    (
        10,
        "Để bảo đảm tính toàn vẹn khi chia sẻ tệp dữ liệu Biti's Hunter đã làm sạch cho các phòng ban khác xem, tính năng nào giúp khóa tab `02_Clean_Data` tránh bị sửa đè?",
        [
            "Nhấp chuột phải vào tên tab, chọn Protect sheet, thiết lập quyền hạn chỉ có người tạo được phép chỉnh sửa dữ liệu trên tab đó",
            "Đổi tên tab thành 'CAM_CHINH_SUA' và tin tưởng rằng tất cả mọi người khi mở tệp lên sẽ tự động không chỉnh sửa vào các ô",
            "Ẩn toàn bộ thanh tiêu đề cột A, B, C và thanh tiêu đề dòng 1, 2, 3 để người xem không thể nhấp chuột vào bất kỳ ô nào trong bảng",
            "Tải toàn bộ tệp xuống định dạng ảnh chụp màn hình JPEG rồi gửi tệp ảnh đó qua ứng dụng nhắn tin cho các phòng ban liên quan"
        ],
        [
            "Đúng. Vì tính năng Protect sheet (Bảo vệ trang tính) cho phép phân quyền chi tiết (chỉ xem hoặc chỉ định người sửa), ngăn chặn hiệu quả mọi hành vi vô tình hay cố ý sửa đè dữ liệu.",
            "Sai. Vì đổi tên tab chỉ là lời nhắc nhở tâm lý, không có cơ chế kỹ thuật ngăn chặn việc người khác chỉnh sửa.",
            "Sai. Vì ẩn tiêu đề cột và dòng không khóa được quyền chỉnh sửa ô và gây bất tiện nghiêm trọng cho trải nghiệm người dùng.",
            "Sai. Vì xuất ảnh làm mất hoàn toàn tính năng tìm kiếm, trích xuất và tái sử dụng dữ liệu của bảng tính."
        ]
    ),

    # ==================== 15 CÂU PHÂN TÍCH (difficulty = 11) ====================
    (
        11,
        "Sau khi hoàn tất làm sạch dữ liệu Biti's Hunter, tổng doanh thu trên tab `02_Clean_Data` là `118,5 triệu`, thấp hơn con số `135,2 triệu` trên tab `01_Raw_Data`. Nhận định phân tích nào là chuẩn xác?",
        [
            "Chênh lệch phản ánh việc loại bỏ đúng đắn các đơn trùng lặp và đơn thử nghiệm test, cần lập bảng giải trình chi tiết từng khoản lệch",
            "Quy trình làm sạch đã thất bại hoàn toàn vì nguyên tắc tối thượng trong kế toán là tổng số tiền sau làm sạch luôn phải tăng lên",
            "Chuyên viên đã vô tình làm mất tiền của công ty và cần tự bỏ tiền túi bù vào khoản chênh lệch 16,7 triệu đồng bị thiếu hụt đó",
            "Do phần mềm Google Sheets tự động khấu trừ 10% phí dịch vụ lưu trữ dữ liệu đám mây trực tiếp vào tổng tiền doanh thu của tệp"
        ],
        [
            "Đúng. Vì dữ liệu thô thường chứa đơn trùng lặp (duplication) hoặc đơn nhân viên đặt thử (test orders); việc loại bỏ chúng làm giảm tổng tiền thô về con số doanh thu thực, cần lập bảng giải trình đối soát (Reconciliation Table) rõ ràng.",
            "Sai. Vì loại bỏ rác dữ liệu làm giảm số ảo, không có nguyên tắc nào bắt buộc số tiền sau làm sạch phải tăng lên.",
            "Sai. Vì đây là chênh lệch do lọc dữ liệu rác trên hệ thống chứ không phải thất thoát tiền mặt thực tế.",
            "Sai. Vì Google Sheets không bao giờ tự ý trừ tiền của người dùng vào các ô dữ liệu tính toán."
        ]
    ),
    (
        11,
        "Vì sao việc trực tiếp dùng lệnh Find & Replace để sửa lỗi trên tab `01_Raw_Data` mà không tạo bản sao lưu hay tab mới bị coi là vi phạm nghiêm trọng nguyên tắc quản trị dữ liệu?",
        [
            "Vì làm mất đi dữ liệu gốc nguyên bản (Single Source of Truth), khiến doanh nghiệp không thể truy vết hoặc phục hồi khi có sai sót",
            "Vì lệnh Find & Replace trên Google Sheets sẽ tự động gửi thư báo cáo vi phạm bản quyền phần mềm tới ban lãnh đạo công ty",
            "Vì mỗi lần bấm Find & Replace thì dung lượng bộ nhớ máy tính sẽ bị tiêu hao vĩnh viễn thêm 10 Gigabyte dung lượng ổ đĩa cứng",
            "Vì việc sửa lỗi trực tiếp sẽ làm thay đổi ngôn ngữ giao diện của toàn bộ hệ điều hành máy tính sang một thứ tiếng xa lạ khác"
        ],
        [
            "Đúng. Vì nguyên tắc bảo toàn dữ liệu nguồn (Data Immutability) yêu cầu luôn giữ nguyên dữ liệu gốc thô để có căn cứ đối chiếu, kiểm toán và tái xử lý khi thuật toán làm sạch phát sinh sai sót.",
            "Sai. Vì Find & Replace là tính năng nội bộ thông thường của phần mềm, không gửi cảnh báo vi phạm bản quyền.",
            "Sai. Vì đây là thao tác văn bản thông thường, không tiêu tốn lượng dung lượng ổ cứng khổng lồ như vậy.",
            "Sai. Vì thao tác trên ô bảng tính hoàn toàn không can thiệp vào cài đặt ngôn ngữ của hệ điều hành."
        ]
    ),
    (
        11,
        "Trong kiểm tra chất lượng dữ liệu Biti's Hunter, sự khác biệt bản chất giữa một **ô thực sự trống (Empty cell)** và một **ô chứa chuỗi rỗng (`=\"\"`)** là gì?",
        [
            "Ô thực sự trống không chứa dữ liệu gì, còn ô chứa chuỗi rỗng được hàm COUNTA tính là một ô có dữ liệu và có độ dài bằng 0",
            "Ô thực sự trống làm bảng tính bị lỗi sập toàn bộ hệ thống, còn ô chứa chuỗi rỗng giúp bảng tính chạy nhanh gấp mười lần",
            "Hai loại ô này hoàn toàn giống hệt nhau về mọi mặt và tất cả các hàm trong Google Sheets đều đối xử bình đẳng như nhau",
            "Ô thực sự trống chỉ có thể xuất hiện trên máy tính hệ điều hành Windows còn ô chứa chuỗi rỗng chỉ có trên máy tính macOS"
        ],
        [
            "Đúng. Vì chuỗi rỗng `\"\"` (thường là kết quả của công thức `IF(..., \"\")`) vẫn là một ký tự chuỗi văn bản, khiến hàm `COUNTA` đếm là có dữ liệu và hàm `ISBLANK` trả về FALSE, dễ gây sai lệch khi thống kê bản ghi thiếu.",
            "Sai. Vì ô trống là trạng thái hoàn toàn bình thường, không gây sập hệ thống bảng tính.",
            "Sai. Vì các hàm như ISBLANK, COUNTA, COUNTBLANK phản hồi rất khác nhau giữa ô rỗng và chuỗi rỗng.",
            "Sai. Vì đây là logic dữ liệu chuẩn quốc tế độc lập với hệ điều hành máy tính."
        ]
    ),
    (
        11,
        "Tệp CSV xuất từ phần mềm POS của Biti's Hunter có cột ngày bị lẫn lộn giữa `DD/MM/YYYY` (chuẩn Việt Nam) và `MM/DD/YYYY` (chuẩn Mỹ). Hậu quả phân tích tai hại nhất nếu không chuẩn hóa là gì?",
        [
            "Các ngày từ ngày 1 đến ngày 12 trong tháng bị hoán đổi thành tháng, làm đảo lộn hoàn toàn biểu đồ xu hướng kinh doanh theo kỳ",
            "Toàn bộ các ngày tháng bị lẫn lộn sẽ tự động biến thành các ký tự hình vuông màu đen không thể nào đọc được trên màn hình",
            "Bảng tính sẽ tự động cộng thêm đúng 365 ngày vào tất cả các đơn hàng được đặt vào các ngày cuối tuần của doanh nghiệp",
            "Doanh số bán hàng của các ngày có định dạng chuẩn Mỹ sẽ tự động bị chia đôi trước khi đưa vào biểu đồ phân tích kinh doanh"
        ],
        [
            "Đúng. Vì các ngày có giá trị <= 12 (ví dụ `05/02/2025`) sẽ bị hệ thống hiểu nhầm thành ngày 02 tháng 05 nếu xung đột Locale, dẫn tới việc sai lệch hoàn toàn doanh thu giữa các tháng trong năm.",
            "Sai. Vì xung đột định dạng ngày chỉ gây hiểu sai giá trị số sê-ri ngày chứ không biến thành ký tự hình vuông đen.",
            "Sai. Vì phần mềm không tự ý cộng thêm 365 ngày vào các đơn hàng cuối tuần.",
            "Sai. Vì định dạng ngày không tác động trực tiếp làm chia đôi giá trị số tiền của đơn hàng."
        ]
    ),
    (
        11,
        "Một chuyên viên tính tổng doanh thu bằng hàm `=SUM(D2:D128)` nhưng kết quả trả về chỉ bằng `0`, trong khi nhìn bằng mắt thường vẫn thấy có số tiền. Nguyên nhân gốc rễ là gì?",
        [
            "Toàn bộ các ô số tiền đang bị lưu ở dạng chuỗi văn bản (Text), hàm SUM tự động bỏ qua toàn bộ các giá trị dạng văn bản này",
            "Phần mềm Google Sheets đang ở chế độ tiết kiệm năng lượng pin nên tạm thời từ chối thực hiện các phép tính cộng số học",
            "Hàm SUM trên bảng tính chỉ có khả năng tính toán được tối đa 10 dòng dữ liệu, nếu vượt quá 10 dòng thì sẽ tự động trả về số 0",
            "Do người dùng chưa thực hiện thao tác in đậm và in nghiêng cho toàn bộ các con số tiền tệ nằm bên trong cột dữ liệu đó"
        ],
        [
            "Đúng. Vì hàm SUM chỉ cộng các giá trị kiểu số (Number); nếu các ô bị lưu dạng Text (do dính ký tự khoảng trắng, chữ 'đ' hoặc định dạng văn bản), hàm SUM sẽ coi giá trị là 0 và bỏ qua.",
            "Sai. Vì chế độ tiết kiệm pin không làm thay đổi logic tính toán toán học của các hàm bảng tính.",
            "Sai. Vì hàm SUM xử lý được hàng trăm nghìn dòng dữ liệu bình thường, không có giới hạn 10 dòng.",
            "Sai. Vì định dạng thẩm mỹ (in đậm/in nghiêng) không ảnh hưởng tới kiểu dữ liệu và kết quả tính toán."
        ]
    ),
    (
        11,
        "Khi làm sạch danh sách khách hàng Biti's Hunter, bạn phát hiện một khách hàng có 3 đơn với tên `Nguyễn Văn An`, `nguyen van an` và `Nguyễn V. An` cùng chung SĐT `0988123456`. Phân tích nào đúng?",
        [
            "Số điện thoại là định danh độc nhất (Unique Identifier) đáng tin cậy hơn họ tên; cần chuẩn hóa họ tên theo bản ghi đầy đủ nhất",
            "Đây chắc chắn là 3 người hoàn toàn khác nhau vì pháp luật quy định mỗi công dân chỉ được sử dụng một biến thể tên duy nhất",
            "Cần xóa bỏ ngay 2 đơn hàng có tên viết không dấu và viết tắt vì đó chắc chắn là các đơn hàng lừa đảo do kẻ xấu tạo ra",
            "Nên gộp chung 3 đơn hàng này lại thành một đơn hàng khổng lồ duy nhất và cộng gộp toàn bộ các mã đơn hàng lại với nhau"
        ],
        [
            "Đúng. Vì trong dữ liệu bán lẻ, số điện thoại là trường định danh thực tế (Natural Key) có độ tin cậy cao hơn chuỗi họ tên dễ bị sai chính tả; chuẩn hóa tên về phiên bản chuẩn nhất giúp hợp nhất hồ sơ khách hàng (Customer Master Data).",
            "Sai. Vì một khách hàng khi đặt hàng online hoàn toàn có thể gõ tên không dấu hoặc viết tắt tên đệm.",
            "Sai. Vì khách hàng gõ tên vắn tắt vẫn là khách mua hàng thật, xóa đơn sẽ gây thất thoát dữ liệu và thiệt hại doanh thu.",
            "Sai. Vì 3 đơn hàng diễn ra ở 3 thời điểm khác nhau, gộp thành 1 đơn sẽ làm sai lệch phân tích tần suất mua hàng (Frequency)."
        ]
    ),
    (
        11,
        "Trong tệp Biti's Hunter, có 5 đơn hàng trạng thái `Đã hủy` nhưng cột `Total_Amount` vẫn có số tiền `1.250.000 đ`. Khi phân tích doanh thu thuần thực nhận, bạn phải xử lý thế nào?",
        [
            "Lọc loại trừ các đơn Đã hủy (hoặc đặt giá trị doanh thu thực nhận về 0) vì doanh thu thuần chỉ tính trên đơn Hoàn thành hợp lệ",
            "Cộng toàn bộ số tiền của đơn Đã hủy vào doanh thu thuần vì khách hàng đã từng có ý định mua hàng của doanh nghiệp",
            "Xóa bỏ vĩnh viễn 5 dòng đơn này khỏi hệ thống cơ sở dữ liệu để bộ phận vận hành không bao giờ biết từng có đơn bị hủy",
            "Gửi thông báo yêu cầu ngân hàng bắt buộc phải thu tiền của khách hàng đối với các đơn hàng mà khách hàng đã bấm hủy"
        ],
        [
            "Đúng. Vì doanh thu thuần (Net Revenue) chỉ được ghi nhận từ các giao dịch thành công; các đơn đã hủy phải được tách riêng hoặc gán doanh thu thực nhận = 0 để tránh thổi phồng doanh số ảo.",
            "Sai. Vì đơn đã hủy không phát sinh dòng tiền thực tế, cộng vào sẽ làm sai lệch hoàn toàn báo cáo tài chính.",
            "Sai. Vì đơn hủy là dữ liệu quan trọng để phân tích tỷ lệ hủy đơn (Cancellation Rate) và tìm nguyên nhân vận hành.",
            "Sai. Vì khách hàng có quyền hủy đơn theo chính sách bán hàng, ngân hàng không thể tự ý cưỡng chế thu tiền."
        ]
    ),
    (
        11,
        "Một nhân sự dùng hàm `=SPLIT(A2, \"-\")` để tách cột địa chỉ nhưng một số dòng có 3 dấu gạch ngang, một số dòng lại có 4 dấu. Hiện tượng lỗi cấu trúc nào sẽ xảy ra?",
        [
            "Hiện tượng lệch cột (Column Misalignment): các dòng có 4 dấu gạch ngang sẽ làm dữ liệu phần đuôi tràn đè sang cột bên cạnh",
            "Toàn bộ bảng tính sẽ tự động khóa lại và yêu cầu người dùng phải trả thêm phí dịch vụ bản quyền để mở khóa dữ liệu",
            "Phần mềm Google Sheets sẽ tự động xóa sạch toàn bộ các dấu gạch ngang thứ tư mà không để lại bất kỳ dấu vết nào",
            "Các dòng có 3 dấu gạch ngang sẽ tự động biến mất hoàn toàn khỏi bảng tính và chỉ giữ lại các dòng có 4 dấu gạch ngang"
        ],
        [
            "Đúng. Vì hàm SPLIT tràn số cột theo số lượng dấu phân cách thực tế; nếu số dấu phân cách không đồng nhất giữa các dòng, dữ liệu sẽ bị lệch cột (cột Tỉnh bị nhảy sang cột Ghi chú) hoặc báo lỗi #REF! nếu bị chặn ô.",
            "Sai. Vì đây là lỗi lệch vị trí dữ liệu thông thường trong bảng tính, không liên quan đến phí bản quyền.",
            "Sai. Vì hàm SPLIT phân tách theo mọi ký tự phân cách tìm thấy, không tự ý xóa bỏ dấu phân cách.",
            "Sai. Vì hàm không xóa dòng dữ liệu, các dòng vẫn tồn tại nhưng cấu trúc cột không thẳng hàng."
        ]
    ),
    (
        11,
        "Khi kiểm tra cột số lượng mua `Quantity`, bạn phát hiện có 1 đơn hàng ghi số lượng `500` đôi giày Biti's Hunter (trong khi các đơn khác chỉ mua 1–3 đôi). Phân tích tình huống này như thế nào?",
        [
            "Đây là giá trị ngoại lai (Outlier): cần kiểm tra xem là đơn bán sỉ hợp lệ của đại lý hay do lỗi gõ nhầm bàn phím từ 5 thành 500",
            "Chắc chắn là đơn hàng hợp lệ tuyệt đối và cần lập tức khen thưởng nhân viên bán hàng xuất sắc đã chốt được đơn hàng này",
            "Chắc chắn là do virus máy tính tự động xâm nhập và gõ thêm hai chữ số 0 vào phía sau số lượng mua của khách hàng",
            "Cần lập tức sửa ngay số 500 thành số 1 mà không cần kiểm tra lại chứng từ hóa đơn hay liên hệ với bộ phận phụ trách"
        ],
        [
            "Đúng. Vì giá trị đột biến 500 là điểm ngoại lai (Outlier); người phân tích cần truy vết hóa đơn/liên hệ kinh doanh để xác minh xem đây là đơn bán buôn (B2B) thật hay lỗi gõ nhầm (Data Entry Error) trước khi quyết định xử lý.",
            "Sai. Vì chưa thể khẳng định hợp lệ khi chưa đối chiếu chứng từ thực tế.",
            "Sai. Vì kết luận virus máy tính là thiếu căn cứ khoa học và mang tính suy diễn cảm tính.",
            "Sai. Vì tự ý sửa số liệu từ 500 thành 1 khi chưa kiểm chứng có thể làm sai lệch dữ liệu nếu đó thực sự là đơn bán sỉ 500 đôi."
        ]
    ),
    (
        11,
        "Tại sao trong quy trình làm sạch dữ liệu Biti's Hunter, việc sử dụng các cột phụ (Helper Columns) chứa công thức lại an toàn hơn việc chỉnh sửa trực tiếp trên cột gốc?",
        [
            "Cho phép so sánh trực tiếp giá trị trước và sau làm sạch trên cùng một dòng, dễ kiểm chứng lỗi và không phá hủy dữ liệu nguồn",
            "Vì sử dụng cột phụ giúp dung lượng tệp bảng tính giảm đi 90% so với việc chỉnh sửa trực tiếp trên cột dữ liệu ban đầu",
            "Vì Google Sheets quy định bắt buộc mọi bảng tính phải có ít nhất 50 cột phụ thì mới cho phép người dùng xuất dữ liệu ra file",
            "Vì cột phụ sẽ tự động mã hóa dữ liệu thành các ký tự mật mã bảo mật cấp cao ngăn chặn hacker xâm nhập vào tệp tin"
        ],
        [
            "Đúng. Vì phương pháp Helper Column tạo vùng đệm an toàn để đối chiếu giá trị cũ vs mới (Side-by-side verification); nếu công thức sai sót có thể điều chỉnh lại ngay mà không làm mất dữ liệu ban đầu.",
            "Sai. Vì thêm cột phụ làm tăng nhẹ dung lượng tệp chứ không giảm 90%.",
            "Sai. Vì không có quy định nào bắt buộc bảng tính phải có 50 cột phụ.",
            "Sai. Vì cột phụ trên bảng tính không có chức năng mã hóa mật mã bảo mật."
        ]
    ),
    (
        11,
        "Khi làm sạch cột tiền tệ Biti's Hunter, nếu chuyên viên dùng Find & Replace xóa toàn bộ dấu chấm (`.`), rủi ro tiềm ẩn nào có thể xảy ra nếu tệp có cả số tiền lẻ dạng số thập phân?",
        [
            "Dấu chấm thập phân bị xóa mất sẽ biến con số 150.5 nghìn đồng thành 1.505 nghìn đồng, thổi phồng giá trị lên gấp 10 lần",
            "Toàn bộ các ô số tiền lẻ sẽ tự động chuyển thành số 0 tròn trĩnh và không thể phục hồi lại được giá trị ban đầu",
            "Phần mềm Google Sheets sẽ tự động đổi toàn bộ số tiền lẻ sang đơn vị tiền tệ Bảng Anh mà không thông báo trước",
            "Dấu chấm thập phân không bao giờ bị ảnh hưởng bởi lệnh Find & Replace vì phần mềm có trí tuệ nhân tạo tự phân biệt"
        ],
        [
            "Đúng. Vì Find & Replace trên chuỗi nếu không cẩn thận sẽ xóa cả dấu chấm phân cách thập phân, làm thay đổi hoàn toàn bậc độ lớn của con số (ví dụ 150.5 thành 1505).",
            "Sai. Vì xóa dấu chấm biến chuỗi thành dãy số liền mạch chứ không tự chuyển thành số 0.",
            "Sai. Vì việc xóa ký tự không làm thay đổi loại tiền tệ sang Bảng Anh.",
            "Sai. Vì Find & Replace là công cụ thay thế chuỗi ký tự cơ học thuần túy, không tự phân biệt được ngữ cảnh số học."
        ]
    ),
    (
        11,
        "Một bảng dữ liệu có 10% dòng bị khuyết thiếu cột `Customer_Phone`. So sánh giữa hai phương án: (A) Xóa bỏ 10% dòng này, và (B) Giữ lại và đánh dấu nhãn `Unknown`. Phương án nào tối ưu hơn?",
        [
            "Phương án B tối ưu hơn vì giữ lại trọn vẹn giá trị doanh thu và số lượng bán ra, tránh làm bóp méo bức tranh tài chính tổng thể",
            "Phương án A tối ưu hơn vì một bảng dữ liệu kinh doanh hoàn hảo tuyệt đối không bao giờ được phép chứa bất kỳ nhãn Unknown nào",
            "Hai phương án hoàn toàn tương đương nhau và không tạo ra bất kỳ sự khác biệt nào đối với kết quả báo cáo tài chính cuối kỳ",
            "Phương án A tối ưu hơn vì việc xóa bớt 10% số dòng sẽ giúp nhân viên hoàn thành công việc báo cáo sớm hơn 10% thời gian"
        ],
        [
            "Đúng. Vì thiếu số điện thoại chỉ ảnh hưởng đến việc liên hệ tiếp thị lại (Re-marketing), nhưng giá trị tiền và sản phẩm của đơn hàng vẫn có thật; xóa dòng sẽ làm thất thoát 10% doanh thu thực tế của doanh nghiệp.",
            "Sai. Vì theo đuổi sự hoàn hảo hình thức bằng cách xóa dữ liệu hợp lệ là sai lầm nghiêm trọng trong phân tích.",
            "Sai. Vì phương án A làm giảm 10% doanh thu trong khi phương án B bảo toàn đầy đủ 100% doanh thu.",
            "Sai. Vì mục tiêu làm sạch dữ liệu là đảm bảo tính chính xác và đầy đủ, không phải là làm việc qua loa để xong sớm."
        ]
    ),
    (
        11,
        "Khi kiểm tra tính nhất quán giữa cột `Unit_Price`, `Quantity` và `Total_Amount` trên tệp Biti's Hunter, công thức logic nào giúp phát hiện các dòng bị lệch toán học?",
        [
            "Sử dụng công thức =IF(Unit_Price * Quantity <> Total_Amount, \"Lệch số tiền\", \"Khớp\") để kiểm tra chênh lệch nhân tích",
            "Sử dụng công thức =IF(Unit_Price + Quantity = Total_Amount, \"Đúng\", \"Sai\") để kiểm tra phép cộng giữa đơn giá và số lượng",
            "Sử dụng công thức =IF(Unit_Price / Quantity = Total_Amount, \"Khớp\", \"Lệch\") để thực hiện phép chia giữa đơn giá và số lượng",
            "Sử dụng công thức =IF(Total_Amount > 0, \"Hợp lệ\", \"Không hợp lệ\") mà không cần đối chiếu với đơn giá hay số lượng mua"
        ],
        [
            "Đúng. Vì nguyên tắc kế toán cơ bản là `Thành tiền = Đơn giá × Số lượng` (trừ khi có chiết khấu); công thức kiểm tra logic `Unit_Price * Quantity <> Total_Amount` giúp phát hiện ngay các dòng bị gõ sai giá hoặc lỗi công thức.",
            "Sai. Vì đơn giá nhân với số lượng mới ra thành tiền, không thể dùng phép cộng.",
            "Sai. Vì phép chia không phản ánh quan hệ tính thành tiền đơn hàng.",
            "Sai. Vì chỉ kiểm tra Total_Amount > 0 bỏ sót hoàn toàn các trường hợp số tiền bị tính sai lệch so với đơn giá thực tế."
        ]
    ),
    (
        11,
        "Tại sao việc tài liệu hóa (Documentation) chi tiết các bước làm sạch dữ liệu trong file `DATA_CLEANING_LOG.md` lại đóng vai trò sống còn trong các dự án phân tích dữ liệu?",
        [
            "Đảm bảo tính tái lập (Reproducibility), giúp kiểm toán dữ liệu minh bạch và hỗ trợ người khác tiếp quản công việc liền mạch",
            "Vì tài liệu hóa là thủ tục hành chính bắt buộc để phần mềm Google Sheets không tự động khóa tệp dữ liệu sau 30 ngày sử dụng",
            "Vì viết tài liệu log sẽ giúp tăng dung lượng lưu trữ của tệp bảng tính lên để chứng minh khối lượng công việc đã thực hiện",
            "Vì tài liệu hóa giúp che giấu toàn bộ các lỗi sai sót mà chuyên viên phân tích đã vô tình phạm phải trong quá trình làm sạch"
        ],
        [
            "Đúng. Vì Data Cleaning Log ghi lại chính xác dữ liệu gốc có bao nhiêu dòng, loại bỏ những dòng nào, vì sao loại bỏ, dùng công thức gì; giúp đảm bảo tính minh bạch, có thể tái lập (Reproducibility) và phục vụ kiểm toán.",
            "Sai. Vì Google Sheets không khóa tệp nếu thiếu tài liệu ghi chép.",
            "Sai. Vì tài liệu hóa nhằm phục vụ chất lượng quản trị, không phải để làm màu tăng dung lượng tệp.",
            "Sai. Vì mục đích của log là minh bạch hóa chứ không phải che giấu sai sót."
        ]
    ),
    (
        11,
        "Khi thực hiện làm sạch dữ liệu cho chiến dịch Tết 2025 của Biti's Hunter, một số đơn hàng bị ghi nhận vào ngày `30/02/2025`. Phân tích nguyên nhân và cách xử lý tình huống này?",
        [
            "Tháng 2 không bao giờ có ngày 30; đây là lỗi nhập liệu logic thời gian bất khả thi, cần đối soát lại nhật ký máy chủ để chỉnh về ngày đúng",
            "Năm 2025 là năm nhuận đặc biệt theo quy chuẩn thiên văn học quốc tế nên tháng 2 hoàn toàn có thể có đủ 30 ngày hợp lệ",
            "Cần xóa bỏ toàn bộ các đơn hàng của cả quý 1 ra khỏi cơ sở dữ liệu vì phát hiện có một ngày tháng bị sai lệch logic",
            "Cứ để nguyên ngày 30/02/2025 vì phần mềm Google Sheets sẽ tự động hiểu đó là ngày đầu tiên của tháng 4 trong năm tài chính"
        ],
        [
            "Đúng. Vì tháng 2 chỉ có tối đa 28 hoặc 29 ngày (năm 2025 không nhuận chỉ có 28 ngày); '30/02/2025' là lỗi ngày không tồn tại (Invalid Date), cần đối soát hệ thống nguồn để sửa về ngày thực tế phát sinh giao dịch.",
            "Sai. Vì ngay cả năm nhuận tháng 2 cũng chỉ có tối đa 29 ngày, không bao giờ có ngày 30.",
            "Sai. Vì một vài đơn sai ngày chỉ cần hiệu chỉnh cục bộ, không thể xóa bỏ toàn bộ dữ liệu của cả quý.",
            "Sai. Vì ngày 30/02 là chuỗi không hợp lệ, Google Sheets sẽ coi là chuỗi văn bản thuần túy và không thể sắp xếp hay phân tích theo thời gian."
        ]
    ),

    # ==================== 12 CÂU SÁNG TẠO (difficulty = 6) ====================
    (
        6,
        "Bạn được giao thiết kế kiến trúc quy trình làm sạch dữ liệu chuẩn hóa 4 bước (Standard Data Pipeline) cho toàn bộ chuỗi bán lẻ Biti's Hunter. Thứ tự các giai đoạn nào là khoa học nhất?",
        [
            "Giai đoạn 1: Sao lưu & Thẩm định cấu trúc; Giai đoạn 2: Xử lý trùng lặp & Khoảng trắng; Giai đoạn 3: Chuẩn hóa kiểu & Tách trường; Giai đoạn 4: Đối soát & Khóa sổ",
            "Giai đoạn 1: Xóa sạch dữ liệu thô; Giai đoạn 2: Vẽ biểu đồ trang trí; Giai đoạn 3: Nhập tay lại các số bị thiếu; Giai đoạn 4: Đổi màu nền trang tính sang màu xanh",
            "Giai đoạn 1: Tách trường dữ liệu; Giai đoạn 2: Xóa toàn bộ các cột chữ; Giai đoạn 3: Sao lưu dữ liệu; Giai đoạn 4: Điền số ngẫu nhiên vào các ô trống còn lại",
            "Giai đoạn 1: Khóa sổ dữ liệu; Giai đoạn 2: Bật công thức tính tổng; Giai đoạn 3: Tìm kiếm các dòng bị sai; Giai đoạn 4: Xóa bỏ toàn bộ tệp bảng tính khỏi máy tính"
        ],
        [
            "Đúng. Vì quy trình chuẩn bắt đầu từ bảo toàn dữ liệu nguồn -> làm sạch rác cấu trúc (duplicates, blanks) -> chuyển đổi định dạng và phân rã trường -> đối soát toàn vẹn trước khi khóa sổ (Lock & Values only).",
            "Sai. Vì xóa dữ liệu thô ngay bước 1 và vẽ biểu đồ trang trí ở bước 2 là quy trình phi lý, phản khoa học.",
            "Sai. Vì sao lưu phải thực hiện đầu tiên chứ không thể đợi đến bước 3 sau khi đã biến đổi dữ liệu.",
            "Sai. Vì khóa sổ phải là bước cuối cùng, không thể khóa sổ ngay từ giai đoạn 1 khi chưa làm sạch."
        ]
    ),
    (
        6,
        "Để xây dựng một 'Bảng kiểm soát chất lượng dữ liệu' (Data Quality Audit Gate) tự động cho Biti's Hunter trên Google Sheets, bộ 3 công thức đối soát nào nên được đặt ở hàng đầu?",
        [
            "Công thức đối soát số dòng =COUNTA(Raw)-COUNTA(Clean); đối soát doanh thu =SUM(Raw_Valid)-SUM(Clean); đếm lỗi còn sót =COUNTIF(Clean, \"#VALUE!\")",
            "Công thức tính trung bình cộng của toàn bộ số điện thoại khách hàng kết hợp công thức đếm số lượng dấu chấm trong tên khách hàng",
            "Công thức nhân đôi toàn bộ các mã đơn hàng kết hợp công thức đổi phông chữ của toàn bộ trang tính sang kiểu chữ nghệ thuật",
            "Công thức chia tổng doanh thu cho số ngày trong năm rồi lấy kết quả đó trừ đi số lượng nhân sự của phòng hành chính nhân sự"
        ],
        [
            "Đúng. Vì bộ 3 kiểm soát này đo lường trực diện: tính toàn vẹn bản ghi (dòng), tính toàn vẹn tài chính (doanh thu) và tính sạch sẽ kỹ thuật (không còn lỗi công thức #VALUE!).",
            "Sai. Vì tính trung bình số điện thoại hay đếm dấu chấm trong tên là các phép tính vô nghĩa về mặt nghiệp vụ.",
            "Sai. Vì nhân đôi mã đơn và đổi phông chữ không có giá trị kiểm toán chất lượng dữ liệu.",
            "Sai. Vì các phép tính này không liên quan đến việc đối soát chất lượng dữ liệu làm sạch."
        ]
    ),
    (
        6,
        "Bạn muốn xây dựng một công thức siêu tinh gọn lồng ghép duy nhất trên Google Sheets để chuyển đổi cột tiền tệ hỗn hợp dạng `'  1.250.000 đ '` thành số `1250000`. Công thức nào tối ưu nhất?",
        [
            "Sử dụng công thức =IFERROR(VALUE(REGEXREPLACE(TO_TEXT(D2), \"[^0-9]\", \"\")), 0) để loại bỏ mọi ký tự không phải số và ép kiểu",
            "Sử dụng công thức =SUM(D2, 0) để hệ thống phần mềm bảng tính tự động nhận diện và bóc tách các ký tự chữ cái ra khỏi con số",
            "Sử dụng công thức =TEXT(D2, \"0\") kết hợp bôi đen thủ công từng ô để xóa bằng tay các chữ cái đ còn sót lại ở phía đuôi",
            "Sử dụng công thức =AVERAGE(D2) rồi nhân kết quả với 100 để bù đắp cho các ký tự khoảng trắng bị thiếu hụt trong chuỗi"
        ],
        [
            "Đúng. Vì `REGEXREPLACE(..., \"[^0-9]\", \"\")` bóc tách sạch sẽ mọi ký tự rác (chữ cái, dấu chấm, dấu cách, ký hiệu đ), chỉ giữ lại các chữ số, bọc VALUE ép kiểu số và IFERROR xử lý ô rỗng hoàn hảo.",
            "Sai. Vì SUM trên chuỗi văn bản chứa chữ cái sẽ trả về 0 chứ không tự bóc tách được số.",
            "Sai. Vì TEXT không chuyển chuỗi bẩn thành số và vẫn đòi hỏi thao tác tay thủ công.",
            "Sai. Vì AVERAGE trên chuỗi văn bản sẽ báo lỗi #DIV/0!."
        ]
    ),
    (
        6,
        "Dữ liệu xuất kho của Biti's Hunter đang ở dạng bảng chéo (Cột dọc là Tên sản phẩm, Các cột ngang là Tháng 1, Tháng 2, Tháng 3). Để chuyển về chuẩn Tidy Data (Dạng dọc), giải pháp nào hiện đại nhất?",
        [
            "Sử dụng hàm UNPIVOT (hoặc kết hợp FLATTEN và SPLIT trên Google Sheets) để chuyển ma trận ngang thành 3 cột chuẩn: Sản phẩm, Tháng, Số lượng",
            "Để nguyên định dạng bảng chéo vì dạng bảng chéo này là chuẩn mực tối thượng duy nhất được chấp nhận trong toàn bộ ngành khoa học dữ liệu",
            "Chụp ảnh màn hình bảng chéo rồi dán hình ảnh vào một trang tính mới để người xem tự nhìn và ghi chép lại các con số ra giấy",
            "Tạo thêm 12 trang tính mới cho 12 tháng rồi sao chép nguyên vẹn bảng chéo sang cả 12 trang tính để tăng tính phong phú cho báo cáo"
        ],
        [
            "Đúng. Vì chuẩn dữ liệu ngăn nắp (Tidy Data) quy định mỗi biến là một cột, mỗi quan sát là một dòng; unpivot bảng chéo thành dạng dài (Long format) là tiền đề bắt buộc để tạo Pivot Table phân tích đa chiều.",
            "Sai. Vì bảng chéo (Wide format) là dạng trình bày báo cáo (Report layout), không phải cấu trúc dữ liệu chuẩn để phân tích tự động.",
            "Sai. Vì chụp ảnh màn hình phá hủy hoàn toàn khả năng tính toán của dữ liệu.",
            "Sai. Vì nhân bản bảng chéo sang 12 sheet làm phân mảnh dữ liệu và gia tăng gánh nặng bảo trì."
        ]
    ),
    (
        6,
        "Đối với các đơn hàng Biti's Hunter bị giao hoàn hai chiều (Khách không nhận hàng), chính sách ghi nhận dòng dữ liệu trên tab `02_Clean_Data` như thế nào để phản ánh đúng thực tế tài chính?",
        [
            "Ghi nhận Doanh thu thực tế = 0, nhưng ghi nhận thêm Chi phí vận chuyển hai chiều phát sinh vào cột Phí hoàn đơn",
            "Xóa sạch toàn bộ dấu vết của đơn hoàn hàng khỏi hệ thống bảng tính để báo cáo tỷ lệ giao hàng thành công đạt mức 100%",
            "Vẫn ghi nhận đầy đủ doanh thu như đơn thành công bình thường để động viên tinh thần làm việc của nhân viên giao hàng",
            "Tự động cộng thêm 50% tiền phạt vào giá trị đơn hàng rồi gửi thông báo yêu cầu người mua phải thanh toán toàn bộ khoản tiền đó"
        ],
        [
            "Đúng. Vì đơn hoàn không mang lại doanh thu (Doanh thu = 0) nhưng thực tế doanh nghiệp phải chịu chi phí logistics hoàn trả; ghi nhận đầy đủ chi phí này phản ánh trung thực lợi nhuận thuần của hoạt động kinh doanh.",
            "Sai. Vì xóa đơn hoàn làm sai lệch tỷ lệ hoàn hàng (Return Rate) và che giấu tổn thất chi phí vận hành.",
            "Sai. Vì ghi nhận doanh thu ảo vi phạm nguyên tắc kế toán dồn tích và trung thực tài chính.",
            "Sai. Vì việc tự ý phạt 50% không đúng quy định pháp luật thương mại điện tử và không phản ánh dòng tiền thực tế."
        ]
    ),
    (
        6,
        "Bạn cần thiết lập một hệ thống phát hiện sớm các giao dịch nghi ngờ gian lận (Fraud Detection Rule) cho Biti's Hunter trên trang tính. Tiêu chí kết hợp logic nào sắc bén nhất?",
        [
            "Sử dụng công thức cờ báo động: Cùng một số điện thoại hoặc địa chỉ IP đặt trên 5 đơn hàng liên tiếp trong vòng 10 phút với hình thức thanh toán COD",
            "Báo động tất cả các đơn hàng được đặt vào ban đêm từ 22 giờ đến 6 giờ sáng hôm sau vì người bình thường không bao giờ mua sắm giờ này",
            "Báo động tất cả các khách hàng có họ Nguyễn vì đây là dòng họ chiếm tỷ lệ dân số đông nhất tại thị trường Việt Nam",
            "Báo động tất cả các đơn hàng mua sản phẩm giày Biti's màu đen vì màu đen là màu sắc thường gắn liền với sự thiếu may mắn"
        ],
        [
            "Đúng. Vì đặt nhiều đơn dồn dập trong thời gian ngắn (Spam orders) với hình thức thanh toán khi nhận hàng (COD) là dấu hiệu điển hình của hành vi boom hàng hoặc tạo đơn ảo gian lận khuyến mãi.",
            "Sai. Vì mua sắm đêm khuya là thói quen rất phổ biến của người tiêu dùng thương mại điện tử hiện đại.",
            "Sai. Vì sàng lọc dựa trên họ của khách hàng là định kiến phi lý và vi phạm chuẩn mực quản trị dữ liệu.",
            "Sai. Vì màu sắc sản phẩm phụ thuộc vào sở thích thời trang, không liên quan đến rủi ro gian lận giao dịch."
        ]
    ),
    (
        6,
        "Khi nhập liệu thủ công tên sản phẩm, nhân viên thường viết tắt tùy tiện (`Hunter X`, `H-X`, `Hunter x`). Bạn hãy thiết kế giải pháp tự động hóa triệt để để quy về tên chuẩn `Biti's Hunter X`?",
        [
            "Tạo một bảng Mapping Master gồm 2 cột (Từ khóa viết tắt và Tên chuẩn) kết hợp hàm XLOOKUP với tùy chọn khớp gần đúng hoặc khớp mẫu",
            "Mỗi tuần tổ chức một cuộc họp phê bình nhân viên nhập liệu và yêu cầu nhân viên tự chép phạt 1.000 lần tên sản phẩm chuẩn ra giấy",
            "Cài đặt một phần mềm diệt virus cao cấp để phần mềm tự động quét và sửa các từ viết tắt trên Google Sheets thành chữ in hoa",
            "Chấp nhận để nguyên các từ viết tắt và hướng dẫn ban giám đốc tự hiểu các từ viết tắt đó khi đọc bản báo cáo kết quả kinh doanh"
        ],
        [
            "Đúng. Vì xây dựng bảng danh mục chuẩn (Master Data Mapping Table) và dùng hàm tra cứu tự động hóa triệt để việc quy đổi biến thể về tên chuẩn, không phụ thuộc vào ý thức cảm tính của nhân sự.",
            "Sai. Vì phê bình và chép phạt không giải quyết được vấn đề lỗi kỹ thuật trong hệ thống dữ liệu.",
            "Sai. Vì phần mềm diệt virus không có chức năng chuẩn hóa từ viết tắt của nghiệp vụ kinh doanh.",
            "Sai. Vì để dữ liệu phân mảnh làm hỏng các báo cáo tổng hợp Pivot Table (sẽ tách thành nhiều dòng khác nhau)."
        ]
    ),
    (
        6,
        "Doanh nghiệp Biti's Hunter bán hàng trên 3 sàn TMĐT (Shopee, Lazada, TikTok Shop) với cấu trúc file xuất khác nhau. Kiến trúc tích hợp dữ liệu nào là chuyên nghiệp nhất?",
        [
            "Tạo 3 tab staging tương ứng cho 3 sàn, dùng công thức chuẩn hóa các trường về chung một cấu trúc cột rồi dùng hàm VSTACK ghép vào 01_Raw_Data",
            "Sao chép và dán đè dữ liệu của cả 3 sàn vào chung một cột duy nhất trên bảng tính rồi dùng công cụ lọc để phân loại sau",
            "Yêu cầu 3 sàn thương mại điện tử phải thay đổi toàn bộ hệ thống máy chủ của họ để xuất file theo đúng mẫu bảng tính của cá nhân bạn",
            "Chỉ giữ lại dữ liệu của sàn Shopee để phân tích và vứt bỏ hoàn toàn toàn bộ số liệu bán hàng của hai sàn Lazada và TikTok Shop"
        ],
        [
            "Đúng. Vì kiến trúc Staging Area (vùng đệm trung gian) giúp chuẩn hóa độc lập từng nguồn dữ liệu khác nhau về cấu trúc chung (Schema Standardization) trước khi hợp nhất bằng `VSTACK`, đảm bảo tính mở rộng và dễ bảo trì.",
            "Sai. Vì dán chung vào một cột làm phá hủy cấu trúc dữ liệu dạng bảng quan hệ.",
            "Sai. Vì các sàn TMĐT quốc tế không bao giờ thay đổi hệ thống xuất dữ liệu theo yêu cầu của một cá nhân.",
            "Sai. Vì vứt bỏ dữ liệu của hai sàn lớn làm mất mát một phần lớn doanh thu và bóp méo bức tranh thị trường của thương hiệu."
        ]
    ),
    (
        6,
        "Bạn muốn xây dựng một cơ chế tự động đối soát chênh lệch doanh thu giữa số liệu xuất từ sàn và số liệu tiền thực về tài khoản ngân hàng của Biti's. Mô hình đối soát nào hiệu quả nhất?",
        [
            "Xây dựng ma trận đối soát: Doanh thu sàn - Chi phí sàn (Phí sàn, Voucher, Vận chuyển) = Dòng tiền dự kiến; đối chiếu với Sổ phụ ngân hàng để xác định chênh lệch",
            "Cứ thấy tài khoản ngân hàng nhận được tiền thì mặc định coi như toàn bộ số liệu trên sàn thương mại điện tử đều chính xác 100%",
            "Lấy tổng doanh thu sàn cộng với tổng số dư tài khoản ngân hàng rồi chia đôi để lấy con số bình quân ghi nhận vào báo cáo tài chính",
            "Yêu cầu ngân hàng cung cấp mật khẩu quản trị máy chủ ngân hàng để nhân viên phân tích tự vào chỉnh sửa các con số tiền gửi"
        ],
        [
            "Đúng. Vì mô hình đối soát tài chính (Financial Reconciliation) chuẩn mực phải bóc tách toàn bộ các khoản khấu trừ của sàn (Commission fees, platform vouchers, shipping fees) để so khớp dòng tiền thực nhận (Net Payout) với sao kê ngân hàng.",
            "Sai. Vì số tiền thực nhận từ sàn luôn bị khấu trừ nhiều loại phí, không thể coi doanh thu trên sàn bằng tiền về ngân hàng.",
            "Sai. Vì cộng doanh thu với số dư tài khoản rồi chia đôi là phép tính hoàn toàn sai lầm về mặt bản chất tài chính kế toán.",
            "Sai. Vì ngân hàng không bao giờ cung cấp mật khẩu quản trị và đây là hành vi vi phạm an ninh tài chính nghiêm trọng."
        ]
    ),
    (
        6,
        "Để quản trị phiên bản dữ liệu (Data Versioning) chuẩn mực cho tệp làm sạch Biti's Hunter khi có nhiều người cùng tham gia, quy tắc đặt tên và lưu trữ nào chuẩn nhất?",
        [
            "Sử dụng quy tắc định danh: [MaMon]_[TenDuAn]_[PhanHe]_[YYYYMMDD]_v[X.X] (ví dụ: DA101_Bitis_Clean_20250315_v1.2) kèm nhật ký thay đổi Change Log",
            "Đặt tên tệp là 'Du_lieu_moi' rồi sau đó sửa thành 'Du_lieu_moi_nhat' và tiếp tục sửa thành 'Du_lieu_moi_nhat_chot_cuoi_cung_that_su'",
            "Mỗi ngày tạo ra 10 bản sao lưu giống hệt nhau rồi lưu rải rác ở khắp các thư mục ngẫu nhiên trên màn hình máy tính cá nhân",
            "Không bao giờ lưu tệp trên máy tính mà chỉ ghi nhớ các bước làm sạch trong đầu để tránh bị người khác sao chép công thức"
        ],
        [
            "Đúng. Vì quy chuẩn đặt tên có cấu trúc (Semantic Versioning + Date Tag) kết hợp Change Log giúp toàn đội ngũ phân biệt chính xác phiên bản mới nhất, theo dõi được lịch sử thay đổi và tránh tình trạng ghi đè nhầm lẫn.",
            "Sai. Vì đặt tên cảm tính ('mới', 'mới nhất', 'chốt cuối') là lỗi kinh điển gây hỗn loạn và mất kiểm soát phiên bản trong doanh nghiệp.",
            "Sai. Vì lưu rải rác tạo ra rác dữ liệu và tăng nguy cơ mở nhầm bản sao lưu cũ.",
            "Sai. Vì chỉ ghi nhớ trong đầu không thể chia sẻ cho đồng nghiệp và hoàn toàn mất trắng khi nhân sự nghỉ việc."
        ]
    ),
    (
        6,
        "Khi tệp bảng tính dữ liệu Biti's Hunter đạt quy mô trên 50.000 dòng khiến Google Sheets chạy chậm và đơ máy, giải pháp kỹ thuật tối ưu hóa nào cần được ưu tiên triển khai?",
        [
            "Chuyển công thức tĩnh thành giá trị cố định (Paste Values), hạn chế hàm bay hơi và xóa các dòng/cột rỗng thừa",
            "Cài đặt lại toàn bộ hệ điều hành của máy tính và mua thêm 10 màn hình máy tính mới để gắn song song quanh bàn làm việc",
            "Chia nhỏ tệp dữ liệu thành 50.000 tệp độc lập, mỗi tệp chỉ chứa duy nhất đúng một dòng dữ liệu để phần mềm tải thật nhanh",
            "Chuyển toàn bộ dữ liệu sang phần mềm vẽ tranh đồ họa Paint để vẽ lại từng con số thành hình ảnh đồ họa bắt mắt"
        ],
        [
            "Đúng. Vì Paste Values loại bỏ việc bảng tính phải tính toán lại hàng triệu phép tính mỗi khi nhập ô mới; xóa dòng/cột rỗng ngoài vùng dữ liệu giúp giảm kích thước cây DOM và bộ nhớ RAM của trình duyệt.",
            "Sai. Vì lỗi nằm ở thuật toán bảng tính quá tải chứ không phải do hệ điều hành hay số lượng màn hình.",
            "Sai. Vì chia thành 50.000 tệp riêng rẽ làm phá vỡ hoàn toàn khả năng liên kết và tổng hợp dữ liệu.",
            "Sai. Vì chuyển sang phần mềm đồ họa Paint làm mất sạch tính năng bảng tính và cấu trúc dữ liệu."
        ]
    ),
    (
        6,
        "Bạn được giao xây dựng bản 'Từ điển dữ liệu' (Data Dictionary) chuẩn mực bàn giao cho bộ phận phân tích tiếp nhận tệp Biti's Hunter. Bản tài liệu này bắt buộc phải bao gồm những thông tin cốt lõi nào?",
        [
            "Tên trường (Field Name), Kiểu dữ liệu (Data Type), Ý nghĩa nghiệp vụ (Description), Ràng buộc (Validation) và Nguồn (Source)",
            "Chỉ cần liệt kê duy nhất danh sách họ và tên của tất cả các nhân viên hiện đang làm việc tại phòng kế toán của công ty Biti's",
            "Địa chỉ nhà riêng và số điện thoại cá nhân của toàn bộ khách hàng đã từng mua sắm giày Biti's Hunter trong 10 năm qua",
            "Hình ảnh chụp chân dung của chuyên viên làm sạch dữ liệu kết hợp bảng xếp hạng cung hoàng đạo của các thành viên trong nhóm dự án"
        ],
        [
            "Đúng. Vì Data Dictionary chuẩn mực quốc tế bắt buộc phải định nghĩa rõ: Tên cột, Kiểu dữ liệu (Text, Number, Date), Ý nghĩa kinh doanh, Dải giá trị cho phép và Nguồn trích xuất để người phân tích hiểu và sử dụng chính xác.",
            "Sai. Vì danh sách nhân sự phòng kế toán không phản ánh cấu trúc và ý nghĩa của các trường dữ liệu trong tệp.",
            "Sai. Vì đưa thông tin cá nhân khách hàng vào tài liệu kỹ thuật vi phạm nghiêm trọng luật bảo vệ dữ liệu cá nhân.",
            "Sai. Vì ảnh chân dung và cung hoàng đạo hoàn toàn phi học thuật, không có giá trị kỹ thuật trong quản trị dữ liệu."
        ]
    )
]

print(f"Total questions generated for S05: {len(questions)}")
assert len(questions) == 45

# Validate each question
errors = []
expected_diffs = [10] * 18 + [11] * 15 + [6] * 12
for idx, (diff, q, ans, exps) in enumerate(questions, 1):
    if diff != expected_diffs[idx - 1]:
        errors.append(f"Q{idx:02d}: diff mismatch {diff} != {expected_diffs[idx-1]}")
    validate_item(idx, q, ans, exps, is_exit=True, errors=errors)

if errors:
    print(f"Found {len(errors)} validation errors:")
    for e in errors[:15]:
        print(" ", e)
    sys.exit(1)
else:
    print("ALL 45 QUESTIONS VALIDATED PERFECTLY! Ratio <= 1.35 and strict format followed.")

# Save to data_s05.py
with open(str(REPO_ROOT / "scripts/by_course/da101/data_s05.py"), "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write('"""\nS05 Exit Quiz Dataset (Biti\'s Hunter Data Cleaning Project)\n45 scenario-grounded questions with 180 unique options.\n"""\n\n')
    f.write("S05_EXIT_QUESTIONS = " + pprint.pformat(questions, width=120, sort_dicts=False) + "\n")

print("Saved to scripts/by_course/da101/data_s05.py successfully!")

# Build Excel Exit Quiz
p, c = build_exit_quiz(
    "Session 05 - Thực hành thu thập và làm sạch dữ liệu/Quiz/DA101_S05_Exit_Quiz.xlsx",
    questions,
    counts=(11, 12, 11, 11),
    seed=5059
)
print(f"SUCCESS BUILD S05 EXIT QUIZ: {dict(c)}")

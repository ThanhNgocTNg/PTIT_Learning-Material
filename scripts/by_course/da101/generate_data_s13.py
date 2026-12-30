# -*- coding: utf-8 -*-
"""
generate_data_s13.py
Authoring full 45 questions for Session 13 Exit Quiz (CellphoneS - End-to-End Business Problem Solving).
Strict adherence to:
- 18 diff 10, 15 diff 11, 12 diff 6
- max(lens)/min(lens) <= 1.25
- 180 unique options, no distractor cloning
- Distinct explanations starting with "Đúng. Vì " and "Sai. Vì "
- Zero forbidden words, zero emojis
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
        "Khi bắt đầu dự án giải quyết bài toán kinh doanh đầu-cuối tại CellphoneS, bước đầu tiên mang tính quyết định thành bại của toàn bộ quy trình là gì?",
        [
            "Xác định rõ vấn đề kinh doanh cốt lõi (Business Problem Framing) và chuyển hóa thành các câu hỏi phân tích định lượng sắc nét",
            "Mở ngay phần mềm bảng tính và bắt đầu vẽ thật nhiều biểu đồ hình tròn ba chiều rực rỡ để tạo ấn tượng cho ban giám đốc",
            "Tự động tải xuống toàn bộ dữ liệu máy chủ rồi gửi thư phê bình toàn bộ nhân viên bán hàng vì doanh số tháng trước bị giảm",
            "Mua thêm năm mươi máy tính bảng mới trang bị cho toàn bộ các cửa hàng bán lẻ của CellphoneS trên địa bàn toàn quốc"
        ],
        [
            "Đúng. Vì Problem Framing (Định vị bài toán) quyết định hướng đi: nếu xác định sai câu hỏi kinh doanh (Solving the wrong problem) thì toàn bộ công sức thu thập, làm sạch và dựng Dashboard phía sau đều trở nên vô nghĩa.",
            "Sai. Vì nhảy vào vẽ biểu đồ khi chưa hiểu bài toán kinh doanh là sai lầm kinh điển của người làm dữ liệu.",
            "Sai. Vì phê bình nhân viên không giải quyết được bài toán phân tích nguyên nhân trên dữ liệu.",
            "Sai. Vì mua thiết bị là quyết định đầu tư cơ sở vật chất, không phải bước đầu tiên của quy trình phân tích dữ liệu."
        ]
    ),
    (
        10,
        "Trong bước tiền xử lý dữ liệu CellphoneS, thao tác nào bắt buộc phải thực hiện trên tab `01_Raw_Data` trước khi áp dụng bất kỳ công thức biến đổi nào?",
        [
            "Nhân bản tab để tạo bản sao lưu an toàn sang tab 02_Clean_Data, giữ nguyên vẹn 100% dữ liệu gốc thô không chỉnh sửa trực tiếp",
            "Dùng công cụ Find and Replace xóa toàn bộ các dòng có giá trị doanh thu nhỏ hơn một triệu đồng để bảng dữ liệu trông gọn gàng",
            "Đổi màu nền toàn bộ các ô trong bảng tính sang màu vàng dạ quang để làm nổi bật các con số kinh doanh của chuỗi cửa hàng",
            "Xóa bỏ hoàn toàn thanh tiêu đề dòng đầu tiên của bảng dữ liệu để các con số tự do di chuyển lên sát mép trên màn hình"
        ],
        [
            "Đúng. Vì nguyên tắc bảo toàn dữ liệu nguồn (Data Immutability): luôn nhân bản dữ liệu thô sang tab làm việc (`02_Clean_Data`) và giữ nguyên `01_Raw_Data` làm nguồn đối soát kiểm toán (Single Source of Truth).",
            "Sai. Vì xóa dòng trực tiếp trên dữ liệu thô phá hủy dữ liệu nguồn, làm mất khả năng đối soát.",
            "Sai. Vì đổi màu nền không có giá trị kỹ thuật trong quy trình tiền xử lý dữ liệu.",
            "Sai. Vì xóa dòng tiêu đề làm mất định danh trường dữ liệu, khiến các hàm và Pivot Table không hoạt động được."
        ]
    ),
    (
        10,
        "Cột `Product_Info` của CellphoneS chứa chuỗi `IPHONE16-BLACK-128GB` (Dòng máy - Màu sắc - Dung lượng). Công cụ nào giúp phân rã tự động thành 3 cột độc lập?",
        [
            "Sử dụng công cụ Split text to columns trên Google Sheets với ký tự phân tách tùy biến là dấu gạch ngang (-)",
            "Dùng công cụ Find and Replace tìm kiếm toàn bộ dấu gạch ngang (-) rồi thay thế bằng một khoảng cách trắng duy nhất",
            "Gõ tay lại toàn bộ các giá trị thuộc tính sang ba cột mới bên cạnh cho toàn bộ hàng nghìn giao dịch trong bảng",
            "Chèn thêm ba cột rỗng rồi kéo sao chép nguyên vẹn chuỗi IPHONE16-BLACK-128GB sang cả ba cột vừa tạo mới"
        ],
        [
            "Đúng. Vì Split text to columns (hoặc hàm SPLIT) với dấu phân cách `-` tách chuỗi chuẩn hóa thành 3 trường thuộc tính riêng biệt: Model, Color, Storage.",
            "Sai. Vì thay bằng dấu cách chỉ biến đổi chữ trong 1 ô, không tách được thành các cột độc lập.",
            "Sai. Vì nhập thủ công cực kỳ chậm, tốn công sức và dễ mắc lỗi gõ sai nghiêm trọng.",
            "Sai. Vì sao chép nguyên chuỗi cũ sang 3 cột không phân rã được từng thành phần thuộc tính."
        ]
    ),
    (
        10,
        "Để tính Doanh thu thuần (Net Revenue) cho từng dòng giao dịch bán lẻ tại CellphoneS, công thức đại số nào được thiết lập chính xác nhất?",
        [
            "Doanh thu thuần = Doanh thu gộp (Gross Revenue) trừ đi Tiền giảm giá (Discount) trừ đi Giá trị hàng trả lại (Returns)",
            "Doanh thu thuần = Doanh thu gộp cộng dồn với Tiền giảm giá và cộng thêm toàn bộ Giá trị hàng trả lại của khách hàng",
            "Doanh thu thuần = Doanh thu gộp nhân với tỷ lệ thuế giá trị gia tăng rồi chia đều cho số lượng sản phẩm bán ra trong đơn",
            "Doanh thu thuần = Doanh thu gộp chia cho Giá vốn hàng bán rồi nhân với một trăm phần trăm theo quy chuẩn kế toán"
        ],
        [
            "Đúng. Vì Doanh thu thuần = Doanh thu gộp - Các khoản giảm trừ (Giảm giá, Chiết khấu, Trả lại) phản ánh dòng tiền thực tế doanh nghiệp được hưởng.",
            "Sai. Vì giảm giá và trả lại là các khoản giảm trừ doanh thu, không được cộng thêm vào doanh thu gộp.",
            "Sai. Vì thuế VAT là nghĩa vụ nộp ngân sách nhà nước, không phải công thức tính doanh thu thuần bán lẻ.",
            "Sai. Vì chia cho giá vốn là công thức tính tỷ số doanh thu/giá vốn, không ra doanh thu thuần."
        ]
    ),
    (
        10,
        "Tại CellphoneS, Lợi nhuận gộp (Gross Profit) của từng đơn hàng được xác định bằng công thức nào trên bảng tính Google Sheets?",
        [
            "Lợi nhuận gộp = Doanh thu thuần (Net Revenue) trừ đi Giá vốn hàng bán tương ứng của đơn hàng (COGS)",
            "Lợi nhuận gộp = Doanh thu thuần cộng thêm toàn bộ Giá vốn hàng bán của các sản phẩm có trong đơn hàng đó",
            "Lợi nhuận gộp = Doanh thu thuần chia cho Giá vốn hàng bán rồi trừ đi một trăm phần trăm chi phí vận hành quán",
            "Lợi nhuận gộp = Giá vốn hàng bán trừ đi Doanh thu thuần của đơn hàng theo quy chuẩn thống kê tài chính quốc tế"
        ],
        [
            "Đúng. Vì Lợi nhuận gộp (Gross Profit) = Doanh thu thuần - Giá vốn hàng bán (`Net Revenue - COGS`), đo lường phần thặng dư sau khi trang trải chi phí mua hàng.",
            "Sai. Vì giá vốn là chi phí xuất kho, bắt buộc phải trừ khỏi doanh thu thuần.",
            "Sai. Vì công thức chia rồi trừ 100% là công thức tính Markup, không ra số tiền lãi gộp tuyệt đối.",
            "Sai. Vì lấy giá vốn trừ doanh thu sẽ tính ngược ra số âm."
        ]
    ),
    (
        10,
        "Để phân tích cơ cấu doanh thu đa chiều theo Kênh bán lẻ (Rows) và Nhóm sản phẩm (Columns) tại CellphoneS, công cụ nào thao tác nhanh và tối ưu nhất?",
        [
            "Sử dụng bảng tổng hợp Pivot Table kéo trường Channel vào Rows, Category vào Columns và Net_Revenue vào Values",
            "Viết tay năm mươi công thức hàm SUMIFS lồng nhau trên một trang tính trắng rỗng và gõ cứng tên các danh mục",
            "Dùng bộ lọc Filter lọc từng kênh bán lẻ rồi dùng máy tính cầm tay ghi chép từng con số tổng ra sổ tay cá nhân",
            "Chụp ảnh màn hình các hóa đơn bán lẻ rồi dán vào trang tính để người xem tự cộng nhẩm số tiền của từng nhóm"
        ],
        [
            "Đúng. Vì Pivot Table là công cụ phân tích khám phá ma trận đa chiều (Cross-tabulation) nhanh nhất, tự động tính tổng đa điều kiện chỉ bằng thao tác kéo thả.",
            "Sai. Vì viết tay 50 hàm SUMIFS tốn nhiều thời gian và khó bảo trì khi có danh mục mới.",
            "Sai. Vì lọc thủ công và chép sổ tay là quy trình lạc hậu, triệt tiêu tính tự động hóa của bảng tính.",
            "Sai. Vì chụp ảnh hóa đơn không tạo ra báo cáo tổng hợp dữ liệu có thể tính toán được."
        ]
    ),
    (
        10,
        "Khi phát hiện kênh sàn TMĐT của CellphoneS có doanh thu tăng 40% nhưng tỷ lệ chiết khấu bình quân lên tới 18%, chỉ số nào phản ánh mức độ hao tổn lợi nhuận?",
        [
            "Tỷ lệ chiết khấu trên doanh thu (Discount Rate = Total Discount / Gross Revenue) và Biên lợi nhuận gộp sau chiết khấu",
            "Số lượng tin nhắn trả lời tự động của gian hàng trên sàn thương mại điện tử gửi tới khách hàng trong tuần qua",
            "Số lượng nhân sự đóng gói hàng hóa của kho tổng CellphoneS làm việc vào các ngày nghỉ lễ cuối tuần",
            "Điểm số đánh giá chất lượng kết nối mạng internet của các chi nhánh cửa hàng bán lẻ trên toàn quốc"
        ],
        [
            "Đúng. Vì Discount Rate (Tỷ lệ chiết khấu) đo lường mức độ giảm giá; kết hợp Biên lợi nhuận gộp (Gross Margin) chỉ ra rõ ràng việc giảm giá quá đà trên sàn TMĐT đang ăn mòn biên lợi nhuận của doanh nghiệp.",
            "Sai. Vì số tin nhắn tự động là thông số vận hành chăm sóc khách hàng, không đo lường hao tổn tài chính.",
            "Sai. Vì số nhân sự đóng gói không đo lường tỷ lệ giảm trừ doanh thu.",
            "Sai. Vì chất lượng mạng internet không liên quan đến chính sách chiết khấu giá bán."
        ]
    ),
    (
        10,
        "Để thiết kế tầng trên cùng của trang `04_Dashboard_Report` CellphoneS đạt chuẩn trực quan điều hành, 4 thẻ chỉ số KPI then chốt nào nên được lựa chọn?",
        [
            "Tổng Doanh thu thuần (Net Revenue), Lợi nhuận gộp (Gross Profit), Biên lợi nhuận gộp (Gross Margin) và Số lượng đơn hàng (Orders)",
            "Số lượt thích trang mạng xã hội, Số lượng bình luận khen ngợi, Chiều cao quầy thu ngân và Số lượng bóng đèn led chiếu sáng",
            "Toàn bộ bảng dữ liệu chi tiết gồm mười nghìn dòng giao dịch bán lẻ được hiển thị co cụm lại trong một khung nhỏ ở góc trên",
            "Bốn bức ảnh chụp chân dung của bốn nhân viên bán hàng xuất sắc nhất tháng được đóng khung mạ vàng lấp lánh"
        ],
        [
            "Đúng. Vì bộ 4 thẻ KPI kinh điển này bao quát trọn vẹn sức khỏe kinh doanh: Quy mô doanh số (Revenue), Hiệu quả sinh lời (Gross Profit & Gross Margin) và Khối lượng giao dịch (Orders).",
            "Sai. Vì lượt thích, bình luận và bóng đèn là các chỉ số phù phiếm và thông số cơ sở vật chất, không phải KPI tài chính điều hành.",
            "Sai. Vì nhồi 10.000 dòng dữ liệu thô lên Dashboard gây tê liệt giao diện và phá vỡ cấu trúc tổng quan.",
            "Sai. Vì ảnh chân dung nhân viên là việc của bảng tin nội bộ, không thuộc Dashboard tài chính của Ban Giám đốc."
        ]
    ),
    (
        10,
        "Để Ban Giám đốc CellphoneS có thể lọc xem báo cáo Dashboard theo từng `Quý` hoặc từng `Kênh bán lẻ`, công cụ tương tác nào cần được tích hợp trên Google Sheets?",
        [
            "Chèn công cụ lọc Slicer liên kết trực tiếp với bảng dữ liệu nguồn sạch và đặt ở vị trí thuận tiện trên thanh điều hướng",
            "Mỗi lần lãnh đạo muốn xem quý mới thì yêu cầu chuyên viên trực sẵn mở công cụ Chart editor để sửa lại toàn bộ vùng dải ô",
            "Tạo thêm mười hai trang tính độc lập cho mười hai tháng rồi hướng dẫn ban giám đốc tự chuyển tab khi muốn so sánh số liệu",
            "Khóa cố định trang tính ở Quý 1 và từ chối các yêu cầu xem số liệu của các quý khác để bảo vệ tính bất biến của dữ liệu"
        ],
        [
            "Đúng. Vì Slicer (Bộ lọc tương tác trực quan) cho phép người dùng tự bấm chọn Quý/Kênh để toàn bộ biểu đồ và thẻ KPI tự động cập nhật mượt mà theo đúng lựa chọn.",
            "Sai. Vì sửa tay thủ công mỗi lần xem báo cáo là quy trình lạc hậu, tốn kém thời gian của lãnh đạo.",
            "Sai. Vì tạo 12 tab rời làm phân mảnh báo cáo và khó so sánh xu hướng liên tục.",
            "Sai. Vì từ chối hiển thị dữ liệu quý khác đi ngược lại mục tiêu cung cấp thông tin phân tích điều hành."
        ]
    ),
    (
        10,
        "Trên Dashboard CellphoneS, để thể hiện đồng thời **Doanh thu thuần (hàng chục tỷ đồng)** và **Biên lợi nhuận gộp (phần trăm %)** qua 12 tháng, loại biểu đồ nào chuẩn nhất?",
        [
            "Biểu đồ kết hợp trục kép (Combo Chart): Cột biểu diễn Doanh thu theo trục trái, Đường biểu diễn Biên gộp theo trục phải",
            "Biểu đồ hình tròn chia thành 24 lát cắt đại diện cho cả doanh thu và biên lợi nhuận của 12 tháng trên cùng một vòng tròn",
            "Biểu đồ cột xếp chồng cộng gộp trực tiếp số tiền hàng chục tỷ đồng với số phần trăm biên lợi nhuận thành một cột duy nhất",
            "Biểu đồ phân tán chỉ vẽ các điểm chấm rời rạc của riêng doanh thu và bỏ qua hoàn toàn số liệu biên lợi nhuận gộp"
        ],
        [
            "Đúng. Vì Combo Chart trục kép (Dual-axis Combo Chart) giải quyết hoàn hảo bài toán hiển thị hai đại lượng có đơn vị đo khác nhau (Tiền tệ vs Tỷ lệ %) trên cùng chuỗi thời gian mà không làm bẹp đường tỷ lệ.",
            "Sai. Vì biểu đồ tròn 24 lát cắt gây rối loạn thị giác cực độ và không thể hiện được chuỗi xu hướng thời gian.",
            "Sai. Vì cộng tiền tệ (tỷ đồng) với tỷ lệ phần trăm (%) là sai lầm cơ bản về đơn vị đo lường.",
            "Sai. Vì biểu đồ phân tán bỏ mất chiều biên lợi nhuận, không trả lời được mối tương quan giữa doanh thu và khả năng sinh lời."
        ]
    ),
    (
        10,
        "Khi phân tích Top 5 sản phẩm đóng góp lợi nhuận gộp lớn nhất tại CellphoneS, loại biểu đồ nào hỗ trợ so sánh độ dài trực quan và đọc tên sản phẩm dễ nhất?",
        [
            "Biểu đồ thanh ngang (Horizontal Bar Chart) được sắp xếp theo thứ tự giảm dần từ sản phẩm cao nhất xuống thấp nhất",
            "Biểu đồ hình vành khuyên (Donut Chart) với 5 lát cắt có kích thước gần bằng nhau xoay quanh một khoảng trống ở giữa",
            "Biểu đồ đường nối liền 5 sản phẩm với nhau theo thứ tự mã số sản phẩm từ nhỏ đến lớn trên trục tọa độ nằm ngang",
            "Biểu đồ mạng nhện (Radar Chart) với 5 góc nhọn tượng trưng cho 5 sản phẩm kinh doanh của chuỗi cửa hàng bán lẻ"
        ],
        [
            "Đúng. Vì Biểu đồ thanh ngang (Horizontal Bar Chart) có trục tung chứa nhãn tên sản phẩm nằm ngang tự nhiên (không bị nghiêng chữ), sắp xếp giảm dần giúp so sánh độ dài chính xác nhất.",
            "Sai. Vì Donut Chart khó so sánh độ chênh lệch giữa các lát cắt có giá trị xấp xỉ nhau.",
            "Sai. Vì biểu đồ đường dùng cho chuỗi thời gian liên tục, không dùng cho danh mục sản phẩm rời rạc.",
            "Sai. Vì Radar Chart dùng để so sánh đa tiêu chí của một đối tượng, không tối ưu cho việc xếp hạng doanh thu sản phẩm."
        ]
    ),
    (
        10,
        "Trong bước đúc kết giải pháp kinh doanh tại CellphoneS, cấu trúc một Đề xuất hành động thực tế (Actionable Recommendation) bắt buộc phải thỏa mãn tiêu chí nào?",
        [
            "Nêu rõ hành động cụ thể cần làm, Bộ phận chịu trách nhiệm thực thi, Kỳ vọng kết quả định lượng và Mốc thời gian hoàn thành",
            "Chỉ cần đưa ra lời khuyên chung chung rằng toàn thể nhân viên công ty cần phải nỗ lực cố gắng làm việc chăm chỉ hơn nữa",
            "Yêu cầu ban giám đốc phải sa thải ngay lập tức toàn bộ các nhân sự thuộc bộ phận bán hàng của các kênh có doanh thu thấp",
            "Đề xuất chi ra toàn bộ số tiền lợi nhuận của cả năm để tổ chức một chuyến du lịch vòng quanh thế giới cho cả công ty"
        ],
        [
            "Đúng. Vì đề xuất hành động chuẩn quản trị (Actionable Recommendation) phải theo chuẩn S.M.A.R.T: Hành động rõ ràng (What), Người chịu trách nhiệm (Who), Tác động định lượng kỳ vọng (Expected Impact) và Thời hạn (Deadline).",
            "Sai. Vì kêu gọi chung chung sáo rỗng không thể biến thành hành động vận hành cụ thể.",
            "Sai. Vì sa thải cảm tính không giải quyết được vấn đề cơ cấu sản phẩm và chính sách giá.",
            "Sai. Vì đề xuất phi lý, không gắn với mục tiêu tối ưu hóa hiệu quả tài chính doanh nghiệp."
        ]
    ),
    (
        10,
        "Để kiểm tra tính đồng nhất của số liệu trước khi xuất bản báo cáo CellphoneS, phép đối soát chéo (Reconciliation) nào giữa các tab bắt buộc phải trùng khớp 100%?",
        [
            "Tổng Doanh thu thuần trên tab 02_Clean_Data phải bằng đúng Tổng Doanh thu trên bảng Pivot và số hiển thị trên thẻ KPI",
            "Tổng số lượng chữ cái có trong tên của các sản phẩm phải bằng đúng số lượng chữ số có trong mã số thuế của công ty",
            "Số lượng dòng của bảng dữ liệu sạch bắt buộc phải bằng đúng số tuổi của người lập bảng báo cáo nhân với mười lần",
            "Số tiền doanh thu của kênh bán hàng trực tiếp tại cửa hàng bắt buộc phải bằng đúng số tiền doanh thu của kênh sàn TMĐT"
        ],
        [
            "Đúng. Vì tính toàn vẹn dữ liệu (Data Integrity): Số liệu trên thẻ KPI điều hành phải khớp chính xác từng đồng với tổng bảng phân tích Pivot và tổng cột dữ liệu sạch `02_Clean_Data`, không được phép có độ lệch.",
            "Sai. Vì đếm chữ cái tên sản phẩm với mã số thuế là phép so sánh vô nghĩa, phi học thuật.",
            "Sai. Vì số dòng phụ thuộc vào giao dịch thực tế, không liên quan đến tuổi tác người lập báo cáo.",
            "Sai. Vì doanh thu giữa các kênh bán hàng phụ thuộc vào thị trường, không bắt buộc phải bằng nhau."
        ]
    ),
    (
        10,
        "Khi hoàn thiện trang tính báo cáo CellphoneS, thao tác định dạng thẩm mỹ chuyên nghiệp nào giúp giao diện bảng tính trở nên sáng sủa như một ứng dụng phần mềm?",
        [
            "Ẩn đường lưới bảng tính mặc định (View -> bỏ tích Gridlines), tạo khối thẻ màu trắng trên nền xám nhạt và căn lề số liệu chuẩn",
            "Tô màu nền của toàn bộ bảng tính sang màu đỏ rực rỡ và đổi toàn bộ màu chữ của các con số sang màu vàng dạ quang",
            "Bật toàn bộ các đường kẻ khung viền dày màu đen quanh từng ô và in đậm nghiêng toàn bộ các văn bản có trong trang tính",
            "Chèn thêm 20 hình ảnh động các nhân vật hoạt hình nhảy múa vào giữa các biểu đồ để tạo không khí vui nhộn khi làm việc"
        ],
        [
            "Đúng. Vì chuẩn thiết kế Dashboard chuyên nghiệp: tắt Gridlines thừa, dùng tông màu nền trung tính (xám nhạt `#F8FAFC`), đặt các thẻ phân tích trên nền trắng có bo góc và căn phải cột số, căn trái cột chữ tạo cảm giác thanh lịch, hiện đại.",
            "Sai. Vì phối màu đỏ vàng tương phản gắt làm đau mắt người xem và vi phạm thẩm mỹ giao diện.",
            "Sai. Vì kẻ viền đen dày mọi ô tạo ra Chart Junk nặng nề, làm rối mắt người đọc.",
            "Sai. Vì ảnh hoạt hình nhảy múa gây mất tập trung và phá vỡ tính trang trọng của báo cáo quản trị."
        ]
    ),
    (
        10,
        "Khi phát hiện có sự sai lệch giữa số liệu Doanh thu trên thẻ KPI (`52 tỷ`) và số liệu trên biểu đồ (`48 tỷ`), bước truy vết lỗi kỹ thuật nào cần thực hiện ngay?",
        [
            "Kiểm tra xem biểu đồ có đang trỏ nhầm vùng nguồn dữ liệu hoặc thẻ KPI có bị lọc sót một điều kiện nào so với Pivot hay không",
            "Dùng công cụ vẽ hình chữ nhật màu trắng đè lên con số 52 tỷ rồi gõ tay con số 48 tỷ lên trên để hai bên tự động khớp số",
            "Tuyên bố cuộc họp báo cáo kết quả kinh doanh bị hủy bỏ vĩnh viễn và không bao giờ lập lại bảng báo cáo này nữa",
            "Tự động cộng thêm 4 tỷ đồng vào tài khoản ngân hàng của chi nhánh để bù đắp cho con số chênh lệch phát hiện trên biểu đồ"
        ],
        [
            "Đúng. Vì lệch số liệu giữa KPI Card và Biểu đồ là lỗi kỹ thuật kinh điển do: (1) Khác vùng nguồn (Data Range mismatch), hoặc (2) Khác bộ lọc (Filter mismatch: một bên lọc đơn hoàn thành, một bên quên lọc cộng cả đơn hủy).",
            "Sai. Vì vẽ đè số liệu là hành vi gian lận số liệu, trốn tránh lỗi kỹ thuật.",
            "Sai. Vì hủy cuộc họp là thái độ thiếu trách nhiệm trong xử lý sự cố kỹ thuật.",
            "Sai. Vì đây là lệch số liệu hiển thị trên phần mềm, không phải chuyển tiền ngân hàng."
        ]
    ),
    (
        10,
        "Trong bài toán CellphoneS, nhóm sản phẩm Phụ kiện có doanh thu nhỏ nhưng biên lợi nhuận gộp lên tới `45%`. Đề xuất kinh doanh chiến lược nào khai thác tối đa điểm mạnh này?",
        [
            "Áp dụng chính sách Bán kèm (Cross-sell / Bundling): mua điện thoại được giảm giá 20% khi mua kèm gói phụ kiện ốp lưng và sạc nhanh",
            "Ngừng kinh doanh toàn bộ các dòng sản phẩm điện thoại di động thông minh để dồn một trăm phần trăm vốn sang bán riêng phụ kiện",
            "Tăng giá bán của toàn bộ các sản phẩm phụ kiện lên gấp mười lần để kiếm được nhiều lợi nhuận hơn từ các khách hàng quen thuộc",
            "Giấu kín toàn bộ các sản phẩm phụ kiện vào trong kho kín và chỉ bán cho những khách hàng nào có thẻ căn cước công dân gắn chip"
        ],
        [
            "Đúng. Vì chiến lược Cross-selling (Gói combo bán kèm phụ kiện khi mua smartphone) tận dụng lưu lượng khách mua máy lớn để kéo doanh số phụ kiện biên dày, vừa tăng giá trị đơn hàng AOV vừa tối ưu hóa lợi nhuận gộp toàn chuỗi.",
            "Sai. Vì bỏ điện thoại sẽ làm mất đi phễu hút khách hàng cốt lõi của chuỗi bán lẻ công nghệ.",
            "Sai. Vì tăng giá gấp 10 lần sẽ đẩy khách hàng sang mua trên các sàn TMĐT giá rẻ.",
            "Sai. Vì giấu hàng vào kho làm tê liệt hoạt động bán hàng phụ kiện."
        ]
    ),
    (
        10,
        "Để tính toán tỷ lệ phần trăm đóng góp doanh thu của từng ngành hàng trên tổng doanh thu toàn chuỗi CellphoneS, công thức nào được áp dụng chuẩn xác?",
        [
            "Sử dụng công thức =Doanh_thu_nganh / $Doanh_thu_tong kết hợp khóa cố định ô tổng bằng dấu đô la ($) và định dạng %",
            "Sử dụng công thức =Doanh_thu_nganh * $Doanh_thu_tong để nhân đôi giá trị doanh thu của ngành hàng với tổng doanh thu",
            "Sử dụng công thức =Doanh_thu_tong - Doanh_thu_nganh để xác định tỷ lệ phần trăm đóng góp của ngành hàng đó trong toàn kỳ",
            "Sử dụng công thức =AVERAGE(Doanh_thu_nganh, Doanh_thu_tong) để tính tỷ số đóng góp bình quân của ngành hàng trong tháng"
        ],
        [
            "Đúng. Vì Tỷ trọng đóng góp `% Share = Category_Revenue / Total_Revenue`; khóa tuyệt đối ô tổng `$Total_Revenue` bằng ký hiệu `$` giúp khi sao chép công thức xuống dưới mẫu số không bị trôi dòng.",
            "Sai. Vì phép nhân hai khoản tiền không tạo ra tỷ số phần trăm đóng góp.",
            "Sai. Vì phép trừ tính ra doanh thu của các ngành hàng còn lại, không phải tỷ lệ phần trăm.",
            "Sai. Vì trung bình cộng hai số không đo lường được tỷ trọng cơ cấu danh mục."
        ]
    ),
    (
        10,
        "Khi hoàn thành dự án phân tích CellphoneS, việc lập tài liệu 'Nhật ký thay đổi và cấu trúc dữ liệu' (Project Documentation) nhằm mục đích trọng tâm nào?",
        [
            "Giúp đồng nghiệp hoặc người kế nhiệm hiểu rõ nguồn gốc dữ liệu, logic công thức và có thể vận hành, cập nhật tệp trong tương lai",
            "Để tệp bảng tính có dung lượng lưu trữ nặng hơn nhằm gây ấn tượng về độ phức tạp với các phòng ban khác trong công ty",
            "Để nộp cho các cơ quan thanh tra nhà nước kiểm tra xem công ty có sử dụng phần mềm có bản quyền hay không",
            "Chỉ là thủ tục hình thức không cần thiết và chuyên viên phân tích có thể bỏ qua bước này để đi về nhà sớm hơn"
        ],
        [
            "Đúng. Vì tài liệu hóa dự án (Project Documentation / README / Data Dictionary) đảm bảo tính chuyển giao (Maintainability & Scalability), giúp tổ chức không bị phụ thuộc vào một cá nhân duy nhất khi vận hành hệ thống báo cáo.",
            "Sai. Vì tài liệu hóa để tăng tính minh bạch, không phải để làm nặng tệp gây ấn tượng ảo.",
            "Sai. Vì tài liệu dự án phục vụ quản trị nội bộ doanh nghiệp, không phải hồ sơ thanh tra bản quyền.",
            "Sai. Vì thiếu tài liệu sẽ biến dự án thành 'Hộp đen' (Black Box), không ai dám sửa đổi hoặc cập nhật sau này."
        ]
    ),

    # ==================== 15 CÂU PHÂN TÍCH (difficulty = 11) ====================
    (
        11,
        "Số liệu thực hành CellphoneS cho thấy: Kênh sàn Shopee có Doanh thu tăng trưởng `+55%` nhưng Lợi nhuận gộp của kênh này lại giảm `-8%`. Phân tích căn nguyên kinh doanh?",
        [
            "Doanh nghiệp lạm dụng khuyến mại sâu và gánh chịu mức phí sàn tăng cao (Phí sàn, voucher, hoa hồng), biến tăng trưởng thành bán lỗ",
            "Do người tiêu dùng mua hàng trên sàn Shopee có thói quen trả tiền bằng tiền mặt cũ rách làm giảm giá trị tiền tệ của doanh nghiệp",
            "Do thuật toán máy chủ của sàn Shopee bí mật chuyển bớt số tiền lợi nhuận của CellphoneS sang tài khoản của các gian hàng nước ngoài",
            "Hiện tượng này hoàn toàn bình thường vì trong thương mại điện tử doanh thu tăng thì lợi nhuận luôn luôn bắt buộc phải sụt giảm"
        ],
        [
            "Đúng. Vì bẫy tăng trưởng ảo trên sàn TMĐT: Chạy theo GMV/Doanh thu bằng cách giảm giá sốc kết hợp chi trả phí hoa hồng sàn (Take rate 8%–12%) và tài trợ voucher làm chi phí vượt quá biên lợi nhuận, dẫn tới càng bán nhiều càng hụt lãi.",
            "Sai. Vì tiền tệ được đối soát điện tử chuẩn xác, không có chuyện tiền cũ rách làm giảm giá trị.",
            "Sai. Vì sàn TMĐT đối soát theo hợp đồng kinh tế minh bạch, không tự ý chuyển tiền sang gian hàng khác.",
            "Sai. Vì tăng trưởng lành mạnh đòi hỏi doanh thu và lợi nhuận phải cùng tăng, không bắt buộc phải giảm."
        ]
    ),
    (
        11,
        "Tại sao trong quy trình 5 bước giải quyết bài toán kinh doanh, việc nhảy cóc từ 'Dữ liệu thô' sang thẳng 'Dựng Dashboard' mà bỏ qua 'Bước làm sạch dữ liệu' lại là sai lầm chết người?",
        [
            "Hiệu ứng 'Rác vào - Rác ra' (Garbage In, Garbage Out): dữ liệu bẩn dẫn đến biểu đồ sai lệch, khiến ban lãnh đạo ra các quyết định sai lầm tai hại",
            "Làm cho phần mềm Google Sheets tự động kích hoạt chế độ tự hủy và xóa toàn bộ các tệp tin hiện có trên máy tính của người dùng",
            "Làm cho toàn bộ các nhân viên bán hàng của chuỗi cửa hàng CellphoneS bị mất toàn bộ số tiền thưởng lương tháng thứ mười ba",
            "Không có tác hại nào vì các phần mềm máy tính hiện đại có trí tuệ nhân tạo tự động sửa sạch mọi lỗi dữ liệu mà không cần con người"
        ],
        [
            "Đúng. Vì nguyên lý GIGO (Garbage In, Garbage Out): Nếu dữ liệu thô chứa đơn trùng, ngày sai, tiền dạng chuỗi văn bản thì Dashboard vẽ ra sẽ phản ánh số liệu méo mó; lãnh đạo dựa vào đó ra quyết định chiến lược sẽ gây tổn thất tiền tỷ.",
            "Sai. Vì Google Sheets không có chế độ tự hủy tệp tin.",
            "Sai. Vì sai lầm phân tích tác động đến quyết định kinh doanh chứ không tự động trừ tiền thưởng nhân viên.",
            "Sai. Vì phần mềm chỉ vẽ đúng những gì được nạp vào, không tự sửa sạch dữ liệu nghiệp vụ thay con người."
        ]
    ),
    (
        11,
        "Khi phân tích ma trận Kênh bán lẻ và Ngành hàng, chuyên viên nhận thấy dòng sản phẩm Phụ kiện bán tại Cửa hàng có `Biên gộp = 48%`, nhưng bán trên Sàn Shopee chỉ đạt `Biên gộp = 22%`. Phân tích lý do chênh lệch?",
        [
            "Trên sàn TMĐT phải cạnh tranh giá khốc liệt với hàng giá rẻ và chịu thêm 12%–15% phí sàn/vận chuyển, trong khi tại cửa hàng bán được giá niêm yết đầy đủ",
            "Do nhân viên kho hàng tại các cửa hàng vật lý đã bí mật tráo đổi phụ kiện cao cấp thành phụ kiện giá rẻ khi gửi hàng lên sàn Shopee",
            "Do khách hàng mua sắm trên sàn Shopee luôn bắt buộc phải được tặng kèm một chiếc xe máy điện khi mua một chiếc ốp lưng điện thoại",
            "Vì các sản phẩm phụ kiện bán tại cửa hàng được làm bằng vàng thật còn phụ kiện bán trên sàn Shopee được làm bằng chất liệu giấy bìa"
        ],
        [
            "Đúng. Vì đặc thù kênh bán: Sàn TMĐT là chiến trường cạnh tranh giá mở (Price Transparency), người bán buộc phải giảm giá sâu để giành giỏ hàng (Buy Box) cộng với phí sàn cao; trong khi tại siêu thị, khách mua máy sẵn sàng mua phụ kiện giá niêm yết để được phục vụ ngay.",
            "Sai. Vì hàng hóa xuất từ cùng một tổng kho tiêu chuẩn, không có chuyện tráo hàng giả.",
            "Sai. Vì mua ốp lưng tặng xe máy là chính sách hoang đường, không tồn tại trong bán lẻ.",
            "Sai. Vì phụ kiện cùng tiêu chuẩn chất lượng của hãng, không có chuyện làm bằng vàng hay giấy bìa."
        ]
    ),
    (
        11,
        "Một bảng Pivot Table phân tích CellphoneS hiển thị tổng doanh thu toàn chuỗi là `68,5 tỷ đồng`, nhưng khi tính tổng bằng hàm `=SUM(02_Clean_Data!G2:G)` lại ra con số `72,0 tỷ đồng`. Nguyên nhân lệch số nào có khả năng nhất?",
        [
            "Bảng Pivot Table đang có một trường lọc ẩn (Report Filter) loại trừ một số trạng thái đơn hàng (như đơn Đã hủy hoặc Hoàn trả) mà hàm SUM chưa loại trừ",
            "Do phần mềm Google Sheets tự động lấy bớt 3,5 tỷ đồng tiền doanh thu của bảng Pivot Table để đóng thuế thu nhập cá nhân cho người dùng",
            "Do bảng Pivot Table chỉ có khả năng tính toán được tối đa số tiền dưới năm mươi tỷ đồng, nếu vượt quá thì sẽ tự động cắt bớt số liệu",
            "Do máy tính của người dùng bị nhiễm virus ăn mòn số liệu khiến cho các con số trên bảng Pivot Table bị teo nhỏ lại theo thời gian"
        ],
        [
            "Đúng. Vì chênh lệch giữa Pivot và SUM thường bắt nguồn từ bộ lọc: Pivot Table có bộ lọc `Filters: Status = Hoàn thành` (loại 3,5 tỷ đơn hủy/trả), trong khi hàm SUM tham chiếu nguyên cột G chưa áp dụng điều kiện lọc nên cộng gộp cả các đơn không thành công.",
            "Sai. Vì Google Sheets không tự ý trích tiền đóng thuế.",
            "Sai. Vì Pivot Table tính toán được hàng trăm tỷ đồng bình thường, không có giới hạn 50 tỷ.",
            "Sai. Vì giải thích bằng virus ăn mòn số liệu là ngụy biện thiếu hiểu biết kỹ thuật."
        ]
    ),
    (
        11,
        "Khi xây dựng biểu đồ Pareto phân tích đóng góp doanh thu của 100 mã phụ kiện CellphoneS, đường cong tích lũy (Cumulative Line) chạm mốc 80% ngay tại mã thứ 18. Insight quản trị hàng tồn kho là gì?",
        [
            "Chỉ 18 mã hàng chủ lực tạo ra 80% doanh thu (Nhóm A); cần ưu tiên nguồn vốn dự trữ tồn kho cho 18 mã này và tinh giản 82 mã hàng đuôi dài bán chậm",
            "Nên loại bỏ hoàn toàn 18 mã hàng này ra khỏi danh mục kinh doanh để nhường chỗ cho 82 mã hàng còn lại có cơ hội phát triển doanh số",
            "Doanh nghiệp cần chia đều ngân sách nhập hàng thành 100 phần bằng nhau cho cả 100 mã sản phẩm bất kể sức mua của thị trường như thế nào",
            "Đây là lỗi tính toán ngẫu nhiên của biểu đồ và chuyên viên phân tích nên đổi sang vẽ biểu đồ hình tròn để không còn nhìn thấy mốc 80%"
        ],
        [
            "Đúng. Vì nguyên lý quản trị tồn kho ABC dựa trên Pareto: 18% mã hàng tạo ra 80% doanh thu là nhóm hàng trọng yếu (Class A) cần kiểm soát nghiêm ngặt tránh đứt hàng (Stock-out); còn lại nhóm hàng đuôi dài (Long-tail) cần tinh giản để giải phóng vốn lưu động.",
            "Sai. Vì loại bỏ 18 mã chủ lực sẽ làm bốc hơi 80% doanh thu của ngành phụ kiện.",
            "Sai. Vì chia đều vốn nhập hàng cho hàng bán chậm sẽ gây ứ đọng vốn và tồn kho chết (Dead stock).",
            "Sai. Vì đây là quy luật kinh tế học chuẩn mực, không phải lỗi tính toán ngẫu nhiên."
        ]
    ),
    (
        11,
        "Chi nhánh CellphoneS Cầu Giấy có Doanh thu tháng đạt `15 tỷ` (vượt 25% mục tiêu), nhưng Lợi nhuận thuần chỉ đạt `200 triệu` (hụt 40% chỉ tiêu). Bóc tách nguyên nhân nào chỉ rõ vấn đề?",
        [
            "Chi nhánh chi quá tay cho tiền quảng cáo cục bộ và chạy đua doanh số bằng các đơn hàng xả kho chiết khấu sâu không có lợi nhuận",
            "Khách hàng tại khu vực Cầu Giấy luôn mang theo máy đếm tiền giả khi đi mua sắm tại cửa hàng của chi nhánh CellphoneS",
            "Nhân viên bán hàng của chi nhánh Cầu Giấy đã tự động mang toàn bộ số tiền lãi của cửa hàng đi mua cổ phiếu chứng khoán",
            "Thời tiết tại quận Cầu Giấy có độ ẩm không khí quá cao làm cho các con số lợi nhuận bị bay hơi một phần vào trong không khí"
        ],
        [
            "Đúng. Vì hiện tượng 'Tăng trưởng rỗng' (Unprofitable Volume Growth): Quản lý chi nhánh quá chú trọng KPI doanh thu thô nên tung chiết khấu kịch khung và đốt ngân sách tiếp thị cục bộ để kéo đơn, dẫn tới doanh số vượt đỉnh nhưng lợi nhuận ròng rơi tự do.",
            "Sai. Vì suy diễn khách mang tiền giả là thiếu căn cứ thực tế.",
            "Sai. Vì dòng tiền được kiểm soát qua tài khoản ngân hàng tập trung của công ty, nhân viên không thể tự ý mang đi đầu tư.",
            "Sai. Vì độ ẩm không khí không làm bay hơi số liệu kế toán."
        ]
    ),
    (
        11,
        "Một bảng dữ liệu xuất thô của CellphoneS có 150 đơn hàng bị lỗi ngày đặt hàng dạng `#VALUE!` do hệ thống POS bị mất kết nối thời gian. Giải pháp làm sạch chuyên nghiệp nào cần áp dụng?",
        [
            "Đối soát chéo với nhật ký giao dịch máy chủ (Server Transaction Logs) để phục hồi ngày giờ chuẩn xác trước khi đưa vào phân tích",
            "Xóa bỏ vĩnh viễn 150 đơn hàng này khỏi hệ thống cơ sở dữ liệu để bảng dữ liệu sạch sẽ và không còn bất kỳ dòng lỗi nào",
            "Tự động điền ngày hôm nay vào toàn bộ 150 đơn hàng bị lỗi bất kể các đơn hàng này được khách hàng đặt mua từ năm ngoái",
            "Để nguyên lỗi #VALUE! trong bảng tính và hướng dẫn ban giám đốc tự bỏ qua các dòng bị lỗi khi đọc bản báo cáo kết quả kinh doanh"
        ],
        [
            "Đúng. Vì nguyên tắc bảo toàn dữ liệu giao dịch: Các đơn hàng có giá trị tiền thật bị lỗi timestamp cần được truy vết từ logs hệ thống hoặc chứng từ xuất kho để khôi phục ngày giờ thật, tránh làm mất mát doanh thu hợp lệ.",
            "Sai. Vì xóa bỏ 150 đơn làm thất thoát doanh thu thực tế và sai lệch báo cáo tài chính.",
            "Sai. Vì điền ngày hôm nay làm đảo lộn chuỗi thời gian phân tích và bóp méo doanh thu tháng hiện tại.",
            "Sai. Vì để nguyên lỗi #VALUE! làm hỏng các công thức tính tổng và gây lỗi biểu đồ phân tích."
        ]
    ),
    (
        11,
        "Khi phân tích chi phí giao hàng của các đơn hàng bán trên ứng dụng di động CellphoneS, chuyên viên phát hiện 40% chi phí vận chuyển phát sinh từ việc 'Giao hàng hỏa tốc trong 1 giờ'. Đánh giá chiến lược?",
        [
            "Dịch vụ giao 1 giờ tạo lợi thế cạnh tranh vượt trội nhưng chi phí quá cao; cần đặt điều kiện giá trị đơn tối thiểu (>= 2 triệu) hoặc thu thêm phụ phí ship",
            "Phải cấm hoàn toàn dịch vụ giao hàng hỏa tốc ngay lập tức để tiết kiệm một trăm phần trăm chi phí vận chuyển cho doanh nghiệp",
            "Yêu cầu toàn bộ tài xế giao hàng phải chạy bộ bằng chân để giao hàng cho khách nhằm cắt giảm chi phí tiền xăng xe máy",
            "Tự động cộng thêm mười triệu đồng phụ phí vận chuyển vào mỗi đơn hàng giao hỏa tốc để buộc khách hàng phải từ bỏ dịch vụ này"
        ],
        [
            "Đúng. Vì phân tích đánh đổi (Value vs Cost Trade-off): Giao hỏa tốc 1h là vũ khí cạnh tranh giữ chân khách công nghệ, nhưng cần tối ưu hóa bằng ngưỡng đơn hàng tối thiểu (Minimum Order Value) hoặc chính sách đồng tài trợ phí ship để bảo toàn biên lợi nhuận.",
            "Sai. Vì xóa bỏ hoàn toàn dịch vụ sẽ làm mất tệp khách hàng cần máy gấp vào tay các đối thủ cạnh tranh.",
            "Sai. Vì bắt tài xế chạy bộ là yêu cầu phi nhân đạo, bất khả thi trong vận hành logistics đô thị.",
            "Sai. Vì phụ phí 10 triệu là con số vô lý sẽ giết chết dịch vụ."
        ]
    ),
    (
        11,
        "Để giải quyết triệt để bài toán tồn kho ứ đọng các dòng điện thoại đời cũ tại CellphoneS, giải pháp dữ liệu nào hỗ trợ ra quyết định thanh lý tối ưu nhất?",
        [
            "Lập ma trận Tuổi tồn kho (Aging Inventory) kết hợp Tốc độ bán (Sell-through Rate) để thiết lập các mức giảm giá xả kho bậc thang theo từng tuần",
            "Chờ đợi thêm mười năm nữa cho đến khi các dòng điện thoại đời cũ trở thành đồ cổ quý hiếm rồi bán ra thị trường với giá hàng tỷ đồng",
            "Mang toàn bộ các sản phẩm điện thoại đời cũ ra thả xuống đáy sông để không còn phải tốn tiền thuê kho bãi bảo quản sản phẩm",
            "Tự động gửi tặng miễn phí toàn bộ số điện thoại tồn kho cho các nhân viên bảo vệ của các tòa nhà lân cận chi nhánh cửa hàng"
        ],
        [
            "Đúng. Vì mô hình thanh lý dựa trên dữ liệu (Data-driven Clearance Model): phân nhóm tồn kho theo tuổi hàng (30, 60, 90, 180 ngày) và tốc độ bán để đưa ra lộ trình giảm giá bậc thang linh hoạt, vừa thu hồi vốn lưu động nhanh vừa hạn chế tối đa lỗ vốn.",
            "Sai. Vì đồ công nghệ mất giá nhanh theo thời gian (Depreciation), chờ đợi 10 năm sẽ biến thành rác điện tử vô giá trị.",
            "Sai. Vì vứt bỏ xuống sông là phá hủy tài sản doanh nghiệp và gây ô nhiễm môi trường nghiêm trọng.",
            "Sai. Vì tặng miễn phí làm mất trắng vốn đầu tư mà không thu hồi được dòng tiền."
        ]
    ),
    (
        11,
        "Tại sao trong buổi bảo vệ bài toán kinh doanh CellphoneS, việc trình bày được 'Mô hình giả định và giới hạn của dữ liệu' (Assumptions & Limitations) lại được Hội đồng đánh giá rất cao?",
        [
            "Thể hiện tư duy khoa học chín chắn, tính trung thực học thuật và giúp ban lãnh đạo thấu hiểu phạm vi áp dụng an toàn của các đề xuất",
            "Chứng minh rằng người phân tích đã làm việc rất cẩu thả và dữ liệu có quá nhiều sai sót nên phải tự thừa nhận trước hội đồng",
            "Để hội đồng chấm thi có căn cứ chính thức trừ bớt điểm số bài thi của nhóm và yêu cầu nhóm phải học lại toàn bộ môn học",
            "Vì quy chuẩn bắt buộc mọi bài thuyết trình kinh doanh đều phải dành ít nhất chín mươi phần trăm thời gian để nói về các điểm yếu"
        ],
        [
            "Đúng. Vì sự trưởng thành trong tư duy phân tích dữ liệu (Analytical Maturity): Bất kỳ mô hình phân tích nào cũng có giả định và giới hạn (ví dụ: dữ liệu chỉ trong Q2, chưa tính biến động tỷ giá); minh bạch giới hạn giúp lãnh đạo ra quyết định với sự cẩn trọng cần thiết.",
            "Sai. Vì nhận biết giới hạn là biểu hiện của sự cẩn trọng chuyên nghiệp, không phải cẩu thả.",
            "Sai. Vì hội đồng đánh giá cao sự trung thực khoa học, không dùng điểm này để trừ điểm học lại.",
            "Sai. Vì giới hạn chỉ là một phần ngắn gọn minh bạch, không chiếm 90% thời lượng."
        ]
    ),
    (
        11,
        "Khi đối chiếu hai biểu đồ trên Dashboard CellphoneS: Biểu đồ 1 cho thấy Doanh thu cao nhất vào Chủ nhật, Biểu đồ 2 cho thấy Tỷ lệ hoàn đơn (Return Rate) cũng cao nhất vào Chủ nhật. Mối liên hệ kinh doanh là gì?",
        [
            "Chủ nhật đông khách mua sắm bốc đồng (Impulse buying) tại cửa hàng hoặc đặt online giải trí, dẫn tới tỷ lệ đổi ý hoặc không nhận hàng cao hơn các ngày trong tuần",
            "Do hệ thống máy chủ của các ngân hàng thương mại luôn tự động ngừng hoạt động thanh toán vào các ngày Chủ nhật trong tuần",
            "Do nhân viên giao hàng của chuỗi cửa hàng CellphoneS không thích làm việc vào ngày Chủ nhật nên tự ý bấm hủy các đơn hàng của khách",
            "Hai hiện tượng này hoàn toàn độc lập và không có bất kỳ mối liên hệ nào vì ngày Chủ nhật chỉ là một ngày nghỉ ngơi bình thường"
        ],
        [
            "Đúng. Vì tâm lý tiêu dùng cuối tuần: Khách hàng rảnh rỗi lướt mạng đặt hàng theo cảm xúc nhất thời (Impulse purchase); sau đó khi shipper giao hàng vào đầu tuần đi làm bận rộn họ dễ đổi ý từ chối nhận (Buyer's remorse).",
            "Sai. Vì hệ thống thanh toán số hoạt động 24/7 xuyên suốt cuối tuần.",
            "Sai. Vì tài xế giao hàng nhận lương theo đơn hoàn thành, không tự ý bấm hủy đơn của khách.",
            "Sai. Vì số liệu chỉ ra mối tương quan hành vi rõ ràng giữa mua ngẫu hứng và tỷ lệ hủy hoàn."
        ]
    ),
    (
        11,
        "Chuyên viên đề xuất giải pháp: *'Tăng ngân sách quảng cáo cho ngành hàng Phụ kiện lên gấp 3 lần để bù đắp cho sự sụt giảm doanh thu của ngành Điện thoại'*. Phân tích lỗ hổng chiến lược của đề xuất này?",
        [
            "Lệch quy mô (Scale Mismatch): Phụ kiện chỉ chiếm 8%, tăng gấp 3 không bù nổi sụt giảm của Điện thoại chiếm 70% doanh số",
            "Ngành Phụ kiện không bao giờ được phép chạy quảng cáo vì luật pháp quy định chỉ có điện thoại thông minh mới được quảng cáo",
            "Nếu tăng ngân sách quảng cáo phụ kiện thì toàn bộ các sản phẩm điện thoại sẽ tự động biến mất hoàn toàn khỏi các kệ hàng",
            "Đề xuất này hoàn toàn hoàn hảo và không có bất kỳ lỗ hổng nào vì phụ kiện là ngành hàng có biên lợi nhuận gộp rất cao"
        ],
        [
            "Đúng. Vì bẫy quy mô (Scale Asymmetry): 8% doanh thu dù tăng gấp 3 (+200% phụ kiện = đóng góp thêm 16% tổng doanh thu cũ) vẫn không thể bù đắp nổi nếu ngành trụ cột 70% bị sụt giảm sâu (-30% điện thoại = mất 21% tổng doanh thu); cần chiến lược giữ chân điện thoại kết hợp bán chéo phụ kiện.",
            "Sai. Vì phụ kiện được quảng cáo bình thường theo quy định pháp luật.",
            "Sai. Vì quảng cáo phụ kiện không làm biến mất điện thoại trên kệ.",
            "Sai. Vì bỏ qua bất cân xứng về quy mô tuyệt đối là lỗi tư duy chiến lược nghiêm trọng."
        ]
    ),
    (
        11,
        "Khi thực hiện phân tích đa kênh tại CellphoneS, vì sao việc đo lường chỉ số 'Tỷ lệ khách hàng mua đa kênh' (Omnichannel Shoppers Rate) lại có ý nghĩa sống còn đối với sự phát triển dài hạn?",
        [
            "Khách hàng mua sắm trên cả hai kênh Online và Cửa hàng thường có Giá trị trọn đời (LTV) cao hơn gấp 2–3 lần so với khách hàng chỉ mua ở một kênh duy nhất",
            "Vì khách hàng mua đa kênh sẽ được miễn hoàn toàn tiền điện thắp sáng tại nhà riêng của họ theo quy định của tổng công ty",
            "Vì chỉ số này giúp công ty tự động đủ điều kiện để niêm yết cổ phiếu trên sàn giao dịch chứng khoán New York của nước Mỹ",
            "Chỉ số này không có ý nghĩa gì vì việc khách hàng mua ở kênh nào thì doanh nghiệp cũng chỉ nhận được cùng một số tiền lãi như nhau"
        ],
        [
            "Đúng. Vì nghiên cứu bán lẻ toàn cầu (Harvard Business Review & Google Retail): Khách hàng tương tác đa kênh (Omnichannel Customers) có tần suất mua sắm dày hơn, gắn kết thương hiệu sâu hơn và mang lại LTV cao gấp 2 đến 3 lần khách đơn kênh.",
            "Sai. Vì CellphoneS không có thẩm quyền can thiệp vào hóa đơn tiền điện sinh hoạt của khách hàng.",
            "Sai. Vì niêm yết sàn chứng khoán quốc tế đòi hỏi các tiêu chuẩn tài chính và pháp lý khắt khe, không chỉ dựa vào 1 chỉ số hành vi.",
            "Sai. Vì khách đa kênh chi tiêu nhiều hơn đáng kể, không mang lại số lãi bằng nhau."
        ]
    ),
    (
        11,
        "Một bảng tính Dashboard của CellphoneS có tốc độ phản hồi rất chậm, mỗi lần bấm lọc Slicer phải mất 15 giây mới cập nhật biểu đồ. Kỹ thuật tối ưu hóa công thức nào cần được thực hiện?",
        [
            "Thay thế các công thức mảng quét toàn cột không giới hạn bằng bảng Pivot Table trung gian đã được tổng hợp sẵn dữ liệu sạch",
            "Xóa bỏ hoàn toàn toàn bộ các biểu đồ phân tích và chỉ để lại các ô số liệu thô để phần mềm bảng tính chạy nhanh hơn",
            "Cài đặt lại toàn bộ hệ thống máy tính của tất cả các nhân viên trong công ty và đổi sang sử dụng mạng internet có dây",
            "Không cần tối ưu hóa vì việc chờ đợi 15 giây là khoảng thời gian lý tưởng để người xem rèn luyện tính kiên nhẫn khi làm việc"
        ],
        [
            "Đúng. Vì thay vì để Dashboard chạy hàng chục hàm `SUMIFS(A:A, ...)` trực tiếp trên dữ liệu thô hàng vạn dòng, việc nuôi Dashboard từ bảng Pivot Table trung gian (hoặc lớp Aggregated Summary Table) giảm tải tính toán hơn 90%, giúp Slicer cập nhật tức thì.",
            "Sai. Vì xóa hết biểu đồ làm mất tính trực quan điều hành của Dashboard.",
            "Sai. Vì độ trễ do thuật toán tính toán của bảng tính, không do hệ điều hành máy tính hay dây mạng.",
            "Sai. Vì độ trễ 15 giây phá hủy trải nghiệm tương tác của lãnh đạo trong buổi họp."
        ]
    ),
    (
        11,
        "Khi trình bày giải pháp tối ưu biên lợi nhuận cho CellphoneS, nhóm đề xuất cắt bỏ hoàn toàn việc bán hàng trên sàn TMĐT để tập trung 100% vào cửa hàng. Phân tích điểm mù chiến lược?",
        [
            "Bỏ sàn TMĐT sẽ dâng toàn bộ thị phần trực tuyến và tệp khách hàng trẻ cho đối thủ cạnh tranh, làm mất nguồn phễu tiếp cận thương hiệu khổng lồ",
            "Đề xuất này hoàn toàn đúng đắn vì các chuỗi bán lẻ hàng đầu thế giới đều đang đồng loạt đóng cửa toàn bộ các kênh bán hàng trên mạng",
            "Việc đóng kênh sàn sẽ giúp chi nhánh cửa hàng tự động tăng doanh thu lên gấp mười lần mà không cần phải đầu tư thêm chi phí tiếp thị",
            "Không có điểm mù nào vì bán hàng tại cửa hàng truyền thống luôn là giải pháp kinh doanh vĩnh cửu duy nhất trong mọi thời đại"
        ],
        [
            "Đúng. Vì sàn TMĐT không chỉ là kênh bán hàng mà còn là công cụ tìm kiếm sản phẩm và kênh tiếp cận thương hiệu hàng đầu của giới trẻ (Top-of-Mind Brand Discovery); rút khỏi sàn là tự sát về thị phần số, giải pháp đúng là cơ cấu lại danh mục bán trên sàn (bán hàng độc quyền, hạn chế phá giá).",
            "Sai. Vì các chuỗi bán lẻ toàn cầu đều đẩy mạnh Omnichannel, không ai đóng cửa kênh mạng.",
            "Sai. Vì khách sàn không tự động chuyển đến cửa hàng vật lý mà sẽ chuyển sang gian hàng đối thủ trên cùng sàn.",
            "Sai. Vì mua sắm trực tuyến là xu thế tất yếu không thể đảo ngược."
        ]
    ),

    # ==================== 12 CÂU SÁNG TẠO (difficulty = 6) ====================
    (
        6,
        "Bạn hãy thiết kế Quy trình chuẩn 5 bước khép kín (End-to-End Analytics Framework) để giải quyết bài toán sụt giảm biên lợi nhuận tại CellphoneS?",
        [
            "Bước 1: Xác định bài toán -> Bước 2: Xử lý dữ liệu -> Bước 3: Phân tích ma trận -> Bước 4: Lập Dashboard -> Bước 5: Ra quyết định",
            "Bước 1: Đòi tăng phụ cấp -> Bước 2: Vẽ biểu đồ màu -> Bước 3: Đọc lướt số liệu -> Bước 4: Bịa số ngẫu nhiên -> Bước 5: Nộp bài về",
            "Bước 1: Xóa hết tệp thô -> Bước 2: Chép số liệu cũ -> Bước 3: Đổ lỗi thị trường -> Bước 4: Ngồi chờ đợi -> Bước 5: Đóng dự án này",
            "Bước 1: Mua công cụ mới -> Bước 2: Để máy tự chạy -> Bước 3: Tắt máy tính đi -> Bước 4: In báo cáo màu -> Bước 5: Đóng dấu nộp bài"
        ],
        [
            "Đúng. Vì chu trình 5 bước chuẩn mực quốc tế: Problem Framing -> Data Pipeline -> Deep Exploratory Analysis -> Visual Storytelling & Dashboard -> Actionable Recommendations with Impact Tracking giải quyết trọn vẹn từ gốc đến ngọn bài toán kinh doanh.",
            "Sai. Vì đòi lương và vẽ trang trí là hành vi phi học thuật, không có giá trị phân tích.",
            "Sai. Vì xóa dữ liệu thô và bịa số là vi phạm đạo đức nghiêm trọng.",
            "Sai. Vì phần mềm chỉ là công cụ hỗ trợ, không thể tự suy nghĩ và giải quyết bài toán kinh doanh thay con người."
        ]
    ),
    (
        6,
        "Để giải quyết triệt để tình trạng 'Bán hàng trên sàn TMĐT bị bào mòn biên lợi nhuận' tại CellphoneS, giải pháp cơ cấu danh mục (Assortment Strategy) nào sáng tạo nhất?",
        [
            "Phân hóa danh mục: Chỉ bán máy cũ hoặc combo phụ kiện độc quyền trên sàn TMĐT; giữ giá niêm yết các dòng máy mới tại siêu thị",
            "Đồng bộ hóa toàn bộ sản phẩm và áp dụng mức giá bán giống hệt nhau trên tất cả các kênh để đảm bảo tính bình đẳng trong kinh doanh",
            "Bán phá giá các dòng điện thoại mới trên sàn thương mại điện tử với mức lỗ sâu để triệt hạ toàn bộ các đối thủ cạnh tranh nhỏ lẻ",
            "Chỉ bán phụ kiện bị hỏng hoặc sản phẩm lỗi kỹ thuật trên sàn thương mại điện tử để cắt giảm tối đa chi phí bảo hành của doanh nghiệp"
        ],
        [
            "Đúng. Vì giải pháp Phân hóa danh mục đa kênh (Channel Assortment Differentiation) ngăn chặn hiện tượng tự cạnh tranh phá giá (Cannibalization): Sàn TMĐT dùng để xả hàng tồn kho và bán combo phụ kiện độc quyền; còn Flagship giữ giá tại cửa hàng để bảo vệ biên lợi nhuận và thương hiệu.",
            "Sai. Vì bán giống hệt giá trên sàn sẽ chịu phí sàn cao làm tụt biên lợi nhuận, còn bán rẻ trên sàn sẽ kéo khách rời khỏi cửa hàng.",
            "Sai. Vì bán lỗ 50% là tự sát tài chính trước khi đối thủ phá sản.",
            "Sai. Vì bán hàng hỏng phá nát uy tín thương hiệu và vi phạm chính sách của sàn."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế Cấu trúc Dashboard điều hành tối ưu không gian 1 màn hình (Single-Screen Executive Layout) trên Google Sheets cho Tổng Giám đốc CellphoneS?",
        [
            "Tiêu đề và bộ lọc ở đỉnh; 4 thẻ chỉ số KPI ở hàng đầu; chia đôi hàng hai cho biểu đồ xu hướng và cơ cấu; ô nhận định ở chân trang",
            "Chèn năm mươi biểu đồ hình tròn ba chiều kích thước nhỏ xếp so le nhau khắp toàn bộ trang tính và kẻ các khung viền màu đen thật đậm",
            "Để một khoảng trống trắng tinh chiếm tám mươi phần trăm màn hình và đặt một con số doanh thu duy nhất ở góc dưới cùng phía bên phải",
            "Dán toàn bộ mười nghìn dòng bảng dữ liệu thô lên màn hình và yêu cầu Tổng Giám đốc tự dùng chuột cuộn xuống để tìm kiếm số liệu"
        ],
        [
            "Đúng. Vì bố cục Dashboard điều hành chuẩn vàng (Golden Dashboard Layout): Tiêu đề & Bộ lọc điều hướng trên cùng -> 4 Thẻ KPI tóm tắt -> 2 Biểu đồ đối sánh xu hướng và cấu trúc ở giữa -> Khung kết luận hành động dưới đáy, gói trọn vẹn trong 1 tầm mắt không cần cuộn trang.",
            "Sai. Vì 50 biểu đồ tròn 3D gây nhiễu loạn thị giác cực độ.",
            "Sai. Vì để trống 80% lãng phí không gian hiển thị và thiếu thông tin điều hành.",
            "Sai. Vì bắt Tổng giám đốc cuộn 10.000 dòng thô là biểu hiện của sự thiếu chuyên nghiệp nghiêm trọng."
        ]
    ),
    (
        6,
        "Để chuyển đổi kết quả phân tích số liệu thành một 'Kế hoạch hành động 90 ngày' (90-Day Execution Roadmap) cho CellphoneS, cách phân kỳ 3 giai đoạn nào khả thi nhất?",
        [
            "Tháng 1: Siết chiết khấu sàn TMĐT và lọc kho; Tháng 2: Bán combo phụ kiện tại cửa hàng; Tháng 3: Đánh giá biên lãi và chuẩn hóa",
            "Tháng 1: Cho nhân viên đi nghỉ dưỡng dài ngày; Tháng 2: Bắt đầu suy nghĩ về bài toán kinh doanh; Tháng 3: Nộp đơn xin hoãn hạn chót",
            "Tháng 1: Cho thôi việc một nửa nhân viên cũ; Tháng 2: Tuyển dụng lại đúng số lượng nhân viên đó; Tháng 3: Mở tiệc ăn mừng dự án",
            "Tháng 1: Tăng giá bán lên gấp ba lần bình thường; Tháng 2: Hạ giá bán xuống một nửa; Tháng 3: Tuyên bố hoàn thành toàn bộ mục tiêu"
        ],
        [
            "Đúng. Vì lộ trình 90 ngày mạch lạc: Tháng đầu xử lý ngay 'chỗ chảy máu' (Cắt giảm chiết khấu sàn, xử lý tồn kho già) -> Tháng thứ hai đẩy đòn bẩy tăng trưởng lợi nhuận (Combo Cross-sell phụ kiện) -> Tháng thứ ba đánh giá đo lường tác động (Post-mortem & KPI Review) và nhân rộng.",
            "Sai. Vì đi du lịch và xin gia hạn thể hiện sự yếu kém về năng lực quản lý dự án.",
            "Sai. Vì sa thải rồi tuyển lại là trò đùa làm xáo trộn vận hành và tốn kém chi phí.",
            "Sai. Vì giật cục giá bán làm mất lòng tin của khách hàng và phá vỡ thị trường."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế công thức tính 'Điểm hòa vốn chiết khấu' (Maximum Allowable Discount Rate) để nhân viên thu ngân CellphoneS không bao giờ giảm giá vượt ngưỡng chịu đựng?",
        [
            "Tỷ lệ giảm giá tối đa cho phép = (Giá bán niêm yết - Giá vốn hàng bán - Chi phí vận hành tối thiểu trên đơn) / Giá bán niêm yết",
            "Tỷ lệ giảm giá tối đa cho phép = Lấy số tuổi của nhân viên thu ngân chia cho một trăm rồi nhân với số lượng sản phẩm khách mua",
            "Tỷ lệ giảm giá tối đa cho phép luôn luôn cố định bằng năm mươi phần trăm cho tất cả mọi đơn hàng bất kể giá vốn là bao nhiêu",
            "Tỷ lệ giảm giá tối đa cho phép = Lấy số tiền trong ví của khách hàng chia cho tổng số tiền ghi trên hóa đơn thanh toán của quán"
        ],
        [
            "Đúng. Vì công thức giới hạn chiết khấu bảo vệ biên lợi nhuận (Floor Margin Control): `Max Discount = (Price - COGS - Min_OPEX) / Price`; giảm giá vượt quá tỷ lệ này sẽ đẩy đơn hàng vào vùng bán lỗ gộp, gây tổn thất trực tiếp cho doanh nghiệp.",
            "Sai. Vì lấy tuổi nhân viên chia 100 là phép tính vô nghĩa, phi học thuật.",
            "Sai. Vì cố định 50% sẽ làm phá sản chuỗi bán lẻ điện thoại có biên gộp chỉ 10%–12%.",
            "Sai. Vì tiền trong ví khách hàng không liên quan đến cấu trúc giá vốn của sản phẩm."
        ]
    ),
    (
        6,
        "Để tự động hóa việc phát hiện các đơn hàng nghi ngờ là 'Đơn mua đi bán lại của con buôn gom hàng khuyến mãi' tại CellphoneS, quy tắc thuật toán nào hiệu quả nhất?",
        [
            "Thiết lập điều kiện lọc tự động: Cùng một số điện thoại, địa chỉ nhận hàng hoặc tài khoản mua vượt quá 3 sản phẩm cùng mã trong các đợt flash sale",
            "Báo động tất cả các khách hàng có giọng nói thuộc khu vực miền Trung khi gọi điện thoại đến tổng đài chăm sóc khách hàng",
            "Báo động tất cả các khách hàng đi xe máy màu đỏ đến mua hàng tại các chi nhánh cửa hàng bán lẻ của CellphoneS",
            "Không cần kiểm tra vì con buôn gom hàng khuyến mãi là những khách hàng tuyệt vời nhất cần được tôn vinh khen thưởng"
        ],
        [
            "Đúng. Vì quy tắc phát hiện gian lận đầu cơ (Reseller Detection Rule): Trong các đợt trợ giá kích cầu khách lẻ, việc một tài khoản/SĐT/địa chỉ gom nhiều máy cùng SKU là dấu hiệu con buôn trục lợi chính sách; cần giới hạn số lượng trên mỗi khách hàng (Limit per customer).",
            "Sai. Vì phân biệt vùng miền là hành vi vi phạm đạo đức và pháp luật.",
            "Sai. Vì màu sắc xe máy của khách không liên quan đến rủi ro gom hàng đầu cơ.",
            "Sai. Vì con buôn gom hết hàng khuyến mại làm mất cơ hội tiếp cận của khách hàng tiêu dùng thật, phá hỏng mục tiêu mở rộng tệp người dùng của thương hiệu."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế một Ma trận phân quyền truy cập Dashboard (Data Access Matrix) cho CellphoneS để bảo vệ thông tin tài chính nhạy cảm?",
        [
            "Tổng Giám đốc: Toàn quyền xem P&L; Quản lý cửa hàng: Xem doanh thu và biên gộp chi nhánh mình; Nhân viên: Xem chỉ số bán cá nhân",
            "Công khai toàn bộ mật khẩu quản trị và số liệu lợi nhuận ròng của tập đoàn lên trang mạng xã hội công cộng cho mọi người cùng xem",
            "Cấm tất cả mọi người kể cả Tổng Giám đốc không được phép xem bất kỳ con số nào trên bảng tính để đảm bảo tính bảo mật tuyệt đối",
            "Chỉ cho phép nhân viên bảo vệ cửa hàng được xem dữ liệu tài chính còn các cấp quản lý và lãnh đạo thì bị khóa hoàn toàn quyền xem"
        ],
        [
            "Đúng. Vì mô hình phân quyền bảo mật dữ liệu dựa trên vai trò (Role-Based Access Control - RBAC): C-level xem toàn cảnh P&L; Quản lý cửa hàng chỉ xem dữ liệu phạm vi cửa hàng phụ trách; Nhân viên chỉ xem KPI cá nhân, bảo vệ bí mật kinh doanh.",
            "Sai. Vì công khai số liệu nhạy cảm lên mạng xã hội phá hủy lợi thế cạnh tranh và vi phạm an ninh thông tin.",
            "Sai. Vì cấm tất cả mọi người xem báo cáo khiến doanh nghiệp bị mù mờ thông tin điều hành.",
            "Sai. Vì phân quyền đảo lộn vô lý, tước đoạt công cụ ra quyết định của cấp điều hành."
        ]
    ),
    (
        6,
        "Để tăng cường khả năng tự giải thích của Dashboard CellphoneS khi gửi báo cáo từ xa cho các thành viên Hội đồng Quản trị, giải pháp trực quan nào nên bổ sung?",
        [
            "Bổ sung khung chú thích 'Tóm tắt Phát hiện chính' (Key Takeaways) ngay cạnh biểu đồ và cài đặt Tooltips giải thích rõ định nghĩa của từng chỉ số viết tắt",
            "Chèn thêm một tệp video ca nhạc dài hai tiếng đồng hồ vào giữa trang tính để người xem vừa nghe nhạc vừa tự đoán số liệu",
            "Đổi toàn bộ ngôn ngữ của trang tính sang tiếng La-tinh cổ để tăng tính hàn lâm và sự bí ẩn cho bài báo cáo kết quả kinh doanh",
            "Xóa bỏ hoàn toàn toàn bộ các số liệu và chỉ để lại các mũi tên chỉ tay màu xanh đỏ chỉ về các hướng ngẫu nhiên khác nhau"
        ],
        [
            "Đúng. Vì nguyên tắc thiết kế Dashboard tự giải thích (Self-explanatory Dashboard): Các ghi chú cô đọng (Contextual Takeaways) và Tooltips chú giải thuật ngữ giúp người xem từ xa nắm bắt trọn vẹn thông điệp mà không cần người lập báo cáo phải đứng thuyết minh trực tiếp.",
            "Sai. Vì chèn video ca nhạc làm nặng tệp và gây phân tâm người đọc.",
            "Sai. Vì dùng tiếng La-tinh cổ tạo rào cản ngôn ngữ, phá hủy khả năng giao tiếp của báo cáo.",
            "Sai. Vì xóa số liệu làm mất đi nội dung cốt lõi của công việc phân tích."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế công thức đo lường 'Hiệu quả không gian bán lẻ' (Retail Space Efficiency Metric) cho các siêu thị CellphoneS nhằm tối ưu hóa chi phí thuê mặt bằng?",
        [
            "Chỉ số Doanh thu trên mỗi mét vuông sàn bán hàng và Lợi nhuận gộp trên mỗi mét vuông sàn bán hàng trong kỳ kinh doanh của siêu thị",
            "Lấy chiều dài của mặt tiền cửa hàng nhân với số lượng bóng đèn chiếu sáng rồi chia cho số lượng nhân viên bảo vệ của chi nhánh đó",
            "Lấy tiền thuê mặt bằng mỗi tháng nhân với số lượng xe máy khách hàng gửi tại bãi đỗ xe phía trước cửa hàng trong ngày cuối tuần",
            "Chỉ số này luôn cố định bằng một trăm triệu đồng cho mọi cửa hàng bất kể diện tích mặt bằng lớn hay nhỏ và vị trí ở đâu đi nữa"
        ],
        [
            "Đúng. Vì chỉ số chuẩn mực quản trị bán lẻ quốc tế: `Doanh thu / m2 sàn` và `Lợi nhuận gộp / m2 sàn` (Sales & Margin per Square Meter) đo lường chính xác hiệu quả khai thác từng mét vuông mặt bằng đắt đỏ, hỗ trợ quyết định mở rộng hay thu hẹp diện tích cửa hàng.",
            "Sai. Vì nhân mặt tiền với bóng đèn là phép tính vô nghĩa về mặt kinh tế học bán lẻ.",
            "Sai. Vì tiền thuê nhà nhân số ô tô đỗ không phản ánh hiệu suất sinh lời của diện tích bán hàng.",
            "Sai. Vì hiệu suất không gian phụ thuộc vào doanh thu thực tế và diện tích cụ thể của từng cửa hàng."
        ]
    ),
    (
        6,
        "Để chuẩn bị cho buổi phản biện trước Hội đồng Giám khảo về bài toán CellphoneS, nhóm phân tích nên chuẩn bị bộ tài liệu 'Phụ lục ứng phó' (Backup Q&A Appendix) gồm những nội dung gì?",
        [
            "Bộ slide phụ lục giải trình chi tiết về: Phương pháp làm sạch dữ liệu, Công thức bóc tách chi phí, Bảng tra cứu dữ liệu gốc và Phân tích độ nhạy các kịch bản",
            "Danh sách các quán ăn ngon nhất xung quanh địa điểm tổ chức buổi thuyết trình để mời ban giám khảo đi ăn trưa sau buổi họp",
            "Các bài thơ ca ngợi vẻ đẹp của thiên nhiên đất nước để đọc diễn cảm mỗi khi ban giám khảo đặt ra các câu hỏi chất vấn khó",
            "Một bức thư xin lỗi được viết sẵn từ trước để nhận toàn bộ mọi lỗi lầm về mình ngay cả khi các phân tích của nhóm hoàn toàn chính xác"
        ],
        [
            "Đúng. Vì sự chuẩn bị phản biện chuyên nghiệp (Backup Appendix Slides): Khi giám khảo chất vấn sâu về tính toán, phương pháp luận hoặc trường hợp ngoại lệ, diễn giả chuyển ngay tới slide phụ lục để chứng minh bằng số liệu chi tiết, thể hiện sự thấu đáo tuyệt đối.",
            "Sai. Vì danh sách quán ăn không liên quan đến nội dung học thuật và nghiệp vụ của bài bảo vệ.",
            "Sai. Vì đọc thơ để né tránh câu hỏi chất vấn là hành vi trẻ con, phi chuyên nghiệp.",
            "Sai. Vì chuẩn bị thư xin lỗi trước thể hiện sự tự ti và thiếu niềm tin vào kết quả phân tích của chính mình."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế cơ chế 'Đo lường tác động sau triển khai' (Post-Implementation Impact Tracking) để chứng minh giải pháp tối ưu hóa biên lợi nhuận của bạn thực sự mang lại tiền cho CellphoneS?",
        [
            "Thiết lập bảng theo dõi định kỳ hàng tuần so sánh chỉ số Biên lợi nhuận gộp thực tế sau khi áp dụng chính sách mới với Đường cơ sở (Baseline) của 3 tháng trước đó",
            "Chờ đợi đến khi công ty tổ chức lễ kỷ niệm 50 năm ngày thành lập rồi mới kiểm tra xem doanh nghiệp còn tồn tại trên thị trường hay không",
            "Hỏi ý kiến của một người đi đường ngẫu nhiên xem họ có cảm thấy công ty CellphoneS hiện nay đang làm ăn phát đạt hay không",
            "Mặc định coi như giải pháp đã thành công rực rỡ mang lại hàng trăm tỷ đồng lợi nhuận mà không cần thu thập thêm bất kỳ số liệu nào"
        ],
        [
            "Đúng. Vì đo lường tác động thực tế (Impact Measurement vs Baseline): So sánh chỉ số mục tiêu (Gross Margin, Discount Rate, Net Profit) trước và sau triển khai (Pre- vs Post-intervention Analysis) chứng minh bằng định lượng giá trị thực tế mà dự án phân tích mang lại.",
            "Sai. Vì chờ 50 năm là khoảng thời gian quá dài và không có giá trị kiểm soát vận hành.",
            "Sai. Vì hỏi người đi đường ngẫu nhiên là thông tin vô căn cứ, không phản ánh số liệu tài chính nội bộ.",
            "Sai. Vì tự mặc định thành công mà không đối soát số liệu là tư duy vô căn cứ, phản khoa học."
        ]
    ),
    (
        6,
        "Tiêu chuẩn cao nhất của một bản báo cáo phân tích giải quyết bài toán kinh doanh đầu-cuối tại CellphoneS được thể hiện qua năng lực cốt lõi nào?",
        [
            "Năng lực kết nối liền mạch từ Dữ liệu thô -> Dữ liệu sạch -> Phát hiện sâu sắc -> Quyết định kinh doanh tạo ra lợi nhuận thực tế",
            "Năng lực sử dụng cùng lúc nhiều phần mềm máy tính khác nhau để làm cho quá trình phân tích trở nên thật phức tạp và khó hiểu",
            "Năng lực kéo dài thời lượng thuyết trình qua nhiều ngày liên tục mà không cần cho người nghe được nghỉ ngơi ăn uống hay giải lao",
            "Năng lực sao chép nguyên văn toàn bộ các bài viết phân tích của các công ty nước ngoài trên mạng internet về dán vào bài của mình"
        ],
        [
            "Đúng. Vì giá trị tối thượng của phân tích dữ liệu kinh doanh (Data-to-Value Chain): Không phải là công cụ phức tạp hay độ dài báo cáo, mà là khả năng chuyển hóa trơn tru từ dữ liệu thô thành các quyết định kinh doanh gia tăng lợi nhuận thực tế cho doanh nghiệp.",
            "Sai. Vì lạm dụng nhiều phần mềm không chứng minh được năng lực giải quyết bài toán thực tế.",
            "Sai. Vì nói dài lê thê thể hiện sự yếu kém trong kỹ năng cô đọng thông tin.",
            "Sai. Vì sao chép bài người khác là hành vi đạo văn, vi phạm nghiêm trọng đạo đức học thuật."
        ]
    )
]

print(f"Total questions generated for S13: {len(questions)}")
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

# Save to data_s13.py
with open(str(REPO_ROOT / "scripts/by_course/da101/data_s13.py"), "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write('"""\nS13 Exit Quiz Dataset (CellphoneS - End-to-End Business Problem Solving)\n45 scenario-grounded questions with 180 unique options.\n"""\n\n')
    f.write("S13_EXIT_QUESTIONS = " + pprint.pformat(questions, width=120, sort_dicts=False) + "\n")

print("Saved to scripts/by_course/da101/data_s13.py successfully!")

# Build Excel Exit Quiz
p, c = build_exit_quiz(
    "Session 13 - Thực hành giải quyết bài toán kinh doanh/Quiz/DA101_S13_Exit_Quiz.xlsx",
    questions,
    counts=(11, 12, 11, 11),
    seed=13139
)
print(f"SUCCESS BUILD S13 EXIT QUIZ: {dict(c)}")

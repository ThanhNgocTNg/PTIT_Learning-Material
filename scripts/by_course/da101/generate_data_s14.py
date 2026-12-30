# -*- coding: utf-8 -*-
"""
generate_data_s14.py
Authoring full 45 questions for Session 14 Exit Quiz (PNJ - Final Capstone & Executive Presentation).
Strict adherence to:
- 18 diff 10, 15 diff 11, 12 diff 6
- max(lens)/min(lens) <= 1.25
- 180 unique options, no distractor cloning
- Distinct explanations starting with "Đúng. Vì " and "Sai. Vì "
- Zero forbidden words (zero 'học vẹt', zero 'sếp'), zero emojis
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
        "Mục tiêu cốt lõi của buổi báo cáo đồ án tốt nghiệp cuối môn DA101 về bài toán kinh doanh của PNJ là gì?",
        [
            "Trình bày câu chuyện dữ liệu 4 phần và bảo vệ các đề xuất tăng trưởng kinh doanh năm 2026 dựa trên số liệu thực tế",
            "Đọc lại toàn bộ từng dòng lệnh công thức trong bảng tính Google Sheets để chứng minh khả năng nhớ bài xuất sắc",
            "Tranh luận gay gắt với Hội đồng chấm thi để khẳng định mô hình tính toán của nhóm mình luôn chuẩn xác tuyệt đối",
            "Mở giao diện phần mềm và ngồi im lặng chờ ban giám khảo tự mở từng trang tính lên để tìm kiếm các con số kết quả"
        ],
        [
            "Đúng. Vì mục tiêu cuối môn là kiểm tra năng lực Data-to-Value: Chuyển hóa dữ liệu thô thành câu chuyện kinh doanh mạch lạc và đề xuất hành động thuyết phục trước Hội đồng quản trị.",
            "Sai. Vì đọc thuộc công thức chỉ thể hiện ghi nhớ máy móc chứ không phản ánh tư duy phân tích nghiệp vụ.",
            "Sai. Vì tranh luận bảo thủ vi phạm văn hóa phản biện khoa học và kỹ năng giao tiếp chuyên nghiệp.",
            "Sai. Vì ngồi im lặng thể hiện sự bị động và thiếu kỹ năng thuyết trình điều hành."
        ]
    ),
    (
        10,
        "Cấu trúc tệp Google Sheets tiêu chuẩn bắt buộc phải bàn giao khi hoàn thành dự án cuối môn PNJ gồm những tab nào?",
        [
            "Đầy đủ 4 tab: 01_Raw_Data (dữ liệu thô), 02_Clean_Data (dữ liệu sạch), 03_Analysis_Pivot (tổng hợp), 04_Dashboard_Report",
            "Chỉ cần 1 tab duy nhất chứa toàn bộ dữ liệu thô kết hợp các biểu đồ vẽ đè lên các dòng số liệu để tiết kiệm diện tích",
            "Gồm 10 tab nháp không đặt tên rõ ràng và chứa nhiều công thức báo lỗi #REF! để chứng minh nhóm đã làm việc rất nhiều",
            "Chỉ nộp 1 tệp văn bản Word tóm tắt nội dung mà không cần nộp tệp bảng tính chứa dữ liệu và công thức tính toán thực tế"
        ],
        [
            "Đúng. Vì kiến trúc 4 tab chuẩn mực: 01_Raw_Data (lưu trữ gốc), 02_Clean_Data (dữ liệu đã xử lý), 03_Analysis_Pivot (lớp tổng hợp trung gian), 04_Dashboard_Report (giao diện báo cáo điều hành).",
            "Sai. Vì gộp chung vào 1 tab gây rối loạn cấu trúc và vi phạm quy chuẩn quản trị dữ liệu.",
            "Sai. Vì để tab nháp và lỗi #REF! thể hiện sự cẩu thả và thiếu tính chuyên nghiệp.",
            "Sai. Vì dự án phân tích dữ liệu bắt buộc phải bàn giao tệp bảng tính có kiểm chứng công thức."
        ]
    ),
    (
        10,
        "Tại sao sau khi hoàn tất các bước làm sạch trên tab `02_Clean_Data` của PNJ, chuyên viên cần thực hiện `Paste Values Only`?",
        [
            "Cố định dữ liệu sạch độc lập, ngắt sự phụ thuộc vào các công thức tạm và ngăn ngừa lỗi phát sinh khi bảng tính tính toán lại",
            "Để xóa bỏ vĩnh viễn quyền chỉnh sửa của giảng viên chấm thi và khóa bảng tính không cho ai xem lại kết quả đã làm",
            "Giúp tệp Google Sheets tự động chuyển đổi toàn bộ các số liệu kinh doanh sang đơn vị tiền tệ đô la Mỹ ngay lập tức",
            "Thao tác này là hình thức không có tác dụng kỹ thuật gì nhưng bắt buộc phải làm theo thói quen của người hướng dẫn"
        ],
        [
            "Đúng. Vì thao tác Paste Values Only giúp cố định dữ liệu đã làm sạch, triệt tiêu nguy cơ hỏng dữ liệu khi chỉnh sửa cột phụ và tăng tốc độ xử lý của bảng tính.",
            "Sai. Vì Paste Values Only không khóa quyền truy cập của người khác.",
            "Sai. Vì thao tác này không liên quan đến việc quy đổi tiền tệ sang đô la Mỹ.",
            "Sai. Vì đây là nguyên tắc kỹ thuật bắt buộc để tối ưu hiệu năng và tính ổn định dữ liệu."
        ]
    ),
    (
        10,
        "Bộ dữ liệu PNJ ban đầu có 168 dòng thô và chứa 8 dòng trùng lặp `Order_ID`. Thao tác xử lý chuẩn xác trên `02_Clean_Data` là gì?",
        [
            "Sử dụng tính năng Data cleanup -> Remove duplicates trên cột Order_ID để giữ lại đúng 160 đơn hàng duy nhất hợp lệ",
            "Dùng chuột xóa ngẫu nhiên 8 dòng bất kỳ trong bảng tính bất kể dòng đó có trùng lặp mã đơn hàng hay không để đủ số dòng",
            "Giữ nguyên toàn bộ 8 dòng trùng lặp vì càng có nhiều dòng giao dịch thì doanh thu tổng của công ty PNJ sẽ càng tăng cao",
            "Thay đổi toàn bộ mã của 8 đơn trùng lặp thành các mã ngẫu nhiên mới để biến chúng thành các giao dịch bán hàng có thật"
        ],
        [
            "Đúng. Vì loại bỏ đơn trùng (De-duplication) trên khóa chính Order_ID đảm bảo tính toàn vẹn thực thể, đưa số đơn thực tế về đúng 160 đơn duy nhất.",
            "Sai. Vì xóa ngẫu nhiên làm mất dữ liệu giao dịch hợp lệ của khách hàng.",
            "Sai. Vì giữ đơn trùng sẽ phóng đại doanh thu ảo (Double-counting), làm sai lệch báo cáo tài chính.",
            "Sai. Vì tự bịa mã đơn mới là hành vi gian lận dữ liệu nghiêm trọng."
        ]
    ),
    (
        10,
        "Khi cột `Order_Date_Raw` của PNJ chứa 3 định dạng ngày hỗn hợp, kỹ thuật chuẩn hóa chuẩn quốc tế cần áp dụng là gì?",
        [
            "Chuyển đổi toàn bộ ngày về định dạng chuẩn ISO yyyy-mm-dd rồi trích xuất thêm cột Tháng (1-12) và Quý (Q1-Q4) để phân tích",
            "Xóa bỏ hoàn toàn cột ngày đặt hàng vì yếu tố thời gian không có bất kỳ ý nghĩa nào trong kinh doanh bán lẻ trang sức",
            "Chỉ giữ lại những đơn hàng đặt vào ngày mùng một đầu tháng còn tất cả các ngày khác trong tháng thì xóa bỏ không dùng",
            "Nhập thủ công lại toàn bộ ngày tháng theo định dạng chữ viết tự do như 'Ngày đẹp trời đầu mùa xuân năm hai nghìn hai lăm'"
        ],
        [
            "Đúng. Vì chuẩn hóa định dạng ISO yyyy-mm-dd giúp các hàm ngày tháng và Pivot Table nhận diện đồng nhất, hỗ trợ bóc tách chu kỳ mùa vụ theo Tháng và Quý chính xác.",
            "Sai. Vì thời gian là trục phân tích sống còn để nhận diện mùa vụ kinh doanh.",
            "Sai. Vì lọc chỉ ngày mùng một làm mất mát hơn 95% dữ liệu giao dịch.",
            "Sai. Vì nhập văn bản tự do khiến phần mềm không thể sắp xếp hoặc nhóm theo thời gian."
        ]
    ),
    (
        10,
        "Để bóc tách cột phức hợp `Collection_SKU_Combo` (ví dụ `KimCuong_KC01`) thành 2 trường độc lập trên `02_Clean_Data`, bạn dùng cách nào?",
        [
            "Sử dụng hàm SPLIT với ký tự phân tách dấu gạch dưới hoặc tính năng Split text to columns để tách thành Collection và SKU_Group",
            "Ngồi gõ lại từng chữ bằng tay cho toàn bộ các dòng dữ liệu để rèn luyện tính kiên nhẫn và sự cẩn thận của người phân tích",
            "Dùng công cụ Find and Replace xóa toàn bộ chữ KimCuong đi và chỉ để lại mã SKU để bảng tính trông ngắn gọn và dễ nhìn hơn",
            "Để nguyên cả chuỗi văn bản dính liền nhau và dùng hàm SUM để cộng trực tiếp chuỗi ký tự đó vào chỉ số tổng doanh thu"
        ],
        [
            "Đúng. Vì hàm SPLIT(A2, \"_\") hoặc công cụ tách cột tự động phân tách chuỗi có quy luật thành 2 trường danh mục chuẩn hóa, phục vụ tổng hợp đa chiều.",
            "Sai. Vì gõ tay tốn thời gian và dễ phát sinh sai sót chính tả.",
            "Sai. Vì xóa tên bộ sưu tập làm mất thông tin phân loại ngành hàng quan trọng.",
            "Sai. Vì không thể dùng hàm SUM trên chuỗi ký tự văn bản."
        ]
    ),
    (
        10,
        "Trong tệp dữ liệu PNJ có 4 dòng có số lượng `Quantity` bị lỗi (-1, 0, rỗng). Cách xử lý dữ liệu chuyên nghiệp nào cần thực hiện?",
        [
            "Gắn cờ Valid_Flag = 'Không hợp lệ' để ghi nhận lỗi kiểm toán và lọc bỏ khỏi tập tính toán tài chính mà không làm mất vết dữ liệu",
            "Tự động sửa toàn bộ các số lượng lỗi thành số một nghìn chiếc để giúp chi nhánh bán lẻ đạt chỉ tiêu tăng trưởng doanh số",
            "Xóa sạch hoàn toàn các dòng này khỏi tệp ngay từ tab dữ liệu thô để che giấu các sai sót của hệ thống ghi nhận đơn hàng",
            "Để nguyên số lượng âm và số không rồi đưa vào tính tổng doanh thu để làm giảm bớt số tiền thuế thu nhập mà công ty phải nộp"
        ],
        [
            "Đúng. Vì nguyên tắc bảo toàn dấu vết kiểm toán (Audit Trail): Dùng cột cờ Valid_Flag để phân loại đơn hợp lệ và không hợp lệ, giữ minh bạch nguồn gốc dữ liệu.",
            "Sai. Vì tự ý nâng số lượng lên 1.000 là làm sai lệch số liệu nghiêm trọng.",
            "Sai. Vì xóa dấu vết thô phá hủy khả năng kiểm tra nguyên nhân lỗi hệ thống POS.",
            "Sai. Vì đưa số lượng âm bất thường vào tính doanh thu làm méo mó kết quả kinh doanh thực tế."
        ]
    ),
    (
        10,
        "Công thức tính chỉ số `Gross_Profit_VND` (Lợi nhuận gộp) của từng giao dịch bán trang sức PNJ được xác định như thế nào?",
        [
            "Lợi nhuận gộp = Doanh thu thuần (Net_Revenue) trừ đi Giá vốn hàng bán (COGS) phát sinh từ nguyên liệu vàng và đá quý",
            "Lợi nhuận gộp = Lấy Doanh thu thuần cộng với toàn bộ Chi phí Marketing và Chi phí vận hành cửa hàng phát sinh trong kỳ",
            "Lợi nhuận gộp = Lấy Tổng số lượng sản phẩm bán được nhân với số lượng nhân viên bán hàng đang có mặt tại cửa hàng",
            "Lợi nhuận gộp luôn luôn cố định bằng ba mươi phần trăm của giá niêm yết bất kể giá vốn và mức chiết khấu thực tế ra sao"
        ],
        [
            "Đúng. Vì chuẩn mực kế toán tài chính: Gross Profit = Net Revenue - COGS, phản ánh khoản chênh lệch giữa giá trị bán ròng và giá vốn nguyên vật liệu trực tiếp.",
            "Sai. Vì cộng thêm chi phí Marketing vào doanh thu là sai lệch bản chất kế toán.",
            "Sai. Vì nhân sản phẩm với số nhân viên là công thức vô nghĩa phi tài chính.",
            "Sai. Vì biên lợi nhuận gộp biến động theo từng dòng hàng và mức chiết khấu cụ thể."
        ]
    ),
    (
        10,
        "Để đánh giá khả năng bù đắp định phí của từng đơn hàng PNJ, chỉ số `Contribution_Profit_VND` được tính theo công thức nào?",
        [
            "Lợi nhuận đóng góp = Lợi nhuận gộp (Gross_Profit) trừ đi Chi phí tiếp thị trực tiếp (Marketing_Cost) phân bổ cho đơn hàng",
            "Lợi nhuận đóng góp = Doanh thu thuần chia cho toàn bộ số lượng chi nhánh bán lẻ của PNJ đang hoạt động trên toàn quốc",
            "Lợi nhuận đóng góp = Lấy Chi phí Marketing nhân với tỷ lệ giảm giá chiết khấu rồi cộng thêm số tiền thuế giá trị gia tăng",
            "Lợi nhuận đóng góp luôn luôn bằng đúng con số Doanh thu thuần vì chi phí tiếp thị được coi là nguồn vốn tài trợ miễn phí"
        ],
        [
            "Đúng. Vì công thức quản trị tài chính: Contribution Profit = Gross Profit - Direct Marketing Cost, đo lường số tiền thực tế đóng góp vào việc trang trải định phí vận hành và tạo lãi ròng.",
            "Sai. Vì chia doanh thu cho số chi nhánh không ra lợi nhuận đóng góp của đơn hàng.",
            "Sai. Vì công thức nhân chi phí với chiết khấu là sai bản chất kinh tế.",
            "Sai. Vì chi phí tiếp thị là dòng tiền chi thực tế, không thể coi là tài trợ miễn phí."
        ]
    ),
    (
        10,
        "Khi xây dựng 4 bảng Pivot Table trên tab `03_Analysis_Pivot` của PNJ, thiết lập bộ lọc (Filter) bắt buộc nào phải áp dụng đồng nhất?",
        [
            "Luôn thiết lập bộ lọc Valid_Flag = 'Hợp lệ' để loại trừ các đơn lỗi số lượng và đơn đã hủy khỏi các bảng tổng hợp kinh doanh",
            "Không cần đặt bất kỳ bộ lọc nào vì dữ liệu sau khi copy đã tự động loại bỏ toàn bộ các lỗi sai sót mà không cần xử lý",
            "Chỉ lọc các đơn hàng có giá trị trên một trăm triệu đồng còn các đơn hàng nhỏ hơn thì bỏ qua không đưa vào báo cáo",
            "Lọc bỏ tất cả các giao dịch phát sinh vào các tháng mùa hè vì ban giám đốc PNJ không thích xem số liệu kinh doanh mùa thấp điểm"
        ],
        [
            "Đúng. Vì bộ lọc Valid_Flag = 'Hợp lệ' đảm bảo 100% bảng Pivot chỉ tổng hợp trên tập giao dịch thành công, loại trừ đơn hủy và đơn lỗi gây lệch số.",
            "Sai. Vì nếu không lọc, các đơn hủy và lỗi số lượng sẽ bị tính gộp làm sai lệch kết quả.",
            "Sai. Vì bỏ qua đơn nhỏ làm mất đi bức tranh toàn cảnh về AOV và cơ cấu khách hàng.",
            "Sai. Vì tự ý bỏ tháng thấp điểm làm sai lệch bức tranh mùa vụ cả năm của doanh nghiệp."
        ]
    ),
    (
        10,
        "Để phân tích nhịp mùa vụ 12 tháng tại PNJ trong Pivot Table 1, cấu hình các trường dữ liệu nào là chuẩn mực nhất?",
        [
            "Hàng (Rows): Month (1 đến 12); Giá trị (Values): Sum of Net_Revenue, Count of Order_ID và Sum of Contribution_Profit",
            "Hàng (Rows): Tên khách hàng; Cột (Columns): Số điện thoại; Giá trị (Values): Trung bình cộng của mã đơn hàng Order_ID",
            "Hàng (Rows): Màu sắc đá quý; Giá trị (Values): Số lượng trang giấy in báo cáo được sử dụng trong mỗi buổi họp giao ban",
            "Cột (Columns): Tên phần mềm máy tính; Giá trị (Values): Điểm số đánh giá mức độ hài lòng của nhân viên thu ngân"
        ],
        [
            "Đúng. Vì cấu hình Rows: Month và Values: Sum Net Revenue, Count Orders, Sum Contribution Profit phản ánh đầy đủ nhịp điệu doanh thu, lượng đơn và hiệu quả sinh lời theo chu kỳ 12 tháng.",
            "Sai. Vì đặt tên và số điện thoại khách hàng vào bảng phân tích mùa vụ là sai mục đích.",
            "Sai. Vì đếm số trang giấy in không liên quan đến nhịp mùa vụ kinh doanh.",
            "Sai. Vì phần mềm và điểm thu ngân không giải quyết bài toán biến động doanh thu theo thời gian."
        ]
    ),
    (
        10,
        "Trong Pivot Table 2 phân tích cơ cấu 4 Bộ sưu tập của PNJ, các chỉ số đo lường giá trị và hiệu quả nào cần được tính toán?",
        [
            "Doanh thu thuần, % Tỷ trọng doanh thu, Số lượng đơn, Giá trị trung bình đơn (AOV), Lợi nhuận gộp và Tỷ suất biên lợi nhuận gộp",
            "Chỉ tính tổng khối lượng vàng tính theo đơn vị tấn mà không quan tâm đến số tiền thu được và giá vốn hàng bán thực tế",
            "Số lượng tin nhắn chúc mừng sinh nhật mà PNJ đã gửi cho các khách hàng mua sắm tại cửa hàng trong suốt cả năm qua",
            "Đếm số lần khách hàng bước vào cửa hàng nhưng quay lưng đi ra mà không thực hiện bất kỳ giao dịch mua bán trang sức nào"
        ],
        [
            "Đúng. Vì bộ chỉ số toàn diện: Doanh thu thuần, % Tỷ trọng, Số đơn, AOV, Lợi nhuận gộp và Biên gộp % giúp phân loại chính xác nhóm sản phẩm chủ lực sinh lời và nhóm sản phẩm phễu.",
            "Sai. Vì quản trị kinh doanh bán lẻ cần đo lường bằng giá trị tài chính và biên lợi nhuận, không chỉ dựa vào khối lượng thô.",
            "Sai. Vì số tin nhắn chúc mừng không phản ánh cơ cấu tài chính của bộ sưu tập.",
            "Sai. Vì tệp dữ liệu giao dịch chỉ ghi nhận đơn hàng thành công, không có dữ liệu camera đếm khách."
        ]
    ),
    (
        10,
        "Để đánh giá hiệu quả kênh Sàn TMĐT Mall so với Cửa hàng truyền thống trên Pivot Table 3, các chỉ tiêu so sánh nào có ý nghĩa nhất?",
        [
            "Doanh thu thuần, Tỷ lệ chiết khấu giảm giá, Tỷ lệ chi phí tiếp thị trên doanh thu và Tỷ suất biên lợi nhuận đóng góp ròng",
            "So sánh xem nhân viên bán hàng tại cửa hàng có mặc đồng phục đẹp hơn nhân viên vận hành gian hàng trực tuyến hay không",
            "Đếm số lượng bình luận khen ngợi có chứa biểu tượng trái tim trên các bài đăng mạng xã hội của các gian hàng trực tuyến",
            "So sánh độ dài của tên miền website bán hàng với chiều dài biển hiệu quảng cáo treo trước mặt tiền của các cửa hàng vật lý"
        ],
        [
            "Đúng. Vì so sánh tài chính đa kênh: Tỷ lệ chiết khấu, Tỷ lệ Marketing/Doanh thu và Biên đóng góp bóc tách chính xác xem kênh sàn TMĐT có bị 'bào mòn biên lợi nhuận' bởi phí sàn và voucher hay không.",
            "Sai. Vì trang phục nhân viên không phản ánh hiệu quả tài chính của kênh bán.",
            "Sai. Vì số biểu tượng trái tim là chỉ số tương tác bề nổi, không đo lường được hiệu quả sinh lời.",
            "Sai. Vì so sánh độ dài tên miền với biển hiệu là phép so sánh ngô nghê phi kinh tế."
        ]
    ),
    (
        10,
        "Khi dựng Pivot Table 4 phân tích ma trận Vùng thị trường và Kênh bán hàng tại PNJ, cách hiển thị dữ liệu nào làm rõ tỷ trọng Online?",
        [
            "Đặt Rows là Region, Columns là Channel, Values là Net_Revenue và cấu hình hiển thị dạng % of Row để đo tỷ lệ thâm nhập số từng vùng",
            "Đặt toàn bộ các vùng thị trường vào một ô duy nhất và cộng gộp tất cả các kênh bán hàng lại thành một con số tổng duy nhất",
            "Chỉ hiển thị tên thành phố và ẩn toàn bộ các con số doanh thu để tạo sự tò mò cho các thành viên trong hội đồng chấm thi",
            "Đổi màu sắc của các dòng số liệu sang các màu ngẫu nhiên khác nhau mà không cần hiển thị tỷ lệ phần trăm đóng góp của các kênh"
        ],
        [
            "Đúng. Vì hiển thị % of Row (Tỷ trọng theo hàng): Cho thấy trong 100% doanh thu của từng vùng, kênh Online (Website + Sàn TMĐT) chiếm bao nhiêu %, chỉ ra ngay khoảng trống số tại Miền Tây và Miền Trung.",
            "Sai. Vì gộp chung vào 1 con số làm mất khả năng so sánh cơ cấu đa kênh giữa các vùng.",
            "Sai. Vì ẩn số liệu phá hủy mục tiêu phân tích định lượng của bài báo cáo.",
            "Sai. Vì đổi màu ngẫu nhiên gây rối mắt và không cung cấp thông tin phân tích."
        ]
    ),
    (
        10,
        "Quy tắc bố cục chuẩn mực của Executive Dashboard 1 màn hình trên tab `04_Dashboard_Report` của PNJ được sắp xếp như thế nào?",
        [
            "Đỉnh trang: Tiêu đề & 4 thẻ Scorecard KPI động; Thân trang: 4 biểu đồ trả lời bài toán chiến lược; Đáy trang: Khung Storytelling",
            "Dán toàn bộ bảng số liệu chi tiết hàng trăm dòng lên màn hình và chèn thêm các hình ảnh minh họa hoạt hình chuyển động liên tục",
            "Xếp chồng 15 biểu đồ lên nhau theo chiều dọc để người xem phải dùng con lăn chuột cuộn qua nhiều trang mới đọc hết thông tin",
            "Để màn hình hoàn toàn trống trơn và chỉ đặt một đường dẫn liên kết internet yêu cầu ban giám đốc tự bấm vào để xem số liệu"
        ],
        [
            "Đúng. Vì nguyên tắc Single-Screen Executive Dashboard: Phân tầng thông tin mạch lạc từ KPI tổng quan (Scorecards) -> Phân tích đối sánh trực quan (Charts) -> Đề xuất hành động (Storytelling) trong đúng 1 tầm mắt.",
            "Sai. Vì dán bảng chi tiết và ảnh hoạt hình gây nhiễu loạn thông tin nghiêm trọng.",
            "Sai. Vì xếp chồng 15 biểu đồ buộc người xem phải cuộn trang liên tục, phá vỡ nguyên tắc 1 màn hình.",
            "Sai. Vì để trống màn hình thể hiện sản phẩm chưa hoàn thiện và thiếu tôn trọng người xem."
        ]
    ),
    (
        10,
        "Thao tác kỹ thuật nào đảm bảo 4 thẻ KPI Scorecard trên Dashboard PNJ luôn hiển thị số liệu chính xác và có tính liên kết động?",
        [
            "Sử dụng công thức tham chiếu trực tiếp đến các ô tổng kết quả trên tab 03_Analysis_Pivot hoặc dùng hàm tính toán có điều kiện",
            "Gõ tay trực tiếp các con số kết quả vào ô tính và dùng bút dạ quang tô đậm viền khung của các thẻ chỉ số trên màn hình",
            "Lấy ngẫu nhiên số liệu doanh thu của một tập đoàn công nghệ nước ngoài dán vào thẻ KPI để tạo cảm giác số liệu rất hoành tráng",
            "Cài đặt mã lệnh tự động tăng thêm mười phần trăm giá trị của thẻ KPI sau mỗi lần người dùng bấm phím Enter trên bàn phím"
        ],
        [
            "Đúng. Vì Dynamic Referencing: Kết nối công thức trực tiếp từ bảng Pivot (=03_Analysis_Pivot!B5) hoặc dùng hàm GETPIVOTDATA giúp thẻ KPI tự động cập nhật đồng bộ khi dữ liệu thay đổi.",
            "Sai. Vì gõ tay số liệu tĩnh (Hard-coding) làm mất tính liên kết tự động và dễ sai sót khi cập nhật.",
            "Sai. Vì lấy số tập đoàn khác là hành vi ngụy tạo dữ liệu giả dối.",
            "Sai. Vì tự động tăng 10% mỗi lần bấm Enter làm sai lệch dữ liệu tài chính có chủ đích."
        ]
    ),
    (
        10,
        "Yêu cầu định dạng biểu đồ chuyên nghiệp trên Executive Dashboard của PNJ bao gồm những tiêu chuẩn khắt khe nào?",
        [
            "Đặt Action Title nêu rõ phát hiện kinh doanh, hiển thị Data Labels rõ nét, tắt Gridlines gây rối mắt và đồng bộ màu thương hiệu",
            "Sử dụng biểu đồ không gian ba chiều có đổ bóng đậm, bật toàn bộ các đường lưới dày đặc và dùng hiệu ứng màu cầu vồng rực rỡ",
            "Không đặt tên tiêu đề cho biểu đồ và ẩn toàn bộ các trục tọa độ để buộc người xem phải tự tưởng tượng ra ý nghĩa của các cột",
            "Chèn thêm nhiều hình ảnh cá nhân của các thành viên trong nhóm vào nền phía sau của các cột biểu đồ để tăng sự thu hút"
        ],
        [
            "Đúng. Vì tiêu chuẩn trực quan hóa điều hành: Action Title định hướng góc nhìn, nhãn số liệu Data Labels rõ ràng, tắt Gridlines để giảm Data-Ink ratio và phối màu theo nhận diện thương hiệu PNJ.",
            "Sai. Vì biểu đồ 3D, đường lưới dày và màu cầu vồng vi phạm nghiêm trọng nguyên tắc trực quan hóa.",
            "Sai. Vì ẩn tiêu đề và trục tọa độ biến biểu đồ thành hình vẽ vô nghĩa không thể đọc hiểu.",
            "Sai. Vì chèn ảnh cá nhân vào nền biểu đồ thể hiện sự thiếu nghiêm túc và làm mờ số liệu."
        ]
    ),
    (
        10,
        "Cách phân bổ thời lượng 5 đến 7 phút chuẩn mực nhất cho một nhóm khi thuyết trình bảo vệ đồ án cuối môn PNJ trước Hội đồng là gì?",
        [
            "1 phút Bối cảnh & Vấn đề -> 1 phút Quy trình làm sạch dữ liệu -> 3 phút Phát hiện cốt lõi trên Dashboard -> 1-2 phút Đề xuất 2026",
            "Dành toàn bộ 6 phút đầu tiên để giới thiệu lý lịch các thành viên và chỉ dành 30 giây cuối cùng để đọc lướt qua các con số kết quả",
            "Nói liên tục trong 15 phút về các khó khăn cá nhân khi học tập phần mềm và xin ban giám khảo thông cảm bỏ qua các phần chưa làm",
            "Dành 5 phút để đọc lại từng dòng định nghĩa lý thuyết trong sách giáo khoa rồi tuyên bố kết thúc buổi báo cáo của nhóm mình"
        ],
        [
            "Đúng. Vì cấu trúc thời gian thuyết trình điều hành vàng: Dành 60%–70% thời lượng cho Insights và Kế hoạch hành động thực tế, lướt nhanh bối cảnh và kỹ thuật xử lý để tối đa hóa giá trị phản biện.",
            "Sai. Vì giới thiệu cá nhân quá dài làm lãng phí thời gian quý báu của buổi báo cáo.",
            "Sai. Vì vượt thời gian gấp đôi và kể khổ vi phạm kỷ luật thời lượng và thiếu tính chuyên nghiệp.",
            "Sai. Vì đọc lại sách giáo khoa thể hiện sự lạc đề, không báo cáo vào kết quả của dự án."
        ]
    ),

    # ==================== 15 CÂU PHÂN TÍCH (difficulty = 11) ====================
    (
        11,
        "Số liệu thực hành PNJ cho thấy Doanh thu thuần Tháng 5–7 sụt giảm sâu so với các tháng đầu năm. Phân tích nguyên nhân kinh doanh?",
        [
            "Khoảng trũng mùa vụ tự nhiên sau đợt mua sắm cao điểm Tết, Vía Thần Tài và Ngày Quốc tế Phụ nữ, trước khi bước vào mùa cưới cuối năm",
            "Do nhân viên tại tất cả các cửa hàng PNJ trên toàn quốc đồng loạt xin nghỉ phép đi du lịch nên công ty phải đóng cửa tạm thời",
            "Do khách hàng tại Việt Nam không còn nhu cầu làm đẹp và tặng quà cho nhau trong suốt toàn bộ khoảng thời gian mùa hè hàng năm",
            "Do phần mềm kế toán tự động khóa sổ và không cho phép ghi nhận bất kỳ đơn hàng nào phát sinh trong giai đoạn quý hai của năm"
        ],
        [
            "Đúng. Vì tính chu kỳ mùa vụ đặc thù của ngành trang sức (Jewelry Seasonality): Quý 1 là đỉnh vụ (Tết, Thần tài, Valentine, 8/3), Quý 4 là mùa cưới; Quý 2 (Tháng 5–7) là khoảng trũng mùa vụ tự nhiên cần chiến lược kích cầu bổ trợ.",
            "Sai. Vì hệ thống bán lẻ vận hành liên tục theo ca, không có chuyện đóng cửa toàn quốc để đi du lịch.",
            "Sai. Vì nhu cầu làm đẹp luôn tồn tại, suy diễn khách hàng không có nhu cầu là phi thực tế.",
            "Sai. Vì phần mềm kế toán vận hành 24/7, không tự ý khóa sổ bỏ qua giao dịch kinh doanh."
        ]
    ),
    (
        11,
        "So sánh cơ cấu giữa Bộ sưu tập `KimCuong` và `BacSilver` tại PNJ, phân tích định vị chiến lược nào giải thích đúng bản chất?",
        [
            "Kim Cương đóng góp tỷ trọng lợi nhuận gộp tuyệt đối lớn và AOV cao; Bạc Silver có biên gộp cao nhưng AOV nhỏ, là phễu hút khách trẻ",
            "Kim Cương là dòng hàng giá rẻ bán đại trà cho học sinh; Bạc Silver là tài sản tích trữ chiến lược dành riêng cho giới siêu giàu",
            "Hai bộ sưu tập này có mức giá bán và đối tượng khách hàng mục tiêu giống hệt nhau nên PNJ nên gộp chung lại thành một dòng sản phẩm",
            "Bạc Silver gây thua lỗ nặng nề cho PNJ và doanh nghiệp nên loại bỏ hoàn toàn bộ sưu tập này ra khỏi danh mục kinh doanh ngay lập tức"
        ],
        [
            "Đúng. Vì chiến lược danh mục sản phẩm (Product Portfolio Strategy): Kim Cương là dòng sản phẩm sinh lời trụ cột (High Margin Value & High AOV); Bạc Silver là sản phẩm phễu (Entry-level Funnel) giúp trẻ hóa thương hiệu và thu hút Gen Z.",
            "Sai. Vì nhận định đảo ngược hoàn toàn bản chất giá trị của Kim Cương và Bạc.",
            "Sai. Vì hai dòng sản phẩm hướng tới hai phân khúc khách hàng và tầm ngân sách hoàn toàn khác nhau.",
            "Sai. Vì Bạc Silver đóng vai trò chiến lược trong việc mở rộng tệp khách hàng tương lai, không thể tùy tiện khai tử."
        ]
    ),
    (
        11,
        "Trên kênh `Sàn TMĐT Mall` của PNJ, nghịch lý nào thể hiện rõ điểm nghẽn về mặt tài chính trong các tháng thấp điểm?",
        [
            "Số lượng đơn hàng tăng trưởng mạnh nhưng Lợi nhuận đóng góp bị âm do lạm dụng chiết khấu sâu, tài trợ voucher và gánh nặng phí sàn",
            "Doanh thu bị giảm do người mua trên sàn thương mại điện tử chỉ thích thanh toán bằng các loại tiền xu cổ không còn lưu hành",
            "Các đơn hàng trên sàn đều bị hủy toàn bộ vì đơn vị vận chuyển từ chối giao các kiện hàng có chứa sản phẩm trang sức vàng bạc",
            "Sàn thương mại điện tử tự động chuyển toàn bộ doanh thu bán hàng của PNJ sang cho các cửa hàng tạp hóa nhỏ lẻ ở vùng nông thôn"
        ],
        [
            "Đúng. Vì bẫy tăng trưởng doanh số ảo (Unprofitable Volume Growth): Chạy theo số lượng đơn trên sàn TMĐT bằng cách giảm giá sốc cộng với phí hoa hồng sàn (Take rate 8%–12%) và voucher làm chi phí vượt biên lãi, dẫn tới bán càng nhiều càng lỗ ròng.",
            "Sai. Vì giao dịch trên sàn được thanh toán điện tử chuẩn mực, không dùng tiền xu cổ.",
            "Sai. Vì trang sức cao cấp có dịch vụ vận chuyển chuyên biệt bảo hiểm giá trị cao, không bị hủy toàn bộ.",
            "Sai. Vì sàn đối soát tài chính minh bạch theo hợp đồng, không chuyển tiền sang đơn vị khác."
        ]
    ),
    (
        11,
        "Khi phân tích ma trận Vùng thị trường, lý do kinh doanh nào chứng minh `Miền Tây` và `Miền Trung` là dư địa O2O lớn cho PNJ năm 2026?",
        [
            "Tỷ trọng doanh thu kênh Online tại đây hiện dưới 10% nhưng mạng lưới showroom đã phủ rộng, tạo điều kiện vàng để mở rộng mô hình O2O",
            "Người tiêu dùng tại hai miền này hoàn toàn không biết sử dụng mạng internet và điện thoại thông minh nên rất dễ bị thuyết phục",
            "Tại hai khu vực này hiện nay chưa có bất kỳ cửa hàng bán vàng bạc nào khác hoạt động nên PNJ đang nắm giữ một trăm phần trăm thị phần",
            "Chi phí thuê mặt bằng mở cửa hàng tại Miền Tây và Miền Trung hoàn toàn miễn phí theo chính sách hỗ trợ kinh tế của nhà nước"
        ],
        [
            "Đúng. Vì dư địa chuyển đổi số (O2O Opportunity): Tỷ trọng Online hiện rất thấp phản ánh tiềm năng chưa khai thác; kết hợp với mạng lưới cửa hàng vật lý sẵn có làm điểm giao nhận (Click & Collect) sẽ tạo đột phá tăng trưởng đa kênh.",
            "Sai. Vì tỷ lệ dùng internet và smartphone tại các tỉnh thành đều rất cao, nhận định thiếu tôn trọng thực tế.",
            "Sai. Vì các tiệm vàng truyền thống tại địa phương cạnh tranh rất mạnh mẽ.",
            "Sai. Vì mặt bằng kinh doanh tại các trục phố lớn đều phải thuê theo giá thị trường, không có chuyện miễn phí."
        ]
    ),
    (
        11,
        "Tại sao trong quản trị tài chính bán lẻ trang sức PNJ, `Contribution Profit` lại phản ánh hiệu quả vận hành thực chất hơn `Gross Profit`?",
        [
            "Vì Lợi nhuận đóng góp đã trừ đi chi phí tiếp thị trực tiếp, bóc tách được liệu doanh thu có bị mua bằng việc chi quảng cáo quá đà hay không",
            "Vì Lợi nhuận gộp là con số do máy tính tự nghĩ ra còn Lợi nhuận đóng góp mới là con số do con người tính toán cẩn thận bằng tay",
            "Vì Lợi nhuận đóng góp luôn luôn có giá trị lớn hơn Lợi nhuận gộp trong mọi trường hợp kinh doanh của các doanh nghiệp bán lẻ",
            "Vì các cơ quan thuế chỉ kiểm tra chỉ số Lợi nhuận đóng góp còn chỉ số Lợi nhuận gộp thì không bao giờ được ghi vào báo cáo tài chính"
        ],
        [
            "Đúng. Vì Lợi nhuận đóng góp (Contribution Profit = Gross Profit - Direct Marketing) đo lường chính xác sức khỏe kinh doanh sau khi loại bỏ chi phí tiếp thị để kéo đơn; ngăn chặn tình trạng lãi gộp cao nhưng thực chất bị âm vốn do chi phí quảng cáo quá đà.",
            "Sai. Vì cả hai chỉ số đều được tính toán theo công thức chuẩn mực khoa học.",
            "Sai. Vì Contribution Profit bằng Gross Profit trừ chi phí Marketing nên luôn nhỏ hơn hoặc bằng Gross Profit.",
            "Sai. Vì cơ quan thuế kiểm tra Báo cáo tài chính chuẩn mực (P&L) bắt đầu từ Lợi nhuận gộp."
        ]
    ),
    (
        11,
        "Khi tính chỉ số AOV (Average Order Value) của từng bộ sưu tập trên Pivot Table, vì sao không được lấy trung bình cột `Unit_Price`?",
        [
            "Trung bình cộng đơn giá bỏ qua số lượng mua trên đơn và mức chiết khấu, gây sai lệch nghiêm trọng quy mô chi tiêu thực tế của khách",
            "Vì phần mềm Google Sheets không hỗ trợ chức năng tính trung bình cộng đối với các cột số liệu có giá trị lớn hơn mười triệu đồng",
            "Vì giá niêm yết của các sản phẩm trang sức kim cương là bí mật quốc gia không được phép đưa vào các phép tính toán thống kê",
            "Vì việc tính trung bình cộng đơn giá sẽ làm cho máy tính bị quá tải bộ nhớ và tự động tắt nguồn màn hình hiển thị ngay lập tức"
        ],
        [
            "Đúng. Vì AOV (Giá trị trung bình đơn hàng) chuẩn mực được tính bằng `Tổng Doanh thu thuần / Tổng Số đơn hàng`. Trung bình cộng đơn giá (Average of Unit Price) chỉ là trung bình của bảng giá niêm yết, bỏ qua giỏ hàng nhiều món và chiết khấu.",
            "Sai. Vì Google Sheets tính toán trung bình các con số hàng tỷ đồng bình thường.",
            "Sai. Vì giá niêm yết là thông tin công khai với người tiêu dùng.",
            "Sai. Vì phép tính trung bình không gây quá tải hay sập nguồn máy tính."
        ]
    ),
    (
        11,
        "Biểu đồ Pareto cho thấy 20% số lượng SKU trang sức cao cấp mang lại 80% tổng lợi nhuận gộp của PNJ. Insight quản trị hàng tồn kho là gì?",
        [
            "Tập trung vốn lưu động và kiểm soát tồn kho tối ưu cho nhóm 20% SKU chủ lực này; tránh đọng vốn vào nhóm SKU đuôi dài bán chậm",
            "Ngừng kinh doanh toàn bộ nhóm hai mươi phần trăm SKU này để chuyển sang sản xuất các mặt hàng đồ gia dụng bằng nhựa giá rẻ",
            "Chia đều nguồn vốn nhập hàng thành các phần bằng nhau cho tất cả các mã hàng bất kể khả năng sinh lời và sức tiêu thụ thực tế",
            "Tăng giá bán của nhóm hàng này lên gấp mười lần để hạn chế khách hàng mua sắm nhằm giảm bớt áp lực công việc cho nhân viên kho"
        ],
        [
            "Đúng. Vì nguyên lý quản trị tồn kho ABC theo quy luật Pareto: 20% SKU chủ lực (Class A) tạo 80% lợi nhuận cần được ưu tiên bảo vệ nguồn cung, tránh đứt hàng (Stock-out); đồng thời tinh gọn nhóm hàng đuôi dài để giải phóng dòng tiền lưu động.",
            "Sai. Vì ngừng kinh doanh nhóm 20% chủ lực sẽ triệt tiêu 80% lợi nhuận của toàn hệ thống.",
            "Sai. Vì chia đều vốn nhập hàng cho hàng bán chậm gây ứ đọng vốn và nguy cơ chôn vốn chết (Dead stock).",
            "Sai. Vì tăng giá phi lý làm mất khách hàng cao cấp vào tay các thương hiệu cạnh tranh."
        ]
    ),
    (
        11,
        "Phân tích hậu quả nếu nhóm thuyết trình sử dụng quá 7 phút thời lượng quy định khi báo cáo trước Ban Giám khảo chấm thi tốt nghiệp?",
        [
            "Bị ngắt lời khi chưa kịp trình bày Đề xuất chiến lược 2026, làm mất điểm tiêu chí Quản trị thời gian và gây ấn tượng thiếu kỷ luật",
            "Được ban giám khảo cộng thêm gấp đôi số điểm vì nhóm đã thể hiện được sự nhiệt tình và khả năng nói chuyện lưu loát phi thường",
            "Không có hậu quả nào vì thời lượng quy định trong đề thi chỉ là con số ước lượng mang tính chất trang trí cho đẹp văn bản",
            "Toàn bộ các thành viên trong nhóm sẽ bị trừ toàn bộ số tiền học bổng của tất cả các kỳ học tiếp theo tại trường đại học"
        ],
        [
            "Đúng. Vì kỷ luật thời lượng trong giao tiếp điều hành (Executive Pitching Discipline): Trình bày quá giờ khiến bài nói bị cắt ngang khi chưa đến phần kiến nghị giải pháp, trực tiếp bị trừ điểm rubric và thể hiện sự thiếu tôn trọng thời gian của Hội đồng.",
            "Sai. Vì nói quá giờ bị trừ điểm, không bao giờ được cộng điểm.",
            "Sai. Vì thời lượng thuyết trình là tiêu chí chấm điểm bắt buộc trong mọi hội đồng đánh giá.",
            "Sai. Vì mức xử lý là trừ điểm bài thi theo rubric chứ không thu hồi học bổng các kỳ khác."
        ]
    ),
    (
        11,
        "Khi giám khảo chất vấn: 'Tại sao Biên đóng góp tháng 6 của sàn TMĐT lại âm 15% khi doanh thu vẫn đạt 2 tỷ?', bạn giải trình thế nào?",
        [
            "Bóc tách số liệu chứng minh: Chiết khấu 18% cộng phí sàn và chi phí quảng cáo 20% đã vượt quá mức biên gộp 23% của sản phẩm bán trên sàn",
            "Thừa nhận rằng nhóm đã làm sai số liệu và hứa với ban giám khảo sẽ về nhà tính toán lại toàn bộ bài làm vào tuần sau",
            "Đổ lỗi cho sàn thương mại điện tử đã bí mật trừ bớt tiền trong tài khoản ngân hàng của công ty PNJ mà không thông báo trước",
            "Khẳng định rằng trong kinh doanh bán lẻ thì biên lợi nhuận bị âm là dấu hiệu tuyệt vời chứng minh doanh nghiệp đang phát triển tốt"
        ],
        [
            "Đúng. Vì giải trình số liệu dựa trên cấu trúc chi phí (Cost Breakdown Defense): Doanh thu 2 tỷ nhưng chiết khấu 18% + Phí sàn & Marketing 20% = 38% chi phí biến đổi, trong khi biên gộp chỉ 23% -> Biên đóng góp ròng âm 15% là hoàn toàn chuẩn xác về mặt toán học và tài chính.",
            "Sai. Vì thừa nhận sai số khi số liệu phản ánh đúng thực tế kinh doanh là thiếu tự tin và hổng kiến thức.",
            "Sai. Vì đổ lỗi vô căn cứ cho sàn thể hiện sự thiếu chuyên nghiệp.",
            "Sai. Vì biên lợi nhuận âm là dấu hiệu cảnh báo nguy hiểm, không thể coi là dấu hiệu tốt."
        ]
    ),
    (
        11,
        "Phân tích rủi ro khi một bản báo cáo Dashboard chỉ trình bày các con số tỷ lệ phần trăm (%) tăng trưởng mà thiếu số tuyệt đối (VNĐ)?",
        [
            "Tạo ra ảo giác thành công khi danh mục rất nhỏ tăng trưởng phần trăm cao nhưng số tiền lãi thực tế mang về cho công ty không đáng kể",
            "Làm cho toàn bộ các công thức tính toán trên phần mềm Google Sheets bị chuyển đổi thành các chuỗi văn bản không thể cộng trừ",
            "Giúp bảo mật tuyệt đối các con số tài chính của doanh nghiệp mà không làm ảnh hưởng đến khả năng ra quyết định của ban giám đốc",
            "Không có rủi ro nào vì trong quản trị kinh doanh hiện đại người ta chỉ quan tâm đến các con số phần trăm chứ không nhìn số tiền mặt"
        ],
        [
            "Đúng. Vì bẫy quy mô tỷ lệ phần trăm (Percentage Scale Distortion): Danh mục nhỏ tăng +200% nhưng chỉ mang về thêm 20 triệu VNĐ, trong khi ngành trụ cột giảm -5% làm mất 5 tỷ VNĐ; nếu chỉ nhìn % lãnh đạo sẽ phân bổ nhầm nguồn lực chiến lược.",
            "Sai. Vì việc hiển thị % không làm hỏng công thức của Google Sheets.",
            "Sai. Vì thiếu số tuyệt đối khiến ban giám đốc không thể hoạch định ngân sách và dòng tiền.",
            "Sai. Vì doanh nghiệp sống bằng dòng tiền và lợi nhuận tuyệt đối chứ không trả lương bằng phần trăm."
        ]
    ),
    (
        11,
        "Phân tích hệ lụy chiến lược nếu PNJ quyết định cắt bỏ hoàn toàn ngân sách tiếp thị cho Bộ sưu tập `BacSilver` vì doanh thu thấp?",
        [
            "Làm mất phễu tiếp cận khách hàng trẻ Gen Z, cắt đứt lộ trình nuôi dưỡng và chuyển đổi khách hàng lên các dòng trang sức cao cấp sau này",
            "Giúp công ty PNJ ngay lập tức trở thành tập đoàn kinh doanh trang sức có lợi nhuận cao nhất trên phạm vi toàn cầu",
            "Toàn bộ các khách hàng trẻ tuổi sẽ tự động chuyển sang mua sắm các bộ trang sức kim cương đắt tiền tại các cửa hàng của PNJ",
            "Không có hệ lụy nào vì các khách hàng trẻ tuổi thường không có thói quen mua sắm trang sức khi bước vào độ tuổi đi làm"
        ],
        [
            "Đúng. Vì vai trò phễu khách hàng trọn đời (Customer Lifetime Value Funnel): Khách hàng Gen Z bắt đầu bằng Bạc Silver khi có thu nhập khởi điểm; trải nghiệm thương hiệu tốt sẽ chuyển đổi họ thành người mua Vàng 18K và Kim Cương khi kết hôn và thăng tiến sự nghiệp; cắt Bạc là triệt tiêu khách hàng tương lai.",
            "Sai. Vì cắt ngân sách một dòng hàng không thể biến công ty thành số một toàn cầu.",
            "Sai. Vì khách trẻ chưa có tích lũy tài chính sẽ không thể mua ngay kim cương hàng chục triệu.",
            "Sai. Vì Gen Z là tệp khách hàng tiêu dùng trang sức thời trang phát triển nhanh nhất."
        ]
    ),
    (
        11,
        "Khi đối chiếu số tổng doanh thu, tại sao con số trên Pivot Table 1 lại nhỏ hơn con số tính bằng `=SUM(02_Clean_Data!G:G)`?",
        [
            "Bảng Pivot Table đã áp dụng bộ lọc Valid_Flag = 'Hợp lệ' để loại trừ đơn lỗi và đơn hủy, trong khi hàm SUM cộng gộp cả các đơn không thành công",
            "Do thuật toán máy tính tự động khấu trừ một khoản tiền hoa hồng trung gian khi chuyển đổi dữ liệu từ bảng phẳng sang Pivot Table",
            "Do bảng Pivot Table chỉ có khả năng cộng được các số nguyên còn các số thập phân có dấu phẩy thì bị bỏ qua không tính toán",
            "Đây là lỗi phần mềm không thể khắc phục và chuyên viên phân tích bắt buộc phải gõ tay đè số liệu lên bảng Pivot Table cho bằng nhau"
        ],
        [
            "Đúng. Vì cơ chế lọc dữ liệu: Pivot Table áp dụng điều kiện `Valid_Flag = 'Hợp lệ'` (loại bỏ đơn hủy và đơn lỗi số lượng), trong khi hàm SUM tham chiếu nguyên cột G tính gộp cả các dòng đơn không hợp lệ.",
            "Sai. Vì phần mềm không tự ý khấu trừ hoa hồng khi tổng hợp Pivot Table.",
            "Sai. Vì Pivot Table tính toán số thực và số thập phân hoàn toàn chính xác.",
            "Sai. Vì chênh lệch có nguyên nhân nghiệp vụ rõ ràng, gõ tay đè số là sai nguyên tắc."
        ]
    ),
    (
        11,
        "Tại sao việc sử dụng Biểu đồ tròn (Pie Chart) để thể hiện xu hướng biến động doanh thu qua 12 tháng tại PNJ là sai lầm phân tích?",
        [
            "Biểu đồ tròn không thể hiện được tính liên tục của chuỗi thời gian và gây rối loạn thị giác khi chia thành 12 lát cắt quá hẹp",
            "Vì biểu đồ tròn chỉ được phép sử dụng cho các bài toán phân tích của các doanh nghiệp kinh doanh bánh ngọt và đồ ăn nhanh",
            "Vì phần mềm bảng tính Google Sheets nghiêm cấm tuyệt đối việc vẽ biểu đồ tròn khi số lượng dòng dữ liệu lớn hơn mười dòng",
            "Vì biểu đồ tròn luôn luôn làm sai lệch các con số doanh thu thực tế của doanh nghiệp thành các con số có giá trị nhỏ hơn"
        ],
        [
            "Đúng. Vì nguyên tắc trực quan hóa chuỗi thời gian (Time-series Visualization): Biến động 12 tháng bắt buộc dùng Line Chart hoặc Column Chart để thấy rõ xu hướng tăng giảm; Pie Chart chia 12 lát cắt khiến mắt người không thể so sánh góc độ và mất đi trục thời gian liên tục.",
            "Sai. Vì biểu đồ tròn dùng cho phân tích cơ cấu tỷ trọng (Composition), không liên quan đến ngành bánh ngọt.",
            "Sai. Vì Google Sheets cho phép vẽ biểu đồ tròn với số lượng lát cắt tùy ý, nhưng khuyến cáo không nên vẽ quá 5-6 lát.",
            "Sai. Vì loại biểu đồ chỉ ảnh hưởng đến khả năng truyền đạt trực quan chứ không làm thay đổi giá trị số liệu."
        ]
    ),
    (
        11,
        "Thái độ và phương pháp ứng phó chuẩn mực nhất khi Hội đồng Giám khảo chỉ ra một sai sót nhỏ trong công thức của nhóm là gì?",
        [
            "Lắng nghe cầu thị, thừa nhận sai sót kỹ thuật, nhanh chóng truy xuất lại dữ liệu gốc để giải thích logic cốt lõi và phương án khắc phục",
            "Cắt ngang lời giảng viên và khẳng định phần mềm máy tính không bao giờ sai nên giảng viên đã nhìn nhầm số liệu của nhóm",
            "Bật khóc ngay trên sân khấu và đề nghị hội đồng giám khảo hủy bỏ toàn bộ buổi thuyết trình của cả lớp để bảo vệ danh dự",
            "Đổ hoàn toàn trách nhiệm cho một thành viên vắng mặt trong nhóm và tuyên bố mình không liên quan gì đến công thức tính toán đó"
        ],
        [
            "Đúng. Vì tác phong phản biện chuyên nghiệp (Professional Demeanor): Chân thành tiếp thu ý kiến của giám khảo, bình tĩnh truy xuất dữ liệu để giải trình logic phân tích và đưa ra giải pháp khắc phục ngay lập tức thể hiện sự chín chắn của một Data Analyst.",
            "Sai. Vì cãi cự bảo thủ và đổ lỗi cho giám khảo vi phạm đạo đức học thuật.",
            "Sai. Vì khóc lóc và đòi hủy buổi thi là hành vi thiếu kiểm soát cảm xúc.",
            "Sai. Vì đổ lỗi cho bạn vắng mặt thể hiện sự thiếu tinh thần trách nhiệm đồng đội."
        ]
    ),
    (
        11,
        "Đánh giá tính khả thi của đề xuất: 'Giảm giá 50% toàn bộ trang sức Vàng 18K trên sàn TMĐT vào Tháng 6 để kích cầu doanh số'?",
        [
            "Không khả thi vì phá hủy hoàn toàn biên lợi nhuận gộp, làm xói mòn hình ảnh thương hiệu cao cấp và gây nguy cơ phá vỡ thị trường",
            "Rất khả thi vì giảm giá sâu sẽ giúp PNJ bán hết toàn bộ số lượng vàng trong kho và thu về số tiền lãi kỷ lục trong lịch sử",
            "Đề xuất này là giải pháp bắt buộc theo quy định của nhà nước đối với tất cả các doanh nghiệp bán lẻ vàng bạc đá quý tại Việt Nam",
            "Hoàn toàn khả thi vì chi phí sản xuất trang sức vàng 18K trên thực tế bằng không nên giảm giá bao nhiêu doanh nghiệp vẫn có lãi"
        ],
        [
            "Đúng. Vì phân tích chiến lược giá trang sức cao cấp (Luxury Pricing Strategy): Vàng 18K có giá vốn nguyên liệu chiếm tỷ trọng lớn trong cơ cấu giá; giảm giá 50% sẽ gây lỗ gộp nặng nề, làm rẻ rúng định vị thương hiệu trang sức cao cấp của PNJ và thu hút khách săn sale ngắn hạn.",
            "Sai. Vì bán lỗ 50% sẽ dẫn tới bán càng nhiều càng lỗ vốn nặng.",
            "Sai. Vì nhà nước không quy định mức giảm giá ép buộc đối với trang sức thương mại.",
            "Sai. Vì vàng 18K có giá vốn vàng và đá quý rất đắt đỏ, không thể coi chi phí bằng không."
        ]
    ),

    # ==================== 12 CÂU SÁNG TẠO (difficulty = 6) ====================
    (
        6,
        "Bạn hãy thiết kế Khung kể chuyện dữ liệu 4 phần (Data Storytelling Framework) chuẩn mực cho buổi báo cáo chiến lược trước HĐQT PNJ?",
        [
            "Phần 1: Bối cảnh & Cơ hội 2025 -> Phần 2: Điểm nghẽn mùa vụ & Chi phí -> Phần 3: Insight đa chiều từ dữ liệu -> Phần 4: Đề xuất hành động 2026",
            "Phần 1: Kể chuyện cười -> Phần 2: Đọc thuộc công thức -> Phần 3: Trình chiếu bảng số thô -> Phần 4: Cảm ơn và xin điểm tối đa",
            "Phần 1: Khen ngợi công ty -> Phần 2: Chê bai đối thủ -> Phần 3: Nhờ máy tính tự nói -> Phần 4: Rút lui khỏi phòng thuyết trình",
            "Phần 1: In tệp ra giấy -> Phần 2: Phát cho mọi người -> Phần 3: Yêu cầu tự đọc -> Phần 4: Tuyên bố kết thúc dự án tốt nghiệp"
        ],
        [
            "Đúng. Vì cấu trúc kể chuyện điều hành chuẩn quốc tế: Context (Thiết lập bối cảnh) -> Conflict (Xác định điểm nghẽn và thách thức mùa vụ) -> Climax/Insight (Khai phá giải pháp từ dữ liệu) -> Resolution (Lộ trình hành động đột phá năm 2026).",
            "Sai. Vì kể chuyện cười và xin điểm thể hiện sự cợt nhả, thiếu nghiêm túc.",
            "Sai. Vì chê bai đối thủ thiếu căn cứ không tạo nên giá trị phân tích khoa học.",
            "Sai. Vì phát giấy bắt tự đọc là sự trốn tránh trách nhiệm thuyết trình của người phân tích."
        ]
    ),
    (
        6,
        "Để khắc phục tình trạng kênh Sàn TMĐT bị bào mòn biên lợi nhuận vào tháng thấp điểm, giải pháp cơ cấu danh mục nào sáng tạo nhất?",
        [
            "Chỉ bán các combo quà tặng Bạc Silver độc quyền và phụ kiện nhỏ gọn trên sàn; giữ nguyên giá niêm yết các dòng cao cấp tại showroom",
            "Đồng loạt giảm giá một trăm phần trăm tất cả các mặt hàng kim cương trên sàn thương mại điện tử để giành vị trí dẫn đầu thị phần",
            "Đóng cửa vĩnh viễn toàn bộ các gian hàng trực tuyến để chuyển toàn bộ ngân sách sang in ấn các tờ rơi phát tại các ngã tư đường phố",
            "Tự động tăng giá bán trên sàn lên gấp năm lần giá niêm yết tại cửa hàng để bù đắp cho các khoản phí hoa hồng của sàn thương mại"
        ],
        [
            "Đúng. Vì phân hóa danh mục đa kênh (Channel Assortment Strategy): Đẩy các SKU có giá trị nhỏ, biên gộp cao (Bạc Silver, combo quà tặng) lên sàn TMĐT để tối ưu chi phí vận chuyển và phí sàn; giữ các dòng cao cấp (Kim Cương, Vàng 18K) tại showroom để bảo toàn biên lợi nhuận và trải nghiệm khách hàng.",
            "Sai. Vì giảm giá 100% kim cương là hành vi tự hủy tài chính vô căn cứ.",
            "Sai. Vì rút khỏi sàn TMĐT là bỏ lỡ kênh tiếp cận thế hệ tiêu dùng số.",
            "Sai. Vì tăng giá gấp 5 lần trên sàn sẽ triệt tiêu hoàn toàn lượng khách mua hàng trực tuyến."
        ]
    ),
    (
        6,
        "Dựa trên insight dữ liệu mùa vụ, bạn hãy thiết kế Chiến lược kích cầu ngược mùa (Counter-seasonal Campaign) cho PNJ vào Tháng 5–7?",
        [
            "Chiến dịch 'Kỷ niệm tình yêu mùa hè' và 'Trang sức phong thủy đón tài lộc' kết hợp dịch vụ làm sạch trang sức miễn phí tại showroom",
            "Thông báo đóng cửa bảo trì toàn bộ hệ thống bán lẻ trong suốt 3 tháng mùa hè để toàn thể nhân viên nghỉ ngơi dưỡng sức",
            "Yêu cầu mỗi nhân viên bán hàng phải tự bỏ tiền túi ra mua một chiếc nhẫn vàng mỗi tuần để duy trì doanh thu đều đặn cho chi nhánh",
            "Tuyên bố tặng miễn phí toàn bộ các sản phẩm trang sức vàng bạc cho bất kỳ khách hàng nào bước chân vào cửa hàng vào ngày thứ hai"
        ],
        [
            "Đúng. Vì chiến lược kích cầu ngược mùa dựa trên dữ liệu (Data-driven Counter-seasonal Strategy): Tạo ra lý do mua hàng mới (Kỷ niệm ngày cưới, trang sức phong thủy hè) kết hợp dịch vụ gia tăng (làm sạch trang sức miễn phí) để kéo lưu lượng khách hàng đến showroom trong tháng thấp điểm.",
            "Sai. Vì đóng cửa 3 tháng khiến chi phí định phí mặt bằng gây tổn thất nặng nề.",
            "Sai. Vì ép nhân viên tự mua hàng là hành vi vi phạm pháp luật lao động và ngụy tạo doanh số ảo.",
            "Sai. Vì tặng miễn phí làm mất trắng tài sản của doanh nghiệp mà không tạo ra doanh thu."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế Mô hình phễu chuyển đổi khách hàng trọn đời từ `BacSilver` sang `KimCuong` cho tệp khách hàng trẻ của PNJ?",
        [
            "Chính sách tích điểm nâng hạng VIP, ưu đãi thu cũ đổi mới và tặng voucher độc quyền nhân dịp cột mốc sự nghiệp hoặc kết hôn của khách",
            "Bắt buộc tất cả các khách hàng khi mua một món trang sức bạc phải ký cam kết trong vòng một năm sau bắt buộc phải mua kim cương",
            "Tự động gửi tin nhắn đe dọa sẽ khóa tài khoản thành viên nếu khách hàng không nâng cấp lên mua sắm các bộ trang sức đắt tiền hơn",
            "Mô hình này hoàn toàn không thể thực hiện được vì người đã mua trang sức bạc thì cả đời sẽ không bao giờ có đủ tiền mua kim cương"
        ],
        [
            "Đúng. Vì cơ chế nuôi dưỡng giá trị trọn đời (Customer Lifecycle Nurturing): Thu hút khách trẻ bằng Bạc -> Chăm sóc qua hệ thống Loyalty -> Kích hoạt chương trình Thu cũ đổi mới và Ưu đãi mùa cưới để đồng hành cùng sự trưởng thành tài chính của khách hàng.",
            "Sai. Vì bắt ký cam kết ép mua là hành vi xâm phạm quyền tự do tiêu dùng.",
            "Sai. Vì gửi tin nhắn đe dọa vi phạm pháp luật và phá hủy hoàn toàn uy tín thương hiệu.",
            "Sai. Vì thu nhập của người trẻ tăng theo thời gian, nhận định người mua bạc không bao giờ mua kim cương là định kiến sai lầm."
        ]
    ),
    (
        6,
        "Dựa trên kết quả phân tích dữ liệu, bạn hãy thiết kế Kế hoạch hành động 3 trụ cột chiến lược năm 2026 cho Ban Giám đốc PNJ?",
        [
            "Trụ cột 1: Tối ưu chi phí sàn TMĐT; Trụ cột 2: Khai phá dư địa O2O Miền Tây và Miền Trung; Trụ cột 3: Chiến dịch kích cầu mùa trũng",
            "Trụ cột 1: Xây thêm tòa nhà trụ sở mới; Trụ cột 2: Thay đổi toàn bộ logo công ty sang màu tím; Trụ cột 3: Tổ chức thi đấu thể thao",
            "Trụ cột 1: Sa thải toàn bộ nhân viên cũ; Trụ cột 2: Tuyển dụng lại nhân viên mới; Trụ cột 3: Tăng giá bán toàn bộ sản phẩm lên gấp đôi",
            "Trụ cột 1: Vay vốn ngân hàng tối đa; Trụ cột 2: Chuyển sang kinh doanh bất động sản; Trụ cột 3: Ngừng kinh doanh ngành trang sức"
        ],
        [
            "Đúng. Vì 3 trụ cột chiến lược giải quyết trọn vẹn 3 phát hiện cốt lõi từ dữ liệu: Chống bào mòn biên lãi trên sàn TMĐT, mở rộng thị phần tại các vùng có dư địa số cao và san phẳng khoảng trũng doanh thu mùa hè.",
            "Sai. Vì xây trụ sở và đổi màu logo không giải quyết bài toán tăng trưởng doanh thu và lợi nhuận bán lẻ.",
            "Sai. Vì sa thải hàng loạt gây xáo trộn vận hành và tăng giá bừa bãi sẽ đánh mất khách hàng.",
            "Sai. Vì từ bỏ ngành nghề kinh doanh cốt lõi để đầu cơ là chiến lược phiêu lưu nguy hiểm."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế cơ chế Cảnh báo sớm tự động (Early Warning System) trên Dashboard PNJ để ngăn chặn nguy cơ bán hàng lỗ gộp?",
        [
            "Sử dụng Conditional Formatting đổi màu đỏ cảnh báo khi Tỷ lệ chiết khấu vượt quá 15% hoặc Tỷ suất biên đóng góp rơi xuống dưới 10%",
            "Cài đặt chuông báo động cứu hỏa phát ra tiếng kêu thật to khắp văn phòng mỗi khi có một nhân viên thu ngân bấm nhầm mã sản phẩm",
            "Tự động xóa toàn bộ bảng tính và tắt máy tính của nhân viên nếu biên lợi nhuận của một đơn hàng bị âm dưới năm phần trăm",
            "Hệ thống cảnh báo sớm không cần thiết vì các nhà quản trị doanh nghiệp chỉ cần đợi đến cuối năm xem báo cáo kiểm toán là đủ"
        ],
        [
            "Đúng. Vì cơ chế kiểm soát trực quan tự động (Automated Visual Alert): Ứng dụng Conditional Formatting với các ngưỡng tài chính an toàn giúp nhà quản trị nhận diện ngay lập tức các dòng hàng hoặc kênh bán đang bị bào mòn biên lợi nhuận để can thiệp kịp thời.",
            "Sai. Vì chuông báo cháy chỉ dùng cho tình huống khẩn cấp an toàn tính mạng, không dùng cho nghiệp vụ bán hàng.",
            "Sai. Vì xóa tệp và tắt máy làm mất mát dữ liệu và gián đoạn vận hành kinh doanh.",
            "Sai. Vì chờ đến cuối năm mới biết lỗ là tư duy thụ động, gây tổn thất tài chính không thể cứu vãn."
        ]
    ),
    (
        6,
        "Để bảo vệ đề xuất phân bổ ngân sách năm 2026 một cách thuyết phục nhất trước HĐQT PNJ, cấu trúc câu trả lời phản biện nào là tối ưu?",
        [
            "Khẳng định kết luận -> Dẫn chứng con số định lượng trên Dashboard -> Phân tích cơ chế tác động tài chính -> Đưa ra giải pháp dự phòng",
            "Kể lại toàn bộ quá trình thức đêm làm bài của nhóm và tha thiết xin hội đồng quản trị thông qua đề xuất vì sự vất vả đó",
            "Lấy ý kiến cá nhân của người thân trong gia đình làm căn cứ khoa học duy nhất để chứng minh đề xuất của mình là hoàn toàn đúng",
            "Từ chối trả lời tất cả các câu hỏi của hội đồng quản trị vì cho rằng các câu hỏi chất vấn đều mang tính chất làm khó sinh viên"
        ],
        [
            "Đúng. Vì cấu trúc phản biện điều hành chuẩn mực (Executive Q&A Structure): Trả lời trực diện vào trọng tâm, chứng minh bằng dữ liệu trên Dashboard, giải thích mối quan hệ nhân quả tài chính và chủ động nêu phương án quản trị rủi ro.",
            "Sai. Vì kể lể vất vả là biểu hiện của sự yếu kém và thiếu tính chuyên nghiệp.",
            "Sai. Vì ý kiến người thân mang tính chủ quan cảm tính, không có giá trị học thuật và thực tiễn kinh doanh.",
            "Sai. Vì từ chối trả lời là vi phạm nguyên tắc bảo vệ đồ án và bị đánh trượt tiêu chí phản biện."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế bố cục Slide Tóm tắt Điều hành 1 trang (1-Page Executive Summary) dành riêng cho Tổng Giám đốc PNJ?",
        [
            "Khối 1: Hiện trạng doanh thu 2025 và tỷ lệ đạt kế hoạch -> Khối 2: 3 Điểm nghẽn cốt lõi -> Khối 3: 3 Giải pháp đột phá kèm ROI kỳ vọng",
            "Dán toàn bộ năm nghìn dòng dữ liệu giao dịch chi tiết lên slide và sử dụng cỡ chữ siêu nhỏ để nhét vừa vào một trang trình chiếu",
            "Để một trang trình chiếu trắng tinh và chỉ viết đúng một câu danh ngôn bất kỳ về giá trị của thời gian trong cuộc sống con người",
            "Chèn mười đoạn video quảng cáo của công ty nối tiếp nhau và yêu cầu Tổng Giám đốc ngồi xem hết trước khi bắt đầu bàn bạc công việc"
        ],
        [
            "Đúng. Vì cấu trúc Executive Summary 1 trang chuẩn C-level: Tóm tắt hiệu suất tổng thể -> Điểm mặt các nút thắt tăng trưởng -> Đề xuất gói giải pháp hành động kèm tỷ suất hoàn vốn (ROI) đo lường được.",
            "Sai. Vì dán hàng nghìn dòng dữ liệu chữ nhỏ phá vỡ khả năng đọc hiểu của slide.",
            "Sai. Vì để trang trắng trích dẫn danh ngôn là lạc đề và không có nội dung kinh doanh.",
            "Sai. Vì chiếu video quảng cáo làm lãng phí thời gian điều hành của Tổng Giám đốc."
        ]
    ),
    (
        6,
        "Để tối ưu hóa biên lợi nhuận trên Website PNJ.com.vn, bạn hãy thiết kế một thử nghiệm A/B Testing về chính sách chiết khấu?",
        [
            "Nhóm A: Giảm giá 5% kèm quà tặng tri ân; Nhóm B: Giảm giá 10% thuần túy; Đo lường tỷ lệ chuyển đổi và Biên đóng góp trên từng đơn",
            "Nhóm A: Tặng miễn phí một chiếc ô tô cho khách mua nhẫn; Nhóm B: Thu thêm năm mươi triệu đồng phụ phí mua hàng của khách",
            "Nhóm A: Tắt hoàn toàn trang web không cho khách xem; Nhóm B: Bắt khách hàng phải trả lời một trăm câu đố mới được đặt hàng",
            "Nhóm A và Nhóm B đều áp dụng cùng một mức giảm giá giống hệt nhau vào cùng một thời điểm mà không đo lường bất kỳ chỉ số nào"
        ],
        [
            "Đúng. Vì phương pháp A/B Testing khoa học: So sánh phương án giảm giá nông kết hợp quà tặng giá trị cảm nhận cao (Nhóm A) với phương án giảm giá sâu trực tiếp (Nhóm B) để tìm ra điểm cân bằng tối ưu hóa Biên lợi nhuận đóng góp.",
            "Sai. Vì tặng ô tô hay thu phụ phí 50 triệu là các kịch bản hoang đường phi kinh tế.",
            "Sai. Vì tắt web và bắt giải đố phá hủy hoàn toàn trải nghiệm khách hàng.",
            "Sai. Vì áp dụng giống hệt nhau và không đo lường thì không phải là một thử nghiệm A/B Testing."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế Ma trận phân định trách nhiệm RACI cho kế hoạch mở rộng thị phần O2O tại khu vực Miền Tây của PNJ năm 2026?",
        [
            "R (Thực thi): Giám đốc chi nhánh Miền Tây; A (Chịu trách nhiệm): Giám đốc Bán lẻ; C (Tham vấn): Data & Marketing; I: Nhân viên bán hàng",
            "R (Thực thi): Nhân viên bảo vệ; A (Chịu trách nhiệm): Toàn bộ các khách hàng; C (Tham vấn): Bác tài xế giao hàng; I: Giám đốc công ty",
            "Tất cả mọi người từ Tổng Giám đốc đến nhân viên mới vào nghề đều cùng chịu trách nhiệm A để không ai có thể đổ lỗi cho người khác",
            "Không cần phân định trách nhiệm vì khi dự án thành công thì tất cả mọi người sẽ tự động cùng nhau chia đều số tiền thưởng của công ty"
        ],
        [
            "Đúng. Vì ma trận RACI chuẩn mực quản trị dự án: Responsible (Giám đốc chi nhánh trực tiếp triển khai), Accountable (Giám đốc Khối bán lẻ chịu trách nhiệm cuối cùng), Consulted (Đội ngũ phân tích & Marketing tư vấn chuyên môn), Informed (Nhân viên showroom được thông tin lộ trình).",
            "Sai. Vì gán trách nhiệm Accountable cho khách hàng là hoàn toàn sai lệch bản chất quản trị nội bộ.",
            "Sai. Vì nguyên tắc vàng của RACI là chỉ có duy nhất 1 cá nhân giữ vai trò Accountable cho mỗi nhiệm vụ.",
            "Sai. Vì không phân định trách nhiệm sẽ dẫn tới tình trạng 'cha chung không ai khóc' khi gặp sự cố."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế Bộ chỉ số đánh giá toàn diện (Balanced Scorecard) dành cho một nhóm chuyên viên phân tích sau buổi bảo vệ đồ án?",
        [
            "Trụ cột Kỹ thuật dữ liệu (Sạch & Chuẩn), Trụ cột Tự động hóa (Pivot & Dashboard), Trụ cột Insight (Sắc bén) và Trụ cột Khả thi (Giải pháp)",
            "Trụ cột Chiều cao cơ thể, Trụ cột Cân nặng trung bình, Trụ cột Độ lớn của giọng nói khi thuyết trình và Trụ cột Tuổi đời của các thành viên",
            "Chỉ đánh giá xem nhóm có in bản báo cáo trên loại giấy bóng đắt tiền hay không còn nội dung phân tích bên trong thì bỏ qua",
            "Đánh giá xem nhóm có chuẩn bị đủ các phần bánh ngọt và trà sữa mời các thành viên trong hội đồng chấm thi thưởng thức hay không"
        ],
        [
            "Đúng. Vì hệ thống đánh giá năng lực toàn diện của một Data Analyst: Năng lực xử lý dữ liệu sạch, Kỹ năng tổ chức trực quan hóa hệ thống, Năng lực tìm kiếm phát hiện kinh doanh có chiều sâu và Tính khả thi của các đề xuất chiến lược.",
            "Sai. Vì chiều cao, cân nặng và giọng nói không phải là tiêu chí đánh giá năng lực phân tích dữ liệu.",
            "Sai. Vì giấy in đắt tiền là hình thức bên ngoài, không phản ánh chất lượng chuyên môn.",
            "Sai. Vì chuẩn bị bánh ngọt và trà sữa là hành vi phi học thuật, không nằm trong tiêu chí đánh giá."
        ]
    ),
    (
        6,
        "Tiêu chuẩn vàng đánh dấu sự trưởng thành vượt bậc của một Junior Data Analyst khi bước ra từ buổi bảo vệ đồ án tốt nghiệp DA101 là gì?",
        [
            "Năng lực làm chủ trọn vẹn chuỗi giá trị: Từ dữ liệu thô -> Thông tin làm sạch -> Báo cáo trực quan -> Ra quyết định kinh doanh đột phá",
            "Năng lực thuộc lòng tất cả các phím tắt trên bàn phím máy tính mà không cần hiểu ý nghĩa kinh doanh của các con số mình đang tính",
            "Năng lực tranh luận to tiếng lấn át tất cả mọi người xung quanh để bảo vệ ý kiến cá nhân của mình bằng mọi giá",
            "Năng lực sao chép nguyên văn toàn bộ các bài thuyết trình của các khóa học trước về nộp lại mà không bị phát hiện sai sót"
        ],
        [
            "Đúng. Vì giá trị cốt lõi tối thượng của môn học (End-to-End Analytics Competency): Khả năng độc lập dẫn dắt bài toán từ mớ dữ liệu thô hỗn loạn đến một hệ thống phân tích trực quan chuẩn mực và đề xuất các quyết định kinh doanh mang lại tiền thực tế cho doanh nghiệp.",
            "Sai. Vì ghi nhớ máy móc phím tắt mà không hiểu ý nghĩa kinh doanh chỉ là thao tác cơ học vô hồn.",
            "Sai. Vì tranh cãi to tiếng thể hiện sự thiếu văn hóa và thiếu kỹ năng làm việc chuyên nghiệp.",
            "Sai. Vì sao chép bài là hành vi gian lận học thuật nghiêm trọng, hoàn toàn đối nghịch với sự trưởng thành."
        ]
    )
]

print(f"Total questions generated for S14: {len(questions)}")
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

# Save to data_s14.py
with open(str(REPO_ROOT / "scripts/by_course/da101/data_s14.py"), "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write('"""\nS14 Exit Quiz Dataset (PNJ - Final Capstone & Executive Presentation)\n45 scenario-grounded questions with 180 unique options.\n"""\n\n')
    f.write("S14_EXIT_QUESTIONS = " + pprint.pformat(questions, width=120, sort_dicts=False) + "\n")

print("Saved to scripts/by_course/da101/data_s14.py successfully!")

# Build Excel Exit Quiz
p, c = build_exit_quiz(
    "Session 14 - Thuyết trình/Quiz/DA101_S14_Exit_Quiz.xlsx",
    questions,
    counts=(11, 12, 11, 11),
    seed=14149
)
print(f"SUCCESS BUILD S14 EXIT QUIZ: {dict(c)}")

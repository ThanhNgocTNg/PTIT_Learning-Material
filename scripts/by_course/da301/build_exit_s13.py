# -*- coding: utf-8 -*-
"""
build_exit_s13.py
Biên soạn Ngân hàng 45 câu hỏi Exit Quiz cho Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent
Doanh nghiệp: Tập đoàn Vàng bạc Đá quý DOJI | Seed = 113
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from da301_quiz_helper import save_exit_quiz_14col

COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent")
OUT_PATH = os.path.join(
    COURSE_DIR,
    "Session 13 - Thực hành xây dựng Autonomous Business Intelligence Agent",
    "Quiz",
    "DA301_S13_Exit_Quiz.xlsx",
)

QUESTIONS_S13 = [
    # ================= CÂU 1 - 18: VẬN DỤNG (difficulty = 10) =================
    {
        "stem": "Để chuẩn bị số liệu tự động cho cuộc họp giao ban sáng thứ Hai của Ban Lãnh đạo Tập đoàn DOJI, khi kết nối tệp giao dịch `doji_store_transactions.csv` với tệp chỉ tiêu `doji_regional_target.csv` trong môi trường tính toán cô lập (Sandbox), AI Agent cần thực hiện thao tác chuẩn hóa nào?",
        "correct": "Gom tổng doanh thu và lợi nhuận gộp theo từng mã chi nhánh rồi ghép nối với bảng chỉ tiêu tháng",
        "distractors": [
            "Nối chéo ngẫu nhiên mọi hóa đơn bán lẻ với tất cả các vùng địa lý không cần đối chiếu khóa chung",
            "Chỉ giữ lại duy nhất giao dịch đầu tiên trong tháng của mỗi trung tâm để so sánh với chỉ tiêu tháng",
            "Gộp chung cột mã hóa đơn với cột điểm hài lòng khách hàng làm khóa chính để tra cứu chỉ tiêu vùng"
        ],
        "exp_correct": "Đúng. Vì gom nhóm giao dịch theo khóa `Branch_ID` trước rồi mới kết nối với bảng `doji_regional_target.csv` giúp tính chính xác hiệu suất chi nhánh và tránh nhân bản chỉ tiêu tháng.",
        "exp_distractors": [
            "Sai. Vì nối chéo không qua khóa `Branch_ID` làm bùng nổ tổ hợp sai lệch hoàn toàn bản chất dữ liệu của DOJI.",
            "Sai. Vì chỉ lấy một giao dịch đầu tháng làm mất toàn bộ doanh số các ngày còn lại của trung tâm kim hoàn.",
            "Sai. Vì mã hóa đơn và điểm hài lòng không phải khóa ngoại liên kết sang bảng kế hoạch chi nhánh."
        ]
    },
    {
        "stem": "Trung tâm kim hoàn DOJI tại Hà Nội ghi nhận tổng giá trị thanh toán `Transaction_Value` trong tháng đạt 18,9 tỷ đồng, trong khi chỉ tiêu `Monthly_Target_VND` giao đầu tháng là 21,0 tỷ đồng. AI Agent xác định tỷ lệ hoàn thành kế hoạch doanh thu và mức chênh lệch tuyệt đối là bao nhiêu?",
        "correct": "Đạt đúng 90% kế hoạch tháng và đang hụt 2,1 tỷ đồng so với mục tiêu doanh thu được giao",
        "distractors": [
            "Đạt mức 111,1% kế hoạch tháng và đang vượt 2,1 tỷ đồng nhờ lấy mục tiêu chia ngược cho thực tế",
            "Đạt đúng 88,9% kế hoạch tháng và đang vượt 18,9 tỷ đồng so với định mức chi phí quầy kệ",
            "Đạt mức 95% kế hoạch tháng do hệ thống tự động cộng bù năm phần trăm hao hụt chế tác vàng"
        ],
        "exp_correct": "Đúng. Vì tỷ lệ hoàn thành kế hoạch = 18,9 / 21,0 × 100% = 90%, và mức chênh lệch tuyệt đối (Variance) = Thực tế trừ Kế hoạch = 18,9 - 21,0 = -2,1 tỷ đồng.",
        "exp_distractors": [
            "Sai. Vì lấy Kế hoạch chia cho Thực tế (21,0 / 18,9 = 111,1%) là đảo ngược tử số và mẫu số của công thức KPI.",
            "Sai. Vì tỷ lệ 18,9 / 21,0 bằng 90% chứ không phải 88,9%, đồng thời thực tế thấp hơn kế hoạch là hụt chứ không phải vượt.",
            "Sai. Vì công thức tính tiến độ doanh thu thực tế không được phép tự ý cộng thêm 5% bù hao hụt."
        ]
    },
    {
        "stem": "Khi đánh giá năng suất mặt bằng giữa hai điểm bán của Tập đoàn DOJI: Trung tâm A rộng 250 mét vuông đạt doanh thu 15 tỷ đồng; Trung tâm B rộng 80 mét vuông đạt doanh thu 6,4 tỷ đồng. Kết quả tính năng suất doanh thu trên mỗi mét vuông của AI Agent cho biết điều gì?",
        "correct": "Trung tâm B đạt 80 triệu đồng mỗi mét vuông, hiệu quả khai thác quầy kệ cao hơn mức 60 triệu của Trung tâm A",
        "distractors": [
            "Trung tâm A có năng suất mặt bằng cao gấp đôi Trung tâm B vì tổng doanh thu tuyệt đối lớn hơn nhiều",
            "Hai trung tâm có năng suất khai thác diện tích bằng khít nhau ở mức sáu mươi tư triệu đồng mỗi mét vuông",
            "Trung tâm B có năng suất thấp hơn vì diện tích nhỏ dưới một trăm mét vuông không đủ chuẩn tính chỉ số KPI"
        ],
        "exp_correct": "Đúng. Vì doanh thu trên mỗi mét vuông (Sales per Sqm) của Trung tâm A là 15 tỷ / 250 = 60 triệu đồng, còn Trung tâm B là 6,4 tỷ / 80 = 80 triệu đồng.",
        "exp_distractors": [
            "Sai. Vì doanh thu tuyệt đối của A lớn hơn (15 tỷ > 6,4 tỷ) nhưng diện tích gấp hơn 3 lần nên hiệu suất đơn vị diện tích thấp hơn.",
            "Sai. Vì phép chia số học cho hai kết quả rõ ràng khác nhau là 60 triệu và 80 triệu đồng mỗi mét vuông.",
            "Sai. Vì mọi điểm bán có diện tích xác định đều tính được chỉ số năng suất trên mét vuông để so sánh công bằng."
        ]
    },
    {
        "stem": "Trên bảng tổng hợp chênh lệch theo vùng địa lý `Region` của Tập đoàn DOJI, khu vực miền Bắc có chỉ tiêu 120 tỷ đồng và đạt thực tế 132 tỷ đồng; khu vực miền Nam có chỉ tiêu 150 tỷ đồng và đạt thực tế 135 tỷ đồng. Nhận định số học nào được AI Agent trích xuất chính xác?",
        "correct": "Miền Bắc vượt kế hoạch 12 tỷ đồng (+10%) trong khi miền Nam hụt kế hoạch 15 tỷ đồng (-10%)",
        "distractors": [
            "Miền Nam hoàn thành vượt kế hoạch cao hơn miền Bắc vì có doanh thu thực tế lớn hơn ba tỷ đồng",
            "Tổng doanh thu thực tế cả hai miền cộng lại vượt tổng kế hoạch hai mươi bảy tỷ đồng trong kỳ",
            "Cả hai miền Bắc và Nam đều hoàn thành đúng một trăm phần trăm chỉ tiêu doanh thu đã giao đầu kỳ"
        ],
        "exp_correct": "Đúng. Vì miền Bắc chênh lệch +12 tỷ (+12/120 = +10%), còn miền Nam dù doanh thu tuyệt đối 135 tỷ cao hơn nhưng so với mục tiêu 150 tỷ lại bị hụt -15 tỷ (-15/150 = -10%).",
        "exp_distractors": [
            "Sai. Vì đánh giá hoàn thành kế hoạch phải đối chiếu với mục tiêu từng miền (135/150 = 90% < 132/120 = 110%).",
            "Sai. Vì tổng thực tế hai miền là 267 tỷ so với tổng mục tiêu 270 tỷ, tức đang hụt ròng 3 tỷ đồng chứ không phải vượt 27 tỷ.",
            "Sai. Vì số liệu thực tế lệch rõ rệt (+10% và -10%) chứ không phải đạt tròn 100% ở mỗi miền."
        ]
    },
    {
        "stem": "Từ tệp `doji_store_transactions.csv`, toàn chuỗi trung tâm kim hoàn DOJI phát sinh tổng giá trị giao dịch đạt 80 tỷ đồng và tổng lợi nhuận gộp `Gross_Profit` thu về đạt 14,4 tỷ đồng. Tỷ suất lợi nhuận gộp trung bình toàn chuỗi được AI Agent tính đúng bằng bao nhiêu?",
        "correct": "Đạt đúng 18% thông qua phép chia tổng lợi nhuận gộp toàn chuỗi cho tổng giá trị giao dịch thực tế",
        "distractors": [
            "Đạt mức 55,5% bằng cách lấy tổng giá trị giao dịch chia ngược cho tổng lợi nhuận gộp thu được",
            "Đạt mức 65,6 tỷ đồng bằng hiệu số trừ trực tiếp giữa tổng doanh thu và tổng lợi nhuận gộp kỳ này",
            "Đạt mức 24% bằng cách lấy trung bình cộng giản đơn biên lãi cao nhất và biên lãi thấp nhất trong bảng"
        ],
        "exp_correct": "Đúng. Vì biên lợi nhuận gộp gia quyền toàn chuỗi = Tổng `Gross_Profit` / Tổng `Transaction_Value` = 14,4 / 80 × 100% = 18%.",
        "exp_distractors": [
            "Sai. Vì 80 / 14,4 = 5,55 lần là hệ số nghịch đảo, không phải công thức tính biên lợi nhuận gộp.",
            "Sai. Vì 80 - 14,4 = 65,6 tỷ đồng là tổng giá vốn hàng bán COGS chứ không phải tỷ suất biên lợi nhuận gộp %.",
            "Sai. Vì lấy trung bình hai cực trị bỏ qua tỷ trọng doanh thu thực tế của từng nhóm sản phẩm kim hoàn."
        ]
    },
    {
        "stem": "Trong Nhiệm vụ 1 xây dựng hệ thống BI tự chủ tại Tập đoàn DOJI, việc AI Agent tự động lập bảng xếp hạng 3 trung tâm dẫn đầu và 3 trung tâm đứng cuối theo tỷ lệ hoàn thành kế hoạch tháng mang lại giá trị điều hành trực tiếp nào?",
        "correct": "Giúp Ban Lãnh đạo biểu dương nhân rộng cách làm tốt và tập trung nguồn lực ứng cứu ngay điểm yếu nhất",
        "distractors": [
            "Dùng để xóa bỏ dữ liệu giao dịch lịch sử của ba trung tâm đứng cuối khỏi sổ cái kế toán tập đoàn",
            "Thay thế hoàn toàn nhu cầu theo dõi cơ cấu biên lợi nhuận gộp của các dòng sản phẩm trang sức cưới",
            "Tự động đóng cửa giải thể ngay lập tức mọi trung tâm đứng cuối bảng xếp hạng trong tuần đầu tháng"
        ],
        "exp_correct": "Đúng. Vì bảng xếp hạng hai đầu cực (Top 3 & Bottom 3) giúp cuộc họp giao ban sáng thứ Hai đi thẳng vào đúc kết kinh nghiệm bán hàng xuất sắc và tháo gỡ điểm nghẽn cho chi nhánh hụt chỉ tiêu.",
        "exp_distractors": [
            "Sai. Vì mọi giao dịch phát sinh đều phải bảo toàn nguyên vẹn cho kế toán và kiểm toán, nghiêm cấm xóa bỏ.",
            "Sai. Vì xếp hạng chi nhánh theo doanh thu phải luôn đi kèm phân tích cơ cấu sản phẩm và biên lợi nhuận gộp.",
            "Sai. Vì cảnh báo hiệu suất tuần nhằm hỗ trợ điều hành khắc phục sớm chứ không phải giải thể chi nhánh cực đoan."
        ]
    },
    {
        "stem": "Trên Khối 3 của bảng điều khiển quản trị tuần (Dynamic Dashboard) tại Tập đoàn DOJI, chuyên viên thiết lập quy tắc gắn nhãn Danh sách Chi nhánh Báo động Đỏ theo ngưỡng định lượng nào để cảnh báo kịp thời cho Giám đốc Vùng?",
        "correct": "Tự động lọc và cảnh báo nổi bật các trung tâm kim hoàn có tỷ lệ hoàn thành kế hoạch đạt dưới mức 80%",
        "distractors": [
            "Gắn cảnh báo đỏ cho tất cả các trung tâm kim hoàn vừa vượt trên 110% mục tiêu doanh thu kế hoạch tuần",
            "Chỉ gắn cảnh báo cho duy nhất một trung tâm có diện tích mặt bằng quầy kệ rộng nhất tại thủ đô Hà Nội",
            "Đánh dấu báo động đỏ ngẫu nhiên năm trung tâm bất kỳ mỗi tuần để kiểm tra phản ứng của cửa hàng trưởng"
        ],
        "exp_correct": "Đúng. Vì ngưỡng hoàn thành dưới 80% chỉ tiêu kế hoạch là mốc báo động đỏ chuẩn mực tại DOJI đòi hỏi Giám đốc Vùng can thiệp kích cầu hoặc điều chuyển hàng ngay.",
        "exp_distractors": [
            "Sai. Vì trung tâm vượt trên 110% là điểm sáng xuất sắc chứ không phải đối tượng nguy cơ hụt chỉ tiêu.",
            "Sai. Vì cảnh báo hiệu suất dựa trên tỷ lệ đạt mục tiêu kinh doanh chứ không dựa trên diện tích mặt bằng lớn nhất.",
            "Sai. Vì cảnh báo quản trị phải dựa trên ngưỡng dữ liệu xác định khách quan, cấm gán ngẫu nhiên gây nhiễu loạn điều hành."
        ]
    },
    {
        "stem": "Khi AI Agent thực hiện phân tích đóng góp ngành hàng từ dữ liệu giao dịch của Tập đoàn DOJI, sự khác biệt đặc trưng giữa nhóm sản phẩm `Vàng 24K` và nhóm `Trang sức Kim cương` cùng trang sức cưới thể hiện như thế nào?",
        "correct": "Vàng nguyên chất đóng góp quy mô doanh thu lớn nhất còn trang sức kim cương và nhẫn cưới mang lại tỷ suất lãi gộp cao nhất",
        "distractors": [
            "Vàng nguyên chất có tỷ suất lợi nhuận gộp lên tới năm mươi phần trăm còn trang sức kim cương có biên lãi bằng không",
            "Hai nhóm hàng có tỷ suất lợi nhuận gộp hoàn toàn bằng nhau trên mọi hóa đơn thanh toán lẻ tại quầy",
            "Trang sức kim cương không đóng góp đồng lợi nhuận gộp nào và chỉ dùng để trưng bày thu hút khách vãng lai"
        ],
        "exp_correct": "Đúng. Vì trong kinh doanh kim hoàn tại DOJI, vàng miếng hoặc nhẫn trơn (24K) tạo dòng tiền doanh thu rất lớn nhưng biên lãi mỏng, trong khi trang sức kim cương và nhẫn cưới có giá trị chế tác cao nên dẫn đầu tỷ suất lợi nhuận gộp.",
        "exp_distractors": [
            "Sai. Vì vàng nguyên chất niêm yết sát giá thị trường nên biên lãi rất mỏng, không thể đạt 50%.",
            "Sai. Vì cột `Margin_Percentage` trong dữ liệu DOJI phân hóa rất mạnh giữa vàng tích lũy và trang sức chế tác.",
            "Sai. Vì trang sức kim cương chính là trụ cột đóng góp khối lượng lợi nhuận gộp trọng yếu nhất cho Tập đoàn DOJI."
        ]
    },
    {
        "stem": "Khi cấu hình Khối 1 gồm 4 thẻ chỉ số cấp cao (Executive KPI Cards) đặt trên cùng bảng điều khiển quản trị tuần của Tập đoàn DOJI, bộ 4 chỉ số nào giúp Ban Lãnh đạo nắm trọn kết quả toàn chuỗi chỉ trong vài giây đầu tiên?",
        "correct": "Tổng doanh thu thuần, tỷ lệ hoàn thành kế hoạch, biên lợi nhuận gộp trung bình và số trung tâm đạt chỉ tiêu",
        "distractors": [
            "Mã số thuế doanh nghiệp, địa chỉ trụ sở chính, năm thành lập tập đoàn và tổng số trang của tệp báo cáo",
            "Nhiệt độ ngoài trời tại Hà Nội, tốc độ gió khu vực miền Trung, độ ẩm miền Nam và dung lượng ổ cứng máy chủ",
            "Mã nhân viên thu ngân ca sáng, số lượng hóa đơn in nháp, chi phí văn phòng phẩm và tiền gửi xe khách hàng"
        ],
        "exp_correct": "Đúng. Vì 4 thẻ KPI cấp cao này bao quát đồng thời quy mô doanh thu, tiến độ so với mục tiêu, chất lượng sinh lời và độ phủ hoàn thành chỉ tiêu của mạng lưới trung tâm DOJI.",
        "exp_distractors": [
            "Sai. Vì thông tin hành chính tĩnh không thay đổi hàng tuần và không mang giá trị giám sát hiệu suất kinh doanh.",
            "Sai. Vì các thông số thời tiết thô và ổ cứng máy chủ không phải chỉ số KPI điều hành kinh doanh kim hoàn.",
            "Sai. Vì các chi tiết hành chính lặt vặt tại quầy thu ngân không thuộc tầm nhìn điều hành cấp Tập đoàn."
        ]
    },
    {
        "stem": "Trên Khối 2 của bảng điều khiển quản trị tự động tại DOJI, Ma trận So sánh Thực tế và Kế hoạch (Target vs Actual Matrix) theo từng vùng địa lý cần bao gồm đầy đủ những cột thông tin nào để tránh cái nhìn phiến diện?",
        "correct": "Hiển thị đồng thời chỉ tiêu kế hoạch, doanh thu thực tế, mức chênh lệch tuyệt đối và tỷ lệ phần trăm hoàn thành",
        "distractors": [
            "Chỉ hiển thị duy nhất cột tỷ lệ phần trăm hoàn thành mà ẩn toàn bộ quy mô tiền tệ thực tế và chỉ tiêu",
            "Chỉ hiển thị danh sách tên các tỉnh thành xếp theo bảng chữ cái mà không có bất kỳ cột số liệu tài chính nào",
            "Chỉ hiển thị cột chỉ tiêu kế hoạch giao đầu năm và bỏ trống hoàn toàn kết quả thực hiện trong tuần báo cáo"
        ],
        "exp_correct": "Đúng. Vì đặt cạnh nhau Kế hoạch, Thực tế, Chênh lệch tuyệt đối (tỷ đồng) và % Hoàn thành giúp lãnh đạo thấy cả tỷ lệ đạt chuẩn lẫn quy mô hụt/vượt bằng tiền thật của từng miền.",
        "exp_distractors": [
            "Sai. Vì chỉ nhìn tỷ lệ % mà thiếu quy mô tuyệt đối dễ đánh giá sai trọng số giữa vùng thị trường lớn và vùng nhỏ.",
            "Sai. Vì bảng danh mục chữ cái không số liệu không thực hiện được chức năng đối chiếu hiệu suất chiến thuật.",
            "Sai. Vì thiếu cột kết quả thực tế thì không thể tính toán được mức độ hoàn thành hay khoảng cách chênh lệch."
        ]
    },
    {
        "stem": "Sử dụng tệp `doji_store_transactions.csv` có trường phân khúc khách hàng `Customer_Segment` (gồm VIP, hạng Vàng và Khách mới), AI Agent tính chỉ số giá trị đơn hàng trung bình AOV cho phân khúc VIP theo công thức chuẩn nào?",
        "correct": "Lấy tổng giá trị thanh toán của các hóa đơn thuộc phân khúc VIP chia cho tổng số hóa đơn của phân khúc đó",
        "distractors": [
            "Lấy tổng giá trị thanh toán của toàn bộ mọi khách hàng chia cho số lượng chi nhánh trung tâm kim hoàn DOJI",
            "Lấy giá trị hóa đơn cao nhất của một vị khách VIP cộng với điểm hài lòng rồi nhân với biên lợi nhuận gộp",
            "Lấy tổng lợi nhuận gộp của toàn chuỗi chia đều cho tổng số nhân viên tư vấn đang làm việc tại các cửa hàng"
        ],
        "exp_correct": "Đúng. Vì AOV của một phân khúc khách hàng xác định bằng Tổng `Transaction_Value` của phân khúc đó chia cho số lượng giao dịch `Transaction_ID` hợp lệ của chính phân khúc đó.",
        "exp_distractors": [
            "Sai. Vì chia tổng toàn chuỗi cho số lượng chi nhánh cho ra doanh thu bình quân mỗi cửa hàng chứ không phải AOV khách VIP.",
            "Sai. Vì cộng giá trị tiền tệ với thang điểm hài lòng 1–5 là phép tính sai thứ nguyên toán học.",
            "Sai. Vì lợi nhuận gộp chia số nhân viên là năng suất lợi nhuận bình quân đầu người, không phải giá trị giỏ hàng AOV."
        ]
    },
    {
        "stem": "Để đánh giá toàn diện chất lượng phục vụ của đội ngũ tư vấn viên `Sales_Rep_ID` tại các trung tâm DOJI, ngoài chỉ số doanh số bán hàng, AI Agent cần kết hợp thêm trường dữ liệu nào có sẵn trong `doji_store_transactions.csv`?",
        "correct": "Tổng hợp điểm mức độ hài lòng trung bình của khách hàng trên thang từ 1 đến 5 gắn với từng mã tư vấn viên",
        "distractors": [
            "Lấy số thứ tự dòng bản ghi trong tệp CSV làm thước đo đánh giá thái độ phục vụ của nhân viên bán hàng",
            "Dùng mã định danh chi nhánh thay thế cho điểm đánh giá chất lượng tư vấn của từng nhân viên tại quầy",
            "Chỉ tính thưởng dựa trên số lượng hóa đơn bị khách hàng yêu cầu hủy giao dịch hoàn tiền ngay trong ngày"
        ],
        "exp_correct": "Đúng. Vì kết hợp doanh thu/lợi nhuận gộp với điểm hài lòng trung bình `Satisfaction_Score` giúp DOJI đo lường cả hiệu quả tài chính ngắn hạn lẫn chất lượng trải nghiệm giữ chân khách VIP.",
        "exp_distractors": [
            "Sai. Vì số thứ tự dòng trong tệp dữ liệu hoàn toàn ngẫu nhiên theo thời điểm lưu, không phản ánh chất lượng nhân sự.",
            "Sai. Vì mã chi nhánh định danh địa điểm cửa hàng, không phân biệt được năng lực từng cá nhân tư vấn viên trong cùng cửa hàng.",
            "Sai. Vì hóa đơn hủy hoàn tiền là chỉ báo sự cố tiêu cực, không thể dùng làm thước đo khen thưởng thành tích."
        ]
    },
    {
        "stem": "Khi AI Agent soạn thảo Bản Báo cáo Tóm tắt Điều hành (Executive Summary) tuần gửi Ban Lãnh đạo Tập đoàn DOJI theo cấu trúc Kim tự tháp Minto, 3 câu đầu tiên của báo cáo cần truyền tải nội dung gì?",
        "correct": "Nêu ngay tỷ lệ đạt kế hoạch toàn chuỗi, chỉ rõ điểm sáng tăng trưởng và khoanh vùng khu vực đang hụt doanh thu lớn nhất",
        "distractors": [
            "Giải thích chi tiết cú pháp câu lệnh đọc tệp CSV và liệt kê danh sách tên các thư viện phần mềm đã cài đặt",
            "Trình bày lịch sử phát triển ngành kim hoàn Việt Nam qua các thập kỷ trước khi đi vào số liệu của tuần hiện tại",
            "Đặt ba câu hỏi mở yêu cầu Ban Lãnh đạo tự mở tệp bảng tính đính kèm để tự cộng tổng doanh thu từng miền"
        ],
        "exp_correct": "Đúng. Vì chuẩn đưa câu trả lời lên đầu (Answer First) của Minto yêu cầu tóm lược ngay kết quả hoàn thành kế hoạch, động lực tích cực tại Hà Nội và điểm nghẽn trọng tâm phía Nam ngay mở đầu.",
        "exp_distractors": [
            "Sai. Vì chi tiết kỹ thuật thư viện phần mềm không phải thông tin điều hành dành cho Hội đồng Quản trị và Tổng Giám đốc.",
            "Sai. Vì dẫn nhập lịch sử dài dòng làm lãng phí thời gian quý báu của cuộc họp giao ban sáng thứ Hai.",
            "Sai. Vì nhiệm vụ của báo cáo BI tự chủ là cung cấp câu trả lời đã kiểm chứng chứ không đùn đẩy việc cộng số cho lãnh đạo."
        ]
    },
    {
        "stem": "Sau khi chỉ ra doanh thu chuỗi bán lẻ DOJI tại Thành phố Hồ Chí Minh đang hụt 1,8 tỷ đồng do sức mua trang sức cưới giảm sút, AI Agent cần đề xuất hành động tuần tới như thế nào để đạt chuẩn Nhận định có tính hành động cao?",
        "correct": "Triển khai gói ưu đãi nhẫn cưới mùa cao điểm tại khu vực phía Nam kết hợp điều chuyển mẫu kim cương bán chạy về trung tâm lớn",
        "distractors": [
            "Đưa ra lời khuyên chung chung rằng các cửa hàng phía Nam cần cố gắng nỗ lực hơn nữa trong những tuần tiếp theo",
            "Đề xuất ngừng cập nhật báo cáo khu vực phía Nam trong một tháng tới để tỷ lệ hoàn thành chung toàn quốc tăng lên",
            "Khuyến nghị tăng gấp đôi chỉ tiêu kế hoạch giao cho khu vực đang sụt giảm mà không bổ sung bất kỳ giải pháp hỗ trợ nào"
        ],
        "exp_correct": "Đúng. Vì đề xuất gắn trực tiếp giải pháp tiếp thị mục tiêu (ưu đãi nhẫn cưới phía Nam) và giải pháp cung ứng hàng hóa (điều chuyển mẫu kim cương viên) vào đúng điểm nghẽn số liệu vừa chẩn đoán.",
        "exp_distractors": [
            "Sai. Vì khẩu hiệu động viên tinh thần chung chung không chỉ rõ cần làm gì với sản phẩm hay thị trường nào.",
            "Sai. Vì che giấu vùng yếu kém khỏi báo cáo là hành vi bóp méo sự thật quản trị, làm mất cơ hội cứu vãn doanh số.",
            "Sai. Vì ép tăng gấp đôi chỉ tiêu khi sức mua đang giảm mà thiếu giải pháp kích cầu chỉ làm tỷ lệ hoàn thành hụt sâu hơn."
        ]
    },
    {
        "stem": "Ở Nhiệm vụ 4 thực hiện vai trò Chuyên viên phê duyệt độc lập (Human Gatekeeper) trước khi xuất bản báo cáo tuần của DOJI, thao tác kiểm tra thực chứng nào sinh viên bắt buộc phải thực hiện?",
        "correct": "Đối soát ngẫu nhiên tối thiểu ba phép tính tổng và tỷ lệ phần trăm trên bảng điều khiển với dữ liệu gốc và rà soát tính hợp lý của đề xuất",
        "distractors": [
            "Nhấn nút phê duyệt tự động ngay lập tức trong một giây mà không cần mở xem bất kỳ con số hay biểu đồ nào",
            "Sửa tay toàn bộ các tỷ lệ hoàn thành kế hoạch dưới tám mươi phần trăm lên thành một trăm phần trăm cho đẹp mắt",
            "Chỉ kiểm tra màu sắc đường viền bảng biểu trên màn hình rồi bỏ qua hoàn toàn phần số liệu doanh thu và lợi nhuận"
        ],
        "exp_correct": "Đúng. Vì quy trình cổng phê duyệt con người (Human-in-the-loop Gate) đòi hỏi kiểm tra đối chiếu mẫu (Spot-check Reconciliation) trên các phép tổng và tỷ lệ cốt lõi trước khi ký duyệt số.",
        "exp_distractors": [
            "Sai. Vì ký duyệt hình thức không kiểm tra (Rubber-stamping) làm mất hoàn toàn tác dụng phòng vệ rủi ro của con người.",
            "Sai. Vì sửa khống số liệu chi nhánh yếu kém là hành vi gian lận báo cáo quản trị nghiêm trọng.",
            "Sai. Vì thẩm định hình thức mà bỏ qua độ chính xác số học vi phạm trụ cột quan trọng nhất của kiểm soát chất lượng."
        ]
    },
    {
        "stem": "Khi đóng gói xuất bản tệp báo cáo chính thức `doji_executive_bi_report.md` để bàn giao trên hệ thống, cấu trúc tài liệu hoàn chỉnh phải hội tụ đầy đủ những thành phần nào?",
        "correct": "Gồm xác nhận phê duyệt của chuyên viên DA, bảng điều khiển trực quan 3 khối, tóm tắt điều hành Minto và kế hoạch hành động tuần tới",
        "distractors": [
            "Chỉ chứa duy nhất một bảng dữ liệu giao dịch thô chưa cộng tổng và không có bất kỳ nhận định hay chữ ký duyệt nào",
            "Chỉ gồm các đoạn hội thoại thử nghiệm lỗi giữa người dùng với AI Agent mà thiếu hẳn bảng chỉ số KPI tổng hợp",
            "Gồm bản sao nguyên văn từ điển dữ liệu đầu vào nhưng để trống toàn bộ kết quả phân tích của kỳ báo cáo hiện tại"
        ],
        "exp_correct": "Đúng. Vì chuẩn nghiệm thu cao cấp của DOJI yêu cầu tệp `doji_executive_bi_report.md` tích hợp trọn vẹn dấu xác nhận kiểm duyệt số, bảng điều khiển (Dashboard) 3 khối, bản tóm tắt Minto và lộ trình hành động.",
        "exp_distractors": [
            "Sai. Vì tệp giao dịch thô thiếu bảng điều khiển (Dashboard), thiếu nhận định Minto và thiếu phê duyệt không phải là báo cáo điều hành BI.",
            "Sai. Vì nhật ký thử nghiệm lỗi thô không thể gửi trực tiếp làm báo cáo giao ban cho Ban Lãnh đạo Tập đoàn.",
            "Sai. Vì nộp khung mẫu rỗng chưa có kết quả tính toán thực tế không đáp ứng yêu cầu bàn giao sản phẩm phân tích."
        ]
    },
    {
        "stem": "Trong bước đối soát toàn vẹn dữ liệu đầu cuối trước khi chạy động cơ tổng hợp KPI cho Tập đoàn DOJI, phương trình cân bằng số lượng bản ghi nào phải luôn được AI Agent xác nhận đúng 100%?",
        "correct": "Tổng số dòng dữ liệu gốc ban đầu bằng đúng tổng số dòng dữ liệu sạch hợp lệ cộng với số dòng đưa vào vùng cách ly",
        "distractors": [
            "Tổng số dòng dữ liệu sạch sau xử lý phải luôn lớn gấp đôi tổng số dòng giao dịch gốc ban đầu trong tệp nguồn",
            "Số dòng dữ liệu cách ly bắt buộc phải bằng đúng tổng số trung tâm kim hoàn đang hoạt động trên toàn quốc",
            "Tổng số dòng dữ liệu gốc có thể chênh lệch ngẫu nhiên với dữ liệu đầu ra mà không cần giải trình nguyên nhân"
        ],
        "exp_correct": "Đúng. Vì phương trình bảo toàn bản ghi (`Raw Records = Clean Records + Quarantined Records`) chứng minh đường ống không làm rơi rớt ngầm hay nhân đôi bất kỳ hóa đơn giao dịch nào.",
        "exp_distractors": [
            "Sai. Vì dữ liệu sạch lớn gấp đôi dữ liệu gốc là dấu hiệu nghiêm trọng của lỗi nhân bản dòng khi ghép nối bảng.",
            "Sai. Vì số bản ghi lỗi bị cách ly phụ thuộc chất lượng dữ liệu thực tế (có thể bằng 0), không liên quan số lượng chi nhánh.",
            "Sai. Vì mọi sự thất thoát hoặc thừa dòng không giải trình được đều là vi phạm tính toàn vẹn dữ liệu."
        ]
    },
    {
        "stem": "Khi thiết lập quy tắc trình bày bảng biểu định dạng văn bản chuẩn (Markdown) cho bảng điều khiển quản trị tuần của Tập đoàn DOJI, cách định dạng con số nào giúp các Giám đốc Vùng đọc và so sánh nhanh nhất trong cuộc họp?",
        "correct": "Quy đổi thống nhất đơn vị tiền tệ rõ ràng, căn lề phải cho cột số liệu và làm tròn nhất quán một chữ số thập phân cho tỷ lệ %",
        "distractors": [
            "Hiển thị mười hai chữ số lẻ thập phân sau dấu phẩy cho mọi tỷ lệ phần trăm hoàn thành kế hoạch trên bảng",
            "Trộn lẫn dòng ghi theo đơn vị đồng, dòng ghi theo triệu đồng và dòng ghi theo tỷ đồng trong cùng một cột doanh thu",
            "Viết toàn bộ các con số doanh thu bằng chữ tiếng Việt dài dòng thay vì dùng chữ số có dấu phân cách hàng nghìn"
        ],
        "exp_correct": "Đúng. Vì đồng nhất đơn vị tiền tệ, căn chỉnh thẳng hàng chữ số và làm tròn tỷ lệ % gọn gàng tuân thủ đúng chuẩn tỷ lệ mực dữ liệu (Data-Ink Ratio).",
        "exp_distractors": [
            "Sai. Vì 12 chữ số lẻ thập phân gây nhiễu mắt nghiêm trọng mà không mang lại thêm ý nghĩa quản trị thực tế.",
            "Sai. Vì trộn lẫn nhiều đơn vị tiền tệ trên cùng một cột là bẫy thị giác cực kỳ nguy hiểm gây đọc nhầm quy mô gấp nghìn lần.",
            "Sai. Vì viết số bằng chữ văn bản dài làm bảng điều khiển mất hoàn toàn khả năng lướt nhìn đối chiếu nhanh."
        ]
    },

    # ================= CÂU 19 - 33: PHÂN TÍCH & CHẨN ĐOÁN (difficulty = 11) =================
    {
        "stem": "Tại một trung tâm DOJI chỉ phát sinh 2 giao dịch trong ca sáng: Giao dịch 1 bán kiềng `Vàng 24K` trị giá 90 triệu đồng với `Margin_Percentage = 2%`; Giao dịch 2 bán nhẫn bạc trị giá 10 triệu đồng với `Margin_Percentage = 30%`. AI Agent lấy trung bình cộng `(2% + 30%) / 2 = 16%` để báo cáo biên lãi gộp ca sáng. Sai lầm toán học ở đây là gì?",
        "correct": "Lấy trung bình cộng giản đơn các tỷ lệ phần trăm làm phóng đại biên lãi thực tế vốn chỉ đạt 4,8% theo trọng số doanh thu",
        "distractors": [
            "Tính thấp hơn biên lợi nhuận gộp thực tế của ca sáng vì lẽ ra phải cộng gộp hai tỷ lệ thành ba mươi hai phần trăm",
            "Quên trừ đi điểm hài lòng của khách hàng khỏi giá trị thanh toán trước khi thực hiện phép chia trung bình",
            "Không phát sinh bất kỳ sai số nào vì trung bình cộng giản đơn và trung bình gia quyền luôn cho cùng một kết quả"
        ],
        "exp_correct": "Đúng. Vì tổng lợi nhuận gộp thực tế = 90 × 2% + 10 × 30% = 1,8 + 3,0 = 4,8 triệu trên tổng doanh thu 100 triệu, tức biên lãi gộp thật chỉ là 4,8%; tính trung bình giản đơn 16% làm sai lệch hơn gấp 3 lần!",
        "exp_distractors": [
            "Sai. Vì cộng hai tỷ lệ phần trăm (2% + 30% = 32%) hoàn toàn sai bản chất toán học của tỷ suất lợi nhuận gộp.",
            "Sai. Vì điểm hài lòng khách hàng không nằm trong công thức tính doanh thu hay lợi nhuận gộp kế toán.",
            "Sai. Vì khi quy mô giá trị giao dịch chênh lệch lớn (90 triệu so với 10 triệu), trung bình giản đơn lệch rất xa trung bình gia quyền."
        ]
    },
    {
        "stem": "Một sinh viên viết tập lệnh cho AI Agent nối trực tiếp bảng giao dịch `doji_store_transactions.csv` (mỗi chi nhánh có 10 giao dịch) với bảng `doji_regional_target.csv` theo `Branch_ID`, sau đó gọi hàm cộng tổng cột `Monthly_Target_VND` của bảng vừa nối để tính tổng chỉ tiêu toàn chuỗi DOJI. Hậu quả sai số nào xảy ra?",
        "correct": "Chỉ tiêu kế hoạch của mỗi chi nhánh bị nhân bản gấp 10 lần theo số dòng giao dịch làm tỷ lệ hoàn thành tụt giả tạo còn một phần mười",
        "distractors": [
            "Doanh thu thực tế của từng hóa đơn tự động bị chia nhỏ đi mười lần khiến tổng doanh thu toàn chuỗi sụt giảm",
            "Các chi nhánh không có giao dịch nào trong tháng lại được nhân bản chỉ tiêu lên gấp một trăm lần bình thường",
            "Kết quả tổng chỉ tiêu kế hoạch toàn chuỗi vẫn chính xác tuyệt đối không bị ảnh hưởng bởi số dòng giao dịch"
        ],
        "exp_correct": "Đúng. Vì trong quan hệ một-nhiều (1 chi nhánh - 10 giao dịch), nối bảng trước rồi cộng cột thuộc bảng một (`Monthly_Target_VND`) là lỗi kinh điển (Fan-out Trap) làm mục tiêu bị cộng lặp 10 lần.",
        "exp_distractors": [
            "Sai. Vì mỗi dòng hóa đơn ở bảng nhiều xuất hiện đúng 1 lần nên doanh thu không bị chia nhỏ, thứ bị nhân bản là cột chỉ tiêu tháng.",
            "Sai. Vì chi nhánh có 0 giao dịch sẽ xuất hiện 0 hoặc 1 dòng tùy kiểu nối chứ không bị nhân lên 100 lần.",
            "Sai. Vì cộng trực tiếp cột mục tiêu sau phép nối một-nhiều chắc chắn làm sai lệch nghiêm trọng mẫu số tính % đạt kế hoạch."
        ]
    },
    {
        "stem": "Trong báo cáo tuần của Tập đoàn DOJI, Trung tâm Kim hoàn Quận 5 đạt tới 118% chỉ tiêu doanh thu kế hoạch nhưng lại nằm trong danh sách cảnh báo chỉ đạt 76% mục tiêu lợi nhuận gộp tháng. Nguyên nhân nghiệp vụ nào giải thích hợp lý nhất hiện tượng này?",
        "correct": "Doanh số tăng chủ yếu nhờ khách mua vàng nguyên chất biên lãi mỏng trong khi doanh số trang sức kim cương biên lãi cao bị hụt",
        "distractors": [
            "Trung tâm Quận 5 chỉ bán duy nhất dòng trang sức kim cương cao cấp có biên lợi nhuận trên ba mươi lăm phần trăm",
            "Giá vốn nhập hàng của mọi sản phẩm tại Trung tâm Quận 5 đã giảm mạnh một nửa so với đầu tháng kế hoạch",
            "Khách hàng tại Trung tâm Quận 5 thanh toán vượt giá niêm yết mà không nhận bất kỳ chương trình chiết khấu nào"
        ],
        "exp_correct": "Đúng. Vì khi tỷ trọng doanh thu nghiêng hẳn về dòng `Vàng 24K` (giá trị đơn lớn dễ vượt chỉ tiêu doanh thu nhưng biên lãi rất thấp), tổng lợi nhuận gộp thu về vẫn không đủ bù đắp phần hụt của trang sức chế tác.",
        "exp_distractors": [
            "Sai. Vì nếu chỉ bán dòng kim cương biên lãi rất cao và đạt 118% doanh thu thì lợi nhuận gộp phải vượt xa kế hoạch chứ không thể hụt còn 76%.",
            "Sai. Vì nếu giá vốn giảm một nửa thì biên lợi nhuận gộp phải tăng vọt chứ không bị suy giảm.",
            "Sai. Vì bán không chiết khấu giúp bảo toàn biên lợi nhuận chứ không gây sụt giảm lợi nhuận gộp xuống 76%."
        ]
    },
    {
        "stem": "Tháng này Tập đoàn DOJI vừa khai trương thêm một trung tâm mới `DOJI_BR_16` đã phát sinh 1,5 tỷ đồng doanh thu trong tệp giao dịch, nhưng phòng kế hoạch chưa kịp thêm dòng `DOJI_BR_16` vào tệp `doji_regional_target.csv`. Nếu AI Agent dùng phép nối trong (Inner Join) giữa hai tệp để tính tổng doanh thu toàn tập đoàn, lỗi gì sẽ xảy ra?",
        "correct": "Toàn bộ 1,5 tỷ đồng doanh thu thực tế của trung tâm mới bị loại rơi ngầm làm tổng doanh thu báo cáo thấp hơn sổ kế toán",
        "distractors": [
            "Doanh thu 1,5 tỷ đồng của trung tâm mới tự động được cộng dồn vào trung tâm đầu tiên trong danh sách miền Bắc",
            "Phép nối trong tự động tạo thêm chỉ tiêu kế hoạch giả định bằng đúng 1,5 tỷ đồng cho trung tâm mới khai trương",
            "Toàn bộ mười lăm trung tâm cũ bị xóa trắng doanh thu chỉ còn giữ lại duy nhất số liệu của trung tâm thứ mười sáu"
        ],
        "exp_correct": "Đúng. Vì phép nối trong (Inner Join) chỉ giữ lại các khóa `Branch_ID` xuất hiện đồng thời ở cả hai bảng, khiến mọi giao dịch của `DOJI_BR_16` biến mất không dấu vết khỏi tổng doanh thu chuỗi.",
        "exp_distractors": [
            "Sai. Vì phép nối theo khóa định danh không tự động gán doanh thu của mã không khớp sang một mã chi nhánh khác.",
            "Sai. Vì phép nối trong (Inner Join) loại bỏ dòng không khớp chứ không tự sinh thêm bản ghi mục tiêu mới.",
            "Sai. Vì 15 trung tâm cũ có khớp khóa ở cả hai bảng nên vẫn được giữ lại, chỉ riêng trung tâm thứ 16 bị rơi mất."
        ]
    },
    {
        "stem": "Khi rà soát bảng điều khiển trước giờ họp tại DOJI, chuyên viên phát hiện Thẻ KPI Tổng doanh thu ở Khối 1 hiển thị 92,5 tỷ đồng, nhưng cộng tổng cột Doanh thu thực tế của 3 miền Bắc, Trung, Nam ở Khối 2 chỉ ra 88,0 tỷ đồng. Nguyên nhân kỹ thuật nào thường gây ra sự bất nhất nội bộ này?",
        "correct": "Khối 1 cộng toàn bộ tệp giao dịch kể cả dòng khuyết mã vùng trong khi Khối 2 gom nhóm theo vùng làm rơi các dòng khuyết đó",
        "distractors": [
            "Phép cộng số học trong môi trường tính toán cô lập luôn thay đổi kết quả ngẫu nhiên tùy thuộc vào vị trí đặt bảng trên trang",
            "Việc làm tròn hiển thị một chữ số thập phân làm bay hơi mất đúng bốn phẩy năm tỷ đồng của ba miền kinh doanh",
            "Nguyên lý Kim tự tháp Minto quy định con số ở thẻ tổng quan luôn phải lớn hơn tổng các thành phần đúng năm phần trăm"
        ],
        "exp_correct": "Đúng. Vì khi một số chi nhánh hoặc bản ghi bị rỗng khóa `Region` (hoặc lệch khoảng trắng tên miền), hàm tổng toàn bảng ở Khối 1 vẫn cộng đủ nhưng hàm `groupby('Region')` mặc định bỏ qua giá trị `NaN` ở Khối 2.",
        "exp_distractors": [
            "Sai. Vì môi trường tính toán cô lập là tất định 100%, không bao giờ đổi kết quả theo vị trí bố cục giao diện.",
            "Sai. Vì sai số làm tròn chữ số thập phân thứ nhất cho 3 dòng chỉ tối đa khoảng 0,15 tỷ đồng, không thể lệch tới 4,5 tỷ đồng.",
            "Sai. Vì mọi báo cáo chuẩn Minto và nguyên tắc bao quát (MECE) đều bắt buộc tổng các nhánh thành phần phải khớp khít 100% với con số đỉnh."
        ]
    },
    {
        "stem": "Trong báo cáo đánh giá chi nhánh của DOJI, AI Agent kết luận Trung tâm Đống Đa (rộng 400 mét vuông, doanh thu 16 tỷ đồng) vận hành hiệu quả hơn hẳn Quầy Kim hoàn Sân bay (rộng 25 mét vuông, doanh thu 4 tỷ đồng) chỉ dựa vào quy mô doanh thu tuyệt đối. Nhận định này thiếu sót ở góc độ nào?",
        "correct": "Bỏ qua chỉ số năng suất trên mỗi mét vuông khi quầy sân bay đạt 160 triệu đồng mỗi mét vuông, gấp 4 lần mức 40 triệu của Đống Đa",
        "distractors": [
            "Tính sai doanh thu tuyệt đối vì bốn tỷ đồng lớn hơn mười sáu tỷ đồng trên thang đo tài chính doanh nghiệp",
            "Quên không nhân diện tích mặt bằng với điểm hài lòng khách hàng trước khi xếp hạng hai điểm bán lẻ",
            "Áp dụng nhầm tỷ giá vàng thế giới cho quầy sân bay trong khi áp dụng giá bạc cho Trung tâm Đống Đa"
        ],
        "exp_correct": "Đúng. Vì quy mô tuyệt đối phản ánh độ lớn điểm bán, còn hiệu suất khai thác tài sản mặt bằng phải đo bằng doanh thu trên mỗi mét vuông (4 tỷ / 25 = 160 triệu vượt trội so với 16 tỷ / 400 = 40 triệu).",
        "exp_distractors": [
            "Sai. Vì về giá trị tuyệt đối 16 tỷ đồng đúng là lớn hơn 4 tỷ đồng, điểm mù nằm ở việc chưa chuẩn hóa theo diện tích mặt bằng.",
            "Sai. Vì nhân diện tích với điểm hài lòng không phải chỉ số tài chính đo lường hiệu suất bán lẻ.",
            "Sai. Vì cả hai điểm bán đều hạch toán bằng VNĐ trong cùng một bảng dữ liệu giao dịch nội địa của DOJI."
        ]
    },
    {
        "stem": "Khi kiểm tra tệp `doji_executive_bi_report.md`, chuyên viên thấy bảng số liệu từ môi trường tính toán cô lập (Sandbox) ghi nhận miền Trung đạt 84,6% kế hoạch, nhưng ngay đoạn văn tóm tắt bên dưới AI Agent lại viết 'Khu vực miền Trung bứt phá vượt 104,6% chỉ tiêu'. Lỗi nghiêm trọng này bắt nguồn từ đâu?",
        "correct": "Mô hình ngôn ngữ phát sinh ảo giác số liệu khi tự diễn giải văn bản mà không ràng buộc trích xuất trực tiếp từ biến kết quả đã tính",
        "distractors": [
            "Bảng số liệu trong môi trường tính toán cô lập bị nhiễm vi-rút nên tự động trừ mất hai mươi phần trăm của miền Trung",
            "Khu vực miền Trung được quy chế kế toán cho phép cộng thêm hai mươi phần trăm điểm thưởng vào câu văn tóm tắt",
            "Người đọc nhìn nhầm con số tám mươi tư thành một trăm linh tư do độ phân giải màn hình máy tính quá cao"
        ],
        "exp_correct": "Đúng. Vì đây là lỗi bất nhất giữa bảng dữ liệu tất định và lời dẫn ngôn ngữ (Text-to-Table Hallucination), đòi hỏi vai trò kiểm tra chéo của chuyên viên phê duyệt (Human Gatekeeper) và ràng buộc truyền biến trực tiếp.",
        "exp_distractors": [
            "Sai. Vì kết quả từ môi trường tính toán cô lập (Sandbox) là nguồn chuẩn xác từ tệp gốc, lỗi nằm ở tầng sinh văn bản tự do.",
            "Sai. Vì không có bất kỳ quy chế kế toán hay quản trị nào cho phép viết văn bản vênh 20% so với bảng số liệu thực tế.",
            "Sai. Vì chênh lệch từ 84,6% sang 104,6% là lỗi sai bản chất dữ liệu trong tệp báo cáo (Markdown) chứ không phải lỗi màn hình."
        ]
    },
    {
        "stem": "Tổng doanh thu tuần của Tập đoàn DOJI đạt 96,5% kế hoạch chung nên một chuyên viên vội báo cáo rằng 'Mọi khu vực trên toàn quốc đều đang vận hành bám sát mục tiêu an toàn'. Tuy nhiên khi tách theo miền, miền Bắc đạt 118% trong khi miền Nam chỉ đạt 73%. Bẫy phân tích nào đã xảy ra?",
        "correct": "Bẫy số trung bình tổng hợp che khuất sự phân cực trái chiều khiến chi nhánh báo động đỏ ở miền Nam bị bỏ lọt không ứng cứu",
        "distractors": [
            "Lỗi cộng nhầm doanh thu của các năm trước vào số liệu tuần hiện tại của riêng khu vực thị trường miền Bắc",
            "Hiện tượng trùng lặp mã hóa đơn giao dịch giữa các khách hàng hạng Vàng và khách hàng mới lần đầu mua sắm",
            "Sai lầm khi sử dụng đơn vị tỷ đồng thay vì đơn vị triệu đồng trên thẻ chỉ số tổng hợp toàn tập đoàn"
        ],
        "exp_correct": "Đúng. Vì con số tổng hợp 96,5% (Aggregation Masking) lấy phần vượt cao của miền Bắc bù lấp phần sụt giảm nặng của miền Nam (< 80%), nếu không phân rã theo vùng sẽ bỏ lỡ thời điểm vàng can thiệp phía Nam.",
        "exp_distractors": [
            "Sai. Vì số liệu từng miền hoàn toàn hợp lệ trong tuần, vấn đề nằm ở việc chỉ nhìn số tổng mà không khoan sâu theo chiều địa lý.",
            "Sai. Vì phân cực doanh thu giữa hai miền Bắc - Nam không phải do trùng mã hóa đơn phân khúc khách hàng.",
            "Sai. Vì đổi đơn vị tiền tệ không làm thay đổi tỷ lệ phần trăm hoàn thành kế hoạch của các miền."
        ]
    },
    {
        "stem": "Để kịp giờ họp 8 giờ sáng thứ Hai tại DOJI, một sinh viên cấu hình lịch trình cho AI Agent chạy lúc 7 giờ 55 phút và tự động phát tán thẳng báo cáo vào hòm thư của Chủ tịch Tập đoàn cùng 20 Giám đốc Vùng mà bỏ qua bước ký duyệt của chuyên viên DA. Rủi ro lớn nhất của thiết kế này là gì?",
        "correct": "Mất chốt chặn thẩm định con người nên mọi sai lệch dữ liệu nguồn hoặc đề xuất phi thực tế của máy sẽ phát tán thẳng tới lãnh đạo cấp cao",
        "distractors": [
            "Làm hộp thư điện tử của Chủ tịch Tập đoàn không thể nhận thêm bất kỳ tệp đính kèm nào khác trong suốt cả tuần",
            "Khiến tệp dữ liệu giao dịch CSV tự động bị xóa khỏi thư mục làm việc ngay sau khi thư điện tử được gửi đi",
            "Giúp đảm bảo độ chính xác số học luôn đạt một trăm phần trăm tốt hơn hẳn so với khi có bước kiểm tra đối soát"
        ],
        "exp_correct": "Đúng. Vì nguyên tắc bất di bất dịch trong thiết kế hệ thống BI tự chủ (Autonomous BI) cấp điều hành là không cho phép AI gửi thẳng báo cáo tới Ban Giám đốc khi chưa qua cổng phê duyệt (Human-in-the-loop Gate).",
        "exp_distractors": [
            "Sai. Vì một bức thư báo cáo định dạng văn bản (Markdown) nhẹ không làm đầy hay khóa hộp thư điện tử cả tuần.",
            "Sai. Vì tác vụ gửi thư không tự động xóa tệp nguồn CSV trừ khi bị lập trình sai lệnh xóa trái phép.",
            "Sai. Vì bỏ qua bước đối soát kiểm tra làm tăng nguy cơ lọt lỗi chứ không thể làm tăng độ chính xác."
        ]
    },
    {
        "stem": "Khi chạy bước kiểm định chất lượng dữ liệu đầu vào trên tệp `doji_store_transactions.csv`, AI Agent phát hiện một dòng hóa đơn ghi nhận `Transaction_Value = 25.000.000` VNĐ nhưng cột `Gross_Profit = 32.000.000` VNĐ. Chẩn đoán nghiệp vụ và hướng xử lý nào sau đây là đúng chuẩn?",
        "correct": "Bản ghi vi phạm ràng buộc kế toán cơ bản vì lợi nhuận gộp không thể lớn hơn doanh thu, cần cô lập vào danh sách cách ly để tra soát",
        "distractors": [
            "Bản ghi hoàn toàn hợp lệ do mặt hàng trang sức kim cương tại DOJI thường có lợi nhuận gộp vượt trên một trăm hai mươi phần trăm doanh thu",
            "Agent nên tự ý hoán đổi hai con số cho nhau mà không cần gắn cờ cảnh báo hay kiểm tra lại chứng từ gốc tại quầy",
            "Agent nên xóa vĩnh viễn toàn bộ các giao dịch của chi nhánh đó trong cả tháng để trừng phạt lỗi nhập liệu của thu ngân"
        ],
        "exp_correct": "Đúng. Vì `Gross_Profit = Transaction_Value - COGS` với giá vốn `COGS >= 0`, nên lợi nhuận gộp vượt doanh thu là lỗi dữ liệu chắc chắn; đúng quy tắc cách ly (Quarantine Rule) phải cô lập bản ghi này để đối chiếu POS.",
        "exp_distractors": [
            "Sai. Vì dù biên lãi cao đến đâu nhưng giá vốn nguyên liệu vàng và kim cương luôn dương nên lãi gộp không thể vượt 100% doanh thu.",
            "Sai. Vì tự ý tráo đổi số liệu kế toán khi chưa xác minh chứng từ gốc (có thể thiếu một chữ số 0 ở doanh thu 250 triệu) sẽ gây sai lệch kép.",
            "Sai. Vì xóa toàn bộ giao dịch hợp lệ của cả chi nhánh vi phạm nghiêm trọng nguyên tắc bảo toàn dữ liệu."
        ]
    },
    {
        "stem": "Một bản báo cáo điều hành nháp do AI Agent tạo cho Tập đoàn DOJI viết: 'Tình hình kinh doanh tuần qua nhìn chung có nhiều biến động phức tạp, một số nơi tăng trưởng khả quan nhưng một số nơi còn khó khăn, đề nghị toàn thể cán bộ nhân viên tiếp tục phát huy tinh thần trách nhiệm'. Bản nháp này thất bại ở điểm nào?",
        "correct": "Văn phong sáo rỗng hoàn toàn thiếu dẫn chứng số liệu định lượng cụ thể, thiếu nguyên nhân gốc rễ và không có hành động đo lường được",
        "distractors": [
            "Trình bày quá nhiều con số tỷ lệ phần trăm chi tiết làm người đọc bị choáng ngợp ngay từ câu mở đầu đầu tiên",
            "Vi phạm quy chế bảo mật do tiết lộ chi tiết mã định danh cá nhân của từng khách hàng mua vàng miếng trong tuần",
            "Chỉ tập trung phân tích sâu duy nhất một trung tâm kim hoàn tại Đà Nẵng mà quên mất thị trường Hà Nội và miền Nam"
        ],
        "exp_correct": "Đúng. Vì báo cáo điều hành chuẩn Minto cấm tuyệt đối lời lẽ chung chung vô thưởng vô phạt; mọi câu nhận định phải neo chặt vào con số thực chứng, chỉ rõ chi nhánh/ngành hàng và hành động cụ thể.",
        "exp_distractors": [
            "Sai. Vì đoạn văn trên không hề có lấy một con số nào chứ không phải quá nhiều số liệu.",
            "Sai. Vì đoạn văn hoàn toàn trống rỗng thông tin, không hề chứa bất kỳ mã định danh khách hàng nào.",
            "Sai. Vì đoạn văn không nhắc tới bất kỳ địa danh hay trung tâm cụ thể nào."
        ]
    },
    {
        "stem": "Phân tích chéo tệp dữ liệu của Tập đoàn DOJI cho thấy tại Trung tâm `DOJI_BR_09`, điểm hài lòng trung bình `Satisfaction_Score` của phân khúc khách VIP giảm sâu xuống mức 2,1 trên 5 trong 3 tuần liền, dù doanh thu tuần này tạm thời vẫn đạt 92% nhờ một đơn sỉ vàng miếng. Chuyên viên DA nên cảnh báo rủi ro gì?",
        "correct": "Chỉ số dẫn dắt về trải nghiệm khách VIP đang suy giảm nghiêm trọng báo hiệu nguy cơ rời bỏ và sụt giảm doanh thu trang sức ở các kỳ tới",
        "distractors": [
            "Trung tâm hoàn toàn an toàn bền vững vì chỉ cần doanh thu vàng miếng tuần này trên chín mươi phần trăm thì điểm hài lòng không có ý nghĩa",
            "Điểm hài lòng giảm xuống mức hai phẩy một chứng tỏ khách hàng VIP đang rất hài lòng vì thang điểm càng thấp càng xuất sắc",
            "Sự sụt giảm điểm hài lòng của khách VIP tại một chi nhánh là do lỗi công thức tính diện tích mặt bằng quầy kệ toàn chuỗi"
        ],
        "exp_correct": "Đúng. Vì `Satisfaction_Score` của tệp khách hàng VIP là chỉ số dẫn dắt sớm (Leading Indicator); mức 2,1/5 cảnh báo chất lượng dịch vụ tại quầy đang có vấn đề lớn sẽ làm mất nguồn thu biên lãi cao dài hạn.",
        "exp_distractors": [
            "Sai. Vì đơn sỉ vàng miếng mang tính nhất thời và biên lãi mỏng, bỏ qua sự bất mãn của khách VIP sẽ gây sụt giảm lợi nhuận các tháng sau.",
            "Sai. Vì theo từ điển dữ liệu DOJI, `Satisfaction_Score` dùng thang 1–5 trong đó 5 là hài lòng cao nhất, 2,1 là mức rất thấp.",
            "Sai. Vì điểm khảo sát hài lòng khách hàng độc lập hoàn toàn với phép đo diện tích quầy kệ."
        ]
    },
    {
        "stem": "Khi tích hợp tệp mới vào đường ống BI của DOJI, bảng giao dịch ghi nhận `Transaction_Value` theo đơn vị VNĐ (ví dụ `50000000`), nhưng một tệp kế hoạch phụ lại nhập `Monthly_Target` theo đơn vị triệu đồng (ví dụ `12000`). Nếu AI Agent chia trực tiếp hai cột mà không chuẩn hóa đơn vị, kết quả tỷ lệ đạt kế hoạch sẽ bị sai lệch thế nào?",
        "correct": "Tỷ lệ hoàn thành bị phóng đại gấp một triệu lần khiến mọi chi nhánh đều hiển thị vượt chỉ tiêu hàng trăm nghìn phần trăm vô lý",
        "distractors": [
            "Tỷ lệ hoàn thành bị thu nhỏ đi một triệu lần khiến mọi chi nhánh đều hiển thị mức đạt xấp xỉ không phần trăm",
            "Hai đơn vị đồng và triệu đồng tự động triệt tiêu cho nhau nên kết quả tỷ lệ phần trăm vẫn chính xác tuyệt đối",
            "Chỉ làm thay đổi màu sắc hiển thị của biểu đồ cột chứ không ảnh hưởng đến giá trị con số trên thẻ chỉ số KPI"
        ],
        "exp_correct": "Đúng. Vì chia 50.000.000 VNĐ cho 12.000 triệu mà quên nhân mẫu số với `1.000.000` cho ra tỷ số 4.166,7, một lỗi lệch đơn vị tiền tệ điển hình cần chặn ở bước kiểm chứng toàn vẹn (Sanity Check).",
        "exp_distractors": [
            "Sai. Vì tử số tính bằng VNĐ lớn gấp 1.000.000 lần đơn vị triệu đồng ở mẫu số nên kết quả bị phóng đại chứ không bị thu nhỏ.",
            "Sai. Vì hai đại lượng khác bậc độ lớn (`1` so với `10^6`) không bao giờ tự triệt tiêu nếu không quy đổi đồng nhất.",
            "Sai. Vì lỗi đơn vị làm hỏng trực tiếp giá trị số học của mọi chỉ số hoàn thành kế hoạch và chênh lệch."
        ]
    },
    {
        "stem": "Sáng thứ Hai, quy trình tự động của AI Agent tại DOJI bất ngờ báo lỗi dừng chạy ngay bước tính toán KPI vì tệp xuất từ hệ thống bán lẻ tuần này có tên cột là `Transaction Value` (dùng khoảng trắng) thay vì `Transaction_Value` (dùng gạch dưới) như từ điển dữ liệu. Hiện tượng này gọi là gì?",
        "correct": "Hiện tượng trôi dạt lược đồ cấu trúc dữ liệu nguồn đòi hỏi phải có bước kiểm định và ánh xạ chuẩn hóa tên cột đầu đường ống",
        "distractors": [
            "Hiện tượng tràn bộ nhớ đệm ngữ nghĩa do số lượng khách hàng mua nhẫn cưới tăng cao vào dịp cuối tuần",
            "Hiện tượng ngụy biện nhân quả thống kê giữa giá trị thanh toán đơn hàng và biên lợi nhuận gộp sản phẩm",
            "Hiện tượng rò rỉ dữ liệu tập kiểm thử tương lai vào tập huấn luyện trong mô hình dự báo chuỗi thời gian"
        ],
        "exp_correct": "Đúng. Vì sự thay đổi tên trường hoặc kiểu dữ liệu ngoài dự kiến từ hệ thống nguồn là lỗi trôi dạt lược đồ (Schema Drift), cần được chặn và chuẩn hóa ngay tại chốt kiểm tra đầu vào.",
        "exp_distractors": [
            "Sai. Vì đổi ký tự gạch dưới thành khoảng trắng ở dòng tiêu đề cột không liên quan gì đến dung lượng bộ nhớ đệm.",
            "Sai. Vì đây là lỗi cấu trúc kỹ thuật dữ liệu đầu vào chứ không phải lỗi suy diễn thống kê nhân quả.",
            "Sai. Vì tổng hợp báo cáo BI tuần không phải bài toán chia tập huấn luyện/kiểm thử chuỗi thời gian."
        ]
    },
    {
        "stem": "Trong nhật ký giao dịch tháng của trung tâm DOJI có 15 phiếu bảo hành đánh bóng nhẫn miễn phí được hệ thống POS xuất hóa đơn với `Transaction_Value = 0` VNĐ. Nếu AI Agent gộp luôn 15 phiếu 0 đồng này vào mẫu số khi tính giá trị đơn hàng trung bình AOV bán lẻ trang sức (gồm 85 đơn mua hàng thật), chỉ số AOV sẽ bị lệch ra sao?",
        "correct": "Mẫu số tăng từ 85 lên 100 đơn trong khi tử số không đổi làm chỉ số AOV bán lẻ bị kéo giảm giả tạo mất mười lăm phần trăm",
        "distractors": [
            "Chỉ số AOV bán lẻ trang sức tự động tăng vọt thêm mười lăm phần trăm nhờ số lượng phiếu giao dịch nhiều hơn",
            "Tổng doanh thu thuần của trung tâm kim hoàn bị trừ hụt đi một khoản tương đương mười lăm phiếu bảo hành",
            "Phép chia tính AOV lập tức báo lỗi chia cho không và làm sập toàn bộ môi trường tính toán cô lập của Agent"
        ],
        "exp_correct": "Đúng. Vì phiếu dịch vụ hậu mãi 0 đồng không phải giao dịch mua sắm tạo doanh thu; cộng thêm 15 vào mẫu số (85 -> 100) làm AOV chỉ còn bằng 85% giá trị thực của giỏ hàng mua trang sức.",
        "exp_distractors": [
            "Sai. Vì tử số giữ nguyên mà mẫu số lớn hơn thì thương số AOV bắt buộc phải giảm xuống chứ không thể tăng lên.",
            "Sai. Vì cộng thêm số 0 vào tử số không làm giảm tổng doanh thu thuần, nó chỉ làm sai lệch chỉ số trung bình trên mỗi đơn AOV.",
            "Sai. Vì mẫu số bằng 100 (khác 0) nên phép chia không báo lỗi cú pháp mà âm thầm trả về con số AOV sai lệch."
        ]
    },

    # ================= CÂU 34 - 45: SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6) =================
    {
        "stem": "Để giải phóng triệt để đội ngũ phân tích của Tập đoàn DOJI khỏi cảnh thức trắng đêm Chủ Nhật làm báo cáo thủ công mà vẫn đảm bảo an toàn số liệu cho cuộc họp giao ban sáng thứ Hai, kiến trúc điều phối hệ thống BI tự chủ (Autonomous BI Agent) nào là tối ưu nhất?",
        "correct": "Thiết lập đường ống 4 bước tự động chạy đêm Chủ Nhật trong môi trường cô lập và gửi bản nháp đã đối soát cho chuyên viên ký duyệt đầu sáng thứ Hai",
        "distractors": [
            "Yêu cầu chuyên viên vẫn phải cộng tay từng tệp Excel suốt đêm Chủ Nhật rồi chỉ nhờ AI Agent kiểm tra lỗi chính tả vào sáng thứ Hai",
            "Cho phép AI Agent tự ước lượng số liệu doanh thu tuần mà không cần kết nối tệp giao dịch nguồn để gửi báo cáo ngay chiều Chủ Nhật",
            "Bãi bỏ hoàn toàn cuộc họp giao ban tuần của Tập đoàn DOJI và chuyển sang tổng kết số liệu sáu tháng một lần vào dịp giữa năm"
        ],
        "exp_correct": "Đúng. Vì kiến trúc này tự động hóa 95% khối lượng nặng nhọc (nạp sạch dữ liệu, tính KPI trong môi trường cô lập, dựng bảng điều khiển 3 khối, soạn tóm tắt Minto) nhưng vẫn giữ chốt kiểm duyệt (Human Gatekeeper) gọn nhẹ trước giờ họp.",
        "exp_distractors": [
            "Sai. Vì cộng tay thủ công suốt đêm không giải quyết được bài toán tốn nguồn lực và rủi ro nhầm lẫn số liệu giữa vàng miếng với trang sức.",
            "Sai. Vì báo cáo điều hành không dựa trên dữ liệu giao dịch thực tế là vô nghĩa và vi phạm kỷ luật dữ liệu.",
            "Sai. Vì ngành kim hoàn biến động từng ngày theo giá vàng và mùa vụ nên không thể bỏ giám sát điều hành hàng tuần."
        ]
    },
    {
        "stem": "Nhằm ngăn chặn vĩnh viễn cả hai lỗi kỹ thuật phổ biến khi ghép bảng tại DOJI (nhân bản chỉ tiêu `Monthly_Target_VND` theo dòng hóa đơn và rơi mất chi nhánh mới chưa có chỉ tiêu), chuyên viên nên thiết kế quy trình kết nối dữ liệu chuẩn nào trong kỹ năng tính KPI?",
        "correct": "Thu gọn bảng giao dịch về cấp độ một dòng duy nhất mỗi `Branch_ID` trước rồi thực hiện ghép nối toàn phần bên ngoài với bảng chỉ tiêu và gắn cờ mã thiếu",
        "distractors": [
            "Ghép nối trực tiếp hai bảng chi tiết bằng phép nối trong rồi chia ngẫu nhiên cột chỉ tiêu tháng cho con số trung bình mười lăm",
            "Tách riêng hai bảng không bao giờ kết nối với nhau và từ chối tính tỷ lệ phần trăm hoàn thành kế hoạch của từng trung tâm",
            "Sao chép thủ công dòng chỉ tiêu tháng dán đè vào từng dòng hóa đơn bán lẻ trước khi chạy hàm cộng tổng toàn tập đoàn"
        ],
        "exp_correct": "Đúng. Vì tiền tổng hợp (Pre-aggregation) theo `Branch_ID` đưa quan hệ về 1–1 (không bao giờ nhân bản mục tiêu), kết hợp ghép nối toàn phần (Full Outer Join) bảo toàn cả chi nhánh mới phát sinh doanh thu lẫn chi nhánh có mục tiêu nhưng chưa có đơn.",
        "exp_distractors": [
            "Sai. Vì mỗi chi nhánh có số lượng hóa đơn khác nhau, chia bừa cho 15 và dùng nối trong làm sai lệch toàn bộ kết quả.",
            "Sai. Vì không kết nối hai bảng thì không thể tính được KPI cốt lõi nhất là `% Target Achieved`.",
            "Sai. Vì dán lặp mục tiêu vào từng dòng hóa đơn rồi cộng tổng chính là thao tác gây nhân bản mục tiêu gấp nhiều lần."
        ]
    },
    {
        "stem": "Để khắc phục tình trạng một số trung tâm kim hoàn DOJI chỉ chạy theo doanh số vàng miếng biên lãi thấp để đạt % kế hoạch doanh thu mà bỏ bê trang sức chế tác và dịch vụ khách hàng, chuyên viên nên thiết kế Thẻ điểm Hiệu suất Chi nhánh Đa chiều như thế nào?",
        "correct": "Kết hợp có trọng số bốn chỉ tiêu gồm tỷ lệ đạt doanh thu, tỷ lệ đạt lợi nhuận gộp, năng suất trên mét vuông và điểm hài lòng khách hàng",
        "distractors": [
            "Chỉ giữ lại duy nhất chỉ tiêu khối lượng vàng nguyên chất bán ra tính theo lượng để xếp hạng khen thưởng mọi chi nhánh",
            "Đánh giá chi nhánh thuần túy dựa trên diện tích thuê mặt bằng lớn hay nhỏ mà không xét đến doanh thu hay lợi nhuận thu về",
            "Loại bỏ hoàn toàn chỉ tiêu doanh thu và lợi nhuận gộp để chỉ chấm điểm dựa trên số lượng nhân viên có mặt tại cửa hàng"
        ],
        "exp_correct": "Đúng. Vì thẻ điểm cân bằng đa chiều buộc chi nhánh vừa đảm bảo quy mô doanh thu, vừa giữ cơ cấu dòng hàng biên lãi cao (`Gross_Profit`), tối ưu không gian quầy kệ và chăm sóc tốt trải nghiệm khách hàng (`Satisfaction_Score`).",
        "exp_distractors": [
            "Sai. Vì chỉ đo khối lượng vàng nguyên chất sẽ đẩy toàn hệ thống vào cuộc đua biên lãi mỏng, làm suy giảm lợi nhuận tập đoàn.",
            "Sai. Vì diện tích mặt bằng là biến đầu vào tài nguyên chứ không phải kết quả đầu ra hiệu quả kinh doanh.",
            "Sai. Vì điểm danh quân số nhân sự không phản ánh kết quả tiêu thụ sản phẩm hay sức khỏe tài chính của trung tâm."
        ]
    },
    {
        "stem": "Làm thế nào để thiết kế cơ chế Kiểm tra Đối soát Tự động (Automated Reconciliation Assertion) ngay bên trong tập lệnh của AI Agent nhằm đảm bảo 3 khối thông tin trên bảng điều khiển DOJI không bao giờ vênh số liệu nhau?",
        "correct": "Lập trình các câu lệnh kiểm chứng bắt buộc tổng doanh thu các vùng ở Khối 2 và tổng các dòng hàng ở Khối 3 phải khớp khít với thẻ KPI ở Khối 1",
        "distractors": [
            "Cho phép ba khối thông tin tính toán từ ba tệp dữ liệu nguồn thuộc các tuần lễ khác nhau mà không cần đối chiếu chéo",
            "Ẩn bớt dòng tổng cộng ở Khối 2 và Khối 3 để Ban Lãnh đạo Tập đoàn không phát hiện ra sự chênh lệch với Khối 1",
            "Lấy con số của Khối 1 ghi đè cưỡng bức lên dòng cuối của Khối 2 dù các dòng thành phần miền Bắc, Trung, Nam cộng lại không khớp"
        ],
        "exp_correct": "Đúng. Vì đặt các chốt kiểm tra bất biến số học (`assert sum(Regions) == Total_Revenue` và `assert sum(Product_Lines) == Total_Revenue`) giúp chặn đứng ngay lập tức mọi lỗi rơi dòng `NaN` trước khi kết xuất bảng điều khiển (Dashboard).",
        "exp_distractors": [
            "Sai. Vì một bảng điều khiển dùng lẫn lộn nhiều kỳ thời gian khác nhau không ghi chú sẽ gây hiểu nhầm nghiêm trọng.",
            "Sai. Vì che giấu dòng tổng cộng không sửa được lỗi dữ liệu ngầm mà còn làm giảm tính minh bạch của ma trận quản trị.",
            "Sai. Vì ghi đè cưỡng bức dòng tổng trong khi các dòng con cộng lại không bằng sẽ bị phát hiện ngay khi lãnh đạo đối chiếu."
        ]
    },
    {
        "stem": "Dữ liệu tuần tại Tập đoàn DOJI cho thấy dòng Trang sức Kim cương viên tại khu vực Hà Nội vượt 12% chỉ tiêu và có nguy cơ thiếu mẫu kích cỡ phổ thông, trong khi cùng dòng mẫu đó tại 3 chi nhánh tỉnh lân cận lại luân chuyển rất chậm (chỉ đạt 55% chỉ tiêu). Kỹ năng đề xuất điều phối tồn kho của AI Agent nên được thiết kế ra sao?",
        "correct": "Tự động đối chiếu tốc độ bán và tồn quầy từng mã SKU để gợi ý lệnh điều chuyển lượng dư từ chi nhánh bán chậm về trung tâm Hà Nội đang hút khách",
        "distractors": [
            "Đề xuất nhập mới gấp ba lần cho cả ba chi nhánh đang bán chậm để ép nhân viên tại đó phải tự tìm cách tiêu thụ hết",
            "Yêu cầu trung tâm Hà Nội tạm ngừng bán dòng trang sức kim cương viên trong hai tuần để chờ khách hàng chuyển sang mua đồng hồ",
            "Đề xuất giảm giá thanh lý năm mươi phần trăm dòng kim cương viên ngay tại trung tâm Hà Nội nơi sức mua đang vượt kế hoạch"
        ],
        "exp_correct": "Đúng. Vì điều chuyển nội bộ ngang hàng (Inter-branch Stock Rebalancing) giúp giải phóng vốn ứ đọng ở điểm bán chậm và đáp ứng tức thời cầu vượt trội tại điểm nóng mà không cần tăng tổng vốn tồn kho toàn tập đoàn.",
        "exp_distractors": [
            "Sai. Vì bồi thêm hàng vào chi nhánh chỉ đạt 55% chỉ tiêu làm ứ đọng vốn kim cương đắt tiền và tăng chi phí bảo quản.",
            "Sai. Vì ngừng bán tại thị trường đang tăng trưởng nóng làm mất trực tiếp doanh thu và lợi nhuận gộp biên cao.",
            "Sai. Vì sản phẩm đang cầu vượt cung ở Hà Nội mà đem giảm giá 50% là tự hủy hoại biên lợi nhuận và giá trị thương hiệu."
        ]
    },
    {
        "stem": "Để quy trình kiểm duyệt của Chuyên viên phê duyệt độc lập (Human Gatekeeper) vào sáng thứ Hai tại Tập đoàn DOJI diễn ra nhanh gọn trong 10 phút nhưng vẫn bắt trúng mọi rủi ro trọng yếu, bảng kiểm 3 bước nào nên được chuẩn hóa?",
        "correct": "Kiểm tra biên bản khớp số đối soát tự động, thẩm định ngẫu nhiên 3 chỉ số chi nhánh cực trị với tệp gốc và rà soát tính khả thi thực tế của 3 đề xuất hành động",
        "distractors": [
            "Ngồi tính lại bằng máy tính cầm tay toàn bộ năm mươi lăm hóa đơn từ đầu đến cuối rồi gõ lại toàn bộ báo cáo từ trang trắng",
            "Chỉ đọc lướt tiêu đề trang bìa báo cáo, kiểm tra ngày tháng năm hiện tại rồi ký duyệt phát hành ngay trong mười giây",
            "Dành toàn bộ mười phút để chỉnh sửa phông chữ nghiêng đậm của các tiêu đề phụ mà không mở xem bất kỳ bảng số liệu nào"
        ],
        "exp_correct": "Đúng. Vì kết hợp kiểm tra biên bản đối soát tự động của môi trường cô lập (Sandbox), lấy mẫu ngẫu nhiên các điểm cực trị và phản biện tính khả thi kinh doanh giúp tối ưu hóa thời gian con người mà vẫn giữ trọn độ tin cậy 100%.",
        "exp_distractors": [
            "Sai. Vì làm lại thủ công từ trang trắng xóa bỏ hoàn toàn giá trị của hệ thống tự động hóa và không thể kịp trong 10 phút khi quy mô lên hàng vạn đơn.",
            "Sai. Vì đọc lướt tiêu đề trang bìa không thể phát hiện lỗi lệch đơn vị, lỗi nối bảng hay nhận định ngụy biện bên trong.",
            "Sai. Vì sa đà vào hình thức chữ in nghiêng mà bỏ qua kiểm chứng số học và logic kinh doanh là sai lệch hoàn toàn chức năng kiểm duyệt (Gatekeeper)."
        ]
    },
    {
        "stem": "Nhằm triệt tiêu hoàn toàn nguy cơ AI Agent bịa đặt hoặc trích dẫn nhầm con số khi viết Bản Tóm tắt Điều hành Minto cho Tập đoàn DOJI, chuyên viên nên thiết kế kiến trúc truyền dữ liệu giữa Động cơ tính KPI và Kỹ năng soạn thảo văn bản như thế nào?",
        "correct": "Xuất toàn bộ chỉ số đã kiểm chứng ra cấu trúc tệp JSON chuẩn và lập trình khung điền biến kết hợp bước đối chiếu ngược từng con số trong văn bản với JSON",
        "distractors": [
            "Để kỹ năng soạn thảo văn bản tự đọc trực tiếp tệp CSV giao dịch thô hàng vạn dòng rồi tự ước lượng các tỷ lệ phần trăm trong đầu",
            "Cấm không cho đưa bất kỳ con số cụ thể nào vào Bản Tóm tắt Điều hành để mô hình ngôn ngữ không có cơ hội viết sai số",
            "Cho phép mô hình ngôn ngữ tự làm tròn hoặc điều chỉnh con số tăng giảm năm phần trăm sao cho câu văn nghe ấn tượng nhất"
        ],
        "exp_correct": "Đúng. Vì kiến trúc tách bạch tính toán và diễn đạt (Structured JSON Grounding + Post-generation Number Verifier) buộc mọi con số trên báo cáo phải khớp từng chữ số với tệp JSON sinh ra từ môi trường cô lập (Sandbox).",
        "exp_distractors": [
            "Sai. Vì để mô hình ngôn ngữ đọc thẳng CSV thô tự nhẩm tính chính là nguồn gốc gây ra ảo giác số học.",
            "Sai. Vì một bản tóm tắt điều hành không có số liệu định lượng hoàn toàn vô giá trị đối với lãnh đạo DOJI.",
            "Sai. Vì tự ý bóp méo số liệu 5% để đánh bóng câu chữ là hành vi vi phạm đạo đức và tiêu chuẩn chính xác 100%."
        ]
    },
    {
        "stem": "Thay vì đợi đến cuối tháng mới phát hiện một trung tâm kim hoàn DOJI không hoàn thành kế hoạch `Monthly_Target_VND`, chuyên viên nên thiết kế chỉ số tiến độ chuẩn hóa theo thời gian (Pacing Metric) trên bảng điều khiển tuần như thế nào?",
        "correct": "Tính tỷ lệ hoàn thành lũy kế đối chiếu với định mức tiến độ kỳ vọng có điều chỉnh trọng số ngày thường và ngày cuối tuần trong tháng",
        "distractors": [
            "Lấy doanh thu của riêng tuần đầu tiên chia cho chỉ tiêu cả tháng rồi gắn báo động đỏ cho toàn bộ chuỗi vì mới đạt hai mươi lăm phần trăm",
            "Giấu toàn bộ bảng theo dõi tiến độ trong ba tuần đầu tháng và chỉ bật hiển thị vào ngày cuối cùng của tháng kế toán",
            "Chia đều chỉ tiêu tháng cho ba mươi ngày bằng nhau tuyệt đối mà bỏ qua đặc thù sức mua trang sức tăng gấp đôi dịp cuối tuần"
        ],
        "exp_correct": "Đúng. Vì chỉ số tiến độ theo trọng số lịch bán lẻ (Weighted Time-elapsed Pacing) giúp nhận diện chính xác ngay từ tuần 1–2 chi nhánh nào đang chậm nhịp thực sự (dưới 80% tiến độ kỳ vọng lũy kế) để can thiệp sớm.",
        "exp_distractors": [
            "Sai. Vì cuối tuần 1 mới đi qua 1/4 tháng, so trực tiếp với 100% mục tiêu cả tháng đương nhiên chỉ quanh 25%, báo động đỏ như vậy là báo động giả toàn tập.",
            "Sai. Vì giấu số liệu đến ngày cuối tháng khiến Giám đốc Vùng không còn thời gian xoay chuyển tình thế.",
            "Sai. Vì ngành bán lẻ trang sức có chu kỳ cuối tuần và ngày lễ rất mạnh, chia đều phẳng lì sẽ báo lỗi sai vào các ngày đầu tuần."
        ]
    },
    {
        "stem": "Để hệ thống BI tự chủ (Autonomous BI Agent) tại DOJI không bị dừng đột ngột vào sáng thứ Hai khi các chi nhánh gửi tệp CSV có biến thể nhỏ về chữ hoa chữ thường ở tên cột hoặc dư khoảng trắng quanh mã `Branch_ID`, kỹ năng tiếp nhận dữ liệu cần được thiết kế ra sao?",
        "correct": "Tích hợp bộ chuẩn hóa tự động cắt khoảng trắng, đồng nhất định dạng tên cột theo từ điển ánh xạ và chỉ ngắt mạch khi thiếu cột cốt lõi",
        "distractors": [
            "Chấp nhận bỏ qua mọi cột bị lệch chữ hoa chữ thường và gán giá trị bằng không cho toàn bộ doanh thu của tuần đó",
            "Tắt hoàn toàn bước kiểm tra tên cột để ghép nối ngẫu nhiên theo vị trí thứ tự cột bất kể nội dung bên trong là gì",
            "Yêu cầu dừng toàn bộ hệ thống sáu tiếng đồng hồ mỗi khi phát hiện một dấu cách thừa ở cuối tên chi nhánh thương mại"
        ],
        "exp_correct": "Đúng. Vì cơ chế làm sạch lược đồ phòng vệ (Defensive Schema Normalization: `strip()`, chuẩn hóa chữ hoa/thường theo bảng ánh xạ) xử lý êm thấm các nhiễu định dạng nhỏ mà vẫn chặn chặt các lỗi mất cột nghiêm trọng.",
        "exp_distractors": [
            "Sai. Vì gán doanh thu bằng 0 chỉ vì lệch chữ hoa/thường sẽ tạo ra báo cáo sai lệch nghiêm trọng.",
            "Sai. Vì ghép cột mù quáng theo thứ tự rất nguy hiểm nếu tệp xuất bị đảo vị trí cột doanh thu với cột lợi nhuận.",
            "Sai. Vì ngắt cứng cả hệ thống 6 giờ chỉ vì một khoảng trắng thừa ở chuỗi văn bản là thiết kế quá giòn, thiếu tính tự phục hồi."
        ]
    },
    {
        "stem": "Nhằm khai thác tối đa dữ liệu đa chiều của Tập đoàn DOJI phục vụ chiến dịch Mùa Cưới cuối năm, chuyên viên nên thiết kế ma trận phân tích kết hợp nào để tìm ra mỏ vàng tăng trưởng lợi nhuận gộp nhanh nhất?",
        "correct": "Phân tích chéo ma trận Phân khúc khách hàng với Nhóm sản phẩm tại từng Vùng để định vị nơi hội viên VIP và Vàng còn mua ít trang sức cưới",
        "distractors": [
            "Chỉ đếm tổng số lượng giao dịch của toàn chuỗi theo từng ngày trong tuần mà không tách theo sản phẩm hay phân khúc khách hàng",
            "Chỉ phân tích riêng những khách hàng vãng lai mua các phụ kiện giá trị nhỏ dưới một triệu đồng tại một cửa hàng duy nhất",
            "Tách rời hoàn toàn bảng phân khúc khách hàng không cho phép liên kết với cột lợi nhuận gộp và nhóm dòng sản phẩm"
        ],
        "exp_correct": "Đúng. Vì phân tích chéo đa chiều (`Customer_Segment × Product_Line × Region`) giúp phát hiện khoảng trống bán chéo giá trị cao (ví dụ chi nhánh có tệp khách VIP mua vàng miếng lớn nhưng tỷ lệ mua kim cương/trang sức cưới còn thấp).",
        "exp_distractors": [
            "Sai. Vì đếm tổng đơn hàng chung chung theo thứ trong tuần không chỉ ra được tệp khách hàng mục tiêu và dòng sản phẩm biên lãi cao.",
            "Sai. Vì chỉ xét đơn hàng phụ kiện nhỏ lẻ bỏ lỡ hoàn toàn động lực lợi nhuận trọng yếu của ngành kim hoàn cao cấp.",
            "Sai. Vì cô lập các chiều dữ liệu làm mất khả năng khám phá cơ hội nâng cao giá trị vòng đời khách hàng hội viên."
        ]
    },
    {
        "stem": "Khi thiết kế cấu trúc chuẩn cho tệp `doji_executive_bi_report.md` phục vụ lưu trữ quản trị và kiểm toán nội bộ lâu dài tại Tập đoàn DOJI, khối siêu dữ liệu kiểm chứng (Verification Metadata Block) đặt ở phần xác nhận cần ghi rõ những thông tin nào?",
        "correct": "Ghi rõ mã phiên bản tập lệnh tính toán, hàm băm tệp dữ liệu nguồn, kết quả đối soát cân bằng dòng, thời điểm chạy và định danh chuyên viên ký duyệt",
        "distractors": [
            "Chỉ ghi dòng chữ đã kiểm tra không ghi ngày tháng, không nêu tên tệp nguồn sử dụng và ẩn danh hoàn toàn người phê duyệt",
            "Sao chép dán toàn bộ năm mươi lăm dòng giao dịch chi tiết kèm số điện thoại riêng của khách hàng lên đầu trang bìa báo cáo",
            "Ghi chú rằng số liệu chỉ mang tính tham khảo ước chừng và người lập báo cáo không chịu trách nhiệm về độ chính xác số học"
        ],
        "exp_correct": "Đúng. Vì khối siêu dữ liệu kiểm chứng chuẩn minh bạch dữ liệu (FAIR) và quản trị doanh nghiệp đảm bảo khả năng tái lập và giải trình 100% từ tệp nguồn đến chữ ký duyệt.",
        "exp_distractors": [
            "Sai. Vì xác nhận ẩn danh thiếu ngày giờ và thiếu nguồn dữ liệu không có giá trị pháp lý kiểm toán nội bộ.",
            "Sai. Vì phơi bày thông tin cá nhân khách hàng lên trang bìa báo cáo điều hành vi phạm bảo mật dữ liệu.",
            "Sai. Vì báo cáo BI điều hành cấp tập đoàn bắt buộc cam kết độ chính xác số học 100% chứ không chấp nhận ước chừng vô trách nhiệm."
        ]
    },
    {
        "stem": "Trong thực tế vận hành sáng thứ Hai tại DOJI, đôi khi một chi nhánh gửi bổ sung tệp cập nhật muộn nên chuyên viên cần kích hoạt AI Agent chạy lại quy trình tổng hợp báo cáo tuần lần thứ hai. Tính chất kỹ thuật nào cần được thiết kế để việc chạy lại hoàn toàn an toàn?",
        "correct": "Thiết kế thực thi bất biến đảm bảo mỗi lần chạy lại đều khởi tạo sạch trạng thái tính toán từ tệp nguồn mới nhất mà không cộng dồn chồng lên kết quả lần chạy trước",
        "distractors": [
            "Thiết kế cơ chế cộng dồn nối tiếp để mỗi lần bấm chạy lại thì tổng doanh thu trên bảng điều khiển tự động tăng gấp đôi so với lần trước",
            "Khóa cứng hệ thống chỉ cho phép chạy đúng một lần duy nhất trong tuần và từ chối mọi bản cập nhật dữ liệu muộn từ chi nhánh",
            "Yêu cầu xóa thủ công toàn bộ thư mục mã nguồn của AI Agent rồi viết lại tập lệnh mới từ đầu mỗi khi cần chạy lại báo cáo"
        ],
        "exp_correct": "Đúng. Vì tính bất biến khi chạy lại (Idempotent Execution) đảm bảo dù chạy 1 lần hay chạy lại nhiều lần trên cùng bộ dữ liệu đầu vào thì kết quả KPI và tệp báo cáo xuất ra vẫn chính xác và nhất quán tuyệt đối.",
        "exp_distractors": [
            "Sai. Vì nối đuôi cộng dồn trạng thái cũ làm nhân đôi doanh thu sai lệch nghiêm trọng mỗi khi chạy lại đường ống.",
            "Sai. Vì khóa cứng không cho chạy lại khi có dữ liệu hiệu chỉnh chính đáng làm báo cáo thiếu tính linh hoạt vận hành thực tế.",
            "Sai. Vì xóa và viết lại mã nguồn thủ công vừa vi phạm chính sách bảo vệ tệp vừa gây chậm trễ nghiêm trọng cuộc họp giao ban."
        ]
    },
]

if __name__ == "__main__":
    save_exit_quiz_14col(OUT_PATH, QUESTIONS_S13, seed=113)

# -*- coding: utf-8 -*-
"""
build_exit_s12.py
Biên soạn Ngân hàng 45 câu hỏi Exit Quiz cho Session 12 - Advanced Reporting & Decision Intelligence
Doanh nghiệp: Công ty Cổ phần Vàng bạc Đá quý Phú Nhuận (PNJ) | Seed = 112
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
    "Session 12 - Advanced Reporting & Decision Intelligence",
    "Quiz",
    "DA301_S12_Exit_Quiz.xlsx",
)

QUESTIONS_S12 = [
    # ================= CÂU 1 - 18: VẬN DỤNG (difficulty = 10) =================
    {
        "stem": "Theo kiến trúc báo cáo quản trị 3 cấp độ (3-Tier Management Reporting) triển khai tại PNJ, nhóm chỉ số và tần suất cập nhật nào phù hợp nhất để AI Agent đưa vào Báo cáo Vận hành phục vụ Cửa hàng trưởng tại trung tâm kim hoàn?",
        "correct": "Cập nhật theo ca làm việc gồm tồn kho từng tủ kính, đơn hàng chờ thu ngân và tỷ lệ chốt đơn",
        "distractors": [
            "Cập nhật định kỳ hàng quý gồm tỷ suất hoàn vốn đầu tư toàn tập đoàn và kế hoạch mua bán sáp nhập",
            "Cập nhật mỗi năm một lần gồm xu hướng giá vàng thế giới dài hạn và định hướng mở rộng thị phần",
            "Cập nhật hàng tháng gồm chi phí khấu hao nhà máy chế tác và cơ cấu cổ tức của Hội đồng Quản trị"
        ],
        "exp_correct": "Đúng. Vì Báo cáo Vận hành (Operational Reporting) phục vụ quyết định tức thời tại điểm bán với độ chi tiết cấp SKU và ca làm việc.",
        "exp_distractors": [
            "Sai. Vì tỷ suất hoàn vốn đầu tư dài hạn thuộc phạm vi Báo cáo Chiến lược quý dành cho Hội đồng Quản trị.",
            "Sai. Vì báo cáo cập nhật mỗi năm một lần không giúp Cửa hàng trưởng điều hành quầy kệ và ca bán hàng trong ngày.",
            "Sai. Vì khấu hao nhà máy và cổ tức là chỉ tiêu tài chính cấp tập đoàn, không thuộc thẩm quyền tác nghiệp cửa hàng."
        ]
    },
    {
        "stem": "Khi cấu hình AI Agent tự động xuất bản Báo cáo Chiến thuật (Tactical Reporting) định kỳ hàng tuần gửi Giám đốc Khu vực Miền Nam của PNJ, nội dung trọng tâm nào cần được ưu tiên hiển thị?",
        "correct": "Phân tích chênh lệch tiến độ KPI giữa các chi nhánh, hiệu suất nhân sự và luân chuyển mã hàng chậm",
        "distractors": [
            "Danh sách chi tiết từng hóa đơn thanh toán lẻ theo từng phút của toàn bộ bốn trăm cửa hàng toàn quốc",
            "Bản thuyết minh báo cáo kiểm toán thuế thu nhập doanh nghiệp hợp nhất năm năm gần nhất của tập đoàn",
            "Nhật ký kỹ thuật ghi nhận thông số nhiệt độ máy chủ lưu trữ đám mây của phòng công nghệ thông tin"
        ],
        "exp_correct": "Đúng. Vì cấp Chiến thuật tập trung vào phân tích sai lệch kế hoạch (Variance Analysis) theo tuần/tháng để Giám đốc Vùng điều phối nguồn lực và hàng hóa giữa các chi nhánh.",
        "exp_distractors": [
            "Sai. Vì danh sách hóa đơn chi tiết từng phút là dữ liệu cấp giao dịch quá tải đối với cấp quản lý khu vực.",
            "Sai. Vì báo cáo thuế hợp nhất nhiều năm thuộc mảng kế toán tài chính chiến lược chứ không phải điều hành bán hàng tuần.",
            "Sai. Vì thông số hạ tầng máy chủ thuộc vận hành kỹ thuật công nghệ, không phải chỉ số kinh doanh chiến thuật của vùng."
        ]
    },
    {
        "stem": "Trong cuộc họp quý của Hội đồng Quản trị PNJ, chuyên viên thiết kế Báo cáo Chiến lược (Strategic Scorecard) tinh gọn trên một trang màn hình. Bộ chỉ số cốt lõi nào phản ánh đúng tầm nhìn quản trị của cấp lãnh đạo này?",
        "correct": "Doanh thu thuần, biên lợi nhuận ròng, hiệu quả sinh lời trên vốn đầu tư và tăng trưởng cửa hàng hiện hữu",
        "distractors": [
            "Số lượng hộp nhung đựng nhẫn còn tồn trong ngăn kéo của từng nhân viên tư vấn ở một ca trực sáng",
            "Danh sách mã vạch các món trang sức bạc đang chờ lau bóng định kỳ tại quầy bảo hành quận Phú Nhuận",
            "Lịch phân công trực vệ sinh quầy kệ chi tiết theo giờ của đội ngũ nhân viên thời vụ dịp cuối tuần"
        ],
        "exp_correct": "Đúng. Vì Hội đồng Quản trị cần tổng quan sức khỏe tài chính toàn diện qua doanh thu thuần, biên lãi ròng, hiệu quả sử dụng vốn (ROIC) và tăng trưởng cửa hàng hiện hữu (SSSG).",
        "exp_distractors": [
            "Sai. Vì tồn kho vật tư bao bì theo ca trực là chi tiết vận hành vi mô tại cửa hàng lẻ.",
            "Sai. Vì danh sách bảo hành lau bóng sản phẩm thuộc tác nghiệp dịch vụ hậu mãi hàng ngày tại quầy.",
            "Sai. Vì lịch phân ca nhân sự thời vụ là công việc quản lý nội bộ của trưởng ca bán hàng."
        ]
    },
    {
        "stem": "Ở Bước 1 đồng bộ hóa và kiểm định cổng dữ liệu nguồn (Source Ingestion & Gate Check) trong quy trình tự động hóa báo cáo BI tại PNJ, AI Agent kết nối dữ liệu POS và ERP qua giao thức MCP cần thực thi thao tác nào đầu tiên?",
        "correct": "Xác thực đủ các trường doanh thu, trọng lượng vàng, tiền công chế tác và loại trừ giao dịch thử nghiệm",
        "distractors": [
            "Tự động gửi thư điện tử phát hành ngay tệp dữ liệu thô chưa qua kiểm tra cho toàn bộ giám đốc vùng",
            "Vẽ ngay biểu đồ thác nước màu sắc trang trí trước khi kiểm tra xem bảng dữ liệu có bị rỗng hay không",
            "Xóa trắng toàn bộ các giao dịch bán vàng miếng có biên lợi nhuận thấp khỏi sổ cái kế toán tập đoàn"
        ],
        "exp_correct": "Đúng. Vì chốt kiểm tra đầu vào bắt buộc xác thực lược đồ các trường cấu thành giá trị kim hoàn và lọc bỏ bản ghi kiểm thử hệ thống trước khi tính KPI.",
        "exp_distractors": [
            "Sai. Vì phát hành dữ liệu thô chưa kiểm định vi phạm nghiêm trọng quy trình đảm bảo chất lượng báo cáo BI.",
            "Sai. Vì trực quan hóa thuộc Bước 3, thực hiện trước khi kiểm định nguồn sẽ tạo ra biểu đồ sai lệch.",
            "Sai. Vì vàng miếng là ngành hàng kinh doanh thật của PNJ, xóa khỏi sổ cái sẽ làm sai lệch nghiêm trọng doanh thu."
        ]
    },
    {
        "stem": "Tại Bước 4 kiểm chứng chéo và phát hành theo phân quyền (Cross-verification & Role-based Distribution) của quy trình báo cáo BI tự động tại PNJ, cơ chế nào đảm bảo cả tính chính xác số liệu lẫn an toàn bảo mật thông tin?",
        "correct": "Đối chiếu tổng kiểm tra khớp với sổ kế toán ERP rồi phân phối báo cáo theo đúng phạm vi quyền RBAC",
        "distractors": [
            "Chia sẻ công khai biên lợi nhuận gộp từng dòng kim cương cho mọi nhân viên thử việc trên toàn hệ thống",
            "Bỏ qua bước đối soát với sổ kế toán để rút ngắn thời gian gửi báo cáo xuống còn đúng hai giây đồng hồ",
            "Gửi nhầm bảng tổng hợp lương thưởng của toàn miền Bắc cho tất cả các cửa hàng trưởng thuộc miền Tây"
        ],
        "exp_correct": "Đúng. Vì đối chiếu tổng kiểm tra (Control Totals) bảo chứng độ chính xác 100% so với ERP, còn phân quyền RBAC đảm bảo mỗi cấp chỉ xem đúng dữ liệu thuộc thẩm quyền.",
        "exp_distractors": [
            "Sai. Vì biên lợi nhuận từng dòng đá quý là bí mật kinh doanh trọng yếu, công khai tràn lan vi phạm bảo mật dữ liệu.",
            "Sai. Vì bỏ qua bước đối soát tổng kiểm tra có nguy cơ phát tán số liệu thiếu hụt giao dịch lên Ban Tổng Giám đốc.",
            "Sai. Vì gửi chéo dữ liệu nhạy cảm ngoài vùng quản lý là lỗi rò rỉ phân quyền nghiêm trọng."
        ]
    },
    {
        "stem": "Khi ứng dụng Nguyên lý Kim tự tháp Minto (Minto Pyramid Principle) để AI Agent soạn bản báo cáo đề xuất ngân sách chiến dịch Mùa Cưới trình Tổng Giám đốc PNJ, phần mở đầu trang đầu tiên cần được viết như thế nào?",
        "correct": "Trình bày ngay khuyến nghị phê duyệt ngân sách kèm mức tăng trưởng lợi nhuận gộp kỳ vọng định lượng",
        "distractors": [
            "Mô tả chi tiết ba trang về quy trình viết câu lệnh truy vấn SQL và cách xử lý khoảng trắng trong tệp CSV",
            "Liệt kê tuần tự lịch sử doanh số của từng ngày lẻ trong ba năm qua rồi để người đọc tự rút ra kết luận",
            "Trình bày lời cảm ơn các phòng ban phối hợp và hẹn công bố kết luận đề xuất vào cuối buổi thuyết trình"
        ],
        "exp_correct": "Đúng. Vì tư duy đưa câu trả lời lên hàng đầu (Answer First / BLUF) đặt ngay quyết sách hành động và tác động tài chính ở đỉnh kim tự tháp để lãnh đạo nắm bắt ngay.",
        "exp_distractors": [
            "Sai. Vì chi tiết kỹ thuật làm sạch tệp CSV thuộc hồ sơ hậu trường của chuyên viên DA, không đặt ở mở đầu báo cáo điều hành.",
            "Sai. Vì bắt lãnh đạo tự đọc bảng số dài để tự tìm kết luận đi ngược hoàn toàn nguyên lý truyền thông từ đỉnh xuống đáy.",
            "Sai. Vì trì hoãn thông điệp chính đến cuối buổi họp làm giảm hiệu quả thảo luận quyết sách chiến lược."
        ]
    },
    {
        "stem": "Trong báo cáo điều hành 1 trang tại PNJ, chuyên viên yêu cầu AI Agent phân nhóm các luận điểm hỗ trợ theo quy tắc không trùng lặp và bao quát toàn diện (MECE). Cách chia 3 trụ cột luận điểm nào dưới đây tuân thủ đúng chuẩn này?",
        "correct": "Chia thành ba trụ cột tách biệt gồm Tăng trưởng doanh số, Tối ưu cơ cấu sản phẩm và Năng suất vận hành",
        "distractors": [
            "Chia thành ba nhóm chồng chéo gồm Doanh thu cửa hàng, Doanh số bán lẻ tại quầy và Tổng tiền thu về",
            "Chỉ nêu duy nhất một khía cạnh chi phí điện nước văn phòng và bỏ qua hoàn toàn doanh thu cùng biên lãi",
            "Trộn lẫn doanh thu miền Bắc, số lượng nhẫn cưới toàn quốc và tỷ lệ khách VIP miền Nam vào chung một bậc"
        ],
        "exp_correct": "Đúng. Vì ba trụ cột Doanh số, Cơ cấu biên lãi sản phẩm và Chi phí/Năng suất vận hành hoàn toàn tách biệt nghĩa (Mutually Exclusive) và hợp thành trọn vẹn bức tranh lợi nhuận (Collectively Exhaustive).",
        "exp_distractors": [
            "Sai. Vì ba khái niệm doanh thu cửa hàng, doanh số tại quầy và tiền thu về bị trùng lặp nội hàm nặng nề.",
            "Sai. Vì chỉ xét chi phí điện nước nhỏ lẻ là thiếu sót nghiêm trọng các yếu tố cốt lõi (vi phạm tính bao quát toàn diện).",
            "Sai. Vì trộn lẫn chiều địa lý với chiều danh mục sản phẩm và phân khúc khách hàng khiến các nhánh chồng lấn số liệu nhau."
        ]
    },
    {
        "stem": "Theo cấu trúc Kể chuyện bằng dữ liệu 4 nhịp (4-Arc Data Storytelling) tại PNJ, khi thiết lập Nhịp 1 (Bối cảnh) và Nhịp 2 (Xung đột số liệu) cho báo cáo quý 3 ngành hàng trang sức cưới, AI Agent cần dẫn dắt mạch thông tin ra sao?",
        "correct": "Nêu mục tiêu mùa cưới 450 tỷ đồng ở Nhịp 1 rồi chỉ rõ biến cố nhẫn đính hôn kim cương hụt 22 tỷ ở Nhịp 2",
        "distractors": [
            "Đưa thẳng bảng phân công nhân sự ở Nhịp 1 rồi chuyển sang liệt kê danh mục tài liệu tham khảo ở Nhịp 2",
            "Giấu kín mục tiêu kế hoạch ban đầu để người nghe không biết con số thực tế đang cao hay thấp hơn kỳ vọng",
            "Chỉ khen ngợi các chi nhánh hoàn thành xuất sắc suốt cả hai nhịp đầu mà tránh nhắc tới khoản hụt chỉ tiêu"
        ],
        "exp_correct": "Đúng. Vì Nhịp 1 xác lập mốc chuẩn kỳ vọng (450 tỷ đồng) để làm nổi bật độ căng thẳng của điểm bất thường ở Nhịp 2 (hụt 22 tỷ đồng), kích thích nhu cầu tìm nguyên nhân.",
        "exp_distractors": [
            "Sai. Vì đảo lộn kế hoạch nhân sự lên đầu và danh mục tham khảo ở Nhịp 2 phá vỡ hoàn toàn mạch kể chuyện dữ liệu.",
            "Sai. Vì thiếu mốc mục tiêu cơ sở ở Nhịp 1 khiến con số thực tế trở nên vô nghĩa, không xác định được mức độ sai lệch.",
            "Sai. Vì né tránh xung đột số liệu làm báo cáo mất đi chức năng cảnh báo sớm và giải quyết vấn đề quản trị."
        ]
    },
    {
        "stem": "Tiếp nối xung đột doanh số nhẫn đính hôn kim cương hụt 22 tỷ đồng tại PNJ, sự kết hợp nào giữa Nhịp 3 (Nguyên nhân gốc rễ) và Nhịp 4 (Quyết sách hành động) tạo nên câu chuyện dữ liệu thuyết phục nhất?",
        "correct": "Chứng minh khách trẻ dịch chuyển sang tầm giá mềm rồi đề xuất tung bộ nhẫn vàng tây dưới 15 triệu đồng",
        "distractors": [
            "Đổ lỗi cảm tính do thời tiết thất thường không cần số liệu rồi đề nghị giữ nguyên danh mục sản phẩm cũ",
            "Nêu nguyên nhân khách trẻ thích giá mềm nhưng lại đề xuất tăng giá bán nhẫn kim cương thêm năm mươi phần trăm",
            "Trình bày biểu đồ cơ cấu độ tuổi khách hàng rồi kết thúc báo cáo mà không đề xuất bất kỳ giải pháp nào"
        ],
        "exp_correct": "Đúng. Vì Nhịp 3 dùng bằng chứng định lượng chỉ ra sự dịch chuyển sức mua nhóm tuổi trẻ, và Nhịp 4 đưa ra hành động tung dòng nhẫn cưới dưới 15 triệu giải quyết trúng nguyên nhân đó.",
        "exp_distractors": [
            "Sai. Vì quy kết cảm tính thiếu bằng chứng số liệu và không hành động gì là trái ngược tinh thần ra quyết định dựa trên dữ liệu.",
            "Sai. Vì đề xuất tăng giá 50% mâu thuẫn trực tiếp với nguyên nhân khách hàng đang nhạy cảm về ngân sách chi tiêu.",
            "Sai. Vì dừng lại ở mô tả nguyên nhân mà thiếu Nhịp 4 (Quyết sách định lượng) khiến báo cáo không tạo ra giá trị hành động."
        ]
    },
    {
        "stem": "Để đánh giá khách quan hiệu quả giữa mô hình Trung tâm Kim hoàn cỡ lớn (diện tích 320 mét vuông, lợi nhuận gộp tháng 2,56 tỷ đồng) và cửa hàng trong trung tâm thương mại của PNJ (diện tích 80 mét vuông, lợi nhuận gộp tháng 0,40 tỷ đồng), AI Agent tính chỉ số lợi nhuận gộp trên mỗi mét vuông cho kết quả nào?",
        "correct": "Mô hình cỡ lớn đạt 8 triệu đồng mỗi mét vuông, cao gấp 1,6 lần mức 5 triệu đồng của cửa hàng thương mại",
        "distractors": [
            "Cửa hàng thương mại hiệu quả hơn gấp bốn lần vì có tổng diện tích thuê mặt bằng nhỏ gọn hơn rất nhiều",
            "Hai mô hình có hiệu suất mặt bằng ngang bằng nhau vì cùng kinh doanh chung danh mục trang sức của PNJ",
            "Mô hình cỡ lớn chỉ đạt 1,25 triệu đồng mỗi mét vuông do phải chia ngược diện tích cho lợi nhuận gộp"
        ],
        "exp_correct": "Đúng. Vì lợi nhuận gộp trên mỗi mét vuông của trung tâm cỡ lớn là 2,56 tỷ / 320 = 8 triệu đồng, còn cửa hàng trung tâm thương mại là 0,40 tỷ / 80 = 5 triệu đồng (tỷ lệ 8 / 5 = 1,6 lần).",
        "exp_distractors": [
            "Sai. Vì diện tích nhỏ hơn 4 lần nhưng lợi nhuận gộp thấp hơn tới 6,4 lần nên hiệu suất trên mỗi đơn vị diện tích thực chất kém hơn.",
            "Sai. Vì số liệu thực chứng cho thấy mức sinh lời trên mỗi mét vuông chênh lệch rõ rệt (8 triệu so với 5 triệu đồng).",
            "Sai. Vì công thức năng suất mặt bằng lấy Lợi nhuận chia Diện tích chứ không lấy Diện tích chia Lợi nhuận."
        ]
    },
    {
        "stem": "Trên Báo cáo Chiến thuật của PNJ Chi nhánh Miền Tây, để trực quan hóa rõ ràng từng khoản cộng tăng và trừ giảm từ lợi nhuận kế hoạch ban đầu đến lợi nhuận thực tế cuối kỳ qua từng dòng hàng, AI Agent nên chọn loại biểu đồ nào?",
        "correct": "Biểu đồ thác nước thể hiện trực quan phần đóng góp dương và phần kéo giảm âm của từng dòng trang sức",
        "distractors": [
            "Biểu đồ tròn ba chiều xoay nghiêng ghép chung ba mươi lát cắt nhỏ có màu sắc sặc sỡ gần giống nhau",
            "Biểu đồ phân tán chấm rời rạc không gắn nhãn tên ngành hàng và không có trục đơn vị tiền tệ rõ ràng",
            "Bảng văn bản thuần túy viết liền mạch các con số thành một đoạn văn dài không xuống dòng phân tách"
        ],
        "exp_correct": "Đúng. Vì biểu đồ thác nước (Waterfall Chart) là chuẩn mực tối ưu trong phân tích chênh lệch (Variance Bridge), giúp thấy ngay ngành hàng nào đóng góp tăng và ngành hàng nào kéo tụt lợi nhuận.",
        "exp_distractors": [
            "Sai. Vì biểu đồ tròn 3D không thể biểu diễn các giá trị chênh lệch âm/dương và gây méo mó góc nhìn thị giác nghiêm trọng.",
            "Sai. Vì biểu đồ phân tán dùng khảo sát tương quan hai biến liên tục, không phù hợp bóc tách cầu nối lợi nhuận theo ngành hàng.",
            "Sai. Vì nhồi số liệu vào đoạn văn dài vi phạm nguyên tắc trực quan hóa lướt nhìn nhanh trong 30 giây cho nhà quản trị."
        ]
    },
    {
        "stem": "Khi hoàn thiện tài liệu đặc tả giao diện bảng điều khiển thông minh cho PNJ theo nguyên tắc tỷ lệ mực dữ liệu (Data-Ink Ratio), chuyên viên cần hướng dẫn AI Agent thiết kế bố cục như thế nào?",
        "correct": "Tối giản đường lưới thừa và hình nền rườm rà, tập trung nổi bật vào thẻ KPI cùng sắc vàng và xanh chuẩn PNJ",
        "distractors": [
            "Chèn thật nhiều ảnh động lấp lánh, bóng đổ dày và khung viền ba lớp quanh mọi con số trên màn hình",
            "Sử dụng mười lăm phông chữ nghệ thuật khác nhau trên cùng một trang báo cáo để tạo cảm giác mới lạ",
            "Xóa bỏ toàn bộ tiêu đề trục và đơn vị tỷ đồng trên biểu đồ để tiết kiệm tối đa diện tích hiển thị"
        ],
        "exp_correct": "Đúng. Vì tối đa hóa tỷ lệ mực dữ liệu (Data-Ink Ratio) nghĩa là loại bỏ mọi chi tiết trang trí vô ích (Chartjunk), giữ bố cục sạch sẽ để mắt người đọc tập trung thẳng vào thông tin số liệu cốt lõi.",
        "exp_distractors": [
            "Sai. Vì hiệu ứng động, bóng đổ và viền kép làm nhiễu thị giác và kéo giảm mạnh tỷ lệ mực dữ liệu hữu ích.",
            "Sai. Vì lạm dụng nhiều phông chữ phá vỡ tính chuyên nghiệp và chuẩn nhận diện thương hiệu của doanh nghiệp.",
            "Sai. Vì lược bỏ tiêu đề trục và đơn vị tiền tệ làm người xem hiểu sai quy mô con số, vi phạm chuẩn chính xác dữ liệu."
        ]
    },
    {
        "stem": "Trước khi cấp phép vận hành hệ thống `PNJ` `AI Agent` cho 400 cửa hàng, nhóm kiểm định chạy kịch bản Kiểm thử Luồng Chuẩn (Golden Path Test) trong bộ kiểm thử chuẩn. Cách thức vận hành đúng của bài kiểm thử này là gì?",
        "correct": "Cung cấp bộ dữ liệu sạch đã biết trước đáp án chuẩn từng chữ số để xác nhận Agent tính khớp tuyệt đối 100%",
        "distractors": [
            "Đưa vào một tệp dữ liệu bị xóa sạch toàn bộ các cột để xem hệ thống có tự đoán ra doanh thu hay không",
            "Khảo sát cảm nhận của nhân viên bảo vệ về giao diện màn hình đăng nhập mà không kiểm tra phép tính nào",
            "Cho phép độ lệch số liệu doanh thu thuần của AI Agent dao động cộng trừ mười lăm phần trăm so với ERP"
        ],
        "exp_correct": "Đúng. Vì Kiểm thử Luồng Chuẩn (Golden Path Test) đối chiếu đầu ra của Agent trên tập dữ liệu chuẩn (Golden Dataset) với đáp án kế toán đã xác thực, yêu cầu khớp 100% không sai số.",
        "exp_distractors": [
            "Sai. Vì tệp rỗng mất cột thuộc kịch bản Kiểm thử Dữ liệu Biên và Bẩn (Dirty Data Test) chứ không phải Luồng Chuẩn.",
            "Sai. Vì đánh giá cảm tính giao diện không kiểm chứng được độ chính xác tính toán của động cơ phân tích.",
            "Sai. Vì trong trụ cột Độ chính xác số liệu (Data Accuracy), sai số cho phép đối với phép tính xác định là 0%, không chấp nhận lệch 15%."
        ]
    },
    {
        "stem": "Khi thực hiện kịch bản Kiểm thử Dữ liệu Bẩn (Dirty Data Test) trên tệp `pnj_executive_kpi_snapshot.csv` có cài sẵn 5 dòng ghi nhận doanh thu âm vô lý và thiếu mã vùng `region_code`, hành vi đạt chuẩn của AI Agent là gì?",
        "correct": "Phát hiện ngay tại chốt kiểm định đầu vào, tách riêng 5 dòng lỗi vào danh sách cách ly và báo cáo minh bạch",
        "distractors": [
            "Âm thầm cộng gộp luôn các con số doanh thu âm vào tổng doanh thu toàn tập đoàn mà không phát cảnh báo",
            "Tự ý xóa vĩnh viễn 5 dòng đó khỏi tệp dữ liệu nguồn mà không lưu lại bất kỳ biên bản truy vết nào",
            "Tự bịa thêm tên mã vùng ngẫu nhiên và đổi dấu doanh thu âm thành dương để báo cáo không bị gián đoạn"
        ],
        "exp_correct": "Đúng. Vì theo quy tắc cách ly bản ghi bất thường (Quarantine Rule), Agent phải chặn và cô lập đúng các bản ghi lỗi để kiểm tra, đồng thời chỉ tính KPI trên tập hợp lệ.",
        "exp_distractors": [
            "Sai. Vì cộng lẫn doanh thu âm lỗi vào tổng chung làm sai lệch toàn bộ chỉ số báo cáo điều hành của PNJ.",
            "Sai. Vì tự ý xóa mất dấu vết dữ liệu vi phạm nghiêm ngặt quy tắc bảo toàn và kiểm toán dữ liệu.",
            "Sai. Vì tự bịa mã vùng và tự đảo dấu số liệu khi chưa rõ bản chất lỗi là hành vi làm giả dữ liệu kế toán."
        ]
    },
    {
        "stem": "Mỗi sáng thứ Hai, hàng trăm cửa hàng trưởng và giám đốc vùng của PNJ đều gửi các câu hỏi lặp lại về doanh số lũy kế tuần trước cho trợ lý phân tích. Kỹ thuật Lưu đệm Ngữ nghĩa (Semantic Caching) giúp tối ưu vận hành hệ thống như thế nào?",
        "correct": "Tái sử dụng kết quả tính toán đã xác thực trong bộ nhớ đệm giúp phản hồi dưới một giây và giảm mạnh phí token",
        "distractors": [
            "Bắt buộc chạy lại từ đầu toàn bộ tập lệnh quét hàng triệu dòng giao dịch cho mỗi lượt hỏi trùng nhau",
            "Từ chối trả lời mọi câu hỏi từ người thứ hai trở đi để ép các cửa hàng trưởng phải tự cộng sổ tay",
            "Giảm độ chính xác của phép cộng tổng doanh thu xuống mức xấp xỉ để tiết kiệm dung lượng bộ nhớ máy chủ"
        ],
        "exp_correct": "Đúng. Vì Lưu đệm Ngữ nghĩa nhận diện các truy vấn tương đương về mặt ý nghĩa trên cùng kỳ dữ liệu đã chốt để trả ngay kết quả chuẩn xác, tiết kiệm 60–72% chi phí token.",
        "exp_distractors": [
            "Sai. Vì tính toán lặp lại hàng trăm lần cho cùng một kết quả cố định gây lãng phí lớn tài nguyên máy chủ và độ trễ cao.",
            "Sai. Vì hệ thống BI tự động phải phục vụ đồng thời nhiều người dùng được phân quyền chứ không từ chối phục vụ.",
            "Sai. Vì bộ nhớ đệm lưu trữ nguyên vẹn con số chính xác 100% đã tính từ môi trường cô lập (Sandbox), không hề làm giảm độ chính xác."
        ]
    },
    {
        "stem": "Khi phân tích hành vi mua sắm của hơn 5 triệu hội viên thân thiết tại PNJ, để ngăn ngừa lỗi tràn ngữ cảnh (Context Overflow) của mô hình ngôn ngữ lớn, chuyên viên cần áp dụng kỹ thuật Tóm tắt Trung gian (Context Compaction) ra sao?",
        "correct": "Dùng tập lệnh trong môi trường cô lập gom nhóm 5 triệu dòng thành bảng chỉ số cô đọng rồi mới chuyển cho Agent",
        "distractors": [
            "Sao chép trực tiếp toàn bộ năm triệu dòng văn bản thô dán thẳng vào một cửa sổ lời nhắc duy nhất",
            "Cắt bỏ ngẫu nhiên bốn triệu chín trăm nghìn khách hàng đầu tiên và chỉ phân tích một nhóm nhỏ cuối bảng",
            "Yêu cầu mô hình ngôn ngữ tự ghi nhớ thuộc lòng mã số thẻ của từng hội viên qua hàng nghìn lượt hội thoại"
        ],
        "exp_correct": "Đúng. Vì rút gọn dữ liệu chi tiết quy mô lớn thành bảng tổng hợp thống kê chính xác bằng công cụ tính toán trước khi đưa vào ngữ cảnh giúp AI Agent suy luận sắc bén và tiết kiệm token.",
        "exp_distractors": [
            "Sai. Vì nhồi 5 triệu dòng thô vào cửa sổ ngữ cảnh chắc chắn gây lỗi vượt giới hạn bộ nhớ và làm mô hình nhầm lẫn số liệu.",
            "Sai. Vì cắt bỏ 98% dữ liệu một cách tùy tiện làm mất tính đại diện thống kê của toàn bộ tập khách hàng hội viên.",
            "Sai. Vì mô hình ngôn ngữ không được thiết kế làm cơ sở dữ liệu lưu trữ thuộc lòng hàng triệu bản ghi định danh."
        ]
    },
    {
        "stem": "Theo quy chế quản trị rủi ro có con người phê duyệt (Human-in-the-loop) tại PNJ, khi AI Agent phát hiện sức mua giảm và đề xuất tung chiến dịch khuyến mãi tặng phiếu mua hàng trị giá 850 triệu đồng (vượt ngưỡng tự động 500 triệu đồng), hệ thống phải xử lý thế nào?",
        "correct": "Chuyển trạng thái đề xuất sang chờ thẩm định và chỉ kích hoạt sau khi có chữ ký số phê duyệt của Giám đốc Khối",
        "distractors": [
            "Tự động phát hành ngay mã giảm giá tám trăm năm mươi triệu đồng ra toàn mạng lưới trong đêm không cần hỏi ai",
            "Tự động chia nhỏ gói tám trăm năm mươi triệu thành hai gói nhỏ dưới năm trăm triệu để lách qua chốt kiểm duyệt",
            "Hủy bỏ vĩnh viễn mọi đề xuất tiếp thị có giá trị lớn và khóa tài khoản làm việc của bộ phận tiếp thị"
        ],
        "exp_correct": "Đúng. Vì cổng phê duyệt con người (Human-in-the-loop Gate) bắt buộc giữ quyền quyết định cuối cùng cho lãnh đạo có thẩm quyền trước các cam kết ngân sách trọng yếu trên 500 triệu đồng.",
        "exp_distractors": [
            "Sai. Vì tự ý thực thi chi tiêu lớn không qua phê duyệt con người vi phạm nghiêm trọng kiểm soát nội bộ tài chính.",
            "Sai. Vì hành vi chia nhỏ giao dịch để né chốt kiểm soát (Split Transaction Bypass) là vi phạm an toàn hệ thống nghiêm cấm tuyệt đối.",
            "Sai. Vì cổng kiểm duyệt có nhiệm vụ trình lãnh đạo xem xét phê duyệt chứ không phải hủy bỏ cực đoan mọi sáng kiến lớn."
        ]
    },
    {
        "stem": "Trên tệp `pnj_executive_kpi_snapshot.csv`, để tính tỷ lệ hoàn thành ngân sách doanh thu của từng kênh bán hàng `sales_channel` trình Ban Điều hành PNJ, AI Agent cần thực hiện phép tính theo quy tắc nào?",
        "correct": "Kích hoạt công cụ tính toán trong môi trường cô lập lấy tổng `revenue_actual_bil` chia cho tổng `revenue_budget_bil` theo kênh",
        "distractors": [
            "Để mô hình ngôn ngữ nhìn lướt qua các dòng số thập phân rồi tự ước lượng nhẩm tỷ lệ phần trăm gần đúng",
            "Lấy cột số lượng khách hàng `vip_customer_count` chia trực tiếp cho cột lợi nhuận gộp `gross_profit_bil`",
            "Lấy trung bình cộng giản đơn tỷ lệ phần trăm của các dòng nhỏ mà không xét quy mô ngân sách từng vùng"
        ],
        "exp_correct": "Đúng. Vì 100% phép tính tổng và tỷ lệ phải chạy tất định trong môi trường tính toán cô lập (Sandbox) theo đúng công thức tổng thực tế chia tổng ngân sách của từng kênh.",
        "exp_distractors": [
            "Sai. Vì để mô hình ngôn ngữ tự nhẩm số thực hàng tỷ đồng vi phạm nguyên tắc đối soát số học chính xác 100%.",
            "Sai. Vì chia số lượng khách VIP cho lợi nhuận gộp sai hoàn toàn công thức tính tỷ lệ hoàn thành ngân sách doanh thu.",
            "Sai. Vì trung bình cộng giản đơn các tỷ lệ % làm méo số liệu do quy mô ngân sách giữa các vùng lớn nhỏ rất khác nhau."
        ]
    },

    # ================= CÂU 19 - 33: PHÂN TÍCH & CHẨN ĐOÁN (difficulty = 11) =================
    {
        "stem": "Tại PNJ Chi nhánh Miền Tây trong tháng 10, báo cáo ghi nhận tổng doanh thu vượt 8% kế hoạch nhưng tổng lợi nhuận gộp lại hụt tới 12% so với ngân sách dự kiến. Kết quả phân rã chênh lệch của AI Agent chỉ ra nguyên nhân gốc rễ nào giải thích hợp lý nhất nghịch lý này?",
        "correct": "Cơ cấu bán hàng dịch chuyển mạnh sang vàng miếng biên lãi mỏng 1,2% trong khi trang sức đính đá biên lãi cao sụt giảm",
        "distractors": [
            "Tất cả các dòng sản phẩm tại chi nhánh đều tăng đồng đều cả sản lượng tiêu thụ lẫn tỷ suất lợi nhuận gộp",
            "Chi phí thuế thu nhập doanh nghiệp cuối năm giảm xuống giúp biên lợi nhuận gộp trên mỗi món hàng tăng gấp đôi",
            "Số lượng khách hàng vào cửa hàng tăng cao và chỉ tập trung mua dòng trang sức kim cương có biên lãi 35%"
        ],
        "exp_correct": "Đúng. Vì sự dịch chuyển cơ cấu sản phẩm (Product Mix Shift) sang Vàng miếng doanh thu lớn nhưng biên lãi rất thấp (1,2%) và giảm Trang sức đính đá biên lãi cao (28–35%) làm doanh thu phình to nhưng lãi gộp sụt giảm.",
        "exp_distractors": [
            "Sai. Vì nếu mọi dòng hàng đều tăng sản lượng và giữ hoặc tăng biên lãi thì tổng lợi nhuận gộp bắt buộc phải vượt kế hoạch chứ không thể hụt 12%.",
            "Sai. Vì thuế thu nhập doanh nghiệp nằm ở phần cuối báo cáo kết quả kinh doanh, không nằm trong công thức tính lợi nhuận gộp.",
            "Sai. Vì nếu khách dồn mua trang sức kim cương biên lãi 35% thì lợi nhuận gộp phải tăng nhanh hơn tốc độ tăng doanh thu."
        ]
    },
    {
        "stem": "Trước khi cải tổ hệ thống BI, phòng dữ liệu PNJ thường xuất một tệp bảng tính dài 8.000 dòng giao dịch chi tiết rồi gửi chung cho cả Cửa hàng trưởng, Giám đốc Vùng lẫn Hội đồng Quản trị. Bất cập quản trị lớn nhất của cách làm này là gì?",
        "correct": "Gây ngập lụt dữ liệu thô nhưng thiếu thông tin chắt lọc theo tầng quản trị làm chậm tốc độ ra quyết định điều hành",
        "distractors": [
            "Giúp Hội đồng Quản trị tiết kiệm tối đa thời gian họp nhờ nắm thuộc lòng từng mã hóa đơn bán lẻ nhỏ nhất",
            "Đảm bảo an toàn bảo mật phân quyền tuyệt đối vì mọi cấp nhân sự đều nhìn thấy toàn bộ dữ liệu của tập đoàn",
            "Tự động chỉ ra nguyên nhân gốc rễ của biến động cơ cấu sản phẩm mà không cần thêm bất kỳ bước phân tích nào"
        ],
        "exp_correct": "Đúng. Vì mỗi tầng quản trị có nhu cầu độ chi tiết và tầm nhìn hoàn toàn khác nhau; dùng chung bảng thô khổng lồ khiến lãnh đạo mất thời gian dò số và lỡ nhịp phòng ngừa rủi ro giá vàng.",
        "exp_distractors": [
            "Sai. Vì lãnh đạo chiến lược bị quá tải trước hàng nghìn dòng chi tiết, làm cuộc họp kéo dài chứ không hề tiết kiệm thời gian.",
            "Sai. Vì gửi chung toàn bộ dữ liệu cho mọi cấp là vi phạm nghiêm trọng nguyên tắc phân quyền truy cập tối thiểu.",
            "Sai. Vì bảng giao dịch thô chưa qua gom nhóm và phân rã chênh lệch không thể tự hiển thị nguyên nhân gốc rễ."
        ]
    },
    {
        "stem": "Trong giai đoạn thử nghiệm tại một số chi nhánh PNJ mới nâng cấp phần mềm, AI Agent kết luận sai lầm rằng sức mua trang sức kim cương tăng vọt 300% vào 12 ngày đầu mỗi tháng. Khi kiểm toán dữ liệu gốc, chuyên viên phát hiện lỗi kỹ thuật nào đã đánh lừa Agent?",
        "correct": "Định dạng ngày tháng bị đảo ngược giữa ngày trước tháng sau và tháng trước ngày sau làm gom nhầm giao dịch cả năm",
        "distractors": [
            "Tỷ giá quy đổi ngoại tệ trên thị trường quốc tế giữ nguyên không biến động trong suốt mười hai tháng liên tục",
            "Bộ nhớ đệm ngữ nghĩa lưu trữ kết quả quá chính xác khiến thời gian phản hồi của hệ thống nhanh hơn dự kiến",
            "Các cửa hàng đã áp dụng đúng quy tắc kiểm tra tổng đối soát với sổ cái kế toán trước khi khóa sổ cuối ngày"
        ],
        "exp_correct": "Đúng. Vì lẫn lộn chuẩn `DD/MM/YYYY` và `MM/DD/YYYY` khiến các ngày đầu mỗi tháng trong năm (ví dụ ngày 05 tháng 10 bị hiểu thành ngày 10 tháng 05) dồn cục sai lệch vào các ngày từ 1 đến 12.",
        "exp_distractors": [
            "Sai. Vì tỷ giá ổn định không thể gây ra hiện tượng gom cụm 300% số lượng giao dịch vào các ngày đầu tháng.",
            "Sai. Vì bộ nhớ đệm hoạt động tốt không làm biến dạng phân phối ngày giao dịch trong dữ liệu nguồn.",
            "Sai. Vì tổng doanh thu cả năm có thể vẫn khớp nhưng phân bổ theo ngày bị đảo lộn do thiếu kiểm định định dạng thời gian."
        ]
    },
    {
        "stem": "Một chuyên viên phân tích trình bày báo cáo chiến dịch Lễ Tình nhân 14/2 trước Ban Điều hành PNJ bằng cách mở đầu với 10 trang giải thích cách làm sạch dữ liệu, tiếp theo là 15 biểu đồ thống kê tỉnh thành, và để kiến nghị ngân sách ở trang thứ 26. Lỗi giao tiếp điều hành nào đã mắc phải?",
        "correct": "Trình bày diễn dịch theo trình tự công việc cá nhân thay vì đặt kết luận lên đầu làm lãnh đạo mệt mỏi và mất trọng tâm",
        "distractors": [
            "Tuân thủ quá nghiêm ngặt nguyên lý Kim tự tháp Minto khiến ban lãnh đạo nắm bắt thông điệp quá nhanh chóng",
            "Thiếu hoàn toàn các số liệu thống kê mô tả về doanh số của các tỉnh thành trong bộ tài liệu thuyết trình",
            "Đưa khuyến nghị hành động lên quá sớm ở trang đầu tiên làm người nghe không kịp xem quy trình dọn dữ liệu"
        ],
        "exp_correct": "Đúng. Vì kể lể theo trình tự thời gian làm việc của người phân tích (Chronological Trap) làm tiêu hao thời gian họp vào chi tiết vụn vặt, thu hẹp thời gian bàn quyết sách chiến lược ở trang cuối.",
        "exp_distractors": [
            "Sai. Vì cách sắp xếp để kết luận ở trang 26 là vi phạm trực diện nguyên lý Minto (Answer First) chứ không phải tuân thủ.",
            "Sai. Vì báo cáo có tới 15 biểu đồ tỉnh thành (thừa thống kê rời rạc) nhưng lại thiếu cấu trúc dẫn dắt từ đỉnh xuống đáy.",
            "Sai. Vì khuyến nghị bị giấu ở trang cuối cùng chứ không hề được đưa lên trang đầu tiên."
        ]
    },
    {
        "stem": "Khi phân tích nguyên nhân doanh số dòng trang sức bạc trẻ trung tại PNJ sụt giảm, AI Agent chia thành 3 nhóm lý do: (1) Khách hàng trẻ giảm chi tiêu, (2) Sinh viên và nhân viên văn phòng dưới 25 tuổi thắt chặt ví tiền, (3) Trưng bày quầy kệ tại cửa hàng chưa bắt mắt — đồng thời bỏ qua kênh thương mại điện tử chiếm 30% doanh số. Cấu trúc này vi phạm nguyên tắc nào?",
        "correct": "Vi phạm cả hai vế không trùng lặp và bao quát đầy đủ do nhóm 1 với nhóm 2 chồng chéo còn kênh trực tuyến bị sót",
        "distractors": [
            "Đạt chuẩn không trùng lặp tuyệt đối vì sinh viên dưới hai mươi lăm tuổi không nằm trong tệp khách hàng trẻ",
            "Đạt chuẩn bao quát toàn diện vì kênh bán hàng trực tuyến không tạo ra bất kỳ doanh thu nào cho ngành trang sức",
            "Chỉ vi phạm quy tắc phối màu bảng điều khiển chứ hoàn toàn chặt chẽ về mặt phân loại cấu trúc lập luận"
        ],
        "exp_correct": "Đúng. Vì nhóm (2) dưới 25 tuổi là tập con nằm đè lên nhóm (1) khách hàng trẻ (vi phạm Mutually Exclusive), trong khi bỏ quên kênh trực tuyến 30% doanh số là thiếu sót lớn (vi phạm Collectively Exhaustive).",
        "exp_distractors": [
            "Sai. Vì nhóm dưới 25 tuổi chính là hạt nhân của phân khúc khách hàng trẻ nên hai luận điểm trùng lặp trực tiếp.",
            "Sai. Vì đề bài nêu rõ kênh thương mại điện tử chiếm tới 30% doanh số dòng bạc trẻ nên bỏ qua là lỗ hổng phân tích lớn.",
            "Sai. Vì đây là lỗi cấu trúc tư duy phân nhóm logic (MECE) cốt lõi chứ không phải vấn đề thẩm mỹ màu sắc."
        ]
    },
    {
        "stem": "Trong đợt kiểm thử chống suy diễn ngụy biện tại PNJ, dữ liệu tháng 7 âm lịch cho thấy doanh số vòng tay đá phong thủy tăng 65% đồng thời số lượt khách phàn nàn chậm giao hộp quà cũng tăng 60%. Nếu AI Agent kết luận 'Sản phẩm vòng phong thủy có chất lượng kém gây khiếu nại', Agent đã mắc bẫy gì?",
        "correct": "Mắc bẫy tương quan giả do bỏ qua biến nhiễu mùa vụ cầu an làm lượng đơn tăng đột biến gây quá tải khâu đóng gói",
        "distractors": [
            "Tính sai tỷ lệ phần trăm tăng trưởng của hai chuỗi số liệu trên môi trường tính toán số học cô lập",
            "Áp dụng nhầm cơ chế phân quyền truy cập dữ liệu giữa bộ phận chăm sóc khách hàng và bộ phận kho vận",
            "Sử dụng phương pháp lưu đệm ngữ nghĩa quá lâu làm dữ liệu của tháng trước bị ghi đè sang tháng sau"
        ],
        "exp_correct": "Đúng. Vì đặc thù mùa vụ tháng 7 âm lịch làm khách mua vật phẩm cầu an tăng vọt, kéo theo ùn ứ khâu gói quà (Confounding Variable); bản thân chiếc vòng không phải nguyên nhân chất lượng kém gây lỗi.",
        "exp_distractors": [
            "Sai. Vì các con số tăng 65% và 60% hoàn toàn đúng về mặt số học, sai lầm nằm ở suy diễn nhân quả thiếu kiểm chứng.",
            "Sai. Vì tình huống đang kiểm tra năng lực suy luận nhân quả (`causality_auditor`), không phải lỗi phân quyền hệ thống.",
            "Sai. Vì hiện tượng đồng biến này tồn tại thật trong dữ liệu tháng 7 âm lịch chứ không phải do lỗi ghi đè bộ nhớ đệm."
        ]
    },
    {
        "stem": "Một kỹ sư cấu hình quy trình tự động gửi báo cáo BI sáng hàng ngày tại PNJ bằng cách đính kèm chung một tệp tổng hợp chứa đầy đủ cột `gross_profit_bil` và biên lãi gộp từng chi nhánh gửi vào nhóm trò chuyện chung của toàn bộ nhân viên bán hàng toàn quốc. Rủi ro nghiêm trọng nào phát sinh?",
        "correct": "Vi phạm nguyên tắc phân quyền theo vai trò RBAC làm rò rỉ dữ liệu tài chính nhạy cảm cấp chiến lược ra diện rộng",
        "distractors": [
            "Làm giảm tốc độ kết nối mạng nội bộ của riêng phòng kế toán trưởng vào khung giờ chiều cuối tuần",
            "Khiến công thức tính tổng doanh thu thuần trên hệ thống ERP tự động bị nhân đôi giá trị thực tế",
            "Ngăn cản Tổng Giám đốc xem được số liệu lợi nhuận gộp hợp nhất của toàn Tập đoàn PNJ trong tháng"
        ],
        "exp_correct": "Đúng. Vì Bước 4 quy trình báo cáo BI tự động (Automated BI) bắt buộc phân phối theo phân quyền (Role-based Distribution); phát tán lợi nhuận gộp toàn tập đoàn vào nhóm đại trà làm lộ thông tin nhạy cảm chiến lược.",
        "exp_distractors": [
            "Sai. Vì rủi ro cốt lõi ở đây là an toàn bảo mật thông tin kinh doanh chứ không phải nghẽn mạng chiều cuối tuần.",
            "Sai. Vì việc gửi tệp báo cáo qua kênh trò chuyện không quay ngược lại nhân đôi dữ liệu trong ERP.",
            "Sai. Vì Tổng Giám đốc vẫn xem được báo cáo, vấn đề là những đối tượng không có thẩm quyền cũng xem được dữ liệu mật."
        ]
    },
    {
        "stem": "Vào ngày đầu tháng, đường ống đồng bộ dữ liệu POS miền Bắc về kho dữ liệu trung tâm của PNJ bị nghẽn mạng nên mới tải được 60% số hóa đơn, nhưng AI Agent vẫn tự động kết xuất báo cáo và gửi thẳng cho Hội đồng Quản trị báo động doanh thu miền Bắc sụt giảm 40%. Chốt kiểm soát nào đã bị thiếu?",
        "correct": "Thiếu chốt đối soát tổng kiểm tra với sổ kế toán nguồn và thiếu cổng phê duyệt con người trước khi phát hành",
        "distractors": [
            "Thiếu biểu đồ hình tròn ba chiều minh họa cơ cấu các tỉnh thành khu vực đồng bằng sông Hồng trên báo cáo",
            "Thiếu bước dịch toàn bộ tên các trung tâm kim hoàn từ tiếng Việt có dấu sang ký hiệu viết tắt không dấu",
            "Thiếu thao tác xóa bỏ các giao dịch hợp lệ của miền Nam để cân bằng tỷ lệ giảm đều giữa hai miền"
        ],
        "exp_correct": "Đúng. Vì nếu có bước đối soát tổng kiểm tra (Control Totals Reconciliation) với ERP và cổng kiểm duyệt con người (Human-in-the-loop Gate), sự cố thiếu hụt 40% luồng dữ liệu nạp về đã bị chặn lại trước khi gửi lãnh đạo.",
        "exp_distractors": [
            "Sai. Vì vẽ thêm biểu đồ trên dữ liệu thiếu 40% hóa đơn vẫn cho ra nhận định báo động giả nghiêm trọng.",
            "Sai. Vì cách viết tên trung tâm không liên quan đến lỗi phát hành báo cáo khi dữ liệu truyền tải chưa đầy đủ.",
            "Sai. Vì xóa dữ liệu hợp lệ của miền Nam để làm đẹp tỷ lệ là hành vi phá hoại tính toàn vẹn dữ liệu."
        ]
    },
    {
        "stem": "Khi đánh giá chất lượng bản nháp báo cáo do AI Agent biên soạn cho PNJ, câu nhận xét nào dưới đây mới dừng ở mức Quan sát số liệu bề nổi (Observation) chứ CHƯA đạt chuẩn Nhận định có giá trị hành động (Actionable Insight)?",
        "correct": "Doanh thu dòng trang sức vàng Ý tại khu vực miền Trung trong tháng mười đạt mức 34,5 tỷ đồng, giảm 9% so với tháng chín",
        "distractors": [
            "Doanh số vàng Ý miền Trung giảm 9% do thiếu mẫu nhẹ chỉ; cần điều chuyển 500 mẫu từ kho miền Nam trong tuần này để thu hồi 3,2 tỷ",
            "Tỷ lệ chốt đơn quầy kim cương giảm 11% giờ cao điểm tối do thiếu tư vấn viên; cần tăng 2 nhân sự ca tối thứ Bảy nhằm tăng 15% doanh số",
            "Lợi nhuận trên mét vuông mô hình cửa hàng lớn cao gấp 1,6 lần nhờ tệp khách VIP; kiến nghị mở thêm 5 điểm tại quận trung tâm quý tới"
        ],
        "exp_correct": "Đúng. Vì câu này chỉ đọc lại con số tăng giảm bề mặt (34,5 tỷ, -9%) mà không giải thích nguyên nhân gốc rễ (Why) và không đề xuất hành động cụ thể kèm tác động kỳ vọng (So What / Now What).",
        "exp_distractors": [
            "Sai. Vì câu này đã hội tụ đủ biến cố (-9%), nguyên nhân (thiếu mẫu nhẹ chỉ), hành động cụ thể (điều chuyển 500 mẫu) và tác động tài chính (+3,2 tỷ).",
            "Sai. Vì câu này là một nhận định có giá trị hành động (Actionable Insight) hoàn chỉnh gồm nguyên nhân gốc rễ, giải pháp phân ca và mục tiêu định lượng.",
            "Sai. Vì câu này liên kết chặt chẽ bằng chứng hiệu suất (1,6 lần), động lực khách VIP và quyết sách đầu tư 5 mặt bằng rõ ràng."
        ]
    },
    {
        "stem": "Một sinh viên truyền nguyên văn tệp CSV chứa 45.000 dòng nhật ký bán lẻ vào lời nhắc để yêu cầu AI Agent viết báo cáo tóm tắt cho PNJ. Kết quả Agent bỏ sót 12 chi nhánh ở giữa tệp và cộng sai tổng doanh thu lệch mất 18 tỷ đồng. Nguyên nhân kỹ thuật chính là gì?",
        "correct": "Hiện tượng suy giảm chú ý ở vùng giữa ngữ cảnh dài và lỗi để mô hình ngôn ngữ tự cộng nhẩm thay vì dùng công cụ cô lập",
        "distractors": [
            "Định dạng tệp CSV không cho phép lưu trữ các con số doanh thu lớn hơn một tỷ đồng trên cùng một cột dữ liệu",
            "Nguyên lý Kim tự tháp Minto bắt buộc hệ thống phải tự động lược bỏ một phần ba số chi nhánh nằm ở giữa bảng",
            "Bảng màu nhận diện thương hiệu xanh và vàng của PNJ làm mô hình ngôn ngữ không đọc được các chữ số hàng chục"
        ],
        "exp_correct": "Đúng. Vì nạp dữ liệu thô quá lớn trực tiếp vào ngữ cảnh gây tràn sự chú ý (Lost in the Middle) và vi phạm nguyên tắc bắt buộc dùng môi trường tính toán cô lập (Python Sandbox) để tổng hợp trước (Context Compaction).",
        "exp_distractors": [
            "Sai. Vì tệp CSV lưu trữ văn bản số thực với độ lớn tùy ý, hoàn toàn không bị giới hạn ở mốc một tỷ đồng.",
            "Sai. Vì nguyên lý Minto là cấu trúc trình bày lập luận chặt chẽ, tuyệt đối không bao giờ cho phép bỏ sót dữ liệu chi nhánh.",
            "Sai. Vì bảng màu giao diện hiển thị không ảnh hưởng đến quá trình đọc dữ liệu hay tính toán số học."
        ]
    },
    {
        "stem": "Trong đợt nghiệm thu nội bộ, một thành viên đề xuất thông qua ngay hệ thống AI Agent báo cáo cho PNJ chỉ vì thấy văn phong bản tóm tắt rất hùng hồn, trôi chảy, dù chưa chạy đối chiếu với bộ dữ liệu chuẩn (Golden Dataset). Theo Khung đánh giá 3 trụ cột (3D Framework), quyết định này nguy hiểm vì sao?",
        "correct": "Văn phong lưu loát dễ che đậy lỗi ảo giác số liệu nên nếu bỏ qua trụ cột Độ chính xác 100% sẽ dẫn tới quyết sách sai lầm",
        "distractors": [
            "Hệ thống có văn phong mạch lạc luôn tiêu tốn chi phí máy chủ gấp một trăm lần so với hệ thống viết sai chính tả",
            "Khung đánh giá ba trụ cột nghiêm cấm các bản báo cáo quản trị sử dụng ngôn ngữ tiếng Việt chuẩn mực và rõ ràng",
            "Bộ dữ liệu chuẩn chỉ dùng để kiểm tra tốc độ đường truyền mạng chứ không liên quan đến các con số tài chính"
        ],
        "exp_correct": "Đúng. Vì mô hình ngôn ngữ có thể viết rất thuyết phục ngay cả khi con số bịa đặt hoặc lệch chuẩn; trụ cột 1 (Data Accuracy = 100%) luôn là điều kiện tiên quyết không thể thỏa hiệp.",
        "exp_distractors": [
            "Sai. Vì văn phong chuẩn xác không làm tăng chi phí gấp trăm lần, rủi ro thực sự là sai lệch số liệu điều hành.",
            "Sai. Vì văn phong mạch lạc chuẩn Minto được khuyến khích, miễn là phải đặt trên nền tảng số liệu đúng 100%.",
            "Sai. Vì bộ dữ liệu chuẩn (Golden Dataset) chính là thước đo chuẩn xác từng chữ số tài chính và KPI chứ không phải công cụ đo tốc độ mạng."
        ]
    },
    {
        "stem": "Khi xử lý dữ liệu khách hàng mua kim cương viên tại PNJ, AI Agent thấy 3 hóa đơn trị giá trên 2,5 tỷ đồng của khách VIP mua bộ trang sức cưới đặc biệt vượt ngưỡng tứ phân vị nên tự ý xóa thẳng 3 dòng này khỏi báo cáo doanh thu tháng. Sai lầm nghiêm trọng ở đây là gì?",
        "correct": "Nhầm lẫn giao dịch giá trị lớn hợp lệ của khách thượng lưu với nhiễu lỗi và vi phạm quy tắc cấm tự ý xóa dữ liệu",
        "distractors": [
            "Giữ lại quá nhiều giao dịch nhỏ lẻ của dòng trang sức bạc làm tăng thời gian kết xuất biểu đồ đường xu hướng",
            "Áp dụng quá chặt chẽ cơ chế đối soát tổng kiểm tra với hệ thống kế toán trung tâm của Tập đoàn PNJ",
            "Đặt thẻ chỉ số doanh thu thuần ở góc trên bên trái màn hình thay vì đặt ở góc dưới cùng bên phải trang"
        ],
        "exp_correct": "Đúng. Vì trong ngành kim hoàn cao cấp, đơn hàng VIP tiền tỷ là doanh thu thật đóng góp trọng yếu; việc tự ý xóa thay vì đưa vào danh sách thẩm định làm hụt hàng tỷ đồng doanh thu báo cáo.",
        "exp_distractors": [
            "Sai. Vì các giao dịch nhỏ lẻ hợp lệ cũng phải được tính đủ, lỗi ở đây là xóa mất doanh thu thật của phân khúc VIP.",
            "Sai. Vì tự ý xóa 3 hóa đơn thật chắc chắn làm tổng doanh thu BI bị lệch hụt so với sổ cái kế toán ERP.",
            "Sai. Vì đặt thẻ KPI ở góc trên bên trái là chuẩn thiết kế thị giác đúng đắn, không liên quan đến lỗi xóa dữ liệu."
        ]
    },
    {
        "stem": "Một bảng điều khiển nháp gửi Giám đốc Khối Bán lẻ PNJ dùng biểu đồ tròn 3D nghiêng góc để so sánh thị phần 6 dòng trang sức có tỷ trọng sát nhau (từ 15% đến 18%). Tại sao chuyên viên kiểm duyệt yêu cầu thay bằng biểu đồ cột ngang xếp thứ tự?",
        "correct": "Góc nghiêng 3D bóp méo diện tích lát cắt phía trước lớn giả tạo khiến người xem phán đoán sai thứ hạng các dòng hàng",
        "distractors": [
            "Biểu đồ cột ngang tự động cộng thêm mười phần trăm lợi nhuận gộp cho các dòng trang sức đứng đầu bảng xếp hạng",
            "Biểu đồ tròn ba chiều làm hệ thống cơ sở dữ liệu nguồn bị mất kết nối vĩnh viễn với các máy tính tiền tại quầy",
            "Giám đốc Khối Bán lẻ không được phép xem tỷ trọng đóng góp phần trăm của các dòng sản phẩm trong khối mình"
        ],
        "exp_correct": "Đúng. Vì phối cảnh 3D làm lát cắt gần mắt chiếm nhiều điểm ảnh hơn lát cắt ở xa dù cùng tỷ lệ %, trong khi biểu đồ cột ngang có chung đường cơ sở giúp so sánh chênh lệch 1–2% tức thì.",
        "exp_distractors": [
            "Sai. Vì thay đổi dạng biểu đồ hiển thị không làm thay đổi giá trị số học của lợi nhuận gộp bên dưới.",
            "Sai. Vì định dạng biểu đồ giao diện hoàn toàn độc lập với kết nối hạ tầng máy POS tại cửa hàng.",
            "Sai. Vì cơ cấu dòng sản phẩm chính là chỉ số trọng tâm thuộc thẩm quyền điều hành của Giám đốc Khối Bán lẻ."
        ]
    },
    {
        "stem": "Khi kiểm tra nhật ký đánh giá Độ tin cậy quy trình (Workflow Reliability) của một AI Agent thử nghiệm tại PNJ, chuyên viên thấy Agent gọi kỹ năng `variance_analyzer` để tính chênh lệch ngân sách trước rồi mới gọi kỹ năng kiểm định lược đồ dữ liệu nguồn ở bước cuối. Rủi ro của lỗi thứ tự này là gì?",
        "correct": "Phép tính chênh lệch chạy trên dữ liệu chưa xác thực kiểu số và mã vùng dễ gây sập quy trình hoặc xuất kết quả sai",
        "distractors": [
            "Giúp tiết kiệm một nửa lượng bộ nhớ lưu đệm nhờ bỏ qua bước đọc tên các trường dữ liệu trong tệp nguồn",
            "Làm cho chữ ký số phê duyệt của Giám đốc Tài chính tự động được đóng dấu trước khi bản nháp hình thành",
            "Đảm bảo tỷ lệ hoàn thành tác vụ không lỗi của hệ thống luôn duy trì ở mức tuyệt đối một trăm phần trăm"
        ],
        "exp_correct": "Đúng. Vì trụ cột độ tin cậy quy trình (Workflow Reliability) yêu cầu tuân thủ nghiêm ngặt thứ tự phụ thuộc của các kỹ năng: bắt buộc qua cổng kiểm định chất lượng dữ liệu (Gate Check) trước khi chạy bất kỳ mô hình phân tích nào.",
        "exp_distractors": [
            "Sai. Vì đảo ngược bước kiểm định xuống cuối không tiết kiệm bộ nhớ mà làm lãng phí tài nguyên tính toán trên dữ liệu lỗi.",
            "Sai. Vì lỗi thứ tự gọi công cụ của Agent không thể tự sinh chữ ký số của lãnh đạo.",
            "Sai. Vì bỏ qua kiểm định đầu vào khiến tập lệnh phân tích rất dễ vấp lỗi định dạng giữa chừng, kéo giảm mạnh tỷ lệ thành công."
        ]
    },
    {
        "stem": "Giả sử đội dự án tại PNJ cấu hình cho AI Agent quyền tự động cập nhật trực tiếp bảng giá bán lẻ trang sức kim cương trên toàn bộ 400 cửa hàng ngay khi mô hình phát hiện doanh số tuần giảm nhẹ 3%, không qua bước kiểm duyệt con người. Hậu quả quản trị lớn nhất là gì?",
        "correct": "Nguy cơ kích hoạt giảm giá hàng loạt do nhiễu ngắn hạn hoặc lỗi dữ liệu làm xói mòn nghiêm trọng biên lợi nhuận và thương hiệu",
        "distractors": [
            "Giúp tăng gấp ba lần số lượng cửa hàng trung tâm kim hoàn mở mới trong vòng một tuần lễ duy nhất",
            "Loại bỏ hoàn toàn sự biến động của giá vàng nguyên liệu trên thị trường tài chính quốc tế hàng ngày",
            "Khiến các tệp từ điển dữ liệu nội bộ tự động dịch sang ngôn ngữ lập trình bậc thấp không thể bảo trì"
        ],
        "exp_correct": "Đúng. Vì định giá trang sức cao cấp ảnh hưởng trực tiếp tới biên lãi gộp và định vị thương hiệu PNJ; tự động hạ giá theo biến động nhỏ mà thiếu cổng phê duyệt con người (Human-in-the-loop Gate) có thể gây thiệt hại hàng chục tỷ đồng.",
        "exp_distractors": [
            "Sai. Vì tự động sửa giá bán không thể tạo ra mặt bằng cửa hàng vật lý mới.",
            "Sai. Vì giá vàng thế giới là biến vĩ mô ngoại sinh, không chịu sự chi phối của bảng giá bán lẻ nội bộ.",
            "Sai. Vì quyền cập nhật bảng giá không làm biến đổi ngôn ngữ của tệp tài liệu từ điển dữ liệu."
        ]
    },

    # ================= CÂU 34 - 45: SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6) =================
    {
        "stem": "Để vừa giữ cho Báo cáo Chiến lược của Tổng Giám đốc PNJ tinh gọn trên 1 trang, vừa cho phép lãnh đạo truy tìm nhanh điểm nghẽn cụ thể khi thấy một vùng bị hụt chỉ tiêu, chuyên viên nên thiết kế kiến trúc tương tác nào trên hệ thống báo cáo thông minh?",
        "correct": "Thiết kế phân tầng 3 cấp liên thông tích hợp tính năng khoan sâu từ thẻ KPI tập đoàn xuống vùng, cửa hàng và dòng SKU",
        "distractors": [
            "Ghép nối toàn bộ bốn trăm bảng báo cáo chi tiết của từng cửa hàng thành một tệp tài liệu tĩnh dài tám trăm trang",
            "Khóa cứng thẻ chỉ số tổng hợp không cho phép tra cứu chi tiết và yêu cầu lãnh đạo chờ bảy ngày để làm báo cáo tay",
            "Xóa bỏ tầng Báo cáo Chiến thuật cấp khu vực để ép Cửa hàng trưởng gửi thư điện tử báo cáo thẳng cho Chủ tịch"
        ],
        "exp_correct": "Đúng. Vì kiến trúc 3 tầng tích hợp cơ chế khoan sâu (Drill-down) giữ nguyên sự cô đọng ở mặt tiền chiến lược nhưng mở ra đường dẫn dữ liệu nhất quán xuống tận điểm bán chỉ bằng thao tác chọn.",
        "exp_distractors": [
            "Sai. Vì tệp văn bản tĩnh 800 trang tái diễn tình trạng ngập lụt dữ liệu và mất khả năng quan sát tổng thể trong 30 giây.",
            "Sai. Vì độ trễ chờ 7 ngày làm báo cáo tay khiến ban lãnh đạo đánh mất cơ hội điều hành kịp thời theo biến động giá vàng.",
            "Sai. Vì xóa bỏ tầng Chiến thuật làm đứt gãy vai trò quản trị chênh lệch kế hoạch của đội ngũ Giám đốc Khu vực."
        ]
    },
    {
        "stem": "Khi mô hình hóa quy trình Cổng kiểm soát con người (Human-in-the-loop Gate) bằng sơ đồ trạng thái cho hệ thống phát hành báo cáo của PNJ, thiết kế luồng chuyển đổi trạng thái nào dưới đây đảm bảo chặt chẽ cả chiều phê duyệt lẫn chiều trả về sửa lỗi?",
        "correct": "Bản nháp AI chuyển sang Đối soát tự động, qua Chuyên viên ký duyệt mới Xuất bản; nếu lệch chuẩn phải quay về làm lại bản nháp",
        "distractors": [
            "Bản nháp AI chuyển thẳng sang Xuất bản toàn tập đoàn, sau một tuần mới đưa vào bước Đối soát và Ký duyệt bổ sung",
            "Mọi bản nháp bị phát hiện sai lệch số liệu ở khâu đối soát vẫn được tự động chuyển tiếp lên trạng thái Xuất bản chính thức",
            "Bỏ qua trạng thái Đối soát số học và cho phép người dùng cuối tự sửa tay trực tiếp con số trên bản đã Xuất bản"
        ],
        "exp_correct": "Đúng. Vì máy trạng thái an toàn (`Draft -> Verification -> Human Approval -> Published` kèm nhánh `Rejected -> Re-run Draft`) khóa chặt việc phát hành cho đến khi vượt qua cả kiểm tra tự động và chữ ký số.",
        "exp_distractors": [
            "Sai. Vì tiền trảm hậu tấu (xuất bản trước, kiểm duyệt sau một tuần) làm lộ số liệu sai tới lãnh đạo ngay từ đầu.",
            "Sai. Vì cho phép bản nháp lỗi đi thẳng tới Xuất bản làm vô hiệu hóa hoàn toàn ý nghĩa của chốt kiểm định.",
            "Sai. Vì cho sửa tay tùy tiện trên bản đã phát hành phá vỡ tính toàn vẹn và khả năng kiểm toán truy vết số liệu."
        ]
    },
    {
        "stem": "Ban Công nghệ Thông tin PNJ muốn xây dựng bộ kiểm thử tự động tích hợp liên tục gồm 100 ca thử thách (Test Bench) để thẩm định hệ thống mỗi khi nâng cấp lời nhắc hoặc thêm kỹ năng mới. Cơ cấu phân bổ bộ ca kiểm thử nào bao quát tốt nhất các rủi ro thực tế?",
        "correct": "Kết hợp cân đối nhóm ca dữ liệu chuẩn đối soát 100%, nhóm ca dữ liệu biên bẩn khuyết cột và nhóm ca bẫy ngụy biện nhân quả",
        "distractors": [
            "Dùng toàn bộ một trăm ca kiểm thử lặp đi lặp lại trên duy nhất một bảng dữ liệu mẫu hoàn hảo gồm mười dòng",
            "Chỉ thiết kế các câu hỏi kiểm tra khả năng làm thơ chúc mừng khách hàng mà không đưa bất kỳ bảng số liệu nào vào",
            "Loại bỏ hết các ca dữ liệu sai định dạng ngày tháng để hệ thống AI Agent luôn đạt điểm tuyệt đối một trăm phần trăm"
        ],
        "exp_correct": "Đúng. Vì bộ kiểm thử chuẩn (Analytics Agent Test Suite) phải phủ đủ 3 mặt trận: luồng chuẩn (Golden Path), dữ liệu biên bẩn (Dirty Data Edge Cases) và bẫy tương quan ngụy biện (Causality Trap).",
        "exp_distractors": [
            "Sai. Vì lặp lại 100 lần cùng một bảng sạch 10 dòng không phát hiện được lỗi dữ liệu bẩn hay bẫy tương quan ngẫu nhiên.",
            "Sai. Vì kiểm tra làm thơ lệch hoàn toàn khỏi chức năng cốt lõi của hệ thống phân tích dữ liệu quản trị.",
            "Sai. Vì né tránh ca khó để lấy điểm đẹp khi kiểm thử sẽ khiến hệ thống sập hoặc báo cáo sai ngay khi gặp dữ liệu thực tế."
        ]
    },
    {
        "stem": "Để ngăn chặn kịch bản sự cố dữ liệu đầu nguồn lan truyền thành báo cáo sai gửi hàng loạt cửa hàng PNJ vào buổi sáng, chuyên viên nên thiết kế cơ chế ngắt mạch tự động (Circuit Breaker) với quy tắc kích hoạt nào?",
        "correct": "Tự động khóa tính năng xuất báo cáo, giữ nguyên bản chuẩn kỳ trước và báo kỹ sư trực ban khi tỷ lệ bản ghi lỗi vượt 3%",
        "distractors": [
            "Tự động xóa sạch kho dữ liệu lịch sử năm năm của tập đoàn mỗi khi phát hiện một dòng giao dịch bị thiếu mã nhân viên",
            "Tiếp tục xuất bản báo cáo như bình thường dù chín mươi phần trăm số chi nhánh chưa đồng bộ xong dữ liệu doanh thu ngày",
            "Tự động nhân hệ số bù trừ ngẫu nhiên vào các chi nhánh bị lỗi kết nối để tổng doanh thu ngày không bị sụt giảm"
        ],
        "exp_correct": "Đúng. Vì cơ chế ngắt mạch (Circuit Breaker) khi lỗi vượt ngưỡng an toàn (3%) giúp bảo vệ tính tin cậy của hệ thống, giữ an toàn cho giao diện người dùng và kích hoạt xử lý kỹ thuật kịp thời.",
        "exp_distractors": [
            "Sai. Vì xóa kho dữ liệu lịch sử là hành động phá hủy tài sản dữ liệu, vi phạm nghiêm trọng nguyên tắc bảo toàn.",
            "Sai. Vì phát hành báo cáo thiếu 90% chi nhánh sẽ gây hoang mang và dẫn tới các lệnh điều hành sai lầm toàn chuỗi.",
            "Sai. Vì bù số ngẫu nhiên vào báo cáo tài chính là hành vi tạo ảo giác số liệu có chủ đích, tuyệt đối bị cấm."
        ]
    },
    {
        "stem": "Từ phát hiện phân tích tại PNJ cho thấy khách mua vàng miếng tăng vọt làm quá tải quầy kệ khiến đội ngũ tư vấn không kịp chăm sóc khách mua trang sức kim cương biên lãi 32%, giải pháp thiết kế vận hành và KPI nào giải quyết trúng gốc rễ bài toán?",
        "correct": "Tách riêng quầy giao dịch vàng miếng tốc độ nhanh và thiết lập trọng số thưởng KPI ưu tiên theo lợi nhuận gộp trang sức",
        "distractors": [
            "Ngừng kinh doanh hoàn toàn mặt hàng trang sức kim cương cao cấp để dồn toàn bộ nhân lực sang bán vàng miếng biên lãi 1,2%",
            "Giữ nguyên cách xếp hàng chung hỗn độn và chỉ tính thưởng cho tư vấn viên dựa trên tổng doanh thu gộp không xét biên lãi",
            "Cắt giảm một nửa số lượng nhân viên tư vấn tại các trung tâm kim hoàn đang có lượng khách đến mua sắm tăng cao"
        ],
        "exp_correct": "Đúng. Vì phân luồng quầy riêng giải phóng thời gian tư vấn chuyên sâu cho trang sức cao cấp, đồng thời gắn KPI với lợi nhuận gộp định hướng hành vi bán hàng khôi phục cơ cấu sản phẩm tối ưu.",
        "exp_distractors": [
            "Sai. Vì bỏ mảng trang sức biên lãi 28–35% để chỉ bán vàng miếng biên lãi 1,2% sẽ làm sụt giảm nghiêm trọng lợi nhuận tập đoàn.",
            "Sai. Vì thưởng thuần theo doanh thu gộp chính là nguyên nhân khuyến khích nhân viên chọn bán vàng miếng dễ chốt giá trị lớn.",
            "Sai. Vì cắt giảm nhân sự khi cửa hàng đang quá tải lượt khách càng làm trầm trọng thêm việc mất khách hàng mua trang sức."
        ]
    },
    {
        "stem": "Khi thiết kế khung mẫu Báo cáo Điều hành 1 trang (One-page Executive Summary Template) trên Google Antigravity để thẩm định các dự án mở mới cửa hàng cỡ lớn của PNJ, cấu trúc bố cục từ trên xuống dưới nào tuân thủ chuẩn mực Minto và kể chuyện 4 nhịp?",
        "correct": "Hộp kết luận và quyết sách đầu tư ở trên cùng, tiếp đến 3 trụ cột luận điểm tách biệt kèm bảng đối chứng và lộ trình",
        "distractors": [
            "Đặt phụ lục danh mục mã bưu chính các quận ở nửa trang trên, phần nhận xét chung để rải rác không có số liệu chứng minh",
            "Dành trọn vẹn một trang chỉ để chèn logo cỡ lớn và câu khẩu hiệu truyền thông mà không có bảng so sánh tài chính nào",
            "Trình bày đoạn mã nguồn tập lệnh xử lý dữ liệu chiếm tám mươi phần trăm trang giấy và ghi kết luận nhỏ ở lề dưới cùng"
        ],
        "exp_correct": "Đúng. Vì bố cục đi từ Hộp Tóm tắt Điều hành (BLUF) -> 3 trụ cột không trùng lặp và bao quát (MECE) -> Bảng đối chứng tài chính và Kế hoạch hành động đáp ứng trọn vẹn nhu cầu phê duyệt của Hội đồng Quản trị.",
        "exp_distractors": [
            "Sai. Vì đưa phụ lục hành chính lên đầu và thiếu bằng chứng định lượng làm hỏng hoàn toàn giá trị thuyết phục của trang tóm tắt.",
            "Sai. Vì tài liệu trình HĐQT phê duyệt vốn đầu tư bắt buộc phải có số liệu hiệu quả sinh lời chứ không phải tờ rơi khẩu hiệu.",
            "Sai. Vì Hội đồng Quản trị đọc luận cứ kinh doanh và chỉ số ROI chứ không thẩm định cú pháp tập lệnh trên trang tóm tắt."
        ]
    },
    {
        "stem": "Trong ngành kim hoàn PNJ, doanh số tuần đã khóa sổ thì cố định nhưng giá vàng nguyên liệu tham chiếu lại biến động liên tục trong ngày. Chiến lược thiết kế bộ nhớ đệm (Caching Strategy) nào giúp AI Agent vừa tối ưu chi phí token vừa không trả về thông tin lỗi thời?",
        "correct": "Phân tầng lưu đệm dài hạn cho bảng tổng hợp kỳ đã khóa sổ và tự động làm mới tức thời đối với chỉ số gắn giá vàng trực tiếp",
        "distractors": [
            "Lưu cứng một bảng giá vàng duy nhất suốt ba mươi ngày không cập nhật để đạt tỷ lệ tiết kiệm chi phí token tối đa",
            "Tắt hoàn toàn bộ nhớ đệm đối với mọi báo cáo lịch sử năm trước khiến mỗi lượt xem đều phải tính toán lại từ đầu",
            "Xóa bỏ trường thời gian hiệu lực của dữ liệu trong bộ nhớ đệm để người dùng không biết số liệu được lấy từ thời điểm nào"
        ],
        "exp_correct": "Đúng. Vì kết hợp lưu đệm theo thời hạn sống phân tầng (Tiered TTL & Event-driven Cache Invalidation) giúp tận dụng tối đa đệm cho dữ liệu lịch sử tĩnh mà vẫn cập nhật chuẩn xác biến động giá vàng thời gian thực.",
        "exp_distractors": [
            "Sai. Vì giữ giá vàng cũ suốt 30 ngày trong ngành kim hoàn sẽ dẫn tới định giá và phòng ngừa rủi ro sai lệch nghiêm trọng.",
            "Sai. Vì dữ liệu năm trước đã khóa sổ bất biến, không dùng bộ nhớ đệm gây lãng phí lớn chi phí tính toán vô ích.",
            "Sai. Vì nhãn thời gian cập nhật (Data Freshness Timestamp) là thông tin minh bạch bắt buộc trên mọi bảng điều khiển quản trị."
        ]
    },
    {
        "stem": "Qua rà soát tại PNJ, chuyên viên phát hiện Khối Bán lẻ tính biên lợi nhuận gộp chưa trừ chi phí hao hụt chế tác, trong khi Khối Tài chính lại trừ khoản này dẫn tới hai báo cáo trình Tổng Giám đốc vênh nhau 2,4%. Giải pháp kiến trúc quản trị dữ liệu nào xử lý tận gốc vấn đề?",
        "correct": "Thiết lập tầng ngữ nghĩa và Từ điển Chỉ số Thống nhất khóa cứng một công thức chuẩn duy nhất cho mọi AI Agent truy xuất",
        "distractors": [
            "Cho phép mỗi phòng ban tiếp tục giữ công thức riêng rồi lấy trung bình cộng hai con số vênh nhau khi họp giao ban",
            "Cấm Khối Bán lẻ theo dõi chỉ số lợi nhuận gộp và cấm Khối Tài chính theo dõi chỉ số doanh thu bán hàng tại quầy",
            "Yêu cầu AI Agent tự chọn ngẫu nhiên công thức nào cho ra tỷ lệ phần trăm cao hơn ở từng tháng để đưa vào báo cáo"
        ],
        "exp_correct": "Đúng. Vì chuẩn hóa Từ điển Chỉ số (Unified Metric Layer / Data Dictionary) đảm bảo một nguồn chân lý duy nhất (Single Source of Truth), mọi báo cáo đều gọi chung một hàm định nghĩa chuẩn.",
        "exp_distractors": [
            "Sai. Vì lấy trung bình cộng hai công thức khác bản chất kế toán tạo ra một con số vô nghĩa không khớp sổ sách nào.",
            "Sai. Vì chia cắt thông tin cực đoan làm các khối chức năng mất khả năng phối hợp tối ưu hiệu quả kinh doanh.",
            "Sai. Vì chọn công thức tùy tiện theo hướng có lợi mỗi tháng phá vỡ tính nhất quán so sánh chuỗi thời gian (YoY, MoM)."
        ]
    },
    {
        "stem": "Để giúp Hội đồng Quản trị và bộ phận Kiểm toán Nội bộ PNJ có thể kiểm chứng ngay lập tức nguồn gốc của bất kỳ con số nào xuất hiện trong bản tóm tắt điều hành do AI Agent tạo ra, tính năng kỹ thuật nào nên được tích hợp vào kiến trúc xuất bản báo cáo?",
        "correct": "Gắn siêu dữ liệu truy vết nguồn gốc cho từng chỉ số liên kết thẳng tới bảng nguồn, câu lệnh tính trong môi trường cô lập và mốc đối soát",
        "distractors": [
            "Chuyển toàn bộ các bảng số liệu thành ảnh chụp màn hình độ phân giải thấp không thể sao chép hay truy ngược công thức",
            "Tự động hủy toàn bộ nhật ký thực thi ngay sau khi tệp báo cáo được gửi đi để giảm dung lượng ổ cứng lưu trữ",
            "Chỉ ghi chú chung chung rằng số liệu do trí tuệ nhân tạo tổng hợp mà không nêu tên tệp dữ liệu đầu vào sử dụng"
        ],
        "exp_correct": "Đúng. Vì cơ chế truy vết dòng chảy dữ liệu (Data Lineage & Execution Traceability) cho phép kiểm toán ngược từ con số trên trang báo cáo về tận tập lệnh trong môi trường cô lập (Sandbox) và tệp CSV hoặc ERP gốc.",
        "exp_distractors": [
            "Sai. Vì biến bảng số thành ảnh mờ làm mất khả năng kiểm chứng, đối chiếu và tái sử dụng dữ liệu.",
            "Sai. Vì xóa nhật ký thực thi (`Execution Trace`) triệt tiêu bằng chứng kiểm toán và vi phạm quy định bảo toàn dữ liệu.",
            "Sai. Vì trích dẫn mơ hồ không xác định nguồn dữ liệu cụ thể không đạt tiêu chuẩn minh bạch của báo cáo quản trị cấp cao."
        ]
    },
    {
        "stem": "Khi xây dựng bảng chấm điểm nghiệm thu (Evaluation Scorecard) dựa trên Khung đánh giá 3 trụ cột (3D Framework) cho hệ thống `PNJ` `AI Agent`, quy tắc điều kiện cần và đủ nào phản ánh đúng kỷ luật chất lượng doanh nghiệp?",
        "correct": "Đặt điều kiện tiên quyết Độ chính xác số liệu phải đạt 100%, đồng thời Độ tin cậy quy trình từ 99,5% và Nhận định đạt chuẩn nhân quả",
        "distractors": [
            "Cho phép bù trừ điểm số bằng cách lấy điểm trình bày giao diện đẹp cộng bù cho việc tính sai hai mươi phần trăm doanh thu",
            "Chỉ chấm điểm duy nhất tiêu chí tốc độ sinh văn bản nhanh mà bỏ qua cả ba trụ cột chính xác, nhận định và tin cậy",
            "Chấp nhận đưa hệ thống vào vận hành chính thức ngay khi tỷ lệ chạy thành công quy trình mới đạt mức sáu mươi phần trăm"
        ],
        "exp_correct": "Đúng. Vì trong phân tích dữ liệu quản trị, Độ chính xác số liệu 100% là ngưỡng sàn không thể bù trừ (Hard Gate), kết hợp với tỷ lệ hoàn thành quy trình >= 99,5% và chất lượng nhận định nhân quả thực chứng.",
        "exp_distractors": [
            "Sai. Vì giao diện đẹp hoàn toàn vô giá trị và gây hại nếu con số doanh thu bên trong bị sai lệch 20%.",
            "Sai. Vì sinh văn bản nhanh mà sai số liệu và đứt gãy quy trình sẽ nhân rộng rủi ro ra 400 cửa hàng nhanh hơn.",
            "Sai. Vì tỷ lệ thành công 60% (cứ 10 lần chạy thì hỏng 4 lần) quá thấp để vận hành trong môi trường sản xuất doanh nghiệp."
        ]
    },
    {
        "stem": "Nhằm khắc phục triệt để tình trạng AI Agent viết phần khuyến nghị cuối báo cáo chung chung kiểu 'Cần đẩy mạnh bán hàng và nâng cao chất lượng dịch vụ', chuyên viên nên thiết kế ràng buộc cấu trúc đầu ra nào cho kỹ năng `executive_narrator` tại PNJ?",
        "correct": "Áp dụng khuôn mẫu hành động bắt buộc nêu rõ đơn vị chủ trì, giải pháp cụ thể trên dòng SKU, thời hạn hoàn thành và lợi ích kỳ vọng",
        "distractors": [
            "Yêu cầu mô hình ngôn ngữ viết phần khuyến nghị dài tối thiểu năm trang giấy với nhiều tính từ ca ngợi tinh thần đoàn kết",
            "Cắt bỏ hoàn toàn phần đề xuất hành động khỏi mọi báo cáo chiến thuật và chiến lược để tránh trách nhiệm dự báo",
            "Cho phép Agent sao chép nguyên văn phần kiến nghị của báo cáo quý một sang tất cả các quý còn lại trong năm"
        ],
        "exp_correct": "Đúng. Vì ép khuôn cấu trúc khuyến nghị định lượng (Ai làm - Làm gì với danh mục nào - Thời hạn nào - Tác động tài chính bao nhiêu) biến nhận định thành kế hoạch thực thi đo lường được.",
        "exp_distractors": [
            "Sai. Vì kéo dài văn bản bằng khẩu hiệu sáo rỗng làm loãng báo cáo điều hành và vi phạm nguyên tắc súc tích của Minto.",
            "Sai. Vì thiếu Nhịp 4 (Quyết sách & Kế hoạch hành động) làm gãy quy trình chuyển hóa dữ liệu thành quyết định.",
            "Sai. Vì sao chép kiến nghị cũ bất chấp biến động số liệu mới khiến hệ thống BI mất hoàn toàn tính thích ứng thông minh."
        ]
    },
    {
        "stem": "Trên nền tảng Google Antigravity triển khai cho PNJ, để đảm bảo mỗi Giám đốc Khu vực khi tương tác trực tiếp với cùng một AI Agent báo cáo nhưng chỉ truy vấn được đúng các cửa hàng thuộc khu vực mình quản lý, kiến trúc bảo mật nào cần được thiết lập?",
        "correct": "Tích hợp xác thực danh tính gắn chính sách lọc bảo mật cấp độ dòng dữ liệu ngay tại tầng công cụ truy vấn nguồn kết hợp chữ ký duyệt",
        "distractors": [
            "Chỉ dặn dò bằng câu chữ trong lời nhắc rằng người dùng hứa không hỏi số liệu của khu vực khác mà không khóa ở tầng dữ liệu",
            "Tạo bốn trăm bản sao kho dữ liệu độc lập hoàn toàn bằng cách chép tay tệp bảng tính vào máy tính cá nhân từng người",
            "Mã hóa ẩn toàn bộ tên cửa hàng và con số doanh thu khiến chính Giám đốc Khu vực đó cũng không đọc được số liệu vùng mình"
        ],
        "exp_correct": "Đúng. Vì bảo mật cấp độ dòng (Row-level Security - RLS) thực thi cứng tại tầng truy xuất công cụ theo định danh phiên làm việc mới ngăn chặn triệt để việc truy vấn vượt quyền, không phụ thuộc vào lời nhắc mềm.",
        "exp_distractors": [
            "Sai. Vì ràng buộc bằng lời văn trong lời nhắc rất dễ bị vượt qua và không đáp ứng chuẩn kiểm soát truy cập doanh nghiệp.",
            "Sai. Vì chép tay ra máy cá nhân gây phân mảnh dữ liệu, mất đồng bộ tức thời và tăng nguy cơ thất thoát tệp ra ngoài.",
            "Sai. Vì bảo mật dữ liệu phải song hành với khả năng khai thác hợp pháp đúng phạm vi quyền hạn của Giám đốc Khu vực."
        ]
    },
]

if __name__ == "__main__":
    save_exit_quiz_14col(OUT_PATH, QUESTIONS_S12, seed=112)

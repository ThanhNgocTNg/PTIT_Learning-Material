# -*- coding: utf-8 -*-
"""
build_exit_s01.py
Biên soạn Ngân hàng Exit Quiz (45 câu độc lập, 14 cột phẳng) cho Session 01:
Thiết kế hệ thống Agentic Data Analytics - Doanh nghiệp: Thế Giới Di Động (MWG).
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
    "Session 01 - Thiết kế hệ thống Agentic Data Analytics",
    "Quiz",
    "DA301_S01_Exit_Quiz.xlsx",
)

QUESTIONS = [
    # =========================================================================
    # CÂU 1 - 18: VẬN DỤNG (difficulty = 10)
    # =========================================================================
    {
        "stem": "Tại Thế Giới Di Động (MWG), ngành hàng Điện thoại trong tuần ghi nhận doanh thu gộp (Gross Sales) đạt 850 triệu đồng, tổng chiết khấu khuyến mãi (Discount Amount) là 65 triệu đồng và giá trị hàng khách hoàn trả (Return Amount) là 35 triệu đồng. Khi AI Agent thực thi công thức chuẩn trong môi trường tính toán cô lập (Deterministic Sandbox), doanh thu thuần (Net Revenue) của ngành hàng này bằng bao nhiêu?",
        "correct": "Đạt đúng 750 triệu đồng sau khi lấy doanh thu gộp trừ chiết khấu và hàng hoàn trả",
        "distractors": [
            "Đạt đúng 785 triệu đồng do chỉ lấy doanh thu gộp trừ đi phần chiết khấu khuyến mãi",
            "Đạt đúng 815 triệu đồng do chỉ lấy doanh thu gộp trừ đi giá trị đơn hàng hoàn trả",
            "Đạt đúng 880 triệu đồng do cộng nhầm hàng hoàn trả vào doanh thu sau chiết khấu",
        ],
        "exp_correct": "Đúng. Vì theo công thức bán lẻ chuẩn tại MWG, doanh thu thuần bằng doanh thu gộp trừ chiết khấu và trừ giá trị hoàn trả (850 - 65 - 35 = 750 triệu đồng).",
        "exp_distractors": [
            "Sai. Vì con số 785 triệu đồng mới trừ chiết khấu 65 triệu đồng mà bỏ sót khoản hàng hoàn trả 35 triệu đồng.",
            "Sai. Vì con số 815 triệu đồng chỉ trừ hàng hoàn trả 35 triệu đồng mà chưa khấu trừ 65 triệu đồng tiền chiết khấu.",
            "Sai. Vì hàng khách hoàn trả làm giảm doanh thu thực nhận chứ không được cộng ngược vào doanh thu thuần.",
        ],
    },
    {
        "stem": "Một cụm cửa hàng Thế Giới Di Động tại khu vực miền Đông ghi nhận doanh thu thuần (Net Revenue) đạt 1.260 triệu đồng trong ngày. Hệ thống POS tổng hợp có tất cả 310 đơn phát sinh, trong đó 30 đơn bị khách hủy trước khi thanh toán và 280 đơn giao thành công (Completed Orders). Giá trị đơn hàng trung bình (AOV) chuẩn xác do AI Agent tính toán là bao nhiêu?",
        "correct": "Đạt mức 4,50 triệu đồng mỗi đơn dựa trên 280 đơn hàng đã hoàn tất thanh toán",
        "distractors": [
            "Đạt mức 4,06 triệu đồng mỗi đơn dựa trên tổng cộng 310 đơn phát sinh trên máy",
            "Đạt mức 3,71 triệu đồng mỗi đơn do cộng gộp cả 30 đơn hủy vào mẫu số đối chiếu",
            "Đạt mức 5,04 triệu đồng mỗi đơn do trừ tiếp 30 đơn khỏi nhóm 280 đơn thành công",
        ],
        "exp_correct": "Đúng. Vì chỉ số AOV được tính bằng doanh thu thuần chia cho số đơn hàng hoàn tất thực tế (1.260 / 280 = 4,50 triệu đồng/đơn).",
        "exp_distractors": [
            "Sai. Vì chia cho toàn bộ 310 đơn bao gồm cả 30 đơn hủy sẽ làm loãng mẫu số và kéo thấp giá trị AOV thực tế.",
            "Sai. Vì mẫu số bị cộng trùng hai lần lượng đơn hủy (340 đơn) dẫn đến kết quả sai lệch hoàn toàn khỏi quy chuẩn.",
            "Sai. Vì 280 đơn đã là số đơn hoàn tất sau khi loại bỏ đơn hủy, việc trừ thêm 30 đơn nữa làm mẫu số giảm sai xuống 250.",
        ],
    },
    {
        "stem": "Ngành hàng Phụ kiện của Thế Giới Di Động tại cụm chi nhánh Quận 3 đạt doanh thu thuần (Net Revenue) 400 triệu đồng và giá vốn hàng bán (COGS) là 232 triệu đồng. Để báo cáo tỷ suất lợi nhuận gộp (Gross Margin Rate) lên Giám đốc ngành hàng, công cụ tính toán của AI Agent phải trả về kết quả nào?",
        "correct": "Tỷ suất lợi nhuận gộp đạt 42,0% tính trên nền tảng doanh thu thuần của ngành hàng",
        "distractors": [
            "Tỷ suất lợi nhuận gộp đạt 72,4% do lấy lợi nhuận gộp chia trực tiếp cho giá vốn",
            "Tỷ suất lợi nhuận gộp đạt 58,0% do lấy thẳng tỷ lệ giá vốn hàng bán trên doanh thu",
            "Tỷ suất lợi nhuận gộp đạt 36,6% do cộng gộp giá vốn vào mẫu số cùng doanh thu thuần",
        ],
        "exp_correct": "Đúng. Vì lợi nhuận gộp bằng 400 - 232 = 168 triệu đồng, chia cho doanh thu thuần 400 triệu đồng được tỷ suất lợi nhuận gộp là 42,0%.",
        "exp_distractors": [
            "Sai. Vì 168 / 232 = 72,4% là tỷ lệ chênh lệch tính trên giá vốn (Markup), không phải tỷ suất biên lợi nhuận gộp trên doanh thu.",
            "Sai. Vì 232 / 400 = 58,0% là tỷ trọng giá vốn hàng bán trên doanh thu thuần chứ không phải phần biên lợi nhuận giữ lại.",
            "Sai. Vì mẫu số của công thức tỷ suất lợi nhuận gộp chỉ là doanh thu thuần, không bao giờ cộng gộp thêm giá vốn COGS.",
        ],
    },
    {
        "stem": "Chi nhánh Thế Giới Di Động Nguyễn Thị Minh Khai hiện có tồn kho 198 chiếc điện thoại thuộc một mã SKU chủ lực, tốc độ bán trung bình ngày (Average Daily Sales) trong 30 ngày qua đạt 9 chiếc/ngày. Số ngày tồn kho khả dụng (Days of Inventory) và phân nhóm trạng thái tồn kho của chi nhánh này là gì?",
        "correct": "Đạt 22 ngày bán hàng và nằm trong nhóm tồn kho tối ưu từ 7 đến 30 ngày theo chuẩn",
        "distractors": [
            "Đạt 22 ngày bán hàng và rơi vào nhóm nguy cơ đứt hàng khẩn cấp dưới ngưỡng an toàn",
            "Đạt 45 ngày bán hàng và rơi vào nhóm tồn đọng quá mức cần điều chuyển đi chi nhánh",
            "Đạt 6,6 ngày bán hàng và phải phát lệnh nhập bổ sung khẩn cấp từ kho trung tâm tổng",
        ],
        "exp_correct": "Đúng. Vì số ngày tồn kho khả dụng bằng lượng tồn hiện tại chia tốc độ bán ngày (198 / 9 = 22 ngày), nằm gọn trong dải tối ưu từ 7 đến 30 ngày.",
        "exp_distractors": [
            "Sai. Vì ngưỡng nguy cơ đứt hàng chỉ kích hoạt khi số ngày tồn kho khả dụng xuống dưới 7 ngày, trong khi 22 ngày là mức an toàn.",
            "Sai. Vì phép chia 198 cho 9 bằng 22 ngày chứ không phải 45 ngày, nên chi nhánh chưa chạm ngưỡng tồn đọng quá mức.",
            "Sai. Vì con số 6,6 ngày là kết quả tính nhẩm sai công thức thay vì lấy đúng 198 máy chia cho tốc độ tiêu thụ 9 máy/ngày.",
        ],
    },
    {
        "stem": "Khi rà soát tồn kho miền Nam cho Thế Giới Di Động, kỹ năng tính toán KPI xác định chi nhánh MWG Thủ Dầu Một đang giữ 156 máy tính bảng với tốc độ tiêu thụ bình quân chỉ 3 máy/ngày. Theo quy tắc phân loại của quy trình điều chuyển tồn kho, AI Agent cần gắn nhãn và đề xuất hành động nào cho điểm bán này?",
        "correct": "Xếp vào nhóm tồn đọng quá mức 52 ngày và đề xuất điều chuyển bớt sang điểm bán thiếu",
        "distractors": [
            "Xếp vào nhóm tồn kho tối ưu 52 ngày và duy trì nguyên trạng lịch nhập hàng định kỳ",
            "Xếp vào nhóm nguy cơ đứt hàng 52 ngày và yêu cầu kho tổng xuất thêm lô hàng dự phòng",
            "Xếp vào nhóm lỗi dữ liệu nghiêm trọng và khóa toàn bộ mã SKU này trên hệ thống POS",
        ],
        "exp_correct": "Đúng. Vì số ngày tồn kho khả dụng bằng 156 / 3 = 52 ngày, vượt ngưỡng trần 45 ngày nên thuộc diện tồn đọng quá mức cần điều chuyển nội bộ.",
        "exp_distractors": [
            "Sai. Vì vùng tồn kho tối ưu tại MWG chỉ giới hạn từ 7 đến 30 ngày, mức 52 ngày gây ứ đọng vốn lưu động lớn.",
            "Sai. Vì tồn kho đủ bán trong 52 ngày là dư thừa lớn chứ không phải thiếu hụt, việc nhập thêm sẽ làm tăng chi phí lưu kho.",
            "Sai. Vì bán chậm dẫn đến tồn kho 52 ngày là hiện tượng kinh doanh thực tế tại điểm bán vùng ven, không phải lỗi hỏng mã SKU.",
        ],
    },
    {
        "stem": "Tại chi nhánh Thế Giới Di Động Quận 7, một mẫu điện thoại mới ra mắt chỉ còn tồn 24 máy tại kho quầy trong khi tốc độ bán trung bình đạt 6 máy/ngày. Dựa trên ngưỡng phân loại tồn kho chuẩn, AI Agent sẽ đưa ra cảnh báo vận hành nào?",
        "correct": "Cảnh báo nguy cơ đứt hàng do chỉ còn 4 ngày tồn kho và ưu tiên nhận điều chuyển ngay",
        "distractors": [
            "Đánh giá mức tồn kho 4 ngày hoàn toàn tối ưu và tạm dừng mọi lệnh bổ sung hàng mới",
            "Cảnh báo tồn đọng vốn do lượng hàng 24 máy vượt xa tốc độ tiêu thụ trung bình ngày",
            "Hạ giá bán lẻ 25% tại chi nhánh Quận 7 nhằm giải phóng nhanh toàn bộ 24 máy còn lại",
        ],
        "exp_correct": "Đúng. Vì số ngày tồn kho khả dụng chỉ còn 24 / 6 = 4 ngày (nhỏ hơn ngưỡng 7 ngày), cửa hàng đối mặt nguy cơ đứt hàng rất cao.",
        "exp_distractors": [
            "Sai. Vì ngưỡng tồn kho tối ưu đòi hỏi từ 7 đến 30 ngày bán hàng; mức 4 ngày quá mỏng trước biến động cầu cuối tuần.",
            "Sai. Vì 24 máy tiêu thụ hết chỉ trong 4 ngày phản ánh sức mua rất nhanh chứ không phải tình trạng tồn đọng hàng hóa.",
            "Sai. Vì sản phẩm đang bán chạy và sắp hết hàng nên giảm giá sâu sẽ làm mất biên lợi nhuận và gây đứt kệ sớm hơn.",
        ],
    },
    {
        "stem": "Phòng kinh doanh Thế Giới Di Động hiện sử dụng hệ thống bảng điều khiển BI tự động làm mới số liệu doanh thu mỗi giờ từ ERP, nhưng các giám đốc vùng vẫn phải tự nhìn biểu đồ để tìm chi nhánh sụt giảm và tự suy đoán nguyên nhân. Hệ thống hiện tại đang dừng ở mức độ tự động hóa nào?",
        "correct": "Dừng ở Mức 1 là báo cáo hỗ trợ bằng công cụ trực quan nhưng chưa có khả năng chẩn đoán",
        "distractors": [
            "Dừng ở Mức 0 là phân tích thủ công hoàn toàn trên các tệp bảng tính rời rạc mỗi sáng",
            "Đạt tới Mức 2 là phân tích tương tác từng lượt thông qua mô hình ngôn ngữ gợi ý lệnh",
            "Đạt tới Mức 3 là phân tích tự chủ toàn diện có khả năng tự lập kế hoạch khoan sâu số liệu",
        ],
        "exp_correct": "Đúng. Vì Mức 1 (Tool-assisted BI) tự động hóa khâu cập nhật và hiển thị biểu đồ theo lịch cố định, nhưng con người vẫn phải tự đọc và tìm nguyên nhân.",
        "exp_distractors": [
            "Sai. Vì Mức 0 đòi hỏi nhân sự tự trích xuất, làm sạch và vẽ biểu đồ thủ công 100%, chưa có bảng điều khiển tự động cập nhật.",
            "Sai. Vì hệ thống mới chỉ hiển thị biểu đồ tĩnh theo lịch, chưa tích hợp trợ lý AI trả lời câu hỏi hay gợi ý truy vấn theo lượt.",
            "Sai. Vì Mức 3 đòi hỏi AI Agent tự lập kế hoạch đa bước, kích hoạt công cụ tính toán chẩn đoán và đối soát đầu cuối.",
        ],
    },
    {
        "stem": "Một chuyên viên dữ liệu tại Thế Giới Di Động mở khung trò chuyện AI để hỏi từng câu riêng lẻ nhằm lấy gợi ý câu lệnh SQL, sau đó tự sao chép kết quả sang Excel để ghép bảng và viết báo cáo. Cách làm việc này phản ánh đúng đặc trưng của mức độ tự động hóa nào?",
        "correct": "Thuộc Mức 2 khi AI chỉ phản hồi bị động từng lượt và con người phải tự khâu nối quy trình",
        "distractors": [
            "Thuộc Mức 3 khi AI Agent đã tự chủ điều phối trọn vẹn chuỗi kỹ năng từ đầu đến cuối",
            "Thuộc Mức 1 khi hệ thống chỉ hiển thị các biểu đồ cố định mà không có tương tác hỏi đáp",
            "Thuộc Mức 0 khi chuyên viên hoàn toàn không sử dụng bất kỳ công cụ phần mềm hỗ trợ nào",
        ],
        "exp_correct": "Đúng. Vì ở Mức 2 (AI-assisted), mô hình hỗ trợ gợi ý theo từng lượt hỏi đơn lẻ nhưng chưa tự lập kế hoạch đa bước hay tự xâu chuỗi quy trình.",
        "exp_distractors": [
            "Sai. Vì ở Mức 3 hệ thống tự chủ kích hoạt công cụ tính toán và đối soát liên hoàn chứ không bắt con người sao chép thủ công.",
            "Sai. Vì Mức 1 là bảng điều khiển BI định sẵn lịch trình, không phải phương thức hội thoại sinh câu lệnh truy vấn theo lượt.",
            "Sai. Vì chuyên viên đã sử dụng mô hình AI hỗ trợ truy vấn nên đã vượt qua cấp độ thao tác bảng tính thủ công Mức 0.",
        ],
    },
    {
        "stem": "Trong Kiến trúc 5 tầng của hệ thống phân tích dữ liệu tự chủ triển khai tại Thế Giới Di Động, tầng chức năng nào chịu trách nhiệm trực tiếp thực thi phép trừ chiết khấu, tính tổng doanh thu ngành hàng và đảm bảo không xảy ra hiện tượng mô hình ngôn ngữ tự tính nhẩm?",
        "correct": "Tầng 4 là môi trường tính toán số học cô lập chuyên thực thi chính xác các công thức",
        "distractors": [
            "Tầng 1 là lớp tiếp nhận và kết nối dữ liệu an toàn từ hệ thống quản trị nguồn ERP",
            "Tầng 2 là bộ lập kế hoạch và điều phối phân tích chuyên bóc tách mục tiêu kinh doanh",
            "Tầng 5 là lớp kiểm soát đối soát cuối cùng và cổng phê duyệt của chuyên viên quản trị",
        ],
        "exp_correct": "Đúng. Vì Tầng 4 (Deterministic Calculation Sandbox) cô lập toàn bộ phép toán số học và thống kê bằng công cụ chuyên dụng để đạt độ chính xác 100%.",
        "exp_distractors": [
            "Sai. Vì Tầng 1 chỉ đảm nhiệm kết nối và đọc dữ liệu thô từ ERP, API hoặc CSV chứ không thực thi tính toán chỉ số.",
            "Sai. Vì Tầng 2 phụ trách lập kế hoạch và sắp xếp thứ tự tác vụ logic chứ không trực tiếp chạy các phép tính số học.",
            "Sai. Vì Tầng 5 thực hiện hậu kiểm đối soát tổng và xin phê duyệt của con người sau khi Tầng 4 đã tính toán xong.",
        ],
    },
    {
        "stem": "Khi Tổng Giám đốc Thế Giới Di Động đặt câu hỏi về hiệu suất 20 chi nhánh trọng điểm, bộ phận nào trong Kiến trúc 5 tầng sẽ tiếp nhận yêu cầu này đầu tiên để phân rã thành chuỗi tác vụ tuần tự và quyết định thứ tự gọi các gói kỹ năng?",
        "correct": "Tầng 2 đảm nhiệm lập kế hoạch phân tích và điều phối luồng thực thi giữa các kỹ năng",
        "distractors": [
            "Tầng 4 đảm nhiệm chạy trực tiếp các phép chia tỷ lệ phần trăm trong môi trường cô lập",
            "Tầng 1 đảm nhiệm thiết lập đường truyền chỉ đọc tới kho dữ liệu bán hàng trung tâm",
            "Tầng 3 đảm nhiệm lưu trữ tĩnh danh mục các hàm làm sạch và định dạng văn bản báo cáo",
        ],
        "exp_correct": "Đúng. Vì Tầng 2 (Analytical Planner & Orchestrator) tiếp nhận bài toán kinh doanh, phân rã thành chuỗi bước logic và điều phối thứ tự gọi kỹ năng.",
        "exp_distractors": [
            "Sai. Vì Tầng 4 chỉ thực thi phép tính số học khi đã được tầng điều phối và kỹ năng chuyên biệt truyền lệnh cụ thể.",
            "Sai. Vì Tầng 1 là lớp kết nối dữ liệu vật lý ở đáy kiến trúc, không có chức năng hiểu câu hỏi quản trị để lập kế hoạch.",
            "Sai. Vì Tầng 3 là kho chứa các gói kỹ năng chuyên biệt độc lập, cần có Tầng 2 đứng trên chỉ huy thứ tự kích hoạt.",
        ],
    },
    {
        "stem": "Áp dụng Bước 2 của khung chuyển đổi B2A cho yêu cầu đánh giá hiệu quả sinh lời các cụm cửa hàng Thế Giới Di Động, cách xác định bộ ba Chỉ số mục tiêu (Target Metric), Chỉ số dẫn dắt (Driver Metrics) và Chiều phân tích (Dimensions) nào sau đây là chuẩn xác nhất?",
        "correct": "Mục tiêu là biên lợi nhuận gộp; dẫn dắt là chiết khấu, giá vốn; chiều cắt là vùng, ngành hàng",
        "distractors": [
            "Mục tiêu là mã cửa hàng; dẫn dắt là tên quận huyện; chiều cắt là tổng lợi nhuận gộp",
            "Mục tiêu là số dòng tệp CSV; dẫn dắt là kiểu chuỗi ký tự; chiều cắt là dung lượng bộ nhớ",
            "Mục tiêu là màu sắc biểu đồ; dẫn dắt là phông chữ báo cáo; chiều cắt là định dạng tệp xuất",
        ],
        "exp_correct": "Đúng. Vì biên lợi nhuận gộp phản ánh đích đến sinh lời, chiết khấu và COGS là đòn bẩy cấu thành, còn vùng và ngành hàng là chiều cắt phân tích.",
        "exp_distractors": [
            "Sai. Vì đã đảo ngược hoàn toàn khái niệm khi biến các chiều phân loại địa lý thành chỉ số đo lường và biến lợi nhuận thành chiều cắt.",
            "Sai. Vì số dòng hay kiểu ký tự là thông số kỹ thuật kiểm tra tệp tin, không phải hệ thống chỉ số kinh doanh trong khung B2A.",
            "Sai. Vì màu sắc và phông chữ thuộc khâu trình bày giao diện, hoàn toàn không phản ánh mối quan hệ toán học của hiệu suất bán lẻ.",
        ],
    },
    {
        "stem": "Ban Giám đốc Thế Giới Di Động giao bài toán: xác định rõ vì sao biên lợi nhuận gộp ngành hàng Máy tính xách tay tuần này sụt giảm 3,4 điểm phần trăm so với tuần trước tại khu vực miền Bắc. Theo Bước 3 khung B2A, chuyên viên DA phải lựa chọn phương pháp phân tích trọng tâm nào?",
        "correct": "Áp dụng phân tích chẩn đoán nhằm khoan sâu và bóc tách các nguyên nhân gây sụt giảm",
        "distractors": [
            "Áp dụng phân tích mô tả tĩnh chỉ liệt kê tổng doanh thu từng ngày mà không xét nguyên nhân",
            "Áp dụng thuật toán ngoại suy chuỗi thời gian để dự phóng doanh số cho sáu tháng năm sau",
            "Áp dụng khảo sát cảm quan giao diện quầy kệ thay vì truy xuất dữ liệu giao dịch thực tế",
        ],
        "exp_correct": "Đúng. Vì câu hỏi yêu cầu làm rõ lý do tại sao biên lợi nhuận sụt giảm, đây chính là bản chất cốt lõi của phương pháp phân tích chẩn đoán (Diagnostic).",
        "exp_distractors": [
            "Sai. Vì phân tích mô tả chỉ cho biết chuyện gì đã xảy ra chứ không giải thích được căn nguyên làm biên lợi nhuận sụt giảm.",
            "Sai. Vì dự phóng tương lai thuộc phân tích dự báo, không giải quyết trực tiếp yêu cầu truy tìm nguyên nhân sụt giảm tuần vừa qua.",
            "Sai. Vì bỏ qua dữ liệu định lượng về giá bán, chiết khấu và COGS sẽ khiến nhận định rơi vào suy đoán cảm tính thiếu căn cứ.",
        ],
    },
    {
        "stem": "Khi AI Agent đọc tệp `mwg_manual_reporting_workflow.csv`, một dòng dữ liệu chi nhánh MWG Cần Thơ có trường `target_revenue_mil` bằng 500 và `actual_revenue_mil` bằng 435. Công thức và kết quả tính tỷ lệ hoàn thành kế hoạch doanh thu chuẩn xác cho dòng bản ghi này là gì?",
        "correct": "Lấy doanh thu thực tế chia doanh thu mục tiêu nhân một trăm phần trăm, đạt mức 87,0%",
        "distractors": [
            "Lấy doanh thu mục tiêu chia doanh thu thực tế nhân một trăm phần trăm, đạt mức 114,9%",
            "Lấy phần chênh lệch thiếu hụt chia doanh thu thực tế nhân một trăm phần trăm, đạt 14,9%",
            "Lấy doanh thu thực tế trừ doanh thu mục tiêu rồi chia đôi trung bình cộng, đạt âm 32,5%",
        ],
        "exp_correct": "Đúng. Vì tỷ lệ hoàn thành kế hoạch bằng `actual_revenue_mil / target_revenue_mil * 100%` = `(435 / 500) * 100%` = 87,0%.",
        "exp_distractors": [
            "Sai. Vì đảo ngược mẫu số và tử số khiến chi nhánh chưa đạt chỉ tiêu (435 < 500) lại hiển thị vượt kế hoạch 114,9%.",
            "Sai. Vì lấy mức hụt 65 chia cho thực tế 435 không phải công thức chuẩn đo tỷ lệ hoàn thành mục tiêu kế hoạch.",
            "Sai. Vì phép tính trung bình cộng chênh lệch không mang ý nghĩa tài chính khi đo lường mức độ hoàn thành chỉ tiêu doanh số.",
        ],
    },
    {
        "stem": "Sau khi tính doanh thu thuần cho 3 ngành hàng tại Thế Giới Di Động gồm Điện thoại (1.420 triệu đồng), Máy tính xách tay (680 triệu đồng) và Phụ kiện (350 triệu đồng), AI Agent kích hoạt chốt đối soát tổng kiểm tra (Control Total Check). Điều kiện nào xác nhận bước tính phân nhóm đạt toàn vẹn 100%?",
        "correct": "Tổng cộng ba ngành hàng bằng đúng 2.450 triệu đồng và khớp khít tổng doanh thu toàn chuỗi",
        "distractors": [
            "Trung bình cộng ba ngành hàng đạt khoảng 816 triệu đồng với sai số cho phép năm phần trăm",
            "Ngành hàng Điện thoại chiếm tỷ trọng lớn nhất nên không cần cộng kiểm tra hai nhóm nhỏ",
            "Tổng doanh thu ba ngành hàng được phép lệch tối đa 50 triệu đồng do làm tròn số thập phân",
        ],
        "exp_correct": "Đúng. Vì chốt đối soát tổng (Control Total) bắt buộc tổng các bảng con sau khi phân tách (1.420 + 680 + 350 = 2.450) phải khớp 100% với tổng bảng mẹ ban đầu.",
        "exp_distractors": [
            "Sai. Vì dung sai 5% trong phép cộng kế toán bán lẻ là không chấp nhận được và sẽ che giấu lỗi rớt dòng giao dịch.",
            "Sai. Vì bỏ qua đối soát các ngành hàng nhỏ sẽ làm lọt lỗi lọc thiếu mã danh mục sản phẩm trong quá trình phân nhóm.",
            "Sai. Vì phép cộng doanh thu tiền đồng trong môi trường tính toán số học không thể phát sinh sai số làm tròn tới 50 triệu đồng.",
        ],
    },
    {
        "stem": "Ở chặng khởi đầu của quy trình phân tích tồn kho và doanh số tại Thế Giới Di Động, chuyên viên kích hoạt gói kỹ năng `data_profiling` trên tệp `mwg_manual_reporting_workflow.csv`. Nhiệm vụ đúng đắn thuộc phạm vi trách nhiệm của gói kỹ năng này là gì?",
        "correct": "Kiểm tra sự hiện diện của 8 cột bắt buộc, kiểu dữ liệu, tỷ lệ khuyết và đếm số bản ghi",
        "distractors": [
            "Tự động xóa vĩnh viễn mọi dòng có tỷ lệ đứt hàng cao ra khỏi tệp dữ liệu nguồn gốc",
            "Viết thẳng báo cáo khuyến nghị điều chỉnh ngân sách khuyến mãi gửi lên Tổng Giám đốc",
            "Thực hiện phân rã biến động lợi nhuận theo ba hiệu ứng giá bán, sản lượng và cơ cấu",
        ],
        "exp_correct": "Đúng. Vì kỹ năng `data_profiling` chuyên trách khảo sát cấu trúc lược đồ, kiểm tra đủ cột bắt buộc, kiểu dữ liệu và đo lường các chiều chất lượng nguồn.",
        "exp_distractors": [
            "Sai. Vì `data_profiling` chỉ khảo sát và lập hồ sơ chất lượng dữ liệu, đồng thời hệ thống nghiêm cấm xóa dữ liệu nguồn.",
            "Sai. Vì khâu xuất bản báo cáo khuyến nghị thuộc về kỹ năng `report_generation` ở chặng cuối cùng của quy trình.",
            "Sai. Vì phân rã biến động Giá - Lượng - Cơ cấu thuộc chức năng của kỹ năng `diagnostic_analysis` ở chặng chẩn đoán.",
        ],
    },
    {
        "stem": "Trong bài toán rà soát hiệu suất chi nhánh Thế Giới Di Động với chỉ tiêu biên lợi nhuận gộp kế hoạch là 18%, Ban Giám đốc quy định đưa vào danh sách cảnh báo đỏ mọi cụm cửa hàng có biên lợi nhuận dưới 12%. Nếu 4 cụm A, B, C, D lần lượt đạt 19,2%, 14,5%, 11,4% và 9,8%, AI Agent phải lọc ra danh sách cảnh báo đỏ gồm những cụm nào?",
        "correct": "Đưa chính xác hai cụm C và D vào danh sách cảnh báo đỏ do có biên lợi nhuận dưới 12%",
        "distractors": [
            "Đưa cả ba cụm B, C và D vào danh sách cảnh báo đỏ vì đều thấp hơn mức kế hoạch 18%",
            "Chỉ đưa duy nhất cụm D vào danh sách cảnh báo đỏ vì có mức biên lợi nhuận dưới 10%",
            "Đưa toàn bộ bốn cụm A, B, C và D vào diện cảnh báo để rà soát đồng loạt toàn chuỗi",
        ],
        "exp_correct": "Đúng. Vì điều kiện lọc cảnh báo đỏ quy định rõ biên lợi nhuận gộp < 12%, nên chỉ cụm C (11,4%) và cụm D (9,8%) thỏa mãn bộ lọc này.",
        "exp_distractors": [
            "Sai. Vì cụm B đạt 14,5% tuy chưa đạt kế hoạch 18% nhưng vẫn cao hơn ngưỡng cắt cảnh báo đỏ 12%.",
            "Sai. Vì tự ý hạ ngưỡng cảnh báo từ 12% xuống 10% sẽ làm bỏ lọt cụm C (11,4%) đang suy giảm lợi nhuận nghiêm trọng.",
            "Sai. Vì cụm A (19,2%) đã vượt chỉ tiêu kế hoạch 18%, đưa vào danh sách cảnh báo đỏ sẽ làm nhiễu trọng tâm điều hành.",
        ],
    },
    {
        "stem": "Tại Thành phố Thủ Đức, cửa hàng MWG Võ Văn Ngân đang bán trung bình 10 chiếc điện thoại/ngày nhưng tồn kho chỉ còn 30 chiếc, trong khi cửa hàng MWG Quốc Lộ 13 gần đó chỉ bán 2 chiếc/ngày nhưng đang tồn tới 130 chiếc. Để đưa cửa hàng Võ Văn Ngân lên đúng mức tồn kho an toàn 15 ngày bán hàng, AI Agent nên đề xuất điều chuyển nội bộ bao nhiêu chiếc giữa hai điểm bán này?",
        "correct": "Điều chuyển 120 chiếc từ Quốc Lộ 13 sang Võ Văn Ngân để cân bằng tồn kho cả hai bên",
        "distractors": [
            "Điều chuyển toàn bộ 130 chiếc sang Võ Văn Ngân khiến điểm bán Quốc Lộ 13 về bằng không",
            "Điều chuyển ngược 20 chiếc từ Võ Văn Ngân sang Quốc Lộ 13 để gom hàng về một kho lớn",
            "Giữ nguyên tồn kho tại chỗ và đặt mua mới thêm 120 chiếc từ nhà phân phối bên ngoài",
        ],
        "exp_correct": "Đúng. Vì Võ Văn Ngân cần `15 * 10 = 150` chiếc (thiếu 120 chiếc so với 30 chiếc hiện có); chuyển 120 chiếc đi giúp Quốc Lộ 13 còn 10 chiếc (tương đương 5 ngày thay vì tồn đọng 65 ngày).",
        "exp_distractors": [
            "Sai. Vì rút sạch 130 chiếc sẽ đẩy cửa hàng Quốc Lộ 13 vào tình trạng đứt hàng hoàn toàn (0 chiếc tại quầy).",
            "Sai. Vì chuyển hàng từ nơi sắp cạn kho (3 ngày bán) sang nơi đang ứ đọng (65 ngày bán) làm trầm trọng thêm sai lệch cung cầu.",
            "Sai. Vì nhập mới 120 chiếc gây tốn kém vốn lưu động trong khi chi nhánh lân cận đang tồn đọng tới 65 ngày bán hàng.",
        ],
    },
    {
        "stem": "Khi triển khai AI Agent kết nối trực tiếp vào phân hệ cơ sở dữ liệu giao dịch của Thế Giới Di Động để tổng hợp báo cáo lúc 7 giờ sáng, quản trị viên hệ thống áp dụng cơ chế kiểm soát phạm vi truy cập dữ liệu (Read-only Data Guard) bằng cấu hình nào?",
        "correct": "Chỉ cấp tài khoản quyền đọc truy vấn và chặn hoàn toàn mọi lệnh ghi đè hay xóa bảng gốc",
        "distractors": [
            "Cấp toàn quyền quản trị cao nhất để AI Agent tự động sửa thẳng các hóa đơn sai giá vốn",
            "Cho phép AI Agent xóa trực tiếp các dòng giao dịch nghi ngờ trùng lặp ngay trên bảng ERP",
            "Tắt mật khẩu xác thực cơ sở dữ liệu vào khung giờ sáng để tăng tốc độ trích xuất báo cáo",
        ],
        "exp_correct": "Đúng. Vì cơ chế kiểm soát chỉ đọc (Read-only Data Guard) bắt buộc AI Agent chỉ được đọc dữ liệu nguồn, nghiêm cấm sửa đổi hay ghi đè cơ sở dữ liệu giao dịch gốc.",
        "exp_distractors": [
            "Sai. Vì cấp quyền sửa trực tiếp bảng giao dịch gốc vi phạm nghiêm trọng nguyên tắc bảo toàn dữ liệu kế toán và kiểm toán.",
            "Sai. Vì mọi thao tác xóa trực tiếp trên ERP đều bị cấm; bản ghi nghi vấn chỉ được tách sang phân vùng cách ly trên bản sao phân tích.",
            "Sai. Vì gỡ bỏ xác thực an ninh tạo lỗ hổng rò rỉ dữ liệu doanh nghiệp nghiêm trọng và trái ngược hoàn toàn với kiến trúc an toàn.",
        ],
    },
    # =========================================================================
    # CÂU 19 - 33: PHÂN TÍCH & CHẨN ĐOÁN (difficulty = 11)
    # =========================================================================
    {
        "stem": "Báo cáo tháng tại Thế Giới Di Động cho thấy doanh thu ngành hàng Phụ kiện tăng 12% so với tháng trước, nhưng tổng lợi nhuận gộp lại sụt giảm 5%. Kết quả khoan sâu từ AI Agent chỉ ra dòng pin sạc dự phòng giảm giá 35% tăng mạnh sản lượng, còn dòng ốp lưng biên lợi nhuận cao lại giảm 18% sản lượng. Chẩn đoán nào phản ánh đúng bản chất sự cố kinh doanh này?",
        "correct": "Chính sách khuyến mãi sâu kéo cơ cấu bán hàng lệch sang nhóm biên mỏng làm xói mòn lãi gộp",
        "distractors": [
            "Hệ thống máy tính tiền POS cộng sai tổng doanh thu thuần trên toàn bộ các cửa hàng bán lẻ",
            "Nhu cầu chung của thị trường phụ kiện sụt giảm toàn diện khiến khách ngừng mua sắm tại quầy",
            "Tốc độ tăng trưởng doanh thu 12% chứng tỏ chiến dịch giảm giá đã thành công mỹ mãn về lãi",
        ],
        "exp_correct": "Đúng. Vì doanh thu tăng nhờ bán nhiều sản phẩm giảm giá sâu có biên lợi nhuận thấp trong khi nhóm biên lợi nhuận cao sụt giảm, tạo hiệu ứng cơ cấu âm ăn mòn lãi gộp.",
        "exp_distractors": [
            "Sai. Vì số liệu đã được AI Agent kiểm chứng qua môi trường tính toán cô lập, đây là nghịch lý cơ cấu danh mục thực tế chứ không phải lỗi cộng máy.",
            "Sai. Vì tổng doanh thu vẫn tăng 12% và sản lượng pin sạc tăng mạnh, chứng tỏ sức mua chung không suy giảm mà bị dịch chuyển lệch hướng.",
            "Sai. Vì đánh giá thành công chỉ qua doanh thu bề nổi mà bỏ qua mức sụt giảm 5% lợi nhuận gộp là cái bẫy tăng trưởng ảo nguy hiểm.",
        ],
    },
    {
        "stem": "Một chuyên viên mới tại Thế Giới Di Động cấu hình công thức tính Giá trị đơn hàng trung bình (AOV) bằng cách lấy Doanh thu gộp chưa trừ chiết khấu chia cho số đơn hàng hoàn tất, khiến chỉ số AOV trên báo cáo cao hơn thực tế 14%. Hệ lụy phân tích nguy hiểm nhất của sai sót logic này là gì?",
        "correct": "Làm phóng đại sức chi tiêu thực của khách và che mờ mức độ bào mòn doanh thu do chiết khấu",
        "distractors": [
            "Làm giảm giả tạo tổng số lượng đơn hàng giao thành công của các chi nhánh trên hệ thống",
            "Làm tăng tự động giá vốn hàng bán COGS của từng mã sản phẩm trong kho dữ liệu kế toán",
            "Chỉ gây chênh lệch hình thức trình bày mà không ảnh hưởng tới quyết định ngân sách khuyến mãi",
        ],
        "exp_correct": "Đúng. Vì dùng doanh thu gộp thay vì doanh thu thuần khiến ban giám đốc tưởng lầm giỏ hàng thực thu vẫn cao, không nhận ra khuyến mãi đang làm thất thoát giá trị thực.",
        "exp_distractors": [
            "Sai. Vì sai sót nằm ở tử số (dùng doanh thu gộp thay vì doanh thu thuần), không làm thay đổi số đếm đơn hoàn tất ở mẫu số.",
            "Sai. Vì phép tính AOV sai ở tầng báo cáo không tác động ngược làm biến đổi định mức giá vốn COGS trong sổ kế toán.",
            "Sai. Vì sai lệch 14% AOV trực tiếp dẫn tới định giá sai ngưỡng đơn hàng tối thiểu khi thiết kế các gói ưu đãi bán kèm.",
        ],
    },
    {
        "stem": "Khi kiểm tra tệp kịch bản tính toán do một cộng tác viên thiết lập cho Thế Giới Di Động, trưởng nhóm DA phát hiện công thức biên lợi nhuận gộp đang viết là `(Net_Revenue - COGS) / COGS` thay vì chia cho `Net_Revenue`. Bẫy sai lệch toán học này sẽ gây ra hiện tượng gì trên bảng xếp hạng ngành hàng?",
        "correct": "Thổi phồng tỷ lệ phần trăm sinh lời, đặc biệt méo mó mạnh ở các nhóm phụ kiện giá vốn thấp",
        "distractors": [
            "Biến toàn bộ các ngành hàng đang có lãi thực tế thành con số biên lợi nhuận mang dấu âm",
            "Cho ra kết quả hoàn toàn trùng khớp với công thức chuẩn nên không làm đổi thứ tự xếp hạng",
            "Khiến tổng doanh thu thuần toàn chuỗi sau khi cộng gộp bị hụt mất đúng bằng phần giá vốn",
        ],
        "exp_correct": "Đúng. Vì khi chia cho COGS nhỏ hơn doanh thu thuần (như phụ kiện giá vốn 40, bán 100 thì 60/40 = 150% thay vì 60%), con số phần trăm bị thổi phồng vượt cả 100%.",
        "exp_distractors": [
            "Sai. Vì khi doanh thu thuần lớn hơn COGS thì cả tử số lẫn mẫu số đều dương, kết quả không bị đổi sang dấu âm.",
            "Sai. Vì hai mẫu số `COGS` và `Net_Revenue` khác nhau hoàn toàn, dẫn tới biên độ lệch phi tuyến tính rất lớn giữa các ngành hàng.",
            "Sai. Vì lỗi nằm ở công thức tính tỷ lệ phần trăm biên lợi nhuận, không can thiệp vào phép cộng tổng doanh thu thuần.",
        ],
    },
    {
        "stem": "Trong buổi chạy thử nghiệm tại Thế Giới Di Động, một sinh viên tắt quyền gọi môi trường tính toán cô lập (Sandbox) và yêu cầu mô hình ngôn ngữ đọc trực tiếp bảng văn bản 40 dòng để nhẩm tổng doanh thu toàn chuỗi. Rủi ro kỹ thuật cốt lõi nào sẽ xảy ra?",
        "correct": "Mô hình ngôn ngữ sinh số liệu ước lượng theo xác suất từ vựng gây sai số bịa đặt tài chính",
        "distractors": [
            "Hệ thống cơ sở dữ liệu nguồn ERP lập tức bị xóa trắng toàn bộ lịch sử giao dịch bán lẻ",
            "Tệp dữ liệu CSV trên ổ cứng tự động bị mã hóa sang định dạng nhị phân không thể mở lại",
            "Kết quả phép cộng vẫn luôn chính xác tuyệt đối nhưng tốc độ phản hồi chậm hơn vài phút",
        ],
        "exp_correct": "Đúng. Vì bản chất mô hình ngôn ngữ dự đoán từ tiếp theo dựa trên xác suất chứ không thực hiện phép cộng đại số xác định, dẫn đến hiện tượng bịa đặt số liệu.",
        "exp_distractors": [
            "Sai. Vì việc đọc văn bản và tính nhẩm trong hội thoại không phát sinh bất kỳ lệnh xóa nào tác động vào hệ thống ERP nguồn.",
            "Sai. Vì không gọi công cụ tính toán hoàn toàn không làm biến đổi hay mã hóa định dạng tệp CSV gốc trên máy.",
            "Sai. Vì tính nhẩm qua văn bản của mô hình ngôn ngữ trên nhiều dòng số thực rất dễ sai lệch hàng chục triệu đồng chứ không thể chính xác tuyệt đối.",
        ],
    },
    {
        "stem": "Báo cáo tổng hợp của Thế Giới Di Động ghi nhận tổng doanh thu toàn chuỗi là 9.800 triệu đồng, nhưng khi cộng doanh thu của 3 miền Bắc, Trung, Nam trên cùng trang báo cáo lại chỉ đạt 9.150 triệu đồng. Nguyên nhân kỹ thuật nào trong luồng điều phối giải thích hợp lý nhất sự bất nhất này?",
        "correct": "Bước phân nhóm theo miền làm rơi các dòng khuyết mã vùng và thiếu chốt đối soát tổng kiểm tra",
        "distractors": [
            "Môi trường tính toán cô lập thực hiện phép cộng số nguyên bị sai lệch ngẫu nhiên mỗi lần chạy",
            "Doanh thu toàn chuỗi luôn bắt buộc phải cao hơn tổng các vùng do quy ước kế toán bán lẻ",
            "Cổng phê duyệt của con người tự động trừ bớt 650 triệu đồng phí vận hành khỏi bảng vùng",
        ],
        "exp_correct": "Đúng. Vì khi nhóm theo cột `region`, các bản ghi trống hoặc sai chuẩn mã vùng bị loại ngầm khỏi bảng con, và việc thiếu chốt đối soát tổng (Control Total Check) khiến lỗi lọt lên báo cáo.",
        "exp_distractors": [
            "Sai. Vì công cụ tính toán số học trong môi trường cô lập (Deterministic Sandbox) không bao giờ cộng sai ngẫu nhiên cùng một tập số.",
            "Sai. Vì theo nguyên tắc toàn vẹn kế toán, tổng các bộ phận cấu thành đầy đủ phải bằng đúng 100% tổng toàn công ty.",
            "Sai. Vì cổng phê duyệt của con người (Human-in-the-loop) là bước rà soát xác nhận chứ không tự động trừ ngầm số liệu vùng.",
        ],
    },
    {
        "stem": "Thay vì tách thành 5 gói kỹ năng độc lập (`data_profiling`, `data_cleaning`, `kpi_calculation`, `diagnostic_analysis`, `report_generation`), một kỹ sư gom tất cả hướng dẫn vào một câu lệnh khổng lồ duy nhất cho AI Agent tại Thế Giới Di Động. Nhược điểm kiến trúc nghiêm trọng nhất của cách làm này là gì?",
        "correct": "Mất khả năng cô lập lỗi từng chặng, khó tái sử dụng mô-đun và dễ bỏ sót điểm chốt kiểm tra",
        "distractors": [
            "Làm cho tệp CSV đầu vào tự động nhân đôi dung lượng lưu trữ sau mỗi lần thực thi lệnh",
            "Ngăn cản hoàn toàn khả năng xuất văn bản định dạng bảng biểu tiếng Việt có dấu chuẩn xác",
            "Buộc hệ thống phải mua thêm giấy phép phần mềm ERP mới cho từng cửa hàng bán lẻ trên phố",
        ],
        "exp_correct": "Đúng. Vì thiết kế nguyên khối làm mất ranh giới kiểm soát đầu vào - đầu ra giữa các bước, khi số liệu cuối sai rất khó truy vết lỗi nằm ở khâu làm sạch hay tính toán.",
        "exp_distractors": [
            "Sai. Vì việc gộp câu lệnh điều phối không hề ghi nối thêm dữ liệu vào tệp CSV nguồn nên không làm nhân đôi dung lượng.",
            "Sai. Vì khả năng xuất bảng tiếng Việt không phụ thuộc vào việc tách một hay năm gói kỹ năng điều phối.",
            "Sai. Vì kiến trúc chia tách kỹ năng nằm ở tầng ứng dụng AI Agent, hoàn toàn độc lập với chi phí giấy phép hệ thống ERP.",
        ],
    },
    {
        "stem": "Khi kiểm tra bảng kết quả của một cửa hàng Thế Giới Di Động, chuyên viên phát hiện dòng giao dịch mã đơn `MWG_904` có doanh thu thuần 15 triệu đồng, giá vốn COGS 18 triệu đồng nhưng cột biên lợi nhuận gộp lại hiển thị `+20,0%`. Điểm chốt kiểm tra nào đã bị cấu hình thiếu hoặc sai?",
        "correct": "Thiếu chốt kiểm tra tính hợp lý cảnh báo giá vốn vượt doanh thu và lỗi trị tuyệt đối công thức",
        "distractors": [
            "Thiếu chốt kiểm tra tên cột đầu vào dẫn đến việc hệ thống không đọc được tệp dữ liệu nguồn",
            "Thiếu quyền ghi đè vào cơ sở dữ liệu gốc để tự động hạ giá vốn xuống dưới mười lăm triệu",
            "Thiếu biểu đồ tròn trực quan hóa cơ cấu ngành hàng trong tệp báo cáo tổng hợp cuối ngày",
        ],
        "exp_correct": "Đúng. Vì khi giá vốn lớn hơn doanh thu (18 > 15), lợi nhuận gộp thực tế là âm 3 triệu (-20%); việc hiện +20% chứng tỏ công thức dùng nhầm trị tuyệt đối và thiếu chốt kiểm tra tính hợp lý (Sanity Check).",
        "exp_distractors": [
            "Sai. Vì hệ thống đã đọc được con số 15 triệu và 18 triệu nên bước đọc lược đồ cột đầu vào không bị lỗi.",
            "Sai. Vì tự ý sửa hạ giá vốn gốc là hành vi làm giả số liệu tài chính, vi phạm nghiêm ngặt nguyên tắc chỉ đọc (Read-only Data Guard).",
            "Sai. Vì vẽ thêm biểu đồ tròn không giúp phát hiện lỗi dấu âm dương trong công thức tính biên lợi nhuận dòng đơn lẻ.",
        ],
    },
    {
        "stem": "Giám đốc Kinh doanh Thế Giới Di Động hỏi: 'Làm sao tối ưu tồn kho cuối năm để tăng lợi nhuận?'. Chuyên viên DA dán nguyên văn câu hỏi này cho AI Agent mà không áp dụng khung B2A để định nghĩa công thức số ngày tồn kho và ngưỡng cắt. Kết quả đầu ra thường mắc khuyết điểm gì?",
        "correct": "Trả về các lời khuyên lý thuyết sáo rỗng, thiếu hẳn bằng chứng định lượng gắn với mã cửa hàng",
        "distractors": [
            "Trả về chính xác danh sách các mã SKU cần điều chuyển kèm số lượng từng chi nhánh cụ thể",
            "Tự động kết nối kho trung tâm để xuất phiếu điều chuyển hàng hóa hợp lệ ngay trong đêm",
            "Xóa sạch các cột dữ liệu doanh thu trong tệp CSV do không tìm thấy từ khóa trùng khớp",
        ],
        "exp_correct": "Đúng. Vì câu hỏi quản trị gốc mang tính trừu tượng; nếu bỏ qua khung B2A không chỉ định chỉ số, công thức và chiều cắt, AI chỉ liệt kê lý thuyết chung chung.",
        "exp_distractors": [
            "Sai. Vì khi chưa định nghĩa công thức số ngày tồn kho khả dụng và ngưỡng 7 - 45 ngày, AI không có tiêu chí toán học để lọc đúng SKU.",
            "Sai. Vì AI Agent không có quyền tự động phát lệnh xuất kho vật lý khi chưa qua tính toán và cổng phê duyệt của con người.",
            "Sai. Vì câu hỏi chung chung chỉ dẫn đến phản hồi văn bản mơ hồ chứ không kích hoạt lệnh xóa cột dữ liệu.",
        ],
    },
    {
        "stem": "Trong quy trình 6 chặng tại Thế Giới Di Động, giả sử bộ điều phối bỏ qua Chặng 2 (Hồ sơ hóa & Làm sạch) và đẩy thẳng tệp giao dịch thô còn lẫn các dòng ghi đúp mã đơn sang Chặng 4 (Tính KPI & Chẩn đoán). Sai lệch dây chuyền nào sẽ phát sinh?",
        "correct": "Tổng doanh thu và sản lượng bán bị tính trùng làm sai lệch hoàn toàn tốc độ bán và tồn kho",
        "distractors": [
            "Các dòng ghi đúp sẽ tự động triệt tiêu lẫn nhau khi thực hiện phép chia tỷ suất lợi nhuận",
            "Chỉ ảnh hưởng nhẹ đến định dạng phông chữ của tệp văn bản báo cáo ở chặng xuất bản cuối",
            "Giúp rút ngắn một nửa thời gian chạy mà vẫn giữ nguyên độ chính xác của quyết định nhập hàng",
        ],
        "exp_correct": "Đúng. Vì bản ghi trùng mã đơn làm phồng ảo doanh thu và tốc độ bán trung bình ngày, kéo theo số ngày tồn kho khả dụng bị tính thấp giả tạo gây nhập hàng dư thừa.",
        "exp_distractors": [
            "Sai. Vì bản ghi trùng lặp chỉ xuất hiện ở một số đơn hàng nhất định nên làm méo tỷ trọng ngành hàng chứ không tự triệt tiêu.",
            "Sai. Vì đây là sai lệch dữ liệu gốc nghiêm trọng làm hỏng toàn bộ kết luận kinh doanh chứ không phải lỗi trình bày văn bản.",
            "Sai. Vì nhanh hơn nhưng đầu ra sai số học sẽ dẫn tới quyết định nhập hàng sai lầm gây ứ đọng vốn lớn cho MWG.",
        ],
    },
    {
        "stem": "Theo chuẩn kiểm soát của gói kỹ năng `data_cleaning` tại Thế Giới Di Động, điểm chốt chất lượng quy định tỷ lệ dòng bị cách ly không vượt trần 5%. Trong phiên chạy sáng thứ Hai, tỷ lệ dòng bị cách ly vọt lên 22% do đổi cấu trúc mã chi nhánh từ ERP. Phản ứng chuẩn của hệ thống phải là gì?",
        "correct": "Kích hoạt ngắt luồng an toàn, tạm dừng xuất báo cáo và gửi cảnh báo cho chuyên viên kiểm tra",
        "distractors": [
            "Âm thầm loại bỏ hết 22% số dòng đó rồi vẫn gửi báo cáo doanh thu thiếu cho Ban Giám đốc",
            "Tự động nâng ngưỡng trần cách ly lên 30% để luồng phân tích luôn báo cáo trạng thái thành công",
            "Gán bừa toàn bộ 22% dòng lỗi vào chi nhánh trụ sở chính để tổng doanh thu không bị hụt",
        ],
        "exp_correct": "Đúng. Vì khi tỷ lệ lỗi vượt xa ngưỡng an toàn 5% (lên 22%), dữ liệu còn lại không còn đại diện đầy đủ cho toàn chuỗi nên phải dừng luồng để xử lý lỗi cấu trúc.",
        "exp_distractors": [
            "Sai. Vì loại bỏ 22% giao dịch sẽ làm tổng doanh thu báo cáo sụt giảm giả tạo, gây hoang mang và quyết định sai cho lãnh đạo.",
            "Sai. Vì tự nới trần kiểm soát để lấy trạng thái xanh là hành vi vô hiệu hóa chốt chặn chất lượng dữ liệu.",
            "Sai. Vì gán khống doanh thu lỗi vào một chi nhánh làm méo mó hoàn toàn bảng đánh giá hiệu suất theo cửa hàng và khu vực.",
        ],
    },
    {
        "stem": "Một đề xuất cải tiến tại Thế Giới Di Động muốn cho phép AI Agent tự động sửa lại cột `actual_revenue_mil` ngay trên cơ sở dữ liệu ERP mỗi khi phát hiện doanh thu thấp bất thường so với mục tiêu. Đứng ở góc độ quản trị rủi ro hệ thống, vì sao đề xuất này hoàn toàn sai lầm?",
        "correct": "Phá vỡ tính toàn vẹn chứng từ gốc, xóa dấu vết kiểm toán và biến biến động thật thành số giả",
        "distractors": [
            "Làm tốn thêm vài giây xử lý mạng nội bộ vào khung giờ cao điểm buổi sáng tại văn phòng",
            "Khiến các giám đốc chi nhánh nhận được thông báo hoàn thành vượt mức chỉ tiêu quá sớm",
            "Chỉ áp dụng được cho tệp Excel chứ cơ sở dữ liệu SQL không hỗ trợ câu lệnh cập nhật dòng",
        ],
        "exp_correct": "Đúng. Vì doanh thu thấp hơn mục tiêu là thực tế kinh doanh cần chẩn đoán chứ không phải lỗi cần sửa; ghi đè ERP sẽ làm hỏng sổ cái kế toán và mất khả năng hậu kiểm.",
        "exp_distractors": [
            "Sai. Vì vấn đề cốt tử nằm ở tính liêm chính dữ liệu tài chính và kiểm soát nội bộ chứ không phải vài giây độ trễ mạng.",
            "Sai. Vì con số hoàn thành chỉ tiêu sau khi tự sửa là số liệu ngụy tạo, không phản ánh kết quả kinh doanh thực chất.",
            "Sai. Vì về mặt kỹ thuật SQL hoàn toàn có lệnh cập nhật, nhưng về mặt quản trị an toàn dữ liệu thì bắt buộc phải chặn quyền đó.",
        ],
    },
    {
        "stem": "Để trả lời câu hỏi của Ban Giám đốc Thế Giới Di Động về tỷ suất lợi nhuận gộp 3 ngành hàng trong tuần, một chuyên viên yêu cầu trích xuất thêm 38 cột thông tin cá nhân nhân viên bảo vệ, lịch trực vệ sinh và diện tích bãi giữ xe của 3.000 cửa hàng. Sai lầm phương pháp luận ở đây là gì?",
        "correct": "Rơi vào bẫy thu thập dữ liệu dư thừa không gắn với chỉ số mục tiêu và đòn bẩy trong khung B2A",
        "distractors": [
            "Trích xuất càng nhiều trường không liên quan thì độ chính xác của công thức COGS càng tăng cao",
            "Vi phạm quy tắc làm tròn số thập phân trong môi trường tính toán số học cô lập của hệ thống",
            "Làm cho tỷ suất lợi nhuận gộp của ngành hàng Điện thoại tự động tăng thêm hai điểm phần trăm",
        ],
        "exp_correct": "Đúng. Vì khung B2A đòi hỏi chỉ trích xuất các trường phục vụ trực tiếp cho chỉ số mục tiêu (Target Metric), chỉ số dẫn dắt (Driver Metrics) và chiều cắt (Dimensions); gom dữ liệu thừa gây nhiễu hệ thống.",
        "exp_distractors": [
            "Sai. Vì công thức tính lợi nhuận gộp chỉ phụ thuộc doanh thu thuần và COGS, thêm cột lịch trực vệ sinh không hề tăng độ chính xác.",
            "Sai. Vì việc lấy dư cột dữ liệu thuộc lỗi xác định phạm vi bài toán, không liên quan tới quy tắc làm tròn số học.",
            "Sai. Vì các cột diện tích bãi xe hay lịch trực không tham gia vào phép tính biên lợi nhuận nên không làm tăng kết quả.",
        ],
    },
    {
        "stem": "Khi rà soát nhật ký tiến trình thực thi (Execution Trace) của AI Agent tại Thế Giới Di Động, sinh viên thấy bước gọi công cụ lập trình (Python Tool) báo lỗi `FileNotFoundError` do sai đường dẫn tệp CSV, nhưng ngay bước sau AI vẫn xuất ra một bảng tổng hợp doanh thu tròn trịa. Chuyên viên kiểm soát phải kết luận gì?",
        "correct": "Toàn bộ bảng số liệu là sản phẩm bịa đặt của mô hình ngôn ngữ và phải bác bỏ ngay lập tức",
        "distractors": [
            "AI Agent đã thông minh tự đọc dữ liệu bằng mắt thường không cần công cụ nên vẫn dùng tốt",
            "Chỉ cần chỉnh lại định dạng phông chữ bảng biểu rồi nộp thẳng báo cáo cho Ban Giám đốc",
            "Số liệu tổng toàn chuỗi vẫn đáng tin cậy, chỉ cần kiểm tra lại duy nhất tên các cửa hàng",
        ],
        "exp_correct": "Đúng. Vì khi công cụ đọc tệp thất bại, AI Agent không hề tiếp cận được dữ liệu thật; mọi con số xuất ra sau đó đều là ảo giác sinh văn bản nên tuyệt đối không có giá trị sử dụng.",
        "exp_distractors": [
            "Sai. Vì không mở được tệp nguồn nghĩa là không có dữ liệu đầu vào, AI không thể 'nhìn thấy' số liệu thật bên trong ổ đĩa.",
            "Sai. Vì nộp báo cáo chứa số liệu ảo giác cho cấp điều hành là vi phạm nghiêm trọng kỷ luật kiểm chứng dữ liệu.",
            "Sai. Vì toàn bộ từ tổng chuỗi đến chi tiết cửa hàng đều được tự bịa ra khi công cụ lỗi, không có bất kỳ con số nào tin cậy.",
        ],
    },
    {
        "stem": "Phân tích tệp `mwg_manual_reporting_workflow.csv` tại cụm cửa hàng miền Tây Thế Giới Di Động cho thấy ngành hàng Điện thoại chỉ đạt 72% kế hoạch doanh thu, đồng thời cột `stockout_rate_pct` vọt lên 19,5% trong khi lưu lượng khách hỏi mua tại quầy vẫn tăng cao. Nhận định chẩn đoán nào hợp lý nhất?",
        "correct": "Hụt doanh thu bắt nguồn chủ yếu từ tình trạng đứt hàng tại quầy làm lỡ cơ hội chốt đơn",
        "distractors": [
            "Khách hàng miền Tây đã mất hoàn toàn nhu cầu mua điện thoại nên cần đóng cửa bớt chi nhánh",
            "Nhân viên bán hàng tư vấn kém nên phải cắt giảm ngay ngân sách lương thưởng toàn khu vực",
            "Giá bán niêm yết quá rẻ khiến doanh thu cộng lại không đủ bù đắp chỉ tiêu kế hoạch tháng",
        ],
        "exp_correct": "Đúng. Vì khách hỏi mua vẫn tăng nhưng tỷ lệ đứt hàng lên tới 19,5%, chứng tỏ điểm nghẽn nằm ở khâu cung ứng phân bổ tồn kho không kịp đáp ứng cầu tại điểm bán.",
        "exp_distractors": [
            "Sai. Vì lưu lượng khách hỏi mua tại quầy vẫn tăng cao, bác bỏ giả thuyết nhu cầu thị trường suy giảm.",
            "Sai. Vì không có hàng trong kho để giao cho khách (OOS 19,5%) là lỗi chuỗi cung ứng chứ không phải lỗi kỹ năng tư vấn.",
            "Sai. Vì dữ liệu chỉ ra sự cố thiếu hụt hàng bán trực tiếp chứ không hề có bằng chứng hạ giá niêm yết quá mức.",
        ],
    },
    {
        "stem": "So sánh báo cáo bảng tính truyền thống với hệ thống phân tích tự chủ bằng AI Agent tại Thế Giới Di Động khi doanh số dòng máy tính bảng bất ngờ giảm 28% vào ngày thứ Tư, đâu là sự khác biệt cốt lõi nhất về năng lực phản ứng quản trị?",
        "correct": "Báo cáo tĩnh chỉ hiển thị mức giảm 28%, còn AI Agent tự khoan sâu tìm chi nhánh và SKU gây hụt",
        "distractors": [
            "Báo cáo tĩnh luôn cho kết quả số học chính xác hơn môi trường tính toán cô lập của AI Agent",
            "AI Agent tự động sửa con số giảm 28% thành tăng 5% để làm đẹp báo cáo gửi lãnh đạo",
            "Báo cáo tĩnh không cần nguồn dữ liệu đầu vào, còn AI Agent đòi hỏi nhập tay từng hóa đơn",
        ],
        "exp_correct": "Đúng. Vì báo cáo truyền thống dừng ở mô tả tĩnh (chuyện gì đã xảy ra), trong khi AI Agent Mức 3 tự lập kế hoạch khoan sâu đa chiều để tìm nguyên nhân gốc theo vùng, cửa hàng và SKU.",
        "exp_distractors": [
            "Sai. Vì bảng tính thủ công dễ dính lỗi sao chép công thức, còn môi trường cô lập (Sandbox) của AI Agent tính toán tất định chính xác 100%.",
            "Sai. Vì AI Agent tuân thủ tính trung thực dữ liệu để chẩn đoán sự cố chứ tuyệt đối không ngụy tạo số liệu tăng trưởng.",
            "Sai. Vì cả hai đều cần dữ liệu giao dịch nguồn, nhưng AI Agent kết nối tự động qua tầng tiếp nhận thay vì nhập tay.",
        ],
    },
    # =========================================================================
    # CÂU 34 - 45: SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6)
    # =========================================================================
    {
        "stem": "Để chấm dứt tình trạng chuyên viên Thế Giới Di Động mất 4 giờ mỗi sáng ghép bảng thủ công mà vẫn đảm bảo an toàn tuyệt đối cho cơ sở dữ liệu ERP, kiến trúc phối hợp 5 tầng nào cần được thiết kế trên Google Antigravity?",
        "correct": "Kết nối chỉ đọc ERP, bộ điều phối gọi kỹ năng tính trên môi trường cô lập, đối soát tổng rồi duyệt",
        "distractors": [
            "Cho mô hình ngôn ngữ truy cập thẳng quyền quản trị ERP, tự nhẩm tổng số liệu và gửi thư tự động",
            "Xuất thủ công 20 tệp bảng tính mỗi sáng, ghép tay rồi nhờ AI viết lời bình luận chung chung",
            "Bỏ qua toàn bộ bước kiểm tra cấu trúc và đối soát tổng để đẩy thẳng dữ liệu thô lên báo cáo",
        ],
        "exp_correct": "Đúng. Vì thiết kế này hội tụ đủ 5 tầng chuẩn mực: kết nối chỉ đọc (Read-only) an toàn, lập kế hoạch gọi kỹ năng mô-đun, tính toán tất định qua môi trường cô lập (Sandbox), đối soát tổng (Control Total) và cổng duyệt cuối.",
        "exp_distractors": [
            "Sai. Vì vi phạm đồng thời cả 3 chốt an toàn: cấp quyền ghi ERP, để mô hình tự nhẩm số liệu và bỏ qua cổng phê duyệt.",
            "Sai. Vì vẫn giữ nguyên nút thắt ghép bảng thủ công tốn hàng giờ mỗi sáng, chưa khai thác được kiến trúc tự chủ Mức 3.",
            "Sai. Vì triệt tiêu Tầng 5 kiểm soát đối soát sẽ đẩy rủi ro sai lệch dữ liệu thô thẳng tới bàn làm việc của Ban Giám đốc.",
        ],
    },
    {
        "stem": "Ban Điều hành Thế Giới Di Động muốn triển khai AI Agent đề xuất điều chỉnh mức chiết khấu khuyến mãi hàng tuần. Để kiểm soát rủi ro tài chính theo nguyên tắc Cổng phê duyệt của con người (Human-in-the-loop Gate), quy tắc phân luồng phê duyệt nào tối ưu nhất?",
        "correct": "Tự động xuất báo cáo phân tích, nhưng mọi đề xuất đổi giá hoặc ngân sách lớn phải chờ quản lý duyệt",
        "distractors": [
            "Ủy quyền cho AI Agent tự động áp giá giảm 40% lên toàn bộ kênh trực tuyến khi thấy tồn kho cao",
            "Bắt buộc Tổng Giám đốc phải ngồi duyệt thủ công từng dòng phép cộng của ba nghìn cửa hàng",
            "Tắt hoàn toàn bước xác nhận của con người ở mọi quyết định chiến lược để tối đa hóa tốc độ",
        ],
        "exp_correct": "Đúng. Vì thiết kế này vừa phát huy tốc độ tự động hóa phân tích dữ liệu, vừa giữ chốt chặn con người phê duyệt trước các quyết định tài chính và chiến lược trọng yếu.",
        "exp_distractors": [
            "Sai. Vì để AI tự ý hạ giá sâu trên diện rộng không qua kiểm duyệt có thể gây thiệt hại hàng chục tỷ đồng biên lợi nhuận.",
            "Sai. Vì các phép cộng số học đã có môi trường cô lập (Sandbox) và đối soát tổng (Control Total) tự động; bắt lãnh đạo cộng lại từng dòng là lãng phí nguồn lực.",
            "Sai. Vì loại bỏ hoàn toàn con người khỏi các quyết sách ngân sách lớn vi phạm quy tắc quản trị rủi ro vận hành cốt lõi.",
        ],
    },
    {
        "stem": "Khi thiết kế giao thức bàn giao dữ liệu giữa kỹ năng `data_cleaning` và kỹ năng `kpi_calculation` tại Thế Giới Di Động, cặp Điều kiện tiên quyết (Pre-conditions) và Điều kiện kết thúc (Post-conditions) nào đảm bảo tính chặt chẽ cao nhất?",
        "correct": "Đầu vào sạch khuyết và không trùng mã đơn; đầu ra khớp 100% tổng đối soát và biên độ hợp lý",
        "distractors": [
            "Đầu vào chấp nhận mọi dòng trống giá vốn; đầu ra cho phép biên lợi nhuận vượt trên hai trăm phần trăm",
            "Đầu vào chỉ cần đúng tên tệp văn bản; đầu ra chỉ cần đủ số lượng trang trình bày theo yêu cầu",
            "Đầu vào xóa bỏ các đơn hàng giá trị lớn; đầu ra làm tròn mọi con số về hàng trăm triệu đồng",
        ],
        "exp_correct": "Đúng. Vì `kpi_calculation` đòi hỏi dữ liệu đầu vào từ `data_cleaning` đã sạch lỗi trùng/khuyết bắt buộc, và kết thúc phải vượt qua chốt kiểm tra tính hợp lý (Sanity Check) lẫn chốt đối soát tổng (Control Total Check) 100%.",
        "exp_distractors": [
            "Sai. Vì trống giá vốn sẽ làm lỗi phép trừ lợi nhuận, còn biên lợi nhuận gộp bán lẻ vượt 200% là phi lý về mặt toán học.",
            "Sai. Vì chỉ kiểm tra tên tệp và số trang hoàn toàn bỏ ngỏ chất lượng dữ liệu bên trong và độ chuẩn xác của các chỉ số KPI.",
            "Sai. Vì xóa đơn hàng lớn và làm tròn thô bạo làm méo mó nghiêm trọng doanh thu thực tế của chuỗi cửa hàng.",
        ],
    },
    {
        "stem": "Trong quá trình xây dựng quy trình xử lý tệp giao dịch tại Thế Giới Di Động, chuyên viên phát hiện một số dòng có `actual_revenue_mil` âm hoặc thiếu `store_id`. Thiết kế quy tắc cách ly (Quarantine Rule) nào tuân thủ đúng chính sách bảo toàn dữ liệu?",
        "correct": "Giữ nguyên tệp gốc, tách các dòng bất thường sang tệp cách ly kèm mã lý do để kế toán đối chiếu",
        "distractors": [
            "Dùng tập lệnh xóa vĩnh viễn các dòng âm ngay trong tệp dữ liệu nguồn để làm sạch triệt để",
            "Tự động đổi dấu âm thành dấu dương và điền đại một mã cửa hàng bất kỳ vào ô bị khuyết thiếu",
            "Trộn chung các dòng lỗi vào phép tính trung bình toàn chuỗi mà không cần ghi nhận nhật ký",
        ],
        "exp_correct": "Đúng. Vì nguyên tắc không xóa dữ liệu (Zero-Deletion) và quy tắc cách ly (Quarantine Rule) yêu cầu giữ nguyên dữ liệu gốc, tách bản ghi dị biệt sang danh sách cách ly có gắn nhãn lỗi để hậu kiểm minh bạch.",
        "exp_distractors": [
            "Sai. Vì xóa vĩnh viễn bản ghi khỏi tệp gốc làm mất dấu vết các giao dịch hoàn trả đặc biệt hoặc lỗi đồng bộ cần tra soát.",
            "Sai. Vì tự ý đổi dấu âm thành dương và gán bừa mã cửa hàng sẽ tạo ra doanh thu khống cho chi nhánh được gán.",
            "Sai. Vì để lọt giá trị âm chưa kiểm chứng vào phép tính chung sẽ kéo tụt sai lệch doanh thu và biên lợi nhuận báo cáo.",
        ],
    },
    {
        "stem": "Trước mùa mua sắm Tết tại Thế Giới Di Động, Ban Giám đốc muốn giải bài toán: 'Tái cơ cấu tồn kho và gói khuyến mãi để nâng biên lợi nhuận gộp toàn chuỗi từ 16,5% lên 19,0%'. Thiết kế chuỗi tác vụ theo khung B2A nào khả thi và toàn diện nhất?",
        "correct": "Phân rã biên lãi và số ngày tồn kho theo SKU, lọc nhóm biên cao đứt hàng và thiết kế gói bán kèm",
        "distractors": [
            "Chỉ trích xuất tổng doanh thu toàn công ty năm ngoái rồi nhân đồng loạt thêm mười lăm phần trăm",
            "Yêu cầu tất cả ba nghìn cửa hàng ngừng toàn bộ chương trình khuyến mãi trên mọi dòng điện thoại",
            "Giao cho AI Agent viết bài quảng cáo truyền thông tết mà không cần phân tích dữ liệu giao dịch",
        ],
        "exp_correct": "Đúng. Vì giải pháp này chuyển hóa mục tiêu biên lợi nhuận (19,0%) thành các chỉ số dẫn dắt cụ thể (biên lãi từng SKU, DOI, tỷ lệ đứt hàng) để vừa điều chuyển kho vừa ghép gói bán kèm tối ưu lãi.",
        "exp_distractors": [
            "Sai. Vì nhân cơ học 15% trên tổng doanh thu năm cũ không bóc tách được cơ cấu sản phẩm hay giải quyết điểm nghẽn tồn kho.",
            "Sai. Vì cắt sạch khuyến mãi dịp Tết một cách cực đoan sẽ làm sụt giảm mạnh sản lượng tiêu thụ trước các đối thủ bán lẻ.",
            "Sai. Vì chỉ viết nội dung quảng cáo không giải quyết được bài toán phân tích dữ liệu tồn kho và cơ cấu biên lợi nhuận.",
        ],
    },
    {
        "stem": "Giả sử đội công nghệ thông tin của Thế Giới Di Động nâng cấp ERP vào ban đêm và đổi tên cột `actual_revenue_mil` thành `net_sales_vnd` mà chưa báo trước. Bạn cần thiết kế cơ chế phòng vệ nào ngay tại Chặng 1 và Chặng 2 của quy trình phân tích tự động?",
        "correct": "Thiết lập chốt kiểm tra lược đồ đầu vào, tự ngắt luồng ngay khi lệch tên cột và báo quản trị viên",
        "distractors": [
            "Cấu hình AI Agent tự đoán đại một cột số bất kỳ trong tệp để thay thế và xuất báo cáo bình thường",
            "Cho phép quy trình điền toàn bộ giá trị bằng không vào cột thiếu rồi gửi báo cáo doanh thu bằng không",
            "Lập trình để AI Agent tự đăng nhập ngược vào hệ thống ERP sửa lại tên cột về như phiên bản cũ",
        ],
        "exp_correct": "Đúng. Vì chốt kiểm tra lược đồ đầu vào (Input Schema Check) ngay đầu luồng giúp phát hiện tức thì sự thay đổi cấu trúc bảng, ngắt an toàn để tránh tính toán sai cột dữ liệu.",
        "exp_distractors": [
            "Sai. Vì tự đoán cột số bất kỳ có nguy cơ lấy nhầm cột số lượng bán hoặc mục tiêu kế hoạch làm doanh thu thực tế.",
            "Sai. Vì gửi báo cáo doanh thu toàn chuỗi bằng 0 vào buổi sáng sẽ gây báo động giả nghiêm trọng cho Ban Giám đốc.",
            "Sai. Vì AI Agent nghiêm cấm can thiệp sửa cấu trúc lược đồ của hệ thống ERP vận hành cốt lõi.",
        ],
    },
    {
        "stem": "Để đảm bảo độ tin cậy tuyệt đối cho tệp báo cáo kiến trúc phân tích `mwg_analytics_architecture_report.md` trước khi trình Ban Giám đốc Thế Giới Di Động, quy trình kiểm chứng chéo ba lớp nào cần được chuyên viên DA thiết lập?",
        "correct": "Kiểm tra nhật ký chạy công cụ cô lập, đối soát tổng kiểm tra toàn chuỗi và chọn mẫu 3 con số đối chiếu nguồn",
        "distractors": [
            "Chỉ kiểm tra lỗi chính tả tiếng Việt, căn lề bảng biểu đẹp mắt và đếm đủ số lượng tiêu đề mục",
            "Hỏi lại chính mô hình ngôn ngữ xem nó có tự tin với kết quả vừa viết ra hay không rồi nộp bài",
            "So sánh độ dài văn bản báo cáo hôm nay với hôm qua, nếu số từ tương đương nhau thì phê duyệt",
        ],
        "exp_correct": "Đúng. Vì kết hợp kiểm tra nhật ký thực thi (Execution Trace), đối soát tổng kiểm tra (Control Total) khớp 100% và truy vấn đối chiếu mẫu ngẫu nhiên với tệp gốc sẽ khóa chặt mọi rủi ro sai số.",
        "exp_distractors": [
            "Sai. Vì rà soát hình thức trình bày hoàn toàn không phát hiện được sai lệch công thức hay ảo giác số liệu bên trong.",
            "Sai. Vì mô hình ngôn ngữ thường trả lời rất tự tin ngay cả khi con số bị tính sai, không thể tự kiểm toán độc lập bằng lời nói.",
            "Sai. Vì độ dài câu chữ văn bản không có bất kỳ mối liên hệ nào với tính chính xác toán học của các chỉ số tài chính.",
        ],
    },
    {
        "stem": "Từ phát hiện thực chứng tại Thế Giới Di Động rằng ngành hàng Điện thoại chiếm 70% doanh thu nhưng biên lợi nhuận mỏng, còn Phụ kiện có biên lợi nhuận tới 42% nhưng doanh số thấp, giải pháp hành động nào nên được tích hợp vào kịch bản khuyến nghị của AI Agent?",
        "correct": "Thiết kế chính sách gợi ý gói phụ kiện ốp lưng, tai nghe biên lãi cao ngay khi khách chốt mua điện thoại",
        "distractors": [
            "Ngừng kinh doanh hoàn toàn ngành hàng Điện thoại để dồn toàn bộ mặt bằng sang chỉ bán phụ kiện",
            "Giảm giá bán lẻ ốp lưng và tai nghe xuống sát giá vốn để chạy đua sản lượng tương đương điện thoại",
            "Tăng giá bán niêm yết điện thoại cao hơn thị trường 25% để ép biên lợi nhuận tăng ngay lập tức",
        ],
        "exp_correct": "Đúng. Vì Điện thoại là sản phẩm phễu kéo lưu lượng khách lớn (70% doanh thu); bán kèm (Cross-selling) phụ kiện biên cao ngay tại quầy giúp nâng biên lợi nhuận gộp tổng hợp trên mỗi giỏ hàng.",
        "exp_distractors": [
            "Sai. Vì bỏ ngành hàng chủ lực Điện thoại sẽ đánh mất 70% doanh thu và mất luôn nguồn khách hàng tự nhiên đến cửa hàng mua phụ kiện.",
            "Sai. Vì hạ giá phụ kiện sát giá vốn sẽ phá hỏng lợi thế biên lợi nhuận 42% vốn có của ngành hàng này.",
            "Sai. Vì thị trường điện thoại cạnh tranh giá rất gay gắt, tăng giá 25% sẽ khiến khách hàng rời bỏ sang chuỗi đối thủ.",
        ],
    },
    {
        "stem": "Khi soạn thảo Bảng đặc tả bài toán phân tích kinh doanh (Business Analytics Brief) làm đầu vào chuẩn cho AI Agent trên Google Antigravity tại Thế Giới Di Động, cấu trúc thông tin nào giúp bộ điều phối vận hành chính xác nhất ngay từ lần chạy đầu tiên?",
        "correct": "Quy định rõ mục tiêu quyết định, danh sách trường đầu vào, công thức toán học tường minh và ngưỡng lọc",
        "distractors": [
            "Viết một đoạn văn kể chuyện dài về lịch sử hình thành tập đoàn mà bỏ trống công thức tính toán",
            "Chỉ liệt kê tên tệp dữ liệu nguồn và để AI Agent tự sáng tác chỉ số đo lường tùy theo ngữ cảnh",
            "Đưa sẵn các con số kết quả mong muốn vào câu lệnh để ép AI Agent tính sao cho khớp kỳ vọng",
        ],
        "exp_correct": "Đúng. Vì đặc tả rõ ràng bốn trụ cột (Goals, Input Fields, Calculation Metrics tường minh, Output Filters/Constraints) loại bỏ hoàn toàn sự mơ hồ khi AI lập kế hoạch.",
        "exp_distractors": [
            "Sai. Vì thông tin lịch sử dài dòng gây nhiễu ngữ cảnh trong khi thiếu công thức toán học khiến AI không biết chuẩn tính KPI.",
            "Sai. Vì để AI tự định nghĩa công thức dễ dẫn tới việc dùng doanh thu gộp thay cho doanh thu thuần hoặc tính sai mẫu số.",
            "Sai. Vì ép kết quả định sẵn vi phạm tính khách quan khoa học và biến quy trình phân tích thành hợp thức hóa định kiến.",
        ],
    },
    {
        "stem": "Nhằm tự động hóa khâu đề xuất điều chuyển hàng tồn kho điện thoại giữa các chi nhánh Thế Giới Di Động trong cùng tỉnh thành mà không làm phát sinh chi phí vận chuyển chéo bất hợp lý, thuật toán quy tắc nào nên được thiết kế cho gói kỹ năng chẩn đoán?",
        "correct": "Ghép cặp điểm bán tồn trên 45 ngày với điểm bán cùng cụm dưới 7 ngày, giữ lại lượng tồn tối ưu tại nguồn",
        "distractors": [
            "Chuyển ngẫu nhiên hàng hóa từ miền Bắc vào miền Nam bất kể khoảng cách địa lý và chi phí cước xe",
            "Rút toàn bộ 100% số máy đang có tại các cửa hàng bán chậm để dồn hết về một chi nhánh trung tâm",
            "Chỉ phát lệnh điều chuyển sau khi cửa hàng thiếu hàng đã cạn sạch kho bằng không suốt hai tuần lễ",
        ],
        "exp_correct": "Đúng. Vì ghép cặp nội vùng giữa nơi thừa (DOI > 45) và nơi sắp đứt hàng (DOI < 7) đồng thời giữ lại mức đệm an toàn cho nơi xuất giúp tối ưu cả vòng quay vốn lẫn chi phí vận tải.",
        "exp_distractors": [
            "Sai. Vì điều chuyển xuyên miền Bắc - Nam không kiểm soát khoảng cách sẽ đội chi phí vận chuyển vượt quá biên lợi nhuận máy.",
            "Sai. Vì rút sạch 100% hàng khiến các cửa hàng vùng ven không còn hàng trưng bày và mất khả năng phục vụ khách vãng lai.",
            "Sai. Vì chờ đứt hàng bằng 0 suốt 2 tuần mới chuyển là phản ứng quá muộn, làm mất doanh thu thực tế của chi nhánh.",
        ],
    },
    {
        "stem": "Ban Giám đốc Thế Giới Di Động chỉ có 5 phút đầu giờ sáng để đọc báo cáo tự động trước khi họp điều hành. Khi cấu hình kỹ năng `report_generation` theo nguyên tắc kim tự tháp Minto, cấu trúc trình bày nào mang lại hiệu quả ra quyết định cao nhất?",
        "correct": "Đặt tóm tắt kết luận trọng tâm và khuyến nghị khẩn lên đầu, theo sau là bảng số liệu đối soát minh chứng",
        "distractors": [
            "Trình bày tuần tự nhật ký kỹ thuật đọc tệp, mã lệnh làm sạch dài ba trang rồi mới nêu kết luận ở cuối",
            "Chỉ xuất duy nhất các bảng số thô hàng trăm dòng mà lược bỏ hoàn toàn phần nhận định và hành động",
            "Viết nhận định cảm tính thật ngắn gọn ở trang đầu và cắt bỏ hết mọi bảng số liệu minh chứng đi kèm",
        ],
        "exp_correct": "Đúng. Vì nguyên tắc kim tự tháp Minto (Minto Pyramid) đặt thông điệp điều hành cốt lõi và hành động ưu tiên ngay đầu báo cáo, kế tiếp là các nhánh luận điểm và bảng số liệu thực chứng nâng đỡ.",
        "exp_distractors": [
            "Sai. Vì đẩy chi tiết kỹ thuật lên đầu làm lãnh đạo mất thời gian tìm kiếm thông điệp chính trong quỹ thời gian 5 phút ngắn ngủi.",
            "Sai. Vì chỉ đổ bảng số thô hàng trăm dòng đẩy gánh nặng đọc hiểu và tìm điểm nghẽn ngược trở lại cho người quản lý.",
            "Sai. Vì kết luận không kèm bảng số liệu đối soát minh chứng sẽ thiếu cơ sở thuyết phục để lãnh đạo phê duyệt quyết sách.",
        ],
    },
    {
        "stem": "Trước đây phòng Kinh doanh và phòng Kế toán Thế Giới Di Động thường xuyên tranh cãi vì số liệu doanh thu thuần trên hai báo cáo lệch nhau. Giải pháp kiến trúc quản trị nào trên hệ thống AI Agent giải quyết tận gốc mâu thuẫn này?",
        "correct": "Chuẩn hóa một từ điển công thức duy nhất, chạy qua môi trường cô lập và lưu nhật ký kiểm toán từng bước",
        "distractors": [
            "Cho phép mỗi phòng ban tự viết câu lệnh tính toán riêng theo ý mình trên các bản sao dữ liệu rời rạc",
            "Lấy trung bình cộng số liệu của phòng Kinh doanh và phòng Kế toán để làm con số báo cáo hòa giải",
            "Giao quyền cho AI Agent tự động chọn con số nào cao hơn trong ngày để trình lên Hội đồng quản trị",
        ],
        "exp_correct": "Đúng. Vì thống nhất một nguồn chân lý về từ điển dữ liệu và công thức chuẩn (Single Source of Truth), kết hợp môi trường cô lập (Sandbox) tất định và nhật ký kiểm toán giúp cả hai phòng đối chiếu minh bạch 100%.",
        "exp_distractors": [
            "Sai. Vì duy trì các công thức tính riêng rẽ trên dữ liệu phân mảnh chính là nguyên nhân gốc gây ra sự bất đồng số liệu.",
            "Sai. Vì lấy trung bình cộng hai con số không đồng nhất chuẩn mực là phi nghiệp vụ kế toán và làm sai lệch báo cáo tài chính.",
            "Sai. Vì chọn số cao hơn theo cảm tính vi phạm nguyên tắc trung thực khách quan và tiềm ẩn rủi ro ghi nhận doanh thu ảo.",
        ],
    },
]


if __name__ == "__main__":
    print("Đang xuất bản Exit Quiz Session 01 (Thế Giới Di Động)...")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS, seed=101)

# -*- coding: utf-8 -*-
"""
build_exit_s06.py
Biên soạn mới hoàn toàn 45 câu hỏi Exit Quiz Session 06 - Thực hành xây dựng Business Diagnostic Agent
Doanh nghiệp xuyên suốt: Tập đoàn TH (TH True Milk)
Chuẩn 14 cột phẳng trên Exit quiz template.xlsx, seed=106.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da301"))
from da301_quiz_helper import save_exit_quiz_14col

OUT_PATH = (
    str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 06 - Thực hành xây dựng Business Diagnostic Agent/Quiz/DA301_S06_Exit_Quiz.xlsx")
)

QUESTIONS_S06 = [
    # ==================== CÂU 1 - 18: VẬN DỤNG (difficulty = 10) ====================
    {
        "stem": "Kết thúc quý kinh doanh, Tập đoàn TH ghi nhận doanh thu thực tế đạt 91,5 tỷ đồng so với mục tiêu ngân sách 100 tỷ đồng. Khi cấu hình AI Agent tính toán chỉ số biến động tổng thể ban đầu trong môi trường cô lập (Sandbox), cặp kết quả chênh lệch tuyệt đối và tỷ lệ phần trăm biến động nào sau đây là chính xác?",
        "correct": "Doanh thu hụt 8,5 tỷ đồng, tương ứng suy giảm âm 8,5% so với kế hoạch quý",
        "distractors": [
            "Doanh thu hụt 8,5 tỷ đồng, tương ứng mức suy giảm âm 9,29% so với kế hoạch quý",
            "Doanh thu tăng 8,5 tỷ đồng, tương ứng mức tăng trưởng dương 8,5% so với kỳ gốc",
            "Doanh thu hụt 9,5 tỷ đồng, tương ứng mức suy giảm âm 9,5% so với kế hoạch quý",
        ],
        "exp_correct": "Đúng. Vì chênh lệch tuyệt đối bằng thực tế trừ kế hoạch (91,5 - 100 = -8,5 tỷ đồng) và tỷ lệ biến động tính trên mẫu số kế hoạch (-8,5 / 100 = -8,5%).",
        "exp_distractors": [
            "Sai. Vì phương án này chia nhầm mức chênh lệch -8,5 tỷ đồng cho doanh thu thực tế 91,5 tỷ đồng thay vì mẫu số kế hoạch 100 tỷ đồng.",
            "Sai. Vì doanh thu thực tế 91,5 tỷ đồng thấp hơn mục tiêu 100 tỷ đồng nên biến động phải mang dấu âm chứ không phải tăng trưởng dương.",
            "Sai. Vì phép trừ số học 91,5 trừ 100 bằng âm 8,5 tỷ đồng chứ không phải âm 9,5 tỷ đồng.",
        ],
    },
    {
        "stem": "Tại TH True Milk, dòng Sữa tươi tiệt trùng nguyên chất 1 lít có đơn giá kế hoạch `Prior_Price` là 36.000 đồng/hộp nhưng đơn giá thực tế `Current_Price` giảm còn 34.000 đồng/hộp để kích cầu, với sản lượng tiêu thụ thực tế `Current_Volume` đạt 50.000 hộp. Theo công thức phân rã PVM trong bài thực hành, Hiệu ứng Giá bán (Price Effect) của dòng sản phẩm này bằng bao nhiêu?",
        "correct": "Làm giảm doanh thu 100 triệu đồng do mức giảm 2.000 đồng nhân sản lượng thực",
        "distractors": [
            "Làm tăng doanh thu 100 triệu đồng nhờ kích thích sản lượng bán ra trên toàn hệ thống",
            "Làm giảm doanh thu 90 triệu đồng do tính chênh lệch giá trên định mức sản lượng cũ",
            "Không làm thay đổi doanh thu vì mức giảm giá đã được bù đắp bởi biên lãi gộp chuẩn",
        ],
        "exp_correct": "Đúng. Vì theo công thức chuẩn `PE = (P_thuc_te - P_ke_hoach) * Q_thuc_te = (34.000 - 36.000) * 50.000 = -100.000.000` đồng (-100 triệu đồng).",
        "exp_distractors": [
            "Sai. Vì đơn giá thực tế thấp hơn đơn giá kế hoạch 2.000 đồng/hộp nên riêng phần Hiệu ứng Giá bán phải mang giá trị âm.",
            "Sai. Vì nhân mức giảm 2.000 đồng với 50.000 hộp thực tế cho kết quả âm 100 triệu đồng chứ không phải âm 90 triệu đồng.",
            "Sai. Vì mọi sự sụt giảm đơn giá bình quân thực tế đều tác động trực tiếp làm âm cấu phần Hiệu ứng Giá trong mô hình PVM.",
        ],
    },
    {
        "stem": "Trong bảng `thtruemilk_regional_sales.csv`, dòng Sữa chua ăn tự nhiên có sản lượng kỳ cơ sở `Prior_Volume` là 120.000 lốc, sản lượng thực tế `Current_Volume` giảm xuống 100.000 lốc, đơn giá kỳ cơ sở `Prior_Price` là 26.000 đồng/lốc và đơn giá kỳ này giữ nguyên. AI Agent tính ra Hiệu ứng Sản lượng (Volume Effect) là bao nhiêu?",
        "correct": "Âm 520 triệu đồng do hụt 20.000 lốc nhân với đơn giá kỳ cơ sở 26.000 đồng",
        "distractors": [
            "Âm 480 triệu đồng do khấu trừ thêm chi phí vận chuyển lạnh cho lượng hàng tồn",
            "Dương 520 triệu đồng nhờ tiết kiệm chi phí nguyên liệu cho 20.000 lốc giảm đi",
            "Âm 260 triệu đồng do chia đôi mức chênh lệch sản lượng giữa hai kỳ kinh doanh",
        ],
        "exp_correct": "Đúng. Vì Hiệu ứng Sản lượng `VE = (Q_thuc_te - Q_co_so) * P_co_so = (100.000 - 120.000) * 26.000 = -520.000.000` đồng.",
        "exp_distractors": [
            "Sai. Vì công thức Hiệu ứng Sản lượng doanh thu không trừ chi phí vận chuyển và tích số -20.000 nhân 26.000 không bằng -480 triệu.",
            "Sai. Vì sản lượng tiêu thụ giảm 20.000 lốc làm sụt giảm doanh thu nên giá trị đóng góp phải mang dấu âm.",
            "Sai. Vì công thức PVM nhân toàn bộ mức chênh lệch sản lượng -20.000 lốc với đơn giá gốc, không có phép chia đôi.",
        ],
    },
    {
        "stem": "Từ bảng danh mục `thtruemilk_product_master.csv`, một mã SKU sữa hạt cao cấp của TH True Milk có giá bán buôn quy chuẩn `Base_Price` là 52.000 đồng/lốc và giá thành sản xuất tiêu chuẩn `Std_Cost` là 31.000 đồng/lốc. Nếu khu vực miền Bắc tiêu thụ được 10.000 lốc theo đúng giá quy chuẩn, tổng lãi gộp thu về đạt bao nhiêu?",
        "correct": "Đạt 210 triệu đồng từ biên lãi đơn vị 21.000 đồng nhân 10.000 lốc bán ra",
        "distractors": [
            "Đạt 520 triệu đồng vì lấy toàn bộ doanh thu bán buôn làm tổng lợi nhuận gộp của kỳ",
            "Đạt 310 triệu đồng do nhân nhầm sản lượng tiêu thụ với giá thành sản xuất tiêu chuẩn",
            "Đạt 830 triệu đồng do cộng gộp cả giá bán buôn niêm yết với giá thành sản xuất chuẩn",
        ],
        "exp_correct": "Đúng. Vì biên lãi gộp đơn vị `Margin = Base_Price - Std_Cost` = 52.000 - 31.000 = 21.000 đồng/lốc; nhân với 10.000 lốc đạt 210 triệu đồng.",
        "exp_distractors": [
            "Sai. Vì 520 triệu đồng là tổng doanh thu gộp chưa trừ đi giá vốn sản xuất tiêu chuẩn của lô hàng.",
            "Sai. Vì 310 triệu đồng là tổng giá thành sản xuất tiêu chuẩn (COGS) chứ không phải phần lãi gộp thu được.",
            "Sai. Vì lợi nhuận gộp được tính bằng doanh thu trừ giá vốn chứ không bao giờ cộng giá bán với giá thành.",
        ],
    },
    {
        "stem": "Khi thực hiện Nhiệm vụ 3 tại TH True Milk, dòng Sữa tươi thanh trùng tại khu vực miền Nam đạt doanh thu thực tế 18 tỷ đồng nhưng ghi nhận tỷ lệ quầy kệ trống hàng `OOS_Rate` lên tới 10% thời gian mở bán. Áp dụng đúng công thức định lượng trong bài thực hành, doanh số tiềm năng bị mất do đứt hàng bằng bao nhiêu?",
        "correct": "Mất 2,0 tỷ đồng do lấy 18 tỷ đồng nhân tỷ số giữa 0,10 và phần bù 0,90",
        "distractors": [
            "Mất 1,8 tỷ đồng do lấy trực tiếp doanh thu thực tế 18 tỷ đồng nhân thẳng với 10%",
            "Mất 1,62 tỷ đồng do lấy doanh thu thực tế nhân 10% rồi trừ tiếp phần hao hụt 10%",
            "Mất 2,2 tỷ đồng do cộng thêm định mức tồn kho an toàn vào tỷ lệ trống kệ thực tế",
        ],
        "exp_correct": "Đúng. Vì 18 tỷ đồng thu được chỉ trong 90% thời gian có hàng, nên doanh số bị mất = `18 * (0,10 / (1 - 0,10)) = 2,0` tỷ đồng.",
        "exp_distractors": [
            "Sai. Vì lấy 18 tỷ nhân thẳng 10% đã coi 18 tỷ là nhu cầu của 100% thời gian, làm đánh giá thấp thiệt hại thực tế 200 triệu đồng.",
            "Sai. Vì công thức chuẩn chia cho `(1 - OOS_Rate)` chứ không nhân thêm phần bù 0,90 ở tử số.",
            "Sai. Vì công thức ước tính doanh số mất do OOS không tự ý cộng thêm tỷ lệ tồn kho an toàn vào biến số thời gian trống kệ.",
        ],
    },
    {
        "stem": "Toàn Tập đoàn TH sụt giảm doanh thu 8,5 tỷ đồng trong quý vừa qua, trong đó riêng khu vực miền Nam sụt giảm 5,1 tỷ đồng so với ngân sách. Khi AI Agent tính chỉ số Tỷ trọng đóng góp vào tổng biến động (Contribution to Total Change) của khu vực miền Nam để khoanh vùng điểm nóng, kết quả đúng là bao nhiêu?",
        "correct": "Đóng góp 60% vào tổng mức sụt giảm doanh thu của toàn Tập đoàn TH trong quý",
        "distractors": [
            "Đóng góp 5,1% vào tổng mức sụt giảm doanh thu của toàn Tập đoàn TH trong quý",
            "Đóng góp 34% vào tổng mức sụt giảm doanh thu của toàn Tập đoàn TH trong quý",
            "Đóng góp 85% vào tổng mức sụt giảm doanh thu của toàn Tập đoàn TH trong quý",
        ],
        "exp_correct": "Đúng. Vì tỷ trọng đóng góp biến động = (-5,1 tỷ / -8,5 tỷ) * 100% = 60%, cho thấy miền Nam là tâm chấn chính cần ưu tiên xử lý.",
        "exp_distractors": [
            "Sai. Vì 5,1 tỷ đồng là giá trị tuyệt đối chia cho ngân sách 100 tỷ, không phải tỷ trọng đóng góp trên tổng mức giảm 8,5 tỷ.",
            "Sai. Vì phép chia -5,1 cho -8,5 bằng 0,60 (60%) chứ không phải 0,34 (34%).",
            "Sai. Vì 8,5 tỷ là mẫu số tổng chênh lệch toàn công ty, không thể quy đổi thành tỷ trọng 85% cho miền Nam.",
        ],
    },
    {
        "stem": "Theo mô hình cây chỉ số hiệu suất (KPI Driver Tree) áp dụng cho kênh đại lý truyền thống GT của TH True Milk, nếu một tỉnh có 400 đại lý hoạt động tích cực, trung bình mỗi đại lý đặt 5 đơn hàng trong tháng với giá trị đơn hàng trung bình AOV đạt 4,5 triệu đồng, tổng doanh thu tháng của tỉnh đó là bao nhiêu?",
        "correct": "Đạt 9,0 tỷ đồng nhờ nhân tích số điểm bán hoạt động, tần suất đặt hàng và AOV",
        "distractors": [
            "Đạt 1,8 tỷ đồng do chỉ lấy số lượng đại lý hoạt động nhân với giá trị AOV tháng",
            "Đạt 2,25 tỷ đồng do lấy tần suất đặt hàng nhân AOV nhưng chia đôi số lượng đại lý",
            "Đạt 900 triệu đồng do nhầm lẫn đơn vị hàng triệu đồng khi tổng hợp ba chỉ số gốc",
        ],
        "exp_correct": "Đúng. Vì theo cây KPI chuẩn: Tổng doanh thu = Số điểm bán hoạt động (400) * Tần suất đặt đơn (5) * AOV (4,5 triệu) = 9.000 triệu đồng = 9,0 tỷ đồng.",
        "exp_distractors": [
            "Sai. Vì phép tính 400 * 4,5 triệu = 1,8 tỷ đồng đã bỏ sót hoàn toàn thừa số tần suất đặt 5 đơn hàng/tháng của mỗi đại lý.",
            "Sai. Vì không có cơ sở nghiệp vụ nào chia đôi số lượng đại lý đang hoạt động thực tế khi nhân cây chỉ số doanh thu.",
            "Sai. Vì 2.000 đơn hàng nhân với 4,5 triệu đồng/đơn bằng 9.000 triệu đồng (9,0 tỷ đồng), lệch 10 lần so với 900 triệu đồng.",
        ],
    },
    {
        "stem": "Để AI Agent trên Google Antigravity kết hợp thông tin biên lãi gộp `Margin` từ tệp `thtruemilk_product_master.csv` vào từng dòng bán hàng của tệp `thtruemilk_regional_sales.csv` (50 bản ghi) mà không làm rơi rớt bản ghi doanh số nào, chuyên viên cần chỉ định phép nối bảng nào trong kịch bản tính toán?",
        "correct": "Thực hiện phép nối trái từ bảng doanh số vùng sang bảng danh mục sản phẩm qua mã SKU",
        "distractors": [
            "Thực hiện phép nối trái từ bảng danh mục sản phẩm sang bảng doanh số theo tên vùng",
            "Thực hiện phép nối chéo toàn bộ hai bảng không cần điều kiện khóa để lấy đủ cột",
            "Gộp dọc hai tệp dữ liệu nối tiếp nhau bằng hàm nối dòng rồi xóa các ô bị trống",
        ],
        "exp_correct": "Đúng. Vì nối trái (Left Join) lấy `thtruemilk_regional_sales.csv` làm bảng gốc theo khóa `Product_SKU = SKU` bảo toàn trọn vẹn 50 dòng giao dịch vùng.",
        "exp_distractors": [
            "Sai. Vì bảng danh mục sản phẩm không hề có cột tên vùng địa lý `Region` nên không thể nối theo khóa tên vùng.",
            "Sai. Vì nối chéo Đề-các không điều kiện sẽ nhân số dòng lên gấp bội (50 nhân số SKU), gây sai lệch hoàn toàn tổng doanh thu.",
            "Sai. Vì hai bảng có cấu trúc cột và ý nghĩa nghiệp vụ khác nhau nên phải kết nối ngang theo khóa `SKU`, không được nối dọc rồi xóa dòng trống.",
        ],
    },
    {
        "stem": "Sau khi lập bảng tổng hợp chéo hai chiều giữa 4 vùng địa lý và 3 kênh phân phối của TH True Milk (tạo thành 12 nút giao thoa), AI Agent áp dụng nguyên tắc cô lập Pareto 80/20 trong bước chẩn đoán. Hành động nào sau đây thể hiện đúng nguyên tắc này?",
        "correct": "Lọc ra 2 đến 3 nút giao thoa Vùng và Kênh đang chiếm gần 80% tổng mức hụt ngân sách",
        "distractors": [
            "Chia đều ngân sách khắc phục bằng nhau cho tất cả 12 nút giao thoa Vùng và Kênh bán",
            "Loại bỏ ngẫu nhiên 80% số bản ghi dữ liệu gốc để giảm thời gian chạy kịch bản lệnh",
            "Chỉ giữ lại các nút giao thoa đang vượt kế hoạch trên 20% để đưa vào báo cáo lỗi",
        ],
        "exp_correct": "Đúng. Vì nguyên lý Pareto 80/20 trong chẩn đoán kinh doanh tập trung cô lập số ít tâm chấn giao thoa (~20% số nút) gây ra phần lớn (~80%) mức suy giảm.",
        "exp_distractors": [
            "Sai. Vì chia đều nguồn lực cho cả 12 nút làm dàn trải chi phí vào những khu vực đang vận hành bình thường, trái ngược với tư duy trọng tâm Pareto.",
            "Sai. Vì nguyên tắc Pareto dùng để xếp hạng mức độ đóng góp biến động chứ tuyệt đối không phải cắt bỏ 80% dữ liệu đầu vào.",
            "Sai. Vì mục tiêu chẩn đoán thâm hụt ngân sách là tìm tâm chấn suy giảm nặng nhất chứ không phải chỉ chọn các điểm vượt kế hoạch.",
        ],
    },
    {
        "stem": "Tại vùng Tây Nguyên, kế hoạch doanh thu quý của TH True Milk giao là 8,0 tỷ đồng nhưng kết quả thực tế `Current_Revenue` chỉ đạt 6,8 tỷ đồng. Khi AI Agent tính chỉ số Tỷ lệ hoàn thành mục tiêu (% Target Achieved) và đối chiếu ngưỡng cảnh báo dưới 90%, kết quả phân loại nào là chuẩn xác?",
        "correct": "Đạt 85,0% kế hoạch quý và được xếp vào nhóm vùng kinh doanh mức báo động đỏ",
        "distractors": [
            "Đạt 117,6% kế hoạch quý và được xếp vào nhóm vùng kinh doanh hoàn thành vượt mức",
            "Đạt 92,0% kế hoạch quý và được xếp vào nhóm vùng kinh doanh tiệm cận mục tiêu",
            "Đạt 88,0% kế hoạch quý do lấy mức chênh lệch 1,2 tỷ đồng trừ lùi vào mốc chuẩn",
        ],
        "exp_correct": "Đúng. Vì tỷ lệ hoàn thành kế hoạch = (6,8 / 8,0) * 100% = 85,0%; mức này thấp hơn ngưỡng 90% nên thuộc diện báo động cần khoan sâu nguyên nhân.",
        "exp_distractors": [
            "Sai. Vì 117,6% là kết quả của phép chia ngược lấy kế hoạch 8,0 chia cho thực tế 6,8, đảo lộn hoàn toàn bản chất chỉ số KPI.",
            "Sai. Vì 6,8 chia 8,0 bằng 85,0% chứ không phải 92,0%, không thể xếp vào nhóm tiệm cận mục tiêu (90% - 100%).",
            "Sai. Vì mức hụt 1,2 tỷ đồng trên nền kế hoạch 8,0 tỷ đồng tương ứng hụt 15% (còn 85%), không được lấy 100 trừ trực tiếp số 12.",
        ],
    },
    {
        "stem": "Trong quý vừa qua tại kênh siêu thị MT của TH True Milk, tổng sản lượng bán ra giữ nguyên ở mức 200.000 đơn vị sản phẩm và đơn giá từng mã SKU không đổi, nhưng tỷ trọng nhóm Sữa hạt cao cấp (giá 52.000 đồng) giảm mạnh còn nhóm Sữa chua ăn (giá 26.000 đồng) tăng tương ứng. Mô hình PVM sẽ ghi nhận hiện tượng này vào cấu phần nào?",
        "correct": "Hiệu ứng Cơ cấu sản phẩm mang giá trị âm do dịch chuyển sang mặt hàng đơn giá thấp",
        "distractors": [
            "Hiệu ứng Giá bán mang giá trị âm vì giá niêm yết trên từng mã hàng đã bị cắt giảm",
            "Hiệu ứng Sản lượng mang giá trị âm vì tổng số đơn vị hàng bán ra toàn kênh bị giảm",
            "Cả ba hiệu ứng Giá bán, Sản lượng và Cơ cấu đều bằng không vì tổng sản lượng giữ nguyên",
        ],
        "exp_correct": "Đúng. Vì khi tổng sản lượng không đổi và giá bán riêng từng mã SKU giữ nguyên, sự sụt giảm doanh thu thuần túy đến từ Hiệu ứng Cơ cấu (Mix Effect < 0).",
        "exp_distractors": [
            "Sai. Vì đề bài nêu rõ đơn giá của từng mã SKU không hề thay đổi nên Hiệu ứng Giá bán riêng phần bằng 0.",
            "Sai. Vì tổng sản lượng tiêu thụ toàn kênh giữ nguyên ở mức 200.000 đơn vị nên tổng quy mô sản lượng không giảm.",
            "Sai. Vì tỷ trọng mặt hàng giá thấp tăng lên kéo đơn giá bình quân toàn giỏ hàng đi xuống, làm giảm tổng doanh thu thực tế.",
        ],
    },
    {
        "stem": "Khi cấu hình kỹ năng phân rã PVM cho AI Agent trên Google Antigravity để kiểm toán báo cáo của TH True Milk, điều kiện đối soát toàn vẹn số học nào bắt buộc phải thỏa mãn trước khi xuất bảng kết quả?",
        "correct": "Tổng cộng ba hiệu ứng Giá, Sản lượng và Cơ cấu bằng đúng chênh lệch doanh thu",
        "distractors": [
            "Tích số nhân của ba hiệu ứng Giá, Sản lượng và Cơ cấu phải bằng đúng doanh thu thực",
            "Giá trị tuyệt đối của Hiệu ứng Giá luôn phải lớn hơn tổng hai hiệu ứng còn lại",
            "Trung bình cộng của ba hiệu ứng PVM phải bằng không trong mọi kỳ báo cáo tài chính",
        ],
        "exp_correct": "Đúng. Vì bản chất toán học của mô hình phân rã PVM là phép tách tổng cộng tính: `PE + VE + ME = Current_Revenue - Prior_Revenue` (-8,5 tỷ đồng).",
        "exp_distractors": [
            "Sai. Vì PVM là mô hình phân rã tổng chênh lệch theo phép cộng đại số chứ không phải phép nhân ba hiệu ứng.",
            "Sai. Vì tùy theo thực tế kinh doanh, Hiệu ứng Sản lượng hoặc Cơ cấu hoàn toàn có thể lớn hơn Hiệu ứng Giá bán.",
            "Sai. Vì trung bình cộng của ba hiệu ứng bằng 1/3 mức biến động doanh thu chứ chỉ bằng 0 khi doanh thu không hề thay đổi.",
        ],
    },
    {
        "stem": "Trong Nhiệm vụ 3 tại TH True Milk, chuyên viên yêu cầu AI Agent vẽ biểu đồ thác nước (Waterfall Chart) giải trình chênh lệch từ mức Kế hoạch 100 tỷ đồng về mức Thực tế 91,5 tỷ đồng. Cách sắp xếp các cột thành phần nào trên biểu đồ giúp Tổng Giám đốc nắm bắt trực quan nhất?",
        "correct": "Đặt cột Kế hoạch đầu tiên, nối tiếp các cột sụt giảm rồi chốt bằng cột Thực tế",
        "distractors": [
            "Vẽ bốn biểu đồ tròn tách rời cho từng quý rồi ghép cạnh nhau không có trục tung số liệu",
            "Chỉ vẽ duy nhất hai cột Kế hoạch và Thực tế mà ẩn toàn bộ các cấu phần tăng giảm ở giữa",
            "Dùng biểu đồ phân tán hai biến để nối ngẫu nhiên mã sản phẩm với tên vùng kinh doanh",
        ],
        "exp_correct": "Đúng. Vì biểu đồ thác nước chuẩn mực bắt đầu từ cột mốc gốc (100 tỷ), hiển thị bậc thang đóng góp của OOS (-4,2 tỷ), Cơ cấu sản phẩm (-2,8 tỷ), Giá (-1,5 tỷ) dẫn tới cột cuối (91,5 tỷ).",
        "exp_distractors": [
            "Sai. Vì biểu đồ tròn không thể biểu diễn các cấu phần mang dấu âm làm suy giảm từ mục tiêu về thực tế.",
            "Sai. Vì chỉ vẽ hai cột đầu cuối chính là biểu đồ cột thông thường, làm mất hoàn toàn chức năng giải trình cầu nối nguyên nhân của biểu đồ thác nước.",
            "Sai. Vì biểu đồ phân tán dùng cho hai biến định lượng liên tục để xét tương quan, hoàn toàn sai mục đích phân rã biến động doanh thu.",
        ],
    },
    {
        "stem": "Vận dụng khung cấu trúc 4 thành phần của một nhận định có tính hành động (Phát hiện - Nguyên nhân - Hành động - Tác động) tại TH True Milk, câu khuyến nghị nào dưới đây đáp ứng đầy đủ cả 4 yếu tố chuẩn mực để đưa vào Báo cáo Chẩn đoán gửi Tổng Giám đốc?",
        "correct": "Kênh MT miền Nam hụt 4,2 tỷ do OOS sữa thanh trùng 12%; điều xe lạnh từ Nghệ An vào Bình Dương trong 30 ngày để thu hồi 3,8 tỷ",
        "distractors": [
            "Doanh thu kênh siêu thị MT miền Nam đang giảm khá nhiều nên các bộ phận cần cố gắng phối hợp bán hàng tốt hơn trong quý kế tiếp",
            "Tỷ lệ đứt hàng OOS sữa tươi thanh trùng tại khu vực phía Nam ghi nhận mức 12% trên tổng số siêu thị khảo sát trong quý vừa qua",
            "Đề nghị Phòng Tiếp thị tăng thêm ngân sách quảng cáo truyền hình cho tất cả các dòng sản phẩm sữa của tập đoàn trên khắp cả nước",
        ],
        "exp_correct": "Đúng. Vì câu này hội tụ đủ 4 thành phần: Phát hiện (hụt 4,2 tỷ kênh MT miền Nam), Nguyên nhân (OOS sữa thanh trùng 12%), Hành động (điều xe lạnh Nghệ An - Bình Dương trong 30 ngày) và Tác động (thu hồi 3,8 tỷ).",
        "exp_distractors": [
            "Sai. Vì nhận định hoàn toàn định tính mơ hồ ('giảm khá nhiều', 'cố gắng tốt hơn'), thiếu số liệu gốc rễ, thiếu đầu mối thực thi và tác động dự kiến.",
            "Sai. Vì đây mới chỉ dừng lại ở phần Phát hiện thống kê mô tả (Finding), hoàn toàn thiếu Hành động cụ thể và Tác động tài chính kỳ vọng.",
            "Sai. Vì đề xuất quảng cáo đại trà không gắn với nguyên nhân đứt gãy nguồn cung OOS và không lượng hóa được tác động KPI mục tiêu.",
        ],
    },
    {
        "stem": "Theo quy định kiểm soát chuỗi cung ứng tại TH True Milk trong bài thực hành, ngưỡng tỷ lệ thời gian quầy kệ trống hàng `OOS_Rate` nào được thiết lập để AI Agent tự động gắn cờ cảnh báo đứt gãy nguồn cung bất thường cho từng mã SKU?",
        "correct": "Các dòng sản phẩm có tỷ lệ trống kệ OOS vượt ngưỡng 8% thời gian mở bán",
        "distractors": [
            "Chỉ gắn cờ khi tỷ lệ trống kệ OOS chạm mức 100% tại toàn bộ 63 tỉnh thành phố",
            "Gắn cờ tất cả mặt hàng có tỷ lệ trống kệ OOS lớn hơn 0,01% trong một giờ cao điểm",
            "Chỉ lọc các dòng sản phẩm có biên lợi nhuận gộp âm bất kể tỷ lệ tồn kho thực tế",
        ],
        "exp_correct": "Đúng. Vì quy tắc chẩn đoán cung ứng tại TH True Milk xác định `OOS_Rate > 8%` là ngưỡng bất thường gây thất thoát doanh số nghiêm trọng cần can thiệp điều vận.",
        "exp_distractors": [
            "Sai. Vì đợi đến khi trống kệ 100% toàn quốc mới cảnh báo thì chuỗi cung ứng đã tê liệt hoàn toàn, mất khả năng phòng vệ sớm.",
            "Sai. Vì ngưỡng 0,01% quá nhạy với dao động xếp hàng lên kệ tức thời, tạo ra cảnh báo nhiễu tràn lan cho bộ phận điều phối.",
            "Sai. Vì bỏ qua chỉ số `OOS_Rate` sẽ khiến AI Agent bỏ lọt toàn bộ các mặt hàng chủ lực có lãi cao nhưng đang hết hàng trên kệ.",
        ],
    },
    {
        "stem": "Một dòng Sữa hạt óc chó của TH True Milk có giá thành tiêu chuẩn `Std_Cost` cố định là 28.000 đồng/lốc. Kỳ trước sản phẩm bán đúng giá niêm yết 40.000 đồng/lốc, nhưng kỳ này chiết khấu kênh MT làm đơn giá thực thu giảm còn 35.000 đồng/lốc. Tỷ suất lợi nhuận gộp trên doanh thu thuần của dòng hàng này đã biến động như thế nào?",
        "correct": "Giảm mạnh từ mức 30,0% ở kỳ trước xuống còn 20,0% trên doanh thu kỳ này",
        "distractors": [
            "Chỉ giảm nhẹ 5,0% tương ứng đúng với tỷ lệ phần trăm giảm giá bán ngoài quầy kệ",
            "Giữ nguyên ở mức 30,0% vì giá thành sản xuất tiêu chuẩn tại nhà máy không hề tăng",
            "Tăng từ 30,0% lên 35,0% nhờ doanh số tiêu thụ tại kênh siêu thị được mở rộng thêm",
        ],
        "exp_correct": "Đúng. Vì kỳ trước tỷ suất lãi gộp = `(40.000 - 28.000) / 40.000 = 30,0%`; kỳ này = `(35.000 - 28.000) / 35.000 = 20,0%` (sụt giảm tới 10 điểm phần trăm).",
        "exp_distractors": [
            "Sai. Vì đơn giá giảm từ 40.000 xuống 35.000 là giảm 12,5% giá bán nhưng ăn thẳng vào tử số lãi gộp đồng thời thu hẹp mẫu số doanh thu, làm biên lãi mất 10 điểm phần trăm.",
            "Sai. Vì dù `Std_Cost` giữ nguyên, đơn giá bán giảm làm phần lãi gộp mỗi lốc rơi từ 12.000 đồng xuống còn 7.000 đồng.",
            "Sai. Vì tỷ suất lợi nhuận gộp đơn vị phụ thuộc vào chênh lệch giữa đơn giá thực thu và giá vốn, giảm giá bán không thể làm tăng biên lãi đơn vị.",
        ],
    },
    {
        "stem": "Khi ra lệnh cho AI Agent trên Google Antigravity tạo ma trận khoan sâu hai chiều giữa Vùng địa lý (`Region`) và Kênh phân phối (`Sales_Channel`) từ tệp `thtruemilk_regional_sales.csv`, giá trị tổng hợp nào cần đặt vào ô giao thoa để xác định ngay 3 điểm nóng thâm hụt nặng nhất?",
        "correct": "Tổng chênh lệch doanh thu `Revenue_Variance` kèm tỷ lệ phần trăm lệch kế hoạch",
        "distractors": [
            "Số lượng ký tự văn bản trung bình của tên thương mại các dòng sản phẩm sữa tươi",
            "Mã bản ghi `Record_ID` lớn nhất xếp theo thứ tự bảng chữ cái của từng vùng miền",
            "Độ lệch chuẩn của mã định danh `Product_SKU` giữa bốn khu vực địa lý trọng điểm",
        ],
        "exp_correct": "Đúng. Vì tổng `Revenue_Variance` kết hợp `% lệch kế hoạch` tại mỗi ô giao thoa Vùng và Kênh giúp đo lường đồng thời quy mô tiền tệ tuyệt đối và mức độ suy giảm tương đối.",
        "exp_distractors": [
            "Sai. Vì độ dài chuỗi ký tự tên sản phẩm là siêu dữ liệu văn bản vô nghĩa trong phân tích hiệu suất tài chính.",
            "Sai. Vì `Record_ID` là khóa định danh kỹ thuật của dòng dữ liệu, không phản ánh doanh số hay mức độ thâm hụt ngân sách.",
            "Sai. Vì `Product_SKU` là biến phân loại định danh dạng chuỗi, không thể tính độ lệch chuẩn và không đo lường hiệu quả kinh doanh.",
        ],
    },
    {
        "stem": "Trong Nhiệm vụ 4 lập kế hoạch hành động 30-60-90 ngày cho TH True Milk nhằm xử lý mức hụt 8,5 tỷ đồng (gồm 4,2 tỷ do OOS, 2,8 tỷ do lệch cơ cấu sản phẩm và 1,5 tỷ do giảm giá), cách sắp xếp thứ tự ưu tiên theo mốc thời gian nào sau đây là hợp lý nhất về tốc độ tác động vận hành?",
        "correct": "30 ngày điều chuyển hàng trị OOS, 60 ngày cơ cấu lại giá sữa hạt, 90 ngày tự động cảnh báo tồn",
        "distractors": [
            "30 ngày xây lại nhà máy chế biến mới, 60 ngày đổi nhận diện thương hiệu, 90 ngày mới chuyển hàng",
            "Tạm dừng toàn bộ giao hàng kênh siêu thị MT trong 60 ngày đầu để chờ lắp xong phần mềm ERP mới",
            "Dồn cả 90 ngày chỉ để viết lại quy chế thưởng phạt nhân viên mà không điều phối lại nguồn cung",
        ],
        "exp_correct": "Đúng. Vì điều vận nguồn cung từ Nghệ An vào kho Bình Dương xử lý ngay điểm nghẽn lớn nhất (OOS 4,2 tỷ) trong 30 ngày, tiếp theo tối ưu chính sách giá và cơ cấu sản phẩm (60 ngày), rồi tích hợp cảnh báo tồn kho dài hạn (90 ngày).",
        "exp_distractors": [
            "Sai. Vì xây nhà máy mới không thể hoàn thành trong 30 ngày và việc trì hoãn điều chuyển hàng đến ngày 90 làm mất trắng doanh số cả quý tiếp theo.",
            "Sai. Vì dừng giao hàng kênh MT trong 60 ngày sẽ đẩy tỷ lệ OOS lên 100%, làm trầm trọng thêm mức thất thoát doanh thu và mất quầy kệ vào tay đối thủ.",
            "Sai. Vì nguyên nhân lớn nhất là đứt gãy cung ứng lạnh và lệch cơ cấu sản phẩm, chỉ sửa quy chế nhân sự sẽ không giải quyết được gốc rễ.",
        ],
    },

    # ==================== CÂU 19 - 33: PHÂN TÍCH (difficulty = 11) ====================
    {
        "stem": "Trong cuộc họp giao ban tại Tập đoàn TH, Phòng Bán hàng cho rằng doanh thu kênh siêu thị MT miền Nam giảm mạnh là do sức mua thị trường suy yếu, trong khi Khối Chuỗi cung ứng nghi ngờ do đứt gãy giao hàng lạnh. Khi AI Agent kiểm tra dữ liệu thấy đơn giá thực tế giữ nguyên, tốc độ bán trung bình mỗi ngày có hàng tăng 6% nhưng tỷ lệ trống kệ `OOS_Rate` vọt từ 2% lên 14%, kết luận chẩn đoán nào là xác đáng nhất?",
        "correct": "Bác bỏ giả thuyết sức mua yếu; nguyên nhân cốt lõi là đứt gãy cung ứng làm trống kệ siêu thị",
        "distractors": [
            "Xác nhận người tiêu dùng miền Nam đã ngừng ưa chuộng sữa tươi sạch nên cần hạ giá bán ngay",
            "Kết luận cả sức mua thị trường lẫn tốc độ tiêu thụ trên quầy kệ đều sụt giảm nghiêm trọng",
            "Quy kết lỗi hoàn toàn cho đội ngũ tiếp thị tại điểm bán vì không tung thêm phiếu giảm giá",
        ],
        "exp_correct": "Đúng. Vì tốc độ bán trong những ngày có hàng vẫn tăng +6% ở mức giá không đổi chứng tỏ nhu cầu người mua rất tốt; doanh số giảm thuần túy do 14% thời gian quầy kệ không có hàng để bán.",
        "exp_distractors": [
            "Sai. Vì sức mua thực tế khi có hàng vẫn tăng 6%, nếu hạ giá bán lúc đang thiếu hàng sẽ vừa mất thêm biên lợi nhuận vừa làm cháy hàng nhanh hơn.",
            "Sai. Vì số liệu tốc độ bán/ngày có hàng tăng 6% phủ định trực tiếp nhận định tốc độ tiêu thụ suy giảm.",
            "Sai. Vì tung thêm phiếu giảm giá khi quầy kệ đang trống hàng 14% sẽ gây bức xúc cho khách hàng mà không tạo ra thêm sản lượng thực.",
        ],
    },
    {
        "stem": "Báo cáo tổng hợp cấp Vùng của TH True Milk hiển thị khu vực miền Bắc đạt đúng 100% kế hoạch doanh thu quý (không biến động), khiến quản lý định bỏ qua không kiểm tra. Tuy nhiên, khi AI Agent chạy kỹ năng khoan sâu theo kênh phân phối, dữ liệu lộ ra kênh cửa hàng `TH True Mart` vượt kế hoạch +1,8 tỷ đồng trong khi kênh siêu thị MT hụt -1,8 tỷ đồng. Hiện tượng này cảnh báo bẫy phân tích nào?",
        "correct": "Bẫy bù trừ số tổng che khuất sự suy giảm cục bộ ở kênh phân phối thành phần",
        "distractors": [
            "Lỗi nhân bản bản ghi khi thực hiện kết nối bảng danh mục sản phẩm với bảng doanh số vùng",
            "Hiện tượng đa cộng tuyến hoàn hảo giữa biến số chi phí sản xuất và biến số đơn giá bán lẻ",
            "Sai số làm tròn số học dấu phẩy động của môi trường tính toán cô lập khi cộng các cột",
        ],
        "exp_correct": "Đúng. Vì hai biến động ngược chiều có cùng độ lớn (+1,8 tỷ và -1,8 tỷ) triệt tiêu nhau ở cấp tổng vùng (Aggregation Masking), nếu không khoan sâu đa chiều sẽ bỏ sót sự cố lớn tại kênh MT.",
        "exp_distractors": [
            "Sai. Vì lỗi nhân bản bản ghi (Fan-out) sẽ làm phình to bất thường tổng doanh thu chứ không tạo ra sự bù trừ đối xứng giữa hai kênh bán.",
            "Sai. Vì đa cộng tuyến là khái niệm giữa các biến độc lập trong mô hình hồi quy, không phải hiện tượng bù trừ tổng doanh thu phân cấp.",
            "Sai. Vì chênh lệch 1,8 tỷ đồng giữa hai kênh là biến động kinh doanh thực tế quy mô lớn, hoàn toàn không phải sai số làm tròn máy tính.",
        ],
    },
    {
        "stem": "Một sinh viên cấu hình công thức cho AI Agent ước tính doanh số bị mất do đứt hàng tại TH True Milk bằng phép tính giản đơn `Lost_Sales = Current_Revenue * OOS_Rate` thay vì `Current_Revenue * (OOS_Rate / (1 - OOS_Rate))`. Khi phân tích một dòng sữa tươi thanh trùng có doanh thu thực tế 14 tỷ đồng và `OOS_Rate = 30%`, sai lầm công thức này dẫn đến hệ quả định lượng nào?",
        "correct": "Đánh giá thấp thiệt hại tới 1,8 tỷ đồng do tính ra 4,2 tỷ thay vì mức đúng 6,0 tỷ",
        "distractors": [
            "Thổi phồng thiệt hại mất hàng thêm 1,8 tỷ đồng khiến nhà máy sản xuất dư thừa hàng tồn kho",
            "Cho ra kết quả hoàn toàn bằng nhau ở mức 4,2 tỷ đồng vì mẫu số phần bù không ảnh hưởng",
            "Làm cho giá trị doanh số bị mất chuyển sang dấu âm và triệt tiêu Hiệu ứng Sản lượng PVM",
        ],
        "exp_correct": "Đúng. Vì công thức đúng cho kết quả `14 * (0,3 / 0,7) = 6,0` tỷ đồng, còn công thức sai chỉ tính ra `14 * 0,3 = 4,2` tỷ đồng, làm ước tính thấp hơn thực tế 1,8 tỷ đồng.",
        "exp_distractors": [
            "Sai. Vì chia cho mẫu số `(1 - 0,3) = 0,7 < 1` luôn cho giá trị lớn hơn phép nhân trực tiếp, nên công thức sai bị ước tính thấp chứ không phải thổi phồng.",
            "Sai. Vì khi `OOS_Rate` lên tới 30%, sự khác biệt giữa chia cho 1 và chia cho 0,7 tạo ra độ lệch rất lớn (1,8 tỷ đồng).",
            "Sai. Vì với `0 < OOS_Rate < 1` và doanh thu dương, cả hai biểu thức đều nhận giá trị dương chứ không chuyển sang dấu âm.",
        ],
    },
    {
        "stem": "Khi kiểm toán kịch bản tính toán PVM của một nhóm sinh viên cho TH True Milk, giảng viên phát hiện nhóm tính `Price_Effect = (P1 - P0) * V0` và `Volume_Effect = (V1 - V0) * P0` mà không có thành phần tương tác chéo hay hiệu ứng cơ cấu, dẫn đến tổng các hiệu ứng bằng -8,18 tỷ đồng trong khi `Revenue_Variance` thực tế là -8,50 tỷ đồng. Khoảng lệch -0,32 tỷ đồng bắt nguồn từ lỗi kỹ thuật nào?",
        "correct": "Bỏ sót phần tương tác đồng thời giữa biến động giá và sản lượng trong công thức tách",
        "distractors": [
            "Do tệp dữ liệu CSV gốc bị lỗi bảng mã ký tự tiếng Việt ở cột tên thương mại của sản phẩm",
            "Do AI Agent sử dụng kiểu dữ liệu số thực thay vì kiểu chuỗi cho cột mã định danh sản phẩm",
            "Do biểu đồ thác nước tự động làm tròn các cột thành phần xuống hàng chục tỷ đồng gần nhất",
        ],
        "exp_correct": "Đúng. Vì theo đại số `(P1*V1 - P0*V0) = (P1 - P0)*V0 + (V1 - V0)*P0 + (P1 - P0)*(V1 - V0)`; nếu cả PE và VE cùng nhân với kỳ gốc `(V0, P0)` thì phần dư chéo `(P1 - P0)*(V1 - V0)` bị bỏ rơi.",
        "exp_distractors": [
            "Sai. Vì lỗi hiển thị phông chữ ở cột tên văn bản `Product_Name` không làm thay đổi phép nhân trừ trên các cột số học.",
            "Sai. Vì mã `Product_SKU` chứa chữ cái như `TH_MILK_01` vốn dĩ là kiểu chuỗi và không tham gia phép cộng đại số PVM.",
            "Sai. Vì lỗi phát sinh ngay từ công thức tính tổng trong bảng số liệu trước khi vẽ biểu đồ chứ không phải do hiển thị đồ thị.",
        ],
    },
    {
        "stem": "Tại khu vực miền Trung, một đại lý phân phối dòng Phô mai que tự nhiên của TH True Milk đề xuất giảm giá bán buôn từ 48.000 đồng xuống 38.000 đồng/hộp (biết giá thành chuẩn `Std_Cost` là 34.000 đồng/hộp) và báo cáo sản lượng tăng vọt 50% từ 4.000 lên 6.000 hộp. Phân tích chẩn đoán hiệu quả tài chính nào sau đây chỉ ra đúng cái bẫy của chương trình này?",
        "correct": "Doanh thu tăng thêm 36 triệu đồng nhưng tổng lợi nhuận gộp thực chất bị sụt giảm 32 triệu đồng",
        "distractors": [
            "Cả doanh thu thuần lẫn tổng lợi nhuận gộp đều tăng trưởng tương ứng 50% nhờ quy mô sản lượng",
            "Doanh thu giảm mạnh 40 triệu đồng nhưng tổng lợi nhuận gộp lại tăng gấp đôi nhờ tiết kiệm chi phí",
            "Biên lợi nhuận gộp đơn vị tăng từ 14.000 đồng lên 18.000 đồng mỗi hộp nhờ bán được số lượng lớn",
        ],
        "exp_correct": "Đúng. Vì kỳ gốc: Doanh thu = 192 triệu, Lãi gộp = 4.000 * (48.000 - 34.000) = 56 triệu. Kỳ giảm giá: Doanh thu = 228 triệu (+36 triệu), nhưng Lãi gộp = 6.000 * (38.000 - 34.000) = 24 triệu (hụt mất 32 triệu đồng lãi gộp).",
        "exp_distractors": [
            "Sai. Vì giảm giá 10.000 đồng/hộp đã cắt tới 71,4% biên lãi đơn vị (từ 14.000 xuống 4.000 đồng), mức tăng sản lượng 50% không đủ bù đắp.",
            "Sai. Vì doanh thu kỳ mới đạt 6.000 * 38.000 = 228 triệu đồng, cao hơn mức 192 triệu đồng kỳ gốc chứ không hề giảm.",
            "Sai. Vì khi `Std_Cost` giữ nguyên 34.000 đồng và giá bán hạ xuống 38.000 đồng, biên lãi đơn vị giảm còn 4.000 đồng chứ không tăng.",
        ],
    },
    {
        "stem": "Khi phân tích dữ liệu tháng 6 tại miền Bắc, AI Agent phát hiện các cửa hàng có treo băng rôn chiến dịch mùa hè ghi nhận doanh số Sữa chua uống men sống việt quất tăng 28% so với tháng 3, từ đó vội vã kết luận băng rôn quảng cáo mang lại 28% tăng trưởng. Là người thẩm định (Human-in-the-loop), bạn phát hiện lỗi suy luận nào của AI Agent?",
        "correct": "Bỏ qua biến nhiễu nhiệt độ nắng nóng mùa hè vốn tự thúc đẩy nhu cầu đồ uống giải khát",
        "distractors": [
            "Nhầm lẫn giữa phép nối bảng bên trái và phép nối bảng bên phải khi đọc tệp danh mục hàng",
            "Vi phạm quy tắc đặt tên tệp đầu ra định dạng văn bản trong môi trường làm việc cô lập",
            "Tính sai trung vị do tập dữ liệu có số lượng cửa hàng khảo sát là một con số nguyên chẵn",
        ],
        "exp_correct": "Đúng. Vì so sánh tháng 6 với tháng 3 chịu ảnh hưởng mạnh của biến nhiễu thời tiết mùa hè (Confounding Variable); muốn tách hiệu quả thực của băng rôn phải so sánh với nhóm cửa hàng đối chứng cùng trong tháng 6 không treo băng rôn.",
        "exp_distractors": [
            "Sai. Vì đây là sai lầm về logic suy diễn nhân quả từ tương quan thời gian chứ không phải lỗi cú pháp nối bảng dữ liệu.",
            "Sai. Vì quy cách đặt tên tệp xuất bản không liên quan đến sai lệch nhận định nguyên nhân tăng trưởng kinh doanh.",
            "Sai. Vì công thức tính trung vị với cỡ mẫu chẵn là chuẩn thống kê cơ bản, không phải nguyên nhân gây ngụy biện nhân quả mùa vụ.",
        ],
    },
    {
        "stem": "Trong quá trình tính đơn giá bình quân toàn Tập đoàn TH để phục vụ phân rã PVM cấp tổng công ty, một kịch bản lệnh bị lập trình sai bằng hàm `mean(Current_Price)` (cộng đơn giá các dòng bản ghi rồi chia cho 50) thay vì lấy `sum(Current_Revenue) / sum(Current_Volume)`. Sai sót này gây ra hậu quả phân tích nào khi các vùng có sản lượng tiêu thụ chênh lệch gấp 10 lần nhau?",
        "correct": "Làm méo mó đơn giá bình quân thực tế do đánh đồng trọng số giữa vùng bán ít và vùng bán nhiều",
        "distractors": [
            "Làm mất toàn bộ các dòng dữ liệu thuộc kênh thương mại điện tử trong bảng kết quả đầu ra",
            "Tự động nhân đôi số lượng mã sản phẩm trong tệp danh mục chuẩn của Tập đoàn TH",
            "Biến toàn bộ các giá trị doanh thu dương thành giá trị không xác định trên biểu đồ",
        ],
        "exp_correct": "Đúng. Vì trung bình cộng giản đơn gán trọng số bằng nhau (1/50) cho mọi bản ghi, khiến một vùng nhỏ bán 200 thùng ở giá cao làm lệch hoàn toàn đơn giá bình quân gia quyền thực chất của vùng lớn bán 20.000 thùng.",
        "exp_distractors": [
            "Sai. Vì hàm tính trung bình cộng cột số học không thực hiện lệnh lọc xóa các bản ghi của kênh thương mại điện tử.",
            "Sai. Vì phép tính trung bình trên bảng bán hàng không can thiệp hay ghi thêm dòng vào tệp danh mục gốc `thtruemilk_product_master.csv`.",
            "Sai. Vì trung bình cộng của 50 đơn giá dương luôn trả về một số thực dương hữu hạn chứ không sinh giá trị rỗng hay không xác định.",
        ],
    },
    {
        "stem": "AI Agent đề xuất nhận định trong dự thảo báo cáo gửi lãnh đạo TH True Milk: 'Doanh số kênh siêu thị MT tại Đà Nẵng giảm 11% chắc chắn là do đối thủ cạnh tranh mới tung khuyến mãi mua 2 tặng 1'. Tuy nhiên, bộ dữ liệu đầu vào chỉ gồm `thtruemilk_regional_sales.csv` và `thtruemilk_product_master.csv`, hoàn toàn không có dữ liệu giá đối thủ. Theo thang đánh giá độ tin cậy nhận định, chuyên viên phải xử lý thế nào?",
        "correct": "Hạ mức độ tin cậy xuống thấp và yêu cầu gỡ bỏ kết luận suy diễn ngoài phạm vi dữ liệu thực chứng",
        "distractors": [
            "Xếp mức độ tin cậy cao nhất vì mô hình ngôn ngữ có kiến thức tổng quát về thị trường sữa",
            "Giữ nguyên câu kết luận trong báo cáo chính thức và tự điền thêm con số thị phần ước đoán",
            "Xóa bỏ toàn bộ dữ liệu bán hàng của khu vực Đà Nẵng để báo cáo không còn xuất hiện điểm giảm",
        ],
        "exp_correct": "Đúng. Vì nhận định về khuyến mãi của đối thủ không có bằng chứng trong tập dữ liệu kiểm chứng (suy diễn vô căn cứ của AI), bắt buộc phải hạ tín nhiệm và yêu cầu bổ sung nguồn dữ liệu thị trường hoặc sửa lại theo bằng chứng nội bộ.",
        "exp_distractors": [
            "Sai. Vì kiến thức chung của mô hình ngôn ngữ không thể thay thế dữ liệu thực tế tại kỳ báo cáo cụ thể của doanh nghiệp.",
            "Sai. Vì tự điền số liệu thị phần ước đoán là hành vi bịa đặt dữ liệu, vi phạm nghiêm trọng đạo đức và chuẩn mực phân tích dữ liệu.",
            "Sai. Vì xóa dữ liệu vùng suy giảm để làm đẹp báo cáo là gian lận số liệu quản trị và che giấu rủi ro vận hành.",
        ],
    },
    {
        "stem": "Phân tích kết quả quý của một chi nhánh TH True Milk cho thấy: Tổng doanh thu thực tế tăng 5% so với kế hoạch, tổng chi phí sản xuất tiêu chuẩn trên mỗi mã SKU không đổi, không có giảm giá khuyến mãi, nhưng tổng lợi nhuận gộp tuyệt đối của chi nhánh lại giảm 4%. Nguyên nhân gốc rễ nào giải thích hợp lý nhất nghịch lý số học này?",
        "correct": "Cơ cấu doanh thu dịch chuyển mạnh sang nhóm sản phẩm có tỷ suất biên lãi gộp thấp hơn",
        "distractors": [
            "Tất cả các dòng sản phẩm tại chi nhánh đều tăng sản lượng đồng đều đúng bằng tỷ lệ 5%",
            "Chi nhánh đã bán vượt mức giá niêm yết quy chuẩn trên toàn bộ các kênh phân phối hiện có",
            "Kịch bản tính toán cộng nhầm cột mã định danh cửa hàng vào cột tổng doanh thu thực tế",
        ],
        "exp_correct": "Đúng. Vì khi giá bán và giá vốn từng mã SKU cố định, doanh thu tăng nhưng tổng lãi gộp giảm chỉ xảy ra khi mặt hàng biên lãi thấp (ví dụ 15%) tăng mạnh còn mặt hàng biên lãi cao (ví dụ 40%) sụt giảm mạnh (Adverse Margin Mix).",
        "exp_distractors": [
            "Sai. Vì nếu mọi SKU đều tăng đồng đều 5% với giá và giá vốn cố định thì tổng lợi nhuận gộp bắt buộc cũng phải tăng đúng 5%.",
            "Sai. Vì bán cao hơn giá niêm yết trong khi giá vốn cố định sẽ làm tổng lợi nhuận gộp tăng nhanh hơn doanh thu chứ không thể giảm.",
            "Sai. Vì mã cửa hàng dạng chuỗi `TH-REC-001` không thể cộng số học trực tiếp mà không báo lỗi kiểu dữ liệu trong công cụ tính toán.",
        ],
    },
    {
        "stem": "Để kiểm tra ảnh hưởng của khuyến mãi lên doanh số TH True Milk, một chuyên viên nối bảng `thtruemilk_regional_sales.csv` (1 dòng cho mỗi tổ hợp Vùng - Kênh - SKU trong quý) với bảng nhật ký sự kiện khuyến mãi (trong quý đó một mã SKU chạy 3 đợt khuyến mãi ngắn hạn khác nhau) theo khóa `Product_SKU`. Nếu không xử lý gom nhóm trước khi nối, lỗi dữ liệu nào sẽ phát sinh?",
        "correct": "Doanh thu và sản lượng của các mã SKU có 3 đợt khuyến mãi bị nhân gấp ba lần sau khi nối",
        "distractors": [
            "Toàn bộ các mã SKU có tham gia khuyến mãi bị xóa sạch khỏi bảng tổng hợp doanh thu quý",
            "Đơn giá kỳ trước và đơn giá kỳ này tự động hoán đổi vị trí cho nhau trong bảng kết quả",
            "Tỷ lệ trống kệ OOS của các siêu thị miền Nam tự động giảm về mức bằng không tuyệt đối",
        ],
        "exp_correct": "Đúng. Vì đây là bẫy nhân bản bản ghi một-nhiều (Fan-out Trap): 1 dòng doanh thu quý nối trực tiếp với 3 dòng đợt khuyến mãi cùng khóa `Product_SKU` sẽ sinh ra 3 dòng lặp lại cùng con số doanh thu quý.",
        "exp_distractors": [
            "Sai. Vì cả phép nối trong lẫn phép nối trái khi tìm thấy 3 dòng khớp khóa đều nhân bản dòng chứ không xóa mất mã hàng đó.",
            "Sai. Vì phép kết nối bảng theo khóa không bao giờ tự tráo đổi giá trị giữa hai cột `Prior_Price` và `Current_Price`.",
            "Sai. Vì phép nối thừa dòng làm sai lệch tổng cộng dồn chứ không làm thay đổi logic vật lý đưa tỷ lệ trống kệ về không.",
        ],
    },
    {
        "stem": "Khi khoan sâu theo vùng địa lý tại Tập đoàn TH, Vùng Nam Bộ ghi nhận mức giảm tương đối -6,5% (tương đương hụt -4,8 tỷ đồng trên nền ngân sách lớn), trong khi Vùng Tây Nguyên ghi nhận mức giảm tương đối sâu hơn là -15,0% (nhưng chỉ tương đương hụt -0,6 tỷ đồng do quy mô nhỏ). AI Agent nên trình bày nhận định ưu tiên như thế nào để tránh dẫn dắt sai quyết định phân bổ nguồn lực?",
        "correct": "Song hành cả số tuyệt đối và tỷ lệ phần trăm, ưu tiên xử lý Nam Bộ để cứu phần lớn doanh thu hụt",
        "distractors": [
            "Chỉ báo cáo tỷ lệ phần trăm và dồn 100% đội xe lạnh toàn quốc lên Tây Nguyên để xử lý trước",
            "Bỏ qua hoàn toàn Vùng Tây Nguyên vì tỷ lệ giảm 15% không mang ý nghĩa cảnh báo vận hành",
            "Cộng trung bình hai con số -6,5% và -15,0% thành mức giảm chung -10,75% cho toàn miền Nam",
        ],
        "exp_correct": "Đúng. Vì nguyên tắc chẩn đoán đa chiều yêu cầu đặt cạnh nhau Quy mô tuyệt đối (-4,8 tỷ quyết định tác động tổng công ty) và Mức độ nghiêm trọng cục bộ (-15% cảnh báo sức khỏe chi nhánh Tây Nguyên).",
        "exp_distractors": [
            "Sai. Vì chỉ nhìn tỷ lệ -15% mà dồn toàn bộ nguồn lực vào khu vực chỉ chiếm 0,6 tỷ đồng sẽ bỏ mặc tâm chấn 4,8 tỷ đồng ở Nam Bộ.",
            "Sai. Vì mức giảm -15% là tín hiệu suy giảm cục bộ rất sâu cần chi nhánh Tây Nguyên rà soát, không được che giấu khỏi báo cáo.",
            "Sai. Vì trung bình cộng không trọng số của hai tỷ lệ phần trăm có quy mô mẫu số khác hẳn nhau là sai lầm thống kê cơ bản.",
        ],
    },
    {
        "stem": "Một thành viên trong nhóm sao chép toàn bộ 50 dòng dữ liệu `thtruemilk_regional_sales.csv` dán thẳng vào khung trò chuyện và yêu cầu mô hình ngôn ngữ tự nhẩm ra bảng PVM mà không chạy công cụ tính toán trong môi trường cô lập (Sandbox). Rủi ro kỹ thuật đặc trưng nào của kiến trúc này đe dọa trực tiếp đến tính chính xác của báo cáo TH True Milk?",
        "correct": "Mô hình ngôn ngữ dự đoán từ tiếp theo theo xác suất nên dễ sinh sai số tính nhẩm và lệch tổng đối soát",
        "distractors": [
            "Tệp dữ liệu gốc lưu trên ổ cứng máy tính sẽ bị tự động mã hóa và không thể mở lại bằng Excel",
            "Hệ thống mạng nội bộ của phòng máy thực hành sẽ lập tức ngắt quyền truy cập vào Google Antigravity",
            "Các cột văn bản tiếng Việt có dấu trong câu trả lời sẽ tự động biến mất hoàn toàn không hiển thị",
        ],
        "exp_correct": "Đúng. Vì mô hình ngôn ngữ lớn bản chất là mô hình xác suất ngôn từ chứ không phải bộ xử lý số học xác định; tự tính nhẩm nhiều phép nhân trừ hàng triệu đồng rất dễ gây ảo giác con số (Numerical Hallucination).",
        "exp_distractors": [
            "Sai. Vì việc sao chép văn bản dán vào khung hội thoại hoàn toàn không tác động hay mã hóa tệp CSV gốc trên ổ đĩa.",
            "Sai. Vì dán văn bản vào hội thoại là thao tác giao tiếp thông thường, không làm ngắt kết nối mạng của nền tảng làm việc.",
            "Sai. Vì mô hình ngôn ngữ xử lý tiếng Việt có dấu bình thường; rủi ro cốt lõi nằm ở độ chính xác của phép tính số học.",
        ],
    },
    {
        "stem": "Áp dụng Ma trận loại trừ nguyên nhân gốc rễ (Root Cause Elimination Matrix) tại TH True Milk cho sự cố sụt giảm doanh số Sữa tươi thanh trùng kênh MT phía Nam: (1) Giá bán lẻ không tăng, giá đối thủ ổn định; (2) Ngân sách tiếp thị tại điểm bán tăng 10%; (3) Tỷ lệ đơn đặt hàng từ siêu thị gửi về vẫn tăng 9% nhưng tỷ lệ giao đủ hàng từ kho Bình Dương chỉ đạt 72%. Nguyên nhân nào được xác nhận (`Confirmed`)?",
        "correct": "Xác nhận nguyên nhân đứt gãy khả năng cung ứng kho vận khiến đơn hàng siêu thị không được đáp ứng đủ",
        "distractors": [
            "Xác nhận nguyên nhân định giá bán quá cao làm người tiêu dùng chuyển sang mua sữa bột nhập khẩu",
            "Xác nhận nguyên nhân cắt giảm ngân sách truyền thông khiến mức độ nhận diện thương hiệu suy giảm",
            "Xác nhận nguyên nhân hệ thống siêu thị ngừng đặt hàng sữa tươi thanh trùng do hết hạn hợp đồng",
        ],
        "exp_correct": "Đúng. Vì bằng chứng định lượng đã bác bỏ giả thuyết Giá (ổn định), Tiếp thị (tăng 10%) và Nhu cầu siêu thị (đơn đặt tăng 9%), đồng thời chỉ thẳng vào tỷ lệ giao đủ hàng (Fill Rate) sụt còn 72% tại kho Bình Dương.",
        "exp_distractors": [
            "Sai. Vì dữ liệu đã chứng minh giá bán lẻ và giá đối thủ đều ổn định nên giả thuyết định giá cao phải bị bác bỏ (`Refuted`).",
            "Sai. Vì ngân sách tiếp thị thực tế tăng 10% nên giả thuyết thiếu hụt chi phí truyền thông hoàn toàn trái ngược bằng chứng số liệu.",
            "Sai. Vì lượng đơn đặt hàng từ các siêu thị gửi về vẫn tăng 9%, chứng tỏ hợp đồng và nhu cầu nhập hàng của siêu thị vẫn tích cực.",
        ],
    },
    {
        "stem": "Khi đánh giá hiệu suất tháng 2 (ngay sau kỳ nghỉ Tết Nguyên đán) của chuỗi cửa hàng trực tiếp thuộc Tập đoàn TH, một báo cáo chỉ dùng duy nhất hệ quy chiếu so với tháng 1 liền kề (`MoM`) và phát cảnh báo khẩn cấp vì doanh số giỏ quà sữa giảm 42%. Góc nhìn phản biện nào chỉ ra điểm khiếm khuyết của phép so sánh này?",
        "correct": "Thiếu hệ quy chiếu cùng kỳ năm trước và kế hoạch tháng 2 nên nhầm lẫn chu kỳ sau Tết với suy thoái thực",
        "distractors": [
            "Phép tính tăng trưởng tháng liền kề luôn luôn cho kết quả sai số học đối với ngành hàng tiêu dùng nhanh",
            "Ngành sữa tươi không bao giờ chịu ảnh hưởng bởi lịch nghỉ lễ hay chu kỳ tiêu dùng trong năm tài chính",
            "Chỉ số so sánh kỳ liền trước chỉ được phép áp dụng cho dữ liệu tài chính ngân hàng chứ không dùng cho bán lẻ",
        ],
        "exp_correct": "Đúng. Vì tháng 1 sát Tết là đỉnh mùa vụ mua sắm quà biếu, sang tháng 2 sức mua giảm tự nhiên theo quy luật hàng năm; bắt buộc phải đối chiếu thêm với tháng 2 năm trước (`YoY`) và Kế hoạch tháng 2 (`Actual vs Budget`).",
        "exp_distractors": [
            "Sai. Vì chỉ số `MoM` vẫn hoàn toàn đúng về mặt toán học và hữu ích cho các mặt hàng ít mùa vụ, vấn đề là dùng đơn độc sai ngữ cảnh.",
            "Sai. Vì mặt hàng giỏ quà sữa và đồ uống chịu tác động mùa vụ rất rõ rệt vào dịp lễ Tết, khai giảng và mùa hè.",
            "Sai. Vì `MoM`, `QoQ`, `YoY` là bộ 3 hệ quy chiếu thời gian tiêu chuẩn được áp dụng rộng rãi trong mọi doanh nghiệp bán lẻ.",
        ],
    },
    {
        "stem": "Khoan sâu cây chỉ số KPI kênh đại lý truyền thống GT tại khu vực Bắc Trung Bộ của TH True Milk cho thấy: Số lượng điểm bán có phát sinh giao dịch (`Active Outlets`) tăng +12% nhờ mở mới đại lý, giá trị trung bình mỗi đơn `AOV` giữ nguyên, nhưng tổng doanh thu toàn vùng vẫn giảm -13%. Chẩn đoán toán học nào từ cây KPI giải thích chính xác diễn biến này?",
        "correct": "Tần suất đặt hàng lặp lại trên mỗi đại lý đã sụt giảm mạnh vượt mức tăng độ phủ điểm bán",
        "distractors": [
            "Tần suất đặt hàng lặp lại bình quân trên mỗi đại lý đã tăng thêm đúng 12% cùng chiều với số điểm bán",
            "Giá thành sản xuất tiêu chuẩn tại trang trại tăng cao đã trực tiếp làm giảm con số tổng doanh thu gộp",
            "Tỷ lệ chiết khấu thanh toán sớm bằng không đã làm triệt tiêu số lượng đại lý mở mới trong kỳ báo cáo",
        ],
        "exp_correct": "Đúng. Vì `Doanh_thu = So_diem_ban (1,12) * Tan_suat (f) * AOV (1,00) = 0,87 => f = 0,87 / 1,12 = 0,777` (giảm khoảng 22,3%), phản ánh tình trạng mở điểm bán mới nhưng đại lý không tái đặt hàng.",
        "exp_distractors": [
            "Sai. Vì nếu cả số điểm bán lẫn tần suất đặt đơn đều tăng 12% và AOV giữ nguyên thì doanh thu phải tăng khoảng 25,4% chứ không thể giảm 13%.",
            "Sai. Vì giá thành sản xuất (`Std_Cost`) ảnh hưởng đến lợi nhuận gộp chứ không nằm trong công thức tính tổng doanh thu bán hàng.",
            "Sai. Vì số lượng điểm bán thực tế đã ghi nhận tăng +12%, sự sụt giảm nằm ở biến số tần suất đặt hàng trong cây nhân quả KPI.",
        ],
    },

    # ==================== CÂU 34 - 45: SÁNG TẠO (difficulty = 6) ====================
    {
        "stem": "Để thiết kế kiến trúc AI Agent chẩn đoán kinh doanh chuyên nghiệp cho Tập đoàn TH trên Google Antigravity, việc tách riêng thành 3 gói kỹ năng độc lập gồm phân tích biến động KPI, khoan sâu đa chiều và tổng hợp nguyên nhân gốc rễ mang lại lợi ích cốt lõi nào so với việc viết một câu lệnh gộp chung quá dài?",
        "correct": "Kiểm soát chặt đầu vào đầu ra từng chặng, dễ kiểm toán số học và tái sử dụng cho kỳ sau",
        "distractors": [
            "Giúp mô hình ngôn ngữ tự tính nhẩm nhanh hơn mà không cần gọi bất kỳ kịch bản tính toán xác định nào",
            "Cho phép bỏ qua hoàn toàn bước đọc từ điển dữ liệu và không cần đối soát tổng doanh thu giữa các bảng",
            "Tự động xóa bỏ các khu vực kinh doanh có doanh thu thấp để rút ngắn dung lượng báo cáo trình lãnh đạo",
        ],
        "exp_correct": "Đúng. Vì kiến trúc mô-đun hóa theo từng kỹ năng chuyên biệt giúp gắn chốt kiểm tra giữa các bước, cô lập nhanh nơi phát sinh sai lệch công thức và tái sử dụng quy trình chuẩn cho mọi quý.",
        "exp_distractors": [
            "Sai. Vì dù chia nhỏ kỹ năng thì mọi phép tính số học vẫn bắt buộc thực thi qua công cụ tính toán xác định chứ không được tính nhẩm.",
            "Sai. Vì từ điển dữ liệu và đối soát tổng kiểm tra là nền tảng bắt buộc của các chốt bàn giao giữa các kỹ năng phân tích.",
            "Sai. Vì mục tiêu của hệ thống chẩn đoán là làm sáng tỏ các khu vực suy giảm chứ nghiêm cấm tự ý xóa bỏ dữ liệu bất lợi.",
        ],
    },
    {
        "stem": "Bạn được giao thiết kế Chốt kiểm tra tự động (Validation Checkpoint) đặt ngay sau bước tính toán PVM và doanh số mất do OOS (Lost Sales) của AI Agent tại TH True Milk trước khi cho phép Agent xuất báo cáo văn bản. Bộ quy tắc kiểm định tự động nào dưới đây chặt chẽ và toàn diện nhất?",
        "correct": "Kiểm tra độ lệch tổng PVM với chênh lệch doanh thu dưới 1 đồng, `0 <= OOS_Rate < 1` và đủ 50 dòng",
        "distractors": [
            "Chỉ kiểm tra tệp đầu ra có số lượng dòng lớn hơn không và tên tệp viết bằng chữ thường không dấu cách",
            "Yêu cầu cả ba hiệu ứng Giá bán, Sản lượng và Cơ cấu đều phải mang dấu dương trong mọi trường hợp chạy",
            "Ép buộc tỷ lệ trống kệ OOS của mọi dòng sản phẩm phải bằng nhau tuyệt đối trên khắp 63 tỉnh thành phố",
        ],
        "exp_correct": "Đúng. Vì bộ chốt này bảo vệ đồng thời cả 3 trụ cột: bất biến đại số PVM (`|PE+VE+ME - Delta_R| < 1`), miền giá trị hợp lệ của mẫu số OOS (`0 <= OOS < 1` tránh chia cho 0 hoặc âm) và bất biến số dòng (`Row Count = 50`).",
        "exp_distractors": [
            "Sai. Vì tệp khác rỗng và đúng tên hoàn toàn có thể chứa kết quả tính sai công thức PVM hoặc nhân bản dòng nghiêm trọng.",
            "Sai. Vì trong bối cảnh doanh thu sụt giảm 8,5 tỷ đồng, các hiệu ứng thành phần mang dấu âm là phản ánh đúng thực tế kinh doanh.",
            "Sai. Vì tỷ lệ trống kệ thực tế khác biệt giữa từng vùng và từng mã SKU, ép bằng nhau sẽ phá hỏng toàn bộ dữ liệu chẩn đoán.",
        ],
    },
    {
        "stem": "Ban Tổng Giám đốc Tập đoàn TH muốn nâng cấp hệ thống chẩn đoán từ chỗ chỉ giải thích biến động Doanh thu sang giải thích trực tiếp biến động Tổng Lợi nhuận gộp (`Gross Profit Variance`) bằng hai tệp `thtruemilk_regional_sales.csv` và `thtruemilk_product_master.csv`. Thiết kế công thức mở rộng nào sau đây là chuẩn xác nhất cho kỹ năng mới của AI Agent?",
        "correct": "Ghép `Std_Cost` theo SKU tính lãi đơn vị từng kỳ rồi phân rã theo Giá ròng, Sản lượng và Cơ cấu lãi",
        "distractors": [
            "Lấy trực tiếp bảng phân rã PVM doanh thu nhân đồng loạt với một hệ số thuế thu nhập doanh nghiệp cố định",
            "Thay thế cột sản lượng tiêu thụ bằng cột số lượng nhân viên bán hàng rồi giữ nguyên đơn giá niêm yết cũ",
            "Trừ ngang tổng chi phí sản xuất chuẩn cố định vào từng dòng khu vực mà không cần xét sản lượng bán ra",
        ],
        "exp_correct": "Đúng. Vì phân rã lợi nhuận gộp (Profit PVM) đòi hỏi nối `Std_Cost` vào bảng doanh số để xác định lãi gộp đơn vị (`Unit Margin = Price - Std_Cost`), từ đó đo chuẩn tác động đổi giá, đổi sản lượng và dịch chuyển cơ cấu biên lãi.",
        "exp_distractors": [
            "Sai. Vì mỗi dòng sản phẩm (sữa tươi, sữa chua, sữa hạt, phô mai) có tỷ suất lãi gộp khác hẳn nhau nên không thể nhân chung một hệ số.",
            "Sai. Vì thay sản lượng hàng bán bằng số nhân viên sẽ phá vỡ hoàn toàn công thức hạch toán lợi nhuận gộp theo đơn vị SKU.",
            "Sai. Vì tổng giá vốn hàng bán biến đổi tỷ lệ thuận với sản lượng tiêu thụ thực tế của từng mã hàng ở từng vùng, không thể trừ ngang cố định.",
        ],
    },
    {
        "stem": "Nhằm ngăn chặn tái diễn khoản thất thoát 4,2 tỷ đồng do đứt hàng Sữa tươi thanh trùng ngắn hạn sử dụng tại kênh MT miền Nam, bạn cần thiết kế quy trình AI Agent cảnh báo sớm hàng ngày kết nối giữa hệ thống POS siêu thị và kho trung chuyển Bình Dương của TH True Milk. Kiến trúc chỉ báo dẫn dắt (Leading Indicator) nào tối ưu nhất?",
        "correct": "So sánh số ngày tồn kho theo tốc độ bán thực tế với thời gian xe lạnh di chuyển để phát lệnh bù hàng sớm",
        "distractors": [
            "Đợi kết thúc mỗi quý tài chính mới tổng hợp báo cáo tỷ lệ trống kệ OOS để họp rút kinh nghiệm với nhà máy",
            "Tự động tăng gấp ba lần lượng sữa thanh trùng giao đến mọi siêu thị bất kể sức chứa tủ mát và sức mua",
            "Thiết lập quy tắc ẩn các mã hàng sắp hết tồn kho khỏi danh mục theo dõi để giữ chỉ số hoàn thành kế hoạch cao",
        ],
        "exp_correct": "Đúng. Vì với sữa thanh trùng hạn ngắn, chỉ báo tồn kho tính theo ngày bán (`Days of Supply = Tồn kho hiện tại / Tốc độ bán ngày`) so sánh với thời gian vận chuyển (`Lead Time`) từ Nghệ An vào Bình Dương giúp kích hoạt bù hàng trước khi kệ trống.",
        "exp_distractors": [
            "Sai. Vì tổng hợp sau khi kết thúc quý là chỉ số trễ (`Lagging Indicator`), lúc đó 4,2 tỷ đồng doanh thu đã mất không thể thu hồi.",
            "Sai. Vì sữa thanh trùng có hạn sử dụng rất ngắn và cần tủ mát bảo quản, đẩy hàng gấp ba bất chấp sức chứa sẽ gây hủy hàng hàng loạt.",
            "Sai. Vì ẩn mã hàng sắp hết là che giấu sự cố vận hành, làm đứt gãy hoàn toàn khả năng điều phối cung ứng kịp thời.",
        ],
    },
    {
        "stem": "Khi thiết kế cấu trúc tệp Báo cáo Chẩn đoán Kinh doanh `thtruemilk_business_diagnostic_report.md` trình Tổng Giám đốc Tập đoàn TH theo nguyên lý Kim tự tháp Minto (Minto Pyramid Principle), trình tự bố cục nào giúp lãnh đạo ra quyết định phê duyệt điều phối nguồn lực nhanh và thuyết phục nhất?",
        "correct": "Đặt kết luận giải trình 3 nguyên nhân hụt 8,5 tỷ và lộ trình 30-60-90 ngày lên đầu, theo sau là bảng PVM và số liệu OOS",
        "distractors": [
            "Trình bày tuần tự lịch sử làm sạch dữ liệu, dán toàn bộ kịch bản lệnh dài hàng trăm dòng lên trang đầu rồi đặt kết luận cuối",
            "Liệt kê rời rạc 50 dòng bản ghi của tệp CSV theo thứ tự mã bản ghi mà không rút ra bất kỳ nhận định hay ưu tiên hành động nào",
            "Chỉ đưa ra danh sách các giải pháp kiến nghị chung chung ở trang nhất và lược bỏ hoàn toàn mọi bảng số liệu minh chứng PVM",
        ],
        "exp_correct": "Đúng. Vì nguyên lý Kim tự tháp Minto yêu cầu trả lời trước (`Answer First`): đặt tóm tắt điều hành định lượng và quyết sách ở đỉnh tháp, tiếp theo là các trụ cột luận điểm độc lập (OOS, Cơ cấu sản phẩm, Giá) kèm bằng chứng dữ liệu kiểm chứng.",
        "exp_distractors": [
            "Sai. Vì đặt nhật ký kỹ thuật và mã lệnh lên đầu là lối kể chuyện tuần tự thời gian của kỹ thuật viên, làm lãng phí thời gian đọc của lãnh đạo cấp cao.",
            "Sai. Vì liệt kê bảng dữ liệu thô không có tổng hợp chẩn đoán và khuyến nghị thì chưa phải là báo cáo phân tích kinh doanh.",
            "Sai. Vì đưa khuyến nghị mà cắt bỏ toàn bộ bằng chứng định lượng hỗ trợ ở tầng dưới làm mất tính thuyết phục và không thể thẩm định.",
        ],
    },
    {
        "stem": "Trong lộ trình 60 ngày tại TH True Milk, AI Agent được giao phân tích và đề xuất điều chỉnh chính sách chiết khấu thương mại cho dòng sữa hạt cao cấp trên kênh siêu thị MT. Để đảm bảo an toàn quản trị, bạn cần thiết kế cơ chế Cổng phê duyệt của con người (Human-in-the-loop Gate) tại điểm nào trong luồng công việc?",
        "correct": "Để AI Agent mô phỏng tác động biên lãi của các mức chiết khấu rồi dừng chờ Giám đốc Kinh doanh phê duyệt",
        "distractors": [
            "Cấp quyền cho AI Agent kết nối thẳng vào hệ thống ERP để tự động sửa bảng giá bán buôn toàn quốc ngay trong đêm",
            "Yêu cầu Giám đốc Kinh doanh phải tự tay gõ từng phép tính cộng trừ cho cả 50 bản ghi thay vì dùng công cụ tính toán",
            "Chỉ thông báo cho con người sau khi bảng giá chiết khấu mới đã được gửi tự động bằng thư điện tử tới toàn bộ siêu thị",
        ],
        "exp_correct": "Đúng. Vì thiết kế này phát huy tối đa tốc độ tính toán kịch bản của AI Agent trong chế độ an toàn, đồng thời giữ quyền quyết định thương mại trọng yếu (thay đổi giá và chiết khấu hợp đồng) cho cấp có thẩm quyền phê duyệt.",
        "exp_distractors": [
            "Sai. Vì để AI Agent tự động ghi đè bảng giá ERP không qua kiểm duyệt tiềm ẩn rủi ro pháp lý hợp đồng và tổn thất biên lợi nhuận diện rộng.",
            "Sai. Vì bắt lãnh đạo tính tay từng dòng dữ liệu là quay về mức thủ công, triệt tiêu hoàn toàn giá trị tự động hóa phân tích của hệ thống.",
            "Sai. Vì thông báo sau khi đã phát hành bảng giá cho đối tác siêu thị là sự đã rồi, không còn vai trò cổng chặn kiểm soát rủi ro.",
        ],
    },
    {
        "stem": "Giả sử Tập đoàn TH mở rộng bài toán chẩn đoán từ tệp tổng hợp 50 bản ghi mẫu lên quy mô thực tế gồm 650.000 dòng giao dịch chi tiết tại từng điểm bán lẻ trên 63 tỉnh thành. Bạn cần thiết kế lại quy trình tương tác dữ liệu của AI Agent trên Google Antigravity như thế nào để hệ thống không bị tràn bộ nhớ ngữ cảnh?",
        "correct": "Đọc lược đồ và 5 dòng mẫu, giao kịch bản lệnh tính PVM lưu tệp trung gian rồi chỉ nạp bảng kết quả cô đọng",
        "distractors": [
            "Chia tệp 650.000 dòng thành 650 đoạn văn bản rồi dán liên tiếp vào cùng một cuộc hội thoại để mô hình ngôn ngữ đọc hết",
            "Xóa bỏ ngẫu nhiên 99,9% số điểm bán lẻ trong cơ sở dữ liệu gốc để ép kích thước tệp về lại đúng 50 dòng như bài tập mẫu",
            "Tắt hoàn toàn bước kiểm tra đối soát tổng doanh thu và bỏ qua phân tích khoan sâu theo kênh để giảm khối lượng tính toán",
        ],
        "exp_correct": "Đúng. Vì đây là kiến trúc chống quá tải bộ nhớ thông tin (Context Offloading) chuẩn mực: tách luồng điều khiển của AI Agent khỏi luồng dữ liệu lớn, để công cụ xác định xử lý 650.000 dòng và chỉ đọc bảng tổng hợp chẩn đoán tinh gọn.",
        "exp_distractors": [
            "Sai. Vì nhồi hàng trăm nghìn dòng vào hội thoại sẽ làm tràn cửa sổ ngữ cảnh, suy giảm khả năng tập trung và tốn kém chi phí vượt mức.",
            "Sai. Vì cắt bỏ ngẫu nhiên 99,9% điểm bán sẽ làm sai lệch nghiêm trọng tổng doanh thu và bỏ sót các điểm nóng đứt hàng cục bộ.",
            "Sai. Vì công cụ tính toán xác định xử lý 650.000 dòng chỉ mất vài giây, không được đánh đổi tính toàn vẹn và chiều sâu phân tích.",
        ],
    },
    {
        "stem": "Sau khi Tổng Giám đốc Tập đoàn TH phê duyệt triển khai kế hoạch hành động 30-60-90 ngày dựa trên báo cáo của AI Agent, bạn cần thiết kế khung đo lường kiểm chứng hiệu quả sau thực thi (Post-action Impact Tracking) như thế nào để đánh giá chính xác giá trị thực tế của các khuyến nghị?",
        "correct": "Theo dõi đà giảm `OOS_Rate` miền Nam dưới 3%, mức phục hồi cơ cấu sữa hạt và doanh thu thu hồi so với cơ sở",
        "distractors": [
            "Chỉ đếm tổng số trang văn bản và số lượng biểu đồ màu sắc mà AI Agent đã xuất ra trong tệp báo cáo chẩn đoán quý trước",
            "Đánh giá thành công dựa trên việc xóa toàn bộ nhật ký cảnh báo lỗi tồn kho khỏi hệ thống giám sát của kho trung chuyển",
            "Chỉ đo lường tổng sản lượng xuất xưởng tại nhà máy Nghệ An mà không cần theo dõi lượng tiêu thụ thực tế tại quầy kệ siêu thị",
        ],
        "exp_correct": "Đúng. Vì hệ thống chỉ số hậu kiểm phải bám sát trực tiếp từng nguyên nhân gốc rễ đã can thiệp (OOS miền Nam, cơ cấu dòng sữa hạt, biên lợi nhuận và doanh thu thu hồi thực tế so với Baseline).",
        "exp_distractors": [
            "Sai. Vì độ dài văn bản hay số lượng biểu đồ chỉ là hình thức trình bày đầu ra, hoàn toàn không phản ánh hiệu quả kinh doanh thực chất.",
            "Sai. Vì xóa nhật ký cảnh báo làm mù thông tin quản trị chứ không hề giải quyết tình trạng thiếu hàng ngoài siêu thị.",
            "Sai. Vì chỉ đo lượng xuất xưởng dễ dẫn đến tồn đọng tại kho trung gian mà không biết hàng có thực sự ra tới kệ bán lẻ và đến tay người mua hay không.",
        ],
    },
    {
        "stem": "Trong thực tế vận hành tại Tập đoàn TH, đôi khi tệp dữ liệu bán hàng xuất từ hệ thống kế toán lẫn cả các lô hàng xuất biếu tặng dinh dưỡng học đường với đơn giá ghi nhận bằng 0 đồng. Nếu đưa thẳng vào AI Agent chẩn đoán PVM thương mại, dữ liệu này gây nhiễu nghiêm trọng. Bạn nên thiết kế quy tắc tiền xử lý nào trong gói kỹ năng?",
        "correct": "Tách riêng các dòng xuất biếu tặng đơn giá bằng không sang phân vùng tài trợ trước khi tính đơn giá thương mại PVM",
        "distractors": [
            "Giữ nguyên các lô biếu tặng đơn giá bằng không gộp chung vào sản lượng bán lẻ để kết luận phòng kinh doanh đã phá giá thị trường",
            "Tự động gán khống đơn giá bán lẻ niêm yết cao nhất cho toàn bộ lô hàng từ thiện để làm tăng doanh thu thực tế trên báo cáo",
            "Xóa vĩnh viễn các bản ghi xuất kho tài trợ khỏi hệ thống dữ liệu kế toán mà không lưu bất kỳ nhật ký đối soát số lượng nào",
        ],
        "exp_correct": "Đúng. Vì hàng tài trợ/biếu tặng có bản chất nghiệp vụ phi thương mại; tách riêng vào phân vùng đối soát riêng giúp bảo toàn kiểm toán kho mà không kéo tụt giả tạo `Current_Price` và làm méo mó Hiệu ứng Giá bán PVM.",
        "exp_distractors": [
            "Sai. Vì gộp sản lượng đơn giá 0 đồng vào kênh thương mại sẽ tạo ra Hiệu ứng Giá âm ảo và đổ lỗi oan cho bộ phận bán hàng.",
            "Sai. Vì gán giá bán lẻ cho hàng biếu tặng không thu tiền sẽ ghi nhận khống doanh thu, vi phạm nguyên tắc trung thực tài chính.",
            "Sai. Vì xóa mất dấu vết không lưu nhật ký cách ly sẽ làm lệch số liệu xuất nhập tồn kho vật lý khi đối chiếu cuối kỳ.",
        ],
    },
    {
        "stem": "Khi năng lực xe vận tải lạnh tăng cường từ Nghệ An vào Bình Dương trong 7 ngày đầu chỉ đáp ứng đủ 60% nhu cầu bù hàng cho các mã SKU đang bị đứt gãy tại miền Nam, bạn cần thiết kế hàm chấm điểm ưu tiên điều phối hàng cho AI Agent của TH True Milk dựa trên tổ hợp tiêu chí nào để tối ưu lợi nhuận ròng?",
        "correct": "Xếp hạng ưu tiên theo tích số giữa sản lượng mất dự kiến do OOS với biên lãi `Margin` và mức phạt kệ kênh MT",
        "distractors": [
            "Ưu tiên chở đầy xe các mặt hàng có kích thước thùng cồng kềnh nhất và biên lãi gộp thấp nhất để nhanh lấp đầy thể tích thùng xe",
            "Phân bổ lượng hàng khan hiếm theo thứ tự bảng chữ cái tên tỉnh thành mà không xét đến tốc độ bán hay mức độ trống kệ thực tế",
            "Dồn toàn bộ chuyến xe lạnh đầu tiên cho các điểm bán đang tồn kho dư thừa trên 45 ngày để thuận tiện khâu bốc dỡ tại kho",
        ],
        "exp_correct": "Đúng. Vì khi nguồn cung vận tải hữu hạn, hàm mục tiêu tối ưu kinh tế phải ưu tiên mặt hàng thu hồi được nhiều lợi nhuận gộp bị mất nhất (`Lost Units * Unit Margin`) đồng thời tránh phí phạt vi phạm cam kết cung ứng của chuỗi siêu thị MT.",
        "exp_distractors": [
            "Sai. Vì lấp đầy xe lạnh bằng hàng cồng kềnh lãi thấp sẽ chiếm mất chỗ của các mặt hàng sữa thanh trùng biên lãi cao đang cháy hàng.",
            "Sai. Vì phân bổ theo thứ tự chữ cái hoàn toàn mù quáng về mặt nhu cầu thị trường và hiệu quả kinh tế.",
            "Sai. Vì giao thêm hàng hạn ngắn vào nơi đang tồn dư trên 45 ngày vừa gây hỏng hàng hủy bỏ vừa bỏ đói các điểm đang trống kệ.",
        ],
    },
    {
        "stem": "Một chuyên viên muốn thiết kế Ma trận loại trừ nguyên nhân gốc rễ tự động hóa cho AI Agent của Tập đoàn TH để mỗi khi một vùng bị hụt doanh thu quá 5%, Agent không kết luận vội vàng theo một chiều duy nhất. Quy trình kiểm định giả thuyết đa chiều nào sau đây đạt chuẩn tư duy chẩn đoán khoa học nhất?",
        "correct": "Lập danh mục giả thuyết chuẩn gồm Cung ứng, Giá bán, Cơ cấu hàng và Độ phủ, buộc Agent kiểm chứng số liệu từng nhánh",
        "distractors": [
            "Cố định sẵn quy tắc hễ doanh thu giảm thì luôn kết luận do thiếu ngân sách quảng cáo mà không cần truy vấn thêm bảng tồn kho",
            "Cho phép mô hình ngôn ngữ bỏ phiếu ngẫu nhiên ba lần cho cùng một câu hỏi rồi chọn lý do nào xuất hiện nhiều từ khóa nhất",
            "Chỉ kiểm tra duy nhất giả thuyết đầu tiên do phòng ban gửi yêu cầu nêu ra và dừng ngay quy trình nếu thấy có một chỉ số biến động",
        ],
        "exp_correct": "Đúng. Vì cấu trúc cây giả thuyết toàn diện không trùng lặp (MECE) kết hợp quy tắc đối chiếu bằng chứng định lượng cho từng nhánh giúp AI Agent tránh thiên kiến xác nhận (Confirmation Bias) và tìm trúng tổ hợp nguyên nhân thực.",
        "exp_distractors": [
            "Sai. Vì gán cứng một nguyên nhân cố định biến hệ thống thành mẫu văn bản tĩnh, hoàn toàn sai lệch khi sự cố đến từ đứt gãy tồn kho.",
            "Sai. Vì bỏ phiếu ngẫu nhiên trên văn bản mà không kiểm tra số liệu thực chứng chỉ lặp lại suy đoán xác suất của mô hình ngôn ngữ.",
            "Sai. Vì dừng ngay ở giả thuyết đầu tiên sẽ bỏ sót các trường hợp đa nguyên nhân đồng thời (như tại TH True Milk gồm cả OOS, Cơ cấu sản phẩm và Giá).",
        ],
    },
    {
        "stem": "Trước khi nộp gói sản phẩm thực hành cuối buổi gồm Phiếu trình bày bài làm và Báo cáo `thtruemilk_business_diagnostic_report.md` của AI Agent, bạn thiết kế quy trình Kiểm chứng hai lớp (Dual Verification) như thế nào để đảm bảo độ chính xác số học đạt tuyệt đối 100%?",
        "correct": "Đối chiếu tự động mọi con số trích dẫn trong báo cáo văn bản khớp 100% với tệp JSON/CSV từ kịch bản lệnh kèm duyệt logic",
        "distractors": [
            "Yêu cầu cùng một mô hình ngôn ngữ viết lại đoạn văn tóm tắt bằng phong cách ngôn từ trang trọng hơn mà không chạy lại phép tính gốc",
            "Chỉ kiểm tra chính tả tiếng Việt và căn lề bảng biểu trong tệp báo cáo còn mặc định tin tưởng toàn bộ con số do AI Agent viết ra",
            "Thay đổi ngẫu nhiên các con số phần trăm trong báo cáo thêm bớt vài đơn vị để xem người đọc có nhận ra sự khác biệt hay không",
        ],
        "exp_correct": "Đúng. Vì Kiểm chứng hai lớp kết hợp Lớp 1 (đối soát tự động số liệu văn bản báo cáo với đầu ra gốc của môi trường tính toán xác định, chống ghi nhầm số) và Lớp 2 (con người thẩm định tính hợp lý của luận điểm kinh doanh).",
        "exp_distractors": [
            "Sai. Vì viết lại câu chữ trau chuốt hơn hoàn toàn không phát hiện được lỗi sai công thức hay lỗi chép nhầm số từ bảng sang lời văn.",
            "Sai. Vì kiểm tra hình thức trình bày mà bỏ qua đối soát số học gốc sẽ để lọt các sai số nghiêm trọng lên bàn lãnh đạo.",
            "Sai. Vì cố tình sửa lệch số liệu thực tế trong báo cáo bàn giao là làm hỏng tính toàn vẹn dữ liệu chứ không phải kiểm thử hệ thống.",
        ],
    },
]


def check_pre_ratios(questions, label):
    ratios = []
    corr_ranks = []
    for i, q in enumerate(questions, 1):
        opts = [q["correct"]] + q["distractors"]
        lens = [len(o.strip().rstrip(".")) for o in opts]
        r = max(lens) / min(lens)
        ratios.append(r)
        if r > 1.28:
            raise ValueError(
                f"[{label} Q{i}] Tỷ lệ độ dài gốc {r:.2f} > 1.28 (lens={lens}): {opts}"
            )
        # Thứ hạng độ dài của đáp án đúng (1 = dài nhất)
        c_len = lens[0]
        rank = 1 + sum(1 for x in lens[1:] if x > c_len)
        corr_ranks.append(rank)
    rank_dist = {k: corr_ranks.count(k) for k in [1, 2, 3, 4]}
    print(f"  [PRE-CHECK OK] {label}: max_ratio={max(ratios):.3f}, avg_ratio={sum(ratios)/len(ratios):.3f}, corr_len_ranks={rank_dist}")


def main():
    check_pre_ratios(QUESTIONS_S06, "S06")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS_S06, seed=106)


if __name__ == "__main__":
    main()

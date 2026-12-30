# -*- coding: utf-8 -*-
"""
build_exit_s04.py
Biên soạn Ngân hàng Exit Quiz (45 câu độc lập, 14 cột phẳng) cho Session 04:
Thực hành xây dựng EDA & Statistical Analysis Agent - Doanh nghiệp: Phúc Long Coffee & Tea.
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
    "Session 04 - Thực hành xây dựng EDA & Statistical Analysis Agent",
    "Quiz",
    "DA301_S04_Exit_Quiz.xlsx",
)

QUESTIONS = [
    # =========================================================================
    # CÂU 1 - 18: VẬN DỤNG (difficulty = 10)
    # =========================================================================
    {
        "stem": "Khi thực thi thống kê mô tả trên cột `Net_Revenue` của 60 giao dịch POS tại Phúc Long Coffee & Tea, AI Agent ghi nhận hóa đơn nhỏ nhất là 45.000 VNĐ và hóa đơn đặt tiệc lớn nhất là 1.845.000 VNĐ. Khoảng biến thiên (Range) của doanh thu đơn hàng trong tập mẫu này bằng bao nhiêu?",
        "correct": "Khoảng biến thiên đạt đúng 1.800.000 VNĐ tính bằng hiệu số giữa đơn lớn nhất và đơn nhỏ nhất",
        "distractors": [
            "Khoảng biến thiên đạt đúng 1.890.000 VNĐ do cộng gộp giá trị đơn lớn nhất với đơn nhỏ nhất",
            "Khoảng biến thiên đạt đúng 945.000 VNĐ do lấy trung bình cộng của hai đầu mút cực trị mẫu",
            "Khoảng biến thiên đạt đúng 41,0 lần do lấy giá trị đơn lớn nhất chia thẳng cho đơn nhỏ nhất",
        ],
        "exp_correct": "Đúng. Vì khoảng biến thiên (Range) được tính bằng giá trị lớn nhất trừ giá trị nhỏ nhất: `1.845.000 - 45.000 = 1.800.000` VNĐ.",
        "exp_distractors": [
            "Sai. Vì phép cộng hai cực trị `1.845.000 + 45.000` không phản ánh độ trải rộng thực tế của miền giá trị dữ liệu.",
            "Sai. Vì 945.000 VNĐ là điểm giữa khoảng cực trị (Mid-range), không phải thước đo độ phân tán khoảng biến thiên.",
            "Sai. Vì khoảng biến thiên đo bằng đơn vị tiền tệ chênh lệch tuyệt đối chứ không phải tỷ số gấp bội.",
        ],
    },
    {
        "stem": "Trên tệp `phuclong_pos_orders.csv`, phân vị thứ 25 (`Q1`) của tổng thanh toán là 65.000 VNĐ và phân vị thứ 75 (`Q3`) là 145.000 VNĐ. Khi AI Agent áp dụng phương pháp hàng rào Tukey để lọc đơn hàng dị biệt phía trên (Upper Bound), ngưỡng tiền cắt chuẩn xác là bao nhiêu?",
        "correct": "Khoảng IQR là 80.000 VNĐ và hàng rào trên bằng đúng 265.000 VNĐ cho mỗi hóa đơn bán lẻ",
        "distractors": [
            "Khoảng IQR là 80.000 VNĐ và hàng rào trên bằng đúng 225.000 VNĐ cho mỗi hóa đơn bán lẻ",
            "Khoảng IQR là 105.000 VNĐ và hàng rào trên bằng đúng 302.500 VNĐ cho mỗi hóa đơn bán lẻ",
            "Khoảng IQR là 80.000 VNĐ và hàng rào trên bằng đúng 185.000 VNĐ cho mỗi hóa đơn bán lẻ",
        ],
        "exp_correct": "Đúng. Vì `IQR = Q3 - Q1 = 145.000 - 65.000 = 80.000` VNĐ; hàng rào trên Tukey bằng `Q3 + 1,5 * IQR = 145.000 + 1,5 * 80.000 = 265.000` VNĐ.",
        "exp_distractors": [
            "Sai. Vì 225.000 VNĐ chỉ cộng `1,0 * IQR` (`145.000 + 80.000`) thay vì nhân hệ số chuẩn `1,5` của hàng rào Tukey.",
            "Sai. Vì 105.000 VNĐ là trung bình cộng của `Q1` và `Q3`, dẫn tới kết quả ngưỡng trên bị tính sai dây chuyền.",
            "Sai. Vì 185.000 VNĐ chỉ cộng `0,5 * IQR`, làm thu hẹp quá mức hàng rào và gắn cờ nhầm hàng loạt đơn nhóm bình thường.",
        ],
    },
    {
        "stem": "Vẫn với tập dữ liệu Phúc Long có `Q1 = 65.000` VNĐ và `Q3 = 145.000` VNĐ (`IQR = 80.000` VNĐ), khi tính hàng rào dưới Tukey (`Q1 - 1,5 * IQR`), kết quả đại số ra `-55.000` VNĐ trong khi giá món rẻ nhất trên thực đơn là `35.000` VNĐ. Diễn giải nghiệp vụ nào của AI Agent là chuẩn xác?",
        "correct": "Không tồn tại đơn ngoại lai thấp hợp lệ vì doanh thu thực dương luôn nằm trên mức âm 55.000 VNĐ",
        "distractors": [
            "Phải chỉnh sửa hạ giá bán thực đơn xuống mức âm 55.000 VNĐ để khớp với công thức hàng rào dưới",
            "Mọi hóa đơn từ 35.000 VNĐ đến 65.000 VNĐ đều bị coi là ngoại lai thấp và phải tách khỏi mẫu",
            "Công thức Tukey bị lỗi toán học nghiêm trọng nên không bao giờ được áp dụng cho chuỗi Phúc Long",
        ],
        "exp_correct": "Đúng. Vì phân phối doanh thu bị chặn dưới tự nhiên bởi 0 đồng (và giá món thấp nhất 35.000 VNĐ) kèm độ trải `IQR` rộng nên hàng rào dưới âm cho thấy tập dữ liệu sạch không có ngoại lai phía trái.",
        "exp_distractors": [
            "Sai. Vì giá bán thực đơn là biến kinh doanh thực tế dương, không bao giờ chỉnh thành số âm theo ranh giới lý thuyết.",
            "Sai. Vì nhóm từ 35.000 đến dưới 65.000 VNĐ là phân khúc 'Đơn nhỏ' (`< Q1`) chiếm 25% khách lẻ hợp lệ, không phải ngoại lai.",
            "Sai. Vì trong phân phối lệch phải mạnh, hàng rào dưới Tukey mang dấu âm là hiện tượng toán học bình thường và vẫn bắt ngoại lai trên rất tốt.",
        ],
    },
    {
        "stem": "Trong Nhiệm vụ 4 phân tích giỏ hàng tại Phúc Long Coffee & Tea, ca trưa (11:30 - 13:30) ghi nhận tổng cộng 250 hóa đơn có gọi thức uống, trong đó có 45 hóa đơn khách gọi thêm bánh ngọt ăn kèm và 205 hóa đơn chỉ mua nước. Tỷ lệ bán kèm bánh ngọt (Pastry Attach Rate) của ca trưa đạt bao nhiêu?",
        "correct": "Tỷ lệ bán kèm bánh ngọt đạt đúng 18,0% tính trên tổng số 250 đơn hàng có gọi thức uống",
        "distractors": [
            "Tỷ lệ bán kèm bánh ngọt đạt đúng 21,95% do lấy 45 đơn có bánh chia cho 205 đơn không bánh",
            "Tỷ lệ bán kèm bánh ngọt đạt đúng 15,25% do cộng gộp thêm 45 đơn vào mẫu số thành 295 đơn",
            "Tỷ lệ bán kèm bánh ngọt đạt đúng 82,0% do lấy phần trăm của nhóm đơn chỉ gọi riêng thức uống",
        ],
        "exp_correct": "Đúng. Vì công thức tỷ lệ bán kèm (Attach Rate) bằng số đơn có mua bánh ngọt chia cho tổng số đơn có gọi thức uống: `(45 / 250) * 100% = 18,0%`.",
        "exp_distractors": [
            "Sai. Vì `45 / 205 = 21,95%` là tỷ số chênh lệch giữa đơn có bánh và đơn không bánh (Odds), không phải tỷ lệ phần trăm trên tổng đơn.",
            "Sai. Vì 45 đơn mua bánh đã nằm sẵn bên trong tổng số 250 đơn có gọi nước, cộng thêm lần nữa làm mẫu số bị trùng.",
            "Sai. Vì 82,0% (`205 / 250`) là tỷ lệ đơn hàng đơn thuần chỉ mua nước chưa khai thác được bán chéo bánh ngọt.",
        ],
    },
    {
        "stem": "Trên tệp danh mục thực đơn `phuclong_menu_items.csv` của Phúc Long, món Trà Đào Cam Sả cỡ lớn có giá niêm yết `Selling_Price = 65.000` VNĐ và giá vốn nguyên vật liệu cơ bản `Base_Cost = 19.500` VNĐ. Biên lợi nhuận gộp định mức `Margin_Pct` của món này đạt mức nào?",
        "correct": "Biên lợi nhuận gộp định mức đạt 0,70 tương ứng 70,0% trên đơn giá niêm yết bán lẻ của món",
        "distractors": [
            "Biên lợi nhuận gộp định mức đạt 0,30 tương ứng 30,0% trên đơn giá niêm yết bán lẻ của món",
            "Biên lợi nhuận gộp định mức đạt 2,33 tương ứng 233,3% do lấy lãi gộp chia cho giá vốn cơ bản",
            "Biên lợi nhuận gộp định mức đạt 0,43 tương ứng 43,0% do chia cho tổng giá bán cộng giá vốn",
        ],
        "exp_correct": "Đúng. Vì lợi nhuận gộp mỗi ly bằng `65.000 - 19.500 = 45.500` VNĐ; chia cho giá bán `65.000` VNĐ thu được `Margin_Pct = 0,70` (tức 70,0%).",
        "exp_distractors": [
            "Sai. Vì 0,30 (`19.500 / 65.000`) là tỷ lệ chi phí giá vốn nguyên liệu (COGS %) chứ không phải biên lợi nhuận gộp.",
            "Sai. Vì `Margin_Pct` trong từ điển dữ liệu giới hạn trong miền `[0,0 - 1,0]`, chia cho giá vốn làm vượt quá 1,0.",
            "Sai. Vì mẫu số chuẩn của biên lợi nhuận luôn là doanh thu bán ra chứ không cộng gộp giá vốn nguyên liệu.",
        ],
    },
    {
        "stem": "Khi phân đoạn quy mô đơn hàng Phúc Long thành 3 phân khúc dựa trên tứ phân vị (`Q1 = 65.000` VNĐ, `Q3 = 145.000` VNĐ), một hóa đơn khách đặt qua ứng dụng có giá trị thanh toán 110.000 VNĐ sẽ được AI Agent xếp vào phân khúc nào và nhóm này chiếm bao nhiêu phần trăm tổng số đơn toàn chuỗi?",
        "correct": "Xếp vào phân khúc Đơn trung bình (từ Q1 đến Q3), nhóm này đại diện cho 50% tổng số đơn trung tâm",
        "distractors": [
            "Xếp vào phân khúc Đơn nhỏ (dưới Q1), nhóm này đại diện cho 25% tổng số đơn hàng giá trị thấp",
            "Xếp vào phân khúc Đơn lớn (trên Q3), nhóm này đại diện cho 75% tổng số đơn hàng toàn hệ thống",
            "Xếp vào phân khúc Đơn ngoại lai cực đoan vì vượt quá giá trị trung vị 95.000 VNĐ của chuỗi quán",
        ],
        "exp_correct": "Đúng. Vì `65.000 <= 110.000 <= 145.000` nằm gọn trong dải `[Q1, Q3]`, thuộc phân khúc Đơn trung bình chiếm đúng `75% - 25% = 50%` mật độ đơn hàng ở trung tâm.",
        "exp_distractors": [
            "Sai. Vì 110.000 VNĐ cao hơn hẳn mốc `Q1 = 65.000` VNĐ nên không thể thuộc nhóm Đơn nhỏ.",
            "Sai. Vì 110.000 VNĐ chưa vượt qua mốc `Q3 = 145.000` VNĐ, và nhóm trên `Q3` chỉ chiếm 25% chứ không phải 75%.",
            "Sai. Vì vượt trung vị là điều xảy ra với một nửa tập dữ liệu, còn ngưỡng ngoại lai trên phải vượt `265.000` VNĐ.",
        ],
    },
    {
        "stem": "Tại Phúc Long, một đơn hàng giao dịch tại cửa hàng `'Flagship'` có tổng doanh thu gộp `Gross_Revenue = 320.000` VNĐ và khách áp dụng phiếu ưu đãi giảm `25%` (`Discount_Amount = 80.000` VNĐ). Khi AI Agent kiểm tra công thức trường `Net_Revenue` trên tệp `phuclong_pos_orders.csv`, giá trị chuẩn phải là bao nhiêu?",
        "correct": "Giá trị doanh thu thuần ghi nhận đúng 240.000 VNĐ bằng doanh thu gộp trừ đi tiền chiết khấu",
        "distractors": [
            "Giá trị doanh thu thuần ghi nhận đúng 320.000 VNĐ vì khuyến mãi không trừ vào doanh thu thực",
            "Giá trị doanh thu thuần ghi nhận đúng 400.000 VNĐ do cộng nhầm khoản tiền chiết khấu vào đơn",
            "Giá trị doanh thu thuần ghi nhận đúng 80.000 VNĐ vì chỉ lấy phần tiền giảm giá làm doanh thu",
        ],
        "exp_correct": "Đúng. Vì theo từ điển dữ liệu Phúc Long, `Net_Revenue = Gross_Revenue - Discount_Amount = 320.000 - 80.000 = 240.000` VNĐ.",
        "exp_distractors": [
            "Sai. Vì 320.000 VNĐ là doanh thu trước giảm giá (`Gross_Revenue`), chưa trừ phần chiết khấu 80.000 VNĐ.",
            "Sai. Vì cộng ngược tiền giảm giá làm doanh thu thuần cao hơn cả giá niêm yết ban đầu là sai nguyên tắc kế toán.",
            "Sai. Vì 80.000 VNĐ là số tiền giảm giá cho khách (`Discount_Amount`), không phải số tiền cửa hàng thực thu.",
        ],
    },
    {
        "stem": "Khi chạy phân tích hình dạng phân phối cho cột `Total_Amount` tại Phúc Long, môi trường tính toán cô lập trả về hệ số bất đối xứng (Skewness) bằng `+2,35` và độ nhọn (Kurtosis) dương lớn. Cặp chỉ số này cung cấp thông tin định lượng gì về hành vi mua hàng?",
        "correct": "Phân phối lệch phải rất mạnh với phần đuôi dài về phía giá trị cao do có các đơn đặt nhóm lớn",
        "distractors": [
            "Phân phối đối xứng tuyệt đối hình quả chuông nên mọi khách hàng đều mua đúng một mức tiền như nhau",
            "Phân phối lệch trái mạnh về phía số âm do phần lớn hóa đơn tại quầy có giá trị dưới không đồng",
            "Tất cả sáu mươi giao dịch trong tệp đều mang cùng một giá trị tiền thanh toán không hề đổi khác",
        ],
        "exp_correct": "Đúng. Vì hệ số bất đối xứng dương lớn (`+2,35 > +1,0`) kết hợp độ nhọn cao khẳng định phân phối lệch phải rõ rệt và có đuôi dày chứa các đơn đặt tiệc văn phòng giá trị cao.",
        "exp_distractors": [
            "Sai. Vì phân phối chuẩn đối xứng phải có hệ số bất đối xứng xấp xỉ bằng `0`, không thể bằng `+2,35`.",
            "Sai. Vì phân phối lệch trái mang hệ số bất đối xứng âm (`< 0`), trong khi kết quả ở đây là dương `+2,35`.",
            "Sai. Vì nếu mọi đơn bằng nhau thì phương sai bằng 0 và không xác định được hệ số bất đối xứng dương lớn.",
        ],
    },
    {
        "stem": "Giám đốc Kinh doanh Phúc Long yêu cầu biết ngưỡng chi tiêu mà 90% số đơn hàng trong chuỗi đều nằm từ mức đó trở xuống (chỉ có 10% đơn lớn nhất vượt qua) để đặt mốc tặng quà hóa đơn cao. AI Agent cần trích xuất đại lượng phân vị nào trong bảng thống kê mô tả?",
        "correct": "Trích xuất chính xác giá trị phân vị thứ 90 (`P90`) trên cột doanh thu thuần của các đơn hàng",
        "distractors": [
            "Trích xuất giá trị trung vị phân vị thứ 50 vì trung vị luôn đại diện cho chín mươi phần trăm đơn",
            "Trích xuất giá trị độ lệch chuẩn rồi nhân với chín mươi phần trăm để làm mốc tặng quà khuyến mãi",
            "Trích xuất giá trị yếu vị xuất hiện nhiều nhất vì yếu vị luôn cắt đúng mười phần trăm nhóm đầu",
        ],
        "exp_correct": "Đúng. Vì theo định nghĩa thống kê, phân vị thứ 90 (`P90`) là điểm cắt chia tập dữ liệu đã sắp xếp sao cho 90% quan sát nhỏ hơn hoặc bằng nó và đúng 10% quan sát lớn hơn nó.",
        "exp_distractors": [
            "Sai. Vì trung vị (`P50`) chỉ bao phủ 50% số đơn hàng phía dưới chứ không phải 90%.",
            "Sai. Vì nhân độ lệch chuẩn với 0,90 không cho ra mốc giá trị hóa đơn phân tách 10% nhóm khách chi tiêu cao nhất.",
            "Sai. Vì yếu vị (Mode) chỉ là mức giá hay gặp nhất (thường là giá 1 ly trà lẻ), nằm rất thấp so với nhóm 10% dẫn đầu.",
        ],
    },
    {
        "stem": "Trong tệp `phuclong_pos_orders.csv`, phương sai (Variance) của doanh thu thuần trên một cụm quầy nhỏ `'Kiosk'` đo được là `400.000.000` (đơn vị: bình phương VNĐ). Khi quy đổi sang Độ lệch chuẩn `SD` để có cùng đơn vị tiền đồng dễ hiểu cho quản lý cửa hàng, kết quả bằng bao nhiêu?",
        "correct": "Độ lệch chuẩn đạt đúng 20.000 VNĐ bằng căn bậc hai số học của phương sai doanh thu",
        "distractors": [
            "Độ lệch chuẩn đạt đúng 200.000.000 VNĐ do lấy phương sai chia đôi cho hai nhóm khách hàng",
            "Độ lệch chuẩn đạt đúng 40.000 VNĐ do lấy căn bậc hai của phương sai rồi nhân đôi hai phía",
            "Độ lệch chuẩn giữ nguyên 400.000.000 VNĐ vì phương sai và độ lệch chuẩn là cùng một con số",
        ],
        "exp_correct": "Đúng. Vì độ lệch chuẩn (`SD`) bằng căn bậc hai của phương sai: `sqrt(400.000.000) = 20.000` VNĐ, đưa thước đo phân tán về lại đúng đơn vị VNĐ gốc.",
        "exp_distractors": [
            "Sai. Vì chia đôi phương sai vẫn mang đơn vị bình phương tiền tệ và sai hoàn toàn công thức căn bậc hai.",
            "Sai. Vì công thức độ lệch chuẩn không nhân đôi sau khi khai căn bậc hai.",
            "Sai. Vì phương sai là bình phương độ lệch nên lớn hơn rất nhiều và khác đơn vị đo so với độ lệch chuẩn.",
        ],
    },
    {
        "stem": "Khi chạy hàm tính ma trận tương quan trong môi trường cô lập cho Phúc Long giữa hai biến `% Giảm giá` (`Discount_Percent`) và `Tổng thanh toán thuần` (`Net_Revenue`), kết quả trả về hệ số Pearson `r = -0,28`. Ý nghĩa thực nghiệm sát nhất của con số này là gì?",
        "correct": "Tương quan nghịch nhẹ: các đơn áp giảm giá sâu chưa kích thích khách mua thêm đủ bù phần tiền giảm",
        "distractors": [
            "Tương quan thuận rất mạnh: cứ tăng mức phần trăm giảm giá thì tổng tiền thu về lại tăng gấp ba",
            "Hai biến có quan hệ tuyến tính tuyệt đối hoàn hảo vì giá trị âm 0,28 nằm sát biên âm một phẩy không",
            "Chứng tỏ thu ngân đã nhập sai toàn bộ dữ liệu vì giảm giá khuyến mãi bắt buộc phải làm tăng tiền thu",
        ],
        "exp_correct": "Đúng. Vì `r = -0,28` mang dấu âm nhẹ cho thấy khi `% Giảm giá` tăng lên, khách chủ yếu mua rẻ đúng món định sẵn thay vì gọi thêm món mới, khiến số tiền thuần cửa hàng thu về bị giảm nhẹ.",
        "exp_distractors": [
            "Sai. Vì dấu âm (`-0,28`) thể hiện biến thiên ngược chiều chứ không phải cùng tăng thuận chiều.",
            "Sai. Vì độ lớn `|-0,28| = 0,28 < 0,3` chỉ ở mức yếu - nhẹ, cách rất xa biên tuyến tính tuyệt đối `-1,0`.",
            "Sai. Vì hiện tượng khuyến mãi ăn mòn doanh thu thuần khi không kèm điều kiện giỏ hàng tối thiểu là thực tế kinh doanh rất phổ biến.",
        ],
    },
    {
        "stem": "Để nâng tỷ lệ bán kèm bánh ngọt (Attach Rate) ca trưa tại một cửa hàng Phúc Long Flagship từ mức hiện tại `18%` lên đúng mục tiêu `30%` trên quy mô 400 đơn thức uống mỗi trưa, cửa hàng cần có tổng cộng bao nhiêu đơn mua kèm bánh (tức tăng thêm bao nhiêu đơn so với hiện tại)?",
        "correct": "Cần đạt tổng cộng 120 đơn có bánh mỗi trưa, tức phải bán kèm tăng thêm 48 đơn so với mức 72 đơn cũ",
        "distractors": [
            "Cần đạt tổng cộng 90 đơn có bánh mỗi trưa, tức chỉ cần bán kèm tăng thêm 18 đơn so với hiện tại",
            "Cần đạt tổng cộng 192 đơn có bánh mỗi trưa, tức phải bán kèm tăng thêm 120 đơn mới đạt mục tiêu",
            "Cần đạt tổng cộng 30 đơn có bánh mỗi trưa vì ba mươi phần trăm tương ứng đúng ba mươi hóa đơn",
        ],
        "exp_correct": "Đúng. Vì hiện tại `18% * 400 = 72` đơn có bánh; mục tiêu `30% * 400 = 120` đơn có bánh; vậy cần chuyển đổi tăng thêm `120 - 72 = 48` đơn mỗi ca trưa.",
        "exp_distractors": [
            "Sai. Vì 90 đơn trên 400 đơn chỉ mới đạt `22,5%`, chưa chạm tới chỉ tiêu `30%` của Ban Giám đốc.",
            "Sai. Vì 192 đơn là do cộng chồng mức mục tiêu 120 vào mức cũ 72 (thành 48% tổng đơn), tính sai phép trừ chênh lệch.",
            "Sai. Vì nhầm lẫn giữa tỷ lệ 30% (trên mẫu 100 đơn) với quy mô thực tế 400 đơn mỗi ca trưa của cửa hàng.",
        ],
    },
    {
        "stem": "Khi trực quan hóa phân phối doanh thu giỏ hàng Phúc Long theo yêu cầu Nhiệm vụ 1, AI Agent vẽ biểu đồ phân phối tần số (Histogram) và kẻ thêm 3 đường thẳng đứng đánh dấu `Q1`, `Q2` (Median) và `Q3`. Khoảng cách nằm giữa hai đường kẻ `Q1` và `Q3` trên biểu đồ thể hiện điều gì?",
        "correct": "Bao trọn 50% lượng đơn hàng phổ biến nhất ở vùng trung tâm và có bề rộng chính bằng khoảng IQR",
        "distractors": [
            "Bao trọn 99% toàn bộ các đơn hàng của chuỗi kể cả các đơn đặt tiệc văn phòng ngoại lai lớn nhất",
            "Chỉ chứa đúng ba hóa đơn duy nhất nằm trùng khít lên ba vạch kẻ tứ phân vị trên trục hoành",
            "Luôn chia biểu đồ thành hai nửa trái phải có diện tích hình học đối xứng bằng nhau trong mọi tập mẫu",
        ],
        "exp_correct": "Đúng. Vì vạch `Q1` cắt 25% dưới và vạch `Q3` cắt 75% dưới, nên dải nằm giữa `Q1` và `Q3` chứa chính xác 50% khối lượng giao dịch trung tâm với độ rộng bằng `IQR = Q3 - Q1`.",
        "exp_distractors": [
            "Sai. Vì 25% đơn nhỏ dưới `Q1` và 25% đơn lớn trên `Q3` đều nằm bên ngoài khoảng giữa hai đường này.",
            "Sai. Vì khoảng giữa `Q1` và `Q3` chứa một nửa tổng số bản ghi của tập mẫu chứ không phải chỉ 3 đơn.",
            "Sai. Vì khi dữ liệu lệch phải, khoảng cách từ `Q2` đến `Q3` thường rộng hơn khoảng cách từ `Q1` đến `Q2`, không đối xứng.",
        ],
    },
    {
        "stem": "Tệp `phuclong_pos_orders.csv` có cột `Order_Channel` gồm 4 kênh: `'Dine-in'` (dùng tại quán), `'Takeaway'` (mua mang đi), `'GrabFood'` và `'ShopeeFood'`. Để so sánh đồng thời cả mức trung vị lẫn độ phân tán `IQR` và các điểm ngoại lai của `Net_Revenue` giữa cả 4 kênh trên cùng một khung hình, biểu đồ nào hiệu quả nhất?",
        "correct": "Biểu đồ hộp ghép nhóm theo bốn kênh đặt hàng hiển thị trực diện trung vị, hộp IQR và các chấm ngoại lai",
        "distractors": [
            "Biểu đồ tròn bốn miếng chỉ thể hiện tỷ trọng tổng doanh thu mà ẩn mất hoàn toàn độ phân tán và ngoại lai",
            "Biểu đồ đường nối liền bốn kênh đặt hàng như thể chúng là bốn tháng kế tiếp nhau trong một năm tài chính",
            "Một con số trung bình cộng duy nhất gộp chung cả bốn kênh lại mà không phân tách theo từng kênh bán",
        ],
        "exp_correct": "Đúng. Vì biểu đồ hộp phân nhóm (Grouped Boxplot) được thiết kế chuyên biệt để đặt cạnh nhau `Median`, `Q1`, `Q3`, râu hàng rào Tukey và các chấm ngoại lai của từng nhóm phân loại.",
        "exp_distractors": [
            "Sai. Vì biểu đồ tròn chỉ cho thấy phần trăm tổng, không thể nhìn thấy trung vị hay đơn ngoại lai của từng kênh.",
            "Sai. Vì 4 kênh đặt hàng là biến định danh không thứ tự, nối đường gấp khúc giữa các kênh gây hiểu lầm xu hướng giả.",
            "Sai. Vì gộp chung làm triệt tiêu hoàn toàn mục tiêu so sánh sự khác biệt hành vi giữa khách tại quán và khách gọi qua ứng dụng.",
        ],
    },
    {
        "stem": "Khi kết nối bảng giao dịch `phuclong_pos_orders.csv` (chứa trường `Item_SKU`) với bảng thực đơn `phuclong_menu_items.csv` (chứa khóa chính `SKU`, `Base_Cost`, `Margin_Pct`), mục đích phân tích cốt lõi của thao tác kết nối này là gì?",
        "correct": "Bổ sung thông tin giá vốn và biên lợi nhuận chuẩn của từng món để phân tích hiệu quả sinh lời giỏ hàng",
        "distractors": [
            "Xóa bỏ thông tin khung giờ đặt hàng `Hour_Of_Day` nhằm làm giảm một nửa kích thước tệp giao dịch",
            "Thay thế toàn bộ mã hóa đơn `Order_Code` bằng tên món nước để nhiều đơn hàng trùng mã nhau",
            "Biến điểm đánh giá hài lòng của khách hàng từ thang năm sao thành đơn vị tiền tệ Việt Nam đồng",
        ],
        "exp_correct": "Đúng. Vì bảng giao dịch POS chỉ lưu doanh thu và chiết khấu; kết nối qua khóa `Item_SKU = SKU` giúp lấy `Base_Cost` và `Margin_Pct` sang để biết giỏ hàng khuyến mãi đang lãi hay mỏng biên.",
        "exp_distractors": [
            "Sai. Vì kết nối bảng làm giàu thêm trường thông tin chứ không xóa cột khung giờ phục vụ phân tích ca bán.",
            "Sai. Vì `Order_Code` là khóa định danh hóa đơn độc lập, không bao giờ được ghi đè bằng tên món.",
            "Sai. Vì phép kết nối theo mã món không làm thay đổi thang đo của cột `Customer_Rating`.",
        ],
    },
    {
        "stem": "Khảo sát theo 3 mô hình cửa hàng (`Store_Format`: `'Flagship'`, `'Standard'`, `'Kiosk'`) của Phúc Long cho thấy tỷ lệ bán kèm bánh ngọt lần lượt đạt `28%`, `19%` và `6%`. Dữ liệu thực đơn cũng cho thấy quầy `'Kiosk'` diện tích nhỏ không có tủ trưng bày bánh nóng. Ý nghĩa vận hành của con số này là gì?",
        "correct": "Chỉ tiêu bán kèm bánh phải phân tầng theo mô hình quầy; với Kiosk chỉ nên đẩy bánh đóng gói gọn nhẹ",
        "distractors": [
            "Áp đặt ngay chỉ tiêu bán kèm bánh nóng 30% đồng loạt cho cả quầy Kiosk dù không có lò nướng bánh",
            "Đóng cửa toàn bộ mô hình Flagship vì tỷ lệ bán kèm 28% cao gây tốn thời gian gói bánh của thu ngân",
            "Kết luận khách hàng mua nước tại quầy Kiosk ghét ăn bánh ngọt hơn khách hàng tại quầy Standard",
        ],
        "exp_correct": "Đúng. Vì phân tích cắt lớp theo `Store_Format` cho thấy mức 6% tại `'Kiosk'` bắt nguồn từ giới hạn vật lý quầy kệ chứ không phải nhân viên yếu, từ đó thiết kế danh mục bánh đóng gói phù hợp mô hình.",
        "exp_distractors": [
            "Sai. Vì giao KPI bán bánh nóng cho quầy `'Kiosk'` không có tủ trưng bày và lò hâm là bất khả thi về vận hành.",
            "Sai. Vì mô hình `'Flagship'` đạt 28% đang mang lại biên lợi nhuận giỏ hàng cao nhất, là hình mẫu cần phát huy.",
            "Sai. Vì khách không mua do quầy `'Kiosk'` thiếu hàng trưng bày trực quan (hiệu ứng cung), không thể suy diễn họ ghét bánh.",
        ],
    },
    {
        "stem": "Trên ma trận tương quan đa biến (Correlation Matrix) gồm 4 biến định lượng của Phúc Long do hàm `corr()` xuất ra trong môi trường cô lập, toàn bộ các ô nằm trên đường chéo chính từ góc trên trái xuống góc dưới phải đều nhận giá trị bằng `+1,00`. Giải thích nào đúng bản chất toán học?",
        "correct": "Mỗi ô trên đường chéo chính là tương quan của chính một biến với bản thân nó nên luôn bằng dương một",
        "distractors": [
            "Chứng tỏ cả bốn biến đơn giá, giảm giá, tổng tiền và điểm đánh giá đều tăng giảm y hệt nhau 100%",
            "Là lỗi tràn bộ nhớ của hàm tính toán cần phải thay thế toàn bộ đường chéo chính bằng con số không",
            "Cho biết tổng doanh thu của Phúc Long đã đạt một trăm phần trăm chỉ tiêu kế hoạch cả năm tài chính",
        ],
        "exp_correct": "Đúng. Vì trong ma trận tương quan kích thước `4 * 4`, phần tử `(i, i)` trên đường chéo chính đo tương quan của biến thứ `i` với chính nó, nên về mặt đại số luôn bằng `+1,00`.",
        "exp_distractors": [
            "Sai. Vì mối liên hệ giữa hai biến khác nhau phải đọc ở các ô nằm ngoài đường chéo chính `(i != j)`.",
            "Sai. Vì đường chéo bằng `1,00` là tính chất chuẩn mực của mọi ma trận tương quan, sửa thành `0` là làm sai toán học.",
            "Sai. Vì ma trận tương quan không đo lường tỷ lệ hoàn thành kế hoạch doanh thu năm.",
        ],
    },
    {
        "stem": "Khi trích xuất danh sách các đơn hàng vượt hàng rào trên Tukey (`> 265.000` VNĐ) tại Phúc Long, AI Agent lọc ra đơn `PL_048` đặt lúc `14:30` chiều thứ Tư gồm 35 ly Trà Sữa Phúc Long và 20 phần bánh ngọt giao tới tòa nhà văn phòng với tổng tiền `2.850.000` VNĐ. Phân loại bản chất nào hợp lý nhất?",
        "correct": "Đơn đặt tiệc trà chiều văn phòng hợp lệ, cần tách riêng khi tính AOV khách lẻ và khai thác gói nhóm",
        "distractors": [
            "Chắc chắn là lỗi thu ngân kẹt bàn phím số nên phải sửa số lượng 35 ly về thành 3 ly ngay lập tức",
            "Là giao dịch gian lận thẻ tín dụng nên phải xóa trắng hóa đơn khỏi báo cáo kế toán cuối tháng",
            "Là mức chi tiêu bình thường của một cá nhân uống một mình nên dùng làm chuẩn trung vị toàn chuỗi",
        ],
        "exp_correct": "Đúng. Vì khung giờ `14:30` chiều ngày làm việc kèm cơ cấu 35 ly nước + 20 bánh giao tới tòa nhà văn phòng khớp hoàn toàn hành vi đặt tiệc trà chiều (Tea-break) công ty tại Phúc Long.",
        "exp_distractors": [
            "Sai. Vì cả số lượng nước (35) lẫn bánh (20) và tổng tiền đều khớp đơn giá thực đơn hợp lý, không phải kẹt một phím đơn lẻ.",
            "Sai. Vì xóa giao dịch hợp lệ 2,85 triệu đồng sẽ gây lệch sổ quỹ và mất khách hàng doanh nghiệp.",
            "Sai. Vì đây là đơn mua chung cho cả phòng ban (35 người), không thể lấy làm mức tiêu dùng của 1 khách phổ thông.",
        ],
    },
    # =========================================================================
    # CÂU 19 - 33: PHÂN TÍCH & CHẨN ĐOÁN (difficulty = 11)
    # =========================================================================
    {
        "stem": "Ma trận tương quan tại Phúc Long chỉ ra hệ số tương quan giữa `% Giảm giá` (`Discount_Percent`) và `Điểm đánh giá dịch vụ` (`Customer_Rating`) đạt `r = -0,46` (khi giảm giá càng sâu 30%, điểm sao khách chấm lại càng thấp). Khi khoan sâu theo khung giờ và kênh bán, nguyên nhân vận hành thực tế nào giải thích sắc bén nhất nghịch lý này?",
        "correct": "Khuyến mãi sâu làm bùng nổ đơn ứng dụng giờ cao điểm gây quá tải quầy, trễ món và tan đá làm khách chấm thấp",
        "distractors": [
            "Khách hàng Việt Nam luôn cảm thấy tức giận khi được mua trà sữa với mức giá rẻ hơn ngày thường",
            "Hệ số âm 0,46 chứng minh điểm đánh giá dịch vụ của khách hàng thực chất đã tăng thêm bốn mươi sáu phần trăm",
            "Chỉ cần tăng mức giảm giá lên 70% thì quầy pha chế sẽ tự động hết quá tải và điểm sao sẽ tăng lên tối đa",
        ],
        "exp_correct": "Đúng. Vì trong vận hành chuỗi đồ uống, chương trình giảm giá sâu trên GrabFood/ShopeeFood gây dồn đơn đột biến vượt công suất máy pha và đóng gói, kéo dài thời gian giao hàng khiến trải nghiệm sụt giảm.",
        "exp_distractors": [
            "Sai. Vì khách hàng thích ưu đãi giá, họ chấm điểm thấp là do chất lượng phục vụ và thời gian chờ bị ảnh hưởng bởi quá tải.",
            "Sai. Vì hệ số tương quan âm có nghĩa là khi biến này tăng thì biến kia có xu hướng giảm chứ không phải tăng 46%.",
            "Sai. Vì giảm giá 70% không có kiểm soát năng lực phục vụ sẽ càng làm quầy ùn tắc trầm trọng hơn.",
        ],
    },
    {
        "stem": "Giám đốc Kinh doanh Phúc Long thấy Trung bình cộng AOV toàn chuỗi là 128.000 VNĐ (do có 5% đơn đặt tiệc văn phòng từ 800.000 đến 2.000.000 VNĐ kéo lên, trong khi Trung vị chỉ đạt 78.000 VNĐ) nên quyết định đặt điều kiện: 'Chỉ tặng phiếu ưu đãi lần sau cho hóa đơn từ 130.000 VNĐ trở lên'. Hạn chế lớn nhất của quyết định này là gì?",
        "correct": "Đặt ngưỡng vượt xa trung vị 78.000 VNĐ khiến hơn bảy mươi phần trăm khách lẻ phổ thông thấy quá tầm và bỏ qua",
        "distractors": [
            "Ngưỡng 130.000 VNĐ quá thấp khiến một trăm phần trăm khách mua một ly trà lẻ đều dễ dàng nhận được quà",
            "Làm cho các đơn đặt tiệc văn phòng hai triệu đồng không đủ điều kiện nhận phiếu ưu đãi của chương trình",
            "Giúp kích thích tối đa nhóm khách đi một mình chỉ mua một ly trà đào 55.000 VNĐ mua thêm một chiếc bánh 29.000 VNĐ",
        ],
        "exp_correct": "Đúng. Vì khách đi 1 người phổ thông chi khoảng 55.000 - 78.000 VNĐ; ngưỡng kích cầu hiệu quả phải đặt nhỉnh hơn Trung vị một bước hợp lý (ví dụ 85.000 - 95.000 VNĐ để mua thêm 1 bánh), còn mốc 130.000 VNĐ dựa trên Mean bị lệch là quá xa tầm với.",
        "exp_distractors": [
            "Sai. Vì giá 1 ly trà lẻ chỉ khoảng 50.000 - 65.000 VNĐ, thấp hơn rất nhiều so với mốc 130.000 VNĐ.",
            "Sai. Vì đơn 2.000.000 VNĐ lớn hơn 130.000 VNĐ gấp 15 lần nên đương nhiên thừa điều kiện nhận phiếu.",
            "Sai. Vì `55.000 + 29.000 = 84.000` VNĐ vẫn còn thiếu tới 46.000 VNĐ nữa mới chạm mốc 130.000 VNĐ nên khách sẽ nản không mua thêm.",
        ],
    },
    {
        "stem": "Một sinh viên tính Tỷ lệ bán kèm bánh ngọt (Pastry Attach Rate) tại Phúc Long bằng công thức: lấy Tổng số lượng cái bánh bán ra chia cho Tổng số hóa đơn toàn chuỗi, thu được con số `42%`, trong khi thực tế chỉ có `16%` số hóa đơn có xuất hiện món bánh (do có 2 đơn tiệc văn phòng mua mỗi đơn 40 cái bánh). Lỗi sai công thức ở đây là gì?",
        "correct": "Nhầm lẫn giữa tổng sản lượng bánh (bị đơn sỉ làm phồng) với số lượng hóa đơn có phát sinh mua kèm bánh",
        "distractors": [
            "Chia cho tổng số hóa đơn làm kết quả 42% bị thấp hơn thực tế, lẽ ra phải nhân thêm một trăm lần nữa",
            "Hai công thức số lượng bánh và số lượng đơn có bánh luôn cho kết quả phần trăm bằng nhau trong mọi trường hợp",
            "Bánh ngọt không nằm trong tệp thực đơn của Phúc Long nên phép chia luôn trả về giá trị không xác định",
        ],
        "exp_correct": "Đúng. Vì `Attach Rate` đo xác suất một giỏ hàng có bán chéo thành công (`Số đơn có bánh / Tổng đơn có thức uống`); lấy tổng số cái bánh ở tử số khiến 2 đơn sỉ 80 cái bánh thổi phồng tỷ lệ giả tạo lên 42%.",
        "exp_distractors": [
            "Sai. Vì con số 42% đang bị thổi phồng cao gấp hơn 2,5 lần mức thực chất 16% chứ không phải bị tính thấp.",
            "Sai. Vì hai công thức chỉ bằng nhau khi mỗi đơn có bánh chỉ mua đúng 1 cái bánh duy nhất; khi có đơn mua nhiều bánh thì lệch rất xa.",
            "Sai. Vì nhóm `'Bánh & Ăn Kèm'` là một trong 6 danh mục chính thức trong `phuclong_menu_items.csv`.",
        ],
    },
    {
        "stem": "Khi tính hệ số tương quan giữa `Đơn giá món` (`Unit_Price`) và `Tổng tiền hóa đơn` (`Total_Amount`) tại Phúc Long mà chưa tách lọc 3 đơn đặt tiệc công ty mua 40 ly giá rẻ 45.000 VNĐ (tổng tiền 1.800.000 VNĐ), kết quả Pearson bất ngờ ra âm `-0,35` dù với 57 đơn khách lẻ còn lại đơn giá cao hơn thì tổng tiền cao hơn (`r = +0,68`). Hiện tượng gì đã xảy ra?",
        "correct": "Ba điểm ngoại lai đòn bẩy lớn ở góc đơn giá thấp - tổng tiền cực cao đã bẻ cong và đảo dấu đường tuyến tính Pearson",
        "distractors": [
            "Hệ số Pearson hoàn toàn miễn nhiễm trước các điểm ngoại lai nên con số âm 0,35 phản ánh đúng 57 khách lẻ",
            "Hàm tính tương quan trong môi trường cô lập bị lỗi dấu trừ khi gặp các con số chia hết cho bốn mươi lăm nghìn",
            "Chứng minh khách lẻ mua một ly nước đắt tiền hơn luôn phải trả tổng số tiền ít hơn khách mua một ly nước rẻ",
        ],
        "exp_correct": "Đúng. Vì hệ số tương quan Pearson cực kỳ nhạy cảm với điểm ngoại lai có độ đòn bẩy cao (High-leverage Outliers); chỉ 3 đơn sỉ 1,8 triệu đồng đủ kéo nghiêng đường hồi quy làm đảo ngược dấu của 95% mẫu khách lẻ.",
        "exp_distractors": [
            "Sai. Vì Spearman mới kháng ngoại lai nhờ tính theo hạng, còn Pearson tính theo tích độ lệch bình phương nên bị ngoại lai chi phối rất mạnh.",
            "Sai. Vì phép tính đại số hoàn toàn không bị lỗi theo bội số 45.000, nguyên nhân nằm ở cấu trúc phân phối mẫu có ngoại lai.",
            "Sai. Vì với khách mua 1 ly lẻ không giảm giá, đơn giá cao hơn thì tổng thanh toán chắc chắn cao hơn.",
        ],
    },
    {
        "stem": "Trong báo cáo nháp gửi Ban Giám đốc Phúc Long, AI Agent nhận xét: 'Khung giờ 12 giờ trưa có số lượng đơn hàng cao nhất ngày và điểm đánh giá trung bình thấp nhất ngày (`3,6 sao`), suy ra thức uống pha buổi trưa có công thức nguyên liệu dở hơn buổi sáng'. Lỗi suy luận chẩn đoán ở đây là gì?",
        "correct": "Vội quy kết lỗi công thức nguyên liệu mà bỏ qua giả thuyết thời gian chờ lâu giờ cao điểm trưa làm khách giảm điểm",
        "distractors": [
            "Điểm đánh giá 3,6 sao trên thang 5 sao là mức điểm tuyệt đối hoàn hảo không cần tìm hiểu nguyên nhân",
            "Khung giờ 12 giờ trưa thực chất luôn là giờ vắng khách nhất của tất cả các cửa hàng văn phòng Phúc Long",
            "Không được phép tính điểm đánh giá trung bình theo khung giờ vì khung giờ là biến văn bản không cấu trúc",
        ],
        "exp_correct": "Đúng. Vì công thức định lượng trà và sữa của chuỗi là cố định cả ngày; việc điểm sao giảm đúng vào đỉnh cao điểm 12 giờ trưa gợi ý mạnh mẽ nguyên nhân tắc nghẽn phục vụ và giao hàng trễ cần kiểm chứng trước tiên.",
        "exp_distractors": [
            "Sai. Vì mức 3,6/5,0 sao thấp hơn đáng kể so với chuẩn dịch vụ 4,5+ sao buổi sáng, là tín hiệu cảnh báo rõ rệt.",
            "Sai. Vì đề bài và thực tế vận hành đều ghi nhận 11:30 - 13:30 là khung giờ cao điểm ăn trưa đông khách nhất tại khu văn phòng.",
            "Sai. Vì `Hour_Of_Day` là số nguyên `[7 - 22]`, hoàn toàn nhóm được để so sánh chất lượng dịch vụ theo ca.",
        ],
    },
    {
        "stem": "Một chuyên viên tại Phúc Long cộng trung bình không trọng số cột `Margin_Pct` của 6 nhóm món trong tệp `phuclong_menu_items.csv` ra `62%`, rồi báo cáo rằng 'Tỷ suất lợi nhuận gộp thực tế tháng này của toàn chuỗi đạt đúng 62%'. Vì sao cách tính này dẫn tới sai số tài chính lớn?",
        "correct": "Bỏ qua trọng số sản lượng bán thực tế của từng món và chưa trừ khoản chiết khấu khuyến mãi trên hóa đơn POS",
        "distractors": [
            "Trung bình cộng đơn giản của bảng thực đơn luôn bằng khít một trăm phần trăm biên lợi nhuận thực tế cuối tháng",
            "Tệp thực đơn có sáu nhóm món nên bắt buộc phải chia tổng phần trăm cho mười hai thay vì chia cho sáu",
            "Khoản chiết khấu khuyến mãi trên hóa đơn chỉ làm tăng thêm chứ không bao giờ làm giảm biên lợi nhuận thực tế",
        ],
        "exp_correct": "Đúng. Vì `Margin_Pct` trên thực đơn chỉ là biên định mức theo giá niêm yết của từng SKU đơn lẻ; biên lợi nhuận thực tế của chuỗi phụ thuộc sản lượng bán từng món (cơ cấu tiêu thụ) và bị giảm trực tiếp bởi `Discount_Amount`.",
        "exp_distractors": [
            "Sai. Vì nếu khách mua toàn món biên thấp kèm mã giảm giá 30% thì biên thực tế sẽ thấp hơn rất xa con số trung bình thực đơn 62%.",
            "Sai. Vì vấn đề nằm ở việc thiếu trọng số doanh thu thực tế và chiết khấu, không phải chia cho 12.",
            "Sai. Vì giảm giá khuyến mãi làm giảm doanh thu thuần trong khi giá vốn ly nước giữ nguyên, nên chắc chắn làm giảm biên lợi nhuận.",
        ],
    },
    {
        "stem": "Khi khảo sát tệp `phuclong_pos_orders.csv`, một sinh viên thấy mỗi dòng lưu 1 món trong hóa đơn (nếu 1 hóa đơn `ORD_501` mua 1 Trà Đào và 1 Bánh ngọt thì tách thành 2 dòng có cùng mã `Order_Code = 'ORD_501'`). Nếu sinh viên tính AOV bằng lệnh lấy trung bình cộng trực tiếp cột `Net_Revenue` của toàn bộ các dòng mà quên gộp nhóm theo `Order_Code` trước, sai lệch gì sẽ xảy ra?",
        "correct": "Biến chỉ số giá trị trung bình giỏ hàng AOV thành giá trị trung bình của một dòng món lẻ, làm AOV tụt thấp giả tạo",
        "distractors": [
            "Làm cho chỉ số AOV tăng vọt lên gấp ba lần so với giá trị thực tế của mỗi hóa đơn khách thanh toán",
            "Hai cách tính theo dòng món lẻ và gộp theo mã hóa đơn luôn cho ra cùng một con số AOV không đổi",
            "Tự động xóa mất toàn bộ các dòng bánh ngọt có chung mã hóa đơn với dòng thức uống đứng phía trên",
        ],
        "exp_correct": "Đúng. Vì một hóa đơn nhiều món bị tách thành nhiều dòng; nếu không cộng gộp (`groupby('Order_Code').sum()`) trước khi tính trung bình/trung vị thì mẫu số bị phình thành tổng số dòng món (Item Lines) thay vì tổng số đơn hàng.",
        "exp_distractors": [
            "Sai. Vì tổng doanh thu giữ nguyên mà chia cho số dòng món lớn hơn số hóa đơn thì kết quả phải giảm tụt xuống chứ không tăng.",
            "Sai. Vì chỉ khi mọi khách hàng đều mua đúng 1 món duy nhất thì hai phép tính mới bằng nhau; có bán kèm bánh thì chắc chắn khác nhau.",
            "Sai. Vì lệnh tính trung bình cột không xóa dòng bản ghi nhưng tính sai đơn vị quan sát từ cấp Hóa đơn xuống cấp Món hàng.",
        ],
    },
    {
        "stem": "So sánh hai khung giờ tại Phúc Long: Ca sáng (7 giờ - 9 giờ) có `Attach Rate` bánh ngọt đạt `26%` (khách mua bánh mì/bánh sừng bò ăn sáng nhanh), Ca tối (18 giờ - 21 giờ) có AOV cao gấp rưỡi ca sáng nhưng `Attach Rate` bánh ngọt chỉ đạt `11%`. Chẩn đoán hành vi nào giải thích hợp lý sự khác biệt này?",
        "correct": "Buổi tối khách thường đã ăn tối no và đi theo nhóm nhiều người gọi nhiều ly nước nên AOV cao dù ít gọi bánh",
        "distractors": [
            "Doanh thu đơn hàng buổi tối cao hơn chắc chắn đồng nghĩa tỷ lệ mua kèm bánh buổi tối phải cao hơn buổi sáng",
            "Con số AOV buổi tối cao gấp rưỡi là lỗi tính toán vì không thể có đơn hàng cao tiền mà lại thiếu bánh ngọt",
            "Cần ngừng bán hoàn toàn bánh ngọt vào buổi sáng vì tỷ lệ 26% chứng tỏ khách buổi sáng không thích ăn bánh",
        ],
        "exp_correct": "Đúng. Vì AOV cấu thành từ `Số lượng món * Đơn giá`; buổi tối khách đi nhóm 3 - 4 bạn gọi 4 ly thức uống đá xay cỡ lớn thì AOV vọt cao dù không ăn thêm bánh sau bữa tối.",
        "exp_distractors": [
            "Sai. Vì đánh đồng quy mô tiền hóa đơn (do đi đông người mua nước) với tỷ lệ bán chéo danh mục bánh là suy luận sai.",
            "Sai. Vì một đơn 4 ly nước giá 65.000 VNĐ đạt 260.000 VNĐ cao hơn hẳn 1 đơn sáng 1 cà phê + 1 bánh 85.000 VNĐ là hoàn toàn đúng số học.",
            "Sai. Vì mức 26% ca sáng đang dẫn đầu toàn chuỗi, chứng tỏ nhu cầu ăn sáng kèm đồ uống rất mạnh cần đẩy mạnh hơn nữa.",
        ],
    },
    {
        "stem": "Khi vẽ biểu đồ nhiệt tương quan (Correlation Heatmap) cho Phúc Long, một sinh viên đưa luôn cả cột `Hour_Of_Day` (từ 7 giờ sáng đến 22 giờ đêm) vào tính Pearson với `Net_Revenue` và thấy `r = +0,05` gần bằng 0, từ đó kết luận 'Khung giờ trong ngày hoàn toàn không ảnh hưởng gì đến doanh thu đơn hàng'. Sai lầm phân tích ở đây là gì?",
        "correct": "Doanh thu biến thiên theo nhịp chu kỳ lên trưa - xuống chiều - lên tối phi tuyến tính nên Pearson thẳng bằng không đã bỏ lọt quy luật",
        "distractors": [
            "Hệ số r bằng dương 0,05 là mức tương quan tuyến tính cực mạnh chứng tỏ càng về khuya doanh thu càng tăng vọt",
            "Biến khung giờ từ 7 đến 22 không thể vẽ biểu đồ cột hay hộp theo ca mà bắt buộc chỉ dùng hệ số Pearson",
            "Kết luận hoàn toàn đúng vì tại mọi quán cà phê lượng khách lúc 15 giờ chiều luôn bằng khít lúc 12 giờ trưa",
        ],
        "exp_correct": "Đúng. Vì nhịp tiêu dùng trong ngày có hình sóng nhiều đỉnh (cao lúc 8h, cao vọt lúc 12h, trũng lúc 15h, cao lại lúc 20h) chứ không tăng đều một đường thẳng từ 7h đến 22h; chỉ nhìn `r = 0,05` sẽ bỏ lọt hoàn toàn quy luật giờ cao điểm.",
        "exp_distractors": [
            "Sai. Vì `|r| = 0,05 < 0,3` là mức tương quan tuyến tính gần như bằng 0 chứ không phải cực mạnh.",
            "Sai. Vì chia khung giờ thành các ca (Sáng, Trưa, Chiều, Tối) để so sánh trung vị và biểu đồ hộp chính là cách làm chuẩn xác.",
            "Sai. Vì thực tế ngành đồ uống luôn có sự chênh lệch rất lớn giữa giờ cao điểm trưa/tối và giờ thấp điểm giữa buổi chiều.",
        ],
    },
    {
        "stem": "Trong quá trình kiểm tra kết quả phân tích giỏ hàng Phúc Long do AI Agent xuất ra, chuyên viên thấy báo cáo đề xuất ghép gói ưu đãi: 'Mua Trà Đào tặng giảm 50% Cà Phê Đen Đá' vì cả hai món đều có doanh số đơn lẻ đứng đầu chuỗi. Dưới góc nhìn phân tích giỏ hàng (Market Basket Analysis), vì sao đề xuất này mắc lỗi logic sản phẩm?",
        "correct": "Nhầm lẫn hai món đồ uống bán chạy độc lập thay thế nhau thành cặp món bổ trợ mua cùng trong một giỏ hàng cá nhân",
        "distractors": [
            "Một khách hàng đi một mình vào buổi trưa luôn có thói quen uống cùng lúc vừa một ly trà đào vừa một ly cà phê đen",
            "Hai món đứng đầu doanh số đơn lẻ thì tần suất xuất hiện chung trong hóa đơn một người chắc chắn đạt một trăm phần trăm",
            "Trà đào và cà phê đen có biên lợi nhuận âm nên ghép gói với nhau sẽ làm cửa hàng lỗ gấp đôi trên từng ly",
        ],
        "exp_correct": "Đúng. Vì Trà Đào và Cà Phê Đen là hai thức uống thay thế nhau (khách lẻ thường chọn 1 trong 2 loại nước); bán chéo (Cross-selling) tăng `Attach Rate` phải ghép hai danh mục bổ trợ xuất hiện cùng nhau như Thức uống + Bánh ngọt.",
        "exp_distractors": [
            "Sai. Vì một cá nhân rất hiếm khi tự uống liền lúc cả cốc trà trái cây lớn lẫn cốc cà phê đen trong một bữa trưa.",
            "Sai. Vì hai món bán chạy riêng rẽ ở các đơn khác nhau có thể có tần suất mua chung (Co-occurrence) trên đơn 1 người rất thấp.",
            "Sai. Vì cả trà và cà phê đều là nhóm đồ uống có biên lợi nhuận gộp định mức cao hàng đầu tại Phúc Long.",
        ],
    },
    {
        "stem": "Khi đánh giá hiệu quả chương trình giảm giá 25% trên kênh giao hàng ứng dụng của Phúc Long, dữ liệu cho thấy số lượng đơn tăng thêm 20%, nhưng sau khi trừ chiết khấu 25% và phí chiết khấu nền tảng ứng dụng 20%, tổng lợi nhuận gộp thu về lại thấp hơn tuần không khuyến mãi 18%. Bài học chẩn đoán cốt lõi là gì?",
        "correct": "Sản lượng tăng 20% không đủ bù đắp phần biên lợi nhuận bị bào mòn kép bởi mã giảm giá và phí sàn giao hàng",
        "distractors": [
            "Cứ số lượng đơn hàng tăng thêm hai mươi phần trăm thì lợi nhuận ròng chắc chắn phải tăng tối thiểu hai mươi phần trăm",
            "Phí chiết khấu của sàn ứng dụng giao đồ ăn luôn được hoàn trả lại gấp đôi vào doanh thu thuần của cửa hàng",
            "Chỉ cần nâng mức giảm giá lên 40% trên ứng dụng thì biên lợi nhuận mỗi ly trà sữa sẽ tự động phục hồi dương",
        ],
        "exp_correct": "Đúng. Vì khi giảm giá sâu kết hợp phí chiết khấu sàn cao, lợi nhuận đơn vị trên mỗi ly giảm rất mạnh; mức tăng 20% sản lượng chưa vượt qua điểm hòa vốn khuyến mãi nên làm sụt 18% tổng lãi gộp.",
        "exp_distractors": [
            "Sai. Vì nhầm lẫn tốc độ tăng sản lượng đơn hàng với tăng trưởng lợi nhuận mà quên tính độ co giãn và chi phí khuyến mãi.",
            "Sai. Vì phí hoa hồng nền tảng giao hàng là khoản chi phí khấu trừ chứ không phải khoản cộng thêm doanh thu.",
            "Sai. Vì giảm giá 40% cộng phí sàn 20% sẽ đẩy biên lợi nhuận đơn vị xuống mức lỗ trực tiếp trên từng ly bán ra.",
        ],
    },
    {
        "stem": "Tệp dữ liệu mẫu của một cửa hàng Phúc Long mới mở chỉ có 60 giao dịch, trong đó phân vị thứ 99 (`P99`) do hàm nội suy trả về phụ thuộc hoàn toàn vào đúng 1 đơn hàng lớn nhất duy nhất trong tệp. Khi trình bày báo cáo thống kê, chuyên viên DA cần lưu ý điều gì về độ ổn định của `P99`?",
        "correct": "Trên mẫu nhỏ 60 dòng, P99 cực kỳ nhạy cảm với một điểm cực trị đơn lẻ nên cần ghi rõ quy mô mẫu và dùng kèm Q3",
        "distractors": [
            "Chỉ số P99 tính trên 60 dòng luôn bất biến tuyệt đối ngay cả khi có thêm một đơn đặt tiệc mười triệu đồng",
            "Phân vị thứ 99 trên mẫu 60 dòng luôn nhỏ hơn phân vị thứ 75 nên không bao giờ dùng để tham khảo được",
            "Cần nhân con số P99 của 60 dòng với sáu mươi lần để suy ra tổng doanh thu năm của toàn chuỗi một trăm năm mươi quán",
        ],
        "exp_correct": "Đúng. Vì với `n = 60`, 1% đuôi trên chỉ tương ứng `0,6` quan sát (nội suy sát giá trị `Max`); chỉ số `P99` chỉ thực sự bền vững khi chạy trên tập nhật ký POS hàng chục nghìn đơn, nên trên mẫu nhỏ cần diễn giải thận trọng cùng `Q3`.",
        "exp_distractors": [
            "Sai. Vì nếu xuất hiện thêm 1 đơn 10 triệu đồng trên mẫu 60 dòng, giá trị `P99` sẽ nhảy vọt theo ngay lập tức.",
            "Sai. Vì theo định nghĩa toán học `P99` luôn lớn hơn hoặc bằng `Q3` (`P75`) trên cùng một tập dữ liệu.",
            "Sai. Vì `P99` là mốc giá trị của 1 đơn hàng ở đuôi phân phối, nhân với 60 không mang ý nghĩa tổng doanh thu năm.",
        ],
    },
    {
        "stem": "Một sinh viên kiểm tra nhật ký chạy của AI Agent trong bài thực hành Phúc Long và thấy Agent tính Độ lệch chuẩn mẫu (`ddof=1`) ra `48.210` VNĐ, trong khi sinh viên tính tay theo công thức tổng thể (`ddof=0`, chia cho `n` thay vì `n - 1`) trên 60 dòng ra `47.806` VNĐ. Chẩn đoán kỹ thuật nào đúng về sự chênh lệch nhỏ này?",
        "correct": "Sự khác biệt đến từ bậc tự do hiệu chỉnh Bessel (`n - 1` cho mẫu khảo sát so với `n` cho tổng thể), trong đó dùng mẫu `n - 1` là chuẩn EDA",
        "distractors": [
            "Môi trường tính toán cô lập đã bịa đặt ngẫu nhiên thêm 404 đồng vào kết quả độ lệch chuẩn của tập dữ liệu",
            "Cả hai phép tính đều sai hoàn toàn vì độ lệch chuẩn của sáu mươi dòng bắt buộc phải bằng đúng khoảng tứ phân vị",
            "Sự chênh lệch này chứng tỏ tệp CSV bị thiếu mất một dòng dữ liệu có doanh thu đúng bằng bốn trăm linh bốn đồng",
        ],
        "exp_correct": "Đúng. Vì 60 giao dịch là một tập mẫu trích ra từ hàng triệu giao dịch của Phúc Long; thư viện thống kê chuẩn mặc định chia cho `n - 1` (`ddof=1`) để ước lượng không chệch phương sai tổng thể.",
        "exp_distractors": [
            "Sai. Vì `48.210 * sqrt(59/60) = 47.806` khớp chính xác 100% công thức toán học chứ hoàn toàn không phải ảo giác số học.",
            "Sai. Vì độ lệch chuẩn `SD` và khoảng tứ phân vị `IQR` có công thức định nghĩa khác hẳn nhau, không bắt buộc bằng nhau.",
            "Sai. Vì 404 VNĐ là chênh lệch hệ số `sqrt(60/59)` chứ không phải giá trị của một dòng bản ghi bị mất.",
        ],
    },
    {
        "stem": "Khi phân tích điểm đánh giá hài lòng `Customer_Rating` (chỉ nhận số nguyên `1, 2, 3, 4, 5` sao) tại Phúc Long, 85% khách hàng chấm 5 sao hoặc 4 sao làm Trung vị bằng `5,0` và cả `Q1 = 4,0`, `Q3 = 5,0`. Nếu chỉ báo cáo Trung vị bằng `5,0` sao cho tất cả các cửa hàng thì quản lý vùng sẽ gặp khó khăn gì?",
        "correct": "Trung vị bị bão hòa ở mức trần 5 sao làm mất độ phân giải để phân biệt quán có 5% hay 20% khách chấm 1 - 2 sao",
        "distractors": [
            "Trung vị bằng 5 sao chứng tỏ không có bất kỳ khách hàng nào trong toàn chuỗi từng chấm điểm 1 sao hay 2 sao",
            "Thang điểm từ 1 đến 5 sao không cho phép đếm tỷ lệ phần trăm nhóm khách hàng không hài lòng dưới 3 sao",
            "Khi trung vị bằng 5 sao thì giá trị trung bình cộng bắt buộc phải lớn hơn 5,5 sao trên báo cáo tổng hợp",
        ],
        "exp_correct": "Đúng. Vì trên thang rời rạc hẹp 1 - 5 sao bị lệch trái mạnh về điểm 5, Trung vị nhiều quán đều bằng `5,0`; cần kết hợp thêm Trung bình cộng (ví dụ `4,62` vs `4,15`) và đặc biệt là Tỷ lệ đánh giá tiêu cực (`% Rating <= 2 sao`) để phát hiện quán yếu.",
        "exp_distractors": [
            "Sai. Vì chỉ cần hơn 50% khách chấm 5 sao là Trung vị đã bằng 5,0 dù phía dưới vẫn có thể tồn tại 15% - 20% khách chấm 1 sao bức xúc.",
            "Sai. Vì tính tỷ lệ phần trăm khách chấm 1 - 2 sao (Detractors %) là chỉ số quản trị chất lượng dịch vụ cực kỳ hiệu quả.",
            "Sai. Vì điểm tối đa là 5 sao nên giá trị trung bình cộng luôn phải nhỏ hơn hoặc bằng 5,0 sao (`Mean <= Max`).",
        ],
    },
    {
        "stem": "Trong báo cáo tổng kết Phúc Long, một nhóm sinh viên thấy cặp món 'Trà Sữa Phúc Long + Bánh Tiramisu' xuất hiện chung trong 12 hóa đơn ca trưa nên đề xuất: 'Bắt buộc mọi khách hàng gọi Trà Sữa buổi trưa đều phải mua kèm Bánh Tiramisu, không bán lẻ từng món'. Vì sao khuyến nghị này sai lầm về mặt kinh doanh?",
        "correct": "Biến ưu đãi gợi ý mua kèm tự nguyện thành ép mua bắt buộc sẽ đẩy nhóm khách chỉ có nhu cầu uống nước rời sang đối thủ",
        "distractors": [
            "Ép buộc mua kèm luôn giữ nguyên một trăm phần trăm lượng khách cũ và làm tăng gấp đôi điểm hài lòng dịch vụ",
            "Luật thống kê quy định mọi cặp sản phẩm có tần suất mua chung dương đều cấm bán riêng lẻ trên thực đơn",
            "Bánh Tiramisu có giá bán bằng không đồng nên bán kèm bắt buộc không mang lại thêm doanh thu cho cửa hàng",
        ],
        "exp_correct": "Đúng. Vì quy tắc ứng dụng phân tích giỏ hàng là thiết kế gói ưu đãi hấp dẫn (Combo khuyến khích nâng cấp giỏ hàng) song song giữ lựa chọn mua lẻ, tuyệt đối không ép mua gây phản cảm và mất khách cốt lõi.",
        "exp_distractors": [
            "Sai. Vì tới hơn 80% khách ca trưa hiện chỉ muốn uống nước giải khát sau bữa ăn, ép mua thêm bánh sẽ làm sụt giảm mạnh số đơn.",
            "Sai. Vì thống kê chỉ cung cấp thông tin hành vi để thiết kế ưu đãi chứ không có điều luật nào cấm bán lẻ sản phẩm chủ lực.",
            "Sai. Vì bánh ngọt tại Phúc Long có đơn giá niêm yết dương rõ ràng trong bảng `phuclong_menu_items.csv`.",
        ],
    },
    # =========================================================================
    # CÂU 34 - 45: SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6)
    # =========================================================================
    {
        "stem": "Bạn cần thiết kế gói kỹ năng phân tích thống kê tự động (`phuclong_statistical_agent`) trên Google Antigravity để khảo sát toàn diện cột doanh thu đơn hàng `phuclong_pos_orders.csv`. Cấu hình đầu ra nào trong môi trường cô lập (Sandbox) cung cấp bộ chỉ số đầy đủ và chuẩn xác nhất theo yêu cầu nghiệp vụ?",
        "correct": "Gộp theo mã hóa đơn trước, tính trọn bộ tập trung, phân tán, phân vị Q1 đến P99, độ lệch, độ nhọn và vẽ Histogram kèm vạch Q1-Q3",
        "distractors": [
            "Tính trung bình cộng trực tiếp trên từng dòng món lẻ mà không gộp hóa đơn và lược bỏ toàn bộ các chỉ số phân vị",
            "Để mô hình ngôn ngữ đọc lướt ba mươi dòng đầu tiên rồi tự ước lượng độ lệch chuẩn và hệ số bất đối xứng bằng lời",
            "Xóa bỏ toàn bộ các đơn hàng trên một trăm nghìn đồng trước khi tính để ép hệ số bất đối xứng về bằng không",
        ],
        "exp_correct": "Đúng. Vì luồng xử lý này đảm bảo đúng đơn vị phân tích cấp Hóa đơn (`Order_Code`), tính toán tất định đầy đủ 4 nhóm thước đo (tập trung, phân tán, phân vị `Q1..P99`, hình dạng `Skewness/Kurtosis`) và trực quan hóa chuẩn mực.",
        "exp_distractors": [
            "Sai. Vì quên gộp theo mã hóa đơn sẽ làm sai lệch AOV và thiếu phân vị khiến báo cáo mất khả năng phân đoạn khách hàng.",
            "Sai. Vì ước lượng căn bậc hai phương sai và bậc ba độ lệch bằng mô hình ngôn ngữ chắc chắn sinh sai số ảo giác.",
            "Sai. Vì cắt cụt các đơn trên 100.000 VNĐ sẽ xóa mất nhóm khách hàng giá trị cao thực sự của chuỗi Phúc Long.",
        ],
    },
    {
        "stem": "Để đạt mục tiêu nâng Tỷ lệ bán kèm bánh ngọt (Attach Rate) khung giờ trưa (11:30 - 13:30) tại Phúc Long từ `18%` lên `30%` mà vẫn bảo vệ biên lợi nhuận gộp toàn chuỗi, chiến lược thiết kế 2 gói sản phẩm (Combo) dựa trên dữ liệu thực đơn nào tối ưu nhất?",
        "correct": "Ghép thức uống chủ lực biên lãi cao (Trà Đào, Trà Sữa) với bánh ngọt phổ biến, đặt giá gói nhỉnh hơn trung vị lẻ kèm ưu đãi nhẹ 10-15%",
        "distractors": [
            "Giảm giá đồng loạt năm mươi phần trăm cho toàn bộ thực đơn thức uống đơn lẻ mà không cần điều kiện mua kèm bánh",
            "Ghép hai món có giá vốn cao nhất và ít khách gọi nhất thành gói cố định trị giá trên ba trăm nghìn đồng cho một người",
            "Tặng miễn phí một chiếc bánh ngọt trị giá bốn mươi lăm nghìn đồng cho mọi hóa đơn mua một ly trà ba mươi lăm nghìn đồng",
        ],
        "exp_correct": "Đúng. Vì thức uống có `Margin_Pct` rất cao (~70%) đóng vai trò đệm biên lợi nhuận cho mức ưu đãi gói 10-15%, vừa tạo động lực rõ rệt cho khách trưa thêm bánh vào giỏ vừa tăng tổng lãi gộp tiền tuyệt đối trên mỗi đơn.",
        "exp_distractors": [
            "Sai. Vì giảm giá 50% nước uống đơn lẻ không hề làm tăng `Attach Rate` bánh ngọt mà còn phá nát biên lợi nhuận chuỗi.",
            "Sai. Vì ghép món kén khách ở mức giá 300.000 VNĐ vượt xa nhu cầu ăn trưa cá nhân nên tỷ lệ chuyển đổi sẽ rất thấp.",
            "Sai. Vì tặng bánh đắt hơn cả tiền ly nước sẽ khiến cửa hàng chịu lỗ gộp trực tiếp trên từng giao dịch phát sinh.",
        ],
    },
    {
        "stem": "Từ chẩn đoán rằng các đợt giảm giá sâu 30% trên ứng dụng giao hàng làm quá tải quầy pha chế giờ cao điểm và kéo tụt điểm đánh giá dịch vụ (`r = -0,46`), bạn hãy thiết kế giải pháp điều phối khuyến mãi thông minh dựa trên dữ liệu cho Phúc Long?",
        "correct": "Dịch chuyển mã ưu đãi sang khung giờ thấp điểm chiều (14:30 - 16:30) và gắn điều kiện giá trị giỏ hàng tối thiểu vượt trung vị",
        "distractors": [
            "Dồn toàn bộ ngân sách giảm giá sâu 40% vào đúng khung giờ cao điểm 12 giờ trưa tại các cửa hàng đang thiếu nhân viên",
            "Ngừng hợp tác hoàn toàn với mọi nền tảng giao đồ ăn trực tuyến ở tất cả các khung giờ trong suốt cả năm tài chính",
            "Tắt tính năng chấm điểm đánh giá sao của khách hàng trên ứng dụng để hệ số tương quan không còn hiển thị dấu âm",
        ],
        "exp_correct": "Đúng. Vì đưa ưu đãi về khung giờ trũng (Off-peak 14:30 - 16:30) kèm ngưỡng giỏ hàng tối thiểu vừa tận dụng công suất nhàn rỗi của nhân viên pha chế (giữ vững điểm 5 sao), vừa nâng thực chất AOV thay vì bào mòn đơn giờ trưa.",
        "exp_distractors": [
            "Sai. Vì dồn thêm khuyến mãi sâu vào đúng lúc quầy đang quá tải 12 giờ trưa sẽ làm thời gian trễ đơn và điểm 1 sao tăng vọt.",
            "Sai. Vì cắt bỏ hoàn toàn kênh giao hàng trực tuyến làm mất mảng doanh thu lớn của tệp khách hàng văn phòng ngại ra nắng.",
            "Sai. Vì bịt mắt tắt kênh phản hồi của khách hàng không giải quyết được sự cố chất lượng vận hành thực tế.",
        ],
    },
    {
        "stem": "Khi thiết kế mô-đun phát hiện đơn hàng dị biệt bằng hàng rào Tukey `1,5 * IQR` cho Phúc Long, thay vì chỉ in ra một danh sách mã đơn khô khan, đầu ra báo cáo cần được kiến trúc thêm những chiều thông tin nào để Ban Vận hành hành động được ngay?",
        "correct": "Kết hợp mã đơn, giờ đặt, kênh bán, số lượng ly, cơ cấu món và gắn nhãn phân biệt nghi đơn tiệc B2B với nghi lỗi nhập thu ngân",
        "distractors": [
            "Chỉ in duy nhất tổng số lượng đơn dị biệt của cả tháng mà ẩn toàn bộ mã hóa đơn, cửa hàng và chi tiết món gọi",
            "Tự động chia nhỏ mọi đơn hàng vượt hàng rào trên thành nhiều đơn nhỏ dưới ngưỡng Q1 rồi ghi đè vào tệp gốc",
            "Xóa bỏ cột giờ đặt và kênh bán khỏi bảng trích xuất để bảng kết quả chỉ còn duy nhất cột tên thương hiệu",
        ],
        "exp_correct": "Đúng. Vì cung cấp đầy đủ ngữ cảnh `[Order_Code, Store_Code, Hour_Of_Day, Order_Channel, Cup_Quantity, Item_Category, Net_Revenue]` giúp phân định rõ đơn tiệc văn phòng cần chăm sóc VIP với lỗi thao tác POS cần chấn chỉnh.",
        "exp_distractors": [
            "Sai. Vì chỉ báo một con số đếm tổng mà thiếu danh sách mã đơn chi tiết khiến bộ phận vận hành không thể tra soát thực tế.",
            "Sai. Vì tự ý xé nhỏ hóa đơn thật để né ngưỡng thống kê là hành vi làm sai lệch chứng từ giao dịch gốc.",
            "Sai. Vì thiếu giờ đặt và kênh bán sẽ mất căn cứ quan trọng nhất để nhận diện hành vi đặt tiệc trà chiều doanh nghiệp.",
        ],
    },
    {
        "stem": "Do dữ liệu Phúc Long có sự khác biệt rất lớn về quy mô đơn hàng giữa 3 mô hình cửa hàng (`'Flagship'`, `'Standard'`, `'Kiosk'`), nếu áp một hàng rào Tukey `IQR` gộp chung toàn chuỗi thì mọi đơn `'Kiosk'` chẳng bao giờ vượt ngưỡng còn đơn nhóm tại `'Flagship'` liên tục bị báo động. Thiết kế cải tiến nào khắc phục triệt để điểm mù này?",
        "correct": "Tính toán tứ phân vị Q1, Q3 và thiết lập hàng rào Tukey động riêng biệt theo từng nhóm mô hình cửa hàng `Store_Format`",
        "distractors": [
            "Lấy ngưỡng hàng rào trên của quầy Kiosk nhỏ nhất áp cứng để cắt bỏ các đơn bàn lớn của cửa hàng Flagship",
            "Cộng gộp doanh thu của ba cửa hàng khác mô hình lại thành một cửa hàng ảo trước khi chạy công cụ thống kê",
            "Bỏ hẳn phương pháp tứ phân vị và chỉ đánh dấu ngoại lai những đơn nào có mã hóa đơn chứa chữ số chín ở cuối",
        ],
        "exp_correct": "Đúng. Vì thiết lập hàng rào Tukey phân nhóm theo ngữ cảnh (`Contextual / Group-wise IQR` theo `Store_Format`) giúp phát hiện chính xác đơn bất thường so với chuẩn mực riêng của `'Kiosk'` lẫn đơn đột biến thực sự tại `'Flagship'`.",
        "exp_distractors": [
            "Sai. Vì áp ngưỡng thấp của `'Kiosk'` lên `'Flagship'` sẽ báo động giả hàng loạt bàn khách gia đình tiêu dùng bình thường.",
            "Sai. Vì gộp 3 cửa hàng khác bản chất vào một thực thể ảo làm triệt tiêu thông tin quản trị cấp điểm bán.",
            "Sai. Vì lọc theo chữ số cuối của mã hóa đơn là hoàn toàn ngẫu nhiên vô nghĩa, không liên quan gì đến phân phối giá trị.",
        ],
    },
    {
        "stem": "Để tính toán chính xác chỉ số Tỷ lệ bán kèm bánh ngọt (`Pastry Attach Rate`) từ bảng nhật ký chi tiết món cộng gộp trên hệ thống POS của Phúc Long, quy trình xử lý logic ở cấp độ Hóa đơn (`Order_Code`) trong môi trường cô lập cần thiết kế như thế nào?",
        "correct": "Nhóm theo `Order_Code`, tạo hai cờ nhị phân đơn có thức uống và đơn có bánh ngọt, lọc tập đơn có thức uống rồi tính tỷ lệ có bánh",
        "distractors": [
            "Đếm tổng số dòng bánh ngọt chia cho tổng số dòng cả tệp mà không cần nhóm theo khóa mã hóa đơn `Order_Code`",
            "Lấy tổng doanh thu tiền bánh ngọt chia cho tổng tiền chiết khấu khuyến mãi của toàn bộ chuỗi cửa hàng trong tháng",
            "Chỉ lọc riêng những hóa đơn khách hàng mua bánh ngọt mang về mà không gọi bất kỳ ly thức uống nào để tính tỷ lệ",
        ],
        "exp_correct": "Đúng. Vì tạo cờ cấp hóa đơn (`has_drink`, `has_pastry`) sau khi nhóm theo `Order_Code` đảm bảo mỗi hóa đơn chỉ đếm đúng 1 lần dù khách mua 1 hay 5 cái bánh, khớp chuẩn công thức `Số đơn có cả nước & bánh / Tổng số đơn có nước`.",
        "exp_distractors": [
            "Sai. Vì tính trên cấp dòng món không nhóm hóa đơn sẽ bị sai lệch nặng khi có các đơn mua sỉ nhiều bánh hoặc nhiều ly nước.",
            "Sai. Vì lấy doanh thu bánh chia cho tiền chiết khấu không phải công thức tỷ lệ bán kèm giỏ hàng.",
            "Sai. Vì mẫu số quy định là tổng số đơn hàng có gọi thức uống để đo hiệu quả bán chéo kèm theo nước.",
        ],
    },
    {
        "stem": "Khi thiết kế biểu đồ và bảng phân tích ma trận tương quan đa biến trong tệp báo cáo `phuclong_eda_statistical_report.md`, quy trình nào giúp đảm bảo kết luận không bị bóp méo bởi các đơn đặt tiệc ngoại lai?",
        "correct": "Chạy song song tương quan Pearson/Spearman trước và sau khi tách nhóm đơn ngoại lai trên hàng rào Tukey để kiểm tra độ bền vững",
        "distractors": [
            "Chỉ chạy duy nhất hệ số Pearson trên dữ liệu thô chưa kiểm tra ngoại lai và giấu toàn bộ biểu đồ phân tán đi kèm",
            "Tự điều chỉnh tay các con số trong ma trận tương quan sao cho mọi cặp biến đều đạt trên dương không phẩy tám mươi",
            "Thay thế các biến số lượng như đơn giá và giảm giá bằng tên quận huyện trước khi đưa vào hàm ma trận tương quan",
        ],
        "exp_correct": "Đúng. Vì phân tích độ nhạy (Sensitivity Check: so sánh `r` toàn tập với `r` phân khúc khách lẻ đã tách ngoại lai B2B và đối chiếu Spearman) giúp phát hiện ngay nếu vài đơn lớn đang làm đảo dấu tương quan.",
        "exp_distractors": [
            "Sai. Vì chạy mù Pearson không kèm biểu đồ phân tán và kiểm tra ngoại lai rất dễ sập bẫy điểm đòn bẩy làm lệch dấu.",
            "Sai. Vì sửa tay kết quả ma trận tương quan là hành vi gian lận học thuật và làm hỏng hoàn toàn quyết sách kinh doanh.",
            "Sai. Vì tên quận huyện là biến định danh văn bản, không thể đưa vào hàm tính ma trận tương quan số học.",
        ],
    },
    {
        "stem": "Nhằm biến kết quả phân tích cặp sản phẩm mua chung (như 'Trà Đào + Bánh Sừng Bò', 'Trà Sữa Ô Long + Bánh Phô Mai') thành hành động tăng doanh thu thực tế ngay tại quầy và trên ứng dụng Phúc Long, giải pháp triển khai vận hành nào đồng bộ nhất?",
        "correct": "Tích hợp gợi ý bật lên tự động đúng cặp bánh ăn ý trên màn hình POS thu ngân và giao diện giỏ hàng ứng dụng khung giờ trưa",
        "distractors": [
            "Lưu kết quả phân tích cặp món trong thư mục máy tính cá nhân của phòng dữ liệu mà không chia sẻ cho phòng kinh doanh",
            "Đặt tủ bánh ngọt khuất phía sau kho kín để khách hàng phải chủ động hỏi thăm thì nhân viên mới lấy ra giới thiệu",
            "Tăng giá bán lẻ của các loại bánh ngọt thêm bốn mươi phần trăm vào giờ ăn trưa để hạn chế khách hàng gọi thêm món",
        ],
        "exp_correct": "Đúng. Vì kết nối trực tiếp quy luật giỏ hàng từ EDA vào điểm chạm bán hàng (gợi ý bán chéo theo món nước khách vừa chọn trên POS và App) giúp thu ngân tư vấn đúng nhu cầu trong 3 giây và đẩy nhanh `Attach Rate`.",
        "exp_distractors": [
            "Sai. Vì giữ kín phát hiện dữ liệu không triển khai ra điểm bán làm lãng phí hoàn toàn công sức phân tích.",
            "Sai. Vì cất bánh vào kho kín làm giảm khả năng nhận diện trực quan, kéo tụt tỷ lệ mua kèm tương tự điểm yếu của quầy nhỏ.",
            "Sai. Vì tăng giá bánh 40% vào giờ trưa sẽ triệt tiêu động lực mua kèm và kéo giảm `Attach Rate` ngược chiều mục tiêu.",
        ],
    },
    {
        "stem": "Ban Giám đốc Phúc Long muốn chuẩn hóa cấu trúc tệp Báo cáo Khám phá Dữ liệu Chuyên sâu `phuclong_eda_statistical_report.md` để sử dụng định kỳ hàng tháng. Trình tự 6 khối nội dung nào đáp ứng chuẩn mực quản trị cấp điều hành và nguyên tắc kim tự tháp Minto?",
        "correct": "Tóm tắt điều hành, Bảng phân phối & độ lệch AOV, Phân tích ngoại lai Tukey, Ma trận tương quan khuyến mãi, Phân tích giỏ hàng và Khuyến nghị thực đơn",
        "distractors": [
            "Nhật ký lỗi cài đặt thư viện, Sáu mươi dòng dữ liệu gốc, Định nghĩa sách giáo khoa, rồi kết thúc mà không có khuyến nghị",
            "Đặt phần khuyến nghị ẩn ở dòng chú thích nhỏ cuối trang bảy sau khi liệt kê toàn bộ mã SKU của thực đơn cửa hàng",
            "Chỉ gồm duy nhất một đoạn văn khen ngợi thương hiệu mà không đính kèm bất kỳ bảng phân phối hay ma trận tương quan nào",
        ],
        "exp_correct": "Đúng. Vì cấu trúc 6 phần này đi từ Executive Summary sắc gọn ở đỉnh kim tự tháp xuống đầy đủ 4 trụ cột bằng chứng thống kê thực chứng (Phân phối AOV, Outliers Tukey, Tương quan khuyến mãi, Attach Rate giỏ hàng) và chốt bằng hành động chiến lược cụ thể.",
        "exp_distractors": [
            "Sai. Vì thiếu tóm tắt điều hành và thiếu khuyến nghị hành động khiến báo cáo không mang lại giá trị ra quyết định.",
            "Sai. Vì chôn vùi thông điệp trọng tâm ở cuối tài liệu vi phạm trực tiếp nguyên tắc trình bày Minto Pyramid.",
            "Sai. Vì báo cáo phân tích thống kê thiếu bảng số liệu đối soát thực chứng là vô giá trị trong quản trị doanh nghiệp.",
        ],
    },
    {
        "stem": "Để đảm bảo 100% số liệu trong `phuclong_eda_statistical_report.md` không mắc sai số ảo giác trước khi nộp lên hệ thống và trình lãnh đạo Phúc Long, chuyên viên DA cần thiết lập danh mục chốt kiểm tra toàn vẹn (Data Sanity Checklist) nào ở cuối quy trình?",
        "correct": "Đối chiếu khớp tổng dòng gốc, xác minh Q1-Median-Q3-Max bằng công cụ cô lập, kiểm tra miền r trong [-1; 1] và kiểm tra Attach Rate theo cấp hóa đơn",
        "distractors": [
            "Chỉ kiểm tra xem tên tệp báo cáo đã viết chữ thường hay chưa mà không cần đối chiếu lại các con số thống kê bên trong",
            "Yêu cầu giá trị trung bình cộng bắt buộc phải bằng khít giá trị trung vị trên mọi tập dữ liệu bán lẻ có đơn đặt tiệc",
            "Xóa bỏ tệp kịch bản tính toán trong môi trường cô lập ngay sau khi chạy để người chấm không kiểm tra lại được công thức",
        ],
        "exp_correct": "Đúng. Vì bộ danh mục này kiểm chứng trúng đích mọi điểm dễ sai nhất của bài toán EDA Phúc Long: bảo toàn dòng, thứ tự phân vị hợp lệ, miền giá trị hệ số tương quan chuẩn và đơn vị tính `Attach Rate` theo cấp hóa đơn.",
        "exp_distractors": [
            "Sai. Vì chỉ kiểm tra tên tệp không ngăn chặn được rủi ro sai công thức hay nhầm cấp độ dòng món với hóa đơn.",
            "Sai. Vì trên dữ liệu lệch phải tự nhiên của Phúc Long, `Mean` lớn hơn `Median` là hoàn toàn đúng thực tế chứ không bằng nhau.",
            "Sai. Vì tệp kịch bản tính toán và nhật ký thực thi (Execution Trace) là minh chứng bắt buộc phải bàn giao để đối soát độc lập.",
        ],
    },
    {
        "stem": "Qua phân tích tại Phúc Long, bạn phát hiện nhóm khách đặt tiệc trà chiều văn phòng (các đơn ngoại lai vượt hàng rào trên Tukey `> 265.000` VNĐ) tuy chỉ chiếm 5% số lượng đơn nhưng đóng góp tới 24% tổng doanh thu thuần của các cửa hàng trung tâm. Bạn nên kiến trúc sáng kiến sản phẩm và luồng dữ liệu nào từ phát hiện này?",
        "correct": "Tách luồng theo dõi riêng chỉ số nhóm đơn văn phòng và thiết kế thực đơn gói trà chiều đặt trước 2 giờ để chuẩn bị ngoài ca cao điểm",
        "distractors": [
            "Từ chối nhận các đơn hàng trên hai trăm sáu mươi lăm nghìn đồng để biểu đồ doanh thu khách lẻ luôn đối xứng đẹp mắt",
            "Gộp chung không phân biệt và dùng giá trị đơn tiệc hai triệu đồng làm định mức bán hàng bắt buộc cho mọi khách mua lẻ",
            "Cắt giảm nhân sự ca chiều tại các cửa hàng trung tâm vì cho rằng năm phần trăm số đơn là tỷ lệ quá nhỏ không đáng kể",
        ],
        "exp_correct": "Đúng. Vì giải pháp kép này vừa làm sạch phân phối thống kê cho luồng khách lẻ `B2C`, vừa khai thác chuyên nghiệp nguồn thu lớn (24% doanh thu) bằng cơ chế đặt trước giúp quầy chủ động pha chế không gây ùn tắc.",
        "exp_distractors": [
            "Sai. Vì từ chối nhóm đơn mang lại gần một phần tư doanh thu cửa hàng là sai lầm thương mại nghiêm trọng.",
            "Sai. Vì lấy đơn tập thể áp làm định mức cho khách cá nhân là phi thực tế và làm méo mó hệ thống chỉ tiêu KPI.",
            "Sai. Vì 5% số đơn này có khối lượng ly rất lớn (24% doanh thu), cắt nhân sự ca chiều sẽ gây vỡ tiến độ giao tiệc.",
        ],
    },
    {
        "stem": "Giả sử Phúc Long chuẩn bị triển khai thử nghiệm 2 gói 'Trà Đào + Bánh Sừng Bò' ưu đãi 12% trong khung giờ trưa tháng tới. Bạn cần thiết kế khung đo lường hậu kiểm trên AI Agent gồm những chỉ số đối trọng nào để khẳng định chương trình thực sự thành công bền vững?",
        "correct": "Đo đồng thời mức tăng Attach Rate, biến động AOV thuần, tổng lợi nhuận gộp tiền đồng ca trưa và điểm hài lòng dịch vụ không giảm",
        "distractors": [
            "Chỉ nhìn duy nhất số lượng chiếc bánh xuất kho tăng lên mà bỏ qua hoàn toàn lợi nhuận gộp và điểm đánh giá của khách hàng",
            "Chỉ đo tổng doanh thu trước chiết khấu Gross Revenue và lờ đi toàn bộ chi phí giá vốn nguyên liệu lẫn tiền giảm giá gói",
            "Đánh giá thành công dựa trên cảm nhận chủ quan của một quản lý cửa hàng trong ngày đầu tiên mở bán chương trình mới",
        ],
        "exp_correct": "Đúng. Vì một bộ chỉ số cân bằng (Balanced Guardrail Metrics) phải chứng minh được: `Attach Rate` đạt mục tiêu 30%, `AOV` và tổng lãi gộp thực thu tăng dương (không bị khuyến mãi ăn mòn), đồng thời tốc độ phục vụ vẫn giữ vững `Customer_Rating`.",
        "exp_distractors": [
            "Sai. Vì nếu lượng bánh tăng nhưng cửa hàng bị lỗ biên gộp hoặc quá tải làm tụt điểm hài lòng thì chương trình vẫn thất bại.",
            "Sai. Vì dùng doanh thu gộp chưa trừ khuyến mãi và giá vốn sẽ tạo ảo giác tăng trưởng dù lợi nhuận thực bị xói mòn.",
            "Sai. Vì đánh giá cảm tính 1 ngày đầu thiếu cỡ mẫu thống kê và không đại diện cho hiệu quả thực chất cả chiến dịch.",
        ],
    },
]


if __name__ == "__main__":
    print("Đang xuất bản Exit Quiz Session 04 (Phúc Long Coffee & Tea)...")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS, seed=104)

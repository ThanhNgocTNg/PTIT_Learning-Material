# -*- coding: utf-8 -*-
"""
build_exit_s11.py
Biên soạn Ngân hàng 45 câu hỏi Exit Quiz cho Session 11 - Thực hành xây dựng Predictive Analytics Agent
Doanh nghiệp: Hệ thống Siêu thị Co.opmart (Saigon Co.op) | Seed = 111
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
    "Session 11 - Thực hành xây dựng Predictive Analytics Agent",
    "Quiz",
    "DA301_S11_Exit_Quiz.xlsx",
)

QUESTIONS_S11 = [
    # ================= CÂU 1 - 18: VẬN DỤNG (difficulty = 10) =================
    {
        "stem": "Khi cấu hình AI Agent xử lý tệp `coopmart_fresh_daily_sales.csv` để xây dựng đường cơ sở dự báo nhu cầu thịt bò mát theo chu kỳ tuần tại Co.opmart, chuyên viên cần yêu cầu công cụ gom nhóm trường dữ liệu nào nhằm phản ánh đúng sức mua thực tế?",
        "correct": "Cộng tổng trường nhu cầu thực tế theo từng tuần và tách riêng từng mã hàng tại mỗi siêu thị",
        "distractors": [
            "Lấy trung bình cộng trường giá thanh lý cuối ngày gộp chung cho toàn bộ các ngành hàng tươi",
            "Đếm tổng số ngày mở cửa hoạt động trong năm rồi nhân với hạn sử dụng tối đa của từng lô hàng",
            "Chỉ giữ lại giá trị bán hàng của ngày thứ Hai đầu tuần làm đại diện cho cả bảy ngày trong tuần"
        ],
        "exp_correct": "Đúng. Vì tổng hợp `Actual_Demand_Kg` theo tuần cho từng cặp siêu thị và SKU bảo toàn đúng quy mô sức mua thực tế trước khi chạy mô hình chuỗi thời gian.",
        "exp_distractors": [
            "Sai. Vì giá thanh lý là thông số tài chính xả hàng, không đại diện cho khối lượng nhu cầu tiêu thụ của khách.",
            "Sai. Vì phép nhân số ngày mở cửa với hạn sử dụng không mang ý nghĩa thống kê về sản lượng cầu tuần.",
            "Sai. Vì sức mua tại siêu thị Co.opmart biến thiên rất mạnh vào cuối tuần nên ngày thứ Hai không thể đại diện cả tuần."
        ]
    },
    {
        "stem": "Tại siêu thị Co.opmart Lý Thường Kiệt, nhu cầu cá hồi phi-lê trong 3 tuần gần nhất lần lượt đạt 410 kilôgam, 440 kilôgam và 470 kilôgam. Nếu AI Agent áp dụng mô hình trung bình trượt đơn giản SMA 3 tuần, mức dự báo nhu cầu cho tuần thứ 4 là bao nhiêu?",
        "correct": "Mức dự báo đạt đúng 440 kilôgam dựa trên trung bình cộng đều của ba tuần liền trước đó",
        "distractors": [
            "Mức dự báo đạt đúng 470 kilôgam vì mô hình SMA chỉ lấy nguyên giá trị của tuần gần nhất",
            "Mức dự báo đạt đúng 410 kilôgam do hệ thống ưu tiên giữ mức thấp nhất để tránh hủy hàng",
            "Mức dự báo đạt đúng 1.320 kilôgam bằng phép cộng dồn toàn bộ khối lượng của ba tuần qua"
        ],
        "exp_correct": "Đúng. Vì công thức SMA 3 tuần tính bằng (410 + 440 + 470) chia 3 = 440 kilôgam với trọng số ngang nhau cho cả 3 kỳ.",
        "exp_distractors": [
            "Sai. Vì lấy nguyên giá trị kỳ gần nhất 470 kilôgam là phương pháp dự báo ngây thơ (Naive Forecast) chứ không phải SMA.",
            "Sai. Vì SMA không chọn giá trị cực tiểu mà tính trung bình cộng số học của các quan sát trong cửa sổ trượt.",
            "Sai. Vì 1.320 kilôgam là tổng sản lượng 3 tuần chưa chia cho kích thước cửa sổ trượt bằng 3."
        ]
    },
    {
        "stem": "Chuyên viên dự báo tại Saigon Co.op cấu hình mô hình trung bình trượt có trọng số WMA 3 tuần cho mặt hàng rau cải hữu cơ với bộ trọng số tuần gần nhất là 0,5; tuần kế trước là 0,3 và tuần xa nhất là 0,2. Biết nhu cầu 3 tuần từ xa đến gần lần lượt là 300, 350 và 400 kilôgam, kết quả dự báo tuần tới là bao nhiêu?",
        "correct": "Khối lượng dự báo tuần tới đạt 365 kilôgam nhờ ưu tiên tỷ trọng cao cho xu hướng tăng mới nhất",
        "distractors": [
            "Khối lượng dự báo tuần tới đạt 350 kilôgam do ba tuần được chia đều mức ảnh hưởng ngang nhau",
            "Khối lượng dự báo tuần tới đạt 335 kilôgam vì trọng số lớn nhất được gán ngược cho tuần xa nhất",
            "Khối lượng dự báo tuần tới đạt 400 kilôgam do hai tuần trước đó bị triệt tiêu hoàn toàn trọng số"
        ],
        "exp_correct": "Đúng. Vì WMA = 0,5 × 400 + 0,3 × 350 + 0,2 × 300 = 200 + 105 + 60 = 365 kilôgam, bám sát đà tăng gần đây hơn so với SMA.",
        "exp_distractors": [
            "Sai. Vì 350 kilôgam là kết quả của SMA không trọng số, bỏ qua cấu hình trọng số 0,5; 0,3; 0,2 đã thiết lập.",
            "Sai. Vì gán nhầm 0,5 cho tuần xa nhất (300) và 0,2 cho tuần gần nhất (400) làm đảo ngược bản chất ưu tiên dữ liệu mới của WMA.",
            "Sai. Vì các tuần trước vẫn đóng góp trọng số 0,3 và 0,2 chứ không bị loại bỏ về mức 0."
        ]
    },
    {
        "stem": "Khi bước vào đầu mùa nắng nóng, sức mua dưa hấu ướp lạnh tại chuỗi Co.opmart Thành phố Hồ Chí Minh tăng nhanh qua từng tuần. Việc chuyển từ cửa sổ trung bình trượt SMA 6 tuần sang SMA 3 tuần sẽ tạo ra thay đổi thực tế nào trên đường dự báo của AI Agent?",
        "correct": "Đường dự báo phản ứng nhạy hơn với nhịp tăng cầu mới nhưng cũng dễ dao động theo nhiễu ngắn hạn",
        "distractors": [
            "Đường dự báo trở nên phẳng lặng hoàn toàn và không còn thay đổi theo biến động sức mua từng tuần",
            "Đường dự báo tự động tính luôn hệ số co giãn theo mức chiết khấu khuyến mãi của siêu thị đối thủ",
            "Đường dự báo loại bỏ triệt để mọi sai số dự báo về mức không phần trăm trên tập dữ liệu kiểm thử"
        ],
        "exp_correct": "Đúng. Vì cửa sổ trượt ngắn hơn (3 tuần thay vì 6 tuần) giảm độ trễ trước xu hướng mới nhưng làm giảm mức độ làm trơn nhiễu ngẫu nhiên.",
        "exp_distractors": [
            "Sai. Vì cửa sổ càng dài mới càng làm phẳng đường dự báo, còn rút ngắn cửa sổ sẽ làm đường dự báo bám sát biến động hơn.",
            "Sai. Vì SMA là mô hình chuỗi thời gian đơn biến nên không tự tích hợp biến giá khuyến mãi của đối thủ.",
            "Sai. Vì không có mô hình trung bình trượt nào triệt tiêu hoàn toàn sai số dự báo về 0% trên dữ liệu thực tế."
        ]
    },
    {
        "stem": "Đối với nhóm thịt heo mát có sức mua thay đổi nhanh theo nhịp sinh hoạt hàng tuần tại Co.opmart, chuyên viên thiết lập mô hình làm trơn hàm mũ đơn giản SES với hệ số làm trơn ở mức cao là 0,8. Cấu hình này định hướng AI Agent cập nhật dự báo kỳ sau như thế nào?",
        "correct": "Đặt 80% trọng số vào nhu cầu thực tế vừa diễn ra và chỉ giữ lại 20% từ mức dự báo của kỳ trước",
        "distractors": [
            "Giữ cố định 80% theo mức dự báo cũ từ đầu năm và chỉ cộng thêm 20% nhu cầu thực tế vừa phát sinh",
            "Cắt bỏ 80% số lượng bản ghi lịch sử trong tệp dữ liệu nguồn để rút ngắn thời gian chạy tập lệnh",
            "Tăng tự động lượng đặt hàng thêm 80% vào mọi ngày trong tuần bất kể lượng tồn kho cuối ngày ra sao"
        ],
        "exp_correct": "Đúng. Vì công thức SES cập nhật dự báo mới bằng 0,8 nhân thực tế kỳ vừa qua cộng 0,2 nhân dự báo kỳ vừa qua, giúp phản ứng nhanh với biến động mới.",
        "exp_distractors": [
            "Sai. Vì cách tính đó tương ứng với hệ số làm trơn thấp bằng 0,2 chứ không phải mức 0,8 đã cấu hình.",
            "Sai. Vì hệ số làm trơn điều chỉnh trọng số suy giảm theo thời gian chứ không cắt xóa bản ghi dữ liệu nguồn.",
            "Sai. Vì hệ số 0,8 là tham số cập nhật mức dự báo, không phải tỷ lệ cộng thêm sản lượng đặt hàng."
        ]
    },
    {
        "stem": "Để đánh giá khách quan mô hình dự báo chuỗi thời gian 52 tuần tiêu thụ thực phẩm tươi sống tại Co.opmart theo quy trình kiểm định tập giữ lại (Holdout Validation), AI Agent cần phân chia dữ liệu theo quy tắc nào?",
        "correct": "Giữ đúng trật tự thời gian, dùng 40 tuần đầu để thiết lập mô hình và 12 tuần cuối làm tập kiểm thử",
        "distractors": [
            "Bốc ngẫu nhiên 12 tuần bất kỳ rải rác trong năm làm tập kiểm thử và 40 tuần còn lại để huấn luyện",
            "Dùng toàn bộ 52 tuần để ước lượng tham số rồi tính sai số ngay trên chính 52 tuần đã học đó",
            "Lấy 12 tuần đầu năm làm tập kiểm thử độc lập và dùng 40 tuần cuối năm làm tập dữ liệu huấn luyện"
        ],
        "exp_correct": "Đúng. Vì chuỗi thời gian có tính phụ thuộc tuần tự nên phải huấn luyện trên quá khứ (40 tuần đầu) và kiểm thử trên tương lai chưa biết (12 tuần cuối).",
        "exp_distractors": [
            "Sai. Vì lấy mẫu ngẫu nhiên trên chuỗi thời gian gây rò rỉ thông tin tương lai vào quá khứ làm sai lệch kết quả kiểm định.",
            "Sai. Vì đánh giá ngay trên tập huấn luyện chỉ đo mức độ khớp quá khứ chứ không kiểm chứng được năng lực dự báo tương lai.",
            "Sai. Vì dùng tương lai để huấn luyện rồi dự báo ngược về quá khứ vi phạm chiều nhân quả thời gian trong nghiệp vụ dự báo."
        ]
    },
    {
        "stem": "Trên tập kiểm thử 4 tuần của mặt hàng bánh mì tươi tại một siêu thị Co.opmart, chênh lệch tuyệt đối giữa nhu cầu thực tế và mức dự báo của AI Agent lần lượt là 12, 18, 10 và 20 kilôgam. Giá trị sai số tuyệt đối trung bình MAE của mô hình là bao nhiêu?",
        "correct": "Chỉ số MAE bằng 15 kilôgam, phản ánh mức lệch trung bình mỗi tuần tính theo đơn vị khối lượng gốc",
        "distractors": [
            "Chỉ số MAE bằng 60 kilôgam, tương ứng với tổng cộng dồn mọi độ lệch phát sinh trong cả bốn tuần",
            "Chỉ số MAE bằng 20 kilôgam, được xác định theo mức sai lệch lớn nhất xuất hiện trong kỳ kiểm thử",
            "Chỉ số MAE bằng 15 phần trăm, biểu thị tỷ lệ sai lệch tương đối không phụ thuộc vào đơn vị đo lường"
        ],
        "exp_correct": "Đúng. Vì MAE bằng tổng các trị tuyệt đối sai số (12 + 18 + 10 + 20 = 60) chia cho 4 tuần = 15 kilôgam cùng đơn vị với dữ liệu gốc.",
        "exp_distractors": [
            "Sai. Vì 60 kilôgam là tổng sai số tuyệt đối chưa chia trung bình cho số quan sát bằng 4.",
            "Sai. Vì lấy giá trị lệch cực đại là sai số tối đa chứ không phải sai số tuyệt đối trung bình MAE.",
            "Sai. Vì MAE mang đơn vị khối lượng (kilôgam), còn tỷ lệ phần trăm là đơn vị của chỉ số MAPE."
        ]
    },
    {
        "stem": "Tại quầy thủy sản Co.opmart, nhu cầu tôm thẻ trong 2 tuần kiểm thử lần lượt là 200 kilôgam và 250 kilôgam; mô hình WMA dự báo lần lượt là 180 kilôgam và 275 kilôgam. Hãy tính chỉ số MAPE và đối chiếu với chuẩn nghiệm thu tối đa 12% của Co.opmart.",
        "correct": "MAPE đạt đúng 10% nên mô hình đáp ứng tiêu chuẩn độ chính xác để đưa vào hỗ trợ đặt hàng chính thức",
        "distractors": [
            "MAPE đạt mức 20% nên mô hình vượt trần sai số cho phép và phải loại bỏ khỏi quy trình đặt hàng",
            "MAPE đạt mức 22,5% nên mô hình không đạt ngưỡng nghiệm thu của ngành hàng thủy sản tươi sống",
            "MAPE đạt đúng 5% nhờ sai số âm của tuần đầu và sai số dương của tuần sau tự bù trừ lẫn nhau"
        ],
        "exp_correct": "Đúng. Vì tỷ lệ sai số tuyệt đối tuần 1 là |200 - 180|/200 = 10%, tuần 2 là |250 - 275|/250 = 10%; trung bình MAPE = (10% + 10%)/2 = 10% <= 12%.",
        "exp_distractors": [
            "Sai. Vì 20% là tổng phần trăm sai số của hai tuần cộng lại mà quên chia trung bình cho số kỳ kiểm thử bằng 2.",
            "Sai. Vì 22,5 là trung bình cộng sai số tuyệt đối theo kilôgam, tức chỉ số MAE bằng 22,5 kilôgam chứ không phải tỷ lệ phần trăm MAPE.",
            "Sai. Vì MAPE lấy giá trị tuyệt đối của từng kỳ trước khi cộng nên sai số âm và dương không bao giờ tự triệt tiêu nhau."
        ]
    },
    {
        "stem": "Trước khi phê duyệt mô hình hồi quy tuyến tính dự báo sức mua trái cây nhập khẩu tại Saigon Co.op, chuyên viên kiểm soát chất lượng yêu cầu AI Agent chạy thêm phương pháp dự báo ngây thơ (Naive Forecast) trên cùng tập kiểm thử nhằm mục đích gì?",
        "correct": "Thiết lập mốc chuẩn tối thiểu để xác nhận mô hình phức tạp thực sự có sai số thấp hơn cách lấy kỳ trước",
        "distractors": [
            "Thay thế hoàn toàn dữ liệu thực tế trong tệp lịch sử bán hàng bằng các con số giả định ngẫu nhiên",
            "Tự động xóa bỏ các dòng giao dịch có biên lợi nhuận thấp trước khi tổng hợp báo cáo trình lãnh đạo",
            "Cắt giảm một nửa thời gian chờ giao hàng từ nhà cung cấp nông sản về kho trung tâm của siêu thị"
        ],
        "exp_correct": "Đúng. Vì đối chiếu với chuẩn cơ sở ngây thơ (Naive Baseline Comparison) giúp chứng minh mô hình mới mang lại giá trị dự báo vượt trội hơn cách ước lượng đơn giản nhất.",
        "exp_distractors": [
            "Sai. Vì dự báo ngây thơ dùng giá trị thực tế của kỳ liền trước để dự báo kỳ sau, không hề ghi đè hay làm giả dữ liệu gốc.",
            "Sai. Vì phương pháp dự báo cơ sở chỉ phục vụ so sánh độ chính xác dự báo, không can thiệp lọc xóa giao dịch theo biên lãi.",
            "Sai. Vì thời gian giao hàng là thông số vận hành kho vận ngoại sinh, không thay đổi bởi việc chạy mô hình đối chứng."
        ]
    },
    {
        "stem": "Theo từ điển dữ liệu tệp `coopmart_fresh_inventory.csv`, một khay thịt bò Úc mát tại Co.opmart có giá nhập `Cost_Price` là 190.000 VNĐ, giá bán niêm yết `Selling_Price` là 260.000 VNĐ và giá thanh lý sau 19 giờ tối `Salvage_Value` là 130.000 VNĐ. Chi phí thiếu hụt hàng trên mỗi đơn vị trong mô hình người bán báo (Newsvendor) bằng bao nhiêu?",
        "correct": "Chi phí thiếu hụt bằng 70.000 VNĐ, phản ánh phần lợi nhuận gộp bị mất khi khách hỏi mua mà hết hàng",
        "distractors": [
            "Chi phí thiếu hụt bằng 60.000 VNĐ, được tính bằng chênh lệch giữa giá vốn nhập vào và giá thanh lý",
            "Chi phí thiếu hụt bằng 130.000 VNĐ, bằng toàn bộ hiệu số giữa giá bán lẻ niêm yết và giá xả hàng",
            "Chi phí thiếu hụt bằng 260.000 VNĐ, tính bằng toàn bộ doanh thu niêm yết của một khay thịt bò mát"
        ],
        "exp_correct": "Đúng. Vì chi phí thiếu hàng đơn vị (Cost of Underage) bằng Giá bán lẻ trừ Giá vốn nhập hàng: 260.000 - 190.000 = 70.000 VNĐ.",
        "exp_distractors": [
            "Sai. Vì 190.000 - 130.000 = 60.000 VNĐ là chi phí ế thừa hủy bỏ (Cost of Overage) chứ không phải chi phí thiếu hàng.",
            "Sai. Vì lấy giá bán trừ giá thanh lý cộng gộp cả hai loại chi phí thiếu hàng và ế thừa lại với nhau.",
            "Sai. Vì khi không nhập thêm đơn vị hàng đó siêu thị cũng không tốn 190.000 VNĐ giá vốn nên thiệt hại ròng chỉ là phần lãi gộp mất đi."
        ]
    },
    {
        "stem": "Một mặt hàng hải sản tươi tại Co.opmart có giá nhập `Cost_Price` là 150.000 VNĐ mỗi kilôgam, giá bán lẻ `Selling_Price` là 210.000 VNĐ mỗi kilôgam và giá xả hàng thanh lý cuối ngày `Salvage_Value` là 90.000 VNĐ mỗi kilôgam. AI Agent xác định chi phí ế thừa đơn vị (Cost of Overage) theo giá trị nào?",
        "correct": "Bằng 60.000 VNĐ trên mỗi kilôgam tồn thừa do lấy giá vốn nhập hàng trừ đi giá thu hồi thanh lý",
        "distractors": [
            "Bằng 150.000 VNĐ trên mỗi kilôgam tồn thừa vì phải tính mất trắng toàn bộ giá vốn mua từ nhà cung cấp",
            "Bằng 120.000 VNĐ trên mỗi kilôgam tồn thừa bằng cách lấy giá bán niêm yết trừ đi mức giá thanh lý",
            "Bằng 90.000 VNĐ trên mỗi kilôgam tồn thừa vì lấy trực tiếp mức giá bán xả hàng sau mười chín giờ"
        ],
        "exp_correct": "Đúng. Vì chi phí ế thừa đơn vị bằng Giá vốn trừ Giá trị thanh lý thu hồi được: 150.000 - 90.000 = 60.000 VNĐ mỗi kilôgam.",
        "exp_distractors": [
            "Sai. Vì mặt hàng còn thu hồi được 90.000 VNĐ qua xả hàng thanh lý cuối ngày nên mức lỗ ròng không phải toàn bộ 150.000 VNĐ.",
            "Sai. Vì 210.000 - 90.000 = 120.000 VNĐ là mức giảm giá so với giá niêm yết, không phải khoản lỗ vốn thực tế trên hàng tồn.",
            "Sai. Vì 90.000 VNĐ là số tiền thu về khi thanh lý chứ không phải khoản chi phí tổn thất do nhập dư."
        ]
    },
    {
        "stem": "Khi giải bài toán tối ưu tồn kho cho nhóm rau củ chuẩn hữu cơ tại Co.opmart, AI Agent tính được chi phí thiếu hụt hàng là 45.000 VNĐ mỗi kilôgam và chi phí ế thừa là 15.000 VNĐ mỗi kilôgam. Tỷ lệ tới hạn hay mức phục vụ tối ưu (Critical Fractile) của mặt hàng này đạt bao nhiêu?",
        "correct": "Đạt mức 0,75 tức siêu thị cần đặt hàng đủ đáp ứng nhu cầu trong 75% số chu kỳ bán hàng",
        "distractors": [
            "Đạt mức 0,25 tức siêu thị chỉ nên đáp ứng nhu cầu tối thiểu trong 25% số chu kỳ bán hàng",
            "Đạt mức 0,33 do lấy chi phí ế thừa chia trực tiếp cho chi phí thiếu hụt hàng trên mỗi đơn vị",
            "Đạt mức 3,00 nên siêu thị phải nhập lượng hàng gấp ba lần mức dự báo trung bình hàng ngày"
        ],
        "exp_correct": "Đúng. Vì tỷ lệ tới hạn (Critical Fractile) bằng `Cu / (Cu + Co)` = 45.000 / (45.000 + 15.000) = 45.000 / 60.000 = 0,75.",
        "exp_distractors": [
            "Sai. Vì 0,25 là kết quả lấy nhầm `Co / (Cu + Co)`, dẫn tới đặt hàng quá ít dù biên lợi nhuận mặt hàng rất cao.",
            "Sai. Vì tỷ số `Co / Cu` = 15.000 / 45.000 = 0,33 không phải công thức xác suất tích lũy tối ưu của mô hình người bán báo (Newsvendor).",
            "Sai. Vì xác suất phục vụ tối ưu luôn nằm trong khoảng từ 0 đến 1, không thể nhận giá trị bằng 3,00."
        ]
    },
    {
        "stem": "Đối với mặt hàng sữa tươi thanh trùng tại Co.opmart có độ lệch chuẩn sai số dự báo theo ngày là 20 lít và hệ số phân phối chuẩn tương ứng với mức phục vụ mục tiêu 95% là Z = 1,65. Lượng tồn kho an toàn (Safety Stock) cần duy trì là bao nhiêu?",
        "correct": "Duy trì đúng 33 lít tồn kho đệm để hấp thụ biến động nhu cầu vượt mức dự báo trung bình",
        "distractors": [
            "Duy trì đúng 19 lít tồn kho đệm bằng cách nhân trực tiếp độ lệch chuẩn với tỷ lệ chín mươi lăm phần trăm",
            "Duy trì đúng 21,65 lít tồn kho đệm thông qua phép cộng số học giữa độ lệch chuẩn và hệ số chuẩn",
            "Duy trì đúng 12,12 lít tồn kho đệm bằng phép chia độ lệch chuẩn sai số cho hệ số phân phối chuẩn"
        ],
        "exp_correct": "Đúng. Vì lượng hàng tồn kho an toàn (Safety Stock) bằng Z × độ lệch chuẩn sai số = 1,65 × 20 = 33 lít.",
        "exp_distractors": [
            "Sai. Vì nhân 20 với 0,95 không dựa trên phân phối xác suất chuẩn của sai số dự báo.",
            "Sai. Vì công thức tồn kho an toàn là phép nhân giữa Z và độ lệch chuẩn chứ không phải phép cộng hai đại lượng khác thứ nguyên.",
            "Sai. Vì chia độ lệch chuẩn cho Z làm giảm lượng dự trữ khi yêu cầu mức phục vụ tăng cao, ngược hoàn toàn logic quản trị tồn kho."
        ]
    },
    {
        "stem": "Sau khi mô hình dự báo chiến thắng cho biết nhu cầu cơ sở ngày mai của mặt hàng cá tra phi-lê tại Co.opmart Quận 7 là 180 kilôgam và lượng tồn kho an toàn tối ưu tính được là 25 kilôgam (giả sử tồn đầu ngày bằng 0), lượng đặt hàng tối ưu đầu ngày là bao nhiêu?",
        "correct": "Đặt nhập 205 kilôgam bằng tổng của mức nhu cầu dự báo kỳ tới cộng với lượng tồn kho an toàn",
        "distractors": [
            "Đặt nhập 155 kilôgam bằng cách lấy mức nhu cầu dự báo trừ lùi đi lượng hàng tồn kho an toàn",
            "Đặt nhập đúng 180 kilôgam và bỏ qua lượng tồn kho an toàn để không phát sinh thêm vốn lưu động",
            "Đặt nhập 25 kilôgam vì chỉ cần đặt đúng phần chênh lệch biến động chứ không cần phần nhu cầu nền"
        ],
        "exp_correct": "Đúng. Vì khi mức phục vụ tối ưu lớn hơn 50% (Z > 0) và tồn đầu kỳ bằng 0, lượng đặt hàng tối ưu bằng Dự báo nhu cầu cộng Tồn kho an toàn: 180 + 25 = 205 kilôgam.",
        "exp_distractors": [
            "Sai. Vì trừ đi tồn kho an toàn làm giảm khả năng sẵn có trên quầy kệ xuống dưới mức 50%, gây đứt hàng nghiêm trọng.",
            "Sai. Vì chỉ đặt đúng mức trung bình 180 kilôgam đồng nghĩa chấp nhận xác suất đứt hàng lên tới 50% số ngày.",
            "Sai. Vì 25 kilôgam chỉ là phần đệm bảo hiểm sai số, nếu không nhập 180 kilôgam nhu cầu cơ sở thì siêu thị thiếu hàng ngay đầu ca sáng."
        ]
    },
    {
        "stem": "Khi thiết lập bảng mô phỏng độ nhạy tham số (What-if Simulation) cho kịch bản Khuyến mãi cuối tuần làm nhu cầu cơ sở tăng thêm 20% tại Co.opmart, chuyên viên cần điều chỉnh công thức tính trên môi trường tính toán cô lập của AI Agent như thế nào?",
        "correct": "Nhân mức dự báo cơ sở với hệ số 1,20 và cập nhật lại biên độ tồn kho an toàn theo phương sai mới",
        "distractors": [
            "Giữ nguyên sản lượng đặt hàng ngày thường và chỉ tăng giá bán lẻ niêm yết thêm hai mươi phần trăm",
            "Cắt giảm 20% chi phí mua hàng từ nhà cung cấp trong tệp thông số tồn kho mà không đổi sản lượng",
            "Sửa ngược dữ liệu bán hàng lịch sử của 40 tuần trước tăng đồng loạt thêm hai mươi phần trăm"
        ],
        "exp_correct": "Đúng. Vì kịch bản kích cầu cuối tuần (+20%) đòi hỏi điều chỉnh kỳ vọng nhu cầu lên 1,20 lần đường cơ sở đồng thời tính tới độ biến thiên cầu tăng theo quy mô.",
        "exp_distractors": [
            "Sai. Vì khuyến mãi kích cầu mà không tăng lượng hàng chuẩn bị sẽ dẫn tới cháy kệ sớm thay vì tối ưu doanh thu.",
            "Sai. Vì kịch bản đang mô phỏng biến động cầu khách hàng chứ không phải thay đổi đơn giá nhập từ nhà cung cấp.",
            "Sai. Vì mô phỏng kịch bản tương lai chỉ tác động lên tham số đầu vào kỳ dự báo, không được phép làm sai lệch dữ liệu lịch sử gốc."
        ]
    },
    {
        "stem": "Đài khí tượng dự báo áp thấp nhiệt đới gây mưa lớn cả ngày thứ Bảy tại Thành phố Hồ Chí Minh. Trong bảng mô phỏng 3 kịch bản tại Co.opmart, AI Agent áp dụng kịch bản Thời tiết xấu (-15% nhu cầu) nhằm giúp bộ phận thu mua đạt mục tiêu vận hành nào?",
        "correct": "Chủ động điều tiết giảm lượng nhập hàng tươi sống trong ngày mưa bão để cắt giảm tổn thất hủy hàng",
        "distractors": [
            "Đóng cửa hoàn toàn quầy thực phẩm tươi sống để chuyển toàn bộ nhân sự sang kiểm kê hàng khô",
            "Tăng gấp đôi lượng đặt hàng rau ăn lá nhằm dự trữ dài ngày trong tủ mát cho cả tháng tiếp theo",
            "Xóa bỏ ngưỡng kiểm soát mức độ sẵn có trên quầy kệ và ngừng theo dõi chỉ số sai số dự báo"
        ],
        "exp_correct": "Đúng. Vì thực phẩm tươi sống có hạn dùng chỉ 24–48 giờ, giảm lượng đặt theo kịch bản mưa lớn (-15%) giúp hạn chế tồn ứ phải xả lỗ hoặc tiêu hủy cuối ngày.",
        "exp_distractors": [
            "Sai. Vì khách hàng vẫn có nhu cầu mua thực phẩm thiết yếu ở mức 85% ngày thường nên đóng quầy sẽ làm mất doanh thu và uy tín.",
            "Sai. Vì rau ăn lá hạn dùng rất ngắn (1–2 ngày), nhập gấp đôi khi khách vắng sẽ gây hư hỏng hàng loạt.",
            "Sai. Vì kịch bản thời tiết xấu vẫn phải duy trì chuẩn kiểm soát sai số và tỷ lệ phục vụ tối ưu trên mức cầu đã hiệu chỉnh."
        ]
    },
    {
        "stem": "Trong tệp nhật ký `coopmart_fresh_daily_sales.csv`, vào ngày Chủ Nhật siêu thị Co.opmart đặt nhập đầu ngày `Order_Stock_Kg` là 120 kilôgam thịt ba rọi nhưng nhu cầu khách hỏi mua thực tế `Actual_Demand_Kg` lên tới 155 kilôgam. Cột `Sold_Kg` và `Lost_Sales_Kg` được ghi nhận đúng là bao nhiêu?",
        "correct": "Sản lượng bán thực tế đạt 120 kilôgam và khối lượng doanh số bị bỏ lỡ ghi nhận 35 kilôgam",
        "distractors": [
            "Sản lượng bán thực tế đạt 155 kilôgam và khối lượng doanh số bị bỏ lỡ ghi nhận bằng 0 kilôgam",
            "Sản lượng bán thực tế đạt 120 kilôgam và khối lượng hàng ế thừa cần xả giá ghi nhận 35 kilôgam",
            "Sản lượng bán thực tế đạt 85 kilôgam do phải trừ ngược phần thiếu hụt vào lượng hàng đã nhập kho"
        ],
        "exp_correct": "Đúng. Vì theo quy tắc nghiệp vụ, `Sold_Kg = min(Q, D) = min(120, 155) = 120` kilôgam và `Lost_Sales_Kg = max(0, D - Q) = 155 - 120 = 35` kilôgam.",
        "exp_distractors": [
            "Sai. Vì siêu thị chỉ nhập 120 kilôgam nên không thể xuất bán thực tế vượt quá lượng hàng vật lý có trên quầy.",
            "Sai. Vì cầu lớn hơn cung (`D > Q`) nên `Wastage_Kg = max(0, Q - D) = 0`, con số 35 kilôgam là cầu bị mất chứ không phải hàng ế thừa.",
            "Sai. Vì khách hàng đã mua hết toàn bộ 120 kilôgam sẵn có trên kệ chứ không bị trừ lùi xuống 85 kilôgam."
        ]
    },
    {
        "stem": "Khi tổng hợp tệp báo cáo `coopmart_predictive_inventory_report.md` gửi Giám đốc Thu mua Saigon Co.op theo nguyên tắc Kim tự tháp Minto, AI Agent cần trình bày phần mở đầu báo cáo như thế nào?",
        "correct": "Nêu ngay lịch đặt hàng khuyến nghị 4 tuần tới kèm mức giảm 28% hàng hủy và đạt 95% độ sẵn có kệ",
        "distractors": [
            "Liệt kê toàn bộ năm mươi hai dòng dữ liệu thô của từng tuần trước khi nêu mục đích của bản báo cáo",
            "Trình bày chi tiết lịch sử hình thành các công thức toán học rồi để trống phần số lượng cần đặt mua",
            "Đặt phần kết luận lựa chọn mô hình và lợi ích kinh tế ẩn ở phụ lục cuối cùng sau hàng chục bảng phụ"
        ],
        "exp_correct": "Đúng. Vì nguyên tắc Minto (Answer First) đòi hỏi đưa ngay quyết sách đặt hàng trọng tâm và tác động kinh tế định lượng lên đầu báo cáo cho lãnh đạo nắm bắt tức thì.",
        "exp_distractors": [
            "Sai. Vì đẩy bảng dữ liệu thô lên đầu làm lãnh đạo mất thời gian tự dò tìm thông điệp điều hành cốt lõi.",
            "Sai. Vì báo cáo hỗ trợ quyết định thu mua phải cung cấp định mức đặt hàng cụ thể chứ không phải bài giảng lý thuyết thuần túy.",
            "Sai. Vì giấu kết luận và giá trị kinh tế ở cuối phụ lục đi ngược hoàn toàn tư duy truyền thông từ đỉnh xuống đáy của Minto."
        ]
    },

    # ================= CÂU 19 - 33: PHÂN TÍCH & CHẨN ĐOÁN (difficulty = 11) =================
    {
        "stem": "Một sinh viên cấu hình AI Agent chuẩn hóa chuỗi dữ liệu tiêu thụ 52 tuần tại Co.opmart bằng cách lấy trung bình và độ lệch chuẩn tính gộp trên cả 52 tuần rồi mới tách 40 tuần huấn luyện và 12 tuần kiểm thử. Sai sót phương pháp luận nghiêm trọng nào đã xảy ra?",
        "correct": "Rò rỉ thông tin từ tập kiểm thử tương lai vào quá trình huấn luyện làm sai số đánh giá thấp giả tạo",
        "distractors": [
            "Làm tăng gấp đôi dung lượng lưu trữ của tệp CSV khiến môi trường tính toán không thể đọc được tệp",
            "Biến đổi các mặt hàng tươi sống có hạn dùng ngắn thành nhóm hàng gia dụng tồn kho lâu dài nhiều năm",
            "Làm mất toàn bộ các cột định danh mã siêu thị và mã mặt hàng SKU trong từ điển dữ liệu ban đầu"
        ],
        "exp_correct": "Đúng. Vì tính tham số chuẩn hóa trên toàn bộ 52 tuần trước khi chia tách khiến mô hình gián tiếp biết trước quy mô biến động của 12 tuần tương lai (Data Leakage).",
        "exp_distractors": [
            "Sai. Vì phép chuẩn hóa số học không nhân đôi số dòng hay làm hỏng khả năng đọc tệp CSV của công cụ tính toán.",
            "Sai. Vì lỗi kỹ thuật chia tách dữ liệu không làm thay đổi thuộc tính ngành hàng vật lý trong bảng danh mục.",
            "Sai. Vì phép tính trên cột số lượng không xóa mất các cột khóa định danh chuỗi `Store_Name` hay `Item_SKU`."
        ]
    },
    {
        "stem": "Khi kiểm định mô hình dự báo nhóm hải sản cao cấp tại Co.opmart trên 12 tuần cuối năm, AI Agent ghi nhận chỉ số MAE chỉ ở mức 14 kilôgam nhưng chỉ số RMSE lại vọt lên tới 46 kilôgam. Sự chênh lệch lớn giữa RMSE và MAE chẩn đoán hiện tượng gì trong chuỗi dự báo?",
        "correct": "Tồn tại một vài tuần lễ đột biến có sai số dự báo rất lớn bị bình phương làm kéo vọt giá trị RMSE",
        "distractors": [
            "Mô hình dự báo đang dự đoán sai lệch một lượng nhỏ hoàn toàn bằng nhau ở tất cả mười hai tuần",
            "Tập lệnh tính toán trong môi trường cô lập đã quên lấy căn bậc hai khi xuất ra giá trị của chỉ số MAE",
            "Nhu cầu thực tế của mặt hàng hải sản bằng không liên tục trong suốt mười hai tuần kiểm thử cuối năm"
        ],
        "exp_correct": "Đúng. Vì RMSE bình phương từng sai số trước khi lấy trung bình nên phạt rất nặng các điểm ngoại lai lệch lớn (như tuần lễ Tết), khiến RMSE vượt xa MAE.",
        "exp_distractors": [
            "Sai. Vì nếu mọi tuần đều lệch một hằng số bằng nhau thì RMSE và MAE sẽ có giá trị bằng khít nhau (14 kilôgam).",
            "Sai. Vì công thức MAE vốn không có phép lấy căn bậc hai nên không thể phát sinh lỗi quên khai căn ở MAE.",
            "Sai. Vì nếu nhu cầu và dự báo đều quanh mức 0 cố định thì sai số không thể tạo khoảng cách đột biến giữa RMSE và MAE như vậy."
        ]
    },
    {
        "stem": "Trong quá trình chạy đánh giá tự động cho toàn bộ danh mục rau củ tại Co.opmart, tập lệnh tính sai số của AI Agent bất ngờ trả về giá trị vô cực (`inf`) đối với chỉ số MAPE của mặt hàng nấm mối tươi, trong khi MAE và RMSE vẫn ra số thực bình thường. Nguyên nhân gốc rễ là gì?",
        "correct": "Có ít nhất một kỳ kiểm thử phát sinh sản lượng thực tế bằng không làm mẫu số của công thức MAPE bằng không",
        "distractors": [
            "Giá bán lẻ niêm yết của mặt hàng nấm mối tươi cao hơn mức trung bình của các loại rau ăn lá thông thường",
            "Mô hình dự báo đã đạt độ chính xác hoàn hảo trùng khớp từng kilôgam với số liệu bán hàng thực tế",
            "Số lượng tuần trong tập huấn luyện lớn hơn số lượng tuần trong tập kiểm thử độc lập của siêu thị"
        ],
        "exp_correct": "Đúng. Vì công thức MAPE chia `|Actual - Forecast|` cho `Actual`, nên khi có tuần `Actual = 0` phép chia cho 0 sẽ sinh ra giá trị vô cực (`inf`).",
        "exp_distractors": [
            "Sai. Vì MAPE tính trên sản lượng tiêu thụ chứ không phụ thuộc vào mức giá bán cao hay thấp của mặt hàng.",
            "Sai. Vì nếu dự báo trùng khớp hoàn toàn thực tế (`Actual > 0`) thì tử số bằng 0 và MAPE phải bằng 0% chứ không phải vô cực.",
            "Sai. Vì tỷ lệ chia 40 tuần huấn luyện và 12 tuần kiểm thử là chuẩn mực bình thường, không gây lỗi chia cho 0."
        ]
    },
    {
        "stem": "Tại siêu thị Co.opmart Cống Quỳnh, quầy dâu tây Đà Lạt thường xuyên hết sạch hàng từ 15 giờ chiều (`Stockout_Occurred = 1`). Nếu chuyên viên huấn luyện AI Agent dự báo nhu cầu tuần tới bằng cột sản lượng đã bán `Sold_Kg` thay vì khôi phục nhu cầu thực `Actual_Demand_Kg`, hệ lụy sai lệch nào sẽ xảy ra?",
        "correct": "Mô hình bị bẫy kiểm duyệt nhu cầu nên dự báo thấp có hệ thống và lặp lại tình trạng thiếu hàng kéo dài",
        "distractors": [
            "Mô hình dự báo phóng đại nhu cầu gấp ba lần thực tế làm siêu thị tốn hàng chục triệu đồng phí hủy hàng",
            "Tỷ lệ tới hạn của bài toán tối ưu tồn kho tự động tăng vọt lên mức tuyệt đối một trăm phần trăm",
            "Chi phí mua hàng đầu vào từ trang trại Đà Lạt tự động giảm xuống thấp hơn giá trị thanh lý cuối ngày"
        ],
        "exp_correct": "Đúng. Vì khi đứt hàng (`D > Q`), `Sold_Kg` bị chặn trần ở mức `Q`; dùng `Sold_Kg` làm đầu vào khiến AI Agent tưởng sức mua thấp và tiếp tục đặt thiếu hàng ở các kỳ sau (Demand Censorship).",
        "exp_distractors": [
            "Sai. Vì `Sold_Kg <= Actual_Demand_Kg` nên dữ liệu đầu vào bị nén thấp xuống chứ không thể phóng đại cao hơn nhu cầu thực.",
            "Sai. Vì tỷ lệ tới hạn phụ thuộc vào cấu trúc giá bán, giá vốn và giá thanh lý chứ không tự tăng lên 100% do lỗi đầu vào chuỗi thời gian.",
            "Sai. Vì lỗi chọn sai cột biến mục tiêu dự báo không làm thay đổi bảng giá hợp đồng với nhà cung cấp."
        ]
    },
    {
        "stem": "Khi thẩm định bảng tính mô hình người bán báo (Newsvendor) do AI Agent lập cho mặt hàng gà quay chế biến sẵn tại Co.opmart (giá vốn 90.000 VNĐ, giá bán 130.000 VNĐ, giá xả hàng sau 19 giờ là 60.000 VNĐ), chuyên viên phát hiện Agent gán nhầm chi phí ế thừa bằng 90.000 VNĐ thay vì 30.000 VNĐ. Lỗi này làm lệch quyết định đặt hàng ra sao?",
        "correct": "Làm giảm mạnh tỷ lệ phục vụ tối ưu từ 57,1% xuống 30,8% khiến siêu thị đặt hàng quá dè dặt và hụt doanh số",
        "distractors": [
            "Làm tăng vọt tỷ lệ phục vụ tối ưu lên 92,5% khiến siêu thị nhập dư thừa hàng hóa gây lỗ nặng cuối ngày",
            "Không làm thay đổi số lượng đặt hàng khuyến nghị vì chi phí ế thừa tự giản ước ở cả tử số và mẫu số",
            "Làm cho lượng hàng tồn kho an toàn luôn giữ nguyên ở mức không đổi bất chấp độ lệch chuẩn sai số tăng"
        ],
        "exp_correct": "Đúng. Vì `Cu = 40.000`; lẽ ra `Co = 90.000 - 60.000 = 30.000` cho tỷ lệ tới hạn bằng 57,1%. Gán nhầm `Co = 90.000` làm tỷ lệ tới hạn tụt xuống `40.000 / 130.000` = 30,8% (< 50%), khiến lượng đặt bị cắt giảm nghiêm trọng.",
        "exp_distractors": [
            "Sai. Vì đánh giá quá cao chi phí ế thừa (`Co` tăng gấp 3) luôn kéo giảm tỷ lệ phục vụ tối ưu chứ không làm tăng lên 92,5%.",
            "Sai. Vì `Co` nằm ở mẫu số của công thức `Cu / (Cu + Co)` nên mọi sai lệch của `Co` đều tác động trực tiếp đến lượng đặt hàng.",
            "Sai. Vì khi tỷ lệ tới hạn giảm từ trên 50% xuống 30,8%, hệ số Z đổi từ dương sang âm làm thay đổi hoàn toàn lượng tồn kho an toàn."
        ]
    },
    {
        "stem": "Trong nhật ký kiểm tra tiến trình thực thi, chuyên viên phát hiện AI Agent không kích hoạt công cụ tập lệnh (Python) trong môi trường cô lập mà tự viết thẳng bảng dự báo WMA 12 tuần và chỉ số RMSE bằng suy luận văn bản của mô hình ngôn ngữ. Rủi ro cốt lõi của hành vi này là gì?",
        "correct": "Phát sinh sai số ảo giác số học trong các phép nhân trọng số, bình phương và khai căn bậc hai phức tạp",
        "distractors": [
            "Làm hỏng cấu trúc phân quyền truy cập của toàn bộ hệ thống máy tính tiền POS tại các siêu thị Co.opmart",
            "Khiến tệp văn bản từ điển dữ liệu gốc tự động chuyển đổi sang định dạng tệp âm thanh không thể đọc được",
            "Buộc nhà cung cấp thực phẩm tươi sống phải giao hàng chậm hơn hai ngày so với cam kết trên hợp đồng"
        ],
        "exp_correct": "Đúng. Vì mô hình ngôn ngữ dự đoán từ tiếp theo theo xác suất thay vì tính toán tất định, rất dễ tính nhầm số thập phân, tổng bình phương và căn bậc hai nếu bỏ qua môi trường tính toán cô lập (Sandbox).",
        "exp_distractors": [
            "Sai. Vì việc Agent trả lời văn bản trên không gian phân tích không can thiệp vào hạ tầng phân quyền máy POS tại cửa hàng.",
            "Sai. Vì không kích hoạt môi trường tính toán cô lập (Sandbox) không bao giờ biến đổi tệp văn bản sang tệp âm thanh.",
            "Sai. Vì lỗi quy trình tính toán của Agent không trực tiếp điều khiển lịch trình xe tải vật lý của nhà cung cấp."
        ]
    },
    {
        "stem": "Khi nhu cầu nhóm thực phẩm chay tươi tại Co.opmart tăng trưởng đều đặn mỗi tuần thêm 35 kilôgam suốt 8 tuần liên tiếp trước mùa lễ Vu Lan, biểu đồ đối chiếu cho thấy đường dự báo SMA 6 tuần luôn nằm thấp hơn đường nhu cầu thực tế. Nguyên nhân toán học nào giải thích hiện tượng này?",
        "correct": "Trung bình trượt đơn giản cào bằng các tuần cũ thấp hơn nên luôn bị trễ pha phía sau chuỗi có xu hướng dốc",
        "distractors": [
            "Công thức trung bình trượt đơn giản tự động trừ đi một khoản chiết khấu hao hụt cố định ở mỗi tuần",
            "Tập dữ liệu kiểm thử đã bị sắp xếp ngược thứ tự thời gian từ tuần cuối năm lùi dần về tuần đầu năm",
            "Độ lệch chuẩn của sai số dự báo bằng không làm đường trung bình trượt bị khóa cứng ở tuần đầu tiên"
        ],
        "exp_correct": "Đúng. Vì khi chuỗi dữ liệu có xu hướng tăng đơn điệu (Trend), trung bình cộng của 6 tuần quá khứ luôn nhỏ hơn giá trị kỳ hiện tại, tạo ra độ trễ pha (Lagging Effect) cố hữu của SMA.",
        "exp_distractors": [
            "Sai. Vì công thức SMA thuần túy lấy trung bình số học, không có bất kỳ hệ số trừ hao hụt nào.",
            "Sai. Vì hiện tượng đường SMA nằm dưới chuỗi đang tăng là đặc tính toán học tất yếu ngay trên dữ liệu đúng thứ tự thời gian.",
            "Sai. Vì đường SMA vẫn tăng dần qua từng tuần chứ không bị khóa cứng, chỉ là luôn chậm nhịp hơn mức tăng thực tế."
        ]
    },
    {
        "stem": "Khi rà soát tập lệnh dự báo do AI Agent thiết lập cho mặt hàng cá thu tươi tại Co.opmart, chuyên viên phát hiện bộ trọng số của mô hình WMA 3 tuần được khai báo là `[0.6, 0.4, 0.2]`. Nếu chạy nguyên tập lệnh này trên chuỗi dữ liệu ổn định quanh mức 200 kilôgam/tuần, sai lệch nào sẽ xuất hiện?",
        "correct": "Tổng các trọng số bằng 1,20 vượt mức đơn vị khiến mọi giá trị dự báo bị thổi phồng thêm hai mươi phần trăm",
        "distractors": [
            "Tổng các trọng số lớn hơn một làm kết quả dự báo tự động giảm sút mất hai mươi phần trăm sản lượng",
            "Các trọng số số thực làm tập lệnh dừng khẩn cấp ngay dòng đầu tiên và không xuất ra được con số nào",
            "Sai số chỉ phát sinh vào những tuần có ngày lễ lớn còn các tuần bình thường vẫn chính xác tuyệt đối"
        ],
        "exp_correct": "Đúng. Vì chuẩn bắt buộc của WMA là tổng trọng số phải bằng đúng 1,00; tổng `0,6 + 0,4 + 0,2 = 1,20` làm dự báo trên nền cầu 200 kilôgam vọt lên 240 kilôgam (+20%), gây đặt dư và hủy hàng lớn.",
        "exp_distractors": [
            "Sai. Vì nhân với tổng trọng số 1,20 làm phóng đại kết quả lên cao hơn thực tế chứ không làm giảm đi 20%.",
            "Sai. Vì ngôn ngữ lập trình vẫn thực hiện phép nhân cộng số thực bình thường mà không báo lỗi cú pháp, nên càng nguy hiểm nếu thiếu kiểm toán DA.",
            "Sai. Vì lỗi tổng trọng số khác 1 gây độ chệch hệ thống (Systematic Bias) ở tất cả mọi tuần kể cả tuần ổn định nhất."
        ]
    },
    {
        "stem": "Trong lịch sử 52 tuần tại Co.opmart, tuần sát Tết Nguyên đán ghi nhận nhu cầu giò chả tươi tăng đột biến gấp 4,5 lần bình thường. Nếu không xử lý hoặc gắn cờ tuần lễ đặc biệt này trước khi áp dụng SMA 3 tuần cho các tuần ngay sau Tết, điều gì sẽ xảy ra?",
        "correct": "Điểm cực trị dịp Tết kéo vọt mức dự báo của ba tuần thường kế tiếp gây tồn kho ế thừa nghiêm trọng sau lễ",
        "distractors": [
            "Điểm cực trị dịp Tết tự động bị triệt tiêu hoàn toàn ngay lập tức ở tuần đầu tiên sau kỳ nghỉ Tết",
            "Mô hình SMA 3 tuần tự động nhận biết lịch âm lịch để điều chỉnh lượng đặt hàng sau Tết giảm xuống",
            "Chỉ số sai số RMSE của giai đoạn sau Tết giảm mạnh về sát mức không nhờ quy mô mẫu số lớn hơn"
        ],
        "exp_correct": "Đúng. Vì điểm đột biến gấp 4,5 lần sẽ nằm trong cửa sổ trượt suốt 3 tuần liên tiếp sau Tết, thổi phồng giá trị trung bình trong khi sức mua thực tế sau Tết đã sụt giảm mạnh.",
        "exp_distractors": [
            "Sai. Vì trong cửa sổ SMA 3 tuần, quan sát của tuần Tết phải mất đủ 3 kỳ trượt mới rời khỏi cửa sổ tính toán.",
            "Sai. Vì mô hình SMA thuần túy không có biến lịch sự kiện nên không thể tự phân biệt tuần Tết với tuần thường.",
            "Sai. Vì dự báo bị kéo vọt cao trong khi cầu sau Tết giảm sâu sẽ tạo sai số cực lớn làm RMSE tăng vọt chứ không giảm."
        ]
    },
    {
        "stem": "So sánh hai mặt hàng tại Co.opmart có cùng mức cầu trung bình 100 kilôgam mỗi ngày và cùng độ lệch chuẩn sai số 15 kilôgam: Mặt hàng A (thịt bò nhập khẩu hút chân không) có tỷ lệ tới hạn `CF = 0,85`; Mặt hàng B (rau muống lá mỏng dễ héo) có tỷ lệ tới hạn `CF = 0,35`. Phân tích nào sau đây là chính xác?",
        "correct": "Mặt hàng A cần cộng thêm tồn kho an toàn dương còn mặt hàng B nên đặt thấp hơn mức dự báo trung bình",
        "distractors": [
            "Cả hai mặt hàng đều phải đặt đúng 100 kilôgam mỗi ngày vì có chung mức cầu trung bình và độ lệch chuẩn",
            "Mặt hàng B cần dự trữ lượng tồn kho an toàn cao hơn mặt hàng A vì rau lá mỏng có rủi ro hư hỏng lớn",
            "Mặt hàng A phải cắt giảm lượng đặt xuống dưới 85 kilôgam để không bao giờ phát sinh chi phí thanh lý"
        ],
        "exp_correct": "Đúng. Vì với `CF = 0,85 > 0,50` thì Z > 0 nên Mặt hàng A đặt trên mức trung bình 100 kilôgam; còn với `CF = 0,35 < 0,50` thì Z < 0 nên Mặt hàng B tối ưu ở mức thấp hơn 100 kilôgam.",
        "exp_distractors": [
            "Sai. Vì quyết định đặt hàng tối ưu phụ thuộc mạnh vào tính bất đối xứng chi phí (`CF`) chứ không chỉ dựa vào trung bình và độ lệch chuẩn.",
            "Sai. Vì rau dễ hỏng có chi phí ế thừa cao (`CF = 0,35`) nên càng nhập nhiều tồn kho đệm càng lỗ nặng tiền hủy hàng.",
            "Sai. Vì Mặt hàng A có biên lợi nhuận cao (`CF = 0,85`) nên rủi ro mất khách đắt hơn rủi ro xả hàng, cần đặt cao hơn 100 kilôgam chứ không phải dưới 85 kilôgam."
        ]
    },
    {
        "stem": "Trong bài toán mô phỏng kịch bản lễ hội cuối tuần tại một cửa hàng thực phẩm tiện lợi thuộc Saigon Co.op quy mô nhỏ, AI Agent tính ra lượng đặt hàng tối ưu cho nhóm sữa chua và thịt mát là 680 kilôgam, nhưng tổng sức chứa vật lý tối đa của hệ thống tủ mát bảo quản tại điểm bán chỉ đạt 450 kilôgam. Lỗi phân tích nào đã bị bỏ sót?",
        "correct": "Thiếu bước kiểm tra ràng buộc năng lực hạ tầng bảo quản khiến khuyến nghị đặt hàng vượt trần vật lý thực tế",
        "distractors": [
            "Áp dụng sai công thức tính sai số phần trăm tuyệt đối trung bình trên tập dữ liệu huấn luyện ban đầu",
            "Sử dụng nhầm đơn vị tiền tệ từ đồng Việt Nam sang ngoại tệ khi tính giá trị thu hồi thanh lý cuối ngày",
            "Phân chia sai tỷ lệ số tuần giữa tập dữ liệu lịch sử và tập dữ liệu kiểm thử độc lập của cửa hàng"
        ],
        "exp_correct": "Đúng. Vì theo nguyên tắc kiểm tra giả định và giới hạn dự báo (Boundary Validation), mọi lượng đặt hàng khuyến nghị phải bị ràng buộc bởi sức chứa kho lạnh hoặc chia thành nhiều chuyến giao bổ sung trong ngày.",
        "exp_distractors": [
            "Sai. Vì dù MAPE tính đúng hoàn toàn thì mô hình không ràng buộc công suất vẫn có thể đề xuất sản lượng vượt sức chứa tủ mát khi cầu tăng cao.",
            "Sai. Vì sai lệch ở đây là xung đột giữa khối lượng hàng (680 kg) và dung tích bảo quản (450 kg), không phải lỗi đơn vị tiền tệ.",
            "Sai. Vì tỷ lệ chia tập huấn luyện/kiểm thử không tự động áp đặt trần công suất tủ mát cho điểm bán lẻ."
        ]
    },
    {
        "stem": "Khi kiểm tra chuỗi phần dư dự báo (`Residual = Actual - Forecast`) của mô hình dự báo rau củ Đà Lạt tại Co.opmart trong 6 tuần liên tiếp gần đây, chuyên viên nhận thấy cả 6 giá trị phần dư đều mang dấu dương (+18, +22, +15, +25, +19, +24 kilôgam). Hiện tượng này cảnh báo vấn đề gì?",
        "correct": "Mô hình đang mắc độ chệch dự báo thấp có hệ thống nên chưa bắt kịp mặt bằng sức mua mới tăng lên",
        "distractors": [
            "Mô hình đã đạt trạng thái nhiễu trắng ngẫu nhiên lý tưởng và không cần bất kỳ sự hiệu chỉnh tham số nào",
            "Mô hình đang dự báo cao hơn nhu cầu thực tế làm siêu thị liên tục phải tiêu hủy rau củ thừa cuối ngày",
            "Dữ liệu bán hàng gốc đã bị nhân bản gấp đôi các dòng giao dịch trả lại hàng của khách mua lẻ"
        ],
        "exp_correct": "Đúng. Vì một mô hình không chệch phải có phần dư dao động ngẫu nhiên quanh mức 0 (cả âm lẫn dương); 6 tuần dương liên tiếp chứng tỏ `Actual > Forecast` suốt 6 tuần (Under-forecasting Bias).",
        "exp_distractors": [
            "Sai. Vì nhiễu trắng chuẩn không thể có chuỗi 6 kỳ dương liên tiếp cùng biên độ lớn như vậy (xác suất ngẫu nhiên chỉ là 1/64).",
            "Sai. Vì `Actual - Forecast > 0` nghĩa là nhu cầu thực tế lớn hơn dự báo (thiếu hàng), ngược lại với dự báo quá cao.",
            "Sai. Vì giao dịch trả hàng nếu có sẽ làm giảm sản lượng tiêu thụ ròng chứ không tạo ra độ chệch thiếu hụt có quy luật."
        ]
    },
    {
        "stem": "Một nhóm sinh viên gộp chung dữ liệu bán cá hồi của đại siêu thị Co.opmart Tân Phong (bán 300 kilôgam mỗi tuần) và cửa hàng Co.opmart tỉnh lẻ (bán 30 kilôgam mỗi tuần) để lấy trung bình 165 kilôgam mỗi tuần làm mức dự báo chung cho từng điểm bán. Quyết định này gây hậu quả vận hành như thế nào?",
        "correct": "Đại siêu thị bị đứt hàng nghiêm trọng mất khách trong khi cửa hàng tỉnh lẻ bị tồn ứ hủy hàng nặng nề",
        "distractors": [
            "Giúp cả hai điểm bán đồng thời đạt tỷ lệ sẵn có trên quầy kệ chín mươi lăm phần trăm với chi phí thấp nhất",
            "Tự động cân bằng biên lợi nhuận gộp trên mỗi kilôgam cá hồi giữa khu vực đô thị lớn và khu vực tỉnh lẻ",
            "Loại bỏ hoàn toàn sự biến động theo ngày cuối tuần tại cả hai mô hình điểm bán lẻ của Saigon Co.op"
        ],
        "exp_correct": "Đúng. Vì chọn sai độ chi tiết dự báo (Granularity) khi cào bằng 165 kilôgam khiến điểm bán cầu 300 kilôgam thiếu hụt 135 kilôgam, còn điểm bán cầu 30 kilôgam dư thừa tới 135 kilôgam phải xả lỗ.",
        "exp_distractors": [
            "Sai. Vì phân bổ sai quy mô điểm bán làm giảm mạnh mức phục vụ ở siêu thị lớn và tăng vọt tỷ lệ hủy hàng ở siêu thị nhỏ.",
            "Sai. Vì gán nhầm sản lượng dự báo không làm cân bằng biên lợi nhuận đơn vị mà chỉ phá vỡ hiệu quả lợi nhuận ròng của cả hai nơi.",
            "Sai. Vì tính trung bình chéo giữa hai cửa hàng không làm biến mất hành vi mua sắm tăng cao dịp cuối tuần của người tiêu dùng."
        ]
    },
    {
        "stem": "Khi quét dữ liệu mùa hè tại Co.opmart, AI Agent phát hiện sản lượng tiêu thụ nước đá viên và sản lượng thịt bò ướp sốt nướng có hệ số tương quan tuyến tính rất cao (`r = 0,86`), từ đó đề xuất giảm giá sâu nước đá viên để kéo doanh số thịt bò tăng theo. Lỗi tư duy nào đang xuất hiện?",
        "correct": "Ngụy biện tương quan thành nhân quả khi bỏ qua biến nhiễu chung là thời tiết nắng nóng và dịp tụ tập cuối tuần",
        "distractors": [
            "Tính toán sai công thức hệ số tương quan tuyến tính do hai mặt hàng có đơn vị khối lượng khác nhau",
            "Vi phạm quy tắc bảo mật phân quyền dữ liệu khi đọc đồng thời hai ngành hàng trong cùng một siêu thị",
            "Áp dụng nhầm mô hình làm trơn hàm mũ thay cho mô hình trung bình trượt có trọng số trên chuỗi thời gian"
        ],
        "exp_correct": "Đúng. Vì hai mặt hàng tăng cùng nhịp do yếu tố mùa vụ và dịp ăn uống cuối tuần (Confounding Variable), việc hạ giá nước đá viên không tự tạo ra động lực nhân quả thúc đẩy khách mua thịt bò đắt tiền.",
        "exp_distractors": [
            "Sai. Vì hệ số tương quan Pearson chuẩn hóa không phụ thuộc đơn vị đo (kilôgam hay túi), lỗi nằm ở diễn giải nhân quả chứ không phải công thức.",
            "Sai. Vì phân tích giỏ hàng liên ngành hàng là nghiệp vụ hợp lệ tại siêu thị, không phải vi phạm bảo mật.",
            "Sai. Vì tình huống đang xét mối liên hệ giữa hai biến sản lượng chứ không phải nhầm lẫn giữa hai thuật toán làm trơn."
        ]
    },
    {
        "stem": "Đối với mặt hàng nho mẫu đơn nhập khẩu tại Saigon Co.op có thời gian chờ giao hàng từ kho cảng về siêu thị (Lead Time) là 4 ngày thay vì giao ngay trong sáng như rau nội địa. Nếu AI Agent vẫn dùng nguyên độ lệch chuẩn sai số của 1 ngày đơn lẻ để tính tồn kho an toàn, rủi ro gì sẽ phát sinh?",
        "correct": "Đánh giá thấp tổng bất định cầu trong suốt bốn ngày chờ hàng nên mức tồn kho đệm không đủ chống đứt kệ",
        "distractors": [
            "Làm lượng tồn kho an toàn bị nhân phồng gấp mười sáu lần khiến kho lạnh siêu thị quá tải ngay lập tức",
            "Khiến giá thu hồi thanh lý cuối ngày của mặt hàng nho nhập khẩu tăng cao vượt qua giá bán lẻ niêm yết",
            "Tự động rút ngắn thời gian vận chuyển thực tế của nhà cung cấp từ bốn ngày xuống còn đúng một ngày"
        ],
        "exp_correct": "Đúng. Vì trong thời gian chờ hàng 4 ngày, phương sai sai số tích lũy tăng gấp 4 lần (độ lệch chuẩn tăng gấp căn bậc hai của 4 = 2 lần); chỉ tính cho 1 ngày làm thiếu một nửa lượng tồn kho an toàn cần thiết.",
        "exp_distractors": [
            "Sai. Vì bỏ quên hệ số căn bậc hai của thời gian chờ làm ước lượng tồn kho an toàn bị thiếu hụt chứ không bị nhân phồng 16 lần.",
            "Sai. Vì công thức tính tồn kho an toàn không tác động đến mức giá thanh lý trên thị trường.",
            "Sai. Vì phép tính trên phần mềm không thể thay đổi thời gian vận chuyển vật lý từ cảng về siêu thị."
        ]
    },

    # ================= CÂU 34 - 45: SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6) =================
    {
        "stem": "Khi thiết kế kiến trúc AI Agent dự báo nhu cầu và tối ưu tồn kho đầu cuối cho toàn hệ thống Co.opmart trên nền tảng Google Antigravity, trình tự phối hợp các kỹ năng chuyên biệt nào đảm bảo tính chặt chẽ và không rò rỉ lỗi giữa các khâu?",
        "correct": "Kiểm định và khôi phục cầu thực, huấn luyện và chọn mô hình trên tập giữ lại, tính tồn kho tối ưu rồi xuất báo cáo qua cổng duyệt",
        "distractors": [
            "Xuất ngay lịch đặt hàng gửi nhà cung cấp, sau đó mới chạy thử mô hình dự báo và kiểm tra dữ liệu khuyết thiếu",
            "Gộp chung bước sinh văn bản nhận định và nhẩm tính tồn kho trong một lời nhắc duy nhất không cần môi trường tính toán",
            "Chạy mô hình tối ưu tồn kho trước trên dữ liệu thô chưa làm sạch rồi mới quay lại tách tập huấn luyện và kiểm thử"
        ],
        "exp_correct": "Đúng. Vì kiến trúc chuẩn bắt buộc đi tuần tự từ chuẩn hóa dữ liệu chuỗi thời gian -> thẩm định sai số khách quan chọn mô hình thắng cuộc -> giải bài toán tối ưu tồn kho (Newsvendor) trong môi trường cô lập (Sandbox) -> qua cổng duyệt con người trước khi xuất bản.",
        "exp_distractors": [
            "Sai. Vì phát hành lệnh đặt hàng trước khi kiểm định dữ liệu và mô hình sẽ gây thiệt hại tài chính trực tiếp cho chuỗi siêu thị.",
            "Sai. Vì bỏ qua môi trường tính toán tất định (Deterministic Sandbox) vi phạm nguyên tắc chống ảo giác số học cốt lõi.",
            "Sai. Vì đầu vào của bài toán tồn kho là dự báo và phân phối sai số đã kiểm chứng, chạy trên dữ liệu bẩn sẽ cho ra lượng đặt hàng sai lệch."
        ]
    },
    {
        "stem": "Thay vì chỉ đánh giá mô hình dự báo thực phẩm tươi sống Co.opmart trên một lát cắt 12 tuần cuối năm cố định (dễ bị chi phối bởi mùa lễ Tết), chuyên viên nên thiết kế cơ chế kiểm định nâng cao nào cho AI Agent để đảm bảo mô hình bền vững quanh năm?",
        "correct": "Thiết lập kiểm định cửa sổ trượt cuốn chiếu qua nhiều giai đoạn mùa vụ khác nhau và tổng hợp phân phối MAPE",
        "distractors": [
            "Rút ngắn tập kiểm thử xuống chỉ còn đúng một ngày duy nhất giữa năm để giảm thời gian chạy tập lệnh",
            "Cho phép mô hình dùng luôn số liệu thực tế của tuần cần dự báo làm biến đầu vào để đạt sai số thấp nhất",
            "Cố định cứng một con số sản lượng đặt hàng duy nhất không thay đổi suốt bốn quý trong năm tài chính"
        ],
        "exp_correct": "Đúng. Vì kiểm định trượt cuốn chiếu (Rolling/Expanding Window Backtesting) thử thách mô hình qua nhiều lát cắt thời gian (mùa mưa, mùa nắng, dịp lễ), giúp chọn được động cơ dự báo ổn định nhất.",
        "exp_distractors": [
            "Sai. Vì mẫu kiểm thử chỉ 1 ngày quá nhỏ, hoàn toàn mang tính may rủi ngẫu nhiên và không có ý nghĩa thống kê.",
            "Sai. Vì đưa giá trị thực tế của kỳ cần dự báo vào đầu vào là gian lận dữ liệu (Data Leakage), vô giá trị khi vận hành thật.",
            "Sai. Vì cố định cứng một mức đặt hàng cho cả năm bỏ qua hoàn toàn biến động mùa vụ của ngành hàng tươi sống."
        ]
    },
    {
        "stem": "Để ngăn các đợt khuyến mãi giảm giá sốc 50% trong quá khứ làm méo mó đường cơ sở dự báo ngày thường của nhóm thịt heo mát tại Co.opmart, chuyên viên nên thiết kế quy tắc tiền xử lý tự động nào trong kỹ năng chuẩn bị chuỗi thời gian?",
        "correct": "Tự động nhận diện tuần khuyến mãi bất thường để tách riêng hiệu ứng kích cầu và làm mượt giá trị nền tương đương",
        "distractors": [
            "Xóa bỏ vĩnh viễn toàn bộ các tuần có khuyến mãi khỏi cơ sở dữ liệu khiến chuỗi thời gian bị đứt quãng lịch",
            "Nhân đôi sản lượng của các tuần khuyến mãi để ép đường trung bình trượt dâng cao tối đa cho mọi tuần thường",
            "Chuyển toàn bộ doanh số bán lẻ trong tuần khuyến mãi sang hạch toán vào chi phí hủy hàng của tháng kế tiếp"
        ],
        "exp_correct": "Đúng. Vì tách riêng phần sản lượng tăng vọt do khuyến mãi (Promo Uplift) và chuẩn hóa mức cầu cơ sở giúp chuỗi thời gian liên tục, không làm lệch SMA/WMA ở các tuần không khuyến mãi.",
        "exp_distractors": [
            "Sai. Vì xóa thẳng dòng làm đứt gãy trục thời gian tuần tự, khiến cửa sổ trượt ghép nhầm các tuần cách xa nhau.",
            "Sai. Vì nhân đôi điểm đột biến càng làm trầm trọng thêm sai số dự báo thừa và tổn thất hủy hàng ở các tuần bình thường.",
            "Sai. Vì hạch toán sai bản chất doanh thu sang chi phí hủy hàng làm biến dạng hoàn toàn báo cáo tài chính và tồn kho."
        ]
    },
    {
        "stem": "Ban Giám đốc Saigon Co.op muốn so sánh trực quan 3 phương án chính sách tồn kho (Thận trọng tránh hủy hàng, Cân bằng theo Newsvendor, Tấn công phủ đầy quầy kệ) trước khi ra quyết định. Chuyên viên nên cấu hình AI Agent xuất bản công cụ hỗ trợ quyết định nào?",
        "correct": "Ma trận đánh đổi quyết định định lượng rõ lợi nhuận ròng kỳ vọng, chi phí xả hủy và tỷ lệ đứt kệ của từng phương án",
        "distractors": [
            "Một đoạn văn nghị luận chung chung khuyên lãnh đạo tùy cơ ứng biến mà không đính kèm bảng số liệu đối chiếu",
            "Danh sách liệt kê mã vạch của hàng nghìn mặt hàng khô đóng hộp không liên quan đến quầy thực phẩm tươi sống",
            "Biểu đồ chỉ hiển thị duy nhất cột sản lượng nhập kho mà che giấu toàn bộ cột chi phí hủy hàng và lãi ròng"
        ],
        "exp_correct": "Đúng. Vì Ma trận Đánh đổi Quyết định (Decision Trade-off Matrix) đặt cạnh nhau lợi ích kỳ vọng, rủi ro tồn đọng (`Overstock Cost` so với `Understock Cost`) và mức phục vụ SLA, giúp lãnh đạo chọn phương án tối ưu.",
        "exp_distractors": [
            "Sai. Vì nhận xét chung chung thiếu định lượng không đáp ứng tiêu chuẩn hỗ trợ ra quyết định dựa trên dữ liệu.",
            "Sai. Vì danh mục hàng khô đóng hộp lệch hoàn toàn khỏi phạm vi bài toán tối ưu thực phẩm tươi sống hạn dùng ngắn.",
            "Sai. Vì che giấu chi phí hủy hàng và lợi nhuận ròng khiến người ra quyết định bị mù thông tin về hệ quả tài chính của việc đặt dư."
        ]
    },
    {
        "stem": "Nhằm hiện thực hóa đề xuất điều chỉnh đơn hàng linh hoạt theo thời tiết hàng ngày tại chuỗi Co.opmart, kiến trúc tích hợp dữ liệu nào giữa nguồn dự báo khí tượng và AI Agent đặt hàng là tối ưu và an toàn nhất?",
        "correct": "Kết nối API thời tiết tự động nạp lượng mưa dự báo làm hệ số hiệu chỉnh cầu trong giới hạn biên độ đã kiểm chứng",
        "distractors": [
            "Yêu cầu cửa hàng trưởng mỗi sáng tự đoán thời tiết bằng cảm tính rồi sửa tay trực tiếp vào cơ sở dữ liệu ERP",
            "Cho phép mô hình ngôn ngữ tự suy đoán lượng mưa ngày mai mà không cần kết nối bất kỳ nguồn dữ liệu khí tượng nào",
            "Hủy tự động một trăm phần trăm đơn đặt hàng thực phẩm tươi sống mỗi khi dự báo có mây rải rác trong ngày"
        ],
        "exp_correct": "Đúng. Vì kết nối dữ liệu dự báo thời tiết qua giao thức chuẩn để điều chỉnh mức cầu theo hệ số độ nhạy thực nghiệm (kèm biên kẹp an toàn) giúp tự động hóa chính xác và kiểm soát rủi ro.",
        "exp_distractors": [
            "Sai. Vì đoán cảm tính và sửa tay trực tiếp vào ERP gây thiếu nhất quán giữa 130 siêu thị và vi phạm an toàn dữ liệu gốc.",
            "Sai. Vì mô hình ngôn ngữ không biết thời tiết thực tế ngày mai nếu không được cấp dữ liệu ngoại sinh cập nhật.",
            "Sai. Vì hủy trắng 100% đơn hàng khi mới có mây rải rác là phản ứng cực đoan gây trống kệ toàn diện tại siêu thị."
        ]
    },
    {
        "stem": "Để bảo vệ an toàn tài chính khi vận hành tự động hệ thống AI Agent gợi ý đặt hàng thực phẩm tươi sống cho hơn 130 siêu thị Co.opmart, quy tắc thiết kế cổng kiểm duyệt con người (Human-in-the-loop Gate) nào sau đây là hợp lý nhất?",
        "correct": "Tự động duyệt các đơn nằm trong dải chuẩn và chuyển sang chuyên viên thu mua phê duyệt khi sản lượng lệch quá 25%",
        "distractors": [
            "Buộc Tổng Giám đốc Saigon Co.op phải duyệt tay từng bó rau muống của tất cả một trăm ba mươi siêu thị mỗi sáng",
            "Tắt bỏ hoàn toàn mọi cơ chế kiểm soát hạn mức để AI Agent tự động ký hợp đồng nhập khẩu không giới hạn ngân sách",
            "Chỉ kiểm tra đơn đặt hàng sau khi thực phẩm tươi sống đã quá hạn sử dụng và bị đem đi tiêu hủy cuối tuần"
        ],
        "exp_correct": "Đúng. Vì cơ chế phê duyệt theo ngưỡng ngoại lệ (Exception-based Gate) vừa giải phóng sức lao động cho hàng nghìn SKU ổn định, vừa chặn kịp thời các đơn hàng biến động bất thường (> 25%).",
        "exp_distractors": [
            "Sai. Vì bắt lãnh đạo cấp cao duyệt tay từng mặt hàng nhỏ lẻ gây tắc nghẽn vận hành và triệt tiêu lợi ích tự động hóa.",
            "Sai. Vì thả nổi không hạn mức khiến một lỗi dữ liệu đầu vào nhỏ có thể kích hoạt đơn nhập khổng lồ gây thiệt hại nặng.",
            "Sai. Vì kiểm tra sau khi hàng tươi sống đã hỏng không còn giá trị phòng ngừa tổn thất tài chính."
        ]
    },
    {
        "stem": "Danh mục thực phẩm tươi sống tại Co.opmart gồm hàng trăm mã SKU có đặc tính rất khác nhau: nhóm rau củ thiết yếu ổn định quanh năm, nhóm trái cây đặc sản theo mùa vụ rõ nét và nhóm gói thực phẩm sơ chế chịu tác động mạnh từ giá khuyến mãi. Chiến lược thiết kế bộ chọn mô hình (Model Selector) nào là tối ưu?",
        "correct": "Phân nhóm SKU tự động để ghép đúng mô hình WMA hoặc SES cho hàng ổn định, chỉ số mùa vụ và hồi quy cho hàng biến động",
        "distractors": [
            "Ép toàn bộ hàng trăm mã SKU phải dùng chung duy nhất mô hình trung bình trượt sáu tuần không được thay đổi",
            "Chọn ngẫu nhiên mỗi ngày một thuật toán khác nhau cho cùng một mã hàng mà không cần đối chiếu chỉ số MAPE",
            "Loại bỏ hết các nhóm trái cây theo mùa và hàng khuyến mãi khỏi hệ thống dự báo để giữ chỉ số sai số đẹp"
        ],
        "exp_correct": "Đúng. Vì mỗi gia đình mô hình có ưu thế riêng: WMA/SES tối ưu cho chuỗi ngắn hạn ổn định, làm trơn có yếu tố mùa vụ hợp với trái cây theo mùa, còn hồi quy lượng hóa tốt biến giá và khuyến mãi.",
        "exp_distractors": [
            "Sai. Vì áp đặt một mô hình SMA 6 tuần cứng nhắc sẽ dự báo sai nặng ở nhóm hàng mùa vụ và nhóm có khuyến mãi.",
            "Sai. Vì đổi thuật toán ngẫu nhiên không qua kiểm định sai số làm lượng đặt hàng trồi sụt hỗn loạn mỗi ngày.",
            "Sai. Vì nhóm hàng mùa vụ và khuyến mãi chính là nơi dễ phát sinh hủy hàng hoặc đứt kệ lớn nhất cần được hỗ trợ dự báo."
        ]
    },
    {
        "stem": "Sau 2 tháng vận hành chính thức tại Co.opmart, chuyên viên muốn hệ thống AI Agent tự phát hiện sớm hiện tượng trôi dạt mô hình (Model Drift) khi thị hiếu tiêu dùng thay đổi. Cơ chế giám sát tự động nào cần được tích hợp vào đường ống hàng tuần?",
        "correct": "Theo dõi MAPE trượt 2 tuần liên tiếp, tự động cảnh báo và kích hoạt huấn luyện lại khi sai số vượt ngưỡng 12%",
        "distractors": [
            "Xóa trắng nhật ký sai số dự báo vào cuối mỗi tuần để bảng theo dõi chất lượng luôn hiển thị mức không lỗi",
            "Giữ nguyên bộ trọng số và mức dự báo cũ suốt ba năm liên tục mà không cần đối chiếu với sản lượng thực tế",
            "Tự động nâng trần sai số cho phép của Co.opmart từ 12% lên 50% mỗi khi thấy mô hình dự báo lệch quá cao"
        ],
        "exp_correct": "Đúng. Vì giám sát chỉ số MAPE trượt định kỳ đối chiếu ngưỡng SLA 12% giúp phát hiện tức thời khi hành vi tiêu dùng dịch chuyển để tái hiệu chỉnh tham số mô hình.",
        "exp_distractors": [
            "Sai. Vì xóa nhật ký sai số làm mất hoàn toàn khả năng truy vết và giám sát chất lượng hệ thống dự báo.",
            "Sai. Vì hành vi mua sắm bán lẻ luôn biến đổi theo kinh tế và mùa vụ, đóng băng tham số 3 năm chắc chắn làm suy thoái độ chính xác.",
            "Sai. Vì tự ý nới lỏng chuẩn chất lượng để che giấu lỗi mô hình sẽ dẫn đến quyết định tồn kho kém hiệu quả."
        ]
    },
    {
        "stem": "Để giải quyết triệt để bài toán dữ liệu bán hàng bị che khuất nhu cầu thực trong những ngày quầy thịt mát Co.opmart hết hàng từ 16 giờ chiều (`Stockout_Occurred = 1`), giải pháp kỹ thuật nào nên được thiết kế cho AI Agent trước khi huấn luyện dự báo?",
        "correct": "Dựa trên tốc độ bán theo giờ trước lúc hết kệ và tỷ trọng khung giờ chiều tối lịch sử để ước lượng cầu thực bị khuyết",
        "distractors": [
            "Gán cứng nhu cầu thực tế của mọi ngày có đứt hàng bằng đúng không kilôgam để phạt siêu thị đặt thiếu hàng",
            "Lấy sản lượng của mặt hàng nước giặt hóa mỹ phẩm cộng bù vào cột sản lượng tiêu thụ của quầy thịt mát",
            "Giữ nguyên con số đã bán bị chặn trần và giả định rằng sau mười sáu giờ chiều không có khách nào muốn mua thịt"
        ],
        "exp_correct": "Đúng. Vì khôi phục nhu cầu không bị ràng buộc (Unconstrained Demand Imputation) theo nhịp độ bán từng khung giờ giúp tái tạo sát thực tế `Actual_Demand_Kg` để mô hình không bị dự báo thấp.",
        "exp_distractors": [
            "Sai. Vì ngày đứt hàng là ngày sức mua cao vượt lượng nhập, gán bằng 0 kilôgam làm đảo ngược hoàn toàn tín hiệu dữ liệu.",
            "Sai. Vì ghép số liệu ngành hóa mỹ phẩm sang thực phẩm tươi sống làm nhiễm bẩn nghiêm trọng bản chất chuỗi thời gian.",
            "Sai. Vì khung giờ tan tầm sau 16 giờ là cao điểm đi chợ chiều tại Co.opmart, bỏ qua cầu khung giờ này chắc chắn gây thiếu hàng lặp lại."
        ]
    },
    {
        "stem": "Tại Co.opmart, nhiều mặt hàng bánh tươi và thực phẩm sơ chế hiện áp dụng một mức giảm giá xả hàng cố định lúc 20 giờ tối nhưng vẫn còn tồn hủy đáng kể lúc đóng cửa 22 giờ. Làm thế nào để thiết kế kỹ năng hỗ trợ định giá xả hàng thông minh nhằm tối ưu bài toán người bán báo (Newsvendor)?",
        "correct": "Phân tích tốc độ tiêu thụ tồn quầy lúc 18 giờ để đề xuất mức giảm giá linh hoạt theo bậc nhằm nâng giá trị thu hồi ròng",
        "distractors": [
            "Giữ nguyên giá bán niêm yết cao đến đúng phút đóng cửa rồi đem tiêu hủy toàn bộ lượng hàng còn tồn trên kệ",
            "Giảm giá đồng loạt bảy mươi phần trăm ngay từ bảy giờ sáng cho tất cả các lô hàng vừa mới nhập về siêu thị",
            "Ngừng ghi nhận cột giá trị thu hồi thanh lý trong từ điển dữ liệu để báo cáo không hiển thị khoản chênh lệch giá"
        ],
        "exp_correct": "Đúng. Vì kích hoạt xả hàng linh hoạt theo tồn kho thực tế từ khung giờ tối giúp bán hết lượng dư với mức thu hồi `Salvage_Value` bình quân cao hơn hủy bỏ, qua đó giảm chi phí ế thừa `Co`.",
        "exp_distractors": [
            "Sai. Vì giữ nguyên giá đến lúc đóng cửa rồi hủy trắng làm giá trị thu hồi bằng 0, tối đa hóa khoản lỗ vốn `Co = C`.",
            "Sai. Vì xả giá 70% ngay từ đầu ca sáng khi hàng còn tươi mới sẽ xóa sạch biên lợi nhuận gộp của toàn bộ sản lượng bán chính giá.",
            "Sai. Vì che giấu thông tin trên sổ sách không làm giảm thiệt hại vật chất thực tế của hàng hóa hư hỏng."
        ]
    },
    {
        "stem": "Trước khi AI Agent tự động xuất bản tệp báo cáo `coopmart_predictive_inventory_report.md` bàn giao cho Ban Giám đốc Thu mua, danh sách kiểm tra đối soát toàn vẹn số học (Data Sanity Check) nào cần được lập trình thành chốt chặn bắt buộc?",
        "correct": "Xác thực tổng dòng dữ liệu khớp 100%, không có giá trị rỗng hay đặt hàng âm và mọi chỉ số đều tính bằng công cụ cô lập",
        "distractors": [
            "Chỉ kiểm tra số lượng từ vựng trong phần mở đầu báo cáo dài trên hai nghìn từ mà không cần đối soát bảng số",
            "Tự động làm tròn mọi tỷ lệ sai số phần trăm xuống mức không để báo cáo trông thuyết phục hơn trước lãnh đạo",
            "Xóa bỏ toàn bộ tệp kịch bản tính toán và nhật ký thực thi ngay sau khi xuất xong tệp văn bản báo cáo cuối"
        ],
        "exp_correct": "Đúng. Vì chốt chặn kiểm chứng toàn vẹn (Sanity Check) bắt buộc đảm bảo cân bằng số dòng, không chứa `NaN`/`Null` hay sản lượng âm vô lý, và 100% số liệu trích xuất từ môi trường tính toán cô lập (Python Sandbox).",
        "exp_distractors": [
            "Sai. Vì độ dài văn bản không đảm bảo tính chính xác của số liệu dự báo và lượng đặt hàng tối ưu.",
            "Sai. Vì sửa khống chỉ số sai số về 0 là vi phạm nghiêm trọng đạo đức phân tích dữ liệu và đánh lừa lãnh đạo.",
            "Sai. Vì nhật ký thực thi (`Execution Trace`) và kịch bản trong môi trường cô lập (Sandbox) là bằng chứng kiểm toán bắt buộc phải lưu giữ và bàn giao."
        ]
    },
    {
        "stem": "Để thuyết phục Ban Tổng Giám đốc Saigon Co.op nhân rộng hệ thống AI Agent dự báo nhu cầu (Predictive Analytics Agent) từ 5 siêu thị thí điểm ra toàn chuỗi 130 siêu thị Co.opmart, thiết kế thử nghiệm đánh giá hiệu quả kinh tế nào mang tính khách quan và thuyết phục cao nhất?",
        "correct": "Thử nghiệm đối chứng song song giữa nhóm siêu thị dùng AI Agent và nhóm siêu thị tương đồng đặt hàng theo cách cũ",
        "distractors": [
            "So sánh doanh thu tuần lễ Tết của siêu thị thí điểm với doanh thu tuần mưa bão của các siêu thị còn lại",
            "Lấy ý kiến cảm nhận chủ quan của nhóm lập trình viên xây dựng hệ thống thay cho số liệu lãi ròng thực tế",
            "Chỉ đo đạc tốc độ xuất tệp văn bản trên máy tính mà bỏ qua tỷ lệ giảm hủy hàng và mức độ sẵn có quầy kệ"
        ],
        "exp_correct": "Đúng. Vì thiết kế đối chứng thực nghiệm (A/B Pilot Testing) giữa hai nhóm siêu thị tương đồng trong cùng khung thời gian giúp cô lập yếu tố mùa vụ và đo chính xác mức tăng lợi nhuận ròng `Net_Daily_Profit`.",
        "exp_distractors": [
            "Sai. Vì so sánh hai giai đoạn thời tiết và mùa vụ hoàn toàn khác biệt tạo ra thiên lệch lớn, không phản ánh hiệu quả thực của Agent.",
            "Sai. Vì quyết định đầu tư nhân rộng cấp tập đoàn đòi hỏi bằng chứng tài chính định lượng độc lập chứ không dựa vào tự đánh giá chủ quan.",
            "Sai. Vì tốc độ xuất tệp nhanh nhưng nếu dự báo sai gây hủy hàng hoặc trống kệ thì hệ thống vẫn thất bại về mặt kinh doanh."
        ]
    },
]

if __name__ == "__main__":
    save_exit_quiz_14col(OUT_PATH, QUESTIONS_S11, seed=111)

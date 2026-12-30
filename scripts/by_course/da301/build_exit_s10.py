# -*- coding: utf-8 -*-
"""
build_exit_s10.py
Biên soạn mới hoàn toàn 45 câu hỏi Exit Quiz Session 10 - Tư duy xây dựng Predictive & Decision Support Agent
Doanh nghiệp xuyên suốt: Công ty Cổ phần Dịch vụ Thương mại Tổng hợp WinCommerce (WinMart / WinMart+ / MEATDeli)
Chuẩn 14 cột phẳng trên Exit quiz template.xlsx, seed=110.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da301"))
from da301_quiz_helper import save_exit_quiz_14col

OUT_PATH = (
    str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 10 - Tư duy xây dựng Predictive & Decision Support Agent/Quiz/DA301_S10_Exit_Quiz.xlsx")
)

QUESTIONS_S10 = [
    # ==================== CÂU 1 - 18: VẬN DỤNG (difficulty = 10) ====================
    {
        "stem": "Tại chuỗi cửa hàng WinMart+, mặt hàng đường kính trắng có lượng bán trong 3 tuần gần nhất lần lượt là Tuần 1: `200` gói, Tuần 2: `220` gói, và Tuần 3 (gần nhất): `250` gói. Khi AI Agent áp dụng công thức Trung bình trượt có trọng số `WMA` với bộ trọng số ưu tiên kỳ gần nhất là `0,5` (Tuần 3), `0,3` (Tuần 2) và `0,2` (Tuần 1), sản lượng dự báo cho Tuần 4 bằng bao nhiêu?",
        "correct": "Dự báo đạt 231 gói nhờ nhân đúng trọng số giảm dần từ tuần gần nhất lùi về trước",
        "distractors": [
            "Dự báo đạt 223,3 gói do cộng trung bình cộng giản đơn ba tuần chia đều cho ba",
            "Dự báo đạt 216 gói do gán nhầm trọng số lớn nhất 0,5 cho tuần xa nhất trong quá khứ",
            "Dự báo đạt 250 gói do lấy nguyên giá trị thực tế của tuần thứ ba làm số dự báo mới",
        ],
        "exp_correct": "Đúng. Vì theo công thức WMA: `F_4 = 0,5 * 250 + 0,3 * 220 + 0,2 * 200 = 125 + 66 + 40 = 231` gói.",
        "exp_distractors": [
            "Sai. Vì `223,3` gói là kết quả của trung bình trượt giản đơn `SMA = (200 + 220 + 250) / 3`, bỏ qua trọng số ưu tiên.",
            "Sai. Vì `0,5 * 200 + 0,3 * 220 + 0,2 * 250 = 216` gói là lỗi đảo ngược thứ tự trọng số cho kỳ cũ nhất.",
            "Sai. Vì lấy nguyên `250` gói của tuần liền trước là phương pháp dự báo ngây thơ chứ không phải WMA 3 kỳ.",
        ],
    },
    {
        "stem": "Tại cụm siêu thị WinMart Cầu Giấy, doanh số nước giải khát trung bình một ngày trong suốt 60 ngày qua là `12.000` chai/ngày; riêng trung bình các ngày Chủ Nhật đạt `18.600` chai/ngày. Khi AI Agent tính Chỉ số mùa vụ theo ngày trong tuần (`Seasonal Index`) cho ngày Chủ Nhật, giá trị nào sau đây là chính xác?",
        "correct": "Chỉ số mùa vụ ngày Chủ Nhật bằng 1,55 phản ánh sức mua cao hơn 55% mức trung bình tuần",
        "distractors": [
            "Chỉ số mùa vụ ngày Chủ Nhật bằng 0,65 phản ánh sức mua thấp hơn mức trung bình các ngày",
            "Chỉ số mùa vụ ngày Chủ Nhật bằng 6.600 do lấy hiệu số chai bán ra trừ đi mức nền chung",
            "Chỉ số mùa vụ ngày Chủ Nhật bằng 2,55 do cộng thêm một đơn vị gốc vào tỷ lệ tăng trưởng",
        ],
        "exp_correct": "Đúng. Vì chỉ số mùa vụ `SI_CN = Doanh_so_TB_Chu_Nhat / Doanh_so_TB_chung = 18.600 / 12.000 = 1,55` (cao gấp 1,55 lần ngày bình quân).",
        "exp_distractors": [
            "Sai. Vì `0,65` là phép chia ngược `12.000 / 18.600`, làm đảo lộn đỉnh mua sắm cuối tuần thành đáy tiêu thụ.",
            "Sai. Vì chỉ số mùa vụ trong mô hình nhân tính là hệ số tỷ lệ không thứ nguyên chứ không phải phép trừ tuyệt đối.",
            "Sai. Vì tỷ số `18.600 / 12.000` đã bao gồm phần gốc 1,00 cộng mức tăng 0,55 thành 1,55, cộng thêm 1 thành 2,55 là tính trùng.",
        ],
    },
    {
        "stem": "Giám đốc Ngành hàng Sữa tại WinCommerce muốn lượng hóa xem nếu áp dụng mức giảm giá khuyến mãi `10%` kết hợp trưng bày đầu kệ vào tuần lễ hội thì sản lượng tiêu thụ sẽ tăng thêm bao nhiêu thùng để đặt hàng nhà cung cấp. AI Agent nên lựa chọn kỹ thuật dự báo nền tảng nào?",
        "correct": "Sử dụng mô hình hồi quy tuyến tính đa biến đưa tỷ lệ giảm giá và cờ tuần lễ làm biến giải thích",
        "distractors": [
            "Chỉ sử dụng trung bình trượt giản đơn lấy bình quân ba tuần thường không có khuyến mãi trước đó",
            "Chỉ sử dụng phương pháp dự báo cơ sở lấy nguyên doanh số ngày hôm qua áp cho ngày khuyến mãi",
            "Sử dụng biểu đồ hộp một biến để cắt bỏ toàn bộ các tuần từng chạy khuyến mãi khỏi tập dữ liệu",
        ],
        "exp_correct": "Đúng. Vì hồi quy tuyến tính đa biến (`Y = b0 + b1*Discount + b2*Holiday + e`) cho phép tách bạch và lượng hóa hệ số co giãn của từng biến quyết định chủ động lên nhu cầu.",
        "exp_distractors": [
            "Sai. Vì trung bình trượt thuần túy chỉ nhìn quá khứ của chính chuỗi sản lượng, hoàn toàn mù trước thông tin giảm giá 10% sắp chạy.",
            "Sai. Vì lấy doanh số ngày thường áp cho ngày khuyến mãi lớn sẽ gây dự báo thiếu nghiêm trọng và cháy hàng trên kệ.",
            "Sai. Vì xóa hết lịch sử các đợt khuyến mãi cũ khiến AI Agent mất sạch dữ liệu để học mức độ phản ứng của người mua với giá.",
        ],
    },
    {
        "stem": "Khi đánh giá mô hình dự báo nhu cầu rau xanh tại một siêu thị WinMart trong 4 ngày kiểm thử, chênh lệch tuyệt đối `|Thực tế - Dự báo|` của 4 ngày lần lượt là `12`, `18`, `10` và `20` bó rau. Giá trị Sai số tuyệt đối trung bình `MAE` do công cụ tính toán của AI Agent xuất ra là bao nhiêu?",
        "correct": "Đạt mức 15 bó rau mỗi ngày nhờ lấy trung bình cộng độ lệch tuyệt đối của cả bốn ngày",
        "distractors": [
            "Đạt mức 60 bó rau mỗi ngày do cộng tổng độ lệch bốn ngày mà quên chia cho số kỳ quan sát",
            "Đạt mức 15,5 bó rau mỗi ngày do lấy căn bậc hai của trung bình tổng bình phương các sai số",
            "Đạt mức 0 bó rau mỗi ngày do các sai số âm và sai số dương tự động triệt tiêu lẫn nhau",
        ],
        "exp_correct": "Đúng. Vì theo công thức chuẩn: `MAE = (12 + 18 + 10 + 20) / 4 = 60 / 4 = 15` bó rau/ngày, giữ cùng đơn vị tính với sản lượng gốc.",
        "exp_distractors": [
            "Sai. Vì `60` là tổng sai số tuyệt đối tích lũy 4 ngày (`SAE`), chưa chia cho `n = 4` để ra mức trung bình ngày.",
            "Sai. Vì `sqrt((144 + 324 + 100 + 400)/4) = 15,56` là công thức của chỉ số `RMSE` chứ không phải `MAE`.",
            "Sai. Vì công thức `MAE` đã lấy giá trị tuyệt đối `|A_t - F_t|` trước khi cộng nên các độ lệch âm dương không thể tự triệt tiêu.",
        ],
    },
    {
        "stem": "Tại kho tổng WinMart miền Bắc, mặt hàng thịt mát MEATDeli có hạn dùng ngắn ghi nhận chi phí thiệt hại khi thiếu 1 kilôgam hàng (`Underage Cost`) là `35.000` đồng (mất lãi gộp), còn chi phí thiệt hại khi dư thừa 1 kilôgam phải xả lỗ cuối ngày (`Overage Cost`) là `20.000` đồng. Theo công thức tỷ lệ phục vụ tối ưu (`Critical Fractile`), ngưỡng phân vị nhu cầu cần đặt hàng là bao nhiêu?",
        "correct": "Đặt hàng ở mức phân vị 63,6% của phân phối nhu cầu do lấy 35.000 chia tổng 55.000 đồng",
        "distractors": [
            "Đặt hàng ở mức phân vị 36,4% của phân phối nhu cầu do lấy 20.000 chia tổng 55.000 đồng",
            "Đặt hàng ở mức phân vị 57,1% của phân phối nhu cầu do lấy 20.000 chia trực tiếp 35.000 đồng",
            "Đặt hàng cứng ở mức phân vị 50,0% trung bình bất kể chênh lệch giữa chi phí thiếu và thừa",
        ],
        "exp_correct": "Đúng. Vì theo lý thuyết tối ưu tồn kho hàng hạn ngắn: `Service Level* = Cu / (Cu + Co) = 35.000 / (35.000 + 20.000) = 35 / 55 = 63,6%`.",
        "exp_distractors": [
            "Sai. Vì `20.000 / 55.000 = 36,4%` đặt nhầm chi phí thừa hàng `Co` lên tử số thay vì chi phí thiếu hàng `Cu`.",
            "Sai. Vì mẫu số chuẩn của công thức phải là tổng `Cu + Co` (55.000 đồng) chứ không phải lấy `Co / Cu`.",
            "Sai. Vì chỉ đặt ở phân vị 50% khi `Cu = Co`; ở đây thiếu hàng thiệt hại nặng hơn thừa hàng nên phải đặt cao hơn mức trung vị.",
        ],
    },
    {
        "stem": "Trong Bước 5 của quy trình dự báo chuỗi thời gian 52 tuần doanh số tại WinCommerce (`wincommerce_seasonal_sales_series.csv`), chuyên viên cấu hình AI Agent thực hiện Kiểm định ngoài mẫu (`Out-of-sample Backtesting`) theo tỷ lệ 80/20. Cách chia tập Huấn luyện và tập Kiểm thử nào sau đây là đúng nguyên tắc chuỗi thời gian?",
        "correct": "Dùng 42 tuần lịch sử đầu tiên theo thứ tự để ước lượng mô hình và kiểm định sai số trên 10 tuần cuối cùng",
        "distractors": [
            "Bốc ngẫu nhiên lộn xộn 10 tuần bất kỳ ở giữa năm làm tập kiểm thử và dùng các tuần tương lai dự báo quá khứ",
            "Ước lượng tham số mô hình trên cả 52 tuần rồi chấm điểm sai số ngay trên chính 52 tuần đó để báo cáo",
            "Dùng 10 tuần xa nhất ở đầu năm làm tập kiểm thử và dùng 42 tuần gần đây nhất làm tập huấn luyện gốc",
        ],
        "exp_correct": "Đúng. Vì dữ liệu chuỗi thời gian có tính nhân quả theo chiều thuận lịch sử: bắt buộc huấn luyện trên đoạn quá khứ liền mạch trước (`Train`: tuần 1..42) và đo lường năng lực dự báo trên đoạn tương lai liền sau (`Test`: tuần 43..52).",
        "exp_distractors": [
            "Sai. Vì bốc ngẫu nhiên xáo trộn thời gian gây rò rỉ dữ liệu tương lai (`Data Leakage`), làm mô hình biết trước xu hướng kỳ sau.",
            "Sai. Vì đánh giá ngay trên tập huấn luyện (`In-sample`) che giấu hiện tượng quá khớp (`Overfitting`), không phản ánh sai số thực tế.",
            "Sai. Vì kiểm thử trên 10 tuần cũ nhất đầu năm không đánh giá được độ chính xác của mô hình trong bối cảnh thị trường hiện tại.",
        ],
    },
    {
        "stem": "Khi nghiệm thu một mô hình dự báo AI Agent phức tạp cho ngành hàng đồ uống tại WinCommerce, kết quả kiểm định ngoài mẫu cho thấy mô hình mới đạt `MAPE = 14,5%`, trong khi phương pháp dự báo cơ sở ngây thơ (`Seasonal Naive`: lấy đúng sản lượng cùng thứ tuần trước) đạt `MAPE = 11,2%`. Theo Quy tắc đối chiếu chuẩn cơ sở, quyết định nào là đúng đắn?",
        "correct": "Bác bỏ chưa đưa mô hình phức tạp vào vận hành vì có sai số cao hơn cả phương pháp cơ sở ngây thơ",
        "distractors": [
            "Phê duyệt triển khai ngay mô hình mới vì thuật toán càng nhiều tham số thì mặc nhiên càng hiện đại hơn",
            "Cộng trung bình hai mức sai số thành 12,85% rồi tuyên bố mô hình mới đã hoàn thành xuất sắc mục tiêu",
            "Xóa bỏ kết quả của mô hình cơ sở ngây thơ khỏi báo cáo nghiệm thu để lãnh đạo duyệt mô hình phức tạp",
        ],
        "exp_correct": "Đúng. Vì quy tắc `Naive Baseline Comparison` quy định mọi mô hình dự báo bắt buộc phải thắng (có `MAE/MAPE` thấp hơn rõ rệt) so với chuẩn cơ sở đơn giản; thua chuẩn cơ sở chứng tỏ mô hình đang khớp sai quy luật.",
        "exp_distractors": [
            "Sai. Vì trong kinh doanh thực chiến, giá trị nằm ở độ chính xác dự báo ngoài mẫu chứ không nằm ở độ phức tạp của thuật toán.",
            "Sai. Vì chuẩn cơ sở dùng làm mốc đối chứng độc lập để sàng lọc mô hình chứ không phải để cộng trung bình làm đẹp số.",
            "Sai. Vì che giấu mốc đối chứng cơ sở là vi phạm tính minh bạch khoa học và gây thiệt hại tồn kho khi vận hành thật.",
        ],
    },
    {
        "stem": "Trong kế hoạch nhập hàng Tết Nguyên đán trị giá 120 tỷ đồng cho 350 cửa hàng WinMart+ miền Trung, AI Agent xây dựng bộ 3 kịch bản kinh doanh chuẩn: Kịch bản Cơ sở (xác suất `50%`, lãi gộp `30` tỷ), Kịch bản Khả quan (xác suất `25%`, lãi gộp `40` tỷ) và Kịch bản Thận trọng (xác suất `25%`, lãi gộp `20` tỷ). Giá trị lợi nhuận gộp kỳ vọng theo xác suất (`EMV`) bằng bao nhiêu?",
        "correct": "Đạt 30,0 tỷ đồng nhờ tính tổng tích số lợi nhuận từng kịch bản nhân với xác suất tương ứng",
        "distractors": [
            "Đạt 90,0 tỷ đồng do cộng gộp trực tiếp lợi nhuận của cả ba kịch bản độc lập lại với nhau",
            "Đạt 40,0 tỷ đồng vì doanh nghiệp luôn lấy kịch bản khả quan cao nhất làm giá trị kỳ vọng",
            "Đạt 22,5 tỷ đồng do chỉ nhân xác suất cho hai kịch bản đầu mà bỏ sót kịch bản thận trọng",
        ],
        "exp_correct": "Đúng. Vì Giá trị tiền tệ kỳ vọng `EMV = 0,50 * 30 + 0,25 * 40 + 0,25 * 20 = 15 + 10 + 5 = 30,0` tỷ đồng.",
        "exp_distractors": [
            "Sai. Vì ba kịch bản là ba trạng thái tương lai loại trừ lẫn nhau (tổng xác suất = 100%), không bao giờ xảy ra đồng thời để cộng dồn 90 tỷ.",
            "Sai. Vì chọn cứng kịch bản cao nhất 40 tỷ bỏ qua 75% khả năng xảy ra của hai kịch bản còn lại, gây rủi ro tài chính lớn.",
            "Sai. Vì `0,50 * 30 + 0,25 * 40 = 25` tỷ (hoặc tính thiếu nhánh thận trọng) làm hụt mất phần đóng góp của đầy đủ không gian xác suất.",
        ],
    },
    {
        "stem": "Khi mô phỏng Kịch bản Khả quan dịp Tết tại Trung tâm Phân phối WinCommerce Đà Nẵng, AI Agent dự báo nhu cầu bánh kẹo tăng +25% lên mức `11.200` thùng, nhưng bước Kiểm định biên giới hạn vận hành (`Capacity Constraint Validation`) phát hiện kho khô chỉ chứa tối đa `10.000` thùng. Hành động hỗ trợ ra quyết định nào là chuẩn xác nhất?",
        "correct": "Cảnh báo vượt trần sức chứa kho 1.200 thùng và đề xuất nhập phân kỳ nhiều đợt hoặc thuê kho đệm ngắn hạn",
        "distractors": [
            "Bỏ qua giới hạn diện tích kho bãi để phát lệnh giao dồn cả 11.200 thùng về kho trong cùng một buổi sáng",
            "Hạ dự báo nhu cầu thị trường của khách hàng xuống để giả vờ sức mua không tăng nhằm khỏi phải điều phối kho",
            "Hủy bỏ toàn bộ kế hoạch kinh doanh hàng Tết tại miền Trung vì dự báo vượt quá sức chứa một lần nhập kho",
        ],
        "exp_correct": "Đúng. Vì mục tiêu của `Boundary & Capacity Validation` là đối chiếu dự báo nhu cầu với giới hạn vật lý thực tế (kho bãi, vốn lưu động) để thiết kế phương án giao hàng cuốn chiếu (`Staggered Delivery`) khả thi.",
        "exp_distractors": [
            "Sai. Vì ép giao 11.200 thùng vào kho chỉ chứa được 10.000 thùng sẽ gây ứ đọng ngoài bãi, hư hỏng hàng hóa thực phẩm.",
            "Sai. Vì sửa bóp méo con số dự báo nhu cầu khách hàng để khớp sức chứa kho làm mất thông tin cơ hội doanh thu thực.",
            "Sai. Vì vượt sức chứa lưu trữ một thời điểm hoàn toàn giải quyết được bằng chia nhỏ đợt giao hàng từ nhà cung cấp.",
        ],
    },
    {
        "stem": "Theo chuẩn mực đo lường sai số dự báo được thiết lập tại WinCommerce trong bài thực hành, tại sao ban điều hành sử dụng chỉ số `MAPE` (với ngưỡng yêu cầu `MAPE <= 10%` cho hàng thiết yếu) khi cần so sánh hiệu quả dự báo giữa ngành hàng Gạo (sản lượng hàng trăm tấn) và ngành hàng Gia vị cao cấp (sản lượng vài trăm lọ)?",
        "correct": "Vì `MAPE` quy đổi sai số về tỷ lệ phần trăm không phụ thuộc đơn vị và quy mô sản lượng lớn nhỏ giữa các ngành",
        "distractors": [
            "Vì `MAPE` luôn luôn giữ nguyên đơn vị đo kilôgam và số lượng lọ giống hệt như chỉ số tuyệt đối `MAE`",
            "Vì `MAPE` là chỉ số duy nhất tính toán được bình thường ngay cả khi sản lượng bán thực tế trong kỳ bằng không",
            "Vì `MAPE` tự động triệt tiêu mọi sai số lớn ở các tuần lễ Tết giúp kết quả báo cáo luôn đẹp hơn thực tế",
        ],
        "exp_correct": "Đúng. Vì `MAE` của Gạo tính bằng hàng chục tấn còn `MAE` của Gia vị tính bằng vài chục lọ không thể so trực tiếp; `MAPE` chuẩn hóa theo `%` trên thực tế giúp so sánh công bằng chất lượng dự báo đa ngành hàng.",
        "exp_distractors": [
            "Sai. Vì `MAPE` mang đơn vị phần trăm (`%`), còn giữ nguyên đơn vị gốc của sản phẩm là đặc trưng của `MAE` và `RMSE`.",
            "Sai. Vì công thức `MAPE` chia cho `Actual_t` ở mẫu số nên hoàn toàn không xác định (lỗi chia cho 0) khi `Actual_t = 0`.",
            "Sai. Vì `MAPE` vẫn tính đầy đủ độ lệch phần trăm tuyệt đối ở mọi kỳ chứ không tự xóa sai số dịp lễ Tết.",
        ],
    },
    {
        "stem": "Tại một cửa hàng WinMart, trong tuần thứ 12 miền Trung xảy ra bão lớn khiến cửa hàng phải đóng cửa an toàn mất 3 ngày, làm sản lượng bán tuần đó sụt đột ngột xuống còn 30% mức bình thường. Ở Bước 2 (Chuẩn bị chuỗi thời gian) trước khi huấn luyện mô hình dự báo cho các tuần bình thường sắp tới, AI Agent nên xử lý điểm dữ liệu tuần bão lũ này như thế nào?",
        "correct": "Gắn cờ sự kiện bất khả kháng và điều chỉnh làm mượt về mức nội suy chuẩn để không làm lệch đường xu hướng nền",
        "distractors": [
            "Giữ nguyên điểm sụt giảm 70% coi như chu kỳ lặp lại hàng tháng để cắt giảm lượng đặt hàng của tháng sau",
            "Xóa hẳn mốc thời gian tuần thứ 12 rồi dồn tuần 13 nối liền vào tuần 11 làm lệch toàn bộ chu kỳ mùa vụ",
            "Nhân ba sản lượng của tất cả 51 tuần bình thường còn lại để bù đắp cho ba ngày nghỉ bão của tuần thứ 12",
        ],
        "exp_correct": "Đúng. Vì đóng cửa do bão là cú sốc ngoại sinh không lặp lại theo chu kỳ thường xuyên; nếu không gắn nhãn ngoại lai và điều chỉnh (`Outlier Adjustment / Imputation`), mô hình sẽ kéo tụt sai lệch mức nền dự báo.",
        "exp_distractors": [
            "Sai. Vì coi bão lũ bất thường là quy luật định kỳ sẽ khiến cửa hàng đặt thiếu hàng trầm trọng vào các tuần nắng ráo kế tiếp.",
            "Sai. Vì xóa mất 1 tuần làm đứt gãy khoảng cách đều đặn của trục thời gian (`Time Index Gap`), làm sai lệch chu kỳ tuần/tháng.",
            "Sai. Vì nhân ba toàn bộ lịch sử 51 tuần bình thường sẽ làm phình khống nhu cầu dự báo gấp ba lần thực tế.",
        ],
    },
    {
        "stem": "Khi thiết lập Bước 1 của quy trình dự báo nhu cầu tại WinCommerce cho mục tiêu: 'Lên đơn đặt hàng rau ăn lá tươi sống hàng ngày từ nông trại WinEco về từng siêu thị WinMart tại Hà Nội', cặp thông số Tầm nhìn dự báo (`Forecast Horizon`) và Độ chi tiết (`Granularity`) nào phù hợp nhất?",
        "correct": "Tầm nhìn dự báo ngắn hạn từng ngày trong 7 ngày tới ở độ chi tiết theo từng mã SKU tại từng siêu thị",
        "distractors": [
            "Tầm nhìn dự báo dài hạn 5 năm tới ở độ chi tiết gộp chung một con số tổng doanh thu toàn Tập đoàn Masan",
            "Tầm nhìn dự báo theo từng quý tài chính ở độ chi tiết bình quân chung cho cả khu vực Đông Nam Á",
            "Không cần xác định khung thời gian và độ chi tiết vì một con số dự báo duy nhất dùng được cho mọi quyết định",
        ],
        "exp_correct": "Đúng. Vì rau ăn lá có hạn dùng chỉ 1-2 ngày và sức mua khác nhau ở từng khu dân cư nên quyết định đặt hàng vận hành đòi hỏi độ chi tiết cao nhất (`SKU x Store x Day`) với tầm nhìn ngắn 7 ngày.",
        "exp_distractors": [
            "Sai. Vì tổng doanh thu 5 năm cấp tập đoàn phục vụ chiến lược đầu tư dài hạn, hoàn toàn không thể dùng để đặt bao nhiêu bó rau sáng mai cho từng điểm bán.",
            "Sai. Vì dự báo theo quý cấp vùng quá thô, không phản ánh được biến động mua sắm thứ Bảy - Chủ Nhật của mặt hàng tươi sống.",
            "Sai. Vì mỗi quyết định quản trị (đặt hàng tươi sống, xếp ca nhân viên, lập ngân sách năm) bắt buộc gắn với một cặp `Horizon & Granularity` riêng.",
        ],
    },
    {
        "stem": "Đối với chuỗi doanh số bán lẻ của WinCommerce có đặc trưng: khi quy mô tổng doanh thu hệ thống mở rộng gấp đôi qua các năm thì biên độ tăng vọt của dịp Tết Nguyên đán cũng phình to gấp đôi tương ứng theo tỷ lệ phần trăm (ví dụ luôn cao hơn tháng thường 40%). Khi phân rã chuỗi thời gian ở Bước 3, AI Agent nên chọn dạng mô hình kết hợp nào?",
        "correct": "Áp dụng mô hình phân rã nhân tính lấy Xu hướng nhân với Chỉ số mùa vụ và Thành phần nhiễu",
        "distractors": [
            "Áp dụng mô hình cố định biên độ mùa vụ bằng một số tiền hằng định không đổi suốt mười năm",
            "Loại bỏ hoàn toàn thành phần Xu hướng và Tính mùa vụ để chỉ giữ lại phần nhiễu ngẫu nhiên",
            "Áp dụng phép chia lấy thành phần nhiễu ngẫu nhiên chia ngược cho bình phương của xu hướng",
        ],
        "exp_correct": "Đúng. Vì khi biên độ dao động mùa vụ tỷ lệ thuận với mức nền xu hướng (`Seasonal amplitude scales with Trend`), mô hình nhân tính (`Y_t = T_t * S_t * I_t`) phản ánh chính xác bản chất tăng trưởng bán lẻ.",
        "exp_distractors": [
            "Sai. Vì mô hình cộng tính (`Y_t = T + S + I` với biên độ `S` cố định bằng tiền) sẽ dự báo thiếu hụt đỉnh Tết khi quy mô chuỗi đã tăng gấp đôi.",
            "Sai. Vì bỏ đi `Trend` và `Seasonality` là vứt bỏ toàn bộ tín hiệu quy luật có thể dự báo được của chuỗi dữ liệu.",
            "Sai. Vì công thức lấy nhiễu chia bình phương xu hướng không có cơ sở toán học trong lý thuyết phân rã chuỗi thời gian.",
        ],
    },
    {
        "stem": "Sau khi tính được mức nền xu hướng tiêu thụ sữa tươi tuần tới tại một cụm WinMart là `10.000` lốc/ngày, biết chỉ số mùa vụ của ngày thứ Bảy là `SI_T7 = 1,40` và thứ Bảy tuần tới có thêm chương trình giảm giá giúp sản lượng tăng thêm `+15%` trên mức chuẩn ngày thứ Bảy, tổng nhu cầu dự báo cho ngày thứ Bảy đó bằng bao nhiêu?",
        "correct": "Đạt 16.100 lốc nhờ kết hợp mức nền 10.000 nhân hệ số mùa vụ 1,40 rồi nhân tiếp hệ số kích cầu 1,15",
        "distractors": [
            "Đạt 15.500 lốc do cộng trực tiếp hai tỷ lệ 40% và 15% thành 55% nhân thẳng vào mức nền 10.000 lốc",
            "Đạt 14.000 lốc do chỉ nhân chỉ số mùa vụ cuối tuần mà bỏ quên tác động tăng thêm của khuyến mãi",
            "Đạt 11.500 lốc do chỉ tính phần tăng trưởng khuyến mãi 15% mà bỏ quên hệ số mùa vụ ngày thứ Bảy",
        ],
        "exp_correct": "Đúng. Vì nhu cầu chuẩn ngày thứ Bảy chưa khuyến mãi là `10.000 * 1,40 = 14.000` lốc; chương trình giảm giá kích cầu tăng thêm 15% trên nền thứ Bảy tạo ra `14.000 * 1,15 = 16.100` lốc.",
        "exp_distractors": [
            "Sai. Vì cộng tuyến tính `0,40 + 0,15 = 0,55` bỏ sót phần tương tác cộng hưởng giữa lượng khách đông ngày thứ Bảy với khuyến mãi (`0,40 * 0,15 = 600` lốc).",
            "Sai. Vì dừng ở 14.000 lốc sẽ gây thiếu hụt 2.100 lốc hàng do chưa tính lượng mua tăng thêm từ đợt giảm giá.",
            "Sai. Vì 11.500 lốc thấp hơn cả ngày thứ Bảy bình thường (14.000 lốc), chắc chắn gây cháy hàng ngay từ buổi sáng.",
        ],
    },
    {
        "stem": "Trong Ma trận Hỗ trợ Ra quyết định (`Decision Trade-off Matrix`) so sánh 4 phương án đặt hàng thực phẩm chế biến sẵn tại WinCommerce: Phương án 1 có tổng chi phí rủi ro kỳ vọng (chi phí hủy hàng thừa cộng chi phí mất lãi thiếu hàng) là `48,5` triệu đồng; Phương án 2 là `24,2` triệu; Phương án 3 là `16,8` triệu; Phương án 4 là `52,0` triệu. AI Agent khuyến nghị chọn phương án nào?",
        "correct": "Khuyến nghị chọn Phương án 3 vì đạt điểm cân bằng tối thiểu hóa tổng chi phí rủi ro kỳ vọng ở mức 16,8 triệu",
        "distractors": [
            "Khuyến nghị chọn Phương án 4 đặt mức tối đa để không bao giờ thiếu hàng bất chấp chi phí hủy hàng 52,0 triệu",
            "Khuyến nghị chọn Phương án 1 đặt mức tối thiểu để không bao giờ phải hủy hàng dù mất doanh thu lớn 48,5 triệu",
            "Khuyến nghị chọn Phương án 2 vì mức trung bình cộng luôn luôn tối ưu hơn phân vị phục vụ kinh tế trong mọi ngành",
        ],
        "exp_correct": "Đúng. Vì mục tiêu kinh tế của Ma trận Hỗ trợ Ra quyết định là cực tiểu hóa Tổng chi phí tổn thất kỳ vọng (`Total Expected Opportunity & Spoilage Cost`), tại đó Phương án 3 (`16,8` triệu đồng) đạt hiệu quả lợi nhuận ròng cao nhất.",
        "exp_distractors": [
            "Sai. Vì Phương án 4 triệt tiêu thiếu hàng về 0 nhưng làm chi phí tiêu hủy hàng hết hạn vọt lên 52,0 triệu đồng, bào mòn hết lãi ròng.",
            "Sai. Vì Phương án 1 né được hủy hàng nhưng cháy hàng 35% số ngày làm mất lãi gộp tới 48,5 triệu đồng và mất khách trung thành.",
            "Sai. Vì Phương án 2 tốn 24,2 triệu đồng rủi ro, vẫn cao hơn 7,4 triệu đồng so với điểm tối ưu kinh tế của Phương án 3.",
        ],
    },
    {
        "stem": "Để giúp Ban Điều hành WinCommerce không bị động khi đã ký hợp đồng chuẩn bị hàng Tết từ đầu tháng Chạp nhưng thị trường thực tế bất ngờ chuyển dịch từ Kịch bản Cơ sở sang Kịch bản Khả quan, kỹ năng mô phỏng kịch bản của AI Agent cần thiết lập thêm thành phần vận hành nào?",
        "correct": "Hệ thống chỉ báo cảnh báo sớm từ dữ liệu POS hàng ngày gắn với ngưỡng kích hoạt quyền gọi hàng bổ sung trong 48 giờ",
        "distractors": [
            "Quy định khóa cứng không cho phép thay đổi bất kỳ đơn đặt hàng nào trong suốt sáu mươi ngày trước dịp Tết Nguyên đán",
            "Đợi đến hết rằm tháng Giêng sau Tết mới mở dữ liệu ra tổng kết xem thị trường đã diễn ra theo kịch bản nào",
            "Hủy toàn bộ hợp đồng cơ sở đã ký với các nhà cung cấp chiến lược để ra chợ đầu mối mua gom hàng lẻ từng ngày",
        ],
        "exp_correct": "Đúng. Vì kịch bản chỉ phát huy tác dụng điều hành thực tế khi gắn liền với Chỉ báo chuyển dịch sớm (`Early Warning POS Triggers` - ví dụ doanh số 10 ngày đầu vượt mốc cơ sở +12%) để kích hoạt điều khoản hợp đồng khung linh hoạt kịp thời.",
        "exp_distractors": [
            "Sai. Vì khóa cứng đơn hàng suốt 60 ngày làm tê liệt khả năng thích ứng, biến việc lập 3 kịch bản thành bài tập giấy vô ích.",
            "Sai. Vì đợi qua Tết mới xem lại thì mùa mua sắm cao điểm nhất năm đã kết thúc, không còn cơ hội điều chỉnh lượng hàng.",
            "Sai. Vì hủy hợp đồng chuẩn với nhà cung cấp lớn sẽ làm đứt nguồn hàng chính hãng và mất mức chiết khấu thương mại tốt.",
        ],
    },
    {
        "stem": "Khi kiểm định mô hình dự báo cho hai mặt hàng tại WinMart, mặt hàng Nước mắm và mặt hàng Bia lon có cùng chỉ số `MAE = 40` thùng/tuần. Tuy nhiên, Nước mắm có `RMSE = 44` thùng/tuần trong khi Bia lon có `RMSE = 115` thùng/tuần. Sự chênh lệch lớn giữa `RMSE` và `MAE` ở mặt hàng Bia lon báo hiệu điều gì cho chuyên viên quản trị tồn kho?",
        "correct": "Mô hình dự báo Bia lon xuất hiện một số tuần có sai số lệch đỉnh cực lớn, dễ gây cháy hàng đột biến dịp lễ",
        "distractors": [
            "Mô hình dự báo Bia lon hoạt động ổn định và đồng đều hơn nhiều so với mô hình dự báo của mặt hàng Nước mắm",
            "Kịch bản tính toán bị lỗi công thức vì về mặt toán học chỉ số `RMSE` luôn luôn phải nhỏ hơn chỉ số `MAE`",
            "Mặt hàng Bia lon hoàn toàn không có bất kỳ biến động mùa vụ hay sự kiện thể thao nào trong suốt kỳ kiểm thử",
        ],
        "exp_correct": "Đúng. Vì `RMSE` bình phương các sai số trước khi lấy trung bình nên cực kỳ nhạy với ngoại lai; `RMSE (115)` lớn gấp gần 3 lần `MAE (40)` chứng tỏ Bia lon có những tuần lễ/sự kiện bị dự báo chệch rất xa cần bổ sung biến sự kiện.",
        "exp_distractors": [
            "Sai. Vì mặt hàng ổn định đồng đều phải có `RMSE` xấp xỉ gần `MAE` (như Nước mắm: 44 so với 40) chứ không phải vọt lên 115.",
            "Sai. Vì theo bất đẳng thức trung bình toàn phương (Cauchy-Schwarz), với mọi tập sai số thực ta luôn có `RMSE >= MAE`, không bao giờ `RMSE < MAE`.",
            "Sai. Vì chính những đợt cao điểm đột biến (nắng nóng, bóng đá, lễ hội) chưa được đưa vào mô hình mới tạo ra các cú lệch lớn làm vọt `RMSE`.",
        ],
    },
    {
        "stem": "Tại một cửa hàng WinMart+ mới mở, dòng sản phẩm bánh trung thu cao cấp có những ngày đầu mùa chưa phát sinh giao dịch nào (`Actual_t = 0` hộp), trong khi mô hình dự báo `Forecast_t = 2` hộp. Nếu AI Agent gọi hàm tính thẳng công thức `MAPE` tiêu chuẩn trên chuỗi ngày này, sự cố toán học nào xảy ra?",
        "correct": "Phép tính bị lỗi không xác định hoặc trả về vô cực do mẫu số giá trị thực tế trong công thức `MAPE` bằng không",
        "distractors": [
            "Công thức `MAPE` tự động trả về mức sai số bằng không phần trăm tuyệt đối cho tất cả những ngày không bán được hàng",
            "Công thức `MAPE` tự động chuyển đổi sang đơn vị tính hộp giống hệt như chỉ số sai số tuyệt đối trung bình `MAE`",
            "Giá trị dự báo 2 hộp tự động được nhân đôi thành 4 hộp để tránh việc thực hiện phép chia phân số trong kịch bản",
        ],
        "exp_correct": "Đúng. Vì công thức `MAPE` chứa phân số `|A_t - F_t| / A_t`; với hàng bán ngắt quãng (`Intermittent Demand`) có ngày `A_t = 0`, phép chia cho `0` gây lỗi `ZeroDivisionError / Inf`, bắt buộc chuyển sang dùng `MAE`, `RMSE` hoặc `WMAPE`.",
        "exp_distractors": [
            "Sai. Vì dự báo 2 hộp mà thực tế bán 0 hộp là có sai số lệch 2 hộp chứ không phải sai số 0%, và mẫu số bằng 0 không thể tính ra 0%.",
            "Sai. Vì công thức `MAPE` không tự biến đổi bản chất toán học sang đơn vị hộp của `MAE`.",
            "Sai. Vì nhân đôi tử số `Forecast_t` vẫn giữ nguyên mẫu số `Actual_t = 0`, lỗi chia cho không vẫn xảy ra như cũ.",
        ],
    },

    # ==================== CÂU 19 - 33: PHÂN TÍCH (difficulty = 11) ====================
    {
        "stem": "Khi đào tạo mô hình dự báo nhu cầu Sữa tươi tiệt trùng tại WinMart, AI Agent đọc thẳng cột `actual_sales_volume` từ lịch sử máy tính tiền POS mà không đối chiếu bảng tồn kho. Thực tế trong tháng 8 có 6 ngày cuối tuần siêu thị chỉ còn `80` thùng trong kho và bán sạch hết `80` thùng từ 15:00 chiều (hàng trăm khách hỏi mua buổi tối không có hàng). Nếu dùng thẳng số `80` thùng này làm 'nhu cầu thực' để dự báo tháng 9, bẫy phân tích nào xảy ra?",
        "correct": "Nhầm lẫn doanh số bị chặn trần tồn kho với nhu cầu thực không bị chặn, khiến mô hình dự báo thiếu lặp đi lặp lại",
        "distractors": [
            "Làm thổi phồng dự báo nhu cầu tháng 9 lên gấp ba lần khiến siêu thị bị tồn đọng hàng quá hạn phải tiêu hủy",
            "Giúp mô hình tự động tính chính xác số lượng khách hàng đã quay về tay không vào buổi tối mà không cần dữ liệu OOS",
            "Biến chuỗi dữ liệu sản lượng từ phân phối lệch trái chuyển thành phân phối chuẩn hoàn hảo không còn sai số",
        ],
        "exp_correct": "Đúng. Vì đây là bẫy dữ liệu bị kiểm duyệt/chặn ngọn do đứt hàng (`Censored Demand due to Stockout`): POS chỉ ghi nhận lượng bán được (`80` thùng) chứ không ghi nhu cầu thực (`Unconstrained Demand`, ví dụ `130` thùng), làm vòng lặp thiếu hàng tái diễn mãi.",
        "exp_distractors": [
            "Sai. Vì nạp con số bị chặn thấp (`80` thay vì `130`) vào mô hình chỉ làm dự báo bị ép thấp xuống (`Under-forecasting`) chứ không thổi phồng.",
            "Sai. Vì nếu không kết hợp cờ hết hàng `OOS` và thời điểm chạm tồn kho bằng 0 thì dữ liệu POS thuần túy hoàn toàn mù trước nhu cầu bị mất.",
            "Sai. Vì cắt cụt đỉnh nhu cầu cuối tuần ở mức 80 làm méo mó hình dáng phân phối thực và đánh tụt sai lệch chỉ số mùa vụ cuối tuần.",
        ],
    },
    {
        "stem": "Hai mô hình dự báo A và B cùng được chạy kiểm định trên nhu cầu thịt mát 30 ngày tại WinMart và cho ra cùng mức sai số `MAE = 20` kilôgam/ngày, `MAPE = 8,0%`. Tuy nhiên, khi kiểm tra phần dư có dấu (`Error = Forecast - Actual`), Mô hình A có phần dư dao động ngẫu nhiên quanh `0` (15 ngày dương, 15 ngày âm), còn Mô hình B có tất cả 30 ngày đều mang dấu dương `+20` kilôgam. Chẩn đoán nào chỉ đúng rủi ro nghiêm trọng của Mô hình B?",
        "correct": "Mô hình B mắc lỗi độ chệch dự báo hệ thống một chiều dương, gây tích tụ hàng tồn dư lũy kế 600 ký sau một tháng",
        "distractors": [
            "Mô hình B ưu việt hơn hẳn Mô hình A vì độ lệch của tất cả các ngày đều ổn định ở cùng một con số cố định",
            "Hai mô hình có tác động tài chính lên chi phí hủy hàng tại siêu thị giống hệt nhau vì có cùng chỉ số `MAE` và `MAPE`",
            "Mô hình B sẽ gây ra tình trạng cháy hàng trống kệ liên tục suốt 30 ngày do luôn dự báo cao hơn sức mua thực tế",
        ],
        "exp_correct": "Đúng. Vì chỉ số không dấu `MAE/MAPE` che giấu hướng sai lệch; Mô hình B bị chệch dương hệ thống (`Positive Forecast Bias = +20` ký/ngày), khiến ngày nào cửa hàng cũng đặt thừa 20 ký thịt hạn ngắn, gây lỗ xả hàng nặng nề.",
        "exp_distractors": [
            "Sai. Vì sai lệch cố định về một phía dương trong quản trị tồn kho tươi sống gây tích lũy tồn dư nguy hiểm hơn sai số ngẫu nhiên bù trừ ngắn hạn.",
            "Sai. Vì cùng `MAE = 20` nhưng một bên tự bù trừ qua các ngày lân cận, còn một bên dồn thừa một chiều tạo chi phí hủy hàng lớn hơn hẳn.",
            "Sai. Vì `Forecast - Actual = +20 > 0` nghĩa là `Forecast > Actual` (đặt thừa hàng `Overstock`) chứ không phải thiếu hàng `Stockout`.",
        ],
    },
    {
        "stem": "Một sinh viên xây dựng mô hình hồi quy tuyến tính đa biến dự báo sản lượng nước ngọt tại WinCommerce bằng cách đưa đồng thời cả hai biến độc lập vào phương trình: `X1 = Tỷ lệ phần trăm giảm giá (%)` và `X2 = Số tiền giảm giá trực tiếp trên mỗi lốc (VNĐ)` (với giá niêm yết cố định 45.000 đồng/lốc, nên `X2 = 45.000 * X1`). Hiện tượng khuyết tật thống kê nào sẽ làm biến dạng hệ số hồi quy của AI Agent?",
        "correct": "Hiện tượng đa cộng tuyến phụ thuộc tuyến tính giữa hai biến giải thích làm phương sai ước lượng hệ số bị phóng đại bất định",
        "distractors": [
            "Hiện tượng phương sai sai số thay đổi theo mùa vụ giúp mô hình tăng gấp đôi độ chính xác dự báo ngoài mẫu kiểm thử",
            "Hiện tượng tự tương quan bậc nhất của chuỗi phần dư giúp tách biệt hoàn hảo tác động của tỷ lệ giảm giá và số tiền giảm",
            "Hiện tượng thiếu biến giải thích quan trọng khiến hệ số xác định của mô hình hồi quy tự động giảm về mức bằng không",
        ],
        "exp_correct": "Đúng. Vì khi giá gốc cố định, `X2` là hàm tuyến tính bậc nhất hoàn hảo của `X1` (`Perfect Multicollinearity`); ma trận thiết kế suy biến khiến mô hình không thể phân định tác động riêng của từng biến, sinh hệ số trái dấu vô lý.",
        "exp_distractors": [
            "Sai. Vì đưa biến trùng lặp thông tin tuyến tính gây bất ổn định hệ số chứ không hề làm tăng độ chính xác ngoài mẫu.",
            "Sai. Vì đa cộng tuyến giữa hai biến độc lập làm mất khả năng tách bạch tác động riêng lẻ chứ không giúp tách biệt hoàn hảo.",
            "Sai. Vì thừa biến phụ thuộc tuyến tính không làm hệ số xác định `R^2` về 0 mà làm hỏng độ tin cậy của từng hệ số hồi quy `beta`.",
        ],
    },
    {
        "stem": "Nhóm dự án thử nghiệm một mô hình đa thức bậc cao gồm 45 tham số để khớp trên chuỗi lịch sử 50 tuần bán hàng của WinMart (`wincommerce_seasonal_sales_series.csv`). Trên 50 tuần lịch sử đó mô hình đạt `MAPE = 0,4%` gần như trùng khít từng điểm, nhưng khi áp dụng dự báo cho 4 tuần thực tế tiếp theo thì `MAPE` vọt lên `38,5%`. Chẩn đoán nào giải thích đúng nguyên nhân thất bại này?",
        "correct": "Mô hình bị quá khớp do học thuộc lòng cả thành phần nhiễu ngẫu nhiên của quá khứ nên mất khả năng khái quát hóa tương lai",
        "distractors": [
            "Mô hình còn quá đơn giản chưa đủ số lượng tham số nên cần tăng thêm lên một trăm tham số cho năm mươi tuần dữ liệu",
            "Do bốn tuần thực tế tiếp theo của chuỗi siêu thị có dữ liệu bán hàng bị sai chứ mô hình `MAPE = 0,4%` luôn luôn đúng",
            "Do nhóm dự án quên nhân kết quả dự báo với hệ số sai số tuyệt đối trung bình trước khi xuất bảng kế hoạch đặt hàng",
        ],
        "exp_correct": "Đúng. Vì dùng 45 tham số cho chỉ 50 điểm quan sát vi phạm bậc tự do thống kê, khiến đường dự báo uốn lượn bắt theo mọi dao động nhiễu ngẫu nhiên (`Residual Noise` -> `Overfitting`), dẫn tới sụp đổ độ chính xác khi ra ngoài mẫu (`Out-of-sample`).",
        "exp_distractors": [
            "Sai. Vì tăng lên 100 tham số trên 50 điểm dữ liệu càng làm tình trạng quá khớp trầm trọng hơn.",
            "Sai. Vì thực tế thị trường là thước đo chân lý khách quan, đổ lỗi cho dữ liệu thực khi mô hình quá khớp là ngụy biện.",
            "Sai. Vì không có công thức dự báo nào nhân sản lượng dự báo với chỉ số sai số `MAE`.",
        ],
    },
    {
        "stem": "Khi dự báo cho mặt hàng Dầu ăn đóng chai 5 lít có xu hướng tăng trưởng đều đặn `+150` chai mỗi tuần liên tục suốt 12 tuần qua tại kho tổng WinCommerce, một chuyên viên chỉ dùng phương pháp Trung bình trượt giản đơn 6 tuần (`SMA-6`). Khi so sánh đường dự báo `SMA-6` với đường thực tế trong suốt giai đoạn tăng trưởng dốc này, sai lệch hệ thống nào chắc chắn xảy ra?",
        "correct": "Đường dự báo `SMA-6` luôn chạy thấp hơn và trễ pha phía sau xu hướng tăng thực tế gây thiếu hụt tồn kho kéo dài",
        "distractors": [
            "Đường dự báo `SMA-6` luôn vọt cao vượt trước đường xu hướng tăng thực tế gây dư thừa hàng tồn kho nghiêm trọng",
            "Đường dự báo `SMA-6` bám trùng khít 100% với đường tăng trưởng tuyến tính mà không phát sinh bất kỳ độ trễ nào",
            "Đường dự báo `SMA-6` tự động đảo chiều đi xuống ngược hướng hoàn toàn với đà tăng trưởng dương của dữ liệu gốc",
        ],
        "exp_correct": "Đúng. Vì bình quân cộng của 6 tuần quá khứ trong một chuỗi đang tăng đơn điệu (`Y_t > Y_{t-1} > ... > Y_{t-5}`) luôn nhỏ hơn giá trị tuần hiện tại và càng nhỏ hơn tuần tương lai `t+1` (`Trend Lag Bias`), gây đặt thiếu hàng liên tục.",
        "exp_distractors": [
            "Sai. Vì `SMA` chỉ cao hơn thực tế khi chuỗi đang trong xu hướng suy giảm dốc xuống chứ không phải khi đang tăng trưởng lên.",
            "Sai. Vì để bắt kịp chuỗi có xu hướng dốc mà không bị trễ cần dùng làm trơn hàm mũ kép (Holt) hoặc hồi quy xu hướng chứ không phải `SMA`.",
            "Sai. Vì khi cả 6 tuần gần nhất đều tịnh tiến tăng lên thì trung bình trượt của chúng vẫn đi lên (nhưng thấp hơn đường thực) chứ không đi xuống.",
        ],
    },
    {
        "stem": "Trong một chiến dịch khuyến mãi giảm giá 25% cho nước giặt túi lớn 3,8 ký tại WinMart vào Tuần 20, sản lượng tuần đó tăng vọt gấp 3 lần bình thường, nhưng ngay ở Tuần 21 và Tuần 22 kế tiếp (khi giá về mức cũ), sản lượng lại sụt giảm mất 45% so với mức nền trước khuyến mãi. AI Agent cần phân tích hiện tượng động học nhu cầu nào ở đây để không đặt thừa hàng cho Tuần 21 - 22?",
        "correct": "Hiện tượng khách hàng mua tích trữ sớm cho nhu cầu tương lai khiến sức mua các tuần ngay sau đợt giảm giá bị hụt đáy",
        "distractors": [
            "Chất lượng sản phẩm nước giặt bị hỏng đồng loạt ngay sau tuần thứ hai mươi làm người tiêu dùng ngừng giặt quần áo",
            "Hệ thống máy tính tiền POS tự động ghi âm sản lượng bán của hai tuần sau để cân bằng lại báo cáo tháng cho siêu thị",
            "Nhu cầu sử dụng nước giặt thực tế trong sinh hoạt hàng ngày của mỗi hộ gia đình đã tăng gấp ba lần vĩnh viễn",
        ],
        "exp_correct": "Đúng. Vì với hàng tiêu dùng lâu bền bảo quản được dài ngày (nước giặt, dầu ăn, giấy vệ sinh), giảm giá sâu tạo hiệu ứng dồn mua trước (`Forward Buying / Pantry Loading` và `Post-promo Dip`), nếu mô hình không trừ phần trũng sau khuyến mãi sẽ gây tồn kho lớn.",
        "exp_distractors": [
            "Sai. Vì sự sụt giảm ngay sau đợt khuyến mãi hàng túi lớn là quy luật hành vi tích trữ kinh điển chứ không phải lỗi chất lượng hàng.",
            "Sai. Vì hệ thống POS ghi nhận trung thực từng giao dịch quét mã thực tế chứ không bao giờ tự trừ lùi sản lượng.",
            "Sai. Vì mức tiêu dùng giặt giũ thực tế không tăng gấp 3, khách chỉ dịch chuyển thời điểm mua từ Tuần 21-22 dồn về Tuần 20.",
        ],
    },
    {
        "stem": "Tương tự, khi WinMart giảm giá mạnh dòng Sữa tươi nhãn hàng A thêm 15% trong tuần lễ thành viên, sản lượng nhãn hàng A tăng thêm `+5.000` lốc, nhưng AI Agent phát hiện sản lượng dòng Sữa tươi nhãn hàng B đặt ngay kệ bên cạnh lại sụt giảm `-3.800` lốc so với dự báo cơ sở. Nếu chỉ nhìn riêng mức tăng `+5.000` lốc của nhãn A để tính hiệu quả tăng trưởng toàn ngành hàng Sữa, báo cáo đã bỏ sót hiệu ứng nào?",
        "correct": "Hiệu ứng ăn mòn thay thế nội bộ giữa các mã hàng cùng kệ khiến mức tăng ròng toàn ngành hàng chỉ đạt 1.200 lốc",
        "distractors": [
            "Hiệu ứng lan tỏa tích cực kéo doanh số của tất cả các nhãn hàng sữa cùng kệ tăng trưởng đồng loạt theo nhãn A",
            "Lỗi nhân bản bản ghi khi kết nối bảng doanh số bán lẻ hàng ngày với bảng danh mục phân nhóm ngành hàng sữa",
            "Sự suy giảm sức mua vĩ mô của toàn bộ thị trường bán lẻ khiến tổng sản lượng ngành hàng sữa bị âm nặng",
        ],
        "exp_correct": "Đúng. Vì đây là hiệu ứng triệt tiêu/thay thế nội bộ (`Cannibalization Effect`): 76% mức tăng của nhãn A (`3.800 / 5.000`) chỉ là khách chuyển từ nhãn B sang nhãn A chứ không phải nhu cầu tăng thêm mới cho toàn ngành hàng của WinMart.",
        "exp_distractors": [
            "Sai. Vì hiệu ứng lan tỏa (`Halo Effect`) xảy ra khi mua hàng khuyến mãi kéo tăng các mặt hàng bổ trợ khác (như mua thịt nướng mua thêm rau cuốn), trái ngược với mức giảm -3.800 lốc ở đây.",
            "Sai. Vì sự dịch chuyển sản lượng giữa hai nhãn hàng thay thế trực tiếp là hành vi kinh tế thực tế chứ không phải lỗi nối bảng.",
            "Sai. Vì tổng sản lượng cả hai nhãn vẫn tăng ròng `+1.200` lốc (`+5.000 - 3.800`), không phải suy giảm thị trường chung.",
        ],
    },
    {
        "stem": "Một chuyên viên tại WinCommerce lập mô hình hồi quy dự báo nhu cầu tuần tiếp theo (`Actual_Sales_{t+1}`), nhưng trong tập biến đầu vào đưa cho AI Agent lại vô tình giữ cả cột `Total_Net_Revenue_{t+1}` (doanh thu thuần của chính tuần `t+1` cần dự báo). Khi kiểm thử trên tập dữ liệu lịch sử, mô hình đạt độ chính xác `99,8%`, nhưng khi chạy dự báo cho tuần tới chưa diễn ra thì kịch bản báo lỗi thiếu đầu vào. Nguyên nhân gốc rễ là gì?",
        "correct": "Mắc lỗi rò rỉ dữ liệu mục tiêu tương lai vào biến dự báo, biến bài toán dự báo thành phép quy đổi đại số vô nghĩa thực tế",
        "distractors": [
            "Do cổng kết nối cơ sở dữ liệu bị ngắt mạng tạm thời đúng vào thời điểm chạy dự báo cho tuần kinh doanh kế tiếp",
            "Do phương pháp hồi quy tuyến tính không cho phép sử dụng các biến số có đơn vị tính bằng tiền đồng Việt Nam",
            "Do tập kiểm thử lịch sử có số lượng tuần quan sát quá lớn làm giảm độ chính xác của công thức tính sai số `MAPE`",
        ],
        "exp_correct": "Đúng. Vì tại thời điểm lập kế hoạch cho tuần `t+1`, doanh thu thực tế của tuần `t+1` chưa xảy ra nên không thể có sẵn; đưa biến phát sinh đồng thời/hệ quả của mục tiêu vào huấn luyện là lỗi rò rỉ dữ liệu nghiêm trọng (`Target / Data Leakage`).",
        "exp_distractors": [
            "Sai. Vì kịch bản báo thiếu giá trị biến đầu vào tương lai do bản chất thời gian chưa diễn ra chứ không phải lỗi mạng.",
            "Sai. Vì hồi quy hoàn toàn dùng được các biến tiền tệ hợp lệ đã biết trước (như ngân sách quảng cáo dự kiến tuần `t+1`).",
            "Sai. Vì lỗi nằm ở việc dùng biến tương lai không khả dụng lúc vận hành thật chứ không phải do kích thước tập kiểm thử.",
        ],
    },
    {
        "stem": "Khi thẩm định bảng mô phỏng 3 kịch bản nhập hàng đồ uống mùa hè của AI Agent gửi Giám đốc Chuỗi cung ứng WinCommerce, bạn thấy Agent trình bày: Kịch bản Thận trọng tăng trưởng `+18%`, Kịch bản Cơ sở tăng `+19%` và Kịch bản Khả quan tăng `+20%`, cả ba kịch bản đều giả định thời tiết nắng nóng kỷ lục và không đứt nguồn cung. Điểm yếu phương pháp luận lớn nhất của bộ kịch bản này là gì?",
        "correct": "Biên độ ba kịch bản quá hẹp quanh một giả định lạc quan duy nhất, thiếu hẳn vùng rủi ro suy giảm thực sự để phòng vệ vốn",
        "distractors": [
            "Ba kịch bản có khoảng cách chênh lệch quá xa nhau khiến bộ phận thu mua không thể tính được số trung bình cộng",
            "Kịch bản Cơ sở có mức tăng trưởng cao hơn Kịch bản Thận trọng là vi phạm quy tắc sắp xếp thứ tự của phân tích độ nhạy",
            "Số lượng ba kịch bản là quá nhiều so với tiêu chuẩn quản trị chuỗi cung ứng vì doanh nghiệp chỉ được phép lập một kịch bản",
        ],
        "exp_correct": "Đúng. Vì mục đích của bộ 3 kịch bản chuẩn là bao quát biên độ bất định thực tế (ví dụ Thận trọng mưa nhiều `-5%`, Cơ sở `+10%`, Khả quan nắng nóng `+25%`); cụm chụm `18%-19%-20%` tạo cảm giác an toàn giả tạo (`Anchoring Bias`) và bỏ trống hoàn toàn phương án phòng vệ rủi ro.",
        "exp_distractors": [
            "Sai. Vì khoảng cách 1 điểm phần trăm giữa các kịch bản là quá hẹp chứ không phải quá xa.",
            "Sai. Vì Kịch bản Cơ sở cao hơn Kịch bản Thận trọng và thấp hơn Kịch bản Khả quan là đúng thứ tự chuẩn.",
            "Sai. Vì bộ 3 kịch bản (`Downside - Baseline - Optimistic`) chính là tiêu chuẩn quản trị chuẩn mực chứ không phải chỉ lập 1 con số điểm.",
        ],
    },
    {
        "stem": "Đối với nhóm hàng Sữa bột trẻ em đóng lon thiếc (hạn sử dụng 24 tháng, chi phí lưu kho thấp `Co = 5.000` đồng/lon, nhưng nếu thiếu hàng khách sẽ đổi sang mua tại chuỗi cửa hàng mẹ và bé đối thủ làm mất lãi gộp và vòng đời khách hàng lớn `Cu = 95.000` đồng/lon) và nhóm Rau lá tươi (`Co = 15.000` đồng, `Cu = 15.000` đồng), phân tích so sánh chính sách tồn kho tối ưu nào của AI Agent là chính xác?",
        "correct": "Sữa bột lon cần duy trì mức phục vụ an toàn rất cao ở phân vị 95%, trong khi Rau lá tươi cân bằng ở phân vị 50%",
        "distractors": [
            "Cả hai mặt hàng đều phải áp cứng cùng một tỷ lệ phục vụ tồn kho 95% để đồng nhất quy trình đặt hàng toàn siêu thị",
            "Rau lá tươi cần đặt dư thừa ở phân vị 95% vì mau hỏng, còn Sữa bột lon chỉ cần đặt ở phân vị thấp 20% vì để được lâu",
            "Sữa bột lon chỉ nên đặt ở phân vị 5% do chi phí thiếu hàng gấp mười chín lần chi phí lưu giữ hàng tồn qua kỳ sau",
        ],
        "exp_correct": "Đúng. Vì Sữa bột lon có `Service Level* = 95.000 / (95.000 + 5.000) = 95%` (rủi ro mất khách rất đắt so với lưu kho rẻ), còn Rau lá tươi có `15.000 / (15.000 + 15.000) = 50%` (hư hỏng cuối ngày đắt ngang lãi gộp).",
        "exp_distractors": [
            "Sai. Vì áp mức phục vụ 95% cho Rau lá tươi hạn 1 ngày sẽ gây tỷ lệ tiêu hủy hàng thừa khổng lồ mỗi tối.",
            "Sai. Vì suy luận ngược hoàn toàn bản chất kinh tế: hàng càng mau hỏng (`Co` cao) càng không được đặt dư thừa quá mức, còn hàng để lâu lãi cao (`Co` thấp, `Cu` cao) mới cần dự trữ an toàn cao.",
            "Sai. Vì `5%` là lấy nhầm `Co / (Cu + Co)`, làm siêu thị thiếu sữa bột tới 95% thời gian và mất hết khách hàng.",
        ],
    },
    {
        "stem": "Mô hình dự báo nhu cầu thực phẩm tại một khu đô thị mới của WinCommerce hoạt động rất tốt suốt 6 tháng đầu năm với `MAPE = 7,2%`. Tuy nhiên từ tháng 9, khi hai tòa chung cư lớn cạnh siêu thị bàn giao đón 3.000 hộ dân về ở và một tuyến tàu điện đô thị khai trương ngay trước cửa, `MAPE` của mô hình cũ tăng vọt lên `29,4%` (luôn dự báo thấp hơn thực tế). Hiện tượng này trong vận hành AI Agent dự báo gọi là gì?",
        "correct": "Hiện tượng trôi dạt cấu trúc dữ liệu làm suy giảm mô hình (`Model / Concept Drift`), cần cập nhật lại mức nền và huấn luyện lại",
        "distractors": [
            "Hiện tượng quá khớp trên tập kiểm thử do mô hình tự động học thêm thông tin của các hộ dân mới chuyển đến chung cư",
            "Lỗi nhân bản bản ghi trong cơ sở dữ liệu máy tính tiền khiến doanh số thực tế của siêu thị bị ghi nhận gấp đôi",
            "Biến động nhiễu ngẫu nhiên của một ngày thời tiết xấu nên tuyệt đối không cần điều chỉnh tham số mô hình dự báo",
        ],
        "exp_correct": "Đúng. Vì quy mô tệp khách hàng cơ sở đã dịch chuyển bậc thang vĩnh viễn (`Structural Regime Shift / Concept Drift`); các tham số ước lượng trên quy mô dân cư cũ không còn đại diện cho thực tại mới, buộc phải kích hoạt tái huấn luyện (`Retraining`).",
        "exp_distractors": [
            "Sai. Vì mô hình cũ có tham số đóng băng từ 6 tháng đầu năm chưa hề được học dữ liệu dân cư mới nên không phải quá khớp tập kiểm thử.",
            "Sai. Vì việc 3.000 hộ dân về ở và mở ga tàu điện tạo ra lưu lượng người mua tăng thật chứ không phải lỗi nhân dòng kỹ thuật.",
            "Sai. Vì sai số cao kéo dài một chiều âm liên tục sau thay đổi hạ tầng đô thị là dịch chuyển cấu trúc dài hạn chứ không phải nhiễu 1 ngày.",
        ],
    },
    {
        "stem": "Bộ phận Chuỗi cung ứng WinCommerce lấy con số dự báo tổng doanh số ngành hàng Đồ uống cấp toàn quốc tăng `+12%` trong tháng tới rồi nhân đồng loạt `1,12` cho tất cả 3.600 cửa hàng từ miền núi phía Bắc (đang vào đợt rét đậm) đến Thành phố Hồ Chí Minh (đang nắng nóng). Hệ quả sai lầm của việc lệch cấp độ chi tiết dự báo (`Granularity Mismatch`) này là gì?",
        "correct": "Gây tồn đọng ứ hàng nước lạnh tại các tỉnh miền Bắc đang rét đậm đồng thời gây thiếu hàng tại miền Nam nắng nóng",
        "distractors": [
            "Giúp tất cả 3.600 cửa hàng trên toàn quốc đều đạt tỷ lệ khớp nhu cầu thực tế chính xác tuyệt đối 100%",
            "Chỉ làm giảm nhẹ chi phí vận chuyển đường trục Bắc - Nam mà không ảnh hưởng đến lượng tồn kho tại từng điểm bán",
            "Làm cho tổng sản lượng đặt hàng cộng gộp của 3.600 cửa hàng bị lệch khác với mức tăng 12% của toàn hệ thống",
        ],
        "exp_correct": "Đúng. Vì độ chi tiết của dự báo (cấp toàn quốc) không khớp với độ chi tiết của quyết định phân bổ hàng (cấp vùng khí hậu/cửa hàng), bỏ qua tính mùa vụ thời tiết ngược pha giữa hai miền Nam - Bắc.",
        "exp_distractors": [
            "Sai. Vì nhu cầu đồ uống giải khát phụ thuộc chặt vào nhiệt độ vùng miền, áp tỷ lệ cào bằng chắc chắn gây lệch cung cầu cục bộ nặng nề.",
            "Sai. Vì đẩy thừa hàng ra Bắc rồi sau đó phải luân chuyển ngược hoặc tồn kho lâu ngày làm tăng vọt chi phí kho vận.",
            "Sai. Vì nhân đồng loạt `1,12` cho mọi cửa hàng thì tổng số học toàn quốc vẫn tăng đúng 12%, cái sai nằm ở phân bổ sai địa chỉ nhu cầu.",
        ],
    },
    {
        "stem": "Khi thiết kế AI Agent dự báo trên Google Antigravity, một sinh viên không gọi công cụ tính toán xác định (`time_series_forecaster`) trong môi trường cô lập mà dán chuỗi 52 con số doanh thu tuần vào câu lệnh nhắc rồi bảo mô hình ngôn ngữ: 'Hãy nhẩm tính hồi quy tuyến tính và xuất ra sai số RMSE'. Tại sao cách làm này bị cấm nghiêm ngặt trong kiến trúc AI Agent dự báo?",
        "correct": "Mô hình ngôn ngữ không giải hệ phương trình bình phương tối thiểu và căn bậc hai chính xác bằng xác suất từ vựng, gây sai số ảo giác",
        "distractors": [
            "Vì chuỗi 52 con số nguyên dương vượt quá giới hạn lưu trữ tối đa của mọi ổ cứng máy chủ đám mây hiện đại",
            "Vì phương pháp hồi quy tuyến tính chỉ được phép tính bằng tay trên giấy kẻ ô chứ không có thư viện phần mềm nào hỗ trợ",
            "Vì chỉ số `RMSE` chỉ áp dụng cho dữ liệu phân loại văn bản chứ không áp dụng được cho chuỗi số liệu doanh thu tuần",
        ],
        "exp_correct": "Đúng. Vì ước lượng tham số hồi quy (`OLS`), phân rã mùa vụ và tính căn bậc hai tổng bình phương `RMSE` đòi hỏi đại số ma trận dấu phẩy động chính xác tuyệt đối trong `Deterministic Calculation Sandbox`, không bao giờ để mô hình ngôn ngữ đoán số.",
        "exp_distractors": [
            "Sai. Vì 52 con số chỉ chiếm vài trăm ký tự, vấn đề không phải dung lượng ổ cứng mà là độ chuẩn xác toán học xác định.",
            "Sai. Vì các thư viện thống kê và khoa học dữ liệu tính hồi quy tuyến tính chính xác trong vài phần nghìn giây.",
            "Sai. Vì `RMSE` chính là thước đo chuẩn mực nhất cho biến mục tiêu định lượng liên tục như doanh thu hay sản lượng.",
        ],
    },
    {
        "stem": "Một nhà quản lý ngành hàng tại WinCommerce thắc mắc: 'Nếu AI Agent đã dùng làm trơn hàm mũ có mùa vụ rất tốt rồi thì tại sao không dùng kết quả đó phóng chiếu thẳng một mạch ra 36 tháng tới để chốt cứng hợp đồng thuê kho cố định 3 năm mà không cần phân tích kịch bản?'. Phản biện khoa học nào giải thích đúng giới hạn của dự báo chuỗi thời gian?",
        "correct": "Phương sai sai số dự báo mở rộng rất nhanh khi tầm nhìn xa dần trước biến động vĩ mô, bắt buộc kết hợp kịch bản cho quyết định dài hạn",
        "distractors": [
            "Công thức làm trơn hàm mũ có mùa vụ về mặt toán học chỉ cho phép tính tối đa đúng một kỳ duy nhất ở tương lai gần",
            "Sai số dự báo ở tháng thứ ba mươi sáu luôn luôn nhỏ hơn sai số dự báo ở tuần đầu tiên nhờ hiệu ứng tự triệt tiêu",
            "Việc ký hợp đồng thuê kho dài hạn ba năm không phụ thuộc bất kỳ yếu tố nào vào quy mô sản lượng hàng hóa dự kiến lưu trữ",
        ],
        "exp_correct": "Đúng. Vì khoảng tin cậy dự báo (`Prediction Interval / Cone of Uncertainty`) mở rộng dần theo thời gian do tích lũy bất định kinh tế vĩ mô, hành vi tiêu dùng và cạnh tranh; tầm nhìn càng xa càng phải chuyển từ dự báo điểm (`Point Forecast`) sang quy hoạch kịch bản (`Scenario Planning`).",
        "exp_distractors": [
            "Sai. Vì về mặt công thức toán học mô hình làm trơn hàm mũ (Holt-Winters) vẫn tính ra được con số cho `t + 36`, nhưng độ bất định thực tế quanh con số đó là rất lớn.",
            "Sai. Vì tầm nhìn dự báo càng xa trong tương lai thì sai số kỳ vọng càng tăng lên chứ không bao giờ giảm xuống nhỏ hơn tuần đầu.",
            "Sai. Vì công suất diện tích kho thuê dài hạn phụ thuộc trực tiếp vào quy mô sản lượng lưu thông trong các kịch bản tăng trưởng.",
        ],
    },
    {
        "stem": "Trong báo cáo đề xuất đặt hàng cá hồi tươi nhập khẩu đường hàng không cho hệ thống WinMart dịp lễ Dương lịch, AI Agent chỉ xuất ra một con số duy nhất `'Đề nghị nhập 2.400 kilôgam'` mà không đính kèm khoảng dự báo, không nêu chỉ số `MAPE` kiểm định lịch sử và không giải thích các nhân tố đóng góp. Tại sao Giám đốc Thu mua từ chối phê duyệt ngay đề xuất hộp đen này?",
        "correct": "Thiếu khả năng giải thích nguồn gốc con số, mức sai số kiểm chứng và biên độ rủi ro nên người duyệt không có cơ sở cân nhắc tài chính",
        "distractors": [
            "Vì con số 2.400 kilôgam là một số nguyên chẵn không có phần lẻ thập phân nên chắc chắn bị tính sai công thức",
            "Vì mặt hàng thực phẩm tươi sống nhập khẩu không bao giờ được phép sử dụng dữ liệu lịch sử để hỗ trợ lập kế hoạch đặt hàng",
            "Vì Giám đốc Thu mua chỉ phê duyệt các báo cáo có độ dài tối thiểu một trăm trang văn bản mô tả quy trình kỹ thuật",
        ],
        "exp_correct": "Đúng. Vì một hệ thống Hỗ trợ Ra quyết định (`Decision Support Agent`) chuẩn mực cho hàng giá trị cao/rủi ro hủy lớn bắt buộc phải minh bạch (`Explainable`): nêu rõ mức nền + hệ số lễ + khuyến mãi, độ tin cậy `Backtest MAPE` và bảng đánh đổi chi phí thừa/thiếu.",
        "exp_distractors": [
            "Sai. Vì sản lượng đặt hàng làm tròn theo quy cách thùng/ký chẵn là hoàn toàn bình thường trong thương mại.",
            "Sai. Vì hàng tươi sống nhập khẩu đắt tiền và hạn dùng ngắn lại càng cần dự báo định lượng chính xác nhất để tối ưu lãi ròng.",
            "Sai. Vì lãnh đạo cần thông tin cô đọng, minh bạch giả định và rủi ro định lượng chứ không cần văn bản dài dòng 100 trang.",
        ],
    },

    # ==================== CÂU 34 - 45: SÁNG TẠO (difficulty = 6) ====================
    {
        "stem": "Bạn được giao thiết kế kiến trúc tổng thể cho Hệ thống AI Agent Dự báo & Hỗ trợ Quyết định Tồn kho tại WinCommerce trên Google Antigravity. Chuỗi phối hợp 4 gói kỹ năng chuyên biệt nào dưới đây khép kín trọn vẹn từ dữ liệu lịch sử POS đến quyết định đặt hàng tối ưu kinh tế?",
        "correct": "Tiền xử lý chuỗi thời gian và gỡ chặn OOS -> Phân rã dự báo có kiểm định ngoài mẫu -> Mô phỏng 3 kịch bản kiểm trần kho -> Tối ưu đặt hàng theo ma trận chi phí thừa/thiếu",
        "distractors": [
            "Chạy thẳng trung bình trượt trên dữ liệu thô chưa xử lý ngày nghỉ bão -> Chấm điểm ngay trên tập huấn luyện -> Bỏ qua sức chứa kho lạnh -> Đặt hàng cứng bằng mức cực đại lịch sử",
            "Dùng mô hình ngôn ngữ đoán cảm tính sức mua Tết -> Tự gõ bảng số liệu không qua môi trường cô lập -> Xóa mô hình chuẩn cơ sở -> Phát lệnh mua hàng tự động không cần con người duyệt",
            "Gộp chung toàn bộ 3.600 cửa hàng thành một chuỗi duy nhất -> Chia ngẫu nhiên các tuần kiểm thử -> Chỉ tính duy nhất chỉ số `MAE` -> Áp tỷ lệ tồn kho 50% cho mọi mặt hàng từ muối đến thịt tươi",
        ],
        "exp_correct": "Đúng. Vì kiến trúc 4 tầng này giải quyết hoàn chỉnh: làm sạch & gỡ bẫy `Stockout Censored Demand`, dự báo đa phương pháp thắng `Naive Baseline` trên tập `Out-of-sample`, kiểm định biên công suất qua 3 kịch bản `What-if`, và chốt đơn hàng tối ưu bằng `Critical Fractile`.",
        "exp_distractors": [
            "Sai. Vì tổ hợp này vi phạm đồng loạt các bẫy: nhiễm ngoại lai bão lũ, đánh giá trong mẫu `In-sample`, phớt lờ trần kho và đặt mức `Max` gây lỗ hủy hàng nặng.",
            "Sai. Vì đoán số bằng ngôn ngữ không qua môi trường cô lập (Sandbox), bỏ mốc `Naive` và tự động chi tiền lớn không qua `Human-in-the-loop` gây rủi ro nghiêm trọng.",
            "Sai. Vì gộp toàn quốc mất tính mùa vụ vùng, chia ngẫu nhiên gây rò rỉ dữ liệu và áp cứng 50% bỏ qua sự khác biệt chi phí thừa/thiếu từng ngành hàng.",
        ],
    },
    {
        "stem": "Để khắc phục triệt để cái bẫy 'dữ liệu bán hàng lịch sử bị chặn thấp trong những ngày siêu thị hết hàng sớm (`Stockout`) làm mô hình dự báo kỳ sau tiếp tục đặt thiếu' tại WinCommerce, bạn thiết kế thuật toán Khôi phục nhu cầu thực không bị chặn (`Demand Uncensoring`) trong bước tiền xử lý của AI Agent như thế nào?",
        "correct": "Kết hợp giờ tồn kho chạm không với tốc độ bán trung bình giờ trong khung có hàng để ước tính bù sản lượng mất trước khi huấn luyện",
        "distractors": [
            "Xóa bỏ hoàn toàn tất cả các ngày cuối tuần từng xảy ra hết hàng khỏi lịch sử khiến mô hình tưởng rằng siêu thị đóng cửa vào thứ Bảy và Chủ Nhật",
            "Nhân mười lần sản lượng bán của mọi ngày trong năm bất kể ngày đó quầy kệ vẫn còn đầy ắp hàng tồn kho dư thừa vào thời điểm đóng cửa tối",
            "Giữ nguyên con số bán bị chặn thấp và tự động giảm thêm 20% lượng đặt hàng tuần sau để tiết kiệm diện tích trưng bày tại cửa hàng",
        ],
        "exp_correct": "Đúng. Vì bằng cách đối chiếu thời điểm tồn kho chạm `0` (ví dụ hết hàng lúc 16:00, mất khung tối 16:00-22:00 chiếm 40% lưu lượng ngày), công cụ tính toán khôi phục được `Unconstrained Demand` sát thực tế để dạy mô hình đúng đỉnh nhu cầu.",
        "exp_distractors": [
            "Sai. Vì các ngày hết hàng thường chính là những ngày đỉnh điểm sức mua cao nhất; xóa đi sẽ kéo tụt nghiêm trọng chỉ số mùa vụ cuối tuần.",
            "Sai. Vì nhân bừa gấp 10 lần cho cả những ngày không hề thiếu hàng sẽ tạo ra dữ liệu khống làm nổ tung tồn kho.",
            "Sai. Vì đang bị dự báo thiếu do hết hàng mà còn cắt giảm thêm 20% sẽ đẩy cửa hàng vào vòng xoáy mất doanh thu trầm trọng hơn.",
        ],
    },
    {
        "stem": "WinCommerce quản lý danh mục hơn 15.000 mã SKU có đặc tính nhu cầu hoàn toàn khác nhau: nhóm hàng khô thiết yếu ổn định (gạo, muối), nhóm hàng tươi sống chu kỳ cuối tuần rõ nét (thịt mát, rau củ) và nhóm hàng lễ hội chịu tác động mạnh bởi khuyến mãi (bánh kẹo, bia nước ngọt). Bạn thiết kế Cơ chế định tuyến mô hình tự động (`Model Routing`) cho AI Agent như thế nào?",
        "correct": "Phân loại đặc trưng chuỗi từng nhóm SKU theo độ biến thiên, mùa vụ và khuyến mãi để chọn `WMA`, làm trơn mùa vụ hoặc hồi quy kèm đấu loại kiểm thử",
        "distractors": [
            "Ép toàn bộ 15.000 mã SKU phải dùng chung duy nhất công thức trung bình trượt giản đơn 3 tuần để không cần viết thêm hàm phân tích mùa vụ hay hồi quy",
            "Để mô hình ngôn ngữ tung đồng xu chọn ngẫu nhiên một phương pháp dự báo khác nhau mỗi sáng cho cùng một mã hàng mà không cần đo sai số kiểm thử",
            "Loại bỏ 14.900 mã SKU khỏi hệ thống tự động và chỉ cho phép AI Agent chạy dự báo trên đúng mười mặt hàng có doanh thu thấp nhất siêu thị",
        ],
        "exp_correct": "Đúng. Vì kiến trúc định tuyến thông minh kết hợp đấu loại mô hình (`Champion-Challenger Selection` dựa trên `Out-of-sample MAPE/RMSE` so với `Seasonal Naive`) giúp mỗi phân khúc SKU tự động khớp với phương pháp dự báo chuẩn xác và hiệu quả nhất.",
        "exp_distractors": [
            "Sai. Vì dùng `SMA-3` cho hàng tươi sống cuối tuần và hàng khuyến mãi Tết sẽ thất bại nặng nề do bỏ qua mùa vụ và biến ngoại sinh.",
            "Sai. Vì chọn ngẫu nhiên không qua kiểm định `Backtesting` vi phạm tính xác định và làm kế hoạch cung ứng chao đảo hỗn loạn.",
            "Sai. Vì bỏ rơi 99% danh mục đặc biệt là các nhóm chủ lực doanh thu cao làm mất đi giá trị cốt lõi của hệ thống dự báo doanh nghiệp.",
        ],
    },
    {
        "stem": "Khi thiết kế Chốt kiểm tra chất lượng mô hình (`Forecast Quality Gate`) trước khi cho phép AI Agent chuyển kết quả dự báo sang bước tạo đề xuất đơn đặt hàng tự động tại WinCommerce, bộ tiêu chí nghiệm thu tự động nào dưới đây chặt chẽ và an toàn nhất?",
        "correct": "Chỉ duyệt khi `MAPE` ngoài mẫu `<= 10%`, thấp hơn `Naive`, độ chệch nằm trong biên `[-3%, +3%]` và số dự báo không âm",
        "distractors": [
            "Cho phép thông qua mọi mô hình miễn là sai số tính trên tập huấn luyện nhỏ hơn năm mươi phần trăm mà không cần kiểm tra trên tập kiểm thử độc lập",
            "Chỉ kiểm tra duy nhất điều kiện tổng sản lượng dự báo của năm sau phải cao gấp đôi năm nay để phù hợp với mong muốn chủ quan của phòng kinh doanh",
            "Tự động cho thông qua ngay cả khi mô hình sinh ra các con số dự báo nhu cầu mang giá trị âm cho những tuần sau kỳ nghỉ lễ lớn",
        ],
        "exp_correct": "Đúng. Vì bộ chốt 4 điều kiện này khóa chặt mọi lỗ hổng: kiểm soát độ chính xác tương đối (`Out-of-sample MAPE <= 10%`), thắng mốc đối chứng (`Beat Naive`), chống lệch một chiều tích lũy tồn kho (`Low Forecast Bias`) và hợp lệ miền vật lý (`Forecast >= 0`).",
        "exp_distractors": [
            "Sai. Vì kiểm tra trên tập huấn luyện với ngưỡng lỏng 50% sẽ cho lọt toàn bộ các mô hình quá khớp và kém chất lượng.",
            "Sai. Vì ép dự báo phải tăng gấp đôi theo ý muốn chủ quan bất chấp dữ liệu thực tế là làm giả số liệu kế hoạch, gây tồn kho ứ đọng.",
            "Sai. Vì nhu cầu tiêu thụ hàng hóa thực tế không bao giờ âm; dự báo âm từ hồi quy ngoại suy sai cần bị chặn hoặc cắt biên dưới tại 0.",
        ],
    },
    {
        "stem": "Để giải quyết bài toán chiến dịch Tết Nguyên đán trị giá hàng trăm tỷ đồng của WinCommerce vừa tránh rủi ro cháy hàng ở Kịch bản Khả quan vừa tránh rủi ro ôm tồn kho quá lớn ở Kịch bản Thận trọng, bạn thiết kế Chiến lược hợp đồng cung ứng phân kỳ tích hợp chỉ báo của AI Agent như thế nào?",
        "correct": "Chốt đợt đầu ở mức an toàn của Kịch bản Cơ sở, ký quyền mua thêm giao nhanh với nhà cung cấp và để AI Agent theo dõi POS hàng ngày kích hoạt đợt hai",
        "distractors": [
            "Đặt mua đứt một lần duy nhất 100% sản lượng của Kịch bản Khả quan cao nhất từ trước Tết hai tháng và thanh toán hết tiền mặt ngay cho nhà cung cấp",
            "Không đặt trước bất kỳ lô hàng Tết nào mà chờ đến đúng đêm giao thừa mới bắt đầu gửi yêu cầu báo giá cho các nhà máy sản xuất bánh kẹo",
            "Chia đều ngân sách nhập hàng bằng nhau cho tất cả các mặt hàng không phân biệt tốc độ luân chuyển nhanh hay chậm của từng danh mục quà Tết",
        ],
        "exp_correct": "Đúng. Vì cấu trúc quyền chọn thực tế (`Real Options / Two-stage Flexible Ordering`) biến dữ liệu POS sớm thành lợi thế cạnh tranh: khóa rủi ro dư tồn tối đa ở Đợt 1, đồng thời mở trần bắt trọn cơ hội tăng trưởng ở Đợt 2 khi tín hiệu thực vượt ngưỡng.",
        "exp_distractors": [
            "Sai. Vì mua đứt 100% theo kịch bản đỉnh ngay từ đầu sẽ đẩy doanh nghiệp vào lỗ nặng chi phí lưu kho và xả hàng nếu thị trường rơi vào kịch bản thận trọng.",
            "Sai. Vì thời gian sản xuất và vận chuyển (`Lead Time`) hàng Tết mất nhiều tuần, đợi giao thừa mới đặt đồng nghĩa không có hàng bán Tết.",
            "Sai. Vì chia đều ngân sách sẽ gây cháy hàng nhóm chủ lực bán chạy trong khi tồn ứ nhóm hàng kén khách.",
        ],
    },
    {
        "stem": "Trong hệ thống WinCommerce, mỗi quyết định điều chỉnh giá bán hoặc tung khuyến mãi giảm giá cho ngành hàng thịt mát và sữa tươi đều tác động chéo đến sản lượng tiêu thụ, biên lợi nhuận gộp đơn vị và sức chứa tủ mát tại cửa hàng. Bạn thiết kế Công cụ mô phỏng giả định (`What-if Decision Simulator`) cho AI Agent cần tính toán đồng thời hàm mục tiêu nào?",
        "correct": "Mô phỏng đồng thời sản lượng theo độ co giãn giá, kiểm tra trần tủ mát, trừ chi phí khuyến mãi và giá vốn để tối đa hóa tổng lãi gộp ròng thực thu",
        "distractors": [
            "Chỉ mô phỏng làm sao đẩy con số sản lượng đơn vị bán ra cao nhất có thể bằng cách giảm giá bán xuống thấp hơn cả giá vốn nhập hàng",
            "Chỉ tính toán sự thay đổi của doanh thu gộp trước chiết khấu mà bỏ qua hoàn toàn phần ngân sách tài trợ giảm giá và giới hạn sức chứa tủ lạnh",
            "Giả định rằng khi giảm giá bán ba mươi phần trăm thì tỷ suất lợi nhuận gộp trên mỗi đơn vị sản phẩm vẫn tự động giữ nguyên không thay đổi",
        ],
        "exp_correct": "Đúng. Vì quyết định khuyến mãi tối ưu phải tối đa hóa Lợi nhuận ròng thực chất (`Net Incremental Profit = New_Volume * (Promo_Price - Unit_Cost) - Fixed_Promo_Cost`) dưới ràng buộc vật lý `New_Volume <= Cold_Storage_Capacity`.",
        "exp_distractors": [
            "Sai. Vì bán dưới giá vốn thì sản lượng càng tăng vọt doanh nghiệp càng lỗ nặng trên từng sản phẩm bán ra.",
            "Sai. Vì bỏ qua chi phí chiết khấu và trần tủ mát sẽ dẫn đến chương trình tăng doanh thu ảo nhưng âm lợi nhuận và hỏng hàng ngoài tủ lạnh.",
            "Sai. Vì khi giá vốn không đổi mà giảm giá bán 30%, biên lãi đơn vị giảm đi rất mạnh chứ không thể giữ nguyên.",
        ],
    },
    {
        "stem": "Khi vận hành hệ thống AI Agent dự báo và hỗ trợ quyết định tự động hóa đề xuất đơn đặt hàng hàng ngày cho 3.600 điểm bán WinMart và WinMart+, bạn cần thiết kế Cổng phê duyệt của con người (`Human-in-the-loop Gate`) phân tầng theo ngưỡng rủi ro như thế nào để cân bằng giữa tốc độ tự động và kiểm soát an toàn?",
        "correct": "Tự động phát hành đơn bù hàng định kỳ khớp biên an toàn và sức chứa, nhưng chuyển Quản lý Ngành hàng duyệt tay các đơn đột biến hoặc vượt ngân sách",
        "distractors": [
            "Cho phép AI Agent tự động ký duyệt mọi hợp đồng nhập hàng không giới hạn số tiền kể cả những đơn hàng bất thường gấp mười lần mức trung bình lịch sử",
            "Yêu cầu Tổng Giám đốc phải trực tiếp duyệt tay từng bó rau và từng lốc sữa hàng ngày cho tất cả 3.600 cửa hàng tiện ích trên toàn quốc",
            "Tắt hoàn toàn mọi cảnh báo kiểm duyệt vào các dịp cao điểm lễ Tết để đơn đặt hàng tự động chạy đi nhanh nhất dù vượt quá công suất kho tổng",
        ],
        "exp_correct": "Đúng. Vì cơ chế quản trị theo ngoại lệ (`Management by Exception / Tiered HITL`) giải phóng 95% tác nghiệp đặt hàng lặp lại chuẩn xác cho tự động hóa, đồng thời giữ chốt kiểm soát của chuyên gia ở 5% quyết định giá trị lớn/dị biệt cao.",
        "exp_distractors": [
            "Sai. Vì bỏ cổng chặn hạn mức tài chính khiến một lỗi dữ liệu đầu vào có thể kích hoạt đơn mua hàng khổng lồ gây thiệt hại nhiều tỷ đồng.",
            "Sai. Vì dồn hàng triệu dòng đặt hàng thường nhật lên một lãnh đạo cấp cao gây tê liệt chuỗi cung ứng hàng tươi sống mỗi sáng.",
            "Sai. Vì dịp lễ Tết có quy mô vốn và rủi ro lệch biên lớn nhất năm, tắt cổng kiểm soát lúc này là nguy hiểm nhất.",
        ],
    },
    {
        "stem": "Để hệ thống AI Agent dự báo của WinCommerce không bị 'lão hóa' âm thầm theo thời gian khi thị hiếu người tiêu dùng thay đổi hoặc có đối thủ mới mở cạnh siêu thị, bạn thiết kế Quy trình giám sát hậu triển khai (`Post-deployment Monitoring & Retraining Loop`) gồm những cơ chế tự động nào?",
        "correct": "Đối chiếu thực tế với dự báo hàng tuần tính `MAPE` trượt và độ chệch; khi vượt ngưỡng cảnh báo 3 kỳ liên tiếp thì báo kiểm tra và tái huấn luyện",
        "distractors": [
            "Ước lượng bộ tham số mùa vụ và xu hướng một lần duy nhất rồi khóa cứng sử dụng vĩnh viễn trong suốt năm năm mà không bao giờ đo lại sai số thực tế",
            "Tự động sửa số liệu bán hàng thực tế thu thập từ máy tính tiền POS cho khớp với con số mà mô hình cũ đã dự báo để chỉ số `MAPE` luôn bằng không",
            "Cấu hình mô hình tự động thay đổi toàn bộ công thức dự báo chỉ vì một ngày duy nhất có cơn mưa rào bất chợt làm giảm lượng khách buổi chiều",
        ],
        "exp_correct": "Đúng. Vì vòng lặp phản hồi theo dõi sai số trượt (`Rolling Window Accuracy & Tracking Signal for Bias`) giúp phân biệt rõ nhiễu 1 ngày với sự trôi dạt cấu trúc kéo dài (`3 kỳ liên tiếp vượt trần`) để kích hoạt tái ước lượng tham số đúng lúc.",
        "exp_distractors": [
            "Sai. Vì thị trường bán lẻ biến động không ngừng, mô hình tĩnh không giám sát sẽ nhanh chóng lệch xa thực tế gây thiệt hại tồn kho.",
            "Sai. Vì sửa dữ liệu thực tế để làm đẹp chỉ số sai số của mô hình là gian lận dữ liệu nghiêm trọng.",
            "Sai. Vì phản ứng thái quá chỉ sau 1 điểm nhiễu thời tiết ngắn hạn (`Over-reacting to Noise`) làm hệ thống đặt hàng chao đảo bất ổn.",
        ],
    },
    {
        "stem": "Khi thiết kế dữ liệu đầu vào cho bài toán dự báo nhu cầu dịp Tết Âm lịch tại Việt Nam cho WinCommerce, nếu chỉ đối chiếu cứng theo ngày Dương lịch cùng kỳ năm trước (ví dụ so ngày `25/01/2026` với ngày `25/01/2025`, trong khi Tết Âm lịch mỗi năm dịch chuyển lệch nhau từ 10 đến 20 ngày trên lịch Dương), lỗi dự báo lớn sẽ phát sinh. Bạn thiết kế biến đặc trưng lịch sự kiện (`Calendar Feature Engineering`) cho AI Agent như thế nào?",
        "correct": "Tạo biến đếm lùi số ngày tới mùng 1 Tết Âm lịch (`Days_to_Tet`) để căn chỉnh đồng bộ đúng đỉnh mua sắm giữa các năm trước khi tính chỉ số mùa vụ",
        "distractors": [
            "Giữ nguyên phép so sánh cứng theo ngày tháng Dương lịch và coi sự lệch đỉnh mua sắm hàng chục tỷ đồng giữa các tháng là nhiễu không dự báo được",
            "Xóa bỏ toàn bộ dữ liệu bán hàng của tháng một và tháng hai Dương lịch hàng năm khỏi kho dữ liệu để mô hình không phải xử lý sự dịch chuyển lịch",
            "Giả định rằng người tiêu dùng Việt Nam luôn sắm Tết Nguyên đán cố định vào đúng ngày mười lăm tháng một Dương lịch trong mọi năm tài chính",
        ],
        "exp_correct": "Đúng. Vì Tết Nguyên đán là sự kiện di động trên lịch Dương (`Moving Holiday Effect`); quy chuẩn trục thời gian theo khoảng cách ngày đếm ngược tới Tết Âm lịch (`Event-aligned Index: T-30..T+7`) giúp AI Agent khớp chính xác đường cong bùng nổ sức mua qua các năm.",
        "exp_distractors": [
            "Sai. Vì so cứng lịch Dương có năm ngày 25/01 là 27 Tết (đỉnh mua sắm), năm sau ngày 25/01 mới là mùng 7 tháng Chạp (ngày thường), gây sai số khổng lồ.",
            "Sai. Vì dịp Tết chiếm hơn 35% doanh thu quý của bán lẻ, xóa dữ liệu giai đoạn này làm mất bài toán kinh doanh trọng tâm nhất.",
            "Sai. Vì giả định cố định ngày Dương lịch cho Tết Âm lịch hoàn toàn sai thực tế lịch pháp và hành vi tiêu dùng tại Việt Nam.",
        ],
    },
    {
        "stem": "Bộ dữ liệu lịch sử chuỗi thời gian toàn hệ thống WinCommerce gồm 3.600 cửa hàng nhân 5.000 mã SKU chủ lực nhân 365 ngày (hơn 6,5 tỷ bản ghi). Khi thiết kế quy trình phối hợp `MCP - Tools - Skills` cho AI Agent dự báo trên Google Antigravity, bạn tổ chức luồng tính toán như thế nào để vừa chính xác vừa chống tràn bộ nhớ thông tin?",
        "correct": "Đọc lược đồ qua MCP, giao công cụ xác định chạy phân rã và tính `MAE/MAPE` theo lô phân vùng rồi chỉ nạp bảng nhóm lệch ngưỡng cùng 3 kịch bản cho Agent",
        "distractors": [
            "Truy xuất toàn bộ sáu phẩy năm tỷ dòng lịch sử bán hàng đưa thẳng vào cửa sổ hội thoại để mô hình ngôn ngữ tự nhẩm chỉ số mùa vụ cho từng cửa hàng",
            "Yêu cầu mỗi cửa hàng trưởng gửi tệp văn bản thô qua thư điện tử dán nối tiếp vào một câu lệnh nhắc dài hàng triệu trang để chạy dự báo",
            "Chỉ chọn duy nhất một cửa hàng nhỏ nhất tại một tỉnh rồi lấy nguyên xi số lượng đặt hàng của cửa hàng đó nhân cho 3.600 lần áp cho cả đại siêu thị",
        ],
        "exp_correct": "Đúng. Vì áp dụng triệt để `Context Offloading` và `Push-down Batch Computation`: công cụ xác định xử lý dữ liệu lớn ngoài ngữ cảnh, lưu dự báo chi tiết vào kho bảng đích, còn AI Agent chỉ đọc báo cáo kiểm định sai số và bảng đánh đổi quyết định cấp quản trị.",
        "exp_distractors": [
            "Sai. Vì không một cửa sổ ngữ cảnh nào nạp nổi hàng tỷ bản ghi và mô hình ngôn ngữ không thể tính nhẩm hàng vạn chuỗi thời gian.",
            "Sai. Vì gộp văn bản thủ công vào câu lệnh nhắc gây sập hệ thống ngay lập tức và mất hoàn toàn tính tự động hóa.",
            "Sai. Vì quy mô đại siêu thị `WinMart` lớn gấp hàng chục lần cửa hàng tiện ích `WinMart+`, nhân cào bằng 1 cửa hàng nhỏ làm sai lệch toàn mạng lưới.",
        ],
    },
    {
        "stem": "Nhằm biến kết quả dự báo thành quyết định đặt hàng thực tế chuẩn xác tới từng thùng hàng tại kho WinCommerce, ngoài con số Dự báo nhu cầu trong thời gian chờ giao hàng (`Forecast Demand during Lead Time`) và Tồn kho an toàn (`Safety Stock`), bạn cần thiết kế công thức Tính lượng đặt hàng ròng (`Net Order Quantity`) trong kỹ năng hỗ trợ quyết định có khấu trừ những biến số thực tế nào?",
        "correct": "Lấy nhu cầu dự báo trong thời gian chờ cộng tồn an toàn, trừ tồn kho khả dụng trên kệ và trừ hàng đang trên đường giao tới rồi làm tròn quy cách thùng",
        "distractors": [
            "Đặt mua đúng bằng con số nhu cầu dự báo mỗi ngày mà bỏ qua hoàn toàn lượng hàng đang còn tồn đầy trong kho của siêu thị cũng như các xe đang giao tới",
            "Lấy lượng tồn kho hiện có trong siêu thị cộng dồn thêm lượng hàng đang trên đường giao tới để nhân đôi số lượng đặt mua mới từ nhà sản xuất",
            "Chỉ đặt hàng dựa trên diện tích trống của bãi đỗ xe khách hàng phía trước siêu thị mà không cần quan tâm đến tồn kho thực tế hay thời gian giao hàng",
        ],
        "exp_correct": "Đúng. Vì trong quản trị chuỗi cung ứng thực chiến, công thức chuẩn `Order_Qty = max(0, Demand_LeadTime + Safety_Stock - On_Hand_Inventory - In_Transit_Orders)` (làm tròn theo `MOQ / Case Pack`) ngăn chặn tuyệt đối lỗi đặt trùng lặp khi hàng cũ đang trên đường về.",
        "exp_distractors": [
            "Sai. Vì phớt lờ tồn kho hiện có (`On-hand`) và hàng đang đi đường (`In-transit`) sẽ gây đặt trùng hàng loạt, làm nổ kho chỉ sau vài ngày.",
            "Sai. Vì tồn kho đang có sẵn phải được trừ ra khỏi nhu cầu cần mua thêm chứ cộng vào sẽ làm lượng nhập mới phình to phi lý.",
            "Sai. Vì diện tích bãi đỗ xe không phải biến số cân đối tồn kho khả dụng theo mã SKU.",
        ],
    },
    {
        "stem": "Khi hoàn thiện tệp Tài liệu Thiết kế Khung Dự báo & Hỗ trợ Quyết định (`wincommerce_predictive_framework.md`) ở Nhiệm vụ 4 để trình Ban Giám đốc WinCommerce phê duyệt triển khai toàn quốc, cấu trúc tổng hợp nào thể hiện trọn vẹn tư duy chuyên gia phân tích dữ liệu cùng AI Agent?",
        "correct": "Mở đầu theo tháp Minto nêu chính sách đặt hàng tối ưu giảm hủy hàng và OOS, tiếp nối quy trình 5 bước, kiểm định `MAPE` thắng `Naive`, 3 kịch bản và ma trận chi phí",
        "distractors": [
            "Chỉ trình bày các công thức toán học trừu tượng chép từ sách giáo khoa mà không gắn với bất kỳ ngành hàng, ngưỡng sai số nghiệm thu hay kịch bản kho vận nào",
            "Chỉ đưa ra một bảng dự báo duy nhất cho kịch bản lạc quan nhất và lược bỏ toàn bộ phần đánh giá sai số kiểm thử cũng như chi phí rủi ro hủy hàng thừa cuối ngày",
            "Sắp xếp tài liệu lộn xộn không có tóm tắt điều hành, giấu các hạn chế giả định của mô hình và cam kết sai số dự báo trong mọi hoàn cảnh luôn bằng không phần trăm",
        ],
        "exp_correct": "Đúng. Vì bản thiết kế kết nối liền mạch từ Hiệu quả kinh doanh đỉnh tháp (`Answer First`) xuống Quy trình dự báo 5 bước, Chuẩn nghiệm thu sai số nghiêm ngặt, Khung kịch bản `What-if` có kiểm tra giới hạn biên và Ma trận quyết định kinh tế `Trade-off Matrix`.",
        "exp_distractors": [
            "Sai. Vì tài liệu lý thuyết suông tách rời ngữ cảnh ngành hàng, ngưỡng `MAPE <= 10%` và ràng buộc kho vận của WinCommerce không thể đưa vào vận hành.",
            "Sai. Vì chỉ trình bày kịch bản màu hồng mà giấu sai số và chi phí hủy hàng thừa đẩy doanh nghiệp vào bẫy rủi ro tài chính một chiều.",
            "Sai. Vì trong khoa học dự báo không bao giờ có mô hình thực tế nào cam kết sai số `0%` tuyệt đối; che giấu giả định là thiếu trung thực học thuật và quản trị.",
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
        c_len = lens[0]
        rank = 1 + sum(1 for x in lens[1:] if x > c_len)
        corr_ranks.append(rank)
    rank_dist = {k: corr_ranks.count(k) for k in [1, 2, 3, 4]}
    print(f"  [PRE-CHECK OK] {label}: max_ratio={max(ratios):.3f}, avg_ratio={sum(ratios)/len(ratios):.3f}, corr_len_ranks={rank_dist}")


def main():
    check_pre_ratios(QUESTIONS_S10, "S10")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS_S10, seed=110)


if __name__ == "__main__":
    main()

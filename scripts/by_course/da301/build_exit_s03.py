# -*- coding: utf-8 -*-
"""
build_exit_s03.py
Biên soạn Ngân hàng Exit Quiz (45 câu độc lập, 14 cột phẳng) cho Session 03:
Phân tích khám phá dữ liệu và thống kê bằng Agent - Doanh nghiệp: Highlands Coffee.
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
    "Session 03 - Phân tích khám phá dữ liệu và thống kê bằng Agent",
    "Quiz",
    "DA301_S03_Exit_Quiz.xlsx",
)

QUESTIONS = [
    # =========================================================================
    # CÂU 1 - 18: VẬN DỤNG (difficulty = 10)
    # =========================================================================
    {
        "stem": "Khi khảo sát doanh thu ngày của 15 quán Highlands Coffee, AI Agent tính được phân vị thứ 25 (`Q1`) là 18,0 triệu đồng và phân vị thứ 75 (`Q3`) là 26,0 triệu đồng. Theo phương pháp khoảng tứ phân vị `IQR`, ngưỡng ranh giới dưới và ngưỡng ranh giới trên để gắn cờ ngày doanh thu ngoại lai lần lượt bằng bao nhiêu?",
        "correct": "Khoảng IQR bằng 8,0 triệu đồng; ngưỡng dưới là 6,0 triệu và ngưỡng trên là 38,0 triệu đồng",
        "distractors": [
            "Khoảng IQR bằng 8,0 triệu đồng; ngưỡng dưới là 10,0 triệu và ngưỡng trên là 34,0 triệu đồng",
            "Khoảng IQR bằng 22,0 triệu đồng; ngưỡng dưới là 5,0 triệu và ngưỡng trên là 49,0 triệu đồng",
            "Khoảng IQR bằng 4,0 triệu đồng; ngưỡng dưới là 12,0 triệu và ngưỡng trên là 32,0 triệu đồng",
        ],
        "exp_correct": "Đúng. Vì `IQR = Q3 - Q1 = 26,0 - 18,0 = 8,0` triệu đồng; ngưỡng dưới bằng `18,0 - 1,5 * 8,0 = 6,0` triệu đồng và ngưỡng trên bằng `26,0 + 1,5 * 8,0 = 38,0` triệu đồng.",
        "exp_distractors": [
            "Sai. Vì con số 10,0 triệu và 34,0 triệu là do chỉ cộng trừ `1,0 * IQR` thay vì hệ số chuẩn `1,5 * IQR` của Tukey.",
            "Sai. Vì 22,0 triệu đồng là trung bình cộng của `Q1` và `Q3` chứ không phải hiệu số khoảng tứ phân vị `IQR`.",
            "Sai. Vì chia đôi hiệu số thành 4,0 triệu đồng làm thu hẹp sai khoảng biến thiên trung tâm của doanh thu quán.",
        ],
    },
    {
        "stem": "Tại cụm quán văn phòng của Highlands Coffee, thời gian pha chế một đơn hàng tuân theo phân phối chuẩn đối xứng với trung bình cộng là 4,5 phút và độ lệch chuẩn `SD` là 1,2 phút. Một hóa đơn vào giờ trưa mất tới 9,3 phút mới giao xong cho khách. Giá trị điểm chuẩn hóa (Z-Score) và kết luận thống kê cho đơn này là gì?",
        "correct": "Điểm chuẩn hóa đạt dương 4,0 và thuộc diện bất thường cực đoan do vượt ngưỡng ba độ lệch chuẩn",
        "distractors": [
            "Điểm chuẩn hóa đạt dương 2,4 và vẫn nằm trong miền dao động bình thường của quy trình pha chế",
            "Điểm chuẩn hóa đạt âm 4,0 và phản ánh tốc độ phục vụ nhanh vượt chuẩn của nhân viên quầy",
            "Điểm chuẩn hóa đạt dương 1,8 và chứng tỏ thời gian chờ không có sự khác biệt đáng kể nào",
        ],
        "exp_correct": "Đúng. Vì điểm chuẩn hóa (Z-Score) tính bằng `(9,3 - 4,5) / 1,2 = +4,0`, lớn hơn ngưỡng `3,0` nên là điểm dị biệt cực đoan cần kiểm tra sự cố quầy pha chế.",
        "exp_distractors": [
            "Sai. Vì hiệu số `9,3 - 4,5 = 4,8` chia cho `1,2` bằng `4,0` chứ không phải `2,4`, do đó đã vượt xa ngưỡng an toàn.",
            "Sai. Vì thời gian 9,3 phút lớn hơn trung bình 4,5 phút nên điểm chuẩn hóa mang dấu dương và thể hiện sự chậm trễ.",
            "Sai. Vì phép chia chuẩn xác ra `4,0` chứ không phải `1,8`, không thể coi thời gian trễ gấp đôi trung bình là bình thường.",
        ],
    },
    {
        "stem": "Khi phân tích mức độ ổn định doanh thu giữa hai chi nhánh Highlands Coffee, AI Agent tính được tại Quán A trung bình ngày đạt 30 triệu đồng với độ lệch chuẩn `SD` bằng 4,5 triệu đồng; tại Quán B trung bình ngày đạt 20 triệu đồng với `SD` bằng 7,6 triệu đồng. Dựa vào hệ số biến thiên `CV`, nhận định nào chính xác?",
        "correct": "Quán A có CV bằng 15% ổn định cao, còn Quán B có CV bằng 38% vượt ngưỡng 30% nên biến động lớn",
        "distractors": [
            "Quán A biến động mạnh hơn Quán B vì có doanh thu trung bình ngày cao hơn mười triệu đồng",
            "Cả hai quán đều có độ biến động thấp như nhau vì độ lệch chuẩn đều nhỏ hơn mười triệu đồng",
            "Quán B ổn định hơn Quán A vì có hệ số biến thiên CV nhỏ hơn mức hai mươi phần trăm chuẩn",
        ],
        "exp_correct": "Đúng. Vì `CV = (SD / Mean) * 100%`: Quán A có `CV = (4,5 / 30) * 100% = 15%` (ổn định), còn Quán B có `CV = (7,6 / 20) * 100% = 38% > 30%` (biến động rất mạnh).",
        "exp_distractors": [
            "Sai. Vì đánh giá độ biến động tương đối phải chia `SD` cho trung bình chứ không so sánh trực tiếp quy mô doanh thu trung bình.",
            "Sai. Vì so sánh độ lệch chuẩn tuyệt đối khi hai quán khác quy mô doanh thu sẽ bỏ sót mức dao động tương đối 38% của Quán B.",
            "Sai. Vì phép tính `(7,6 / 20) * 100%` bằng `38%` chứ không nhỏ hơn `20%`, Quán B phân tán mạnh hơn hẳn Quán A.",
        ],
    },
    {
        "stem": "Trong tệp `highlands_customer_revenue_sample.csv`, biến `member_tier` lưu trữ hạng thẻ thành viên theo trật tự quyền lợi tăng dần gồm Đồng, Bạc, Vàng, Kim cương (`Bronze`, `Silver`, `Gold`, `Diamond`). Khi lập kế hoạch EDA ở Giai đoạn 1, AI Agent phải phân loại thang đo và chọn kỹ thuật biểu diễn nào cho biến này?",
        "correct": "Xếp vào biến phân loại thứ bậc, tính tỷ lệ tích lũy phân tầng và vẽ biểu đồ thanh theo đúng bậc",
        "distractors": [
            "Xếp vào biến định lượng liên tục, tính trung bình cộng hạng thẻ và vẽ biểu đồ phân phối tần số",
            "Xếp vào biến chuỗi thời gian, tính đường trung bình động và vẽ biểu đồ đường theo các ngày",
            "Xếp vào biến định danh không thứ tự, sắp xếp ngẫu nhiên các hạng thẻ và tính phương sai mẫu",
        ],
        "exp_correct": "Đúng. Vì hạng hội viên có trật tự cao thấp rõ ràng (`Bronze < Silver < Gold < Diamond`) nên thuộc biến phân loại thứ bậc (Ordinal Categorical), cần giữ đúng thứ tự bậc khi trực quan hóa.",
        "exp_distractors": [
            "Sai. Vì khoảng cách giữa các hạng thẻ không phải đại lượng số thực đều nhau để cộng trung bình số học.",
            "Sai. Vì hạng thẻ hội viên phản ánh phân tầng khách hàng chứ không phải trục mốc thời gian liên tiếp.",
            "Sai. Vì xếp ngẫu nhiên như biến định danh sẽ làm đứt gãy mạch so sánh mức chi tiêu tăng dần từ hạng Đồng lên Kim cương.",
        ],
    },
    {
        "stem": "Khi chạy Giai đoạn 2 phân tích đơn biến trên cột `avg_order_value` của 50 khách hàng Highlands Coffee, công cụ trong môi trường cô lập trả về Trung bình cộng là 115.000 VNĐ, Trung vị là 95.000 VNĐ và Yếu vị là 85.000 VNĐ. Kết quả này cho phép xác định hình dạng phân phối và chọn đại lượng đại diện nào?",
        "correct": "Phân phối lệch phải do nhóm khách chi tiêu lớn kéo lên; nên chọn trung vị 95.000 VNĐ làm đại diện",
        "distractors": [
            "Phân phối đối xứng hình chuông hoàn hảo; nên dùng trung bình cộng 115.000 VNĐ cho mọi khách",
            "Phân phối lệch trái mạnh về phía giá trị thấp; nên lấy hiệu số trung bình trừ trung vị đại diện",
            "Dữ liệu bị lỗi tính toán nghiêm trọng vì trung bình cộng không bao giờ được lớn hơn trung vị",
        ],
        "exp_correct": "Đúng. Vì khi `Mean (115.000) > Median (95.000) > Mode (85.000)`, tập dữ liệu bị lệch phải (Right-skewed) bởi các hóa đơn lớn hạng Kim cương; Trung vị phản ánh chuẩn xác nhất giỏ hàng điển hình.",
        "exp_distractors": [
            "Sai. Vì trong phân phối chuẩn đối xứng thì trung bình cộng và trung vị phải xấp xỉ bằng nhau chứ không chênh tới 20.000 VNĐ.",
            "Sai. Vì phân phối lệch trái xảy ra khi `Mean < Median`, ngược lại hoàn toàn với số liệu đo được tại đây.",
            "Sai. Vì trong dữ liệu doanh thu bán lẻ thực tế, hiện tượng trung bình lớn hơn trung vị là hoàn toàn tự nhiên và phổ biến.",
        ],
    },
    {
        "stem": "Tại 15 quán Highlands Coffee trong 60 ngày, AI Agent đo lường mối quan hệ giữa nhiệt độ ngoài trời (`temp_celsius`, phân phối chuẩn) với sản lượng dòng trà sen vàng và thức uống đá xay, thu được hệ số tương quan Pearson `r = +0,76`. Diễn giải thống kê nào đúng với thang chuẩn?",
        "correct": "Hai biến có mối tương quan tuyến tính thuận ở mức độ mạnh do trị tuyệt đối của r đạt từ 0,7 trở lên",
        "distractors": [
            "Hai biến có mối tương quan tuyến tính nghịch ở mức trung bình khiến trời nóng làm giảm lượng bán",
            "Hai biến gần như độc lập không có liên hệ tuyến tính vì hệ số r vẫn nhỏ hơn mức một phẩy không",
            "Chứng minh tuyệt đối 100% rằng chỉ cần tăng nhiệt độ phòng máy lạnh thì khách sẽ mua gấp đôi",
        ],
        "exp_correct": "Đúng. Vì `r = +0,76 > 0` thể hiện chiều hướng thuận và `|r| = 0,76 >= 0,7` nằm trong ngưỡng tương quan tuyến tính mạnh theo thang đánh giá chuẩn.",
        "exp_distractors": [
            "Sai. Vì hệ số mang dấu dương (`+0,76`) biểu thị tương quan thuận (cùng chiều) chứ không phải tương quan nghịch.",
            "Sai. Vì mức `0,76` đã gần tiến tới `1,0` và vượt ngưỡng `0,7`, là mối liên hệ tuyến tính rất rõ nét chứ không phải độc lập.",
            "Sai. Vì hệ số tương quan chỉ đo độ gắn kết thống kê theo thời tiết ngoài trời, không đồng nghĩa nhân quả cơ học khi chỉnh máy lạnh.",
        ],
    },
    {
        "stem": "Cùng trên tập dữ liệu 60 ngày tại Highlands Coffee, phép tính tương quan Pearson giữa nhiệt độ ngoài trời và sản lượng nhóm Cà phê phin nóng cho kết quả `r = -0,62`. Chuyên viên DA cần giải thích con số này cho bộ phận Kế hoạch cung ứng nguyên liệu như thế nào?",
        "correct": "Tương quan nghịch mức trung bình khá: khi nhiệt độ tăng cao thì nhu cầu cà phê nóng có xu hướng giảm",
        "distractors": [
            "Phép tính bị lỗi công thức vì hệ số tương quan thống kê không bao giờ nhận giá trị mang dấu âm",
            "Tương quan thuận mức yếu: nhiệt độ ngoài trời tăng hay giảm đều làm sản lượng cà phê nóng tăng nhẹ",
            "Cần hủy bỏ ngay toàn bộ thực đơn cà phê nóng trên toàn quốc vì hệ số âm đồng nghĩa kinh doanh lỗ",
        ],
        "exp_correct": "Đúng. Vì hệ số Pearson nằm trong đoạn `[-1,0; +1,0]`; dấu âm (`-0,62`) thể hiện tương quan nghịch và độ lớn `0,62` nằm trong khoảng `[0,3; 0,7)` thuộc mức trung bình khá.",
        "exp_distractors": [
            "Sai. Vì hệ số tương quan hoàn toàn nhận giá trị âm từ `-1,0` đến `0` khi hai biến biến thiên ngược chiều nhau.",
            "Sai. Vì dấu âm thể hiện chiều hướng ngược nhau chứ không phải cùng tăng, và `0,62` không phải mức yếu (`< 0,3`).",
            "Sai. Vì dấu âm của `r` chỉ phản ánh xu hướng mùa vụ theo nhiệt độ chứ hoàn toàn không phải con số lỗ tài chính.",
        ],
    },
    {
        "stem": "Chuyên viên Highlands Coffee muốn đánh giá mối liên hệ đơn điệu giữa Hạng hội viên (`Bronze`, `Silver`, `Gold`, `Diamond`) và Chi tiêu khuyến mãi tháng (`promo_spend_vnd` bị lệch phải rất mạnh kèm nhiều điểm ngoại lai). Phương pháp đo lường mối quan hệ nào phù hợp nhất để giao cho AI Agent thực thi?",
        "correct": "Sử dụng hệ số tương quan hạng Spearman tính trên thứ hạng để kháng ngoại lai và hợp biến thứ bậc",
        "distractors": [
            "Sử dụng hệ số tương quan tuyến tính Pearson trực tiếp trên chữ cái tên hạng thẻ và số tiền thô",
            "Chỉ vẽ biểu đồ tròn cơ cấu bốn hạng thẻ mà bỏ qua hoàn toàn cột dữ liệu chi tiêu khuyến mãi",
            "Xóa bỏ toàn bộ nhóm khách hàng hạng Kim cương rồi ép các hạng còn lại về cùng một mức tiền",
        ],
        "exp_correct": "Đúng. Vì hệ số tương quan hạng Spearman quy đổi dữ liệu sang thứ hạng (Rank), xử lý chính xác cặp biến thứ bậc - định lượng lệch mạnh mà không bị méo bởi ngoại lai.",
        "exp_distractors": [
            "Sai. Vì Pearson đòi hỏi hai biến định lượng liên tục phân phối chuẩn và rất nhạy cảm trước dữ liệu lệch mạnh có ngoại lai.",
            "Sai. Vì biểu đồ tròn đơn biến chỉ mô tả tỷ trọng số lượng hội viên, không đo lường được mối quan hệ hai biến với chi tiêu.",
            "Sai. Vì xóa nhóm khách Kim cương làm mất phân khúc đóng góp doanh thu cao nhất và bóp méo kết luận nghiên cứu.",
        ],
    },
    {
        "stem": "Trong tệp `highlands_store_orders.csv`, cột Kênh mua hàng ghi nhận ba giá trị `'Tại quán'`, `'Mang đi'` và `'Giao hàng'`. Theo ma trận lựa chọn kỹ thuật EDA chuẩn mực, kiểu biến của trường này và phép thống kê mô tả trọng tâm cần áp dụng là gì?",
        "correct": "Thuộc biến phân loại định danh; thống kê trọng tâm là tần số, tỷ lệ phần trăm cơ cấu và yếu vị",
        "distractors": [
            "Thuộc biến định lượng rời rạc; thống kê trọng tâm là trung bình cộng và độ lệch chuẩn ba kênh",
            "Thuộc biến phân loại thứ bậc; bắt buộc gán điểm một, hai, ba để tính khoảng tứ phân vị IQR",
            "Thuộc biến định lượng liên tục; bắt buộc vẽ biểu đồ phân phối tần số chia thành hai mươi khoảng",
        ],
        "exp_correct": "Đúng. Vì ba kênh mua hàng phân biệt nhau về mặt tên gọi nghiệp vụ chứ không có thứ bậc cao thấp tự nhiên, thuộc biến định danh (Nominal Categorical), chỉ tính tần số, tỷ trọng % và yếu vị (Mode).",
        "exp_distractors": [
            "Sai. Vì tên kênh mua hàng là chuỗi phân loại định tính, không thể cộng chia trung bình cộng hay tính độ lệch chuẩn.",
            "Sai. Vì giữa `'Tại quán'`, `'Mang đi'` và `'Giao hàng'` không có quan hệ thứ bậc lớn nhỏ để tính phân vị `IQR`.",
            "Sai. Vì biểu đồ chia khoảng (Histogram) chỉ dành cho biến số liên tục như tổng tiền hoặc nhiệt độ môi trường.",
        ],
    },
    {
        "stem": "Ban Kiểm soát Nội bộ Highlands Coffee cấu hình kỹ năng phát hiện bất thường bằng Quy tắc nghiệp vụ (Domain Business Rules) song song với phương pháp thống kê. Trường hợp nào sau đây sẽ bị bắt giữ trực tiếp bởi Quy tắc nghiệp vụ dù giá trị tổng tiền hóa đơn chỉ ở mức 120.000 VNĐ bình thường?",
        "correct": "Một hóa đơn lẻ được thu ngân áp mã chiết khấu giảm giá tới 65%, vượt trần quy chế nội bộ 50%",
        "distractors": [
            "Một hóa đơn khách vãng lai mua hai ly trà sen vàng cỡ vừa vào lúc mười bốn giờ chiều thứ Ba",
            "Một hóa đơn thanh toán qua mã chuyển khoản ngân hàng có thời gian pha chế đúng ba phút rưỡi",
            "Một hóa đơn hội viên hạng Vàng sử dụng phiếu ưu đãi giảm giá đúng mười phần trăm theo chương trình",
        ],
        "exp_correct": "Đúng. Vì tổng tiền 120.000 VNĐ nằm gọn trong miền `IQR` nên phương pháp thống kê đơn biến trên doanh thu không báo động, nhưng tỷ lệ chiết khấu 65% vi phạm trần quy chế nội bộ 50%.",
        "exp_distractors": [
            "Sai. Vì mua 2 ly trà vào buổi chiều là giao dịch tiêu dùng hoàn toàn chuẩn mực tại chuỗi quán cà phê.",
            "Sai. Vì thời gian pha chế 3,5 phút nhanh gọn và nằm sâu trong ngưỡng vận hành tiêu chuẩn dưới 20 phút.",
            "Sai. Vì mức ưu đãi 10% cho hội viên hạng Vàng tuân thủ đúng chính sách tiếp thị ban hành của công ty.",
        ],
    },
    {
        "stem": "Sau khi khám phá thấy các đơn hàng buổi sáng (7 giờ - 9 giờ) tại Highlands Coffee có AOV chỉ 45.000 VNĐ do khách vội đi làm chỉ gọi 1 ly cà phê lẻ, chuyên viên DA cần viết một Giả thuyết kinh doanh chuẩn có thể kiểm chứng được (Testable Business Hypothesis). Phát biểu nào đạt đủ 4 thành phần chuẩn?",
        "correct": "Nếu mở bán gói bánh mì que kèm cà phê trước 9 giờ tại 50 quán văn phòng, AOV sáng sẽ tăng tối thiểu 25% sau 30 ngày POS",
        "distractors": [
            "Khách hàng buổi sáng tại Highlands Coffee thường đi làm rất vội nên ít khi chịu mua thêm bánh ngọt",
            "Công ty nên tìm cách cải thiện trải nghiệm buổi sáng để doanh thu các quán văn phòng ngày càng cao hơn",
            "Doanh thu buổi tối hiện cao gấp đôi buổi sáng chứng tỏ khách hàng Việt Nam chỉ thích uống trà buổi tối",
        ],
        "exp_correct": "Đúng. Vì phát biểu này hội tụ trọn vẹn cấu trúc chuẩn: Biến tác động (bán gói bánh mì + cà phê trước 9 giờ tại 50 quán), Chỉ số kỳ vọng (AOV sáng), Hướng và ngưỡng thay đổi (tăng >= 25%), Cơ sở kiểm chứng (dữ liệu POS 30 ngày).",
        "exp_distractors": [
            "Sai. Vì đây chỉ là câu mô tả nhận xét hiện trạng hành vi chứ chưa có biến can thiệp hay ngưỡng số liệu kiểm chứng.",
            "Sai. Vì lời khuyên chung chung 'ngày càng cao hơn' thiếu hoàn toàn chỉ số đo lường cụ thể, ngưỡng phần trăm và thời hạn thử nghiệm.",
            "Sai. Vì đây là sự suy diễn vội vã từ số liệu quá khứ chứ không phải giả thuyết thử nghiệm hành động kinh doanh mới.",
        ],
    },
    {
        "stem": "Trong quy trình 4 giai đoạn EDA trên Google Antigravity áp dụng cho Highlands Coffee, sau khi hoàn thành Giai đoạn 1 (Khảo sát cấu trúc & Kiểu dữ liệu), AI Agent bắt buộc chuyển sang thực hiện Giai đoạn 2 với nội dung trọng tâm nào trước khi xét tương quan cặp biến?",
        "correct": "Phân tích đơn biến nhằm đo độ tập trung, độ phân tán và nhận diện độ lệch của từng trường dữ liệu riêng lẻ",
        "distractors": [
            "Nhảy thẳng sang viết báo cáo đề xuất ngân sách tiếp thị năm tới mà bỏ qua thống kê các biến số",
            "Chạy ngay mô hình dự báo doanh số sáu tháng tiếp theo trên dữ liệu chưa rõ hình dạng phân phối",
            "Ghép nối ngẫu nhiên tất cả các cặp biến định danh vào công thức tính hệ số tương quan tuyến tính",
        ],
        "exp_correct": "Đúng. Vì Giai đoạn 2 (Univariate Analysis) bắt buộc khảo sát phân phối từng biến đơn lẻ trước; nhờ biết biến chuẩn hay lệch mới chọn đúng Pearson hay Spearman ở Giai đoạn 3.",
        "exp_distractors": [
            "Sai. Vì đề xuất ngân sách khi chưa phân tích đơn biến và đa biến là làm việc theo cảm tính, trái ngược quy trình EDA.",
            "Sai. Vì dự báo thuộc chặng phân tích nâng cao sau này, không phải Giai đoạn 2 của quy trình khám phá dữ liệu.",
            "Sai. Vì chưa hiểu kiểu biến và độ lệch mà tính tương quan bừa bãi trên biến định danh sẽ sinh ra kết quả vô nghĩa.",
        ],
    },
    {
        "stem": "Trên tệp dữ liệu 50 khách hàng mẫu của Highlands Coffee, cột Số lượng ly mua trên mỗi hóa đơn chỉ nhận các giá trị nguyên như `1, 2, 3, 4, 5` ly. Khi lập bảng phân loại biến số trong Kế hoạch EDA (EDA Blueprint), trường này thuộc loại nào và nên trực quan hóa bằng biểu đồ gì?",
        "correct": "Biến định lượng rời rạc; trực quan hóa rõ nhất bằng biểu đồ cột tần số theo từng mức số lượng ly",
        "distractors": [
            "Biến phân loại định danh; chỉ được vẽ biểu đồ bản đồ địa lý phân bổ theo từng tỉnh thành phố",
            "Biến định lượng liên tục nhận vô hạn số lẻ thập phân; bắt buộc vẽ đường cong mật độ trơn liên tục",
            "Biến văn bản tự do không có cấu trúc; không thể thực hiện bất kỳ phép đếm tần số thống kê nào",
        ],
        "exp_correct": "Đúng. Vì số ly đồ uống là con số đếm nguyên dương tách rời (không có 1,37 ly), thuộc biến định lượng rời rạc (Discrete Numerical), phù hợp nhất với biểu đồ cột tần số (Bar Chart).",
        "exp_distractors": [
            "Sai. Vì số lượng ly mang giá trị đại lượng toán học thực sự chứ không phải tên gọi địa lý để vẽ bản đồ.",
            "Sai. Vì khách không thể đặt lẻ phần thập phân của một ly nước nên đây không phải biến liên tục vô hạn.",
            "Sai. Vì các số nguyên `1..5` có cấu trúc toán học rất rõ ràng để tính tần số, trung vị và yếu vị.",
        ],
    },
    {
        "stem": "Khi áp dụng bộ tiêu chí 3 lớp kiểm chứng kết quả EDA của AI Agent tại Highlands Coffee, chuyên viên kiểm tra xem tổng tỷ trọng cơ cấu 3 kênh bán hàng có bằng đúng `100%` hay không và giá trị trung bình AOV có thỏa mãn `Min <= Mean <= Max` hay không. Đây là nội dung của lớp kiểm chứng nào?",
        "correct": "Lớp 1 kiểm tra tính khả thi và ràng buộc bất biến số học cơ bản của các bảng kết quả thống kê",
        "distractors": [
            "Lớp 3 thẩm định tính phù hợp văn hóa thưởng thức đồ uống của khách hàng theo từng vùng miền",
            "Bước phê duyệt ngân sách thuê mặt bằng mở quán mới của Hội đồng quản trị tập đoàn cuối năm",
            "Quy trình thiết kế nhận diện thương hiệu màu sắc ly giấy cho chiến dịch mùa lễ hội cuối năm",
        ],
        "exp_correct": "Đúng. Vì theo khung 3 lớp kiểm chứng tại Highlands Coffee, Lớp 1 rà soát các ràng buộc toán học hiển nhiên (`Tổng % = 100%`, `Min <= Mean <= Max`, `SD >= 0`) để bắt ngay sai số tính toán thô.",
        "exp_distractors": [
            "Sai. Vì Lớp 3 đánh giá ý nghĩa logic nghiệp vụ ngành đồ uống, còn ràng buộc `Min <= Mean <= Max` là kiểm tra số học Lớp 1.",
            "Sai. Vì đây là bước hậu kiểm chất lượng kỹ thuật số liệu của chuyên viên DA, không phải họp duyệt thuê mặt bằng.",
            "Sai. Vì kiểm tra tổng phần trăm thống kê không liên quan tới thiết kế mỹ thuật bao bì ly giấy.",
        ],
    },
    {
        "stem": "Trong báo cáo do AI Agent sinh ra cho Highlands Coffee có hai mệnh đề: (1) 'Hệ số tương quan Pearson giữa nhiệt độ và doanh số trà sen vàng là `r = +0,72`'; (2) 'Khách mua trà sen vàng tăng hoàn toàn là nhờ chiến dịch quảng cáo ngoài trời mới treo tuần trước'. Theo nguyên tắc phân định rạch ròi trong bài học, cách gắn nhãn nào đúng?",
        "correct": "Mệnh đề (1) là Kết quả thống kê thực chứng; mệnh đề (2) là Suy diễn của AI cần kiểm chứng thêm",
        "distractors": [
            "Cả hai mệnh đề (1) và (2) đều là Kết quả thống kê chắc chắn đúng một trăm phần trăm không cần xét lại",
            "Mệnh đề (1) là Suy diễn cảm tính của mô hình ngôn ngữ; mệnh đề (2) mới là Kết quả toán học từ công cụ",
            "Cả hai mệnh đề đều là dữ liệu lỗi cần đưa vào tệp cách ly và xóa khỏi báo cáo phương pháp luận",
        ],
        "exp_correct": "Đúng. Vì con số `r = +0,72` được tính tất định từ môi trường cô lập là Kết quả thống kê (Statistical Fact), còn việc quy kết nguyên nhân cho biển quảng cáo khi chưa có dữ liệu đối chứng là Suy diễn của AI (AI Inference).",
        "exp_distractors": [
            "Sai. Vì đồng nhất suy diễn chưa kiểm chứng ở mệnh đề (2) thành sự thật hiển nhiên sẽ dẫn tới phân bổ sai ngân sách quảng cáo.",
            "Sai. Vì đã đánh tráo ngược hoàn toàn bản chất giữa con số toán học thực chứng và lời bình luận suy đoán nguyên nhân.",
            "Sai. Vì mệnh đề (1) hoàn toàn chính xác, còn mệnh đề (2) chỉ cần gắn nhãn giả định để thu thập dữ liệu kiểm chứng tiếp.",
        ],
    },
    {
        "stem": "Rà soát tệp `highlands_store_daily_metrics.csv`, AI Agent gắn cờ ngày 14/11 tại quán `HL_ST_05` có doanh thu vọt lên 85 triệu đồng (vượt xa ngưỡng trên `37,75` triệu đồng). Đối chiếu ghi chú POS thấy đây là đơn đặt tiệc hội nghị của ngân hàng lân cận. Chuyên viên DA nên xử lý điểm ngoại lai này ra sao?",
        "correct": "Giữ nguyên chứng từ gốc, tách riêng khi tính trung bình ngày thường và gắn nhãn cơ hội khách hàng B2B",
        "distractors": [
            "Xóa vĩnh viễn dòng doanh thu 85 triệu đồng khỏi cơ sở dữ liệu vì làm xấu biểu đồ phân phối chuẩn",
            "Sửa hạ con số 85 triệu đồng xuống còn 22 triệu đồng cho ngang bằng với các ngày bán lẻ thông thường",
            "Kết luận ngay lập tức rằng thu ngân quán `HL_ST_05` đã gian lận nhập khống doanh thu để lĩnh thưởng",
        ],
        "exp_correct": "Đúng. Vì đây là điểm dị biệt mang bản chất cơ hội thương mại thật sự; cần tách khỏi mẫu ngày thường để không làm méo trung bình lẻ, đồng thời chuyển thông tin phát triển gói dịch vụ hội nghị B2B.",
        "exp_distractors": [
            "Sai. Vì xóa bỏ giao dịch thật làm hụt 85 triệu đồng doanh thu công ty và đánh mất tín hiệu thị trường B2B tiềm năng.",
            "Sai. Vì tự ý sửa giảm doanh thu thực thu trên sổ sách là hành vi sai phạm nghiêm trọng về tính toàn vẹn dữ liệu.",
            "Sai. Vì đã có chứng từ đặt tiệc ngân hàng hợp lệ trên POS, quy kết gian lận khi không đối chiếu ngữ cảnh là sai lầm.",
        ],
    },
    {
        "stem": "Ngược lại với trường hợp tăng vọt, vào ngày 28/11 quán `HL_ST_12` của Highlands Coffee chỉ đạt doanh thu 3,2 triệu đồng, rơi xuống thấp hơn ngưỡng dưới `6,95` triệu đồng của phương pháp `IQR`. Khi nhật ký vận hành ghi nhận khu vực phố đó bị ngập nước do mưa bão lớn, ý nghĩa quản trị của việc phát hiện điểm ngoại lai thấp này là gì?",
        "correct": "Giúp phân tách sự cố bất khả kháng do thời tiết khỏi việc đánh giá oan năng lực bán hàng của cửa hàng trưởng",
        "distractors": [
            "Là căn cứ trực tiếp để kỷ luật sa thải ngay quản lý quán `HL_ST_12` vì để doanh số tụt dưới ngưỡng dưới",
            "Chứng tỏ thực đơn đồ uống của toàn chuỗi Highlands Coffee đã lỗi thời trên phạm vi cả nước trong tháng",
            "Bắt buộc kế toán phải lấy doanh thu của quán khác bù sang để ngày 28/11 không còn hiện cảnh báo đỏ",
        ],
        "exp_correct": "Đúng. Vì nhận diện ngoại lai phía dưới kết hợp đối chiếu nhật ký vận hành giúp bóc tách rủi ro ngoại cảnh cục bộ (ngập bão), giúp đánh giá KPI nhân sự công bằng và chuẩn bị phương án bán giao hàng mùa mưa.",
        "exp_distractors": [
            "Sai. Vì sụt giảm do ngập lụt thiên tai là yếu tố khách quan bất khả kháng, kỷ luật nhân sự là quyết định cảm tính bất công.",
            "Sai. Vì sự cố chỉ diễn ra cục bộ 1 ngày tại 1 quán bị ngập, không phản ánh sức hấp dẫn thực đơn toàn quốc.",
            "Sai. Vì điều chuyển số liệu giả tạo giữa các quán làm sai lệch hạch toán tài chính của từng điểm kinh doanh.",
        ],
    },
    {
        "stem": "Để khảo sát xu hướng biến động lượng khách ghé Highlands Coffee theo các khung giờ từ 7 giờ sáng đến 22 giờ tối trong suốt các ngày trong tuần, chuyên viên nên yêu cầu AI Agent sử dụng loại biểu đồ trực quan hóa nào theo đúng ma trận kiểu biến chuỗi thời gian?",
        "correct": "Biểu đồ đường thể hiện rõ nhịp điệu lên xuống theo trình tự trục thời gian và chu kỳ cao điểm",
        "distractors": [
            "Biểu đồ tròn mười sáu miếng cắt rời rạc khiến người đọc không thể nhận ra quy luật tăng giảm theo giờ",
            "Chỉ in duy nhất một con số tổng số khách cả tuần mà ẩn hết sự khác biệt giữa giờ sáng và giờ tối",
            "Biểu đồ phân tán không nối đường với trục hoành xếp ngẫu nhiên thứ tự các giờ trong ngày làm việc",
        ],
        "exp_correct": "Đúng. Vì biến khung giờ và ngày là biến chuỗi thời gian (Temporal), sử dụng biểu đồ đường (Line Chart) giữ nguyên trật tự thời gian giúp nhận diện ngay các mốc giờ cao điểm sáng, trưa, tối.",
        "exp_distractors": [
            "Sai. Vì biểu đồ tròn quá nhiều lát cắt (16 giờ) rất rối mắt và làm đứt mạch liên tục của dòng thời gian.",
            "Sai. Vì một con số tổng gộp che lấp hoàn toàn quy luật giờ cao điểm cần thiết để xếp ca nhân viên pha chế.",
            "Sai. Vì đảo lộn ngẫu nhiên thứ tự các giờ trên trục hoành phá hủy hoàn toàn bản chất chuỗi thời gian của dữ liệu.",
        ],
    },
    # =========================================================================
    # CÂU 19 - 33: PHÂN TÍCH & CHẨN ĐOÁN (difficulty = 11)
    # =========================================================================
    {
        "stem": "Một chuyên viên tại Highlands Coffee thấy doanh thu trung bình cộng (Mean) trên mỗi hóa đơn của quán đạt 115.000 VNĐ nên đề xuất ngừng bán toàn bộ các món dưới 90.000 VNĐ vì cho rằng 'đa số khách hàng đều chi tiêu quanh mức 115.000 VNĐ'. Dựa trên số liệu Trung vị thực tế chỉ là 75.000 VNĐ, sai lầm thống kê cốt tử ở đây là gì?",
        "correct": "Bị đánh lừa bởi giá trị trung bình bị kéo lệch phải bởi ít đơn sỉ lớn, bỏ quên đại đa số khách phổ thông",
        "distractors": [
            "Tính sai công thức trung bình cộng vì trung bình luôn bắt buộc nhỏ hơn trung vị trong ngành đồ uống",
            "Đề xuất hoàn toàn hợp lý vì loại bỏ món dưới 90.000 VNĐ chắc chắn làm tăng gấp đôi lượng khách sáng",
            "Nhầm lẫn giữa biến phân loại định danh và biến chuỗi thời gian khi đọc báo cáo doanh thu cửa hàng",
        ],
        "exp_correct": "Đúng. Vì Trung vị 75.000 VNĐ cho biết có tới 50% tổng số đơn hàng nằm từ 75.000 VNĐ trở xuống; xóa sổ các món dưới 90.000 VNĐ dựa trên trung bình (Mean) bị kéo lệch sẽ đuổi mất quá nửa lượng khách cốt lõi của quán.",
        "exp_distractors": [
            "Sai. Vì khi phân phối lệch phải do đơn hàng lớn, trung bình cộng lớn hơn trung vị là đúng toán học chứ không phải tính sai.",
            "Sai. Vì khách buổi sáng chủ yếu mua ly lẻ 45.000 - 65.000 VNĐ, bỏ món dưới 90.000 VNĐ sẽ làm sụt giảm nặng lượng khách.",
            "Sai. Vì sai lầm nằm ở việc chọn sai thước đo đại diện cho biến định lượng lệch chứ không phải nhầm biến thời gian.",
        ],
    },
    {
        "stem": "Phân tích dữ liệu mùa hè tại Highlands Coffee cho thấy doanh số dòng đá xay tăng mạnh cùng lúc với số lượng vé bơi bán ra tại các hồ bơi thành phố (`r = +0,81`). Nếu mô hình ngôn ngữ kết luận 'Việc người dân đi bơi là nguyên nhân trực tiếp khiến họ ghé mua đá xay Highlands Coffee', đây là bẫy tư duy gì?",
        "correct": "Ngụy biện đồng nhất tương quan giả tạo với nhân quả khi bỏ sót biến nhiễu ẩn giấu là nắng nóng mùa hè",
        "distractors": [
            "Kết luận nhân quả chính xác tuyệt đối vì hệ số tương quan vượt 0,80 luôn chứng minh quan hệ sinh thành",
            "Lỗi tính toán số học trong môi trường cô lập vì hai ngành kinh doanh khác nhau không thể có r dương",
            "Hiện tượng phương sai bằng không thường gặp khi khảo sát dữ liệu chuỗi thời gian dưới sáu mươi ngày",
        ],
        "exp_correct": "Đúng. Vì cả doanh số đá xay lẫn lượng vé hồ bơi đều do biến can thiệp thứ ba (nhiệt độ nắng nóng oi bức) thúc đẩy cùng chiều, gây ra tương quan giả tạo (Spurious Correlation) chứ không phải nhân quả trực tiếp.",
        "exp_distractors": [
            "Sai. Vì dù `|r|` cao tới `0,81` hay `0,99` thì bản thân phép tính tương quan thống kê không bao giờ tự chứng minh chiều nhân quả.",
            "Sai. Vì hai chuỗi số cùng tăng vào mùa hè hoàn toàn tính ra `r = +0,81` đúng mặt đại số, lỗi nằm ở khâu diễn giải logic.",
            "Sai. Vì nếu phương sai bằng 0 thì biến không đổi và không xác định được hệ số tương quan chứ không ra `+0,81`.",
        ],
    },
    {
        "stem": "Khi kiểm tra dữ liệu tại các quán Highlands Coffee nằm trong trung tâm thương mại lớn, chuyên viên thấy vào các ngày thứ Bảy và Chủ nhật dù trời mưa mát (23 độ C), doanh số dòng thức uống đá xay vẫn cao vọt tương đương ngày nắng 36 độ C trong tuần. Phát hiện này đóng vai trò gì trong phân tích mối quan hệ?",
        "correct": "Nhận diện biến can thiệp ngày cuối tuần với lượng khách gia đình lớn làm thay đổi tác động thuần của nhiệt độ",
        "distractors": [
            "Chứng minh nhiệt độ thời tiết hoàn toàn không có bất kỳ ảnh hưởng nào tới nhu cầu đồ uống tại mọi quán",
            "Cho thấy dữ liệu ngày cuối tuần bị máy POS ghi sai nên phải xóa bỏ toàn bộ thứ Bảy và Chủ nhật khỏi mẫu",
            "Khẳng định trời mưa lạnh luôn làm khách hàng thích uống đá xay hơn trời nắng nóng ở tất cả địa điểm",
        ],
        "exp_correct": "Đúng. Vì biến loại ngày (Cuối tuần vs Ngày thường) và vị trí quán (Trung tâm thương mại có điều hòa) là biến can thiệp (Confounding Variables); tách lớp theo nhóm giúp tránh kết luận một chiều chỉ theo nhiệt độ.",
        "exp_distractors": [
            "Sai. Vì ở các ngày làm việc trong tuần và quán mặt phố, nhiệt độ vẫn tương quan thuận rất mạnh (`r = +0,76`) với đồ uống lạnh.",
            "Sai. Vì doanh thu cao vào cuối tuần tại trung tâm thương mại là hành vi tiêu dùng gia đình hoàn toàn thực tế, không phải lỗi POS.",
            "Sai. Vì suy diễn ngược chiều như vậy là hiểu sai hiệu ứng lưu lượng khách đi mua sắm cuối tuần thành sở thích trời lạnh.",
        ],
    },
    {
        "stem": "Để tìm các đơn hàng bất thường trên tập 10.000 hóa đơn Highlands Coffee vốn có phân phối lệch phải cực mạnh (nhiều đơn lẻ 49.000 VNĐ nhưng có vài đơn đặt tiệc công ty 15.000.000 VNĐ), một sinh viên chỉ dùng duy nhất quy tắc điểm chuẩn hóa `|Z-Score| > 3,0`. Hạn chế kỹ thuật nào dễ xảy ra nhất?",
        "correct": "Vài đơn cực lớn kéo phồng trung bình và độ lệch chuẩn khiến ngưỡng điểm Z bị đẩy cao làm lọt các ngoại lai vừa",
        "distractors": [
            "Phương pháp điểm chuẩn hóa Z sẽ gắn cờ nhầm toàn bộ các đơn bình thường 49.000 VNĐ thành ngoại lai cực đoan",
            "Công thức điểm chuẩn hóa Z không thể thực hiện phép trừ trên các con số tiền đồng lớn hơn một triệu đồng",
            "Phương pháp điểm chuẩn hóa Z luôn cho danh sách ngoại lai trùng khít 100% với phương pháp khoảng tứ phân vị IQR",
        ],
        "exp_correct": "Đúng. Vì cả trung bình (`Mean`) và độ lệch chuẩn (`SD`) trong công thức `Z-Score` đều không kháng ngoại lai; các đơn 15 triệu đồng làm `SD` phình to (hiệu ứng che lấp - Masking Effect), khiến nhiều đơn bất thường mức 1 - 2 triệu đồng có `|Z| < 3` bị bỏ sót.",
        "exp_distractors": [
            "Sai. Vì các đơn phổ thông 49.000 VNĐ nằm gần tâm đám đông nên có `|Z|` rất nhỏ, không bị gắn cờ vượt 3 độ lệch chuẩn.",
            "Sai. Vì phép trừ và chia đại số của `Z-Score` tính được trên mọi quy mô số thực không giới hạn hàng triệu hay hàng tỷ.",
            "Sai. Vì trên phân phối lệch mạnh, `IQR` dùng tứ phân vị kháng ngoại lai nên bắt giữ điểm dị biệt nhạy và khác biệt rõ so với `Z-Score`.",
        ],
    },
    {
        "stem": "Một thực tập sinh tại Highlands Coffee mã hóa cột Phương thức thanh toán thành số (`Tiền mặt = 1`, `Thẻ = 2`, `Ví điện tử = 3`, `Chuyển khoản QR = 4`), sau đó chạy hàm tính hệ số tương quan Pearson với cột Tổng tiền hóa đơn và báo cáo `r = +0,18`. Vì sao phép phân tích này hoàn toàn vô nghĩa về mặt thống kê?",
        "correct": "Gán con số tùy tiện cho biến định danh không thứ bậc khiến kết quả tương quan tuyến tính không mang ý nghĩa thật",
        "distractors": [
            "Do hệ số 0,18 còn nhỏ, chỉ cần nhân các mã số lên mười lần thành 10, 20, 30, 40 thì hệ số r sẽ tăng gấp mười",
            "Vì phương thức thanh toán bắt buộc phải dùng biểu đồ đường chuỗi thời gian mới tính được hệ số tương quan",
            "Do quên trừ đi khoảng tứ phân vị IQR trước khi gán mã số từ một đến bốn cho bốn phương thức thanh toán",
        ],
        "exp_correct": "Đúng. Vì phương thức thanh toán là biến định danh (Nominal); việc gán `1, 2, 3, 4` hoàn toàn quy ước (nếu đổi `Tiền mặt = 4, QR = 1` thì `r` đổi dấu ngay), nên tính tương quan tuyến tính trên mã định danh là sai nguyên lý thang đo.",
        "exp_distractors": [
            "Sai. Vì thứ nhất hệ số Pearson bất biến với phép nhân hằng số dương, thứ hai bản chất biến định danh vẫn không có khoảng cách số học.",
            "Sai. Vì phương thức thanh toán không phải biến thời gian nên vẽ biểu đồ đường cũng hoàn toàn sai kiểu biến.",
            "Sai. Vì biến định danh không có phân vị số học để tính `IQR`.",
        ],
    },
    {
        "stem": "Trước khi chạy khám phá dữ liệu cho chiến dịch mùa đông tại Highlands Coffee, trưởng phòng tiếp thị dặn chuyên viên: 'Hãy lọc riêng những quán nào có doanh số trà nóng tăng cao để chứng minh chiến dịch áp phích trà nóng của tôi rất thành công'. Hành vi này vi phạm cạm bẫy nhận thức nào trong EDA?",
        "correct": "Rơi vào thiên vị xác nhận khi cố tình chọn lọc dữ liệu ủng hộ định kiến sẵn có và lờ đi bằng chứng ngược chiều",
        "distractors": [
            "Áp dụng đúng phương pháp phân rã đa chiều chuẩn mực để tiết kiệm thời gian tính toán cho môi trường cô lập",
            "Tuân thủ chặt chẽ quy trình bốn giai đoạn khám phá dữ liệu khách quan trên toàn bộ mạng lưới bảy trăm quán",
            "Thực hiện đúng kỹ thuật lấy mẫu ngẫu nhiên phân tầng đại diện trung thực cho toàn bộ chuỗi cửa hàng",
        ],
        "exp_correct": "Đúng. Vì chỉ nhặt ra các quán tăng để ca ngợi và cố tình giấu các quán treo áp phích nhưng doanh số vẫn giảm là biểu hiện điển hình của thiên vị xác nhận (Confirmation Bias), làm sai lệch hoàn toàn kết luận EDA.",
        "exp_distractors": [
            "Sai. Vì khoan sâu đa chiều khách quan phải khảo sát cả nhóm tăng lẫn nhóm giảm chứ không che giấu dữ liệu bất lợi.",
            "Sai. Vì EDA khách quan đòi hỏi khảo sát toàn diện phân phối thực tế trước khi rút ra giả thuyết chứ không bóp méo mẫu.",
            "Sai. Vì chọn có chủ đích những quán có kết quả tốt (Cherry-picking) đối lập hoàn toàn với lấy mẫu ngẫu nhiên khoa học.",
        ],
    },
    {
        "stem": "Một nhóm sinh viên viết giả thuyết kinh doanh cho Highlands Coffee như sau: 'Nếu cải thiện chất lượng phục vụ tại quầy tốt hơn thì khách hàng sẽ hài lòng hơn và doanh thu quán có thể tăng lên trong tương lai'. Vì sao giả thuyết này bị đánh giá KHÔNG đạt chuẩn giả thuyết kiểm chứng được?",
        "correct": "Thiếu biến tác động cụ thể, không định lượng ngưỡng thay đổi mục tiêu và không có khung thời gian đo lường",
        "distractors": [
            "Câu văn quá dài và sử dụng từ nối 'Nếu... thì...' vốn bị cấm trong quy chuẩn phân tích dữ liệu kinh doanh",
            "Ngành kinh doanh đồ uống không bao giờ đo lường được thời gian phục vụ hay doanh thu qua hệ thống máy POS",
            "Giả thuyết kinh doanh chuẩn bắt buộc chỉ được đề cập tới việc cắt giảm nhân sự chứ không bàn về dịch vụ",
        ],
        "exp_correct": "Đúng. Vì các cụm từ 'tốt hơn', 'hài lòng hơn', 'có thể tăng trong tương lai' hoàn toàn mơ hồ; thiếu hành động đo được (như giảm thời gian chờ xuống dưới 3 phút), thiếu ngưỡng KPI (tăng 15%) và thiếu thời hạn kiểm chứng (30 ngày).",
        "exp_distractors": [
            "Sai. Vì cấu trúc 'Nếu [X], thì [Y]...' chính là khung chuẩn mực bắt buộc của một giả thuyết kinh doanh kiểm chứng được.",
            "Sai. Vì hệ thống POS và khảo sát khách hàng hoàn toàn đo được chính xác từng giây phục vụ và từng đồng doanh thu.",
            "Sai. Vì giả thuyết kinh doanh áp dụng cho mọi sáng kiến sản phẩm, giá, kênh bán và vận hành dịch vụ.",
        ],
    },
    {
        "stem": "Khi kiểm tra bảng thống kê mô tả do một kịch bản lỗi xuất ra cho Highlands Coffee, chuyên viên phát hiện dòng báo cáo ghi: `Min = 39.000 VNĐ`, `Q1 = 55.000 VNĐ`, `Median = 79.000 VNĐ`, `Q3 = 68.000 VNĐ`, `Max = 450.000 VNĐ`. Bạn phát hiện ngay mâu thuẫn toán học vô lý ở điểm nào?",
        "correct": "Giá trị phân vị thứ 75 (`Q3 = 68.000`) không bao giờ được nhỏ hơn giá trị trung vị (`Median = 79.000`)",
        "distractors": [
            "Giá trị lớn nhất (`Max = 450.000`) không được phép cao gấp mười lần giá trị nhỏ nhất trong cùng một tệp",
            "Giá trị phân vị thứ 25 (`Q1 = 55.000`) bắt buộc phải bằng trung bình cộng của giá trị nhỏ nhất và trung vị",
            "Mọi chỉ số phân vị của hóa đơn đồ uống đều phải chia hết cho mười nghìn đồng mới hợp lệ về mặt thống kê",
        ],
        "exp_correct": "Đúng. Vì theo định nghĩa hàm phân vị không giảm trên tập dữ liệu đã sắp xếp tăng dần, luôn phải thỏa mãn bất đẳng thức `Min <= Q1 <= Median (Q2) <= Q3 <= Max`; việc `Q3 < Median` chứng tỏ gán nhầm cột hoặc bịa số.",
        "exp_distractors": [
            "Sai. Vì trong bán lẻ đồ uống, một đơn nhóm lớn 450.000 VNĐ gấp hơn 10 lần đơn 1 ly 39.000 VNĐ là hoàn toàn bình thường.",
            "Sai. Vì phân vị phụ thuộc mật độ điểm dữ liệu thực tế chứ không bắt buộc `Q1` phải nằm chính giữa khoảng cách số học `Min` và `Median`.",
            "Sai. Vì sau khi áp mã giảm giá phần trăm, giá trị hóa đơn lẻ hàng nghìn đồng là hoàn toàn hợp lệ.",
        ],
    },
    {
        "stem": "Tại một quán Highlands Coffee mới khai trương được đúng 4 ngày (tập dữ liệu chỉ có 4 quan sát doanh thu ngày), một nhân viên chạy hàm tính hệ số tương quan giữa nhiệt độ và doanh thu rồi kết luận chắc nịch cho kế hoạch nhập kho cả năm. Rủi ro phương pháp luận lớn nhất ở đây là gì?",
        "correct": "Cỡ mẫu 4 ngày quá nhỏ gây biến động ngẫu nhiên cực lớn, hoàn toàn không đủ độ tin cậy để khái quát hóa cả năm",
        "distractors": [
            "Bốn ngày đầu khai trương luôn phản ánh chính xác nhất hành vi ổn định dài hạn của khách hàng quanh năm",
            "Hệ số tương quan tính trên bốn điểm dữ liệu luôn bằng không nên không thể ra bất kỳ con số khác không nào",
            "Môi trường tính toán cô lập tự động từ chối thực hiện phép cộng nếu tệp dữ liệu có ít hơn một nghìn dòng",
        ],
        "exp_correct": "Đúng. Vì cỡ mẫu quá nhỏ (`n = 4`) lại rơi đúng dịp khuyến mãi khai trương đặc biệt khiến hệ số tương quan cực kỳ nhiễu và thiếu ý nghĩa thống kê, không thể ngoại suy cho chu kỳ 4 mùa cả năm.",
        "exp_distractors": [
            "Sai. Vì tuần khai trương thường có hiệu ứng tò mò và giảm giá mạnh, khác xa nhịp tiêu dùng bình ổn thường ngày.",
            "Sai. Vì về mặt đại số 4 điểm vẫn tính ra một con số `r` khác 0 (thậm chí rất cao do ngẫu nhiên), chính điều đó mới dễ đánh lừa người đọc.",
            "Sai. Vì công cụ tính toán vẫn chạy bình thường trên 4 dòng, nên trách nhiệm thẩm định cỡ mẫu thuộc về tư duy phản biện của DA.",
        ],
    },
    {
        "stem": "Khi phân tích mối quan hệ giữa Thời gian chờ lấy nước và Điểm hài lòng khách hàng (thang 1 đến 5 sao) tại Highlands Coffee, biểu đồ phân tán cho thấy khi chờ dưới 5 phút điểm giữ ổn định gần 5 sao, nhưng từ phút thứ 8 trở đi điểm hài lòng tụt dốc rất gắt theo đường cong phi tuyến. Vì sao chỉ nhìn hệ số Pearson có thể đánh giá thấp mức độ nghiêm trọng?",
        "correct": "Pearson chỉ đo độ thẳng tuyến tính nên bị giảm độ lớn trước quan hệ cong gãy khúc có ngưỡng chịu đựng",
        "distractors": [
            "Hệ số Pearson luôn biến đổi mọi mối quan hệ nghịch chiều thành con số dương bằng đúng một phẩy không",
            "Biến thời gian chờ tính bằng phút là biến định danh nên không thể đặt lên trục hoành biểu đồ phân tán",
            "Điểm hài lòng khách hàng giảm mạnh khi chờ lâu chứng tỏ khách hàng thích đứng xếp hàng lâu hơn tại quầy",
        ],
        "exp_correct": "Đúng. Vì Pearson đo mức độ khớp với một đường thẳng duy nhất; khi dữ liệu đi ngang ở đoạn `< 5` phút rồi gãy gập phi tuyến ở `> 8` phút, hệ số hạng Spearman kết hợp biểu đồ phân tán (Scatter Plot) sẽ bóc tách ngưỡng gãy tốt hơn hẳn.",
        "exp_distractors": [
            "Sai. Vì khi xu hướng chung đi xuống, Pearson vẫn mang dấu âm chứ không bao giờ biến thành `+1,0`.",
            "Sai. Vì thời gian chờ đo bằng số phút là biến định lượng liên tục chuẩn mực, hoàn toàn vẽ được trên trục hoành.",
            "Sai. Vì điểm hài lòng tụt dốc khi thời gian chờ tăng phản ánh sự bức xúc của khách khi phải đợi quá ngưỡng 8 phút.",
        ],
    },
    {
        "stem": "Một chuyên viên cấu hình AI Agent tự động xóa sạch mọi dòng giao dịch tại Highlands Coffee có tổng thanh toán nằm ngoài khoảng `[Q1 - 1,5 * IQR; Q3 + 1,5 * IQR]` trước khi tính tổng doanh thu tháng báo cáo cho Phòng Tài chính. Sai lầm nghiêm trọng của quy trình này là gì?",
        "correct": "Dùng quy tắc lọc ngoại lai thống kê để cắt bỏ giao dịch thật làm báo cáo tổng doanh thu tài chính bị hụt nặng",
        "distractors": [
            "Giúp tổng doanh thu trên báo cáo tài chính khớp chính xác hơn với số tiền thực thu trong tài khoản ngân hàng",
            "Làm cho giá trị trung bình cộng và trung vị sau khi cắt bỏ bị lệch xa nhau gấp ba lần so với tệp gốc",
            "Chỉ xóa các dòng có giá trị bằng không đồng nên hoàn toàn không làm thay đổi tổng doanh thu của chuỗi quán",
        ],
        "exp_correct": "Đúng. Vì hàng rào `IQR` trong EDA dùng để gắn cờ khảo sát phân phối và tách nhóm phân tích hành vi, nghiêm cấm xóa các đơn hàng lớn hợp lệ khi cộng tổng doanh thu kế toán toàn công ty.",
        "exp_distractors": [
            "Sai. Vì tiền các đơn nhóm lớn đã thu vào ngân hàng, nếu cắt bỏ trên báo cáo sẽ gây chênh lệch thiếu hàng tỷ đồng khi đối chiếu.",
            "Sai. Vì cắt bỏ phần đuôi lệch phải thực chất làm trung bình (Mean) và trung vị (Median) xích lại gần nhau hơn, nhưng làm sai tổng doanh thu thật.",
            "Sai. Vì các đơn vượt ngưỡng trên `Q3 + 1,5 * IQR` chính là những đơn có giá trị tiền cao nhất trong tháng.",
        ],
    },
    {
        "stem": "So sánh hai quán Highlands Coffee có cùng mức doanh thu trung bình 25 triệu đồng/ngày và cùng khoảng `IQR` là 6 triệu đồng, nhưng biểu đồ phân phối tần số (Histogram) của Quán X có một đỉnh tập trung ở giữa, còn Quán Y lại có hai đỉnh tách biệt rõ rệt ở mức 14 triệu (ngày thường) và 38 triệu (cuối tuần). Bài học phân tích nào rút ra từ đây?",
        "correct": "Chỉ nhìn con số tóm tắt mà bỏ qua biểu đồ phân phối sẽ làm lọt cấu trúc hai chế độ hoạt động khác biệt của quán",
        "distractors": [
            "Hai quán có cùng trung bình và cùng IQR chắc chắn có hành vi khách hàng giống hệt nhau ở mọi ngày trong tuần",
            "Biểu đồ có hai đỉnh luôn là dấu hiệu tệp dữ liệu bị hỏng định dạng CSV nên cần phải hủy bỏ kết quả",
            "Cần gộp chung ngày thường và cuối tuần của Quán Y để đặt định mức nhân sự pha chế bằng nhau suốt bảy ngày",
        ],
        "exp_correct": "Đúng. Vì phân phối hai đỉnh (Bimodal Distribution) ở Quán Y cho thấy sự tồn tại của hai tập khách/nhịp điệu hoàn toàn khác nhau (ngày thường vắng, cuối tuần đông gấp gần 3 lần); chỉ xem trung bình (Mean) và `IQR` sẽ bỏ sót đặc tính sống còn này khi xếp ca nhân sự.",
        "exp_distractors": [
            "Sai. Vì các tập dữ liệu có hình dạng phân phối khác hẳn nhau vẫn có thể trùng trung bình (Mean) và `IQR`.",
            "Sai. Vì phân phối hai đỉnh phản ánh trung thực hai chế độ tiêu dùng thực tế tại khu vui chơi cuối tuần, không phải lỗi hỏng tệp.",
            "Sai. Vì xếp nhân sự cào bằng 25 triệu/ngày cho Quán Y sẽ gây thừa người ngày thường và quá tải nghiêm trọng dịp cuối tuần.",
        ],
    },
    {
        "stem": "Trong báo cáo gửi Ban Giám đốc Highlands Coffee, AI Agent viết: 'Tần suất ghé quán tháng `visit_frequency_month` tương quan thuận với chi tiêu khuyến mãi `promo_spend_vnd` (`r = +0,64`), suy ra phát càng nhiều mã giảm giá thì khách càng trung thành'. Điểm yếu logic cần phản biện trước khi duyệt nhận định này là gì?",
        "correct": "Chưa kiểm định chiều nhân quả ngược: có thể chính khách vốn hay ghé quán nên tự nhiên tích lũy nhiều lượt dùng mã hơn",
        "distractors": [
            "Hệ số dương 0,64 biểu thị tương quan nghịch nên phát thêm mã giảm giá sẽ làm khách ngừng đến quán ngay",
            "Hai biến tần suất ghé thăm và chi tiêu khuyến mãi đều là biến định danh nên không thể tính tương quan",
            "Mức tương quan 0,64 nhỏ hơn không phẩy bảy nên đồng nghĩa hai biến hoàn toàn độc lập bằng không",
        ],
        "exp_correct": "Đúng. Vì đây là bẫy nhân quả hai chiều (Reverse Causality): khách hàng quen đi uống 20 lần/tháng đương nhiên có nhiều hóa đơn áp mã hơn khách vãng lai đi 1 lần, chưa chắc mã giảm giá là nguyên nhân tạo ra lòng trung thành thực chất.",
        "exp_distractors": [
            "Sai. Vì dấu dương `+0,64` biểu thị hai biến tăng cùng chiều chứ không phải tương quan nghịch.",
            "Sai. Vì số lần ghé thăm và số tiền khuyến mãi đều là biến định lượng đo đếm được bằng con số.",
            "Sai. Vì `0,64` nằm ở cận trên của mức tương quan trung bình khá (`0,3 <= |r| < 0,7`), không hề bằng 0.",
        ],
    },
    {
        "stem": "Khi thực hiện Lớp 2 trong bộ tiêu chí 3 lớp kiểm chứng kết quả EDA của AI Agent tại Highlands Coffee (đối soát với dữ liệu thô bằng truy vấn mẫu), chuyên viên phát hiện bảng báo cáo ghi quán `HL_ST_09` có 12 đơn ngoại lai nhưng truy vấn trực tiếp trên tệp CSV chỉ ra đúng 3 đơn. Nguyên nhân nào cần khoanh vùng ngay?",
        "correct": "AI Agent đã nhầm ngưỡng lọc trong kịch bản hoặc tự sinh văn bản tóm tắt lệch khỏi kết quả chạy thực tế",
        "distractors": [
            "Tệp dữ liệu CSV gốc tự động xóa bớt chín đơn ngoại lai trong lúc chuyên viên mở tệp kiểm tra",
            "Con số 12 đơn của mô hình ngôn ngữ luôn đáng tin cậy hơn kết quả đếm trực tiếp trên tệp dữ liệu gốc",
            "Sai lệch giữa 12 đơn và 3 đơn là sai số làm tròn tự nhiên không cần điều chỉnh trước khi xuất bản",
        ],
        "exp_correct": "Đúng. Vì truy vấn độc lập trên dữ liệu gốc là thước đo đối chứng chuẩn xác nhất; chênh lệch 12 so với 3 chứng tỏ kịch bản của Agent dùng sai điều kiện lọc (như quên nhóm theo mã quán) hoặc mô hình tóm tắt sai kết quả đầu ra.",
        "exp_distractors": [
            "Sai. Vì đọc kiểm tra tệp CSV ở chế độ chỉ đọc không bao giờ tự làm biến mất 9 dòng bản ghi.",
            "Sai. Vì trong kiểm toán dữ liệu, kết quả truy vấn tất định trên tệp nguồn luôn là chuẩn gốc để bác bỏ số ảo của AI.",
            "Sai. Vì lệch gấp 4 lần số lượng điểm dị biệt (12 so với 3) là lỗi sai số liệu nghiêm trọng, không phải làm tròn.",
        ],
    },
    {
        "stem": "Một chuyên viên tại Highlands Coffee dùng giá trị Yếu vị (Mode) để báo cáo doanh thu trung bình ngày của một quán cà phê vì nghĩ yếu vị là đại lượng phổ biến nhất, kết quả trả về không có giá trị lặp lại hoặc trả về một con số ngẫu nhiên thấp nhất do doanh thu lẻ tới từng nghìn đồng không ngày nào trùng ngày nào. Lỗi chọn công cụ thống kê ở đây là gì?",
        "correct": "Dùng yếu vị cho biến định lượng liên tục ít trùng giá trị thay vì dùng trung vị hoặc trung bình cộng",
        "distractors": [
            "Doanh thu ngày của quán cà phê là biến phân loại thứ bậc nên bắt buộc chỉ được vẽ biểu đồ tròn",
            "Hàm tính yếu vị trong môi trường cô lập bị hỏng vì mọi tập số thực luôn phải có ít nhất mười giá trị trùng nhau",
            "Chỉ cần nhân toàn bộ doanh thu ngày với một hằng số lẻ bất kỳ thì yếu vị sẽ lập tức xuất hiện ở chính giữa",
        ],
        "exp_correct": "Đúng. Vì Yếu vị (Mode) phù hợp nhất cho biến phân loại định danh hoặc biến rời rạc ít mức giá trị (như số ly `1, 2, 3`); với doanh thu ngày liên tục chi tiết đến hàng nghìn đồng hầu như mọi ngày đều khác nhau, yếu vị mất ý nghĩa đại diện.",
        "exp_distractors": [
            "Sai. Vì doanh thu ngày tính bằng tiền đồng là biến định lượng liên tục chứ không phải biến phân loại thứ bậc.",
            "Sai. Vì trong tập số thực liên tục việc các quan sát đôi một khác nhau là hoàn toàn bình thường, không phải lỗi hàm.",
            "Sai. Vì nhân hằng số khác 0 không tạo thêm sự trùng lặp giữa các con số vốn đã khác nhau.",
        ],
    },
    # =========================================================================
    # CÂU 34 - 45: SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6)
    # =========================================================================
    {
        "stem": "Bạn được giao thiết kế gói kỹ năng tự động hóa quy trình EDA 4 giai đoạn (`eda_workflow_skill`) trên Google Antigravity cho chuỗi Highlands Coffee. Luồng điều phối tuần tự nào đảm bảo tính khoa học và tự động chọn đúng phương pháp thống kê nhất?",
        "correct": "Quét lược đồ phân loại kiểu biến, đo phân phối và độ lệch đơn biến, chọn tương quan phù hợp rồi xuất giả thuyết",
        "distractors": [
            "Viết giả thuyết kinh doanh trước tiên, sau đó mới đọc tệp dữ liệu để lọc lấy những dòng khớp giả thuyết",
            "Áp dụng đồng loạt trung bình cộng và hệ số Pearson cho tất cả mọi cột văn bản lẫn cột số trong tệp",
            "Xóa toàn bộ các dòng có giá trị lớn hơn trung vị rồi xuất thẳng biểu đồ tròn cho Ban Giám đốc duyệt",
        ],
        "exp_correct": "Đúng. Vì thiết kế tuần tự 4 giai đoạn cho phép kết quả bước trước dẫn dắt bước sau: biết kiểu biến mới thống kê đơn biến đúng, biết độ lệch mới chọn chuẩn giữa `Mean/SD + Pearson` hay `Median/IQR + Spearman`, cuối cùng mới đúc kết giả thuyết thực chứng.",
        "exp_distractors": [
            "Sai. Vì đặt kết luận trước rồi bóp dữ liệu theo sau là quy trình ngược phản khoa học, dẫn thẳng tới thiên vị xác nhận.",
            "Sai. Vì áp trung bình cộng và Pearson cho cột văn bản định danh sẽ gây lỗi thực thi hoặc cho kết quả vô nghĩa.",
            "Sai. Vì cắt bỏ 50% dữ liệu trên trung vị sẽ phá hủy hoàn toàn phân phối thực của tệp giao dịch.",
        ],
    },
    {
        "stem": "Nhằm ngăn chặn triệt để rủi ro mô hình ngôn ngữ đưa các suy diễn cảm tính không có căn cứ vào Báo cáo EDA trình Ban Điều hành Highlands Coffee, bạn nên thiết kế cấu trúc ràng buộc đầu ra nào cho AI Agent?",
        "correct": "Tách riêng mục Kết quả thống kê trích dẫn mã chạy cô lập và mục Giả thuyết suy diễn gắn nhãn mức cần kiểm chứng",
        "distractors": [
            "Trộn lẫn các con số tính toán và lời suy đoán nguyên nhân vào chung một đoạn văn xuôi không trích nguồn",
            "Cấm AI Agent đề xuất bất kỳ giả thuyết kinh doanh nào và chỉ cho phép in ra ma trận số thập phân thô",
            "Yêu cầu AI Agent xóa bỏ mọi từ ngữ mang tính thận trọng để mọi phỏng đoán đều nghe thật quyết đoán",
        ],
        "exp_correct": "Đúng. Vì thiết kế tách bạch hai vùng (Statistical Facts có bằng chứng Sandbox vs Hypotheses/AI Inferences có gắn nhãn kiểm chứng và kiểm soát biến nhiễu) vừa bảo vệ tính liêm chính khoa học vừa giữ trọn giá trị gợi mở sáng kiến kinh doanh.",
        "exp_distractors": [
            "Sai. Vì viết trộn lẫn không ranh giới khiến người đọc cấp quản lý dễ nhầm lẫn phỏng đoán của AI thành sự thật đã chứng minh.",
            "Sai. Vì Giai đoạn 4 của EDA đòi hỏi hình thành giả thuyết kinh doanh kiểm chứng được làm đầu vào cho chẩn đoán.",
            "Sai. Vì dùng ngôn từ khẳng định tuyệt đối cho một suy diễn chưa kiểm chứng là bẫy quản trị rủi ro nghiêm trọng.",
        ],
    },
    {
        "stem": "Tại Highlands Coffee, các giao dịch bất thường vừa có thể là cơ hội vàng (đơn tiệc doanh nghiệp B2B lớn), vừa có thể là rủi ro gian lận (thu ngân tự áp chiết khấu 70%) hoặc sự cố hạ tầng (mất điện, ngập nước). Bạn cần thiết kế kiến trúc phân loại cho kỹ năng `anomaly_hypothesis_generator` như thế nào?",
        "correct": "Kết hợp hàng rào IQR, điểm chuẩn hóa Z và quy tắc nghiệp vụ để tách thành nhánh Cơ hội B2B và Rủi ro vận hành",
        "distractors": [
            "Dùng một ngưỡng cắt duy nhất trên cột tổng tiền để xóa bỏ tự động mọi điểm nằm ngoài khoảng trung bình",
            "Bỏ qua toàn bộ các đơn có doanh thu thấp đột biến vì chỉ những đơn giá trị cao mới đáng để phân tích",
            "Gộp chung đơn đặt tiệc ngân hàng và đơn lạm dụng chiết khấu vào cùng danh sách vi phạm kỷ luật cửa hàng",
        ],
        "exp_correct": "Đúng. Vì kiến trúc đa tầng vừa bắt được dị biệt phân phối (`IQR`/`Z-Score`) vừa bắt được vi phạm quy chế (chiết khấu `> 50%`), sau đó phân nhánh ngữ cảnh thành Cơ hội tăng trưởng cần nhân rộng và Rủi ro sự cố cần khắc phục.",
        "exp_distractors": [
            "Sai. Vì xóa tự động làm mất cơ hội phát triển mảng khách hàng doanh nghiệp và bỏ lọt hành vi gian lận chiết khấu.",
            "Sai. Vì doanh thu sụt giảm đột biến dưới ngưỡng dưới `IQR` là tín hiệu cảnh báo sự cố vận hành, đứt hàng hoặc hỏng máy tại quán.",
            "Sai. Vì đánh đồng hợp đồng thương mại lớn với vi phạm kỷ luật làm sai lệch hoàn toàn định hướng hành động của các phòng ban.",
        ],
    },
    {
        "stem": "Dữ liệu khám phá tại cụm quán Highlands Coffee gần các tòa nhà văn phòng Quận 1 cho thấy khung giờ 7:30 - 8:30 sáng có lượng khách đặt mang đi tăng đột biến nhưng thời gian chờ trung bình vọt lên 11 phút khiến nhiều khách hủy đơn. Thiết kế giả thuyết kinh doanh kiểm chứng được nào tối ưu nhất để đề xuất thử nghiệm?",
        "correct": "Nếu mở làn nhận nhanh riêng cho đơn đặt trước qua ứng dụng tại 10 quán Quận 1, thời gian chờ sáng sẽ giảm tối thiểu 35% trong 30 ngày",
        "distractors": [
            "Nếu tăng giá bán cà phê buổi sáng thêm năm mươi phần trăm thì lượng khách xếp hàng sẽ giảm bớt cho đỡ đông",
            "Cần nhắc nhở nhân viên pha chế cố gắng làm việc nhanh tay hơn nữa để khách hàng cảm thấy vui vẻ mỗi sáng",
            "Đóng cửa tính năng đặt hàng trên ứng dụng di động từ bảy giờ đến chín giờ sáng tại toàn bộ các quán văn phòng",
        ],
        "exp_correct": "Đúng. Vì giải pháp làn nhận hàng ưu tiên (Priority Pickup Lane) giải quyết trúng điểm nghẽn ùn tắc quầy sáng, đồng thời phát biểu đầy đủ 4 thành tố chuẩn: hành động tại 10 quán, chỉ số thời gian chờ, ngưỡng giảm `>= 35%` và kỳ đo 30 ngày POS.",
        "exp_distractors": [
            "Sai. Vì tăng giá sốc 50% để đuổi khách đi ngược hoàn toàn mục tiêu tăng trưởng doanh thu và giữ chân khách hàng thân thiết.",
            "Sai. Vì lời nhắc nhở định tính thiếu giải pháp quy trình cụ thể và không có bất kỳ ngưỡng số liệu hay thời hạn kiểm chứng nào.",
            "Sai. Vì khóa ứng dụng giờ cao điểm sáng sẽ đánh mất lượng lớn doanh thu số hóa của dân văn phòng sang tay đối thủ.",
        ],
    },
    {
        "stem": "Khi xây dựng quy tắc tự động lựa chọn cặp đại lượng thống kê mô tả trong môi trường cô lập (Sandbox) cho mọi cột định lượng bất kỳ tại Highlands Coffee, thuật toán rẽ nhánh nào giúp báo cáo luôn chọn đúng thước đo đại diện?",
        "correct": "Kiểm tra độ lệch và ngoại lai; nếu chuẩn đối xứng dùng trung bình và SD, nếu lệch mạnh ưu tiên trung vị và IQR",
        "distractors": [
            "Luôn chỉ xuất duy nhất giá trị trung bình cộng và xóa bỏ trung vị ở mọi trường hợp để bảng số liệu ngắn gọn",
            "Chọn ngẫu nhiên lúc thì dùng trung bình, lúc thì dùng yếu vị tùy theo thứ tự chữ cái tên cột dữ liệu",
            "Lấy trung bình cộng cộng thêm khoảng tứ phân vị rồi chia đôi để tạo ra một chỉ số tổng hợp tự chế mới",
        ],
        "exp_correct": "Đúng. Vì kiểm tra độ lệch phân phối (Skewness) và tỷ lệ ngoại lai tự động giúp AI Agent ưu tiên `Median` và `IQR` cho các biến lệch phải như AOV, đồng thời đặt song song `Mean` để làm nổi bật mức độ kéo lệch của nhóm VIP.",
        "exp_distractors": [
            "Sai. Vì cố định dùng duy nhất `Mean` sẽ làm méo mó nhận định trên các biến doanh thu và chi tiêu khuyến mãi bị lệch mạnh.",
            "Sai. Vì chọn thước đo thống kê theo ngẫu nhiên tên cột là phi khoa học và phá vỡ tính nhất quán phương pháp luận.",
            "Sai. Vì tự chế công thức cộng gộp `Mean` và `IQR` không có ý nghĩa toán học thống kê chuẩn mực.",
        ],
    },
    {
        "stem": "Để kiểm định khách quan xem nhiệt độ thời tiết thực sự tác động mạnh đến mức nào lên sản lượng thức uống lạnh của Highlands Coffee mà không bị nhiễu bởi biến can thiệp (Confounding Variables), bạn nên thiết kế kịch bản phân tích đa biến phân tầng như thế nào?",
        "correct": "Tách dữ liệu theo tổ hợp loại hình mặt bằng quán và nhóm ngày thường hay cuối tuần rồi tính hệ số tương quan riêng từng tầng",
        "distractors": [
            "Trộn chung toàn bộ bảy trăm quán cả trong hầm trung tâm thương mại lẫn ngoài phố và mọi ngày lễ Tết vào một phép tính gộp",
            "Chỉ chọn ra mười ngày nắng nóng nhất năm và mười ngày mưa bão lớn nhất năm để phóng đại hệ số tương quan lên sát một",
            "Loại bỏ cột nhiệt độ khỏi tệp dữ liệu và chỉ hỏi ý kiến chủ quan của năm nhân viên pha chế tại một chi nhánh",
        ],
        "exp_correct": "Đúng. Vì phân tích tương quan có kiểm soát phân tầng (Stratified Bivariate Analysis: tách quán mặt phố vs trung tâm thương mại, ngày làm việc vs cuối tuần) giúp cô lập sạch hiệu ứng thời tiết thực chất trên từng bối cảnh đồng nhất.",
        "exp_distractors": [
            "Sai. Vì gộp chung mọi bối cảnh đối lập sẽ trộn lẫn hiệu ứng khách gia đình cuối tuần vào hiệu ứng nhiệt độ gây sai lệch.",
            "Sai. Vì cố tình lọc hai cực đoan bỏ khoảng giữa sẽ thổi phồng giả tạo hệ số tương quan `r` so với thực tế vận hành.",
            "Sai. Vì bỏ dữ liệu thực chứng của 700 quán để hỏi cảm tính 5 cá nhân đi ngược hoàn toàn tư duy phân tích dữ liệu.",
        ],
    },
    {
        "stem": "Bạn cần thiết kế quy trình kiểm chứng 3 lớp (3-Layer Verification Protocol) tích hợp vào cuối luồng EDA Agent trước khi xuất bản tệp `highlands_eda_methodology_report.md`. Tổ hợp 3 lớp kiểm tra nào chặt chẽ và toàn diện nhất?",
        "correct": "Lớp 1 kiểm tra bất biến số học, Lớp 2 truy vấn đối soát mẫu trên tệp thô, Lớp 3 thẩm định logic nghiệp vụ đồ uống và tách suy diễn",
        "distractors": [
            "Lớp 1 đếm số trang văn bản, Lớp 2 kiểm tra màu sắc khung viền bảng, Lớp 3 căn chỉnh kích thước phông chữ tiêu đề",
            "Lớp 1 cho mô hình tự chấm điểm mười, Lớp 2 sao chép nguyên văn sang tệp mới, Lớp 3 gửi thẳng thư điện tử hàng loạt",
            "Lớp 1 làm tròn mọi hệ số tương quan về số nguyên, Lớp 2 ẩn các biến có tương quan yếu, Lớp 3 xóa ghi chú dữ liệu",
        ],
        "exp_correct": "Đúng. Vì 3 lớp này tạo thành hàng rào phòng thủ hoàn chỉnh: khóa lỗi công thức toán học (`Min <= Median <= Max`, `|r| <= 1`), khóa lỗi ảo giác số liệu (đối chiếu CSV gốc) và khóa lỗi ngụy biện nhân quả ngành đồ uống.",
        "exp_distractors": [
            "Sai. Vì cả 3 bước chỉ chỉnh sửa thẩm mỹ văn bản, hoàn toàn mù trước các sai số thống kê hay kết luận sai bản chất.",
            "Sai. Vì để AI tự chấm điểm chính mình không có giá trị kiểm chứng độc lập và dễ đẩy sai sót thẳng tới lãnh đạo.",
            "Sai. Vì làm tròn hệ số tương quan nằm trong `[-1; 1]` về số nguyên sẽ biến mọi mức tương quan trung bình thành `0` hoặc `1` sai hoàn toàn.",
        ],
    },
    {
        "stem": "Ban Phát triển Kinh doanh Highlands Coffee nhận thấy các quán quanh khu tài chính thường xuất hiện các đơn ngoại lai trên 50 triệu đồng vào sáng thứ Năm và thứ Sáu. Thiết kế quy trình khai thác dữ liệu nào giúp chuyển hóa phát hiện EDA này thành nguồn doanh thu bền vững?",
        "correct": "Thiết lập bộ lọc nhận diện cụm quán có tần suất đơn ngoại lai dương cao để thí điểm gói dịch vụ tiệc hội nghị B2B đặt trước",
        "distractors": [
            "Giới hạn cứng trên máy POS không cho phép bất kỳ khách hàng nào thanh toán hóa đơn vượt quá hai triệu đồng một lần",
            "Cắt giảm một nửa lượng nguyên liệu cà phê và bánh ngọt giao cho các quán khu tài chính vào hai ngày cuối tuần làm việc",
            "Xóa các đơn trên năm mươi triệu đồng khỏi báo cáo hàng tuần để các quán khu tài chính có biểu đồ phẳng đẹp mắt",
        ],
        "exp_correct": "Đúng. Vì đây là bước chuyển hóa chuẩn mực từ phát hiện dị biệt (Anomaly Detection) sang sáng kiến tăng trưởng chiến lược: đóng gói dịch vụ cung cấp đồ uống hội nghị B2B chuyên biệt (chuẩn bị nguyên liệu trước, không gây ùn quầy lẻ).",
        "exp_distractors": [
            "Sai. Vì chặn trần thanh toán 2 triệu đồng sẽ xua đuổi các khách hàng doanh nghiệp lớn sang chuỗi đối thủ cạnh tranh.",
            "Sai. Vì sáng thứ Năm và thứ Sáu đang có cầu đặt tiệc cao, cắt giảm nguyên liệu sẽ gây đứt hàng nghiêm trọng.",
            "Sai. Vì xóa bỏ tín hiệu cầu B2B vì mục đích làm phẳng biểu đồ là lãng phí mỏ vàng doanh thu thực tế.",
        ],
    },
    {
        "stem": "Để giúp quản lý 700 cửa hàng Highlands Coffee dễ dàng nắm bắt kết quả kiểm soát chất lượng dịch vụ hàng tuần mà không bị ngập trong các thuật ngữ toán học phức tạp, bảng tóm tắt phát hiện bất thường do AI Agent xuất bản nên được thiết kế như thế nào?",
        "correct": "Quy đổi cờ điểm chuẩn hóa Z và quy tắc nghiệp vụ thành bảng rõ mã quán, khung giờ sự cố và hành động kiểm tra",
        "distractors": [
            "Chỉ in ra hàng nghìn con số thập phân sáu chữ số của phương sai và độ nhọn mà không giải thích ý nghĩa vận hành",
            "Gửi nguyên tệp kịch bản lập trình dài năm trăm dòng cho từng cửa hàng trưởng tự chạy lại trên điện thoại di động",
            "Ẩn toàn bộ mã cửa hàng gặp sự cố thời gian chờ lâu để tránh làm ảnh hưởng đến tâm lý thi đua giữa các vùng",
        ],
        "exp_correct": "Đúng. Vì người vận hành cửa hàng cần thông tin hành động trực diện (quán nào, ca nào chờ quá 20 phút hay chiết khấu vượt 50%, cần kiểm tra máy pha hay nhân sự nào) được hậu thuẫn bởi phép lọc thống kê chuẩn bên dưới.",
        "exp_distractors": [
            "Sai. Vì bảng số phương sai và độ nhọn thuần túy hàn lâm không giúp cửa hàng trưởng biết phải chấn chỉnh khâu nào tại quầy.",
            "Sai. Vì cửa hàng trưởng làm công tác vận hành dịch vụ chứ không phải kỹ sư lập trình chạy mã trên điện thoại.",
            "Sai. Vì che giấu mã cửa hàng đang gặp sự cố khiến bộ phận giám sát vùng không biết địa điểm nào cần hỗ trợ khắc phục.",
        ],
    },
    {
        "stem": "Khi thiết kế cấu trúc lưu trữ dữ liệu đầu vào cho quy trình EDA tự động tại Highlands Coffee kết nối thông tin giao dịch POS, hạng hội viên và lịch sử thời tiết theo khu vực, giải pháp chuẩn bị dữ liệu nào giúp Giai đoạn 3 (Phân tích đa biến) hoạt động chính xác nhất?",
        "correct": "Đồng bộ khóa thời gian theo đúng khung giờ và vùng địa lý của từng mã quán trước khi kết nối bảng thời tiết với đơn hàng POS",
        "distractors": [
            "Lấy nhiệt độ trung bình của một trạm đo duy nhất tại Hà Nội áp chung cho toàn bộ bảy trăm quán từ Bắc vào Nam",
            "Ghép ngẫu nhiên dòng thời tiết ngày đầu tháng vào hóa đơn ngày cuối tháng miễn sao hai bảng có cùng số lượng dòng",
            "Gộp chung nhiệt độ độ C và giá tiền đồng vào cùng một cột duy nhất để tiết kiệm số lượng trường trong tệp CSV",
        ],
        "exp_correct": "Đúng. Vì thời tiết biến động rất mạnh theo cả vùng miền (Hà Nội gió mùa lạnh trong khi Thành phố Hồ Chí Minh nắng 34 độ C) và khung giờ sáng - trưa - tối; khớp đúng khóa `[Mã vùng/Quán + Ngày + Khung giờ]` mới đo tương quan trung thực.",
        "exp_distractors": [
            "Sai. Vì áp nhiệt độ mùa đông Hà Nội cho các quán miền Nam đang nắng nóng sẽ làm sai lệch hoàn toàn hệ số tương quan `r`.",
            "Sai. Vì ghép lệch ngày phá hủy mối liên hệ thời gian thực giữa thời tiết hôm đó và quyết định chọn món của khách.",
            "Sai. Vì trộn hai đại lượng khác hẳn đơn vị đo vào chung một cột sẽ làm hỏng toàn bộ cấu trúc lược đồ dữ liệu.",
        ],
    },
    {
        "stem": "Giả sử sau 30 ngày chạy thử nghiệm gói 'Bánh Mì Que & Cà Phê Sáng' tại 50 quán Highlands Coffee văn phòng, bạn cần cấu hình AI Agent thẩm định xem giả thuyết ban đầu ('AOV sáng tăng tối thiểu 25%') được Xác nhận hay Bác bỏ. Thiết kế phép so sánh đối chứng nào khách quan nhất?",
        "correct": "So sánh mức tăng AOV sáng của 50 quán thử nghiệm trước - sau đồng thời đối chiếu với nhóm 50 quán văn phòng tương đồng không chạy gói",
        "distractors": [
            "So sánh AOV buổi sáng của 50 quán thử nghiệm với AOV buổi tối cuối tuần của các quán nằm trong trung tâm thương mại",
            "Chỉ chọn ra năm quán có mức tăng cao nhất trong 50 quán để tính phần trăm báo cáo và lờ đi bốn mươi lăm quán còn lại",
            "Cộng gộp cả doanh thu buổi trưa và buổi chiều vào buổi sáng để con số tăng trưởng dễ vượt qua mốc hai mươi lăm phần trăm",
        ],
        "exp_correct": "Đúng. Vì so sánh kép (Trước - Sau kết hợp Nhóm thử nghiệm vs Nhóm đối chứng tương đồng) giúp loại trừ hoàn toàn nhiễu mùa vụ chung hoặc lạm phát giá, xác định chính xác hiệu quả tăng trưởng thuần của gói bán kèm buổi sáng.",
        "exp_distractors": [
            "Sai. Vì so sánh ca sáng văn phòng với ca tối trung tâm thương mại là khập khiễng hoàn toàn về hệ quy chiếu hành vi khách hàng.",
            "Sai. Vì chỉ nhặt 5 quán tốt nhất (Cherry-picking) làm sai lệch nghiêm trọng kết quả nghiệm thu thử nghiệm.",
            "Sai. Vì cộng dồn doanh thu ca trưa và ca chiều vào làm biến dạng định nghĩa chỉ số mục tiêu `AOV khung giờ trước 9 giờ sáng`.",
        ],
    },
    {
        "stem": "Khi hoàn thiện tệp Báo cáo Phương pháp luận Khám phá Dữ liệu `highlands_eda_methodology_report.md` trình Giám đốc Tiếp thị và Giám đốc Vận hành Highlands Coffee, bố cục tổng thể nào kết nối mạch lạc nhất từ dữ liệu thô đến hành động kinh doanh?",
        "correct": "Tóm tắt điều hành đặt đầu, kế tiếp là phân loại thang đo, phân phối đơn biến, ma trận tương quan có kiểm soát nhiễu và danh mục giả thuyết chuẩn",
        "distractors": [
            "Chỉ liệt kê danh sách các công thức toán học trừu tượng trong sách giáo khoa mà không gắn với bất kỳ số liệu thực nào của chuỗi quán",
            "Đặt toàn bộ nhận định quan trọng giấu ở phần phụ lục cuối cùng sau hai mươi trang in danh sách mã hóa đơn chi tiết",
            "Viết một bản kế hoạch truyền thông cảm tính hoàn toàn không trích dẫn trung vị, khoảng IQR hay hệ số tương quan nào",
        ],
        "exp_correct": "Đúng. Vì bố cục này vừa tuân thủ nguyên tắc kim tự tháp Minto (tóm tắt trọng tâm đi trước), vừa dẫn dắt chặt chẽ qua đúng 4 giai đoạn EDA chuẩn mực với đầy đủ bằng chứng thống kê và giả thuyết kiểm chứng hành động.",
        "exp_distractors": [
            "Sai. Vì báo cáo thiếu số liệu thực chứng của Highlands Coffee không giải quyết được bài toán tối ưu thực đơn và vận hành của doanh nghiệp.",
            "Sai. Vì giấu kết luận ở cuối sau hàng chục trang chi tiết vụn vặt làm giảm mạnh hiệu quả truyền đạt thông tin cho cấp lãnh đạo.",
            "Sai. Vì loại bỏ hoàn toàn các chỉ số thống kê mô tả và tương quan sẽ biến báo cáo phân tích dữ liệu thành văn bản cảm tính.",
        ],
    },
]


if __name__ == "__main__":
    print("Đang xuất bản Exit Quiz Session 03 (Highlands Coffee)...")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS, seed=103)

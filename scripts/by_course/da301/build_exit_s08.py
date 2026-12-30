# -*- coding: utf-8 -*-
"""
build_exit_s08.py
Biên soạn mới hoàn toàn 45 câu hỏi Exit Quiz Session 08 - Kiểm tra giữa môn – Advanced Data Agent
Doanh nghiệp xuyên suốt: Chuỗi Nhà thuốc FPT Long Châu
Chuẩn 14 cột phẳng trên Exit quiz template.xlsx, seed=108.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import sys

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da301"))
from da301_quiz_helper import save_exit_quiz_14col

OUT_PATH = (
    str(REPO_ROOT / "Học liệu đầu ra/QTKD K25/DA301 - Kỹ năng phân tích dữ liệu cùng AI Agent/Session 08 - Kiểm tra giữa môn – Advanced Data Agent/Quiz/DA301_S08_Exit_Quiz.xlsx")
)

QUESTIONS_S08 = [
    # ==================== CÂU 1 - 18: VẬN DỤNG (difficulty = 10) ====================
    {
        "stem": "Khi kiểm định tệp `longchau_prescriptions_sales.csv` gồm 65 bản ghi gốc tại FPT Long Châu, AI Agent phát hiện 3 dòng trùng hoàn toàn mã đơn `Prescription_ID` do lỗi mạng quầy thu ngân gửi đúp và 4 dòng ghi số lượng âm hoặc thiếu mã dược sĩ cần đưa sang `longchau_quarantine.csv`. Tệp dữ liệu sạch `longchau_clean_sales.csv` xuất ra phải còn đúng bao nhiêu bản ghi để khớp đối soát?",
        "correct": "Còn đúng 58 bản ghi hợp lệ sau khi khử 3 dòng trùng và cách ly 4 dòng nghi vấn",
        "distractors": [
            "Còn đúng 62 bản ghi hợp lệ vì giữ nguyên các dòng số lượng âm trong tệp dữ liệu sạch",
            "Còn đúng 65 bản ghi hợp lệ vì chỉ gắn nhãn cảnh báo chứ không tách dòng trùng và lỗi",
            "Còn đúng 54 bản ghi hợp lệ do trừ gấp đôi số lượng bản ghi được đưa vào diện cách ly",
        ],
        "exp_correct": "Đúng. Vì theo phương trình bảo toàn bản ghi: 65 dòng gốc trừ 3 dòng trùng lặp kỹ thuật và tách riêng 4 dòng vi phạm sang tệp cách ly sẽ còn đúng `65 - 3 - 4 = 58` bản ghi sạch.",
        "exp_distractors": [
            "Sai. Vì giữ nguyên 4 dòng số lượng âm và thiếu mã dược sĩ trong tệp sạch sẽ làm sai lệch thống kê doanh thu và hiệu suất dược sĩ.",
            "Sai. Vì giữ cả 3 dòng gửi đúp mã đơn trong tệp sạch sẽ làm cộng trùng doanh thu của các hóa đơn đó.",
            "Sai. Vì chỉ có 3 dòng trùng và 4 dòng cách ly (tổng giảm 7 dòng), phép tính `65 - 7 = 58` chứ không phải 54 dòng.",
        ],
    },
    {
        "stem": "Một nhà thuốc FPT Long Châu tại Hà Nội ghi nhận tổng doanh thu gộp trong tháng là 1,50 tỷ đồng, tổng chiết khấu chương trình tích điểm khách hàng là 90 triệu đồng và giá trị hàng khách đổi trả hợp lệ là 60 triệu đồng. Khi AI Agent tính chỉ số Doanh thu thuần trong môi trường cô lập (Sandbox), kết quả đúng là bao nhiêu?",
        "correct": "Đạt 1,35 tỷ đồng sau khi lấy doanh thu gộp trừ chiết khấu và hàng đổi trả",
        "distractors": [
            "Đạt 1,41 tỷ đồng do chỉ trừ khoản chiết khấu mà bỏ quên giá trị hàng khách trả lại",
            "Đạt 1,53 tỷ đồng do lấy doanh thu gộp trừ hàng trả lại nhưng cộng nhầm tiền chiết khấu",
            "Đạt 1,65 tỷ đồng do cộng gộp cả giá trị chiết khấu và giá trị đổi trả vào doanh thu gộp",
        ],
        "exp_correct": "Đúng. Vì theo công thức chuẩn: Doanh thu thuần = Doanh thu gộp (1,50 tỷ) - Chiết khấu (0,09 tỷ) - Hàng trả lại (0,06 tỷ) = 1,35 tỷ đồng.",
        "exp_distractors": [
            "Sai. Vì bỏ sót 60 triệu đồng hàng đổi trả làm thổi phồng doanh thu thực thu của nhà thuốc thêm 60 triệu đồng.",
            "Sai. Vì khoản chiết khấu giảm giá cho khách làm giảm số tiền thực thu chứ không được cộng thêm vào doanh thu.",
            "Sai. Vì cả chiết khấu lẫn hàng trả lại đều là các khoản giảm trừ doanh thu, cộng vào sẽ làm sai lệch báo cáo tài chính.",
        ],
    },
    {
        "stem": "Trong bài kiểm tra giữa môn tại FPT Long Châu, cột `Medicine_Category` trong dữ liệu thô xuất hiện nhiều cách gõ tự do như `'TPCN xương khớp'`, `'thực phẩm bảo vệ sức khỏe'`, `'Thuốc kháng sinh kê toa'`. AI Agent cần chuẩn hóa trường này về bộ 4 nhóm danh mục chuẩn nào để đồng nhất phân tích cơ cấu?",
        "correct": "Thuốc kê đơn, Thuốc không kê đơn, Thực phẩm chức năng và Dược mỹ phẩm",
        "distractors": [
            "Hàng nội địa, Hàng nhập khẩu châu Âu, Hàng liên doanh và Hàng gia công",
            "Nhóm giá rẻ, Nhóm trung cấp, Nhóm cao cấp và Nhóm quà tặng khuyến mãi",
            "Dạng viên nén, Dạng dung dịch uống, Dạng kem bôi ngoài da và Dạng tiêm",
        ],
        "exp_correct": "Đúng. Vì đặc tả đề thi quy định ánh xạ toàn bộ tên danh mục tự do về đúng 4 nhóm ngành hàng quản trị chuẩn của chuỗi nhà thuốc FPT Long Châu.",
        "exp_distractors": [
            "Sai. Vì phân loại theo xuất xứ nguồn gốc không phải là 4 nhóm danh mục ngành hàng chuẩn dùng để đo cơ cấu tư vấn dược sĩ.",
            "Sai. Vì phân khúc mức giá không phản ánh đặc thù quản lý chuyên môn dược (kê đơn và không kê đơn) tại nhà thuốc.",
            "Sai. Vì dạng bào chế vật lý không đồng nhất với phân loại nhóm ngành hàng kinh doanh trong từ điển dữ liệu của bài thi.",
        ],
    },
    {
        "stem": "Khi thực hiện thống kê mô tả EDA trên giá trị hóa đơn `Total_Amount` của FPT Long Châu, AI Agent tính được tứ phân vị thứ nhất `Q1 = 120.000` đồng và tứ phân vị thứ ba `Q3 = 420.000` đồng. Theo quy tắc hàng rào trên của Tukey, những hóa đơn có giá trị vượt quá ngưỡng nào sẽ được gắn cờ là điểm ngoại lai cao?",
        "correct": "Các hóa đơn có tổng tiền thực thu lớn hơn mức 870.000 đồng trên một giao dịch",
        "distractors": [
            "Các hóa đơn có tổng tiền thực thu lớn hơn mức 540.000 đồng trên một giao dịch",
            "Các hóa đơn có tổng tiền thực thu lớn hơn mức 720.000 đồng trên một giao dịch",
            "Các hóa đơn có tổng tiền thực thu lớn hơn mức 1.050.000 đồng trên một giao dịch",
        ],
        "exp_correct": "Đúng. Vì khoảng tứ phân vị `IQR = Q3 - Q1 = 420.000 - 120.000 = 300.000` đồng; hàng rào trên Tukey = `Q3 + 1,5 * IQR = 420.000 + 450.000 = 870.000` đồng.",
        "exp_distractors": [
            "Sai. Vì 540.000 đồng chỉ là phép cộng `Q1 + Q3`, hoàn toàn sai công thức xác định ngưỡng ngoại lai theo khoảng tứ phân vị.",
            "Sai. Vì 720.000 đồng mới chỉ cộng `Q3 + 1,0 * IQR` thay vì nhân hệ số chuẩn `1,5 * IQR` của phương pháp Tukey.",
            "Sai. Vì 1.050.000 đồng tương đương cộng quá mức hệ số tiêu chuẩn, làm bỏ sót các hóa đơn ngoại lai từ 871.000 đến 1.050.000 đồng.",
        ],
    },
    {
        "stem": "Khảo sát phân phối giá trị đơn thuốc tại một chi nhánh FPT Long Châu gần bệnh viện tuyến trung ương cho thấy: đa số khách mua lẻ vỉ thuốc cảm cúm khoảng 80.000 - 150.000 đồng, nhưng có một số ít đơn thuốc đặc trị dài ngày lên tới 4,5 triệu đồng kéo lệch phải mạnh. Cặp chỉ số nào AI Agent nên dùng để phản ánh mức chi tiêu điển hình và độ phân tán chuẩn xác nhất?",
        "correct": "Sử dụng cặp chỉ số Số trung vị và Khoảng tứ phân vị IQR để tránh nhiễu ngoại lai",
        "distractors": [
            "Chỉ sử dụng duy nhất Trung bình cộng và Khoảng biến thiên cực đại trừ cực tiểu",
            "Chỉ sử dụng Yếu vị kết hợp với tổng số lượng ký tự của mã hóa đơn điện tử",
            "Lấy giá trị hóa đơn lớn nhất chia đôi để đại diện cho toàn bộ tệp khách hàng lẻ",
        ],
        "exp_correct": "Đúng. Vì khi phân phối lệch phải mạnh bởi các đơn thuốc đặc trị giá cao, Số trung vị (`Median`) và `IQR` bền vững trước ngoại lai, phản ánh đúng giỏ hàng điển hình hơn `Mean` và `SD`.",
        "exp_distractors": [
            "Sai. Vì cả Trung bình cộng (`Mean`) lẫn khoảng `Max - Min` đều bị kéo vọt lên rất xa bởi vài hóa đơn 4,5 triệu đồng.",
            "Sai. Vì yếu vị không đo được độ phân tán của chi tiêu và độ dài mã hóa đơn là thông tin kỹ thuật vô nghĩa.",
            "Sai. Vì lấy `Max / 2` (2,25 triệu đồng) cao gấp hơn mười lần mức chi tiêu thực tế của đại đa số khách hàng mua lẻ.",
        ],
    },
    {
        "stem": "Tại cụm nhà thuốc FPT Long Châu khu vực Thành phố Hồ Chí Minh, ca tối (18h - 22h) có độ lệch chuẩn doanh thu ngày là `SD = 4,8` triệu đồng trên mức trung bình `Mean = 24,0` triệu đồng; trong khi ca sáng (7h - 11h) có `SD = 3,6` triệu đồng trên mức `Mean = 12,0` triệu đồng. So sánh độ biến động tương đối qua Hệ số biến thiên `CV` do AI Agent tính toán cho kết quả nào?",
        "correct": "Ca sáng biến động tương đối mạnh hơn với CV bằng 30% so với mức 20% của ca tối",
        "distractors": [
            "Ca tối biến động tương đối mạnh hơn vì độ lệch chuẩn 4,8 triệu lớn hơn 3,6 triệu",
            "Hai ca có mức độ biến động tương đối bằng nhau vì tỷ lệ chênh lệch trung bình bù trừ",
            "Ca sáng ổn định gấp đôi ca tối vì doanh thu trung bình chỉ bằng một nửa ca tối",
        ],
        "exp_correct": "Đúng. Vì Hệ số biến thiên `CV = (SD / Mean) * 100%`: ca tối có `CV = 4,8 / 24,0 = 20%`, còn ca sáng có `CV = 3,6 / 12,0 = 30%`, nên ca sáng dao động tương đối lớn hơn.",
        "exp_distractors": [
            "Sai. Vì so sánh trực tiếp `SD` tuyệt đối giữa hai quy mô doanh thu chênh nhau gấp đôi là sai nguyên tắc thống kê, phải chuẩn hóa qua `CV`.",
            "Sai. Vì `20%` và `30%` chênh nhau rõ rệt 10 điểm phần trăm chứ không hề bằng nhau.",
            "Sai. Vì doanh thu trung bình nhỏ mà độ lệch chuẩn vẫn cao (3,6 triệu) chứng tỏ mức độ trồi sụt tương đối rất lớn chứ không ổn định.",
        ],
    },
    {
        "stem": "Trong Phần 3 phân tích KPI tại FPT Long Châu, nhà thuốc `LC_PHARM_008` được giao chỉ tiêu doanh thu tháng là 900 triệu đồng và có 3 dược sĩ phụ trách bán hàng toàn thời gian. Kết thúc tháng, tổng doanh thu thuần của nhà thuốc đạt 855 triệu đồng. Cặp kết quả Hiệu suất bình quân mỗi dược sĩ và Phân nhóm hoàn thành kế hoạch nào sau đây là đúng?",
        "correct": "Bình quân 285 triệu đồng/dược sĩ, đạt 95% kế hoạch và xếp vào nhóm tiệm cận mục tiêu",
        "distractors": [
            "Bình quân 300 triệu đồng/dược sĩ, đạt 95% kế hoạch và xếp vào nhóm hoàn thành vượt chuẩn",
            "Bình quân 285 triệu đồng/dược sĩ, đạt 85,5% kế hoạch và xếp vào nhóm báo động khẩn cấp",
            "Bình quân 270 triệu đồng/dược sĩ, đạt 105,3% kế hoạch và xếp vào nhóm đạt chuẩn xuất sắc",
        ],
        "exp_correct": "Đúng. Vì doanh thu mỗi dược sĩ = `855 / 3 = 285` triệu đồng; tỷ lệ hoàn thành kế hoạch = `(855 / 900) * 100% = 95,0%`, nằm trong khoảng `90% - 100%` nên thuộc nhóm tiệm cận.",
        "exp_distractors": [
            "Sai. Vì 300 triệu đồng là lấy nhầm chỉ tiêu 900 triệu chia 3 thay vì doanh thu thực tế, và 95% chưa vượt mốc 100%.",
            "Sai. Vì `855 / 900 = 95,0%` chứ không phải `85,5%` (chia nhầm cho 1.000), nên không thuộc nhóm báo động dưới 90%.",
            "Sai. Vì `105,3%` là phép chia ngược lấy mục tiêu 900 chia thực tế 855, làm đảo ngược hoàn toàn đánh giá hiệu suất.",
        ],
    },
    {
        "stem": "Khi kiểm tra dữ liệu tệp `longchau_prescriptions_sales.csv`, AI Agent phát hiện một giao dịch mua 50 hộp Thực phẩm bổ sung xương khớp trị giá 20,1 triệu đồng từ một phòng khám tư nhân mua sỉ, vượt xa hàng rào trên Tukey của khách lẻ. Theo Quy tắc cách ly bản ghi bất thường (Quarantine Rule) đã học, AI Agent phải xử lý dòng này thế nào?",
        "correct": "Giữ nguyên trong hồ sơ đối soát, gắn cờ giao dịch mua sỉ đưa vào hàng đợi kiểm duyệt riêng thay vì tự xóa",
        "distractors": [
            "Lập tức xóa vĩnh viễn giao dịch 20,1 triệu đồng khỏi mọi tệp dữ liệu vì vượt ngưỡng ngoại lai thống kê",
            "Tự động sửa giảm số lượng từ 50 hộp xuống còn 2 hộp để ép giá trị đơn hàng lọt vào khoảng tứ phân vị",
            "Chia nhỏ giao dịch đó thành 25 dòng hóa đơn giả lập khác nhau để làm mượt biểu đồ phân phối doanh thu",
        ],
        "exp_correct": "Đúng. Vì ngoại lai thống kê hoàn toàn có thể là giao dịch B2B/mua sỉ hợp lệ mang lại doanh thu lớn; AI Agent tuyệt đối không tự ý xóa mà phải tách vào danh sách kiểm duyệt để xác nhận nghiệp vụ.",
        "exp_distractors": [
            "Sai. Vì tự ý xóa giao dịch hợp lệ giá trị lớn sẽ làm thất thoát 20,1 triệu đồng doanh thu thực tế của chi nhánh.",
            "Sai. Vì tự ý sửa giảm số lượng bán thực tế là làm giả chứng từ kế toán và làm lệch tồn kho vật lý tại nhà thuốc.",
            "Sai. Vì tự chẻ hóa đơn thật thành 25 mã đơn giả sẽ làm sai lệch tổng số lượt khách và bóp méo chỉ số `AOV` thực tế.",
        ],
    },
    {
        "stem": "Để phân tích hiệu suất nhà thuốc công bằng trong Phần 3 bài thi, chuyên viên yêu cầu AI Agent nối bảng doanh số `longchau_prescriptions_sales.csv` với bảng danh mục `longchau_pharmacy_master.csv` qua khóa `Store_ID` rồi tách nhóm so sánh theo thâm niên hoạt động (`< 6 tháng` mở mới và `>= 6 tháng` lâu năm). Phương pháp này vận dụng hệ quy chiếu KPI nào?",
        "correct": "So sánh theo nhóm đồng đẳng cùng thâm niên và quy mô phân hạng cửa hàng để tránh thiên kiến",
        "distractors": [
            "Áp chung một mức doanh thu trung bình toàn chuỗi để phạt tất cả nhà thuốc vừa khai trương",
            "Chỉ so sánh doanh thu ngày Chủ Nhật với ngày thứ Hai liền kề mà bỏ qua quy mô từng chi nhánh",
            "Loại bỏ toàn bộ các nhà thuốc hạng tiêu chuẩn để chỉ báo cáo thành tích của các nhà thuốc lớn",
        ],
        "exp_correct": "Đúng. Vì nhà thuốc mới mở dưới 6 tháng đang trong giai đoạn tạo tệp khách quen nên quy mô khác hẳn nhà thuốc lâu năm hay hạng `Flagship`; so sánh theo nhóm đồng đẳng (`Cohort/Tier Benchmark`) mới đánh giá đúng năng lực vận hành.",
        "exp_distractors": [
            "Sai. Vì cào bằng một định mức của cửa hàng lâu năm áp cho cửa hàng mới mở 1 tháng là so sánh khập khiễng, gây đánh giá sai.",
            "Sai. Vì chỉ so sánh hai ngày trong tuần chịu nhiễu lịch khám bệnh cuối tuần và không giải quyết bài toán chênh lệch thâm niên.",
            "Sai. Vì bỏ đi nhóm cửa hàng `Standard` chiếm số đông sẽ làm báo cáo mất tính toàn diện trên toàn mạng lưới FPT Long Châu.",
        ],
    },
    {
        "stem": "Tại FPT Long Châu, nhóm Thuốc kê đơn (có dược sĩ tư vấn trực tiếp) có `AOV = 480.000` đồng với 1.000 đơn/tuần, còn nhóm Thuốc không kê đơn có `AOV = 120.000` đồng với 3.000 đơn/tuần. Nếu tuần này tổng số đơn vẫn là 4.000 đơn và `AOV` từng nhóm không đổi, nhưng số đơn kê đơn tăng lên 1.500 đơn còn không kê đơn giảm xuống 2.500 đơn, tổng doanh thu thay đổi ra sao?",
        "correct": "Tổng doanh thu tăng thêm 180 triệu đồng nhờ Hiệu ứng Cơ cấu dịch chuyển sang nhóm đơn giá trị cao",
        "distractors": [
            "Tổng doanh thu giữ nguyên không đổi vì tổng số lượng 4.000 đơn hàng trong tuần vẫn bằng kỳ trước",
            "Tổng doanh thu giảm mất 180 triệu đồng vì số lượng đơn thuốc không kê đơn bị sụt giảm 500 giao dịch",
            "Tổng doanh thu tăng thêm 240 triệu đồng do chỉ tính phần tăng của đơn kê đơn mà quên trừ phần giảm",
        ],
        "exp_correct": "Đúng. Vì kỳ gốc: `1.000*0,48 + 3.000*0,12 = 480 + 360 = 840` triệu. Kỳ mới: `1.500*0,48 + 2.500*0,12 = 720 + 300 = 1.020` triệu. Mức tăng `1.020 - 840 = +180` triệu đồng thuần túy từ `Mix Effect` (`500 * (0,48 - 0,12)`).",
        "exp_distractors": [
            "Sai. Vì tuy tổng số đơn giữ nguyên 4.000 nhưng cơ cấu chuyển 500 đơn từ nhóm 120.000 sang nhóm 480.000 làm doanh thu tăng mạnh.",
            "Sai. Vì mức tăng của 500 đơn kê đơn (+240 triệu) lớn gấp bốn lần mức giảm của 500 đơn không kê đơn (-60 triệu), nên tổng phải tăng.",
            "Sai. Vì +240 triệu mới chỉ cộng doanh thu tăng thêm của nhóm kê đơn mà quên trừ đi 60 triệu giảm của nhóm không kê đơn.",
        ],
    },
    {
        "stem": "Theo quy định kiểm soát chuyên môn dược trong từ điển dữ liệu của FPT Long Châu, nếu một bản ghi trong `longchau_prescriptions_sales.csv` có cột `Is_Prescription_Required = 'Có'` (thuốc bắt buộc bán theo đơn bác sĩ) nhưng cột mã dược sĩ phụ trách `Pharmacist_ID` lại bị bỏ trống (`NULL`), giao dịch này vi phạm chiều chất lượng dữ liệu nào?",
        "correct": "Vi phạm đồng thời tính đầy đủ của trường bắt buộc và quy tắc hợp lệ nghiệp vụ bán thuốc kê đơn",
        "distractors": [
            "Chỉ vi phạm tính duy nhất của khóa chính do mã hóa đơn điện tử bị lặp lại hai lần liên tiếp",
            "Chỉ vi phạm tính kịp thời của luồng đồng bộ do chênh lệch múi giờ giữa quầy thuốc và máy chủ",
            "Hoàn toàn hợp lệ không vi phạm chiều chất lượng nào vì tổng tiền thanh toán vẫn lớn hơn không",
        ],
        "exp_correct": "Đúng. Vì thiếu giá trị ở cột `Pharmacist_ID` là khuyết tính đầy đủ (`Completeness`), đồng thời thuốc kê đơn bắt buộc phải có dược sĩ chịu trách nhiệm chuyên môn nên vi phạm quy tắc hợp lệ nghiệp vụ (`Business Validity`).",
        "exp_distractors": [
            "Sai. Vì lỗi rỗng cột `Pharmacist_ID` không liên quan đến việc trùng lặp mã khóa chính `Prescription_ID`.",
            "Sai. Vì bản ghi đã có mặt trong tệp nhưng khuyết thông tin người tư vấn bắt buộc chứ không phải lỗi trễ giờ đồng bộ.",
            "Sai. Vì trong kinh doanh dược phẩm, bán thuốc kháng sinh/kê đơn không ghi nhận dược sĩ kiểm duyệt là rủi ro tuân thủ nghiêm trọng dù đã thu tiền.",
        ],
    },
    {
        "stem": "Khi vận dụng khung chuyển đổi câu hỏi kinh doanh thành tác vụ phân tích 4 bước (Khung B2A) cho đề bài: 'Làm sao tối ưu lịch trực dược sĩ tại FPT Long Châu để tăng doanh thu tư vấn?', ở Bước 2 (Xác định chỉ số và chiều phân tích), tổ hợp biến số nào AI Agent cần lựa chọn?",
        "correct": "Chỉ số doanh thu trên mỗi giờ công dược sĩ và tỷ lệ đơn có tư vấn cắt theo khung giờ ca sáng, chiều, tối và hạng cửa hàng",
        "distractors": [
            "Chỉ lấy duy nhất tổng diện tích mặt bằng thuê của nhà thuốc cắt theo màu sơn biển hiệu quảng cáo ngoài mặt tiền",
            "Chọn ngay phương pháp hồi quy đa biến trước khi biết cần đo lường chỉ số doanh thu hay số lượng khách ghé quầy",
            "Viết ngay quy định cắt giảm một nửa số lượng dược sĩ ở tất cả chi nhánh mà không cần phân tích số liệu lịch sử",
        ],
        "exp_correct": "Đúng. Vì Bước 2 của khung B2A yêu cầu xác định rõ Chỉ số mục tiêu & thành phần (`Doanh thu/giờ dược sĩ`, `Tỷ lệ đơn tư vấn`, `AOV`) gắn với các Chiều cắt phân tích (`Khung giờ ca trực`, `Chi nhánh`, `Ngành hàng`).",
        "exp_distractors": [
            "Sai. Vì diện tích sàn và màu biển hiệu không phản ánh biến động nhu cầu khách hàng giữa các ca trực trong ngày để xếp lịch dược sĩ.",
            "Sai. Vì chọn thuật toán khi chưa định nghĩa chỉ số đo lường là nhảy cóc sang Bước 3, làm mô hình chạy lệch mục tiêu quản trị.",
            "Sai. Vì ra quyết định cắt giảm nhân sự cảm tính khi chưa phân tích dữ liệu đi ngược hoàn toàn quy trình ra quyết định dựa trên dữ liệu.",
        ],
    },
    {
        "stem": "Để kiểm tra mối liên hệ giữa Độ tuổi khách hàng (`Customer_Age` từ 18 đến 85 tuổi) và Giá trị chi tiêu nhóm Thực phẩm chức năng (phân phối lệch phải mạnh, quan hệ phi tuyến tăng dần theo bậc tuổi) tại FPT Long Châu, AI Agent nên tính hệ số tương quan nào để tránh bị biến dạng bởi các điểm ngoại lai?",
        "correct": "Sử dụng hệ số tương quan hạng Spearman để đo xu hướng đơn điệu bền vững trước phân phối lệch",
        "distractors": [
            "Chỉ sử dụng hệ số tương quan tuyến tính Pearson mà không kiểm tra phân phối hay điểm ngoại lai",
            "Lấy trung bình cộng của cột tuổi khách hàng cộng trực tiếp với trung bình cộng của cột tổng tiền",
            "Tính tỷ lệ phần trăm chênh lệch giữa mã số dược sĩ lớn nhất và mã số cửa hàng nhỏ nhất trong tệp",
        ],
        "exp_correct": "Đúng. Vì khi biến chi tiêu bị lệch mạnh và có ngoại lai, tương quan hạng Spearman dựa trên thứ hạng giá trị giúp đánh giá chính xác mối liên hệ tăng đồng biến theo độ tuổi mà không bị vài đơn lớn làm sai lệch như Pearson.",
        "exp_distractors": [
            "Sai. Vì hệ số Pearson rất nhạy cảm với điểm ngoại lai cực đoan và chỉ đo quan hệ đường thẳng tuyến tính trên dữ liệu gần chuẩn.",
            "Sai. Vì cộng trực tiếp đơn vị 'năm tuổi' với đơn vị 'đồng Việt Nam' là phép tính vô nghĩa về mặt toán học và thống kê.",
            "Sai. Vì mã dược sĩ và mã cửa hàng là biến định danh phân loại, không thể dùng để đo tương quan tuổi và chi tiêu.",
        ],
    },
    {
        "stem": "Một chi nhánh nhà thuốc hạng `Flagship` của FPT Long Châu bị hết hàng cục bộ dòng máy đo huyết áp điện tử trong 5 ngày của đợt khám sức khỏe người cao tuổi (chiếm 20% thời gian tháng), doanh thu thực tế dòng hàng này trong tháng vẫn đạt 160 triệu đồng. Ước tính doanh số tiềm năng bị mất do đứt gãy tồn kho OOS của dòng hàng này là bao nhiêu?",
        "correct": "Mất khoảng 40 triệu đồng do lấy 160 triệu đồng nhân tỷ số giữa 0,20 và phần bù 0,80",
        "distractors": [
            "Mất khoảng 32 triệu đồng do lấy doanh thu thực tế 160 triệu đồng nhân thẳng với tỷ lệ 20%",
            "Mất khoảng 80 triệu đồng do chia đôi doanh thu thực tế thu được trong những ngày mở bán",
            "Mất khoảng 20 triệu đồng do lấy tỷ lệ 20% quy đổi ngang thành 20 triệu đồng tiền mặt",
        ],
        "exp_correct": "Đúng. Vì 160 triệu đồng đạt được trong 80% thời gian có hàng (tốc độ chuẩn 200 triệu/tháng đủ hàng), nên `Lost Sales = 160 * (0,20 / (1 - 0,20)) = 160 * 0,25 = 40` triệu đồng.",
        "exp_distractors": [
            "Sai. Vì nhân trực tiếp `160 * 20% = 32` triệu đồng đã bỏ quên mẫu số `(1 - 0,20)`, làm đánh giá thấp thiệt hại mất 8 triệu đồng.",
            "Sai. Vì tỷ lệ thời gian hết hàng là 20% chứ không phải 33,3% nên doanh số mất không bằng một nửa doanh thu thực tế.",
            "Sai. Vì tỷ lệ phần trăm thời gian trống kệ không thể quy đổi ngang 1% thành 1 triệu đồng mà không nhân với quy mô doanh thu.",
        ],
    },
    {
        "stem": "Khi thiết lập quy trình AI Agent làm bài thi giữa môn trên Google Antigravity, sinh viên cần kết hợp dữ liệu từ `longchau_prescriptions_sales.csv` (65 giao dịch) và `longchau_pharmacy_master.csv` (20 chi nhánh) để biết mỗi giao dịch thuộc hạng nhà thuốc `Flagship` hay `Standard`. Phép nối và kiểm tra bất biến nào cần thực hiện ngay trong kịch bản lệnh?",
        "correct": "Kiểm tra mã `Store_ID` duy nhất ở bảng danh mục rồi nối trái vào bảng giao dịch và xác nhận giữ nguyên số dòng sạch",
        "distractors": [
            "Nối trái lấy bảng 20 chi nhánh làm gốc rồi xóa bỏ các giao dịch thứ hai trở đi của cùng một nhà thuốc trong tháng",
            "Gộp dọc bảng danh mục nhà thuốc nối xuống dưới bảng giao dịch đơn thuốc để tạo thành một tệp tổng cộng 85 dòng",
            "Không cần nối bảng mà để mô hình ngôn ngữ tự đoán hạng nhà thuốc dựa trên độ dài địa chỉ đường phố",
        ],
        "exp_correct": "Đúng. Vì kiểm tra khóa chính `Store_ID` duy nhất ở bảng `master` trước khi `Left Join` từ bảng giao dịch sạch sang đảm bảo không sinh lỗi `Fan-out` và bảo toàn tuyệt đối tổng doanh thu.",
        "exp_distractors": [
            "Sai. Vì một nhà thuốc có nhiều giao dịch trong tháng, nếu xóa các giao dịch thứ hai trở đi sẽ mất gần hết dữ liệu bán hàng.",
            "Sai. Vì bảng danh mục cửa hàng và bảng giao dịch hóa đơn có lược đồ cột hoàn toàn khác nhau, gộp dọc sẽ sinh hàng loạt ô `NULL` sai cấu trúc.",
            "Sai. Vì hạng nhà thuốc được quy định chính thức trong `longchau_pharmacy_master.csv`, tự đoán theo địa chỉ là suy diễn sai lệch.",
        ],
    },
    {
        "stem": "Trong quá trình chạy kịch bản tự động tổng hợp dữ liệu tồn kho từ 1.600 nhà thuốc FPT Long Châu về kho dữ liệu trung tâm mỗi đêm, nếu chuyên viên áp dụng cơ chế `Upsert` theo cặp khóa tổng hợp `(report_date, Store_ID, SKU)`, lợi ích vận hành trực tiếp đạt được là gì?",
        "correct": "Đảm bảo chạy lại lô đồng bộ tồn kho trong đêm nhiều lần vẫn không làm nhân đôi số lượng thuốc tồn tại quầy",
        "distractors": [
            "Tự động gia hạn thêm mười hai tháng sử dụng cho toàn bộ các lô thuốc kháng sinh sắp hết hạn tại chi nhánh",
            "Cho phép bỏ qua hoàn toàn việc kiểm tra các bản ghi có số lượng tồn kho bị nhập âm vô lý từ phần mềm quầy",
            "Giúp mô hình ngôn ngữ không cần dùng công cụ tính toán mà vẫn cộng nhẩm chính xác tồn kho toàn quốc",
        ],
        "exp_correct": "Đúng. Vì mỗi nhà thuốc tại một ngày chỉ có một con số tồn kho cuối ngày cho mỗi mã `SKU`; cơ chế `Upsert` theo khóa tổng hợp `(report_date, Store_ID, SKU)` bảo đảm tính chất chạy lại an toàn (`Idempotency`).",
        "exp_distractors": [
            "Sai. Vì kỹ thuật nạp dữ liệu không bao giờ được phép thay đổi hạn sử dụng thực tế của dược phẩm y tế.",
            "Sai. Vì `Upsert` chỉ chống trùng lặp bản ghi chứ không thay thế chốt kiểm tra miền giá trị (`stock_qty >= 0`).",
            "Sai. Vì với quy mô 1.600 nhà thuốc nhân hàng nghìn mã thuốc, bắt buộc phải tính toán qua công cụ xác định chứ không thể tính nhẩm.",
        ],
    },
    {
        "stem": "Theo quy định bắt buộc về Hồ sơ bàn giao trong đề kiểm tra thực hành giữa môn tại FPT Long Châu, sinh viên phải nộp đầy đủ 02 sản phẩm nào lên hệ thống học tập trực tuyến để được chấm điểm trọn vẹn?",
        "correct": "Phiếu trình bày bài làm hoàn thiện 4 nhiệm vụ kèm trọn bộ tệp dữ liệu sạch, nhật ký thực thi và báo cáo xuất từ AI Agent",
        "distractors": [
            "Chỉ nộp duy nhất đoạn hội thoại thô chụp màn hình mà không cần tệp dữ liệu sạch hay phiếu trình bày bài làm",
            "Chỉ nộp tệp dữ liệu gốc ban đầu tải từ đề thi mà không cần báo cáo phân tích hay bảng đối soát số học",
            "Chỉ nộp một bản trình bày cảm nhận cá nhân về ngành dược phẩm mà không có bằng chứng kịch bản tính toán",
        ],
        "exp_correct": "Đúng. Vì quy chế bài thi quy định rõ 2 sản phẩm bắt buộc: Sản phẩm 1 là Phiếu trình bày bài làm (`DA301_S08_Phieu_Trinh_Bay_Bai_Lam`) và Sản phẩm 2 là toàn bộ tệp dữ liệu sạch `.csv`, kịch bản/nhật ký thực thi và báo cáo `.md` từ AI Agent.",
        "exp_distractors": [
            "Sai. Vì thiếu Phiếu trình bày bài làm phân rã tác vụ và thiếu tệp dữ liệu sạch sẽ mất phần lớn điểm Tiêu chí 1 và Tiêu chí 2.",
            "Sai. Vì nộp lại tệp dữ liệu thô của đề bài đồng nghĩa chưa thực hiện bất kỳ bước làm sạch hay phân tích nào.",
            "Sai. Vì bài thi đánh giá năng lực phân tích định lượng thực chứng và điều phối AI Agent trong môi trường cô lập, không chấm bài cảm tính.",
        ],
    },
    {
        "stem": "Ở Phần 4 đúc kết báo cáo thi giữa môn gửi Ban Giám đốc FPT Long Châu theo cấu trúc Kim tự tháp Minto, khi dữ liệu chỉ ra ca tối (18:00 - 22:00) chiếm 48% nhu cầu mua thuốc kê đơn và tư vấn sức khỏe nhưng hiện chỉ bố trí 1 dược sĩ trực gây quá tải chờ đợi, khuyến nghị hành động nào chuẩn xác và thực thi được ngay?",
        "correct": "Điều chuyển tăng cường thêm 1 dược sĩ có chứng chỉ từ ca trưa vắng khách sang ca tối 18:00 - 22:00 tại điểm nóng",
        "distractors": [
            "Đóng cửa sớm toàn bộ hệ thống nhà thuốc trên toàn quốc từ lúc 17:00 chiều để dược sĩ không bị áp lực đông khách",
            "Yêu cầu khách hàng mắc bệnh cấp tính buổi tối phải tự tra cứu mạng xã hội thay vì hỏi dược sĩ tại quầy thuốc",
            "Tăng đồng loạt giá bán tất cả các loại thuốc kê đơn vào buổi tối thêm 30% để giảm bớt lượng khách đến mua",
        ],
        "exp_correct": "Đúng. Vì giải pháp tái phân bổ lịch trực ca (`Shift Reallocation`) từ khung giờ thấp điểm sang khung giờ vàng 18:00 - 22:00 giải quyết trực tiếp điểm nghẽn công suất tư vấn mà không làm phình quỹ lương cố định.",
        "exp_distractors": [
            "Sai. Vì đóng cửa lúc 17:00 sẽ đánh mất trắng 48% doanh thu trọng yếu nhất trong ngày của chuỗi nhà thuốc bán lẻ.",
            "Sai. Vì từ chối tư vấn chuyên môn dược đi ngược giá trị cốt lõi chăm sóc sức khỏe và quy định an toàn y tế của FPT Long Châu.",
            "Sai. Vì tự ý tăng giá thuốc kê đơn theo giờ vi phạm quy định niêm yết giá dược phẩm và đẩy khách hàng sang chuỗi đối thủ.",
        ],
    },

    # ==================== CÂU 19 - 33: PHÂN TÍCH (difficulty = 11) ====================
    {
        "stem": "Khi làm sạch tệp `longchau_prescriptions_sales.csv`, một sinh viên thấy 3 dòng có `Quantity = -2` và `Total_Amount = -350000` (ghi chú giao dịch khách trả lại hộp thực phẩm chức năng còn nguyên niêm phong để đổi loại khác) liền viết lệnh đổi dấu thành `+2` và `+350000` vì cho rằng nhân viên quầy gõ nhầm dấu trừ. Thao tác này gây sai lệch nghiêm trọng nào?",
        "correct": "Biến giao dịch hoàn trả giảm trừ doanh thu thành giao dịch bán mới, làm doanh thu báo cáo bị lệch khống gấp đôi giá trị đơn trả",
        "distractors": [
            "Giúp khôi phục chính xác doanh thu thực tế của nhà thuốc vì trong kế toán bán lẻ không bao giờ tồn tại nghiệp vụ hoàn hàng",
            "Chỉ làm thay đổi nhẹ chỉ số độ lệch chuẩn của độ tuổi khách hàng mà hoàn toàn không ảnh hưởng đến tổng doanh thu tháng",
            "Làm giảm sai lệch tổng doanh thu thuần của chi nhánh xuống thấp hơn số tiền mặt thực tế đang có trong két thu ngân",
        ],
        "exp_correct": "Đúng. Vì đơn hoàn trả hợp lệ mang giá trị `-350.000` để khấu trừ vào doanh thu gộp; tự ý đổi thành `+350.000` khiến doanh thu bị cộng khống thêm `700.000` đồng (`+350k - (-350k)`), lệch hẳn với tiền mặt thực thu.",
        "exp_distractors": [
            "Sai. Vì đổi trả hàng nguyên tem theo chính sách chuỗi bán lẻ là nghiệp vụ thực tế phổ biến, cần hạch toán vào khoản giảm trừ doanh thu.",
            "Sai. Vì sửa trực tiếp `Total_Amount` từ âm sang dương tác động thẳng vào tổng doanh thu và `AOV`, không liên quan cột tuổi.",
            "Sai. Vì đổi số âm thành số dương làm thổi phồng doanh thu cao hơn thực tế chứ không phải làm giảm thấp hơn.",
        ],
    },
    {
        "stem": "Trong bước kiểm tra miền giá trị cột `Customer_Age` (quy định hợp lệ `[18 - 85]`) của FPT Long Châu, dữ liệu có 6 dòng bị khuyết giá trị (`NULL`) và 2 dòng ghi `Customer_Age = 0` (do thu ngân bấm bỏ qua nhanh). Nếu sinh viên điền khuyết các ô `NULL` bằng số `0` rồi tính tuổi trung bình khách hàng toàn chuỗi để định hướng truyền thông, hậu quả phân tích nào xảy ra?",
        "correct": "Kéo tụt giả tạo độ tuổi trung bình khách hàng xuống thấp, làm sai lệch nhận diện phân khúc người mua trung niên và cao tuổi",
        "distractors": [
            "Giữ nguyên chính xác độ tuổi trung bình thực tế vì số không không được tính vào mẫu số của hàm trung bình cộng",
            "Đẩy độ tuổi trung bình của khách hàng tăng vọt lên trên 80 tuổi do số không được hiểu là giá trị vô cực dương",
            "Tự động loại bỏ các giao dịch thiếu tuổi khỏi phép tính tổng doanh thu dược phẩm của toàn hệ thống nhà thuốc",
        ],
        "exp_correct": "Đúng. Vì khi thay `NULL` bằng `0`, hàm `mean()` sẽ cộng các số `0` vào tử số đồng thời tăng mẫu số thêm 8 bản ghi, kéo tụt tuổi trung bình thực tế (ví dụ từ 52 tuổi tụt xuống 45 tuổi) và làm sai chiến lược danh mục hàng.",
        "exp_distractors": [
            "Sai. Vì khác với `NULL` (được bỏ qua), giá trị số `0` là một con số hợp lệ trong toán học nên vẫn được tính đầy đủ vào mẫu số hàm trung bình.",
            "Sai. Vì chèn giá trị `0` nhỏ hơn mọi quan sát `[18 - 85]` chỉ có thể kéo trung bình giảm xuống chứ không bao giờ kéo tăng lên.",
            "Sai. Vì điền số `0` vào cột tuổi giữ nguyên dòng bản ghi đó nên phép cộng cột `Total_Amount` vẫn chạy bình thường.",
        ],
    },
    {
        "stem": "AI Agent chạy thống kê mô tả cho hai nhà thuốc FPT Long Châu và báo cáo: Nhà thuốc A và Nhà thuốc B có giá trị đơn hàng trung bình `Mean AOV` bằng hệt nhau là `320.000` đồng. Tuy nhiên, Nhà thuốc A có `Median = 310.000` đồng và `IQR = 90.000` đồng; còn Nhà thuốc B có `Median = 115.000` đồng và `IQR = 410.000` đồng. Phân tích chuyên sâu nào đọc đúng bản chất vận hành của hai điểm bán này?",
        "correct": "Nhà thuốc A có tệp khách mua đồng đều ổn định, còn Nhà thuốc B chủ yếu bán đơn lẻ nhỏ nhưng có vài đơn đặc trị rất lớn kéo trung bình lên",
        "distractors": [
            "Hai nhà thuốc có hành vi mua sắm của khách hàng giống hệt nhau 100% nên có thể áp dụng chung một cơ cấu tồn kho như đúc",
            "Nhà thuốc B có đa số khách hàng chi tiêu trên 320.000 đồng mỗi lần ghé mua và phân phối doanh thu hoàn toàn đối xứng chuẩn",
            "Kịch bản tính toán trong môi trường cô lập đã tính sai vì hai tập dữ liệu có cùng trung bình cộng thì bắt buộc phải cùng trung vị",
        ],
        "exp_correct": "Đúng. Vì tại Nhà thuốc B, `Median` (115.000) thấp hơn rất xa so với `Mean` (320.000) kèm `IQR` rộng (410.000) là dấu hiệu kinh điển của phân phối lệch phải mạnh (nhiều khách mua vỉ lẻ giá thấp + ít đơn bệnh viện/máy y tế giá cao).",
        "exp_distractors": [
            "Sai. Vì cùng `Mean` nhưng `Median` và `IQR` khác biệt một trời một vực chứng tỏ cấu trúc giỏ hàng hai nơi hoàn toàn trái ngược.",
            "Sai. Vì `Median = 115.000` đồng nghĩa là có tới 50% số đơn hàng tại Nhà thuốc B có giá trị từ 115.000 đồng trở xuống, không thể đối xứng quanh 320.000.",
            "Sai. Vì hai phân phối khác hình dáng hoàn toàn có thể có cùng giá trị trung bình cộng `Mean` trong khi `Median` khác xa nhau.",
        ],
    },
    {
        "stem": "Dữ liệu quý 4 tại các nhà thuốc FPT Long Châu khu vực miền Bắc cho thấy doanh số dung dịch thuốc ho cảm và doanh số quạt sưởi cỡ nhỏ bán tại cửa hàng điện máy bên cạnh tăng tương quan tuyến tính rất mạnh (`r = +0,86`). Một thí sinh kết luận trong bài thi: 'Người dân mua quạt sưởi là nguyên nhân gây ho khiến nhu cầu mua thuốc ho tăng'. Lỗi tư duy nào xuất hiện ở đây?",
        "correct": "Ngụy biện đánh đồng tương quan thống kê với quan hệ nhân quả do bỏ sót biến nhiễu thời tiết gió mùa đông bắc lạnh giá",
        "distractors": [
            "Tính sai dấu của hệ số tương quan vì hai chuỗi dữ liệu cùng tăng trưởng theo thời gian thì hệ số Pearson phải mang dấu âm",
            "Áp dụng nhầm công thức phân rã PVM cho hai mặt hàng không có cùng đơn vị tính khối lượng trong từ điển dữ liệu gốc",
            "Vi phạm quy tắc chạy lại an toàn của đường ống dữ liệu khi truy vấn doanh số theo tuần của khu vực miền Bắc",
        ],
        "exp_correct": "Đúng. Vì đây là tương quan giả tạo (`Spurious Correlation`): biến nhiễu ẩn (`Confounding Variable`) là đợt không khí lạnh mùa đông đồng thời làm tăng nhu cầu sưởi ấm và làm tăng tỷ lệ mắc bệnh hô hấp.",
        "exp_distractors": [
            "Sai. Vì khi hai biến số cùng tăng song hành thì hệ số tương quan Pearson mang dấu dương (`+0,86`) là hoàn toàn đúng toán học.",
            "Sai. Vì thí sinh đang diễn giải hệ số tương quan `r` chứ không phải thực hiện phép cộng phân rã PVM.",
            "Sai. Vì đây là lỗi suy luận logic kinh doanh từ kết quả thống kê, không phải lỗi trùng lặp dữ liệu đường ống.",
        ],
    },
    {
        "stem": "Khi đánh giá năng lực tư vấn của đội ngũ dược sĩ FPT Long Châu ở Phần 3, một thí sinh chỉ xếp hạng dựa trên duy nhất chỉ số Tổng doanh thu gộp (`sum(Gross_Amount)`) mà không chia cho số ca trực thực tế trong tháng và không trừ đi các đơn khách tự chỉ định mua sữa hộp giá cao không cần tư vấn. Cách xếp hạng này tạo ra sai lệch quản trị nào?",
        "correct": "Thiên vị dược sĩ làm nhiều ca tại nhà thuốc mặt tiền đông khách sẵn và đánh giá thấp dược sĩ tư vấn chuyên sâu hiệu quả trên mỗi ca",
        "distractors": [
            "Đo lường hoàn toàn công bằng năng suất thực chất của từng dược sĩ bất kể quy mô cửa hàng hay số ngày nghỉ phép trong tháng",
            "Làm cho các dược sĩ mới làm việc bán thời gian 10 ca/tháng luôn đứng đầu bảng xếp hạng doanh thu của toàn hệ thống",
            "Tự động loại bỏ tác động của yếu tố vị trí địa lý nhà thuốc hạng `Flagship` ra khỏi kết quả chấm điểm nhân sự",
        ],
        "exp_correct": "Đúng. Vì dùng tổng thô chưa chuẩn hóa theo thời gian làm việc (`Revenue per Shift/Hour`) và cơ cấu ngành hàng tư vấn sẽ thưởng nhầm cho lợi thế lưu lượng khách tự nhiên của điểm bán `Flagship` thay vì năng lực thực của dược sĩ.",
        "exp_distractors": [
            "Sai. Vì người trực 26 ca ở cửa hàng trung tâm chắc chắn có tổng doanh thu cao hơn người trực 14 ca ở cửa hàng ngõ nhỏ dù hiệu suất ca thấp hơn.",
            "Sai. Vì làm ít ca hơn sẽ bị thiệt thòi nặng khi cộng tổng doanh thu tuyệt đối chứ không thể tự đứng đầu bảng.",
            "Sai. Vì cộng tổng doanh thu gộp chính là giữ nguyên 100% thiên kiến quy mô vị trí cửa hàng vào điểm cá nhân.",
        ],
    },
    {
        "stem": "Giám đốc Vùng miền Trung của FPT Long Châu nhận thấy tỷ suất lợi nhuận gộp toàn vùng giảm từ 26% xuống 21% dù tổng doanh thu vẫn vượt kế hoạch 3%. Khi AI Agent chạy phân rã cơ cấu theo 4 nhóm ngành hàng, số liệu cho thấy nhóm Thuốc kê đơn (biên lãi 12%) tăng trưởng +35%, còn nhóm Thực phẩm chức năng và Dược mỹ phẩm (biên lãi 38%) giảm -18%. Nguyên nhân gốc rễ là gì?",
        "correct": "Sự dịch chuyển cơ cấu doanh thu nghiêng mạnh sang nhóm thuốc điều trị biên lãi mỏng kèm suy giảm tỷ trọng bán kèm chăm sóc sức khỏe",
        "distractors": [
            "Nhà cung cấp dược phẩm đã tăng giá vốn nhập kho đồng loạt thêm 5% trên tất cả các mặt hàng thực phẩm chức năng trong kỳ",
            "Các nhà thuốc trong vùng đã tự ý giảm giá bán lẻ dưới giá vốn đối với toàn bộ danh mục dược mỹ phẩm chính hãng",
            "Tổng số lượng khách hàng đến mua thuốc kê đơn tại miền Trung bị sụt giảm nghiêm trọng làm kéo tụt doanh thu toàn vùng",
        ],
        "exp_correct": "Đúng. Vì đây là Hiệu ứng Cơ cấu biên lãi âm (`Negative Margin Mix Effect`): dù tổng doanh thu vượt kế hoạch nhờ đơn thuốc bệnh lý tăng mạnh, tỷ trọng ngành hàng biên lãi cao (38%) co lại đã kéo biên lãi bình quân gia quyền toàn vùng giảm 5 điểm phần trăm.",
        "exp_distractors": [
            "Sai. Vì biên lãi riêng của từng ngành hàng vẫn giữ ở mức 12% và 38%, sự sụt giảm biên lãi chung đến từ thay đổi tỷ trọng đóng góp giữa các nhóm.",
            "Sai. Vì không có bằng chứng bán dưới giá vốn; doanh số nhóm dược mỹ phẩm giảm sản lượng chứ không phải bán lỗ.",
            "Sai. Vì số liệu nêu rõ nhóm Thuốc kê đơn tăng trưởng mạnh +35% và tổng doanh thu toàn vùng vẫn vượt kế hoạch +3%.",
        ],
    },
    {
        "stem": "Trong bài thi giữa môn, bảng `longchau_pharmacy_master.csv` có cột `Province`, và bảng `longchau_prescriptions_sales.csv` cũng có sẵn cột `Province`. Một sinh viên thực hiện nối hai bảng bằng điều kiện `ON sales.Province = master.Province` thay vì nối theo khóa định danh cửa hàng `ON sales.Store_ID = master.Store_ID`. Nếu Thành phố Hồ Chí Minh có 5 nhà thuốc trong danh mục mẫu, lỗi gì xảy ra?",
        "correct": "Mỗi hóa đơn phát sinh tại Thành phố Hồ Chí Minh bị nhân bản thành 5 dòng ghép chéo với cả 5 nhà thuốc cùng tỉnh",
        "distractors": [
            "Phép nối trả về đúng số lượng hóa đơn gốc nhưng tốc độ chạy kịch bản lệnh nhanh hơn nhờ so sánh tên tỉnh",
            "Toàn bộ các hóa đơn tại Thành phố Hồ Chí Minh bị xóa bỏ do hai bảng có tên cột tỉnh thành trùng nhau",
            "Hệ thống tự động gộp doanh thu của 5 nhà thuốc lại rồi chia đều mỗi nhà thuốc nhận đúng 20% giá trị đơn",
        ],
        "exp_correct": "Đúng. Vì nối theo thuộc tính không duy nhất `Province` tạo quan hệ nhiều-nhiều (`Many-to-Many Fan-out`): 1 đơn hàng ở Thành phố Hồ Chí Minh khớp với cả 5 dòng cửa hàng có `Province = 'Thành phố Hồ Chí Minh'`, làm doanh thu thành phố này phình gấp 5 lần.",
        "exp_distractors": [
            "Sai. Vì nối theo `Province` phá vỡ hoàn toàn tính duy nhất của khóa tham chiếu, gây nhân bản dòng nghiêm trọng chứ không bảo toàn số dòng.",
            "Sai. Vì trùng tên cột có giá trị giống nhau sẽ tạo ra các cặp khớp bội số chứ không xóa bản ghi.",
            "Sai. Vì phép `JOIN` sao chép nguyên vẹn giá trị `Total_Amount` lên cả 5 dòng nhân bản chứ không bao giờ tự chia đều 20%.",
        ],
    },
    {
        "stem": "Khi kiểm tra tệp `fpt_retail_store_inventory.csv` và dữ liệu nhà thuốc FPT Long Châu, AI Agent phát hiện chi nhánh `LC_PHARM_014` có vòng quay hàng tồn kho chậm bất thường (95 ngày so với chuẩn 32 ngày) và có 18 mã thực phẩm chức năng cận hạn sử dụng dưới 60 ngày, trong khi vẫn tiếp tục phát lệnh nhập mới chính các mã đó. Chẩn đoán vận hành nào chỉ đúng điểm đứt gãy?",
        "correct": "Quy tắc đặt hàng bổ sung đang tách rời khỏi dữ liệu tuổi tồn kho và cảnh báo lô cận hạn tại từng điểm bán",
        "distractors": [
            "Chi nhánh đang gặp tình trạng cháy hàng trống kệ nghiêm trọng nên cần tăng gấp đôi lượng nhập kho tuần tới",
            "Vòng quay tồn kho 95 ngày chứng tỏ tốc độ bán hàng của chi nhánh nhanh gấp ba lần mức trung bình toàn chuỗi",
            "Số lượng 18 mã hàng cận hạn giúp biên lợi nhuận gộp thực tế của nhà thuốc tăng cao hơn nhờ lưu kho lâu ngày",
        ],
        "exp_correct": "Đúng. Vì số ngày lưu kho (`Stock Turnover Days`) cao gấp 3 lần chuẩn kèm 18 SKU cận hạn phản ánh tình trạng tồn đọng ứ vốn (`Overstock & Expiry Risk`); vẫn đặt nhập mới chứng tỏ hệ thống mua hàng chưa tích hợp dữ liệu hạn dùng theo lô (`FEFO`).",
        "exp_distractors": [
            "Sai. Vì vòng quay 95 ngày là hàng nằm kho quá lâu không bán được (thừa hàng), hoàn toàn ngược lại với cháy hàng OOS.",
            "Sai. Vì số ngày vòng quay tồn kho càng lớn nghĩa là hàng bán càng chậm (mất 95 ngày mới tiêu thụ hết một vòng tồn kho).",
            "Sai. Vì dược phẩm cận hạn hoặc quá hạn bắt buộc phải thu hồi tiêu hủy hoặc chiết khấu xả hàng, gây lỗ trực tiếp vào lợi nhuận.",
        ],
    },
    {
        "stem": "Một thí sinh thiết lập câu lệnh nhắc (Prompt) giao toàn bộ bài thi 4 phần cho AI Agent chỉ bằng một câu ngắn ngủi: 'Hãy đọc hết các tệp trong thư mục và làm báo cáo thi giữa môn hoàn chỉnh cho Long Châu'. Kết quả Agent bỏ sót bước cách ly đơn lỗi, tính `AOV` trên cả dòng trùng lặp và viết khuyến nghị chung chung. Nguyên nhân thất bại cốt lõi trong điều phối AI Agent là gì?",
        "correct": "Thiếu phân rã bài toán thành các tác vụ nguyên tử tuần tự kèm điều kiện đầu vào, công cụ xác định và chốt đối soát từng bước",
        "distractors": [
            "Do nền tảng Google Antigravity không hỗ trợ đọc các tệp dữ liệu định dạng CSV có số lượng lớn hơn năm mươi bản ghi",
            "Do ngành bán lẻ dược phẩm có các phép tính cộng trừ khác biệt hoàn toàn với toán học tiêu chuẩn trong môi trường cô lập",
            "Do thí sinh không sao chép trực tiếp toàn bộ nội dung các tệp CSV dán thẳng vào bên trong câu lệnh nhắc ban đầu",
        ],
        "exp_correct": "Đúng. Vì câu lệnh gộp chung quá mơ hồ bỏ qua khung GIWO và phân rã tác vụ (Break Task): không khóa quy tắc làm sạch trước khi chạy EDA/KPI, khiến rác dữ liệu ở Bước 1 làm nhiễm bẩn toàn bộ kết quả Bước 2, 3, 4 (`Garbage In, Garbage Out`).",
        "exp_distractors": [
            "Sai. Vì môi trường tính toán trên Google Antigravity đọc và xử lý hàng trăm nghìn bản ghi CSV hoàn toàn chính xác.",
            "Sai. Vì các phép tính thống kê, KPI và đối soát trong ngành dược vẫn tuân theo quy tắc toán học xác định tiêu chuẩn.",
            "Sai. Vì dán toàn bộ tệp dữ liệu thô vào câu lệnh nhắc còn gây quá tải ngữ cảnh nặng hơn; điều cần là phân rã quy trình và gọi công cụ chuẩn.",
        ],
    },
    {
        "stem": "Trong bảng kết quả kiểm định của một nhóm sinh viên, tệp `longchau_clean_sales.csv` vẫn còn tồn tại 2 bản ghi có `Unit_Price = 15.800.000` đồng cho 1 vỉ thuốc cảm thông thường (giá chuẩn 15.800 đồng, do lỗi nhập thừa ba số không). Dù nhóm đã chạy hàm kiểm tra không có ô rỗng `isnull().sum() == 0`, tại sao lỗi nghiêm trọng này vẫn lọt qua?",
        "correct": "Chỉ mới kiểm tra tính đầy đủ không rỗng mà bỏ sót bước kiểm tra miền giá trị hợp lệ và đối chiếu ngưỡng giá trần danh mục",
        "distractors": [
            "Vì hàm kiểm tra giá trị rỗng trong kịch bản lệnh tự động nhân thêm một nghìn lần vào cột đơn giá bán lẻ",
            "Vì lỗi nhập thừa ba chữ số không chỉ có thể phát hiện được bằng mắt thường chứ không công cụ thống kê nào tìm ra",
            "Vì đơn giá 15,8 triệu đồng một vỉ thuốc cảm nằm hoàn toàn bên trong khoảng tứ phân vị bình thường của nhà thuốc",
        ],
        "exp_correct": "Đúng. Vì kiểm tra `NULL` chỉ thuộc chiều Tính đầy đủ (`Completeness`); để bắt lỗi gõ thừa số 0 gấp 1.000 lần giá thực, bắt buộc phải kết hợp chiều Tính hợp lệ/Chính xác (`Domain Range Check / Price Cap` hoặc phát hiện ngoại lai `IQR / Z-Score`).",
        "exp_distractors": [
            "Sai. Vì hàm `isnull().sum()` chỉ đếm số ô trống, hoàn toàn không biến đổi giá trị của cột đơn giá.",
            "Sai. Vì cả quy tắc đối chiếu giá trần danh mục lẫn thuật toán `Z-Score / IQR` trong kịch bản lệnh đều bắt được điểm vọt gấp 1.000 lần này ngay lập tức.",
            "Sai. Vì vỉ thuốc 15,8 triệu đồng cao gấp hàng chục lần `Q3 + 1,5*IQR`, nằm cực xa bên ngoài hàng rào ngoại lai.",
        ],
    },
    {
        "stem": "Khi so sánh hiệu quả giữa nhóm khách mua Thuốc kê đơn (có dược sĩ tư vấn: `Mean AOV = 620.000` đồng) và nhóm mua Thuốc không kê đơn (`Mean AOV = 145.000` đồng) tại FPT Long Châu, một sinh viên đề xuất: 'Nên ngừng bán toàn bộ thuốc không kê đơn giá rẻ để kéo chỉ số AOV toàn chuỗi tăng vọt lên 620.000 đồng'. Phản biện kinh doanh nào vạch rõ sai lầm của đề xuất này?",
        "correct": "Tối ưu cực đoan chỉ số trung bình AOV bằng cách cắt bỏ nhóm hàng thu hút lưu lượng khách sẽ làm sụp đổ tổng doanh thu và mất tệp khách hàng",
        "distractors": [
            "Nếu ngừng bán nhóm thuốc không kê đơn giá 145.000 đồng thì chỉ số AOV trung bình của toàn chuỗi sẽ giảm xuống dưới 100.000 đồng",
            "Nhóm thuốc không kê đơn luôn có giá trị hóa đơn trung bình cao hơn nhóm thuốc kê đơn nhưng kịch bản lệnh đã hiển thị ngược dấu",
            "Việc ngừng bán thuốc thông thường sẽ giúp tổng số lượng giao dịch hàng ngày tại mỗi nhà thuốc tăng gấp ba lần ngay lập tức",
        ],
        "exp_correct": "Đúng. Vì đây là bẫy tối ưu cục bộ một chỉ số tỷ lệ (`Metric Gaming / Denominator Trap`): thuốc không kê đơn (cảm sốt, bổ sung khoáng lẻ) chiếm số lượng đơn lớn và là phễu kéo khách ghé nhà thuốc; bỏ đi tuy `AOV` tăng nhưng tổng số đơn và tổng doanh thu sụt giảm nặng nề.",
        "exp_distractors": [
            "Sai. Vì về mặt toán học thuần túy, bỏ nhóm giá thấp 145.000 đồng thì trung bình cộng của phần còn lại đúng là tăng lên 620.000 đồng, nhưng tổng doanh thu lại thiệt hại lớn.",
            "Sai. Vì số liệu `620.000 > 145.000` hoàn toàn hợp lý với thực tế đơn thuốc điều trị nhiều ngày có giá trị cao hơn mua lẻ vài viên thuốc thường.",
            "Sai. Vì cắt bỏ danh mục hàng thiết yếu hàng ngày chỉ làm khách bỏ sang hiệu thuốc khác chứ không thể làm tăng gấp ba số giao dịch.",
        ],
    },
    {
        "stem": "Trong nhật ký tiến trình thực thi (`Execution Trace`) nộp kèm bài thi giữa môn, giám khảo thấy ở Bước 2 kịch bản tính toán xác định xuất ra `Median_AOV = 285.000` đồng, nhưng trong tệp báo cáo văn bản `longchau_midterm_exam_report.md` ở Bước 4 lại ghi `'Trung vị giá trị đơn thuốc đạt 342.000 đồng'` (trùng với con số `Mean` ở dòng trên). Lỗi này cho thấy thí sinh đã bỏ qua bước kiểm soát nào?",
        "correct": "Thiếu bước đối soát kiểm chứng chéo giữa con số trích dẫn trong báo cáo văn bản với đầu ra thực tế của công cụ tính toán",
        "distractors": [
            "Thiếu bước thử lại kết nối mạng theo chu kỳ tăng dần khi tải tệp dữ liệu từ thư mục máy tính cá nhân",
            "Thiếu bước làm phẳng cấu trúc tệp CSV hai chiều trước khi tính toán chỉ số trung vị và trung bình cộng",
            "Do số trung vị và số trung bình cộng trong ngành dược phẩm luôn bắt buộc phải được làm tròn cho bằng nhau",
        ],
        "exp_correct": "Đúng. Vì khi tổng hợp văn bản, mô hình ngôn ngữ đã lấy nhầm dòng `Mean` (342.000) gán cho `Median` (lẽ ra là 285.000); thực hiện Kiểm chứng hai lớp (`Dual Verification` / `Data Sanity Check`) trước khi nộp bài sẽ phát hiện ngay lỗi chép nhầm chỉ số này.",
        "exp_distractors": [
            "Sai. Vì đọc tệp cục bộ trên ổ đĩa đã thành công và kịch bản đã tính đúng 285.000 đồng, không phải lỗi mạng.",
            "Sai. Vì tệp CSV vốn đã là bảng phẳng hai chiều và công cụ tính toán đã xuất kết quả chính xác trong nhật ký.",
            "Sai. Vì `Mean` và `Median` là hai đại lượng thống kê khác nhau, ép ghi trùng nhau là sai lệch số liệu báo cáo.",
        ],
    },
    {
        "stem": "Một chi nhánh FPT Long Châu báo cáo tỷ lệ hoàn thành kế hoạch tháng đạt 104% (vượt chỉ tiêu), nhưng khi AI Agent kiểm tra chi tiết lịch sử giao dịch theo ngày thì thấy suốt 28 ngày đầu tháng chi nhánh chỉ đạt 65% tiến độ, riêng ngày 30 cuối tháng xuất hiện 4 hóa đơn bán buôn lô lớn với mức chiết khấu kịch trần làm biên lãi bằng 0%. Chẩn đoán quản trị nào sâu sắc nhất?",
        "correct": "Dấu hiệu đẩy doanh số ảo cuối kỳ bằng đơn bán sỉ không lợi nhuận để đạt KPI bề nổi, che giấu hiệu suất bán lẻ thực đang suy yếu",
        "distractors": [
            "Chứng tỏ sức mua bán lẻ tự nhiên của người dân khu vực đó luôn tập trung duy nhất vào ngày cuối cùng của mỗi tháng",
            "Khẳng định mô hình kinh doanh bán sỉ biên lợi nhuận bằng không là động lực tăng trưởng lãi ròng bền vững nhất cho chuỗi",
            "Chứng minh 28 ngày đầu tháng hệ thống máy tính tiền bị hỏng hoàn toàn không ghi nhận được bất kỳ giao dịch nào",
        ],
        "exp_correct": "Đúng. Vì kết hợp phân tích chuỗi thời gian trong tháng (`End-of-month Spike`) với biên lợi nhuận đơn hàng giúp AI Agent vạch trần hành vi chạy chỉ tiêu doanh thu gộp cuối kỳ (`Channel Stuffing`) không mang lại lãi gộp thực chất.",
        "exp_distractors": [
            "Sai. Vì nhu cầu thuốc chữa bệnh của người dân diễn ra hàng ngày chứ không dồn đột biến 39% kế hoạch tháng vào 4 đơn sỉ ngày 30.",
            "Sai. Vì bán hàng biên lãi gộp 0% còn phải gánh thêm chi phí vận hành nhà thuốc và lương nhân viên nên thực chất gây lỗ ròng.",
            "Sai. Vì 28 ngày đầu vẫn ghi nhận đều đặn 65% tiến độ doanh thu chứ không phải hệ thống thu ngân ngừng hoạt động.",
        ],
    },
    {
        "stem": "Khi xử lý cột `Discount_Amount` trong dữ liệu thô của FPT Long Châu, có 15 dòng ghi giá trị `0` (không có khuyến mãi) và 5 dòng ghi `Discount_Amount > Gross_Amount` (tiền giảm giá lớn hơn cả tổng tiền hàng trước giảm, làm `Total_Amount` bị âm). Cách phân loại xử lý nào của AI Agent thể hiện tư duy kiểm định dữ liệu chuẩn mực?",
        "correct": "Bảo toàn 15 dòng chiết khấu bằng không là hợp lệ, đồng thời cách ly 5 dòng chiết khấu vượt giá trị hàng để kiểm tra lỗi cấu hình mã giảm giá",
        "distractors": [
            "Cách ly cả 20 dòng vào danh sách lỗi vì mọi giao dịch bán lẻ tại nhà thuốc đều bắt buộc phải có tiền chiết khấu lớn hơn không",
            "Giữ nguyên cả 5 dòng chiết khấu vượt tiền hàng trong tệp dữ liệu sạch vì nhà thuốc thường xuyên tặng kèm tiền mặt cho người mua",
            "Tự động hoán đổi giá trị giữa cột tiền chiết khấu và cột tổng tiền gộp trên 5 dòng đó mà không cần ghi nhận nhật ký kiểm tra",
        ],
        "exp_correct": "Đúng. Vì bán đúng giá niêm yết (`Discount = 0`) là giao dịch chuẩn phổ biến nhất; ngược lại `Discount > Gross_Amount` vi phạm bất biến logic tài chính (`0 <= Discount <= Gross_Amount`) nên phải tách sang `longchau_quarantine.csv`.",
        "exp_distractors": [
            "Sai. Vì thuốc kê đơn và phần lớn dược phẩm bán đúng giá niêm yết có chiết khấu bằng 0, cách ly sẽ loại nhầm dữ liệu chuẩn.",
            "Sai. Vì chiết khấu vượt quá giá trị hàng làm thành tiền âm là lỗi nhập liệu hoặc lỗi chồng mã khuyến mãi, không thể để bẩn tệp sạch.",
            "Sai. Vì tự ý tráo cột dữ liệu khi chưa xác minh nguyên nhân gốc là sửa mò làm sai lệch chứng từ gốc.",
        ],
    },
    {
        "stem": "Để đánh giá liệu việc mở rộng danh mục Dược mỹ phẩm tại các nhà thuốc hạng `Standard` của FPT Long Châu có thực sự hiệu quả hay không, AI Agent thấy chỉ số tăng trưởng doanh thu nhóm hàng này đạt +120% so với quý trước, nhưng quy mô tuyệt đối chỉ tăng từ 5 triệu lên 11 triệu đồng/tháng và tồn kho tăng thêm 85 triệu đồng. Nhận định phân tích nào toàn diện nhất?",
        "correct": "Tốc độ tăng phần trăm cao do nền cơ sở quá nhỏ (hiệu ứng nền thấp), quy mô thu về chưa tương xứng với lượng vốn tồn kho bị chôn thêm",
        "distractors": [
            "Mức tăng trưởng +120% khẳng định đây là ngành hàng chủ lực tạo dòng tiền lớn nhất toàn chuỗi nên cần nhập gấp mười lần lượng tồn",
            "Con số tăng thêm 6 triệu đồng doanh thu mỗi tháng đã dư sức thu hồi toàn bộ 85 triệu đồng hàng tồn kho chỉ trong vòng một tuần lễ",
            "Tỷ lệ tăng trưởng phần trăm cao luôn đồng nghĩa với hiệu quả sử dụng vốn lưu động đạt mức tối ưu bất kể giá trị tồn kho",
        ],
        "exp_correct": "Đúng. Vì đây là bẫy hiệu ứng nền thấp (`Low Base Effect`): +120% nghe rất ấn tượng nhưng thực chất chỉ tăng 6 triệu doanh thu/tháng, trong khi chôn thêm 85 triệu tồn kho (vòng quay cực chậm > 14 tháng), tiềm ẩn rủi ro cận hạn lớn.",
        "exp_distractors": [
            "Sai. Vì nhìn riêng con số +120% mà nhập gấp 10 lần sẽ đẩy tồn kho dược mỹ phẩm tại cửa hàng nhỏ lên mức ứ đọng nghiêm trọng.",
            "Sai. Vì với doanh thu 11 triệu/tháng (chưa trừ giá vốn), phải mất hơn nửa năm đến một năm mới giải phóng hết 85 triệu tồn kho chứ không thể trong 1 tuần.",
            "Sai. Vì hiệu quả vốn lưu động phụ thuộc vào vòng quay tồn kho và lãi gộp thu về trên vốn bỏ ra, không thể chỉ nhìn `% tăng doanh thu`.",
        ],
    },

    # ==================== CÂU 34 - 45: SÁNG TẠO (difficulty = 6) ====================
    {
        "stem": "Trong bài kiểm tra thực hành giữa môn tại FPT Long Châu, bạn cần thiết kế kiến trúc AI Agent đầu cuối trên Google Antigravity thực thi liền mạch từ dữ liệu thô đến báo cáo quản trị. Chuỗi điều phối 4 gói kỹ năng tuần tự kèm chốt chặn nào dưới đây đạt chuẩn mực cao nhất?",
        "correct": "Kiểm định làm sạch tách cách ly -> Khám phá thống kê EDA bền vững -> Phân tích KPI và chẩn đoán PVM -> Tổng hợp báo cáo Minto có kiểm chứng hai lớp",
        "distractors": [
            "Viết báo cáo nhận định chiến lược trước -> Vẽ biểu đồ cơ cấu -> Tính trung bình cộng trên tệp thô -> Cuối cùng mới lọc bỏ các dòng trùng lặp",
            "Gộp chung cả bốn nhiệm vụ vào một câu lệnh tự tính nhẩm trong hội thoại mà không tạo tệp dữ liệu sạch trung gian hay nhật ký thực thi",
            "Chạy thẳng mô hình phân tích KPI dược sĩ trên tệp dữ liệu gốc còn lẫn đơn âm và trùng mã đơn để tiết kiệm nửa thời gian làm bài thi",
        ],
        "exp_correct": "Đúng. Vì kiến trúc đường ống phân tích chuẩn bắt buộc làm sạch và khóa chốt toàn vẹn dữ liệu trước (`Data Quality Gate`), tiếp nối bằng `EDA`, tính `KPI/Diagnostic` trong môi trường cô lập (Sandbox) qua tệp sạch trung gian, và chốt bằng báo cáo `Minto` có `Dual Verification`.",
        "exp_distractors": [
            "Sai. Vì viết báo cáo và tính thống kê trước khi khử trùng lặp là đảo ngược quy trình, khiến toàn bộ số liệu đã xuất bị sai lệch hết.",
            "Sai. Vì thiếu tệp dữ liệu sạch `.csv`, thiếu nhật ký thực thi và tự tính nhẩm vừa vi phạm quy chế nộp bài vừa gây sai số học.",
            "Sai. Vì bỏ qua bước làm sạch sẽ làm lệch bảng xếp hạng dược sĩ và sai tỷ lệ hoàn thành kế hoạch của các nhà thuốc.",
        ],
    },
    {
        "stem": "Ban Giám đốc FPT Long Châu muốn nâng cấp kỹ năng Kiểm định dữ liệu đơn thuốc của AI Agent để vừa bảo vệ độ chính xác tài chính vừa giám sát tuân thủ an toàn dược phẩm nghiêm ngặt. Bạn nên thiết kế bộ quy tắc phân luồng tự động nào cho tệp `longchau_quarantine.csv`?",
        "correct": "Phân loại nhãn lỗi riêng biệt gồm trùng mã đơn, lệch công thức thành tiền, tuổi ngoài `[18-85]` và thuốc kê đơn thiếu mã dược sĩ để chuyển đúng bộ phận xử lý",
        "distractors": [
            "Gom chung mọi dòng nghi vấn vào một tệp không có cột nguyên nhân lỗi rồi thiết lập lịch tự động xóa sạch vào cuối mỗi ca làm việc",
            "Chỉ kiểm tra duy nhất cột tổng tiền lớn hơn không còn bỏ qua hoàn toàn cột bắt buộc kê đơn và cột mã dược sĩ tư vấn tại quầy",
            "Tự động điền tên một dược sĩ bất kỳ trong ca trực vào tất cả các đơn thuốc kháng sinh bị khuyết người phụ trách để hợp thức hóa hồ sơ",
        ],
        "exp_correct": "Đúng. Vì gắn mã lý do cách ly tường minh (`DUPLICATE_ID`, `FORMULA_MISMATCH`, `INVALID_AGE`, `MISSING_PHARMACIST_ON_RX`) giúp phòng Công nghệ, Kế toán và Quản lý Dược xử lý đúng thẩm quyền từng nhóm sự cố.",
        "exp_distractors": [
            "Sai. Vì không gắn nhãn lý do khiến người rà soát phải dò lại từ đầu, và tự động xóa tệp cách ly vi phạm nghiêm trọng nguyên tắc bảo toàn dữ liệu.",
            "Sai. Vì bỏ qua kiểm soát thuốc kê đơn thiếu dược sĩ tạo rủi ro vi phạm quy chế chuyên môn ngành y dược.",
            "Sai. Vì gán khống mã dược sĩ cho đơn thuốc người đó không trực tiếp tư vấn là làm giả hồ sơ trách nhiệm chuyên môn y tế.",
        ],
    },
    {
        "stem": "Để đánh giá công bằng hiệu suất của đội ngũ dược sĩ trên toàn chuỗi 1.600 nhà thuốc FPT Long Châu có sự khác biệt lớn về vị trí đắc địa (`Flagship` và `Standard`) cũng như ca làm việc, bạn thiết kế Khung chỉ số đánh giá dược sĩ đa chiều nào cho AI Agent để tránh bẫy thiên vị quy mô?",
        "correct": "Kết hợp doanh thu thuần trên mỗi giờ công thực tế, tỷ lệ hoàn thành định mức theo hạng cửa hàng và tỷ trọng tư vấn đúng danh mục chăm sóc sức khỏe",
        "distractors": [
            "Chỉ xếp hạng duy nhất theo tổng số tiền mặt thu được trong tháng mà không xét đến số giờ trực hay phân hạng quy mô chi nhánh",
            "Chỉ chấm điểm dựa trên số lượng hóa đơn bán lẻ vỉ thuốc giá dưới hai mươi nghìn đồng để khuyến khích tách nhỏ đơn hàng của khách",
            "Đánh giá hoàn toàn dựa trên thâm niên tuổi đời của dược sĩ mà không sử dụng bất kỳ dữ liệu giao dịch thực tế nào từ hệ thống POS",
        ],
        "exp_correct": "Đúng. Vì chuẩn hóa theo giờ công (`Productivity per Hour`), đối chiếu với chuẩn cùng hạng cửa hàng (`Tier-adjusted Target`) và chất lượng cơ cấu tư vấn đảm bảo đo đúng nỗ lực và chuyên môn thực của từng dược sĩ.",
        "exp_distractors": [
            "Sai. Vì chỉ dùng tổng tiền thô sẽ luôn ưu ái nhân sự đứng ở nhà thuốc ngã tư lớn đông khách sẵn.",
            "Sai. Vì thưởng theo số lượng hóa đơn nhỏ sẽ kích thích hành vi xé lẻ 1 lần mua của khách thành 3-4 hóa đơn để gian lận KPI.",
            "Sai. Vì bỏ qua hoàn toàn dữ liệu hiệu suất thực tế khiến hệ thống đánh giá mất động lực phấn đấu và thiếu căn cứ định lượng.",
        ],
    },
    {
        "stem": "Chuỗi FPT Long Châu lưu trữ danh mục hàng chục nghìn mã thuốc và lịch sử hàng triệu hóa đơn trên cơ sở dữ liệu SQL, kết hợp bảng định mức thưởng dược sĩ trên tệp Excel. Khi thiết kế quy trình phân tích hàng tháng theo mô hình `MCP - Tools - Skills`, bạn tổ chức luồng xử lý như thế nào để đạt chuẩn `Context Offloading`?",
        "correct": "Dùng MCP kiểm tra lược đồ SQL, giao kịch bản lệnh lọc nối và tính bảng chỉ số theo chi nhánh lưu tệp trung gian rồi chỉ nạp bảng tổng hợp bất thường cho Agent",
        "distractors": [
            "Dùng cổng MCP xuất toàn bộ năm triệu dòng hóa đơn chi tiết thành văn bản thô nạp thẳng vào cửa sổ hội thoại để mô hình tự cộng tổng",
            "Yêu cầu quản lý vùng mở từng tệp của 1.600 nhà thuốc gõ tay số tổng vào khung trò chuyện mỗi sáng để AI Agent viết lời nhận xét",
            "Lưu cứng toàn bộ dữ liệu giao dịch của khách hàng vào bên trong tệp tài liệu hướng dẫn `SKILL.md` để không cần kết nối cơ sở dữ liệu",
        ],
        "exp_correct": "Đúng. Vì thiết kế này phân vai chuẩn xác: MCP kết nối an toàn chỉ đọc, công cụ xác định xử lý khối lượng triệu dòng ngoài bộ nhớ hội thoại, và AI Agent chỉ tiêu thụ bảng chỉ số đã tinh gọn theo quy tắc của `SKILL.md`.",
        "exp_distractors": [
            "Sai. Vì đẩy 5 triệu dòng vào cửa sổ ngữ cảnh sẽ gây tràn bộ nhớ ngay lập tức và làm tê liệt phiên làm việc.",
            "Sai. Vì nhập tay số liệu 1.600 cửa hàng tốn hàng trăm giờ công và phát sinh sai sót con người, xóa bỏ lợi ích tự động hóa.",
            "Sai. Vì tệp `SKILL.md` chỉ dùng để lưu quy trình, công thức và quy tắc nghiệp vụ chứ tuyệt đối không phải nơi chứa dữ liệu giao dịch.",
        ],
    },
    {
        "stem": "Nhằm giải quyết bài toán tồn kho thuốc và thực phẩm chức năng cận hạn sử dụng tại một số nhà thuốc FPT Long Châu trong khi các nhà thuốc khác cùng thành phố lại đứt hàng OOS chính mã đó, bạn thiết kế kỹ năng Đề xuất điều chuyển nội bộ thông minh cho AI Agent theo logic toán học nào?",
        "correct": "Ghép tồn kho cận hạn với tốc độ bán ngày của từng điểm bán để tự động ghép cặp điều chuyển từ nơi dư thừa chậm luân chuyển sang nơi sắp hết hàng cùng tỉnh",
        "distractors": [
            "Phát lệnh nhập mua bổ sung thêm lô hàng mới từ nhà sản xuất cho các điểm thiếu hàng còn các điểm dư hàng cận hạn thì giữ im chờ hết hạn tiêu hủy",
            "Điều chuyển ngẫu nhiên hàng cận hạn từ các nhà thuốc trung tâm đông khách về các nhà thuốc mới mở chưa có khách mua mặt hàng đó",
            "Giảm giá bán xả lỗ 80% trên toàn bộ 1.600 nhà thuốc cả nước ngay khi chỉ có một chi nhánh duy nhất bị dư tồn kho mười hộp thuốc",
        ],
        "exp_correct": "Đúng. Vì cân bằng tồn kho ngang hàng nội bộ (`Inter-store Stock Rebalancing`) dựa trên `Days of Supply` và hạn dùng còn lại giúp vừa cứu doanh số mất do OOS ở điểm bán nhanh, vừa giải phóng hàng cận hạn không phải hủy bỏ.",
        "exp_distractors": [
            "Sai. Vì vừa tốn vốn mua mới vừa chịu lỗ tiêu hủy hàng cũ trong cùng một thành phố là lãng phí kép trong quản trị chuỗi cung ứng.",
            "Sai. Vì chuyển hàng cận hạn sang điểm mới mở bán chậm càng làm chắc chắn lô hàng đó không kịp tiêu thụ trước ngày hết hạn.",
            "Sai. Vì xả lỗ 80% toàn quốc vì tồn dư cục bộ ở 1 cửa hàng sẽ phá vỡ mặt bằng giá và đánh sập lợi nhuận gộp toàn hệ thống.",
        ],
    },
    {
        "stem": "Khi thiết kế Phần 4 của Phiếu trình bày bài làm thực hành (`DATA SANITY CHECK` - Đối soát toàn vẹn & Kiểm chứng số học) cho kỳ thi giữa môn tại FPT Long Châu, bộ 4 tiêu chí tự kiểm định nào bắt buộc sinh viên phải xác nhận đạt 100% trước khi đóng gói nộp bài?",
        "correct": "Bảo toàn số dòng gốc bằng sạch cộng cách ly, 100% phép tính chạy qua môi trường cô lập, tệp sạch 0 ô rỗng và báo cáo chuẩn tháp Minto",
        "distractors": [
            "Số trang báo cáo phải dài trên năm mươi trang, dùng nhiều biểu tượng cảm xúc trang trí, giấu các chi nhánh lỗ và tự làm tròn số liệu",
            "Xóa hết các tệp kịch bản tính toán trung gian, chỉ giữ lại kết quả nhẩm của mô hình ngôn ngữ và đặt kết luận quan trọng ở dòng cuối cùng",
            "Gộp chung tệp cách ly vào tệp dữ liệu sạch để đủ số dòng ban đầu, bỏ qua kiểm tra giá trị rỗng và viết báo cáo theo trình tự nhật ký cá nhân",
        ],
        "exp_correct": "Đúng. Vì đây chính là 4 tiêu chí kiểm chứng chất lượng cốt lõi trong mẫu Phiếu trình bày bài làm chuẩn của học phần: bảo toàn dòng dữ liệu, tính toán xác định qua môi trường cô lập (Sandbox), độ sạch tệp đầu ra 0 `NaN/Null`, và cấu trúc trình bày `Minto Pyramid`.",
        "exp_distractors": [
            "Sai. Vì học liệu và báo cáo nghiêm cấm dùng biểu tượng cảm xúc (Unicode), cấm che giấu số liệu xấu và không chạy theo số trang dài dòng.",
            "Sai. Vì tệp kịch bản tính toán và nhật ký thực thi là minh chứng bắt buộc của Sản phẩm 2, và Minto yêu cầu đặt kết luận lên đầu.",
            "Sai. Vì trộn ngược dòng lỗi cách ly vào tệp sạch làm hỏng hoàn toàn kết quả làm sạch dữ liệu ở Nhiệm vụ 1.",
        ],
    },
    {
        "stem": "Giả sử trong kỳ thi mở rộng, FPT Long Châu cung cấp thêm bảng lịch sử chương trình khuyến mãi (một ngành hàng dược mỹ phẩm có nhiều mã giảm giá chồng nhau trong tháng) để nối với bảng doanh số đơn thuốc. Bạn thiết kế quy tắc phòng chống lỗi `Fan-out Trap` trong kịch bản của AI Agent như thế nào?",
        "correct": "Chỉ nối theo mã khuyến mãi duy nhất gắn trực tiếp trên từng dòng hóa đơn hoặc gom nhóm bảng khuyến mãi về cấp độ 1 dòng trên khóa nối trước khi ghép",
        "distractors": [
            "Nối trực tiếp hai bảng theo tên ngành hàng rộng rồi giữ nguyên tất cả các dòng nhân bản để tính tổng doanh thu khuyến mãi cao hơn thực tế",
            "Dùng phép nối chéo giữa bảng hóa đơn và bảng danh mục chương trình khuyến mãi rồi lọc ngẫu nhiên lấy năm mươi dòng đầu tiên",
            "Xóa cột tiền chiết khấu thực tế trên hóa đơn và thay bằng tổng cộng tất cả các mức giảm giá từng xuất hiện trong quý của ngành hàng đó",
        ],
        "exp_correct": "Đúng. Vì kiểm soát độ chi tiết (`Grain Control`) bằng khóa định danh duy nhất `promo_id` hoặc gom nhóm trước khi nối (`Pre-aggregation`) đảm bảo bất biến số dòng hóa đơn không bị nhân bội.",
        "exp_distractors": [
            "Sai. Vì nối theo tên ngành hàng khi một ngành có nhiều chương trình sẽ nhân bản mọi hóa đơn của ngành đó lên nhiều lần.",
            "Sai. Vì nối chéo rồi cắt ngẫu nhiên 50 dòng phá hủy hoàn toàn ý nghĩa thống kê và tính toàn vẹn của tập dữ liệu gốc.",
            "Sai. Vì cộng dồn mọi mức giảm giá trong quý áp vào một đơn lẻ sẽ làm âm giá trị thanh toán và sai lệch hoàn toàn thực tế.",
        ],
    },
    {
        "stem": "Để phát hiện sớm rủi ro gian lận nội bộ tại quầy thu ngân chuỗi nhà thuốc (ví dụ: nhân viên lạm dụng quyền nhập chiết khấu tay hoặc tạo đơn hoàn trả khống sau khi khách đã rời quầy), bạn thiết kế Kỹ năng Phát hiện bất thường đa quy tắc cho AI Agent của FPT Long Châu như thế nào?",
        "correct": "Kết hợp quy tắc nghiệp vụ cứng với thống kê so sánh tỷ lệ đơn hoàn trả và tỷ lệ chiết khấu của từng thu ngân so với ngưỡng `Q3 + 1,5 * IQR` toàn vùng",
        "distractors": [
            "Tự động khóa tài khoản bán hàng của tất cả dược sĩ ngay khi có bất kỳ một khách hàng nào thực hiện đổi trả một hộp thuốc hợp lệ",
            "Chỉ kiểm tra tổng doanh thu toàn công ty vào ngày cuối năm tài chính mà không bao giờ phân tích chi tiết tới cấp độ mã nhân viên hay ca trực",
            "Yêu cầu mô hình ngôn ngữ đoán cảm tính xem mã định danh dược sĩ nào có con số trông đáng ngờ nhất mà không tính chỉ số thống kê",
        ],
        "exp_correct": "Đúng. Vì phối hợp Luật nghiệp vụ (chiết khấu vượt trần chính sách, hoàn trả ngoài giờ mở cửa) với Ngoại lai thống kê theo phân phối đồng đẳng (`Peer Group IQR / Z-Score` của tỷ lệ hoàn trả theo `Pharmacist_ID`) giúp khoanh vùng chính xác cá nhân dị biệt để kiểm toán.",
        "exp_distractors": [
            "Sai. Vì khóa tài khoản ngay khi phát sinh 1 đơn đổi trả hợp lệ sẽ làm ngưng trệ hoạt động phục vụ khách hàng tại quầy.",
            "Sai. Vì gian lận nhỏ lẻ bị chìm khuất trong số tổng toàn công ty, bắt buộc phải khoan sâu tới cấp độ nhân sự và ca trực mới phát hiện được.",
            "Sai. Vì phán đoán theo con số mã định danh là hoàn toàn vô căn cứ, vi phạm nguyên tắc chẩn đoán dựa trên bằng chứng số liệu.",
        ],
    },
    {
        "stem": "Ban Điều hành FPT Long Châu yêu cầu mỗi nhận định trong báo cáo giữa môn (`longchau_midterm_exam_report.md`) không chỉ nêu hiện tượng mà phải tuân thủ chặt chẽ khung 4 thành phần `F-C-A-I` kèm gắn nhãn Mức độ tin cậy (`Confidence Level`). Thiết kế mẫu đầu ra nào cho AI Agent đáp ứng trọn vẹn yêu cầu này?",
        "correct": "Trình bày đủ Phát hiện số liệu, Nguyên nhân đã kiểm chứng, Hành động rõ người và hạn hoàn thành, Tác động KPI dự kiến kèm nhãn độ tin cậy dựa trên độ đầy đủ dữ liệu",
        "distractors": [
            "Chỉ viết danh sách các câu khẩu hiệu động viên tinh thần nhân viên nhà thuốc và mặc định gắn nhãn độ tin cậy tuyệt đối cho mọi suy đoán",
            "Trình bày nguyên nhân suy diễn từ thị trường bên ngoài không có trong tệp dữ liệu và bỏ trống hoàn toàn phần hành động cũng như tác động tài chính",
            "Sao chép nguyên văn bảng dữ liệu CSV sáu mươi lăm dòng vào phần tóm tắt mà không rút ra phát hiện hay phân tích nguyên nhân gốc rễ nào",
        ],
        "exp_correct": "Đúng. Vì chuẩn hóa khuôn mẫu đầu ra (`Output Schema`) gồm đủ 4 mục `Finding - Cause - Action - Impact` đi kèm `Confidence Level` (Cao/Trung bình/Thấp dựa trên cỡ mẫu và chiều dữ liệu xác thực) biến báo cáo thành công cụ ra quyết định thực chiến.",
        "exp_distractors": [
            "Sai. Vì khẩu hiệu định tính thiếu bằng chứng số liệu và gắn độ tin cậy tuyệt đối một cách mù quáng sẽ dẫn dắt sai quyết định quản trị.",
            "Sai. Vì suy diễn ngoài dữ liệu kèm thiếu hành động và tác động thì chưa tạo thành nhận định có tính hành động (`Actionable Insight`).",
            "Sai. Vì đổ bảng dữ liệu thô lên báo cáo điều hành là thiếu bước tổng hợp tri thức từ dữ liệu.",
        ],
    },
    {
        "stem": "Khi chuỗi FPT Long Châu mở rộng thêm 200 nhà thuốc mới tại khu vực tuyến huyện trong quý tới, dữ liệu gửi về hàng ngày đôi khi gặp sự cố rớt mạng viễn thông vùng sâu hoặc lỗi phần mềm quầy xuất thiếu cột `Pharmacist_ID`. Bạn thiết kế Cơ chế xử lý lỗi 3 tầng cho đường ống dữ liệu nhà thuốc như thế nào?",
        "correct": "Thử lại có độ trễ tăng dần với lỗi rớt mạng; cách ly dòng lẻ sai miền tuổi/giá; ngắt mạch giữ bản sạch cũ và báo kỹ sư khi tệp mất cột `Pharmacist_ID`",
        "distractors": [
            "Xóa bỏ vĩnh viễn dữ liệu của toàn bộ 200 nhà thuốc tuyến huyện khỏi hệ thống báo cáo mỗi khi có một chi nhánh bị chậm mạng ba giây",
            "Tự động ghi đè bảng báo cáo doanh thu toàn quốc bằng giá trị không mỗi khi có một tệp dữ liệu chi nhánh bị đổi tên cột ngoài ý muốn",
            "Bỏ qua toàn bộ các lỗi mất cột và lỗi số tiền âm để nối thêm trực tiếp mọi tệp nhận được vào bảng chính thức mà không ghi nhật ký",
        ],
        "exp_correct": "Đúng. Vì kiến trúc 3 tầng phân định rành mạch: Tầng 1 (`Retry with Backoff` cho mạng tuyến huyện chập chờn), Tầng 2 (`Quarantine` cho bản ghi lẻ vi phạm quy tắc), và Tầng 3 (`Circuit Breaker` bảo toàn dữ liệu đích khi lệch lược đồ mất cột bắt buộc).",
        "exp_distractors": [
            "Sai. Vì xóa dữ liệu của 200 chi nhánh vì lỗi mạng thoáng qua 3 giây là phản ứng cực đoan gây mất mát dữ liệu diện rộng.",
            "Sai. Vì ghi đè số 0 lên báo cáo chính thức khi lỗi cấu trúc làm tê liệt hoạt động điều hành của ban giám đốc.",
            "Sai. Vì nối thêm mù quáng không kiểm soát cấu trúc và miền giá trị sẽ làm ô nhiễm toàn bộ kho dữ liệu quản trị.",
        ],
    },
    {
        "stem": "Để phân biệt rõ ràng xem mức chênh lệch doanh thu giữa nhóm nhà thuốc mở mới (`< 6 tháng`) và nhóm nhà thuốc lâu năm (`>= 6 tháng`) của FPT Long Châu đến từ số lượng đơn thuốc ghé mua hay đến từ giá trị trung bình mỗi đơn `AOV`, bạn thiết kế công thức phân rã nào trong kỹ năng chẩn đoán của AI Agent?",
        "correct": "Tách doanh thu bình quân nhà thuốc theo Số đơn nhân AOV rồi tính đóng góp chênh lệch từng nhân tố giữa hai nhóm thâm niên",
        "distractors": [
            "Cộng chung doanh thu của cả hai nhóm nhà thuốc lại rồi chia đều cho tổng số tỉnh thành phố mà không tách theo biến số thâm niên hoạt động",
            "Chỉ so sánh mã số định danh cửa hàng lớn nhất của nhóm mở mới với mã số cửa hàng nhỏ nhất của nhóm lâu năm trên bảng danh mục",
            "Lấy độ tuổi trung bình của khách hàng trừ đi số tháng hoạt động của nhà thuốc để ước tính tỷ lệ hoàn thành kế hoạch doanh thu",
        ],
        "exp_correct": "Đúng. Vì áp dụng cây nhân quả `Doanh thu/Nhà thuốc = Số đơn hàng * AOV` kết hợp phân rã đóng góp giữa hai nhóm đồng đẳng (`New vs Mature Cohort`) chỉ ra ngay nhà thuốc mới cần hỗ trợ kéo lưu lượng khách mới hay cần đào tạo kỹ năng tư vấn nâng `AOV`.",
        "exp_distractors": [
            "Sai. Vì gộp chung hai nhóm rồi chia cho số tỉnh làm biến mất hoàn toàn chiều phân tích thâm niên đang cần chẩn đoán.",
            "Sai. Vì mã định danh cửa hàng `LC_PHARM_xxx` chỉ là ký hiệu đánh số thứ tự, không mang giá trị đo lường hiệu suất kinh doanh.",
            "Sai. Vì phép trừ giữa tuổi khách hàng (năm) và thâm niên cửa hàng (tháng) hoàn toàn vô nghĩa về mặt kinh tế và toán học.",
        ],
    },
    {
        "stem": "Ở bước hoàn thiện cuối cùng của bài kiểm tra giữa môn tại FPT Long Châu, để đảm bảo báo cáo của bạn đạt điểm tuyệt đối cả về tính minh bạch kỹ thuật lẫn tính thuyết phục quản trị, cách đóng gói liên kết giữa Phiếu trình bày bài làm, Kịch bản tính toán và Báo cáo văn bản nào là chuyên nghiệp nhất?",
        "correct": "Đánh mã tham chiếu thống nhất từng nhiệm vụ, đính kèm câu lệnh điều phối, kịch bản tính toán xác định, bảng đối soát dòng và số liệu khớp tuyệt đối với báo cáo Minto",
        "distractors": [
            "Viết ba con số doanh thu hoàn toàn khác nhau ở Phiếu bài làm, tệp CSV sạch và Báo cáo cuối để hội đồng chấm thi tự chọn phương án phù hợp",
            "Chỉ nộp tệp văn bản báo cáo đã xóa hết bảng số liệu minh chứng và không cung cấp kịch bản lệnh hay tệp dữ liệu sạch để giữ bí mật cách tính",
            "Sao chép nguyên văn đề bài thi dán lại vào các ô kết quả của Phiếu trình bày bài làm mà không thực thi bất kỳ phép tính nào trên tập dữ liệu",
        ],
        "exp_correct": "Đúng. Vì tính nhất quán xuyên suốt (`End-to-End Traceability & Reproducibility`) từ câu lệnh điều phối -> kịch bản môi trường cô lập (Sandbox) -> tệp `.csv` sạch/cách ly -> bảng số liệu trong phiếu -> kết luận báo cáo Minto là tiêu chuẩn vàng của chuyên viên phân tích dữ liệu cùng AI Agent.",
        "exp_distractors": [
            "Sai. Vì ba sản phẩm bàn giao lệch số nhau chứng tỏ quy trình đứt gãy và vi phạm nghiêm trọng nguyên tắc một nguồn chân lý duy nhất.",
            "Sai. Vì không nộp tệp dữ liệu sạch và kịch bản thực thi là thiếu Sản phẩm 2 bắt buộc, không thể kiểm chứng tính trung thực số học.",
            "Sai. Vì dán lại đề bài mà không có kết quả đo đạc định lượng thực tế sẽ bị điểm 0 ở các tiêu chí thực thi và nhận định.",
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
    check_pre_ratios(QUESTIONS_S08, "S08")
    save_exit_quiz_14col(OUT_PATH, QUESTIONS_S08, seed=108)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
generate_data_s06.py
Authoring full 45 questions for Session 06 Exit Quiz (MWG - Business Metrics & KPIs).
Strict adherence to:
- 18 diff 10, 15 diff 11, 12 diff 6
- max(lens)/min(lens) <= 1.25
- 180 unique options, no distractor cloning
- Distinct explanations starting with "Đúng. Vì " and "Sai. Vì "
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
        "Tại một chi nhánh Thế Giới Di Động, Doanh thu gộp tháng 3 đạt `10 tỷ`, Giảm giá trực tiếp là `500 triệu` và Hàng bán bị trả lại là `300 triệu`. Doanh thu thuần (Net Revenue) là bao nhiêu?",
        [
            "Doanh thu thuần đạt 9,2 tỷ đồng (bằng Doanh thu gộp trừ đi các khoản giảm trừ doanh thu và hàng bán bị trả lại)",
            "Doanh thu thuần đạt 10,8 tỷ đồng (bằng Doanh thu gộp cộng thêm các khoản giảm giá và giá trị hàng bán bị hoàn trả)",
            "Doanh thu thuần đạt đúng 10,0 tỷ đồng vì các khoản giảm giá khuyến mãi được hạch toán sang chi phí của tháng kế tiếp",
            "Doanh thu thuần đạt 9,5 tỷ đồng vì chỉ trừ đi khoản giảm giá trực tiếp mà không tính giá trị hàng bán bị khách hoàn trả"
        ],
        [
            "Đúng. Vì Doanh thu thuần = Doanh thu gộp - Các khoản giảm trừ (Giảm giá, Chiết khấu thương mại, Hàng bán bị trả lại) = 10 tỷ - 0,5 tỷ - 0,3 tỷ = 9,2 tỷ đồng.",
            "Sai. Vì các khoản giảm giá và trả lại là giảm trừ doanh thu, không được cộng thêm vào doanh thu gộp.",
            "Sai. Vì nguyên tắc kế toán dồn tích yêu cầu trừ ngay các khoản giảm trừ doanh thu phát sinh trong kỳ báo cáo.",
            "Sai. Vì hàng bán bị trả lại cũng làm giảm doanh thu thực nhận, bắt buộc phải trừ khỏi doanh thu gộp."
        ]
    ),
    (
        10,
        "Ngành hàng Điện thoại của Thế Giới Di Động trong tuần qua ghi nhận tổng doanh thu đạt `4,5 tỷ đồng` từ `300 đơn hàng` thành công. Giá trị đơn hàng trung bình (AOV) của ngành hàng này là bao nhiêu?",
        [
            "AOV đạt 15 triệu đồng trên mỗi đơn hàng (tính bằng Tổng doanh thu chia cho Tổng số lượng đơn hàng thành công)",
            "AOV đạt 13,5 triệu đồng trên mỗi đơn hàng sau khi tự động trừ đi 10% thuế giá trị gia tăng trên toàn bộ hóa đơn",
            "AOV đạt 1,5 triệu đồng trên mỗi đơn hàng do lấy tổng số lượng đơn hàng chia ngược lại cho tổng số tiền doanh thu",
            "AOV đạt 45 triệu đồng trên mỗi đơn hàng vì ngành hàng điện thoại luôn có giá trị đơn hàng cố định ở mức cao"
        ],
        [
            "Đúng. Vì AOV (Average Order Value) = Tổng doanh thu / Tổng số đơn hàng = 4.500.000.000 / 300 = 15.000.000 đồng/đơn.",
            "Sai. Vì AOV tính trực tiếp trên doanh thu ghi nhận của các đơn hàng, không tự ý trừ thuế VAT trừ khi có quy ước riêng.",
            "Sai. Vì lấy số đơn chia cho số tiền là đảo ngược công thức, tính ra số đơn trên mỗi đồng doanh thu.",
            "Sai. Vì 45 triệu là con số tính toán sai lệch không có cơ sở toán học."
        ]
    ),
    (
        10,
        "Một cửa hàng Điện máy Xanh đạt Doanh thu thuần trong tháng là `8 tỷ đồng`, Giá vốn hàng bán (COGS) ghi nhận là `6,2 tỷ đồng`. Lợi nhuận gộp (Gross Profit) của cửa hàng đạt mức nào?",
        [
            "Lợi nhuận gộp đạt 1,8 tỷ đồng (xác định bằng Doanh thu thuần trừ đi toàn bộ Giá vốn hàng bán phát sinh trong kỳ)",
            "Lợi nhuận gộp đạt 14,2 tỷ đồng (xác định bằng Doanh thu thuần cộng dồn với toàn bộ Giá vốn hàng bán của cửa hàng)",
            "Lợi nhuận gộp đạt 2,0 tỷ đồng sau khi đã tự động làm tròn số liệu chênh lệch lên hàng tỷ nguyên vẹn gần nhất",
            "Lợi nhuận gộp đạt 6,2 tỷ đồng vì lợi nhuận gộp của chuỗi bán lẻ luôn bằng đúng với giá trị của giá vốn hàng bán"
        ],
        [
            "Đúng. Vì Lợi nhuận gộp (Gross Profit) = Doanh thu thuần - Giá vốn hàng bán (COGS) = 8,0 tỷ - 6,2 tỷ = 1,8 tỷ đồng.",
            "Sai. Vì giá vốn là chi phí trực tiếp tạo ra sản phẩm, phải trừ đi chứ không được cộng vào doanh thu.",
            "Sai. Vì báo cáo tài chính kế toán phải phản ánh chính xác số tuyệt đối, không được tự ý làm tròn sai lệch 200 triệu đồng.",
            "Sai. Vì lợi nhuận gộp là phần dôi ra sau giá vốn, không thể bằng chính giá vốn."
        ]
    ),
    (
        10,
        "Với Doanh thu thuần là `5 tỷ đồng` và Lợi nhuận gộp là `1,25 tỷ đồng`, Biên lợi nhuận gộp (Gross Profit Margin) của ngành hàng Gia dụng tại Thế Giới Di Động được tính bằng bao nhiêu phần trăm?",
        [
            "Biên lợi nhuận gộp đạt 25% (tính bằng Lợi nhuận gộp chia cho Doanh thu thuần rồi nhân với tỷ lệ một trăm phần trăm)",
            "Biên lợi nhuận gộp đạt 40% (tính bằng Lợi nhuận gộp chia cho Giá vốn hàng bán rồi nhân với tỷ lệ một trăm phần trăm)",
            "Biên lợi nhuận gộp đạt 20% (tính bằng Lợi nhuận gộp chia cho tổng chi phí vận hành cửa hàng trong toàn bộ tháng)",
            "Biên lợi nhuận gộp đạt 12,5% vì ngành hàng gia dụng có quy chuẩn biên lợi nhuận cố định bằng một phần tám doanh số"
        ],
        [
            "Đúng. Vì Biên lợi nhuận gộp (Gross Margin) = Gross Profit / Net Revenue = 1,25 tỷ / 5 tỷ = 25%.",
            "Sai. Vì lấy Gross Profit / COGS là công thức tính Markup (Tỷ lệ thặng dư trên giá vốn), không phải Gross Margin.",
            "Sai. Vì chia cho chi phí vận hành (OPEX) không ra biên lợi nhuận gộp.",
            "Sai. Vì 1,25 / 5 = 0,25 (25%), không phải 12,5%."
        ]
    ),
    (
        10,
        "Trang web Thegioididong.com trong ngày Black Friday ghi nhận `200.000 lượt truy cập (Sessions)` và tạo ra `6.000 đơn hàng` thành công. Tỷ lệ chuyển đổi đơn hàng (CVR) trong ngày này là bao nhiêu?",
        [
            "CVR đạt mức 3,0% (xác định bằng Tổng số đơn hàng thành công chia cho Tổng số lượt truy cập vào trang web bán lẻ)",
            "CVR đạt mức 30% (xác định bằng việc nhân đôi số lượng đơn hàng rồi chia cho mười phần trăm số lượt truy cập trang)",
            "CVR đạt mức 0,3% do nhầm lẫn vị trí dấu thập phân khi thực hiện phép chia giữa số lượng đơn với số lượng truy cập",
            "CVR đạt mức 12% vì các ngày đại lễ hội mua sắm luôn có tỷ lệ chuyển đổi trung bình cố định từ mười hai phần trăm"
        ],
        [
            "Đúng. Vì Tỷ lệ chuyển đổi (Conversion Rate - CVR) = Orders / Sessions = 6.000 / 200.000 = 0,03 = 3,0%.",
            "Sai. Vì 6.000 / 200.000 = 3%, không thể ra 30%.",
            "Sai. Vì 6.000 / 200.000 = 0,03 (tức 3%), nếu ra 0,3% là bị dịch nhầm 1 dấu thập phân.",
            "Sai. Vì CVR thực tế đo lường dựa trên số liệu ghi nhận, không dựa trên con số cố định giả định."
        ]
    ),
    (
        10,
        "Phòng Marketing Thế Giới Di Động chi `300 triệu đồng` cho chiến dịch Tết và mang về `1.500 khách hàng mới`. Chi phí thu hút một khách hàng mới (CAC) của chiến dịch này là bao nhiêu?",
        [
            "CAC đạt 200.000 đồng trên một khách hàng (tính bằng Tổng chi phí tiếp thị chia cho Số lượng khách hàng mới mang về)",
            "CAC đạt 500.000 đồng trên một khách hàng sau khi cộng thêm chi phí khấu hao mặt bằng các cửa hàng trên toàn quốc",
            "CAC đạt 20.000 đồng trên một khách hàng do chuyên viên tính nhẩm thiếu một chữ số 0 trong phép chia số học đơn giản",
            "CAC đạt 2.000.000 đồng trên một khách hàng vì chi phí tìm kiếm khách hàng điện thoại luôn rất đắt đỏ trên thị trường"
        ],
        [
            "Đúng. Vì Chi phí thu hút khách hàng (Customer Acquisition Cost - CAC) = Tổng chi phí Marketing / Số khách hàng mới = 300.000.000 / 1.500 = 200.000 đồng/khách.",
            "Sai. Vì CAC trong chiến dịch đo lường trực tiếp ngân sách tiếp thị mang lại khách mới, không phân bổ khấu hao mặt bằng.",
            "Sai. Vì 300 triệu / 1.500 = 200 nghìn, tính ra 20 nghìn là chia thiếu số 0.",
            "Sai. Vì 2.000.000 đồng là con số tính toán sai lệch nghiêm trọng."
        ]
    ),
    (
        10,
        "Chiến dịch quảng cáo Google Ads cho dòng sản phẩm iPhone 16 tiêu tốn ngân sách `80 triệu đồng` và mang lại doanh thu bán hàng trực tiếp là `480 triệu đồng`. Chỉ số ROAS của chiến dịch đạt bao nhiêu?",
        [
            "ROAS đạt 6,0x (xác định bằng Doanh thu thu được từ quảng cáo chia cho Chi phí quảng cáo đã giải ngân trong kỳ)",
            "ROAS đạt 16,7% (xác định bằng Chi phí quảng cáo chia cho Doanh thu bán hàng rồi nhân với một trăm phần trăm)",
            "ROAS đạt 4,0x sau khi trừ đi các chi phí dự phòng rủi ro kỹ thuật máy chủ tìm kiếm của bên thứ ba cung cấp dịch vụ",
            "ROAS đạt 400 triệu đồng vì chỉ số hoàn vốn quảng cáo được đo lường bằng số tiền chênh lệch đại số giữa hai đại lượng"
        ],
        [
            "Đúng. Vì Lợi tức trên chi phí quảng cáo (Return on Ad Spend - ROAS) = Revenue / Ad Spend = 480 triệu / 80 triệu = 6,0x (hoặc 600%), nghĩa là 1 đồng quảng cáo mang về 6 đồng doanh thu.",
            "Sai. Vì Ad Spend / Revenue = 16,7% là tỷ lệ chi phí quảng cáo trên doanh thu (ACOS / Ad Spend Ratio), không phải ROAS.",
            "Sai. Vì ROAS đo bằng tỷ số doanh thu trên chi phí, không tự ý trừ chi phí máy chủ.",
            "Sai. Vì ROAS là một tỷ số (lần/hệ số hoặc %), không phải số tiền tuyệt đối."
        ]
    ),
    (
        10,
        "Trên bảng dữ liệu bán hàng Google Sheets của Thế Giới Di Động, bạn cần tính tổng doanh thu ở cột D cho riêng ngành hàng `Laptop` ghi ở cột B. Công thức nào được viết đúng chuẩn?",
        [
            "Sử dụng công thức =SUMIF(B2:B, \"Laptop\", D2:D) với vùng điều kiện là cột B, điều kiện là Laptop và vùng tính tổng là cột D",
            "Sử dụng công thức =SUMIF(D2:D, \"Laptop\", B2:B) với vùng tính tổng đặt ở đầu tiên và vùng chứa điều kiện lọc đặt ở phía sau",
            "Sử dụng công thức =SUM(B2:B = \"Laptop\", D2:D) để phần mềm bảng tính tự động lọc và cộng dồn các giá trị thỏa mãn tiêu chí",
            "Sử dụng công thức =COUNTIF(B2:B, \"Laptop\") * AVERAGE(D2:D) để ước lượng tổng doanh thu của ngành hàng thông qua số lượng"
        ],
        [
            "Đúng. Vì cú pháp chuẩn của hàm SUMIF trong Google Sheets là `=SUMIF(range, criterion, [sum_range])`; ở đây range là B2:B (ngành hàng), criterion là 'Laptop', sum_range là D2:D (doanh thu).",
            "Sai. Vì SUMIF đặt vùng điều kiện lên trước và vùng tính tổng ở cuối; đặt ngược sẽ báo lỗi hoặc trả về kết quả sai.",
            "Sai. Vì hàm SUM không hỗ trợ biểu thức logic so sánh chuỗi trực tiếp như vậy.",
            "Sai. Vì nhân số đơn Laptop với doanh thu trung bình toàn bảng (bao gồm cả điện thoại, phụ kiện) sẽ tính sai lệch hoàn toàn."
        ]
    ),
    (
        10,
        "Để đếm tổng số lượng đơn hàng có trạng thái `Hoàn thành` xuất hiện tại cột E trong toàn bộ bảng dữ liệu giao dịch của MWG, công thức nào thực thi chính xác nhất?",
        [
            "Sử dụng công thức =COUNTIF(E2:E, \"Hoàn thành\") để đếm chính xác số ô chứa đúng cụm từ điều kiện văn bản được chỉ định",
            "Sử dụng công thức =COUNT(E2:E, \"Hoàn thành\") để hệ thống tự động nhận diện và tính tổng số dòng có trạng thái hoàn tất",
            "Sử dụng công thức =COUNTA(E2:E = \"Hoàn thành\") để đếm tất cả các ô logic trả về kết quả đúng trong toàn bộ trang tính",
            "Sử dụng công thức =SUMIF(E2:E, \"Hoàn thành\", 1) để cộng dồn mỗi dòng thỏa mãn điều kiện thành một đơn vị tương ứng"
        ],
        [
            "Đúng. Vì hàm COUNTIF có cú pháp `=COUNTIF(range, criterion)`, chuyên dùng để đếm số ô thỏa mãn một điều kiện cụ thể.",
            "Sai. Vì hàm COUNT chỉ đếm các ô chứa số, không thể đếm theo chuỗi văn bản điều kiện.",
            "Sai. Vì biểu thức logic trong COUNTA sẽ đếm cả giá trị FALSE vì FALSE vẫn là một giá trị không rỗng.",
            "Sai. Vì SUMIF cần đối số thứ 3 là một dải ô (range), không thể truyền số 1 tĩnh."
        ]
    ),
    (
        10,
        "Bạn cần tính tổng doanh thu (cột F) thỏa mãn đồng thời hai điều kiện: Ngành hàng ở cột B là `Gia dụng` và Khu vực ở cột C là `Miền Nam`. Công thức SUMIFS nào được viết chuẩn xác?",
        [
            "Sử dụng công thức =SUMIFS(F2:F, B2:B, \"Gia dụng\", C2:C, \"Miền Nam\") với vùng tính tổng F2:F được đặt ở vị trí đối số đầu tiên",
            "Sử dụng công thức =SUMIFS(B2:B, \"Gia dụng\", C2:C, \"Miền Nam\", F2:F) với vùng tính tổng F2:F được chuyển về đặt ở vị trí cuối cùng",
            "Sử dụng công thức =SUMIF(F2:F, AND(B2:B=\"Gia dụng\", C2:C=\"Miền Nam\")) để kết hợp hai điều kiện bằng hàm logic lồng nhau",
            "Sử dụng công thức =SUM(FILTER(F2:F, B2:B=\"Gia dụng\" + C2:C=\"Miền Nam\")) với dấu cộng biểu thị điều kiện giao nhau đồng thời"
        ],
        [
            "Đúng. Vì hàm SUMIFS có cú pháp `=SUMIFS(sum_range, criteria_range1, criterion1, [criteria_range2, criterion2, ...])`, trong đó vùng tính tổng luôn đứng đầu tiên.",
            "Sai. Vì đưa sum_range về cuối là nhầm sang cú pháp của hàm SUMIF (1 điều kiện); SUMIFS bắt buộc vùng tính tổng ở đầu.",
            "Sai. Vì SUMIF không nhận hàm AND làm điều kiện cho mảng nhiều dòng.",
            "Sai. Vì trong đại số logic, dấu cộng biểu thị điều kiện HOẶC (OR), còn dấu nhân (*) mới là điều kiện ĐỒNG THỜI (AND)."
        ]
    ),
    (
        10,
        "Để đếm số lượng đơn hàng có giá trị tiền (cột D) từ `10 triệu đồng trở lên` được thanh toán qua hình thức `Thẻ tín dụng` (cột E), công thức COUNTIFS nào viết chuẩn?",
        [
            "Sử dụng công thức =COUNTIFS(D2:D, \">=10000000\", E2:E, \"Thẻ tín dụng\") để kiểm tra đồng thời cả hai tiêu chí trên từng dòng",
            "Sử dụng công thức =COUNTIFS(D2:D >= 10000000, E2:E = \"Thẻ tín dụng\") bằng cách viết các toán tử so sánh trực tiếp bên ngoài",
            "Sử dụng công thức =COUNTIF(D2:D, \">=10000000\") + COUNTIF(E2:E, \"Thẻ tín dụng\") để cộng gộp kết quả đếm của hai điều kiện rời",
            "Sử dụng công thức =COUNTIFS(D2:D, E2:E, \">=10000000\", \"Thẻ tín dụng\") bằng cách gộp chung hai vùng điều kiện lại ở phía trước"
        ],
        [
            "Đúng. Vì cú pháp COUNTIFS là `=COUNTIFS(criteria_range1, criterion1, criteria_range2, criterion2, ...)`; điều kiện số học kèm toán tử so sánh phải được đặt trong cặp ngoặc kép `\">=10000000\"`.",
            "Sai. Vì toán tử `>=` đặt ngoài chuỗi sẽ báo lỗi cú pháp công thức.",
            "Sai. Vì cộng hai hàm COUNTIF là phép toán HOẶC (OR) và đếm lặp, không phải phép toán VÀ (AND).",
            "Sai. Vì cú pháp sai hoàn toàn cấu trúc cặp (vùng 1, điều kiện 1, vùng 2, điều kiện 2)."
        ]
    ),
    (
        10,
        "Doanh thu của chuỗi Thế Giới Di Động trong tháng 1 đạt `120 tỷ đồng`, sang tháng 2 đạt `138 tỷ đồng`. Tốc độ tăng trưởng doanh thu so với tháng trước (MoM Growth Rate) đạt bao nhiêu?",
        [
            "Tốc độ tăng trưởng MoM đạt +15,0% (tính bằng công thức lấy Doanh thu tháng 2 trừ Doanh thu tháng 1 rồi chia cho Doanh thu tháng 1)",
            "Tốc độ tăng trưởng MoM đạt +18,0% (tính bằng cách lấy con số chênh lệch tuyệt đối mười tám tỷ đồng chia cho mốc một trăm tỷ)",
            "Tốc độ tăng trưởng MoM đạt +115,0% do chuyên viên quên trừ đi một trăm phần trăm giá trị gốc ban đầu khi chuyển đổi số liệu",
            "Tốc độ tăng trưởng MoM đạt +8,7% vì lấy mức chênh lệch mười tám tỷ đồng chia cho giá trị doanh thu mới của tháng hai"
        ],
        [
            "Đúng. Vì MoM Growth Rate = (Revenue_T2 - Revenue_T1) / Revenue_T1 = (138 - 120) / 120 = 18 / 120 = +15,0%.",
            "Sai. Vì chia cho 100 tỷ là chia cho mẫu số giả định tùy tiện, mẫu số chuẩn phải là giá trị kỳ gốc tháng 1 (120 tỷ).",
            "Sai. Vì 138 / 120 = 1,15 (tức 115%), đây là tỷ lệ thực hiện so với kỳ trước; tăng trưởng phải lấy 115% - 100% = +15%.",
            "Sai. Vì chia cho doanh thu tháng 2 (18 / 138 = 13%) là lấy nhầm mẫu số kỳ báo cáo thay vì kỳ gốc."
        ]
    ),
    (
        10,
        "Khi tính chỉ số CVR trên Google Sheets bằng công thức `=Orders/Sessions`, nếu một chiến dịch mới chưa có lượt truy cập nào (`Sessions = 0`), bảng tính báo lỗi `#DIV/0!`. Cách bọc hàm nào xử lý sạch lỗi này?",
        [
            "Sử dụng công thức =IFERROR(Orders/Sessions, 0) để tự động trả về giá trị 0 an toàn thay vì làm gián đoạn bảng tính",
            "Sử dụng công thức =IFBLANK(Orders/Sessions, 0) để hệ thống nhận diện và chuyển đổi các phép tính chia cho số 0 về số không",
            "Sử dụng công thức =DELETE_ERROR(Orders/Sessions) để xóa bỏ hoàn toàn dòng dữ liệu bị lỗi khỏi trang tính của doanh nghiệp",
            "Tự động điền số 1 vào ô Sessions của tất cả các chiến dịch mới để né tránh lỗi chia cho số 0 của phần mềm bảng tính"
        ],
        [
            "Đúng. Vì IFERROR bắt mọi lỗi phát sinh (trong đó có lỗi chia cho 0 `#DIV/0!`) và trả về giá trị dự phòng 0 (hoặc `\"-\"`), giúp bảng tổng hợp và biểu đồ không bị lỗi gãy.",
            "Sai. Vì Google Sheets không có hàm nào tên là IFBLANK.",
            "Sai. Vì Google Sheets không có hàm nào tên là DELETE_ERROR.",
            "Sai. Vì tự ý bịa số 1 vào ô truy cập là làm sai lệch dữ liệu gốc (Sessions thật là 0)."
        ]
    ),
    (
        10,
        "Một chi nhánh Điện máy Xanh trong tháng có `1.200 đơn đặt hàng`, trong đó có `144 đơn bị khách hủy`. Tỷ lệ hủy đơn hàng (Cancellation Rate) của chi nhánh này được tính bằng bao nhiêu?",
        [
            "Tỷ lệ hủy đơn đạt 12,0% (xác định bằng Tổng số đơn bị hủy chia cho Tổng số đơn đặt hàng phát sinh trong toàn bộ tháng)",
            "Tỷ lệ hủy đơn đạt 1,2% do chuyên viên ghi nhầm dấu phẩy thập phân khi chuyển đổi tỷ số đại số sang định dạng phần trăm",
            "Tỷ lệ hủy đơn đạt 14,4% vì lấy số đơn hủy chia cho một nghìn đơn hàng tiêu chuẩn của quy chuẩn định mức ngành bán lẻ",
            "Tỷ lệ hủy đơn đạt 88,0% vì nhầm lẫn giữa tỷ lệ hủy đơn với tỷ lệ hoàn thành đơn hàng thành công của chi nhánh kinh doanh"
        ],
        [
            "Đúng. Vì Cancellation Rate = Số đơn hủy / Tổng số đơn đặt = 144 / 1.200 = 0,12 = 12,0%.",
            "Sai. Vì 144 / 1.200 = 12%, ghi 1,2% là sai lệch một bậc thập phân.",
            "Sai. Vì mẫu số phải là tổng đơn thực tế phát sinh (1.200 đơn), không thể chia cho định mức 1.000.",
            "Sai. Vì 88% là Tỷ lệ hoàn thành (Fulfillment Rate = 100% - 12%), không phải tỷ lệ hủy."
        ]
    ),
    (
        10,
        "Một cửa hàng Thế Giới Di Động có Lợi nhuận gộp là `1,6 tỷ đồng`, Chi phí vận hành cửa hàng (OPEX gồm tiền thuê nhà, lương nhân viên, điện nước) là `1,1 tỷ đồng`. Lợi nhuận thuần (Net Profit) là bao nhiêu?",
        [
            "Lợi nhuận thuần đạt 500 triệu đồng (tính bằng Lợi nhuận gộp trừ đi toàn bộ Chi phí vận hành phát sinh của cửa hàng)",
            "Lợi nhuận thuần đạt 2,7 tỷ đồng (tính bằng Lợi nhuận gộp cộng thêm toàn bộ Chi phí vận hành trong tháng của cửa hàng)",
            "Lợi nhuận thuần đạt 1,6 tỷ đồng vì chi phí vận hành cửa hàng được chuyển cho công ty mẹ chịu trách nhiệm thanh toán",
            "Lợi nhuận thuần đạt 1,1 tỷ đồng vì lợi nhuận thuần luôn luôn được quy ước bằng đúng với chi phí vận hành thực tế"
        ],
        [
            "Đúng. Vì Lợi nhuận thuần (Net Profit / Operating Profit) = Lợi nhuận gộp - Chi phí vận hành (OPEX) = 1,6 tỷ - 1,1 tỷ = 0,5 tỷ đồng (500 triệu đồng).",
            "Sai. Vì chi phí vận hành là khoản hao phí, phải trừ đi chứ không được cộng vào lợi nhuận gộp.",
            "Sai. Vì chi phí vận hành của cửa hàng nào phải tính trừ vào hiệu quả kinh doanh của chính cửa hàng đó.",
            "Sai. Vì lợi nhuận thuần là phần còn lại sau khi trừ chi phí, không thể bằng chính chi phí."
        ]
    ),
    (
        10,
        "Để tính giá trị đơn hàng trung bình (AOV) của riêng các đơn hàng mua qua kênh `Online` tại cột C với giá trị tiền ở cột D, bạn dùng hàm có điều kiện nào nhanh nhất?",
        [
            "Sử dụng hàm =AVERAGEIF(C2:C, \"Online\", D2:D) để tự động tính trung bình cộng của các ô thỏa mãn tiêu chí kênh Online",
            "Sử dụng hàm =MEDIANIF(C2:C, \"Online\", D2:D) để tìm giá trị trung vị của các đơn hàng phát sinh trên kênh bán hàng trực tuyến",
            "Sử dụng hàm =SUMIF(C2:C, \"Online\", D2:D) mà không cần chia cho số lượng đơn hàng vì hàm này đã tự động tính sẵn giá trị bình quân",
            "Sử dụng hàm =MODE(C2:C, \"Online\", D2:D) để tìm ra mức giá xuất hiện nhiều lần nhất trong số các đơn hàng bán trên kênh Online"
        ],
        [
            "Đúng. Vì AVERAGEIF tính trung bình cộng có điều kiện; cú pháp `=AVERAGEIF(range, criterion, [average_range])` giúp tính AOV trực tiếp trong 1 công thức duy nhất.",
            "Sai. Vì Google Sheets không có hàm nào tên là MEDIANIF.",
            "Sai. Vì SUMIF chỉ tính tổng tiền, muốn ra AOV bắt buộc phải chia cho số lượng đơn.",
            "Sai. Vì MODE tìm giá trị xuất hiện thường xuyên nhất (yếu vị), không phải tính giá trị trung bình AOV."
        ]
    ),
    (
        10,
        "Tại Thế Giới Di Động, sự khác biệt căn bản giữa **Biên lợi nhuận gộp (Gross Margin)** và **Biên lợi nhuận thuần (Net Margin)** được thể hiện ở điểm nào?",
        [
            "Biên lợi nhuận gộp chỉ trừ giá vốn hàng bán, trong khi Biên lợi nhuận thuần trừ tiếp cả chi phí vận hành, bán hàng và quản lý",
            "Biên lợi nhuận gộp luôn được tính bằng tiền mặt còn Biên lợi nhuận thuần luôn bắt buộc phải tính bằng số lượng sản phẩm",
            "Hai chỉ số này hoàn toàn giống hệt nhau về bản chất và chỉ khác nhau về tên gọi do các phòng ban sử dụng thuật ngữ riêng",
            "Biên lợi nhuận gộp luôn nhỏ hơn Biên lợi nhuận thuần vì giá vốn hàng bán luôn nhỏ hơn chi phí vận hành của doanh nghiệp"
        ],
        [
            "Đúng. Vì Gross Margin phản ánh hiệu quả kinh doanh trên sản phẩm sau khi trừ COGS, còn Net Margin phản ánh lợi nhuận cuối cùng sau khi trừ thêm toàn bộ OPEX (thuê mặt bằng, lương, tiếp thị, khấu hao, quản lý).",
            "Sai. Vì cả hai chỉ số đều là tỷ lệ phần trăm (%), không tính bằng số lượng sản phẩm.",
            "Sai. Vì hai chỉ số đo lường hai tầng lợi nhuận hoàn toàn khác nhau trong báo cáo kết quả kinh doanh.",
            "Sai. Vì Gross Profit luôn lớn hơn hoặc bằng Net Profit (do Gross Profit chưa trừ OPEX), nên Gross Margin luôn lớn hơn Net Margin."
        ]
    ),
    (
        10,
        "Để các con số doanh thu hàng tỷ đồng hiển thị chuyên nghiệp và gọn gàng trên Dashboard Google Sheets mà không làm thay đổi giá trị thực, bạn áp dụng định dạng nào?",
        [
            "Áp dụng Custom Number Format với định dạng #,##0.0,, \"Tỷ\" để hiển thị số gọn kèm chữ Tỷ mà ô vẫn giữ nguyên giá trị số",
            "Chia trực tiếp giá trị của toàn bộ các ô cho một tỷ rồi gõ thêm chữ Tỷ bằng tay vào phía sau của từng con số trong bảng tính",
            "Chuyển đổi toàn bộ cột số thành chuỗi văn bản rồi dùng chuột xóa bớt sáu chữ số không ở phần đuôi của từng số tiền",
            "Phóng to cột bảng tính sang ngang gấp năm lần để hiển thị đầy đủ toàn bộ mười hai chữ số của từng giao dịch bán hàng"
        ],
        [
            "Đúng. Vì định dạng tùy biến Custom Number Format (dùng dấu phẩy kép `,,` để lược bỏ 6 chữ số và chia cho 1.000.000 kết hợp gán nhãn) giúp hiển thị thanh lịch mà giá trị toán học của ô vẫn nguyên vẹn để tiếp tục tính toán.",
            "Sai. Vì chia trực tiếp và gõ chữ thủ công làm biến đổi giá trị số thành chuỗi văn bản, không thể làm nguồn tính toán cho Pivot hay biểu đồ.",
            "Sai. Vì xóa bớt số làm thay đổi hoàn toàn giá trị thực của dữ liệu.",
            "Sai. Vì kéo rộng cột làm giao diện cồng kềnh, tràn màn hình và gây khó đọc cho cấp quản lý."
        ]
    ),

    # ==================== 15 CÂU PHÂN TÍCH (difficulty = 11) ====================
    (
        11,
        "Trong quý 2/2025 tại Thế Giới Di Động, Doanh thu thuần tăng trưởng mạnh `+22%` nhưng Lợi nhuận thuần lại sụt giảm `-12%`. Hiện tượng nghịch lý này phản ánh vấn đề gì?",
        [
            "Tăng trưởng doanh thu bằng mọi giá nhưng Chi phí vận hành hoặc Chi phí tiếp thị khuyến mãi tăng nhanh hơn tốc độ tăng doanh thu",
            "Doanh nghiệp đã hoàn thành xuất sắc mục tiêu kinh doanh vì trong thương mại điện tử chỉ cần quan tâm tới tăng trưởng doanh thu",
            "Bộ phận kế toán chắc chắn đã làm sai số liệu vì trong toán học doanh thu tăng thì lợi nhuận thuần bắt buộc phải tăng theo",
            "Phần mềm Google Sheets tự động điều chỉnh giảm lợi nhuận thuần xuống khi phát hiện doanh thu vượt ngưỡng kế hoạch đề ra"
        ],
        [
            "Đúng. Vì tăng trưởng doanh thu nóng nhưng lợi nhuận thuần giảm thường do chi quá tay cho khuyến mại sâu (ăn mòn Gross Margin) hoặc chi phí bán hàng/quảng cáo/mặt bằng (OPEX) phình to nhanh hơn doanh thu.",
            "Sai. Vì doanh thu tăng mà lợi nhuận sụt giảm làm xói mòn sức khỏe tài chính và đe dọa sự tồn tại của doanh nghiệp.",
            "Sai. Vì doanh thu và lợi nhuận không bắt buộc tăng cùng chiều nếu chi phí tăng vọt.",
            "Sai. Vì phần mềm bảng tính không tự ý can thiệp vào kết quả lợi nhuận."
        ]
    ),
    (
        11,
        "Chiến dịch quảng cáo mới của MWG mang về lượng truy cập trang web tăng gấp `4 lần`, nhưng tỷ lệ CVR giảm từ `3,5%` xuống còn `0,8%` và tổng doanh thu đi ngang. Đánh giá nào đúng?",
        [
            "Chiến dịch mắc bẫy 'Chỉ số phù phiếm' (Vanity Metric): hút nhiều Traffic ảo/kém chất lượng không có nhu cầu mua hàng thực tế",
            "Chiến dịch đạt hiệu quả xuất sắc toàn diện vì lưu lượng truy cập là chỉ số duy nhất quyết định sự thành bại của doanh nghiệp",
            "Cần tăng gấp đôi ngân sách quảng cáo cho kênh này ngay lập tức để tiếp tục duy trì mức tăng trưởng ấn tượng của lượt truy cập",
            "Hệ thống máy chủ website bị quá tải dẫn đến việc khách hàng bấm mua hàng nhưng tiền trong tài khoản không bị trừ đi"
        ],
        [
            "Đúng. Vì Traffic tăng vọt nhưng CVR giảm thê thảm và doanh thu không tăng là dấu hiệu kinh điển của Vanity Metric; nhắm sai tệp đối tượng (Targeting sai), kéo người xem tò mò thay vì người mua tiềm năng.",
            "Sai. Vì Traffic không tạo ra tiền nếu không chuyển hóa thành đơn hàng thành công.",
            "Sai. Vì tiếp tục lãng phí ngân sách vào kênh kéo traffic rác chỉ làm phình to chi phí và tăng lỗ.",
            "Sai. Vì kết luận lỗi máy chủ không trừ tiền là suy diễn thiếu căn cứ thực tế."
        ]
    ),
    (
        11,
        "Tại Thế Giới Di Động, vì sao chỉ số `Số lượt xem trang web (Pageviews)` thường chỉ là một **Metric thông thường**, trong khi `Tỷ lệ hoàn thành đơn hàng (Fulfillment Rate)` lại là một **KPI cốt lõi**?",
        [
            "Pageviews chỉ đo lường khối lượng hoạt động bề mặt, còn Fulfillment Rate đo lường trực tiếp chất lượng vận hành và doanh thu thực nhận",
            "Vì Pageviews là từ tiếng Anh còn Fulfillment Rate là từ chuyên ngành có nguồn gốc từ tiếng Pháp cổ được quy định trong luật",
            "Vì Pageviews chỉ có thể đo lường bằng máy tính để bàn còn Fulfillment Rate có thể tính toán được trên điện thoại di động",
            "Vì Pageviews luôn có giá trị bằng số âm còn Fulfillment Rate luôn luôn bắt buộc phải có giá trị dương trên báo cáo tài chính"
        ],
        [
            "Đúng. Vì Metric là chỉ số đo lường bất kỳ, còn KPI (Key Performance Indicator) là chỉ số trọng yếu gắn chặt với mục tiêu chiến lược và kết quả kinh doanh sống còn của tổ chức.",
            "Sai. Vì cả hai thuật ngữ đều là thuật ngữ tiếng Anh chuyên ngành chuẩn mực.",
            "Sai. Vì thiết bị truy cập không quyết định vai trò quản trị của chỉ số.",
            "Sai. Vì Pageviews là số lượt xem, luôn luôn là số nguyên không âm."
        ]
    ),
    (
        11,
        "Kênh tiếp thị A có `ROAS = 5,0x` và `CAC = 400.000 đ`. Kênh tiếp thị B có `ROAS = 3,0x` và `CAC = 100.000 đ`. Phân tích nào sâu sắc nhất khi so sánh hiệu quả giữa hai kênh?",
        [
            "Kênh A phù hợp bán sản phẩm giá trị cao (AOV lớn), còn Kênh B tối ưu thu hút khách hàng mới cho sản phẩm phụ kiện phổ thông",
            "Kênh A chắc chắn luôn vượt trội Kênh B trong mọi hoàn cảnh vì chỉ số ROAS 5,0x cao hơn đáng kể so với chỉ số 3,0x",
            "Kênh B chắc chắn tốt hơn Kênh A trong mọi trường hợp vì chi phí thu hút khách hàng 100.000 đ rẻ hơn 400.000 đ của kênh A",
            "Cả hai kênh đều đang hoạt động kém hiệu quả và cần lập tức dừng toàn bộ các hoạt động quảng cáo trên cả hai kênh này"
        ],
        [
            "Đúng. Vì kênh A có CAC cao (400k) nhưng ROAS cao (5x) chứng tỏ bán được các giỏ hàng giá trị lớn (như điện thoại, laptop); còn kênh B có CAC rất rẻ (100k) phù hợp làm phễu gom khách hàng mới qua sản phẩm gia dụng/phụ kiện.",
            "Sai. Vì chỉ nhìn vào ROAS mà bỏ qua quy mô vốn và giá trị vòng đời khách hàng (LTV) là cái nhìn phiến diện.",
            "Sai. Vì CAC rẻ nhưng nếu bán đơn hàng quá nhỏ thì lợi nhuận tuyệt đối vẫn có thể thấp hơn kênh A.",
            "Sai. Vì cả hai kênh đều có hiệu quả tích cực (ROAS 3x–5x) trong ngành bán lẻ điện máy."
        ]
    ),
    (
        11,
        "Để kích cầu mùa ế ẩm, quản lý chi nhánh đề xuất giảm giá `10%` cho toàn bộ sản phẩm Laptop (đang có biên lợi nhuận gộp `15%`). Tác động tài chính nào sẽ xảy ra nếu muốn giữ nguyên Lợi nhuận gộp?",
        [
            "Biên lợi nhuận gộp sụt giảm xuống còn 5,6%, chi nhánh bắt buộc phải tăng sản lượng bán lên gấp gần 3 lần mới hòa lợi nhuận gộp cũ",
            "Lợi nhuận gộp của chi nhánh sẽ tự động tăng thêm đúng 10% nhờ chính sách giảm giá thu hút được sự chú ý của người tiêu dùng",
            "Chi nhánh không cần tăng sản lượng bán vì phần mềm bảng tính sẽ tự động cân bằng số tiền giảm giá vào khoản dự phòng rủi ro",
            "Việc giảm giá 10% chỉ làm giảm lợi nhuận đúng 1,5% nên số lượng bán ra chỉ cần giữ nguyên như mức của tháng trước đó"
        ],
        [
            "Đúng. Vì giá bán 100đ, giá vốn 85đ -> lãi 15đ; giảm 10% thì giá bán còn 90đ, lãi chỉ còn 5đ (biên gộp = 5/90 = 5,6%); để kiếm được 15đ lãi gộp như cũ cần bán 3 sản phẩm thay vì 1 (tăng sản lượng 200%).",
            "Sai. Vì giảm giá bán trực tiếp làm bào mòn biên lợi nhuận trên mỗi sản phẩm, không thể tự tăng lợi nhuận nếu sản lượng không đột phá.",
            "Sai. Vì bảng tính không tự bù tiền cho khoản giảm giá.",
            "Sai. Vì giảm 10% trên doanh thu đánh trực diện vào phần lãi gộp mỏng 15%, làm bốc hơi tới 66,7% số lãi gộp trên mỗi máy."
        ]
    ),
    (
        11,
        "Khi sử dụng Google Sheets, sự khác biệt mấu chốt về **thứ tự đối số** giữa hàm `SUMIF` và hàm `SUMIFS` thường gây ra lỗi gì cho người mới bắt đầu?",
        [
            "SUMIF đặt vùng tính tổng ở cuối cùng, trong khi SUMIFS bắt buộc đặt vùng tính tổng ở ngay vị trí đối số đầu tiên",
            "SUMIF chỉ chấp nhận dữ liệu dạng số còn SUMIFS chỉ chấp nhận dữ liệu dạng chuỗi văn bản không dấu",
            "SUMIF chỉ tính được tối đa 100 dòng còn SUMIFS có thể tính toán được không giới hạn số lượng dòng dữ liệu",
            "Hai hàm này có thứ tự đối số hoàn toàn giống hệt nhau và có thể thay thế hoán đổi cho nhau mà không cần sửa cú pháp"
        ],
        [
            "Đúng. Vì `SUMIF(range, criteria, sum_range)` đặt sum_range ở cuối; còn `SUMIFS(sum_range, range1, criteria1, ...)` đặt sum_range lên đầu tiên; người dùng hay nhầm mang sum_range đặt ra sau trong SUMIFS gây lỗi công thức.",
            "Sai. Vì cả hai hàm đều tính tổng trên vùng dữ liệu số và kiểm tra điều kiện trên nhiều kiểu dữ liệu.",
            "Sai. Vì cả hai hàm đều xử lý được toàn bộ quy mô dữ liệu của Google Sheets.",
            "Sai. Vì cú pháp hai hàm khác nhau hoàn toàn ở vị trí vùng tính tổng."
        ]
    ),
    (
        11,
        "Để tính Tỷ lệ chuyển đổi (CVR) của cả Quý 2 gồm 3 tháng (Tháng 4: 2%, Tháng 5: 3%, Tháng 6: 4%), vì sao việc dùng công thức `=(2% + 3% + 4%) / 3 = 3%` lại bị coi là sai lầm nghiệp vụ nghiêm trọng?",
        [
            "Vì vi phạm nguyên tắc bình quân gia quyền: tháng có lượng truy cập lớn hơn phải có trọng số đóng góp lớn hơn vào CVR của cả quý",
            "Vì trong toán học kinh doanh không bao giờ được phép thực hiện phép tính chia một con số phần trăm cho số nguyên ba",
            "Vì tỷ lệ chuyển đổi của quý bắt buộc phải được tính bằng cách nhân ba con số phần trăm của ba tháng lại với nhau",
            "Vì công thức trung bình cộng chỉ được áp dụng cho dữ liệu tiền tệ chứ không bao giờ áp dụng cho dữ liệu số phần trăm"
        ],
        [
            "Đúng. Vì CVR là tỷ lệ; CVR quý = Tổng đơn cả quý / Tổng truy cập cả quý (Weighted Average); tính trung bình cộng giản đơn bỏ qua quy mô traffic giữa các tháng (ví dụ tháng 6 có 100k traffic còn tháng 4 chỉ có 10k) sẽ cho ra kết quả sai lệch hoàn toàn.",
            "Sai. Vì phần trăm chia số nguyên là phép tính đại số bình thường.",
            "Sai. Vì nhân 3 tỷ lệ (2% × 3% × 4%) sẽ cho ra con số siêu nhỏ phi lý (0,0024%).",
            "Sai. Vì trung bình cộng có thể áp dụng cho nhiều kiểu số nhưng không được áp dụng giản đơn cho tỷ lệ có mẫu số khác nhau."
        ]
    ),
    (
        11,
        "Khi Thế Giới Di Động áp dụng chính sách 'Miễn phí vận chuyển cho đơn hàng từ 500.000 đ', mối quan hệ tương hỗ giữa hai chỉ số `AOV` và `CVR` thường diễn biến như thế nào?",
        [
            "AOV có xu hướng tăng do khách hàng cố mua thêm phụ kiện cho đủ 500k, đồng thời CVR cũng tăng do rào cản phí giao hàng được dỡ bỏ",
            "Cả AOV và CVR đều sẽ lập tức sụt giảm nghiêm trọng vì khách hàng cảm thấy bị ép buộc phải chi tiêu nhiều tiền hơn",
            "Chính sách này chỉ làm tăng số lượng nhân sự giao hàng của chi nhánh mà không tác động đến bất kỳ chỉ số kinh doanh nào",
            "AOV sẽ tự động giảm về đúng mức 500.000 đ cho tất cả các đơn hàng bất kể khách hàng mua điện thoại đắt tiền hay rẻ tiền"
        ],
        [
            "Đúng. Vì ngưỡng Freeship kích thích hành vi nhặt thêm sản phẩm nhỏ để được miễn phí ship (kéo AOV tăng lên) và đồng thời giảm tỷ lệ bỏ rơi giỏ hàng ở bước thanh toán (kéo CVR tăng theo).",
            "Sai. Vì miễn phí vận chuyển là động lực tâm lý tích cực, không làm giảm AOV và CVR.",
            "Sai. Vì chính sách kích cầu tác động trực tiếp và sâu rộng vào các chỉ số thương mại của giỏ hàng.",
            "Sai. Vì 500k là điều kiện tối thiểu để hưởng ưu đãi, các đơn mua điện thoại hàng chục triệu vẫn giữ nguyên giá trị."
        ]
    ),
    (
        11,
        "Ngành hàng Phụ kiện tại MWG chỉ đóng góp `8%` tổng doanh thu nhưng lại đóng góp tới `24%` tổng Lợi nhuận gộp toàn hệ thống. Hiện tượng cấu trúc này được giải thích như thế nào?",
        [
            "Ngành hàng Phụ kiện có Biên lợi nhuận gộp vượt trội (khoảng 45%–55%), cao hơn gấp nhiều lần so với biên mỏng của Điện thoại (10%–12%)",
            "Vì toàn bộ sản phẩm Phụ kiện được các nhà sản xuất nước ngoài tài trợ miễn phí hoàn toàn một trăm phần trăm giá vốn",
            "Do nhân viên kế toán đã nhập nhầm doanh thu của ngành hàng Điện thoại sang làm lợi nhuận cho ngành hàng Phụ kiện",
            "Vì khách hàng khi mua phụ kiện luôn bắt buộc phải trả thêm một khoản tiền tip bồi dưỡng cho nhân viên thu ngân cửa hàng"
        ],
        [
            "Đúng. Vì các mặt hàng như ốp lưng, kính cường lực, cáp sạc có biên lãi gộp rất dày (40%–60%), trong khi smartphone cạnh tranh gay gắt có biên gộp rất mỏng (8%–12%); do đó quy mô doanh thu nhỏ vẫn tạo ra tỷ trọng lợi nhuận lớn.",
            "Sai. Vì phụ kiện vẫn có giá vốn mua hàng bình thường, không được tài trợ miễn phí 100%.",
            "Sai. Vì đây là cấu trúc kinh doanh phổ biến và lành mạnh của ngành bán lẻ điện máy, không phải lỗi nhập nhầm.",
            "Sai. Vì Thế Giới Di Động không có chính sách thu tiền tip bồi dưỡng bắt buộc từ khách hàng."
        ]
    ),
    (
        11,
        "Một giám đốc chi nhánh chỉ chú trọng tối đa hóa số lượng `Khách hàng mới (New Customers)` mà bỏ qua `Tỷ lệ rời bỏ (Churn Rate)`. Hậu quả mô hình kinh doanh dài hạn là gì?",
        [
            "Rơi vào hiệu ứng 'Chiếc xô thủng đáy' (Leaky Bucket): chi phí CAC tăng cao liên tục nhưng quy mô doanh thu không mở rộng bền vững",
            "Chi nhánh sẽ tự động trở thành cửa hàng bán lẻ có tốc độ phát triển thần tốc nhất trong lịch sử ngành bán lẻ Việt Nam",
            "Doanh nghiệp sẽ tiết kiệm được toàn bộ ngân sách tiếp thị vì khách hàng cũ khi rời đi sẽ tự động quay lại sau 30 ngày",
            "Không có bất kỳ hậu quả nào vì việc tìm kiếm khách hàng mới luôn là giải pháp hoàn hảo duy nhất trong quản trị kinh doanh"
        ],
        [
            "Đúng. Vì hiệu ứng 'Chiếc xô thủng đáy' mô tả việc doanh nghiệp tốn rất nhiều tiền hút khách mới vào xô nhưng khách cũ liên tục chảy ra ngoài qua lỗ thủng; chi phí CAC đắt đỏ làm xói mòn lợi nhuận nếu không giữ chân khách.",
            "Sai. Vì mô hình thủng đáy không thể phát triển bền vững khi thị trường cạn kiệt nguồn khách mới.",
            "Sai. Vì khách rời bỏ đi sang đối thủ cạnh tranh, không có chuyện tự động quay lại sau 30 ngày.",
            "Sai. Vì giữ chân khách cũ (Customer Retention) có chi phí rẻ hơn từ 5–7 lần so với việc thu hút khách mới."
        ]
    ),
    (
        11,
        "Khi viết công thức `=COUNTIFS(Date_Range, \">=01/05/2025\", Date_Range, \"<=31/05/2025\")` để đếm đơn hàng tháng 5, kết quả trả về `0`. Nguyên nhân kỹ thuật nào có khả năng nhất?",
        [
            "Cột Date_Range đang bị lưu dạng chuỗi văn bản (Text) hoặc sai định dạng ngày so với thiết lập vùng của tệp bảng tính Google Sheets",
            "Do tháng 5 là tháng bắt đầu vào mùa hè nên phần mềm Google Sheets tự động đóng băng các phép tính đếm liên quan đến tháng 5",
            "Do hàm COUNTIFS không hỗ trợ các phép so sánh lớn hơn hoặc bằng và nhỏ hơn hoặc bằng đối với dữ liệu ngày tháng",
            "Do người dùng chưa thực hiện việc mua bản quyền gói mở rộng tính toán ngày tháng nâng cao của nhà cung cấp dịch vụ"
        ],
        [
            "Đúng. Vì nếu cột ngày là Text hoặc máy tính đặt chuẩn US (`MM/DD/YYYY`) mà gõ `01/05/2025`, bảng tính không nhận diện được số sê-ri ngày nên không khớp điều kiện so sánh, trả về kết quả 0.",
            "Sai. Vì thời tiết mùa hè không tác động đến thuật toán xử lý dữ liệu của phần mềm bảng tính.",
            "Sai. Vì COUNTIFS hỗ trợ so sánh ngày tháng hoàn hảo bằng các toán tử `>=`, `<=`, `>`, `<`.",
            "Sai. Vì Google Sheets tích hợp đầy đủ tính năng tính toán ngày tháng mà không yêu cầu gói mở rộng có phí."
        ]
    ),
    (
        11,
        "Doanh thu tháng 2 tại chuỗi Thế Giới Di Động sụt giảm `25%` so với tháng 1. Ban Giám đốc yêu cầu người phân tích không hoảng hốt và giải thích hiện tượng này bằng góc nhìn nào?",
        [
            "Yếu tố mùa vụ (Seasonality): tháng 1 là cao điểm sắm Tết Nguyên Đán với lượng mua đột biến, tháng 2 sau Tết là vùng trũng tự nhiên",
            "Do đối thủ cạnh tranh đã bí mật mua lại toàn bộ cổ phần chi phối của công ty Thế Giới Di Động trong tháng 2 vừa qua",
            "Do toàn bộ nhân viên bán hàng của chuỗi đã đình công đồng loạt trong suốt 28 ngày của tháng 2 để đòi tăng lương",
            "Do phần mềm quản lý kho hàng tự động hủy bỏ 25% số lượng đơn hàng của khách để bảo quản sản phẩm không bị bụi bẩn"
        ],
        [
            "Đúng. Vì trong bán lẻ Việt Nam, tháng trước Tết (Tháng Chạp/Tháng 1) luôn là đỉnh điểm mua sắm (Year-end spike), còn tháng sau Tết (Tháng Giêng/Tháng 2) nhu cầu sắm đồ công nghệ giảm tự nhiên (Post-holiday lull); cần so sánh YoY thay vì chỉ nhìn MoM.",
            "Sai. Vì suy diễn đối thủ mua lại cổ phần là thông tin bịa đặt thiếu căn cứ.",
            "Sai. Vì nhân sự bán hàng hoạt động bình thường, không có chuyện đình công cả tháng.",
            "Sai. Vì phần mềm quản lý kho không tự ý hủy đơn hàng của khách hàng."
        ]
    ),
    (
        11,
        "Một chiến dịch quảng cáo TikTok của MWG đạt chỉ số `ROAS = 1,3x`. Nếu chi nhánh có Giá vốn hàng bán chiếm `75%` doanh thu và Chi phí vận hành chiếm `15%`, chiến dịch này đang lời hay lỗ?",
        [
            "Chiến dịch đang chịu lỗ nặng: để hòa vốn với tổng chi phí 90% (COGS 75% + OPEX 15%), chỉ số ROAS hòa vốn tối thiểu phải đạt từ 10,0x trở lên",
            "Chiến dịch đang lãi rất lớn vì nguyên tắc kinh doanh bất di bất dịch là chỉ cần chỉ số ROAS lớn hơn 1,0x thì chắc chắn đã có lãi",
            "Chiến dịch đang ở điểm hòa vốn hoàn hảo vì con số 1,3x bù trừ chính xác cho toàn bộ các khoản chi phí phát sinh của doanh nghiệp",
            "Không thể xác định được lời hay lỗ vì thuật ngữ ROAS chỉ dùng để đo lường mức độ nổi tiếng của nhãn hàng trên mạng xã hội"
        ],
        [
            "Đúng. Vì Biên lợi nhuận gộp sau COGS là 25% (100% - 75%), trừ tiếp OPEX 15% thì tỷ suất lợi nhuận biên chỉ còn 10% (0,10); do đó ROAS hòa vốn = 1 / 0,10 = 10,0x. Với ROAS chỉ đạt 1,3x (chi phí Ads chiếm tới 1/1,3 = 77% doanh thu), chiến dịch lỗ rất nặng.",
            "Sai. Vì ROAS = 1,3x nghĩa là bỏ 1 đồng Ads thu 1,3 đồng doanh thu (chi phí Ads đã ngốn 77% doanh thu), trong khi giá vốn đã chiếm 75%, doanh nghiệp chắc chắn lỗ nặng.",
            "Sai. Vì 1,3x thấp xa so với ngưỡng hòa vốn 10x của biên lợi nhuận mỏng.",
            "Sai. Vì ROAS đo lường trực tiếp hiệu quả tài chính của quảng cáo, không chỉ đo độ nổi tiếng."
        ]
    ),
    (
        11,
        "Khi đo lường hiệu quả quảng cáo số của Thế Giới Di Động, kênh nào tối ưu hơn: Kênh 1 có `CPC = 5.000 đ`, `CVR = 1,0%` hay Kênh 2 có `CPC = 15.000 đ`, `CVR = 5,0%`?",
        [
            "Kênh 2 tối ưu hơn: Chi phí cho mỗi đơn hàng (CPA = CPC / CVR) của Kênh 2 là 300.000 đ, rẻ hơn mức 500.000 đ của Kênh 1",
            "Kênh 1 tối ưu hơn vì nguyên tắc tiết kiệm là chi phí cho mỗi lượt nhấp chuột càng rẻ thì hiệu quả mang lại càng cao",
            "Hai kênh có hiệu quả hoàn toàn bằng nhau vì sự chênh lệch của giá nhấp chuột được bù trừ hoàn hảo bởi tỷ lệ chuyển đổi",
            "Kênh 1 tối ưu hơn vì thu hút được nhiều người dùng bấm vào trang web hơn với cùng một khoản ngân sách cố định ban đầu"
        ],
        [
            "Đúng. Vì Chi phí tạo 1 đơn hàng CPA = CPC / CVR: Kênh 1 = 5.000 / 0,01 = 500.000 đ/đơn; Kênh 2 = 15.000 / 0,05 = 300.000 đ/đơn. Dù CPC đắt gấp 3 nhưng CVR cao gấp 5 giúp Kênh 2 tiết kiệm 200k trên mỗi đơn hàng.",
            "Sai. Vì CPC rẻ nhưng traffic kém chất lượng không mua hàng (CVR thấp) sẽ dẫn tới chi phí chuyển đổi thực tế CPA đắt đỏ.",
            "Sai. Vì CPA chênh lệch nhau rõ rệt (300k vs 500k), không hề bằng nhau.",
            "Sai. Vì mục tiêu cuối cùng của quảng cáo bán lẻ là đơn hàng có lợi nhuận, không phải số lượt bấm rẻ."
        ]
    ),
    (
        11,
        "Chi nhánh Điện máy Xanh quyết định nới lỏng chính sách xét duyệt hồ sơ trả góp từ tỷ lệ duyệt 70% lên 95%. Phân tích sự đánh đổi (Trade-off) giữa các chỉ số vận hành và tài chính?",
        [
            "Doanh số bán hàng và số lượng đơn hàng tăng vọt tức thì, nhưng đi kèm rủi ro tỷ lệ nợ xấu, nợ quá hạn và chi phí đòi nợ tăng cao",
            "Tất cả các chỉ số của chi nhánh đều trở nên hoàn hảo tuyệt đối mà không phải gánh chịu bất kỳ rủi ro phát sinh nào",
            "Chính sách này sẽ làm cho giá bán của các sản phẩm điện thoại tự động giảm đi 50% theo quy định của ngân hàng nhà nước",
            "Khách hàng mua trả góp sẽ tự động thanh toán toàn bộ một trăm phần trăm giá trị đơn hàng ngay trong ngày đầu tiên mua sắm"
        ],
        [
            "Đúng. Vì nới lỏng duyệt trả góp giúp giải phóng sức mua, đẩy doanh thu và sản lượng tăng nhanh; tuy nhiên đánh đổi lại là rủi ro nợ khó đòi (Bad Debt Rate) và tỷ lệ hủy hợp đồng tăng mạnh ở các tháng sau.",
            "Sai. Vì không có quyết định kinh doanh nào chỉ toàn ưu điểm mà không đi kèm sự đánh đổi rủi ro.",
            "Sai. Vì duyệt trả góp không làm thay đổi niêm yết giá bán của sản phẩm.",
            "Sai. Vì bản chất của trả góp là chia nhỏ khoản thanh toán qua nhiều tháng, không trả hết 100% ngay ngày đầu."
        ]
    ),

    # ==================== 12 CÂU SÁNG TẠO (difficulty = 6) ====================
    (
        6,
        "Bạn được giao thiết kế Cây chỉ số kinh doanh (Business Metric Tree) cho Giám đốc điều hành Thế Giới Di Động với mục tiêu cốt lõi là tối đa hóa **Lợi nhuận thuần (Net Profit)**. Phân rã cấp 1 nào đúng bản chất nhất?",
        [
            "Net Profit = Doanh thu thuần (Số lượng đơn hàng × Giá trị đơn trung bình AOV) - Tổng Giá vốn hàng bán COGS - Tổng Chi phí vận hành OPEX",
            "Net Profit = Tổng số lượt thích trên mạng xã hội Facebook + Tổng số lượt chia sẻ video trên kênh TikTok - Số lượng nhân viên nghỉ việc",
            "Net Profit = Tổng diện tích mặt bằng của toàn bộ các siêu thị nhân với chiều cao trung bình của các kệ trưng bày điện thoại",
            "Net Profit = Số tiền trong két sắt của giám đốc chi nhánh cộng với số tiền khách hàng còn nợ chưa thanh toán tiền mua máy tính"
        ],
        [
            "Đúng. Vì Cây chỉ số kinh doanh chuẩn mực phân rã Net Profit thành hai nhánh tài chính: Dòng tiền vào (Doanh thu thuần = Orders × AOV) và Dòng tiền ra (COGS trực tiếp + OPEX vận hành), từ đó các bộ phận biết điểm đòn bẩy để tác động.",
            "Sai. Vì lượt thích và chia sẻ là các chỉ số truyền thông bề mặt, không tạo ra công thức toán học tính lợi nhuận thuần.",
            "Sai. Vì diện tích mặt bằng và chiều cao kệ là thông số vật lý kiến trúc, không phải biến số tài chính.",
            "Sai. Vì tiền trong két và nợ phải thu là các khoản mục trên bảng cân đối kế toán (Balance Sheet), không phải công thức tính Net Profit trên báo cáo P&L."
        ]
    ),
    (
        6,
        "Để bảo vệ Ban Giám đốc MWG khỏi tình trạng quá tải thông tin và ngộ độc chỉ số (Metric Fatigue), bạn đề xuất nguyên tắc nào khi chọn lọc danh mục KPI đưa lên Dashboard điều hành tuần?",
        [
            "Áp dụng nguyên tắc Less is More: giới hạn tối đa 5–7 KPI cốt lõi có tính hành động cao và liên kết chặt chẽ với mục tiêu quý",
            "Thu thập toàn bộ 500 chỉ số có trong hệ thống cơ sở dữ liệu và hiển thị đầy đủ tất cả trên một màn hình trang tính dài",
            "Mỗi tuần thay đổi ngẫu nhiên toàn bộ 100% danh mục chỉ số mới để tạo sự bất ngờ và thú vị cho các cuộc họp giao ban của lãnh đạo",
            "Chỉ hiển thị duy nhất một con số thời gian ngày tháng năm hiện tại và xóa bỏ toàn bộ các chỉ số liên quan đến tiền bạc và đơn hàng"
        ],
        [
            "Đúng. Vì nguyên tắc quản trị hiện đại yêu cầu giới hạn số lượng KPI (thường từ 5–7 chỉ số then chốt) thỏa mãn tiêu chuẩn S.M.A.R.T và Actionable (khi số liệu biến động thì lập tức biết phải hành động gì), tránh gây nhiễu loạn điều hành.",
            "Sai. Vì nhồi nhét 500 chỉ số làm tê liệt khả năng ra quyết định nhanh của ban lãnh đạo.",
            "Sai. Vì thay đổi liên tục khiến doanh nghiệp mất khả năng theo dõi tiến độ lũy kế và xu hướng dài hạn.",
            "Sai. Vì xóa hết chỉ số tài chính khiến ban giám đốc hoàn toàn mù mờ về tình hình kinh doanh."
        ]
    ),
    (
        6,
        "Bạn muốn xây dựng một bảng tổng hợp tự động ma trận doanh thu theo 10 ngành hàng (Rows) và 3 miền Bắc - Trung - Nam (Columns) bằng một công thức kéo thả duy nhất. Kỹ thuật nào tối ưu nhất?",
        [
            "Sử dụng công thức =SUMIFS($F$2:$F, $B$2:$B, $H2, $C$2:$C, I$1) kết hợp khóa cố định cột điều kiện hàng ($H2) và khóa cố định dòng điều kiện cột (I$1)",
            "Viết 30 công thức riêng biệt bằng tay và gõ chết các chuỗi văn bản ngành hàng và miền vào từng ô của bảng tổng hợp kết quả",
            "Dùng máy tính bấm tay cộng từng hóa đơn của từng miền rồi gõ trực tiếp các con số kết quả tĩnh vào các ô của bảng ma trận",
            "Chụp ảnh màn hình một báo cáo cũ của năm ngoái rồi dán vào trang tính để minh họa cho bảng tổng hợp doanh thu của năm nay"
        ],
        [
            "Đúng. Vì sử dụng tham chiếu hỗn hợp (Mixed Reference: `$H2` khóa cột H để khi kéo ngang không lệch ngành, `I$1` khóa dòng 1 để khi kéo dọc không lệch miền) kết hợp khóa tuyệt đối vùng nguồn `$F$2:$F` là chuẩn mực tự động hóa bảng tính.",
            "Sai. Vì viết tay 30 công thức tĩnh cực kỳ mất thời gian và dễ phát sinh lỗi gõ phím.",
            "Sai. Vì tính nhẩm bằng máy tính cầm tay đi ngược lại hoàn toàn kỹ năng phân tích dữ liệu chuyên nghiệp.",
            "Sai. Vì dùng ảnh cũ là hành vi giả mạo dữ liệu báo cáo kinh doanh."
        ]
    ),
    (
        6,
        "Khi phân tích kế hoạch mở một cửa hàng Điện máy Xanh mới, công thức xác định **Doanh thu hòa vốn tháng (Break-even Revenue)** dựa trên Chi phí cố định và Biên lãi gộp được thiết lập như thế nào?",
        [
            "Doanh thu hòa vốn = Tổng Chi phí cố định hàng tháng (Thuê nhà, lương cơ bản, khấu hao) chia cho Tỷ lệ Biên lợi nhuận gộp (Gross Margin %)",
            "Doanh thu hòa vốn = Tổng Chi phí cố định hàng tháng nhân với số lượng nhân viên bảo vệ hiện có của toàn bộ chi nhánh cửa hàng",
            "Doanh thu hòa vốn = Tổng số tiền vốn điều lệ đăng ký kinh doanh ban đầu cộng thêm số tiền lãi vay ngân hàng thương mại phát sinh",
            "Doanh thu hòa vốn = Doanh thu của cửa hàng đối thủ cạnh tranh gần nhất trừ đi mười phần trăm chiết khấu khuyến mãi dự kiến"
        ],
        [
            "Đúng. Vì tại điểm hòa vốn: `Lợi nhuận gộp = Chi phí cố định (Fixed Costs)`. Do đó: `Doanh thu hòa vốn × Gross Margin % = Fixed Costs` -> `Doanh thu hòa vốn = Fixed Costs / Gross Margin %`.",
            "Sai. Vì nhân chi phí cố định với số bảo vệ là phép toán vô nghĩa về mặt kinh tế học.",
            "Sai. Vì vốn điều lệ là nguồn vốn chủ sở hữu, không phải dòng tiền doanh thu hòa vốn định kỳ.",
            "Sai. Vì doanh thu hòa vốn phụ thuộc vào cấu trúc chi phí nội tại của chính cửa hàng, không lấy theo doanh thu đối thủ."
        ]
    ),
    (
        6,
        "Để tối ưu hóa ngân sách tiếp thị giữa các ngành hàng, Trưởng phòng Phân tích đề xuất phân bổ ngân sách dựa trên **Lợi nhuận đóng góp (Contribution Margin)** thay vì Doanh thu thô. Ưu điểm chiến lược là gì?",
        [
            "Ưu tiên dòng tiền tiếp thị cho các sản phẩm thực sự mang lại tiền lời ròng cho công ty (như Phụ kiện, Gia dụng), tránh dồn vốn vào sản phẩm biên mỏng",
            "Giúp cho toàn bộ các nhân viên trong phòng marketing được tăng lương gấp đôi vào cuối mỗi kỳ báo cáo tài chính của công ty",
            "Làm cho toàn bộ các đối thủ cạnh tranh trên thị trường phải tự động ngừng kinh doanh các sản phẩm điện thoại di động thông minh",
            "Không mang lại bất kỳ lợi ích nào vì trong quản trị marketing thì doanh thu thô luôn là thước đo hoàn hảo duy nhất được công nhận"
        ],
        [
            "Đúng. Vì tối ưu theo Lợi nhuận đóng góp (Contribution Margin = Doanh thu - Giá vốn - Chi phí biến đổi) định hướng dòng tiền quảng cáo vào nhóm ngành hàng tạo ra lợi nhuận thực tế cao nhất, ngăn chặn việc đổ tiền vào sản phẩm doanh thu to nhưng không có lãi.",
            "Sai. Vì tối ưu ngân sách tiếp thị không đồng nghĩa với việc tự động tăng lương gấp đôi cho nhân viên.",
            "Sai. Vì đối thủ không tự ngừng kinh doanh vì chính sách phân bổ ngân sách nội bộ của MWG.",
            "Sai. Vì tối ưu theo doanh thu thô dễ dẫn tới nghịch lý tăng trưởng doanh số nhưng thua lỗ ròng."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế một cơ chế cảnh báo sớm (Early Warning Alert) trên Google Sheets để tự động phát hiện các cửa hàng có doanh thu tuần sụt giảm nghiêm trọng so với mục tiêu?",
        [
            "Tính cột % Đạt kế hoạch = Thực tế / Mục tiêu; áp dụng Conditional Formatting tô màu đỏ cảnh báo cho các ô < 80% kèm gửi email tự động qua AppSheet/Script",
            "Mỗi ngày cử một nhân viên đi xe máy tới tận từng cửa hàng để hỏi thăm trực tiếp xem tình hình bán hàng hôm nay có đạt chỉ tiêu hay không",
            "Chờ đợi đến hết năm tài chính rồi mới tổng kết xem chi nhánh nào không đạt chỉ tiêu để tiến hành xử phạt trừ toàn bộ tiền thưởng Tết",
            "Tự động làm tròn con số thực tế của tất cả các cửa hàng yếu kém lên bằng đúng con số mục tiêu để toàn bộ bảng báo cáo có màu xanh"
        ],
        [
            "Đúng. Vì tính toán phương sai (% Variance) kết hợp Conditional Formatting làm nổi bật trực quan và tích hợp cảnh báo tự động giúp Ban Quản lý vùng can thiệp hỗ trợ ngay trong tuần, không để kéo dài sang tháng sau.",
            "Sai. Vì cử người đi xe máy thủ công là giải pháp lạc hậu, tốn kém và thiếu tính kịp thời của phân tích dữ liệu hiện đại.",
            "Sai. Vì chờ đến hết năm mới tổng kết thì các cửa hàng yếu kém đã gây thiệt hại tài chính quá lớn, mất cơ hội cứu vãn.",
            "Sai. Vì làm tròn số liệu để làm đẹp báo cáo là hành vi gian lận số liệu kế toán."
        ]
    ),
    (
        6,
        "Để đánh giá toàn diện năng suất của một nhân viên tư vấn bán hàng tại Thế Giới Di Động (Sales Productivity Scorecard), bộ chỉ số tích hợp 3 chiều nào là công bằng nhất?",
        [
            "Doanh thu đóng góp (Quy mô), Tỷ lệ bán kèm phụ kiện (Biên lợi nhuận) và Điểm hài lòng khách hàng CSAT (Chất lượng)",
            "Số giờ ngồi tại quầy thu ngân của cửa hàng kết hợp với số lượng cốc nước đã uống trong suốt ca làm việc tám tiếng",
            "Chiều cao và cân nặng của nhân viên bán hàng kết hợp với điểm số xếp hạng trong các trò chơi điện tử trực tuyến",
            "Số lượng bạn bè kết nối trên trang mạng xã hội cá nhân kết hợp với loại phương tiện giao thông đi làm hàng ngày"
        ],
        [
            "Đúng. Vì bộ 3 chỉ số này cân bằng hoàn hảo: Quy mô doanh số (Doanh thu), Khả năng gia tăng lợi nhuận cho cửa hàng (Bán kèm phụ kiện biên dày) và Trải nghiệm dịch vụ dài hạn (CSAT), tránh việc nhân viên ép khách mua để chạy doanh số thô.",
            "Sai. Vì số giờ ngồi và lượng nước uống không đo lường được kết quả kinh doanh.",
            "Sai. Vì ngoại hình và trò chơi điện tử không phải là tiêu chuẩn đánh giá năng lực làm việc chuyên nghiệp.",
            "Sai. Vì thông tin mạng xã hội cá nhân và xe cộ đi làm không liên quan đến hiệu quả tư vấn bán hàng."
        ]
    ),
    (
        6,
        "Hiện tượng xung đột kênh (Channel Cannibalization) xuất hiện khi kênh Online tung khuyến mãi sâu làm sụt giảm doanh số chuỗi Cửa hàng offline của MWG. Giải pháp đo lường và dung hòa chỉ số nào chuẩn nhất?",
        [
            "Đo lường Doanh thu toàn kênh (Omnichannel Revenue) và áp dụng cơ chế ghi nhận doanh thu/hoa hồng cho cửa hàng gần nhất thực hiện đóng gói và giao đơn Online",
            "Đóng cửa vĩnh viễn trang web Thegioididong.com để bảo vệ toàn bộ doanh số bán hàng truyền thống cho các cửa hàng vật lý",
            "Tăng giá bán trên kênh Online lên gấp đôi so với giá bán tại cửa hàng để ép buộc khách hàng phải trực tiếp đến cửa hàng mua sắm",
            "Cấm các cửa hàng vật lý không được phép tiếp nhận bảo hành hay đổi trả cho bất kỳ sản phẩm nào được khách hàng đặt mua qua mạng"
        ],
        [
            "Đúng. Vì triết lý bán lẻ đa kênh (Omnichannel Retailing) chuyển trọng tâm từ cạnh tranh nội bộ sang phục vụ khách hàng đa điểm chạm; chia sẻ doanh thu và KPI giao vận (Click & Collect, Ship from Store) giúp cửa hàng hợp tác chặt chẽ với kênh Online.",
            "Sai. Vì đóng cửa kênh Online sẽ đẩy toàn bộ khách hàng số sang tay các sàn TMĐT và chuỗi bán lẻ đối thủ.",
            "Sai. Vì tăng giá online làm mất lợi thế cạnh tranh về giá trên không gian mạng.",
            "Sai. Vì từ chối bảo hành phá nát trải nghiệm khách hàng và uy tín thương hiệu của chuỗi."
        ]
    ),
    (
        6,
        "Khi thiết kế Dashboard điều hành tài chính 1 trang (One-Page Executive Dashboard) cho Tổng Giám đốc MWG, cách phân cấp thị giác nào dẫn dắt tư duy ra quyết định hiệu quả nhất?",
        [
            "Tầng 1: 4 thẻ KPI then chốt (Doanh thu, Lợi nhuận, Net Margin); Tầng 2: Xu hướng & Cơ cấu; Tầng 3: 5 điểm nóng hành động",
            "Tầng 1: Chèn 100 bảng số liệu thô chi tiết từng số tiền lẻ; Tầng 2: Để trống; Tầng 3: Danh sách tên toàn bộ bảo vệ",
            "Tầng 1: Ảnh chụp phong cảnh thiên nhiên; Tầng 2: Một con số doanh thu không ghi đơn vị đo; Tầng 3: Các biểu đồ tròn 3D",
            "Tầng 1: Danh mục 10.000 mã sản phẩm đang kinh doanh; Tầng 2: Biểu đồ đường nối tất cả các mã sản phẩm trên một trục"
        ],
        [
            "Đúng. Vì cấu trúc phân cấp chuẩn Executive Dashboard: Tầng cao nhất là Tóm tắt điều hành (KPIs) -> Tầng giữa là Bối cảnh và Xu hướng (Trends & Breakdown) -> Tầng đáy là Điểm hành động (Actionable Insights), giúp lãnh đạo nắm bắt toàn cảnh trong 30 giây.",
            "Sai. Vì nhồi nhét 100 bảng số thô biến Dashboard thành một trang tính lộn xộn, vô giá trị với cấp C-level.",
            "Sai. Vì ảnh phong cảnh và số liệu thiếu đơn vị đo lường gây lãng phí diện tích và thiếu tính chuyên nghiệp.",
            "Sai. Vì đưa 10.000 mã sản phẩm vào Dashboard 1 trang là bất khả thi và gây quá tải thị giác cực độ."
        ]
    ),
    (
        6,
        "Để tăng trưởng doanh thu mà không cần tăng chi phí tiếp thị, Trưởng nhóm Phân tích đề xuất chiến lược tối ưu hóa 'Bán chéo' (Cross-selling). Chỉ số vận hành nào phản ánh chính xác nhất hiệu quả chiến lược này?",
        [
            "Chỉ số Số lượng sản phẩm trên mỗi đơn hàng (Units Per Transaction - UPT) và Tỷ lệ đơn hàng có kèm phụ kiện (Attachment Rate)",
            "Chỉ số số lượng bình chữa cháy được trang bị tại các cửa hàng bán lẻ trên địa bàn toàn bộ khu vực thành phố Hồ Chí Minh",
            "Chỉ số tốc độ gió trung bình đo được tại các cửa hàng có lắp đặt hệ thống cửa kính tự động đóng mở phía trước mặt tiền",
            "Chỉ số số lượng cuộc gọi nhỡ phát sinh tại phòng hành chính nhân sự của tổng công ty trong các ngày nghỉ lễ cuối tuần"
        ],
        [
            "Đúng. Vì Cross-selling (bán chéo thêm bao da, tai nghe, sạc dự phòng khi khách mua điện thoại) thể hiện trực tiếp qua chỉ số UPT (số món trên 1 hóa đơn) và Attachment Rate (tỷ lệ gắn kèm phụ kiện), giúp tăng AOV và biên lợi nhuận tự nhiên.",
            "Sai. Vì bình chữa cháy là thiết bị an toàn phòng cháy chữa cháy, không phải chỉ số bán hàng chéo.",
            "Sai. Vì tốc độ gió là thông số khí tượng, không có liên quan đến hành vi mua sắm giỏ hàng.",
            "Sai. Vì cuộc gọi nhỡ phòng nhân sự không phản ánh hiệu quả bán chéo tại quầy bán lẻ."
        ]
    ),
    (
        6,
        "Hiện tượng mỗi phòng ban tại MWG tự định nghĩa và tính toán công thức Doanh thu thuần theo một cách khác nhau (Data Silos / Inconsistent Metrics). Khung giải pháp quản trị nào giải quyết triệt để vấn đề này?",
        [
            "Xây dựng Khung quản trị dữ liệu (Metric Governance Framework) với Từ điển chỉ số chuẩn hóa (Single Source of Metric Truth) được ban hành chính thức",
            "Cho phép mỗi phòng ban tiếp tục giữ nguyên công thức riêng của mình và cử đại diện họp tranh cãi nhau mỗi khi có báo cáo tổng kết quý",
            "Xóa bỏ hoàn toàn chỉ số Doanh thu thuần khỏi toàn bộ các báo cáo tài chính của doanh nghiệp để không ai còn tranh cãi nữa",
            "Quy định rằng phòng ban nào có số lượng nhân sự đông hơn thì công thức của phòng ban đó sẽ tự động được coi là công thức chuẩn mực"
        ],
        [
            "Đúng. Vì Metric Governance Framework thiết lập một nguồn chân lý duy nhất (Single Source of Truth), định nghĩa chính xác bằng văn bản công thức toán học, nguồn dữ liệu và logic loại trừ cho từng chỉ số, buộc toàn bộ tổ chức tuân thủ đồng nhất.",
            "Sai. Vì để mặc tranh cãi làm phân mảnh thông tin và gây tê liệt việc ra quyết định của ban điều hành.",
            "Sai. Vì xóa chỉ số doanh thu thuần khiến doanh nghiệp mất thước đo tài chính cơ bản nhất.",
            "Sai. Vì tính đúng đắn của chuẩn mực kế toán tài chính không phụ thuộc vào số lượng nhân sự biểu quyết theo cảm tính."
        ]
    ),
    (
        6,
        "Phương pháp đơn giản hóa nào trên bảng tính Google Sheets giúp ước lượng Giá trị trọn đời khách hàng (Customer Lifetime Value - CLV) cho nhóm khách hàng thân thiết tại Thế Giới Di Động?",
        [
            "CLV = Giá trị đơn trung bình (AOV) × Tần suất mua hàng năm × Thời gian gắn bó ước tính (Lifespan) × Biên lãi gộp (%)",
            "CLV = Tổng số tiền trong tài khoản tiết kiệm cá nhân của khách hàng nhân với số lượng con cái hiện có của khách hàng đó",
            "CLV = Lấy số điện thoại của khách hàng chia cho mười nghìn rồi cộng thêm số năm sinh của khách hàng ghi trên căn cước",
            "CLV = Số tiền của đơn hàng đầu tiên nhân với hệ số một trăm nghìn lần mà không cần quan tâm đến tỷ lệ mua lại của khách"
        ],
        [
            "Đúng. Vì công thức chuẩn mực tính CLV (Customer Lifetime Value) dựa trên 4 biến số cốt lõi: `AOV × Tần suất mua hàng năm × Số năm gắn bó × Gross Margin %`, phản ánh tổng lợi nhuận gộp mà 1 khách hàng đóng góp suốt vòng đời quan hệ với thương hiệu.",
            "Sai. Vì tài khoản tiết kiệm và số con cái là thông tin tài sản riêng tư, không phải công thức tính giá trị trọn đời của khách hàng đối với nhà bán lẻ.",
            "Sai. Vì số điện thoại và năm sinh là dữ liệu định danh, không có ý nghĩa toán học tài chính.",
            "Sai. Vì nhân đơn đầu với 100.000 lần là con số giả định phi lý, bỏ qua tần suất quay lại và biên lợi nhuận thực tế."
        ]
    )
]

print(f"Total questions generated for S06: {len(questions)}")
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

# Save to data_s06.py
with open(str(REPO_ROOT / "scripts/by_course/da101/data_s06.py"), "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write('"""\nS06 Exit Quiz Dataset (MWG - Business Metrics & KPIs)\n45 scenario-grounded questions with 180 unique options.\n"""\n\n')
    f.write("S06_EXIT_QUESTIONS = " + pprint.pformat(questions, width=120, sort_dicts=False) + "\n")

print("Saved to scripts/by_course/da101/data_s06.py successfully!")

# Build Excel Exit Quiz
p, c = build_exit_quiz(
    "Session 06 - Các chỉ số phân tích trong kinh doanh/Quiz/DA101_S06_Exit_Quiz.xlsx",
    questions,
    counts=(11, 11, 12, 11),
    seed=6069
)
print(f"SUCCESS BUILD S06 EXIT QUIZ: {dict(c)}")

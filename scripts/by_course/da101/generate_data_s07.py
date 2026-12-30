# -*- coding: utf-8 -*-
"""
generate_data_s07.py
Authoring full 45 questions for Session 07 Exit Quiz (MWG - Practical Metric Calculations).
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
        "Khi thực hành xây dựng Bảng 1 — Hiệu quả Doanh thu Thế Giới Di Động, thao tác nào giúp cố định dòng tiêu đề để cuộn chuột không mất ngữ cảnh?",
        [
            "Vào menu View chọn Freeze rồi chọn 1 row để cố định dòng tiêu đề đầu tiên luôn luôn hiển thị khi cuộn xuống dưới",
            "Dùng chuột bôi đen toàn bộ dòng tiêu đề rồi bấm phím tắt Ctrl + B để in đậm và cố định dòng tiêu đề trên trang tính",
            "Chèn thêm 50 dòng trắng rỗng vào phía trên bảng dữ liệu để đẩy dòng tiêu đề lên vị trí cao nhất của toàn màn hình",
            "Tô màu nền đen tuyền cho toàn bộ dòng tiêu đề rồi khóa màn hình máy tính lại để ngăn chặn việc cuộn chuột của người dùng"
        ],
        [
            "Đúng. Vì tính năng View -> Freeze -> 1 row (hoặc kéo thanh phân cách dòng) khóa cố định dòng tiêu đề, giúp người xem luôn nhận biết tên cột khi cuộn dữ liệu lớn.",
            "Sai. Vì phím Ctrl + B chỉ in đậm chữ, không có chức năng cố định dòng khi cuộn trang.",
            "Sai. Vì chèn dòng rỗng làm đẩy dữ liệu xuống sâu hơn và gây bất tiện nghiêm trọng khi cuộn trang.",
            "Sai. Vì tô màu đen không ngăn được việc cuộn trang và làm hỏng giao diện hiển thị."
        ]
    ),
    (
        10,
        "Để tính tổng Doanh thu thuần (cột G) của kênh bán hàng `Tại siêu thị` (cột C) trong bảng dữ liệu thực hành MWG, công thức SUMIF nào viết chuẩn?",
        [
            "Sử dụng công thức =SUMIF(C2:C121, \"Tại siêu thị\", G2:G121) với vùng điều kiện cột C và vùng tính tổng doanh thu thuần cột G",
            "Sử dụng công thức =SUMIF(G2:G121, \"Tại siêu thị\", C2:C121) với vùng tính tổng đặt ở đầu và vùng chứa điều kiện đặt ở cuối",
            "Sử dụng công thức =SUM(C2:C121 = \"Tại siêu thị\", G2:G121) để phần mềm bảng tính tự động lọc và cộng dồn các giá trị tương ứng",
            "Sử dụng công thức =COUNTIF(C2:C121, \"Tại siêu thị\") * SUM(G2:G121) để nhân số dòng thỏa mãn với tổng doanh thu của toàn bảng"
        ],
        [
            "Đúng. Vì cú pháp chuẩn của SUMIF là `=SUMIF(range, criterion, [sum_range])`; vùng kiểm tra điều kiện kênh bán là C2:C121 và vùng tính tổng doanh thu thuần là G2:G121.",
            "Sai. Vì đảo ngược vùng tính tổng lên đầu là sai cú pháp của hàm SUMIF.",
            "Sai. Vì hàm SUM không nhận biểu thức so sánh mảng chuỗi trực tiếp như vậy.",
            "Sai. Vì nhân số đơn kênh với tổng doanh thu toàn bảng sẽ tính ra con số khổng lồ sai lệch hoàn toàn."
        ]
    ),
    (
        10,
        "Để đếm số lượng đơn hàng thuộc ngành `Điện lạnh` (cột D) có trạng thái `Hoàn thành` (cột F) trên dữ liệu MWG, công thức COUNTIFS nào viết đúng?",
        [
            "Sử dụng công thức =COUNTIFS(D2:D121, \"Điện lạnh\", F2:F121, \"Hoàn thành\") để đếm đồng thời cả hai tiêu chí trên cùng một dòng",
            "Sử dụng công thức =COUNTIF(D2:D121, \"Điện lạnh\") + COUNTIF(F2:F121, \"Hoàn thành\") để cộng gộp kết quả đếm của hai điều kiện rời",
            "Sử dụng công thức =COUNTIFS(D2:D121 = \"Điện lạnh\", F2:F121 = \"Hoàn thành\") bằng cách viết các toán tử so sánh logic bên ngoài",
            "Sử dụng công thức =COUNT(D2:D121, \"Điện lạnh\", F2:F121, \"Hoàn thành\") để hệ thống tự động nhận diện và tính tổng số dòng đơn"
        ],
        [
            "Đúng. Vì cú pháp chuẩn COUNTIFS là `=COUNTIFS(criteria_range1, criterion1, criteria_range2, criterion2, ...)`, kiểm tra thỏa mãn đồng thời cả 2 điều kiện.",
            "Sai. Vì cộng hai hàm COUNTIF là phép toán HOẶC (OR) và đếm trùng lặp, không phải phép toán VÀ (AND).",
            "Sai. Vì viết biểu thức logic bên ngoài là sai cú pháp đối số của hàm COUNTIFS.",
            "Sai. Vì hàm COUNT chỉ đếm số, không đếm theo điều kiện chuỗi văn bản."
        ]
    ),
    (
        10,
        "Trên từng dòng giao dịch của bảng dữ liệu, Doanh thu thuần (cột G) được tính từ Doanh thu gộp (cột D), Giảm giá (cột E) và Hoàn trả (cột F) bằng công thức nào?",
        [
            "Sử dụng công thức =D2 - E2 - F2 để lấy Doanh thu gộp trừ đi toàn bộ khoản giảm giá khuyến mãi và giá trị hàng hoàn trả",
            "Sử dụng công thức =D2 + E2 + F2 để cộng dồn toàn bộ các khoản tiền giảm giá và hoàn trả vào chung với doanh thu bán hàng",
            "Sử dụng công thức =D2 * (1 - E2) - F2 với giả định rằng giá trị giảm giá ở cột E luôn được nhập dưới dạng tỷ lệ phần trăm",
            "Sử dụng công thức =IF(F2 > 0, 0, D2 - E2) để tự động xóa sạch doanh thu nếu đơn hàng có phát sinh bất kỳ khoản hoàn trả nào"
        ],
        [
            "Đúng. Vì Doanh thu thuần = Doanh thu gộp - Giảm giá - Hoàn trả (Net Revenue = Gross Revenue - Discount - Returns); công thức đại số trực tiếp `=D2 - E2 - F2` tính toán chính xác trên từng dòng.",
            "Sai. Vì giảm giá và hoàn trả là các khoản giảm trừ doanh thu, không được cộng thêm vào doanh thu gộp.",
            "Sai. Vì cột E trong dữ liệu thực hành là số tiền giảm giá tuyệt đối (VND), không phải tỷ lệ phần trăm.",
            "Sai. Vì nếu khách chỉ hoàn trả một phần món hàng trong đơn thì phần còn lại vẫn tạo doanh thu thuần hợp lệ."
        ]
    ),
    (
        10,
        "Để tính Lợi nhuận gộp (Gross Profit) ở cột I cho từng dòng giao dịch khi đã có Doanh thu thuần ở cột G và Giá vốn hàng bán (COGS) ở cột H, công thức nào chính xác?",
        [
            "Sử dụng công thức =G2 - H2 để lấy Doanh thu thuần trừ đi Giá vốn hàng bán tương ứng của các sản phẩm trong đơn hàng",
            "Sử dụng công thức =G2 + H2 để cộng gộp Doanh thu thuần với Giá vốn hàng bán nhằm xác định tổng giá trị lưu chuyển tiền tệ",
            "Sử dụng công thức =G2 / H2 để tính tỷ số doanh thu trên giá vốn của từng giao dịch bán lẻ phát sinh trong toàn bộ quý",
            "Sử dụng công thức =H2 - G2 để lấy Giá vốn hàng bán trừ đi Doanh thu thuần của đơn hàng theo quy chuẩn kế toán quốc tế"
        ],
        [
            "Đúng. Vì Lợi nhuận gộp = Doanh thu thuần - Giá vốn hàng bán (`Gross Profit = Net Revenue - COGS`), công thức `=G2 - H2` phản ánh trực tiếp số lãi gộp tạo ra.",
            "Sai. Vì giá vốn là chi phí mua hàng xuất kho, bắt buộc phải trừ khỏi doanh thu.",
            "Sai. Vì phép chia tính ra tỷ số doanh thu/giá vốn, không ra số tiền lãi gộp tuyệt đối.",
            "Sai. Vì lấy giá vốn trừ doanh thu sẽ tính ngược ra kết quả bị âm (trừ khi bán dưới giá vốn)."
        ]
    ),
    (
        10,
        "Khi tính Biên lợi nhuận gộp (Gross Margin) ở cột J bằng công thức `=I2/G2`, để phòng ngừa trường hợp đơn hàng bị hủy khiến `G2 = 0` báo lỗi `#DIV/0!`, bạn bọc hàm nào?",
        [
            "Sử dụng công thức =IFERROR(I2/G2, 0) để tự động gán giá trị 0 an toàn khi mẫu số bằng 0 hoặc xuất hiện lỗi tính toán",
            "Sử dụng công thức =IF(G2=0, I2, I2/G2) để nếu mẫu số bằng 0 thì lấy nguyên giá trị của tử số làm kết quả của tỷ lệ",
            "Sử dụng công thức =VALUE(I2/G2) để hệ thống tự động chuyển đổi lỗi chia cho số 0 thành một giá trị định lượng hợp lệ",
            "Sử dụng công thức =ROUND(I2/G2, 2) để làm tròn số lỗi chia cho 0 về hai chữ số thập phân hiển thị trên ô bảng tính"
        ],
        [
            "Đúng. Vì hàm IFERROR bắt lỗi chia cho 0 (`#DIV/0!`) khi doanh thu thuần G2 = 0 và trả về 0 an toàn, giúp cột biên gộp sạch đẹp và không làm gãy các phép tính tổng phía sau.",
            "Sai. Vì nếu G2 = 0 mà lấy kết quả là I2 thì tỷ lệ phần trăm sẽ bị gán bằng số tiền tuyệt đối, sai lệch bản chất.",
            "Sai. Vì hàm VALUE không sửa được lỗi #DIV/0! mà tiếp tục báo lỗi #DIV/0!.",
            "Sai. Vì hàm ROUND không thể làm tròn một giá trị đang bị lỗi #DIV/0!."
        ]
    ),
    (
        10,
        "Trong Bảng 2 — Đo lường Hiệu quả Marketing, tỷ lệ chuyển đổi đơn hàng CVR của chiến dịch được tính từ Số đơn hàng (cột D) và Lượt truy cập Sessions (cột C) bằng công thức nào?",
        [
            "Sử dụng công thức =IFERROR(D2/C2, 0) kết hợp định dạng ô thành Percentage để hiển thị tỷ lệ phần trăm chuyển đổi chuẩn",
            "Sử dụng công thức =IFERROR(C2/D2, 0) để lấy số lượt truy cập chia cho số lượng đơn hàng rồi nhân với một trăm phần trăm",
            "Sử dụng công thức =D2 * C2 để tính tích số giữa số lượng đơn hàng thành công với tổng số lượt khách hàng truy cập trang",
            "Sử dụng công thức =AVERAGE(C2:D2) để tính trung bình cộng của số lượng truy cập và số lượng đơn hàng của chiến dịch"
        ],
        [
            "Đúng. Vì Tỷ lệ chuyển đổi `CVR = Orders / Sessions` (cột D chia cột C), bọc `IFERROR(..., 0)` và định dạng % là công thức chuẩn mực.",
            "Sai. Vì lấy Sessions / Orders là đảo ngược công thức, tính ra số lượt truy cập cần thiết để tạo 1 đơn hàng.",
            "Sai. Vì phép nhân đơn hàng với traffic không tạo ra chỉ số tỷ lệ chuyển đổi.",
            "Sai. Vì trung bình cộng hai đại lượng có đơn vị đo khác nhau là phép toán vô nghĩa."
        ]
    ),
    (
        10,
        "Để tính chỉ số ROAS cho từng chiến dịch tiếp thị ở Bảng 2 khi biết Doanh thu từ Ads ở cột F và Chi phí Ads ở cột B, công thức nào được thiết lập đúng?",
        [
            "Sử dụng công thức =IFERROR(F2/B2, 0) kết hợp định dạng số Number với 1–2 chữ số thập phân (hoặc thêm hậu tố x để dễ đọc)",
            "Sử dụng công thức =IFERROR(B2/F2, 0) để lấy chi phí quảng cáo chia cho doanh thu thu được rồi nhân với một trăm phần trăm",
            "Sử dụng công thức =F2 - B2 để tính lợi nhuận bằng tiền mặt tuyệt đối thu được từ các hoạt động quảng cáo trực tuyến",
            "Sử dụng công thức =F2 * B2 để nhân đôi doanh thu quảng cáo với số tiền chi phí đã giải ngân cho nhà cung cấp dịch vụ"
        ],
        [
            "Đúng. Vì `ROAS = Ad_Revenue / Ad_Spend` (cột F chia cột B), bọc `IFERROR(..., 0)` và hiển thị dạng hệ số (như `4.5x`) phản ánh số đồng doanh thu thu về trên 1 đồng chi phí quảng cáo.",
            "Sai. Vì B2/F2 là công thức tính tỷ lệ chi phí quảng cáo trên doanh thu (ACOS), không phải ROAS.",
            "Sai. Vì phép trừ F2 - B2 tính Lợi nhuận gộp quảng cáo (Ad Margin), không phải chỉ số tỷ số ROAS.",
            "Sai. Vì nhân doanh thu với chi phí là phép tính vô nghĩa về mặt tài chính."
        ]
    ),
    (
        10,
        "Để tính Chi phí thu hút một khách hàng mới (CAC) ở Bảng 2 từ Chi phí Ads (cột B) và Số khách hàng mới (cột G), công thức nào được áp dụng?",
        [
            "Sử dụng công thức =IFERROR(B2/G2, 0) kết hợp định dạng tiền tệ không số thập phân để thể hiện chi phí bình quân trên một khách",
            "Sử dụng công thức =IFERROR(G2/B2, 0) để xác định xem mỗi đồng chi phí quảng cáo mang lại được bao nhiêu phần mười khách hàng",
            "Sử dụng công thức =B2 * G2 để nhân toàn bộ ngân sách quảng cáo với tổng số lượng khách hàng mới mang về trong chiến dịch",
            "Sử dụng công thức =B2 - G2 để lấy số tiền ngân sách quảng cáo trừ đi số lượng khách hàng mới được ghi nhận trong báo cáo"
        ],
        [
            "Đúng. Vì `CAC = Total Marketing Cost / New Customers` (cột B chia cột G), bọc IFERROR và định dạng tiền tệ VND thể hiện số tiền bỏ ra để có 1 khách mới.",
            "Sai. Vì G2/B2 là đảo ngược công thức, tính số khách hàng trên mỗi đồng chi phí.",
            "Sai. Vì nhân chi phí với số khách hàng là phép tính sai lệch hoàn toàn về bản chất toán học.",
            "Sai. Vì trừ tiền tệ (VND) cho số lượng người (khách) là vi phạm nguyên tắc toán học về đơn vị đo lường."
        ]
    ),
    (
        10,
        "Tại Bảng 3 — Hiệu quả Tài chính chi nhánh, bạn cần tính Lợi nhuận thuần (Net Profit) ở cột E từ Lợi nhuận gộp ở cột C và Chi phí vận hành OPEX ở cột D bằng công thức nào?",
        [
            "Sử dụng công thức =C2 - D2 để lấy toàn bộ Lợi nhuận gộp của chi nhánh trừ đi toàn bộ Chi phí vận hành phát sinh trong kỳ",
            "Sử dụng công thức =C2 + D2 để cộng dồn Lợi nhuận gộp với Chi phí vận hành nhằm xác định tổng quy mô ngân sách hoạt động",
            "Sử dụng công thức =C2 * (1 - D2) với giả định rằng chi phí vận hành cửa hàng luôn được nhập dưới dạng tỷ lệ phần trăm",
            "Sử dụng công thức =C2 / D2 để tính tỷ số giữa lợi nhuận gộp với chi phí vận hành cửa hàng bán lẻ của Thế Giới Di Động"
        ],
        [
            "Đúng. Vì `Lợi nhuận thuần = Lợi nhuận gộp - Chi phí vận hành` (`Net Profit = Gross Profit - OPEX`), công thức `=C2 - D2` phản ánh trực tiếp số tiền lãi ròng còn lại sau khi trang trải chi phí vận hành.",
            "Sai. Vì chi phí vận hành là khoản hao phí, phải trừ đi chứ không được cộng vào lợi nhuận gộp.",
            "Sai. Vì OPEX trong bảng thực hành là số tiền tuyệt đối (VND), không phải tỷ lệ phần trăm.",
            "Sai. Vì phép chia tính tỷ số bao phủ chi phí, không tính ra số tiền lợi nhuận thuần tuyệt đối."
        ]
    ),
    (
        10,
        "Để tính Biên lợi nhuận thuần (Net Profit Margin) ở cột F từ Lợi nhuận thuần ở cột E và Doanh thu thuần ở cột B, công thức nào được viết chính xác?",
        [
            "Sử dụng công thức =IFERROR(E2/B2, 0) kết hợp định dạng ô thành Percentage có 1 chữ số thập phân để thể hiện biên lãi thuần",
            "Sử dụng công thức =IFERROR(B2/E2, 0) để lấy Doanh thu thuần chia cho Lợi nhuận thuần rồi nhân với một trăm phần trăm",
            "Sử dụng công thức =E2 - B2 để tính mức chênh lệch tiền mặt tuyệt đối giữa lợi nhuận thuần với doanh thu thuần của cửa hàng",
            "Sử dụng công thức =IFERROR(E2/C2, 0) bằng cách lấy Lợi nhuận thuần chia cho Lợi nhuận gộp của chi nhánh trong toàn kỳ"
        ],
        [
            "Đúng. Vì `Biên lợi nhuận thuần = Lợi nhuận thuần / Doanh thu thuần` (`Net Margin = Net Profit / Net Revenue`), công thức `=IFERROR(E2/B2, 0)` định dạng % phản ánh tỷ lệ giữ lại của mỗi đồng doanh thu.",
            "Sai. Vì B2/E2 là đảo ngược công thức, tính số lần doanh thu gấp bao nhiêu lần lợi nhuận.",
            "Sai. Vì phép trừ E2 - B2 cho ra con số âm thể hiện tổng chi phí, không phải tỷ số biên lợi nhuận.",
            "Sai. Vì chia cho Lợi nhuận gộp C2 không phải là công thức tính Net Margin trên doanh thu."
        ]
    ),
    (
        10,
        "Khi thực hiện phân tích phương sai so sánh giữa Doanh thu thực tế (cột C) và Doanh thu mục tiêu (cột D), công thức tính Tỷ lệ hoàn thành kế hoạch (% Achievement) là gì?",
        [
            "Sử dụng công thức =IFERROR(C2/D2, 0) kết hợp định dạng ô thành Percentage để đo lường mức độ đạt mục tiêu kinh doanh",
            "Sử dụng công thức =IFERROR(D2/C2, 0) để lấy doanh thu mục tiêu kế hoạch chia cho doanh thu thực tế đạt được trong kỳ",
            "Sử dụng công thức =C2 - D2 để tính con số phần trăm hoàn thành chỉ tiêu kinh doanh của từng chi nhánh siêu thị bán lẻ",
            "Sử dụng công thức =(C2 + D2) / 2 để tính tỷ lệ trung bình cộng của doanh thu thực tế và doanh thu mục tiêu kế hoạch"
        ],
        [
            "Đúng. Vì Tỷ lệ đạt kế hoạch `% Achievement = Actual / Target` (cột C chia cột D); nếu >= 100% là vượt kế hoạch, < 100% là chưa đạt kế hoạch.",
            "Sai. Vì lấy Target / Actual là đảo ngược công thức.",
            "Sai. Vì phép trừ C2 - D2 tính mức chênh lệch tuyệt đối (Variance in VND), không phải tỷ lệ phần trăm hoàn thành.",
            "Sai. Vì trung bình cộng hai cột không đo lường được mức độ hoàn thành chỉ tiêu."
        ]
    ),
    (
        10,
        "Để tính giá trị phương sai tuyệt đối (Variance) thể hiện số tiền vượt hoặc hụt so với kế hoạch giữa Thực tế (cột C) và Mục tiêu (cột D), công thức nào đúng?",
        [
            "Sử dụng công thức =C2 - D2 để ra số dương nếu vượt kế hoạch và ra số âm nếu bị hụt so với chỉ tiêu doanh thu đề ra",
            "Sử dụng công thức =D2 - C2 để nếu bị hụt chỉ tiêu thì hiển thị số dương và nếu vượt chỉ tiêu thì hiển thị số âm",
            "Sử dụng công thức =C2 / D2 để đo lường con số chênh lệch tiền mặt tuyệt đối giữa hai đại lượng kế hoạch và thực tế",
            "Sử dụng công thức =ABS(C2 - D2) để luôn luôn hiển thị con số dương bất kể chi nhánh đó vượt hay bị hụt kế hoạch bán hàng"
        ],
        [
            "Đúng. Vì Phương sai tuyệt đối `Variance = Actual - Target`; số dương (> 0) thể hiện vượt kế hoạch (Favorable), số âm (< 0) thể hiện hụt kế hoạch (Unfavorable), rất trực quan cho nhà quản lý.",
            "Sai. Vì lấy Target - Actual làm đảo dấu quy ước: vượt chỉ tiêu lại thành số âm, gây hiểu nhầm nghiêm trọng.",
            "Sai. Vì phép chia tính tỷ số phần trăm, không ra số tiền tuyệt đối.",
            "Sai. Vì dùng hàm trị tuyệt đối ABS làm mất đi dấu âm cảnh báo hụt chỉ tiêu, che khuất tình trạng yếu kém của cửa hàng."
        ]
    ),
    (
        10,
        "Tính năng trực quan hóa nào ngay trên bảng tính Google Sheets giúp hiển thị thanh độ dài ngang mini (Data Bars) so sánh Gross Margin giữa các ngành hàng?",
        [
            "Chọn cột dữ liệu, vào Format -> Conditional formatting, chọn Color scale hoặc cài đặt Data bars để thể hiện thanh đo thị giác",
            "Chèn thêm 15 biểu đồ cột kích thước lớn đè lên toàn bộ mặt chữ của cột số liệu để người xem tự nhìn độ cao của cột",
            "Dùng tay gõ các dấu gạch ngang liên tiếp vào ô bên cạnh cho đến khi độ dài của các dấu gạch ngang bằng với mức phần trăm",
            "Đổi toàn bộ phông chữ của cột số liệu sang kiểu phông chữ nghệ thuật thư pháp cổ điển để bảng tính trông bắt mắt hơn"
        ],
        [
            "Đúng. Vì Conditional Formatting (Color scale hoặc Data Bars) tạo hiệu ứng trực quan hóa ngay trong ô (In-cell Visualization), giúp mắt người quét nhanh thứ bậc biên lợi nhuận giữa các ngành hàng.",
            "Sai. Vì chèn biểu đồ đè lên chữ làm che khuất số liệu và gây rối loạn giao diện.",
            "Sai. Vì gõ dấu gạch thủ công là thao tác tự phát, mất công và không chính xác.",
            "Sai. Vì đổi phông thư pháp làm giảm độ dễ đọc của bảng số liệu tài chính."
        ]
    ),
    (
        10,
        "Để tính tổng cộng dòng cuối cùng Grand Total cho cột Doanh thu thuần (từ dòng G2 đến dòng G121), công thức nào chuẩn mực và không bao giờ bị dính lỗi lặp vòng?",
        [
            "Đặt công thức tại ô G122 là =SUM(G2:G121) với vùng tham chiếu đóng kín chính xác từ dòng đầu tiên đến dòng cuối cùng",
            "Đặt công thức tại ô G122 là =SUM(G:G) để hệ thống tự động cộng dồn toàn bộ cột G bao gồm cả chính ô G122 đang chứa công thức",
            "Dùng máy tính cầm tay bấm cộng từng dòng rồi gõ chết con số kết quả tĩnh vào ô G122 của bảng dữ liệu thực hành",
            "Đặt công thức tại ô G122 là =AVERAGE(G2:G121) * 100 với giả định rằng hàm trung bình cộng luôn chính xác hơn hàm tính tổng"
        ],
        [
            "Đúng. Vì công thức `=SUM(G2:G121)` giới hạn chính xác dải ô chứa dữ liệu; không tham chiếu vào chính ô G122, tránh hoàn toàn lỗi tham chiếu vòng (Circular Dependency).",
            "Sai. Vì `=SUM(G:G)` đặt ngay tại cột G sẽ tạo ra lỗi tham chiếu vòng lặp Circular Dependency (#REF!) và làm treo bảng tính.",
            "Sai. Vì nhập tĩnh số liệu thủ công làm mất khả năng tự động cập nhật khi dữ liệu bên trên thay đổi.",
            "Sai. Vì nhân trung bình với 100 chỉ đúng nếu bảng có đúng 100 dòng, với bảng 120 dòng sẽ tính thiếu 20 dòng."
        ]
    ),
    (
        10,
        "Để định dạng cột Doanh thu thuần hiển thị theo chuẩn kế toán Việt Nam (ngăn cách hàng nghìn bằng dấu chấm, không có số thập phân, kèm chữ đ), định dạng nào đúng?",
        [
            "Vào Format -> Number -> Custom currency format, chọn ký hiệu đ đặt ở sau và cấu hình chuỗi định dạng là #,##0 đ",
            "Gõ thêm chữ 'đ' bằng tay vào phía sau của từng con số trong toàn bộ 120 dòng của bảng dữ liệu thực hành MWG",
            "Đổi định dạng của toàn bộ cột sang dạng văn bản Plain Text để các con số tự động hiển thị theo ý muốn của người dùng",
            "Chọn định dạng Scientific (Ký hiệu khoa học) để các con số hàng triệu đồng tự động rút gọn thành dạng lũy thừa cơ số 10"
        ],
        [
            "Đúng. Vì định dạng tùy biến `#,##0 đ` phân cách hàng nghìn rõ ràng, không thừa thập phân rác và vẫn giữ nguyên giá trị số để tiếp tục tính toán.",
            "Sai. Vì gõ tay chữ 'đ' biến số thành chuỗi văn bản, làm tê liệt các phép tính SUM, AVERAGE phía sau.",
            "Sai. Vì đổi sang Plain Text làm mất định dạng số và cản trở việc phân tích dữ liệu tự động.",
            "Sai. Vì định dạng Scientific (như `1.5E+07`) rất khó đọc và không dùng trong báo cáo tài chính bán lẻ."
        ]
    ),
    (
        10,
        "Khi đặt tên vùng dữ liệu (Named Ranges) cho cột Doanh thu thuần `Data!$G$2:$G$121` là `Net_Revenue`, công thức tính tổng doanh thu toàn bảng được viết lại như thế nào?",
        [
            "Viết công thức gọn gàng là =SUM(Net_Revenue) giúp công thức tự giải thích ý nghĩa (Self-explanatory) và dễ bảo trì",
            "Bắt buộc vẫn phải viết là =SUM(Data!$G$2:$G$121) vì Google Sheets không hỗ trợ việc sử dụng tên dải ô trong các hàm tính toán",
            "Viết công thức là =SUM(\"Net_Revenue\") bằng cách đặt tên vùng dữ liệu vào trong cặp dấu ngoặc kép của chuỗi văn bản",
            "Viết công thức là =Net_Revenue + SUM() để hệ thống tự động nhận diện và tính toán các vùng dữ liệu được gán tên gọi"
        ],
        [
            "Đúng. Vì Named Ranges thay thế địa chỉ ô phức tạp bằng tên định danh trực quan `Net_Revenue`, giúp công thức `=SUM(Net_Revenue)` trở nên tường minh, dễ đọc và dễ chuyển giao.",
            "Sai. Vì Google Sheets hỗ trợ Named Ranges toàn diện trong tất cả các hàm tính toán.",
            "Sai. Vì bọc trong ngoặc kép biến tên vùng thành chuỗi văn bản thuần túy, hàm SUM sẽ trả về 0.",
            "Sai. Vì cú pháp sai hoàn toàn cấu trúc hàm."
        ]
    ),
    (
        10,
        "Để kiểm tra nhanh xem tổng số tiền Lợi nhuận gộp ở Bảng 1 có khớp chính xác từng đồng với tổng số tiền Lợi nhuận gộp ở Bảng 3 hay không, công thức kiểm tra logic nào tốt nhất?",
        [
            "Sử dụng công thức =IF(ROUND(Table1_GP, 0) = ROUND(Table3_GP, 0), \"Khớp 100%\", \"LỆCH: \" & (Table1_GP - Table3_GP))",
            "Dùng mắt nhìn lướt qua hai con số tổng ở hai bảng rồi gật đầu đồng ý nếu thấy chữ số đầu tiên của hai bảng giống nhau",
            "Xóa bỏ hoàn toàn một trong hai bảng đi để không bao giờ phải đối mặt với nguy cơ xuất hiện số liệu chênh lệch giữa hai bảng",
            "Tự động cộng thêm số tiền chênh lệch vào Bảng 1 mà không cần tìm hiểu nguyên nhân gốc rễ vì sao hai bảng lại bị lệch nhau"
        ],
        [
            "Đúng. Vì công thức kiểm tra đối soát chéo (Cross-check Validation) bọc hàm ROUND (để tránh sai số dấu phẩy động siêu nhỏ) và tự động xuất mức chênh lệch nếu có giúp phát hiện tức thì sai sót.",
            "Sai. Vì nhìn lướt bằng mắt thường không thể phát hiện các sai lệch vài triệu hoặc vài nghìn đồng.",
            "Sai. Vì xóa bảng làm mất góc nhìn phân tích đa chiều (Bảng 1 theo Kênh, Bảng 3 theo Chi nhánh).",
            "Sai. Vì tự ý cộng số bù trừ mà không tìm nguyên nhân là hành vi nguy hiểm làm sai lệch dữ liệu kế toán."
        ]
    ),

    # ==================== 15 CÂU PHÂN TÍCH (difficulty = 11) ====================
    (
        11,
        "Trong Bảng 1 thực hành MWG, kênh `Online` có tỷ lệ chuyển đổi `CVR = 4,2%` cao hơn kênh `Tại siêu thị (1,8%)`, nhưng giá trị đơn hàng trung bình `AOV` của Online chỉ bằng một phần ba. Phân tích nguyên nhân?",
        [
            "Khách Online mua thường xuyên các phụ kiện và linh kiện nhỏ giá rẻ, trong khi khách đến trực tiếp Siêu thị để trải nghiệm và mua điện thoại, tivi giá trị cao",
            "Kênh Online đang bị cài đặt sai thuật toán thanh toán khiến toàn bộ các sản phẩm đắt tiền bị giảm giá xuống còn một phần ba",
            "Nhân viên bán hàng tại siêu thị bí mật sang mua hàng trên kênh Online để nâng cao tỷ lệ chuyển đổi cho kênh bán hàng số",
            "Khách hàng mua hàng tại siêu thị luôn bắt buộc phải mua kèm ít nhất mười chiếc máy tính xách tay trong mỗi lần thanh toán"
        ],
        [
            "Đúng. Vì hành vi mua sắm đa kênh: Online tiện lợi cho các đơn hàng giá trị nhỏ, mua nhanh (phụ kiện, sạc, ốp); còn các món giá trị lớn (flagship phone, tivi, tủ lạnh) khách có xu hướng đến tận siêu thị để trải nghiệm thực tế.",
            "Sai. Vì giá niêm yết được đồng bộ hóa hệ thống, không có chuyện thuật toán tự giảm giá sản phẩm đắt tiền.",
            "Sai. Vì suy diễn nhân viên mua hộ để đẩy CVR là thiếu căn cứ thực tế.",
            "Sai. Vì khách hàng cá nhân đến siêu thị mua sắm theo nhu cầu, không bị ép mua 10 laptop."
        ]
    ),
    (
        11,
        "Ngành hàng `Điện tử (Tivi, Loa)` có Biên lợi nhuận gộp `Gross Margin` chỉ đạt `11,5%` (thấp hơn nhiều so với Phụ kiện 48%), nhưng lại đóng góp số tiền Lợi nhuận gộp tuyệt đối lớn nhất. Vì sao?",
        [
            "Quy mô doanh thu thuần của ngành Điện tử cực kỳ khổng lồ (hàng trăm tỷ), nên dù biên mỏng vẫn tạo ra số tiền lãi tuyệt đối áp đảo",
            "Vì các sản phẩm Tivi và Loa được miễn hoàn toàn thuế thu nhập doanh nghiệp và tiền thuê mặt bằng trưng bày siêu thị",
            "Do công thức tính biên lợi nhuận gộp của ngành Điện tử bị lỗi chia nhầm cho số lượng nhân viên bán hàng trong tháng",
            "Vì nhà sản xuất Tivi luôn tặng thêm cho Thế Giới Di Động một chiếc xe tải chở hàng mỗi khi siêu thị bán được một chiếc tivi"
        ],
        [
            "Đúng. Vì `Lợi nhuận gộp tuyệt đối = Doanh thu × Biên gộp %`; một ngành hàng có doanh thu 100 tỷ với biên 11,5% tạo ra 11,5 tỷ lãi gộp; trong khi phụ kiện doanh thu 10 tỷ với biên 48% chỉ tạo ra 4,8 tỷ lãi gộp.",
            "Sai. Vì ngành điện tử không được miễn thuế TNDN và tiền thuê mặt bằng.",
            "Sai. Vì công thức tính chuẩn xác theo doanh thu và giá vốn, không chia cho số nhân viên.",
            "Sai. Vì nhà sản xuất không tặng xe tải cho mỗi chiếc tivi bán ra."
        ]
    ),
    (
        11,
        "Khi tăng ngân sách quảng cáo Facebook Ads từ `50 triệu` lên `300 triệu` cho chiến dịch hè, chỉ số ROAS sụt giảm liên tục từ `7,5x` xuống còn `2,8x`. Hiện tượng kinh tế học nào giải thích điều này?",
        [
            "Quy luật hiệu suất biên giảm dần (Diminishing Marginal Returns): tệp khách hàng tiềm năng cốt lõi bị bão hòa và chi phí tiếp cận tệp mở rộng ngày càng đắt đỏ",
            "Thuật toán của mạng xã hội Facebook bị hỏng hoàn toàn dẫn đến việc phân phối quảng cáo vào các tài khoản không có người sử dụng",
            "Do nhân viên phụ trách chạy quảng cáo của MWG đã vô tình chuyển nhầm tiền sang tài khoản ngân hàng của đối thủ cạnh tranh",
            "Do toàn bộ người tiêu dùng tại Việt Nam đã đồng loạt xóa ứng dụng Facebook khỏi điện thoại di động trong suốt thời gian diễn ra chiến dịch"
        ],
        [
            "Đúng. Vì khi tăng mạnh ngân sách (Scale up budget), quảng cáo vượt khỏi nhóm khách hàng có nhu cầu cao nhất (low-hanging fruit) sang nhóm đối tượng lạnh hơn, dẫn tới tần suất lặp tăng (Ad Fatigue), CPC tăng và CVR giảm, kéo ROAS sụt giảm.",
            "Sai. Vì đây là quy luật kinh tế học bình thường của quảng cáo số, không phải lỗi sập thuật toán.",
            "Sai. Vì tiền quảng cáo thanh toán trực tiếp cho nền tảng Meta, không chuyển sang đối thủ.",
            "Sai. Vì người dùng vẫn sử dụng ứng dụng bình thường."
        ]
    ),
    (
        11,
        "So sánh hai chi nhánh: Chi nhánh A có Doanh thu `12 tỷ`, Net Margin `3,5%` (Net Profit = 420 triệu); Chi nhánh B có Doanh thu `5 tỷ`, Net Margin `11,0%` (Net Profit = 550 triệu). Phân tích hiệu quả quản trị?",
        [
            "Chi nhánh B có hiệu quả sinh lời và kiểm soát chi phí vận hành vượt trội hơn, tạo ra nhiều lợi nhuận ròng hơn dù quy mô doanh thu chưa bằng một nửa chi nhánh A",
            "Chi nhánh A chắc chắn được ban giám đốc đánh giá cao hơn toàn diện vì trong kinh doanh bán lẻ thì doanh thu to luôn là tiêu chí duy nhất quyết định",
            "Chi nhánh B chắc chắn đang trốn tránh việc thanh toán tiền thuê mặt bằng và tiền điện nước nên mới có được biên lợi nhuận thuần cao như vậy",
            "Hai chi nhánh có hiệu quả hoàn toàn giống hệt nhau vì cả hai đều là thành viên trực thuộc cùng một tổng công ty Thế Giới Di Động"
        ],
        [
            "Đúng. Vì chi nhánh B chứng minh năng lực quản trị chi phí tinh gọn và chất lượng giỏ hàng vượt trội, tạo ra 550 triệu lãi ròng từ 5 tỷ doanh thu; trong khi chi nhánh A cồng kềnh với chi phí OPEX quá lớn làm xói mòn lợi nhuận ròng.",
            "Sai. Vì doanh thu lớn nhưng lợi nhuận mỏng tiềm ẩn rủi ro rất cao khi thị trường biến động giảm nhẹ.",
            "Sai. Vì chi phí đã được hạch toán đầy đủ theo quy chế kế toán của tập đoàn.",
            "Sai. Vì hiệu quả tài chính chênh lệch rõ rệt (420 triệu vs 550 triệu), không thể coi là giống nhau."
        ]
    ),
    (
        11,
        "Tại sao trong công thức SUMIFS thực hành tính toán chỉ số, việc dùng tham chiếu nguyên cột không giới hạn như `SUMIFS(G:G, B:B, \"Laptop\")` lại gây chậm trang tính khi tệp có nhiều bảng tính?",
        [
            "Google Sheets phải quét toàn bộ hơn 1.000.000 dòng trên bảng tính cho mỗi lần tính toán, gây quá tải bộ nhớ RAM và làm đơ trình duyệt",
            "Vì Google Sheets sẽ tự động gửi thông báo phạt lỗi cú pháp đến địa chỉ email của người dùng mỗi khi dùng tham chiếu nguyên cột",
            "Vì tham chiếu nguyên cột sẽ làm cho kết quả của phép tính tự động bị nhân đôi lên sau mỗi lần người dùng bấm lưu tệp",
            "Tham chiếu nguyên cột hoàn toàn không gây ảnh hưởng gì đến tốc độ xử lý vì máy chủ đám mây có sức mạnh tính toán vô hạn"
        ],
        [
            "Đúng. Vì tham chiếu `G:G` buộc bảng tính phải phân bổ tài nguyên kiểm tra cả triệu ô trống phía dưới; khi có hàng trăm công thức SUMIFS lồng nhau, thời gian tính toán lại (Recalculation time) tăng đột biến gây giật lag trình duyệt.",
            "Sai. Vì Google Sheets hỗ trợ cú pháp này và không gửi thư phạt.",
            "Sai. Vì tham chiếu nguyên cột không làm nhân đôi kết quả tính toán.",
            "Sai. Vì tài nguyên trình duyệt client và hạn ngạch tính toán đám mây là hữu hạn, tệp lớn sẽ bị đơ rõ rệt."
        ]
    ),
    (
        11,
        "Khi thực hiện phép tính `=Ad_Revenue / Ad_Spend` để tính ROAS, một số ô trả về lỗi `#VALUE!`. Khi kiểm tra dữ liệu nguồn ở cột Ad_Spend, nguyên nhân nào thường gặp nhất?",
        [
            "Ô chứa khoảng trắng vô hình, ký tự dấu cách hoặc chữ viết tắt như 'chưa chi' do người nhập liệu gõ vào thay vì để số thuần",
            "Do tỷ lệ lạm phát của đồng tiền Việt Nam trong tháng tăng cao khiến phần mềm bảng tính không thể thực hiện phép chia",
            "Do máy tính của người dùng chưa cài đặt phần mềm diệt virus chuyên dụng dành riêng cho các tệp bảng tính văn phòng",
            "Do chiến dịch quảng cáo đó đã mang lại doanh thu quá lớn vượt quá giới hạn hiển thị của ô tính toán trên Google Sheets"
        ],
        [
            "Đúng. Vì lỗi `#VALUE!` xuất hiện khi thực hiện phép toán số học trên một ô chứa chuỗi văn bản (như dấu cách ' ', chữ 'chưa có'); cần kiểm tra và chuẩn hóa ô nguồn về dạng số thuần túy hoặc bọc hàm `VALUE(TRIM(...))`.",
            "Sai. Vì lạm phát không ảnh hưởng đến khả năng chia số học của phần mềm.",
            "Sai. Vì phần mềm diệt virus không liên quan đến lỗi định dạng ô dữ liệu bảng tính.",
            "Sai. Vì doanh thu lớn chỉ làm tràn chiều rộng hiển thị (hiện `###`), không gây ra lỗi #VALUE!."
        ]
    ),
    (
        11,
        "Tại Thế Giới Di Động, tỷ lệ hủy đơn của hình thức thanh toán khi nhận hàng `COD (14,5%)` luôn cao hơn gấp nhiều lần so với hình thức `Thanh toán thẻ trước (2,1%)`. Phân tích bản chất hành vi?",
        [
            "Thanh toán trước tạo ra sự cam kết tài chính (Sunk Cost Fallacy), trong khi đơn COD không mất chi phí cam kết nào nên khách dễ dàng đổi ý hoặc từ chối nhận hàng",
            "Nhân viên giao hàng luôn cố tình giấu các đơn hàng thanh toán qua thẻ để ưu tiên đi giao các đơn hàng thanh toán bằng tiền mặt",
            "Khách hàng thanh toán qua thẻ luôn có mức thu nhập cao hơn nên họ không bao giờ có bất kỳ sự cố đột xuất nào trong cuộc sống",
            "Hệ thống định vị toàn cầu GPS của các đơn hàng COD thường xuyên bị mất tín hiệu kết nối máy chủ khiến tài xế không tìm thấy địa chỉ"
        ],
        [
            "Đúng. Vì khi khách đã thanh toán tiền trước (Prepaid), rào cản từ bỏ rất lớn vì tiền đã rời ví; ngược lại với COD (Cash on Delivery), khách không chịu bất kỳ ràng buộc tài chính nào tại thời điểm đặt, rất dễ boom hàng khi đổi ý hoặc hàng giao chậm.",
            "Sai. Vì nhân viên giao hàng nhận thù lao theo đơn giao thành công, không có lý do giấu đơn thanh toán thẻ.",
            "Sai. Vì sự cố cuộc sống xảy ra ngẫu nhiên, không phụ thuộc vào phương thức thanh toán.",
            "Sai. Vì lỗi định vị GPS ảnh hưởng đồng đều mọi đơn hàng, không phân biệt hình thức thanh toán."
        ]
    ),
    (
        11,
        "Khi so sánh giữa việc dùng công thức `SUMIFS` và dùng công cụ `Pivot Table` để xây dựng Bảng 1 — Hiệu quả Doanh thu theo Kênh và Ngành, ưu thế vượt trội của Pivot Table là gì?",
        [
            "Tự động co giãn theo danh mục mới mà không cần viết lại công thức, hỗ trợ kéo thả đa chiều và tích hợp trực tiếp bộ lọc Slicer mượt mà",
            "Pivot Table luôn đảm bảo không bao giờ có bất kỳ sai sót nào ngay cả khi dữ liệu nguồn ban đầu bị nhập sai lệch hoàn toàn",
            "Pivot Table giúp giảm dung lượng tệp bảng tính xuống bằng 0 byte và cho phép mở tệp mà không cần bật máy tính hoạt động",
            "Pivot Table tự động chuyển đổi toàn bộ số tiền doanh thu bán hàng của doanh nghiệp sang tài khoản ngân hàng cá nhân của chuyên viên"
        ],
        [
            "Đúng. Vì Pivot Table có ưu thế linh hoạt cực cao: khi dữ liệu thêm ngành hàng/kênh mới, Pivot Table tự động mở rộng dòng/cột; hỗ trợ đổi chiều phân tích (kéo thả) và kết nối Slicer tương tác mà không tốn công gõ lại hàng chục hàm SUMIFS.",
            "Sai. Vì dữ liệu nguồn sai thì Pivot Table cũng tổng hợp sai (Garbage In, Garbage Out).",
            "Sai. Vì không có tệp nào dung lượng 0 byte mà chứa được dữ liệu.",
            "Sai. Vì đây là công cụ phân tích dữ liệu, không có tính năng chuyển tiền ngân hàng."
        ]
    ),
    (
        11,
        "Trong phân tích AOV, giá trị đơn hàng trung bình của ngành hàng Điện tử bị kéo vọt từ `4,2 triệu` lên `9,8 triệu` do có 2 đơn hàng mua màn hình LED hội trường trị giá `300 triệu`. Cách xử lý nào đúng chuẩn?",
        [
            "Sử dụng thêm chỉ số Trung vị (Median) để phản ánh trung thực mức chi tiêu phổ biến của khách lẻ, hoặc tách riêng các đơn sỉ B2B ra phân tích độc lập",
            "Xóa bỏ vĩnh viễn hai đơn hàng mua màn hình LED trị giá 300 triệu đồng khỏi hệ thống dữ liệu để báo cáo doanh thu không bị cao bất thường",
            "Tự động chia nhỏ hai đơn hàng 300 triệu đó thành 300 đơn hàng nhỏ 1 triệu đồng rồi phân bổ ngẫu nhiên cho các khách hàng khác",
            "Chỉ báo cáo duy nhất con số trung bình 9,8 triệu đồng cho Ban Giám đốc và khẳng định rằng mọi khách hàng bình thường đều chi tiêu gần 10 triệu"
        ],
        [
            "Đúng. Vì giá trị trung bình (Mean/Average) rất nhạy cảm với các điểm ngoại lai cực lớn (Outliers); kết hợp chỉ số Trung vị (Median) và tách bạch phân khúc B2B (bán dự án) vs B2C (bán lẻ) giúp phản ánh trung thực hành vi khách hàng.",
            "Sai. Vì xóa đơn hàng lớn làm thất thoát doanh thu thực tế và vi phạm nguyên tắc kế toán.",
            "Sai. Vì tự ý phân rã đơn hàng làm sai lệch chứng từ và giao dịch thực tế.",
            "Sai. Vì khẳng định mọi khách chi 10 triệu là ngụy biện dữ liệu, gây hiểu nhầm nghiêm trọng cho chiến lược định vị sản phẩm."
        ]
    ),
    (
        11,
        "Một chiến dịch quảng cáo tai nghe không dây có `CAC = 50.000 đ` (rất rẻ), nhưng sau 3 tháng chỉ có `2%` khách hàng quay lại mua tiếp (Retention Rate cực thấp). Phân tích hiệu quả chiến lược này?",
        [
            "Chiến dịch chỉ hút được nhóm khách săn hàng giảm giá một lần (Bargain Hunters), không tạo ra Giá trị trọn đời (LTV) bền vững cho doanh nghiệp",
            "Chiến dịch đạt thành công vang dội vì trong thương mại điện tử chỉ cần chi phí tìm kiếm khách hàng rẻ là doanh nghiệp đã nắm chắc phần thắng",
            "Cần lập tức tăng giá bán của toàn bộ các sản phẩm khác trong siêu thị lên gấp mười lần để bù đắp cho tỷ lệ khách hàng không quay lại",
            "Khách hàng không quay lại mua sắm là do nhà mạng viễn thông đã tự động chặn kết nối internet từ điện thoại của nhóm khách hàng này"
        ],
        [
            "Đúng. Vì CAC rẻ là tốt nhưng nếu sản phẩm kém chất lượng hoặc khuyến mại quá sâu thu hút tệp săn sale (one-time buyers), họ sẽ rời bỏ ngay khi hết giảm giá; mô hình không tạo ra LTV để bù đắp chi phí vận hành dài hạn.",
            "Sai. Vì chỉ nhìn vào CAC mà bỏ qua LTV/Retention là tư duy thiển cận trong kinh doanh bán lẻ.",
            "Sai. Vì tăng giá gấp 10 lần các sản phẩm khác sẽ phá hủy toàn bộ hoạt động kinh doanh của siêu thị.",
            "Sai. Vì nhà mạng không chặn internet của khách hàng."
        ]
    ),
    (
        11,
        "Khi phân tích phương sai lợi nhuận gộp của chi nhánh bị hụt `100 triệu` so với kế hoạch, Trưởng phòng Phân tích tách thành: Phương sai do Doanh số (Volume Variance) và Phương sai do Giá (Price Variance). Lợi ích là gì?",
        [
            "Chỉ rõ nguyên nhân gốc rễ là do bán không đủ số lượng máy (lỗi do thị trường/tiếp thị) hay do giảm giá quá đà làm tụt biên lợi nhuận (lỗi do điều hành giá)",
            "Giúp chi nhánh tự động được công ty mẹ cấp bù thêm đúng 100 triệu đồng tiền mặt vào tài khoản ngân hàng của giám đốc cửa hàng",
            "Làm cho toàn bộ các nhân viên bán hàng trong chi nhánh không bị trừ điểm đánh giá hiệu quả công việc vào cuối mỗi tháng",
            "Không mang lại bất kỳ lợi ích nào vì khi tổng số tiền đã bị hụt thì việc phân tích chi tiết chỉ làm tốn thêm thời gian vô ích"
        ],
        [
            "Đúng. Vì phân tích phương sai 2 nhân tố (Volume vs Price Variance) giúp quy trách nhiệm chính xác và đưa ra giải pháp trúng đích: do bán thiếu sản lượng (cần đẩy khuyến mại kéo khách) hay do giảm giá quá sâu làm thủng biên lợi nhuận (cần siết lại chính sách chiết khấu).",
            "Sai. Vì công ty mẹ không cấp bù tiền vì việc phân tích phương sai.",
            "Sai. Vì phân tích phương sai để tìm nguyên nhân và cải tiến, không phải công cụ xóa điểm đánh giá nhân sự.",
            "Sai. Vì phân tích bóc tách là nền tảng cốt lõi của kế toán quản trị chuyên nghiệp."
        ]
    ),
    (
        11,
        "Sau khi dán dữ liệu giao dịch mới vào tab nguồn, bạn nhận thấy các số liệu trên Bảng 1 và Bảng 2 không hề thay đổi. Nguyên nhân kỹ thuật nào thường gặp nhất?",
        [
            "Cài đặt tính năng tính toán đang ở chế độ thủ công (Calculation: Manual) hoặc công thức bị dán đè giá trị tĩnh",
            "Do Google Sheets đã phát hiện ra rằng hôm nay là ngày nghỉ cuối tuần nên tự động tạm dừng toàn bộ các tính năng tính toán",
            "Do máy tính của người dùng đang được cắm sạc pin qua một ổ cắm điện có điện áp thấp hơn tiêu chuẩn quy định của nhà nước",
            "Do người dùng chưa thực hiện thao tác khởi động lại hệ thống mạng internet không dây của toàn bộ tòa nhà văn phòng làm việc"
        ],
        [
            "Đúng. Vì trong File -> Settings -> Calculation nếu bị chọn nhầm chế độ tính toán thủ công, hoặc trước đó người dùng đã vô tình chọn Paste Values đè lên vùng công thức thì bảng tính sẽ không tự cập nhật khi dữ liệu nguồn thay đổi.",
            "Sai. Vì bảng tính hoạt động tự động 24/7, không tự nghỉ vào ngày cuối tuần.",
            "Sai. Vì điện áp sạc pin không can thiệp vào logic tính toán phần mềm của Google Sheets.",
            "Sai. Vì nếu có mạng internet xem được bảng tính thì không cần khởi động lại toàn bộ mạng tòa nhà."
        ]
    ),
    (
        11,
        "Nếu Thế Giới Di Động chỉ đánh giá thưởng doanh số cho nhân viên bán hàng dựa trên Doanh thu (Revenue) mà không gắn với Lợi nhuận gộp (Gross Profit), hành vi nhân viên sẽ bị méo mó như thế nào?",
        [
            "Nhân viên sẽ chỉ tập trung tư vấn các dòng điện thoại đắt tiền có doanh thu cao nhưng biên lợi nhuận mỏng, bỏ bê hoàn toàn ngành Phụ kiện có biên dày",
            "Nhân viên sẽ tự động nghỉ việc hàng loạt để chuyển sang làm việc cho các cơ quan nghiên cứu khoa học vũ trụ quốc tế",
            "Nhân viên sẽ chỉ tư vấn bán các sản phẩm có biên lợi nhuận cao nhất cho khách hàng bất kể doanh thu của sản phẩm đó là bao nhiêu",
            "Không có bất kỳ sự thay đổi nào vì nhân viên bán hàng luôn luôn làm việc hết mình vì lợi ích cao nhất của tập đoàn kinh doanh"
        ],
        [
            "Đúng. Vì nhân viên sẽ tối ưu hóa theo KPI được giao (Gaming the metric): họ sẽ dồn sức đẩy điện thoại đắt tiền (dễ gom doanh số nhanh để đạt thưởng) và phớt lờ việc tư vấn ốp lưng, sạc cáp, bảo hiểm mở rộng dù đây mới là các mặt hàng mang lại lợi nhuận thực tế cho doanh nghiệp.",
            "Sai. Vì nhân viên tối ưu thu nhập theo chính sách thưởng chứ không nghỉ việc sang ngành vũ trụ.",
            "Sai. Vì nếu chỉ thưởng theo doanh thu, nhân viên sẽ không tư vấn sản phẩm biên cao nhưng giá trị nhỏ.",
            "Sai. Vì chính sách khuyến khích tài chính luôn định hình trực tiếp hành vi hành động của lực lượng bán hàng."
        ]
    ),
    (
        11,
        "Một chiến dịch Marketing cho ngành hàng Điện thoại đạt `ROAS = 4,0x`. Nếu chi phí quảng cáo chiếm `25%` doanh thu trong khi biên lợi nhuận gộp của điện thoại chỉ đạt `10%`, phân tích kết quả?",
        [
            "Chiến dịch bị lỗ ròng nặng nề: mỗi 100 đồng doanh thu mang lại 10 đồng lãi gộp nhưng đã tốn tới 25 đồng chi phí quảng cáo (Lỗ 15 đồng trên mỗi 100 đồng doanh số)",
            "Chiến dịch đạt hiệu quả lợi nhuận rất cao vì con số ROAS 4,0x đã chứng minh dòng tiền thu về gấp bốn lần chi phí bỏ ra ban đầu",
            "Chiến dịch đạt điểm hòa vốn hoàn hảo vì tỷ lệ chi phí quảng cáo hai mươi lăm phần trăm bằng đúng với định mức chi phí ngành",
            "Không thể kết luận được vì thuật ngữ ROAS không có mối liên hệ toán học nào với thuật ngữ Biên lợi nhuận gộp của sản phẩm"
        ],
        [
            "Đúng. Vì `Chi phí Ads / Doanh thu = 1 / ROAS = 1 / 4,0 = 25%`; trong khi Gross Margin chỉ có 10%; do đó `Lợi nhuận sau Ads = 10% - 25% = -15%` (chưa kể chi phí vận hành cửa hàng), chiến dịch càng chạy càng lỗ nặng.",
            "Sai. Vì ROAS 4x chỉ có lãi nếu biên lợi nhuận gộp lớn hơn 25%; với biên gộp chỉ 10% thì chiến dịch chắc chắn lỗ.",
            "Sai. Vì 10% trừ 25% ra âm 15%, không thể hòa vốn.",
            "Sai. Vì ROAS kết nối trực tiếp với Gross Margin để xác định lợi nhuận thực tế sau quảng cáo."
        ]
    ),
    (
        11,
        "Tại sao trong Bảng 3 thực hành, việc phân bổ Chi phí vận hành cố định (Fixed Overhead) đều nhau cho mọi ngành hàng lại không hợp lý bằng phân bổ theo diện tích chiếm dụng kệ hàng?",
        [
            "Ngành Tủ lạnh, Máy giặt chiếm nhiều diện tích sàn đắt đỏ; chia đều sẽ làm méo mó chi phí và gây bất lợi cho ngành nhỏ gọn",
            "Vì diện tích mặt bằng của siêu thị luôn được các cơ quan chức năng nhà nước quản lý và cấp phát hoàn toàn miễn phí",
            "Vì việc phân bổ chi phí theo diện tích sẽ làm cho phần mềm Google Sheets tự động khóa quyền truy cập tệp của người dùng",
            "Vì các sản phẩm nhỏ gọn như thẻ nhớ điện thoại luôn luôn tiêu tốn nhiều tiền điện thắp sáng hơn một chiếc tủ lạnh hai cánh"
        ],
        [
            "Đúng. Vì theo phương pháp định phí dựa trên hoạt động (Activity-Based Costing - ABC): tủ lạnh, máy giặt chiếm hàng chục mét vuông sàn đắt đỏ, trong khi phụ kiện chỉ chiếm 1 tủ kính nhỏ; chia đều tiền thuê mặt bằng sẽ đánh oan chi phí lên phụ kiện và trợ giá sai lệch cho hàng cồng kềnh.",
            "Sai. Vì tiền thuê mặt bằng siêu thị rất đắt đỏ, không được nhà nước cấp miễn phí.",
            "Sai. Vì đây là nguyên lý phân bổ kế toán quản trị, không liên quan đến khóa quyền truy cập phần mềm.",
            "Sai. Vì tủ lạnh cắm điện trưng bày tiêu tốn nhiều điện năng hơn thẻ nhớ."
        ]
    ),

    # ==================== 12 CÂU SÁNG TẠO (difficulty = 6) ====================
    (
        6,
        "Bạn được giao nhiệm vụ thiết kế một Bảng điều khiển tích hợp (Integrated Performance Matrix) kết nối cả 3 bảng Bán hàng, Marketing và Tài chính trên Google Sheets. Cách bố trí nào khoa học nhất?",
        [
            "Bố cục 3 khối phân tầng: Khối 1 Bán hàng (Doanh thu), Khối 2 Tiếp thị (Chuyển đổi/CAC), Khối 3 Tài chính (Lợi nhuận ròng)",
            "Xếp chồng cả 3 bảng lên nhau trên cùng một vùng ô từ A1 đến G10 để người xem tự nhìn các con số đè lên nhau và suy đoán",
            "Tách mỗi bảng sang một tệp bảng tính hoàn toàn riêng biệt rồi khóa mật khẩu cả 3 tệp lại để đảm bảo tính bảo mật tuyệt đối",
            "Xóa bỏ hoàn toàn phần bảng số liệu và chỉ vẽ một bức tranh biếm họa minh họa cho tình hình buôn bán của chuỗi siêu thị bán lẻ"
        ],
        [
            "Đúng. Vì bố cục phân tầng logic (Top-down Narrative): từ Doanh thu bán hàng (Tầng 1) -> Hiệu quả kéo khách của Marketing (Tầng 2) -> Kết quả Lợi nhuận ròng cuối cùng của Tài chính (Tầng 3) dẫn dắt người đọc mạch lạc từ nguyên nhân đến kết quả.",
            "Sai. Vì xếp đè ô lên nhau phá hủy hoàn toàn cấu trúc dữ liệu và khả năng đọc hiểu báo cáo.",
            "Sai. Vì tách ra 3 tệp độc lập có mật khẩu làm mất hoàn toàn tính liên kết đối soát đa chiều của bài thực hành.",
            "Sai. Vì xóa số liệu vẽ tranh biếm họa đi ngược lại hoàn toàn chuẩn mực phân tích dữ liệu kinh doanh."
        ]
    ),
    (
        6,
        "Để tự động hóa việc phân bổ ngân sách tiếp thị hàng tuần cho 5 kênh quảng cáo của MWG dựa trên hiệu quả thực tế, bạn đề xuất thuật toán phân bổ động nào?",
        [
            "Tự động tăng tỷ trọng ngân sách cho các kênh có ROAS cao hơn ngưỡng kỳ vọng và CAC thấp hơn định mức; đồng thời siết giảm ngân sách ở các kênh có ROAS sụt giảm",
            "Mỗi tuần chia đều một trăm triệu đồng ngân sách thành 5 phần bằng nhau đúng hai mươi triệu cho cả 5 kênh bất kể kênh đó bán được hàng hay không",
            "Dồn toàn bộ một trăm phần trăm ngân sách tiếp thị vào kênh nào có giao diện ứng dụng bắt mắt và nhiều màu sắc rực rỡ nhất",
            "Tạm dừng toàn bộ các hoạt động quảng cáo và chuyển toàn bộ ngân sách sang gửi tiết kiệm ngân hàng lấy tiền lãi suất hàng tháng"
        ],
        [
            "Đúng. Vì thuật toán phân bổ ngân sách động (Dynamic Budget Reallocation) dựa trên ngưỡng hiệu quả cận biên (Marginal ROAS & Target CAC) giúp tối đa hóa tổng doanh thu và lợi nhuận trên từng đồng vốn tiếp thị giải ngân.",
            "Sai. Vì chia đều cào bằng tiếp tục nuôi dưỡng các kênh lãng phí kém hiệu quả và bỏ đói các kênh sinh lời tốt.",
            "Sai. Vì giao diện màu sắc không phản ánh hiệu quả chuyển đổi đơn hàng và doanh thu.",
            "Sai. Vì dừng toàn bộ tiếp thị sẽ làm đứt gãy dòng khách hàng mới và làm sụt giảm nghiêm trọng doanh số bán lẻ."
        ]
    ),
    (
        6,
        "Khi bảng dữ liệu thực hành MWG được cập nhật thêm các dòng mới hàng ngày, công thức mảng nào trên Google Sheets giúp tự động tính toán Doanh thu thuần cho toàn bộ cột mà không cần kéo chuột?",
        [
            "Sử dụng công thức =ARRAYFORMULA(IF(ISBLANK(D2:D), \"\", D2:D - E2:E - F2:F)) đặt duy nhất tại ô tiêu đề hoặc dòng đầu tiên của cột",
            "Mỗi ngày phân công một nhân viên trực sẵn để dùng chuột kéo công thức xuống từng dòng mới phát sinh thêm trong bảng tính",
            "Chuyển toàn bộ dữ liệu sang phần mềm máy tính cầm tay bỏ túi để thực hiện lại toàn bộ các phép tính trừ từ đầu đến cuối",
            "Không cần dùng công thức mảng vì phần mềm Google Sheets sẽ tự động suy nghĩ và điền các con số kết quả thay cho con người"
        ],
        [
            "Đúng. Vì `ARRAYFORMULA` kết hợp điều kiện `IF(ISBLANK(...), \"\", ...)` tự động áp dụng công thức cho toàn bộ cột dữ liệu từ dòng 2 đến hết; khi có dòng mới thêm vào, kết quả tự động tính toán tức thì mà không cần thao tác thủ công.",
            "Sai. Vì kéo chuột thủ công hàng ngày rất tốn thời gian và dễ bỏ sót khi dữ liệu tăng nhanh.",
            "Sai. Vì bấm máy tính cầm tay là thao tác thụt lùi, phá vỡ tự động hóa.",
            "Sai. Vì Google Sheets chỉ thực thi các công thức được người dùng thiết lập, không tự suy nghĩ thay con người."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế một Bảng phân tích độ nhạy (What-If Sensitivity Matrix) trên trang tính để dự báo Lợi nhuận thuần của MWG biến động như thế nào khi Giá vốn COGS tăng từ `1% đến 5%`?",
        [
            "Bảng hai chiều: Cột dọc là biến động COGS (1%..5%), Cột ngang là biến động Doanh thu (-5%..+5%), bên trong tính Net Profit",
            "Vẽ một vòng tròn lớn rồi chia thành 5 lát bánh bằng nhau và tô màu xanh đỏ tím vàng để minh họa cho mức tăng của giá vốn",
            "Gõ tay ngẫu nhiên các con số lợi nhuận mà bạn mong muốn đạt được vào các ô trong bảng để tạo sự lạc quan cho ban giám đốc",
            "Khóa tệp bảng tính lại và từ chối phân tích vì nguyên tắc trong kinh doanh là không bao giờ được phép dự báo các tình huống bất lợi"
        ],
        [
            "Đúng. Vì Ma trận phân tích độ nhạy 2 chiều (2-way Sensitivity Table) giúp ban lãnh đạo lượng hóa chính xác rủi ro: nếu giá vốn tăng 2% hoặc doanh thu giảm 3% thì lợi nhuận thuần còn bao nhiêu, từ đó chủ động xây dựng kịch bản ứng phó.",
            "Sai. Vì biểu đồ tròn 5 lát không đo lường được ma trận tương tác giữa giá vốn và doanh thu.",
            "Sai. Vì bịa số liệu lạc quan là hành vi gian lận dữ liệu tài chính nguy hiểm.",
            "Sai. Vì phân tích kịch bản rủi ro (Stress testing / Scenario analysis) là nhiệm vụ trọng tâm của chuyên viên phân tích tài chính."
        ]
    ),
    (
        6,
        "Để chuẩn bị một bộ hồ sơ nộp bài thực hành phân tích chỉ số kinh doanh đạt chuẩn doanh nghiệp (Enterprise Standard), cấu trúc đóng gói các tab trang tính nào là chuẩn mực nhất?",
        [
            "Gồm 4 tab logic: 00_Overview (Mục tiêu) -> 01_Raw_Data (Dữ liệu gốc) -> 02_Clean_Data (Dữ liệu sạch) -> 03_KPI_Analysis (3 Bảng chỉ số)",
            "Chỉ tạo duy nhất một tab tính toán và xóa bỏ hoàn toàn dữ liệu thô ban đầu để giáo viên hoặc người chấm không thể kiểm tra lại số liệu",
            "Tạo 50 tab trang tính khác nhau và không đặt tên cho bất kỳ tab nào để người xem phải tự bấm vào từng tab để khám phá nội dung",
            "Xuất toàn bộ trang tính sang một tệp âm thanh MP3 để người nghe có thể nghe các con số doanh thu qua tai nghe khi đang ngủ"
        ],
        [
            "Đúng. Vì kiến trúc đóng gói 4 tầng chuẩn mực phân định rõ ràng: Giới thiệu/Mục tiêu (`00_Overview`) -> Nguồn dữ liệu (`01_Raw`) -> Dữ liệu đã xử lý (`02_Clean`) -> Lớp phân tích tính toán chỉ số (`03_Analysis`), đáp ứng hoàn hảo tiêu chuẩn kiểm toán và bàn giao.",
            "Sai. Vì xóa dữ liệu gốc làm mất khả năng kiểm chứng nguồn dữ liệu của người chấm.",
            "Sai. Vì tạo 50 tab không tên gây hỗn loạn và thể hiện sự thiếu chuyên nghiệp nghiêm trọng.",
            "Sai. Vì tệp âm thanh MP3 không thể dùng để kiểm toán bảng tính và công thức tài chính."
        ]
    ),
    (
        6,
        "Bạn muốn xây dựng một Chỉ số sức khỏe tổng hợp (Store Health Composite Score) thang điểm 100 để xếp hạng 100 siêu thị Điện máy Xanh. Cách kết hợp trọng số nào là toàn diện nhất?",
        [
            "Tổng điểm = 35% Điểm hoàn thành Doanh thu + 30% Điểm Biên lợi nhuận gộp + 15% Điểm Tăng trưởng MoM + 10% Điểm kiểm soát OPEX + 10% Điểm hài lòng khách hàng CSAT",
            "Tổng điểm = 100% lấy theo chiều cao của cổng chào phía trước mặt tiền của siêu thị bán lẻ mà không cần quan tâm đến kết quả kinh doanh",
            "Tổng điểm = Lấy ngẫu nhiên số may mắn trong ngày của giám đốc chi nhánh cửa hàng làm điểm số sức khỏe của toàn bộ siêu thị đó",
            "Tổng điểm = 100% dựa vào số lượng bóng đèn led chiếu sáng được lắp đặt bên trong không gian trưng bày sản phẩm của cửa hàng"
        ],
        [
            "Đúng. Vì chỉ số tổng hợp (Composite Index) chuẩn mực cân bằng đa chiều: Quy mô (Doanh thu 35%), Khả năng sinh lời (Biên gộp 30%), Động lực tăng trưởng (MoM 15%), Kỷ luật chi phí (OPEX 10%) và Chất lượng phục vụ (CSAT 10%), tránh thiên lệch một phía.",
            "Sai. Vì chiều cao cổng chào là thông số kiến trúc, không phản ánh sức khỏe kinh doanh.",
            "Sai. Vì bốc số may mắn là hành vi phi khoa học, tùy tiện trong quản trị doanh nghiệp.",
            "Sai. Vì số bóng đèn led không đo lường được hiệu quả tài chính và vận hành bán lẻ."
        ]
    ),
    (
        6,
        "Để áp dụng Nguyên lý Pareto (Quy luật 80/20) tìm ra nhóm sản phẩm gánh vác phần lớn lợi nhuận tại MWG, chuỗi bước phân tích nào trên Google Sheets được thực thi chính xác?",
        [
            "Bước 1: Tính Lợi nhuận gộp từng ngành; Bước 2: Sắp xếp giảm dần; Bước 3: Tính % Tỷ trọng trên tổng lãi; Bước 4: Tính % Tích lũy dồn (Cumulative %) để khoanh vùng mốc 80%",
            "Bước 1: Chọn ngẫu nhiên 20 sản phẩm bất kỳ trong bảng; Bước 2: Xóa bỏ hoàn toàn 80 sản phẩm còn lại ra khỏi toàn bộ hệ thống bán hàng",
            "Bước 1: Nhân đôi giá bán của 80% sản phẩm rẻ tiền; Bước 2: Giảm giá 20% cho các sản phẩm đắt tiền để hai bên tự cân bằng số liệu",
            "Bước 1: Đếm xem bảng tính có đủ 100 dòng hay không; Bước 2: Nếu đủ thì kết luận rằng nguyên lý Pareto đã tự động được hoàn thành"
        ],
        [
            "Đúng. Vì quy trình chuẩn dựng đường cong Pareto: Tính giá trị đóng góp -> Sắp xếp giảm dần -> Tính tỷ trọng % đơn vị -> Tính tỷ trọng % tích lũy cộng dồn (Cumulative Percentage) để xác định chính xác nhóm đầu bảng chiếm 80% lợi nhuận.",
            "Sai. Vì chọn ngẫu nhiên và xóa 80 sản phẩm là hiểu sai hoàn toàn bản chất của phân tích Pareto.",
            "Sai. Vì thay đổi giá bán tùy tiện không phải là phương pháp phân tích dữ liệu lịch sử.",
            "Sai. Vì số lượng dòng 100 không quyết định việc dữ liệu có tuân theo quy luật Pareto hay không."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế cơ chế tự động cảnh báo 'Đơn hàng bán lỗ gộp' (Negative Gross Margin Alert) trên Google Sheets để chặn đứng việc áp dụng voucher chiết khấu quá đà?",
        [
            "Thêm cột kiểm tra =IF(Net_Revenue < COGS, \"CẢNH BÁO: BÁN DƯỚI GIÁ VỐN\", \"Hợp lệ\"); kết hợp Conditional Formatting tô đỏ cảnh báo nổi bật các dòng bị lỗ",
            "Mỗi khi khách hàng chuẩn bị thanh toán thì nhân viên thu ngân phải gọi điện thoại trực tiếp cho Tổng Giám đốc để xin phép bán hàng",
            "Tự động xóa bỏ cột Giá vốn hàng bán khỏi bảng tính để không bao giờ có thể so sánh giữa giá bán với giá vốn của sản phẩm nữa",
            "Tự động trừ toàn bộ khoản tiền bị lỗ vào tài khoản cá nhân của khách hàng mua hàng mà không cần sự đồng ý của khách hàng"
        ],
        [
            "Đúng. Vì điều kiện `Net_Revenue < COGS` (Doanh thu thuần thấp hơn giá vốn) phát hiện ngay các đơn hàng bị bán dưới giá vốn do lạm dụng voucher/giảm giá; cảnh báo tức thì giúp quản lý kiểm soát việc thất thoát lợi nhuận.",
            "Sai. Vì gọi điện cho Tổng giám đốc cho mỗi đơn hàng là giải pháp phi thực tế, làm tê liệt vận hành thanh toán.",
            "Sai. Vì xóa cột giá vốn là che giấu thông tin tài chính quan trọng.",
            "Sai. Vì tự ý trừ tiền của khách hàng là hành vi vi phạm pháp luật nghiêm trọng."
        ]
    ),
    (
        6,
        "Để đánh giá và phân loại 10 chiến dịch tiếp thị ở Bảng 2 thành 4 nhóm chiến lược (Ngôi sao, Ngựa thồ, Lãng phí, Tiềm năng), cách thiết lập ma trận 2 trục nào sắc bén nhất?",
        [
            "Trục hoành là ROAS (với ngưỡng trung bình 4,0x) và Trục tung là CAC (với ngưỡng trung bình 250.000 đ) để phân chia chiến dịch vào 4 góc phần tư tương ứng",
            "Trục hoành là số lượng chữ cái có trong tên của chiến dịch và Trục tung là độ tuổi trung bình của nhân viên phụ trách chạy chiến dịch",
            "Trục hoành là màu sắc của biểu tượng logo chiến dịch và Trục tung là số lượng chữ số có trong số tài khoản ngân hàng của công ty",
            "Trục hoành là khoảng cách địa lý từ chi nhánh tới trụ sở chính và Trục tung là số lượng bình luận khen ngợi trên trang cá nhân"
        ],
        [
            "Đúng. Vì ma trận hiệu quả tiếp thị 2 chiều: Trục 1 là Hiệu quả doanh thu trên chi phí (ROAS) và Trục 2 là Chi phí sở hữu khách hàng mới (CAC) giúp phân loại sắc nét: ROAS cao - CAC thấp (Ngôi sao), ROAS thấp - CAC cao (Lãng phí cần cắt giảm ngay).",
            "Sai. Vì số chữ cái trong tên và độ tuổi nhân sự không đo lường được hiệu quả tài chính chiến dịch.",
            "Sai. Vì màu sắc logo và số tài khoản ngân hàng là dữ liệu hình thức, phi học thuật.",
            "Sai. Vì khoảng cách địa lý không quyết định chất lượng chiến dịch quảng cáo trực tuyến."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế công thức tính 'Đường chạy doanh thu chuẩn' (Run-rate Revenue Pacing) để theo dõi xem đến ngày thứ 20 trong tháng có 30 ngày, MWG đang chạy nhanh hay chậm hơn tiến độ?",
        [
            "Doanh thu dự phóng cả tháng = (Doanh thu lũy kế 20 ngày / 20) × 30; so sánh con số dự phóng này với Doanh thu mục tiêu tháng để biết nhanh hay chậm",
            "Lấy doanh thu lũy kế của 20 ngày nhân với số ngày nghỉ lễ trong năm rồi chia cho số lượng nhân viên bán hàng của chi nhánh",
            "Cứ đến ngày thứ 20 thì mặc định coi như toàn bộ mục tiêu của cả tháng đã được hoàn thành một trăm phần trăm mà không cần tính toán",
            "Lấy mục tiêu doanh thu của cả tháng chia cho số 20 rồi nhân với số tuổi của giám đốc chi nhánh cửa hàng kinh doanh"
        ],
        [
            "Đúng. Vì công thức Run-rate Pacing: `Dự phóng cả tháng = (Actual MTD / Số ngày đã qua) × Tổng số ngày trong tháng`; so sánh con số này với Target tháng giúp ban quản lý biết tốc độ chạy hiện tại có về đích kịp hay không để tăng tốc kịp thời.",
            "Sai. Vì nhân với số ngày nghỉ lễ không tạo ra phép tính dự phóng doanh thu theo tiến độ tháng.",
            "Sai. Vì ngày 20 chưa phải cuối tháng, mặc định hoàn thành là tư duy vô căn cứ.",
            "Sai. Vì nhân số tuổi của giám đốc là phép tính phi lý, không có giá trị phân tích dữ liệu."
        ]
    ),
    (
        6,
        "Giao thức kiểm thử chéo (Cross-check Validation Protocol) 3 lớp nào bắt buộc phải thực hiện trước khi xuất bản bản báo cáo thực hành tính toán chỉ số kinh doanh?",
        [
            "Lớp 1: Khớp toán học (Khớp tổng các bảng); Lớp 2: Kiểm tra biên độ logic (Không âm vô lý); Lớp 3: Định dạng chuẩn (Không #DIV/0!)",
            "Lớp 1: In báo cáo ra giấy; Lớp 2: Gấp thành hình chiếc máy bay giấy; Lớp 3: Thả máy bay từ tầng 10 xuống xem máy bay có bay xa hay không",
            "Lớp 1: Thay đổi toàn bộ số liệu thành số 9; Lớp 2: Đổi màu chữ sang màu hồng; Lớp 3: Gửi tệp cho người thân trong gia đình đọc thử",
            "Lớp 1: Xóa bỏ toàn bộ công thức hàm; Lớp 2: Gõ tay lại các con số; Lớp 3: Khóa tệp bằng một mật khẩu dài 50 ký tự đặc biệt"
        ],
        [
            "Đúng. Vì quy trình Quality Gate 3 lớp: Lớp 1 (Toán học & Khớp số đối chiếu giữa các bảng) -> Lớp 2 (Tính logic nghiệp vụ: CVR không quá 100%, doanh thu không âm vô lý) -> Lớp 3 (Thẩm mỹ & Kỹ thuật: xử lý sạch lỗi công thức #DIV/0!, định dạng tiền tệ/tỷ lệ nhất quán).",
            "Sai. Vì gấp máy bay giấy là hành vi đùa cợt, phi học thuật hoàn toàn.",
            "Sai. Vì thay số thành số 9 và đổi màu hồng làm phá hủy tính chuyên nghiệp của báo cáo kinh doanh.",
            "Sai. Vì xóa công thức gõ tay số tĩnh làm phá hủy tính tự động hóa và độ tin cậy của bảng tính."
        ]
    ),
    (
        6,
        "Khi viết phần Nhận định định lượng (Executive Quantitative Insights Summary) ở cuối bài thực hành cho lãnh đạo MWG, công thức cấu trúc 3 câu nào có sức thuyết phục cao nhất?",
        [
            "Đoạn 1: Nêu phát hiện thực tế có số liệu định lượng cụ thể; Đoạn 2: Chỉ rõ nguyên nhân gốc rễ; Đoạn 3: Đưa ra đề xuất hành động rõ ràng",
            "Đoạn 1: Khen ngợi toàn bộ nhân viên công ty; Đoạn 2: Dự đoán tương lai doanh nghiệp rực rỡ; Đoạn 3: Cầu chúc ban lãnh đạo luôn mạnh khỏe",
            "Đoạn 1: Liệt kê lại 120 số điện thoại khách hàng; Đoạn 2: Chép dán lại 50 công thức đã dùng; Đoạn 3: Kết thúc bằng một câu chuyện cười vui vẻ",
            "Đoạn 1: Khẳng định báo cáo này xuất sắc nhất lịch sử; Đoạn 2: Yêu cầu tăng lương cho nhóm làm bài; Đoạn 3: Không cần nêu số liệu cụ thể"
        ],
        [
            "Đúng. Vì cấu trúc tóm tắt chuyên nghiệp (What -> Why -> Next Action): Đoạn 1 nêu dữ kiện/phương sai định lượng rõ ràng -> Đoạn 2 giải thích căn nguyên kinh doanh/vận hành -> Đoạn 3 khuyến nghị giải pháp cụ thể có thời hạn (Actionable Recommendation), giúp lãnh đạo ra quyết định tức thì.",
            "Sai. Vì khen ngợi chung chung và lời chúc không giải quyết được các bài toán quản trị kinh doanh.",
            "Sai. Vì chép số điện thoại và công thức vào phần tóm tắt điều hành làm rác báo cáo và vi phạm bảo mật.",
            "Sai. Vì tự khen và đòi tăng lương mà không có số liệu chứng minh là hành vi thiếu chuyên nghiệp và không có giá trị học thuật."
        ]
    )
]

print(f"Total questions generated for S07: {len(questions)}")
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

# Save to data_s07.py
with open(str(REPO_ROOT / "scripts/by_course/da101/data_s07.py"), "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write('"""\nS07 Exit Quiz Dataset (MWG - Practical Metric Calculations)\n45 scenario-grounded questions with 180 unique options.\n"""\n\n')
    f.write("S07_EXIT_QUESTIONS = " + pprint.pformat(questions, width=120, sort_dicts=False) + "\n")

print("Saved to scripts/by_course/da101/data_s07.py successfully!")

# Build Excel Exit Quiz
p, c = build_exit_quiz(
    "Session 07 - Thực hành tính toán các chỉ số phân tích kinh doanh/Quiz/DA101_S07_Exit_Quiz.xlsx",
    questions,
    counts=(11, 12, 11, 11),
    seed=7079
)
print(f"SUCCESS BUILD S07 EXIT QUIZ: {dict(c)}")

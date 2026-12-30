# -*- coding: utf-8 -*-
"""
build_s04_exit_quiz_45q.py
================================================================================
Xây dựng ngân hàng 45 câu Exit Quiz (Session Quiz) chuẩn LMS K26 (14 cột phẳng
+ sheet 'Huong dan' từ learning_material/resources/Exit quiz template.xlsx)
cho SKL104 - Kỹ năng thuyết trình - Session 04: Hoàn thiện sản phẩm và thực hành
quay video thuyết trình.

Cơ cấu chuẩn:
- 18 câu Vận dụng (difficulty = 10)
- 15 câu Phân tích & chẩn đoán lỗi (difficulty = 11)
- 12 câu Sáng tạo & thiết kế giải pháp tối ưu (difficulty = 6)
- Tất cả 45 câu độc lập, bám sát 100% nội dung L01, L02 & BTTH Session 04,
  tỷ lệ độ dài 4 phương án <= 1.35, 4 giải thích riêng biệt, 0 từ cấm, 0 emoji,
  cột points/difficulty/isCorrect kiểu số nguyên với định dạng Number ('0.00' /
  numFmtId="2") và applyNumberFormat="1" trong xl/styles.xml.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import collections
import copy
import io
import os
import random
import re
import shutil
import sys
import xml.etree.ElementTree as ET
import zipfile
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
TEMPLATE_PATH = os.path.join(ROOT, "learning_material/resources/Exit quiz template.xlsx")
TARGET_PATH = os.path.join(
    ROOT,
    "Học liệu đầu ra/QTKD K25/SKL104 - Kỹ năng thuyết trình/Session 04 - Hoàn thiện sản phẩm và thực hành quay video thuyết trình/Quiz/SKL104_S04_Exit_Quiz.xlsx",
)
BAK_PATH = os.path.join(
    ROOT,
    "backups/output_bak/learning_material/output/pms/QTKD K25/SKL104 - Kỹ năng thuyết trình/Session 04 - Hoàn thiện sản phẩm và thực hành quay video thuyết trình/Quiz/SKL104_S04_Exit_Quiz.xlsx",
)

FORBIDDEN_WORDS = [
    "nhồi nhét", "một cách", "vô cùng", "cực kỳ", "hoàn hảo", "tuyệt đối",
    "chìa khóa vàng", "tối ưu hóa", "tối ưu hoá", "đột phá", "toàn diện", "thần kỳ",
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát", "tàn khốc", "đẫm máu",
    "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát", "đốt tiền",
    "toang", "siêu nhanh", "mới toanh", "trong tích tắc", "mổ xẻ", "giải phẫu",
    "nhức nhối", "rơi rụng", "ép khách", "ép mua", "ảo tưởng",
    "học vẹt", "sống còn", "sinh tử", "tê liệt", "bỏ bê", "thần tốc", "chắp vá",
    "xả kho", "chợ rao vặt", "sao chép nguyên xi", "chăm chăm", "viển vông",
    "bơm thêm tiền", "hóc búa", "vụng về", "tối thượng", "bùng nổ",
]

# Mỗi phần tử: (difficulty, stem, correct_opt, correct_exp, [(wrong_opt, wrong_exp), ...3])
QUESTIONS = [
    # ==========================================================================
    # PHẦN 1: 18 CÂU VẬN DỤNG (difficulty = 10)
    # ==========================================================================
    (
        10,
        "Trước khi bấm máy ghi hình bài thuyết trình cuối kỳ gồm 8 trang chiếu, sinh viên nên áp dụng mẹo nào trong Checklist 6 điểm để phát hiện chính xác lỗi gõ phím và lỗi chính tả?",
        "Đọc ngược từng trang chiếu từ trang cuối về trang đầu hoặc nhờ bạn cùng lớp đọc soát chéo",
        "Đúng. Vì đọc ngược phá vỡ thói quen đọc lướt theo trí nhớ, buộc não bộ tập trung vào từng mặt chữ để bắt lỗi chính tả chính xác hơn.",
        [
            ("Mở chế độ trình chiếu tự động chạy nhanh qua 8 trang để kiểm tra cảm giác thị giác chung", "Sai. Vì lướt nhanh ở chế độ trình chiếu dễ khiến mắt bỏ qua lỗi đánh máy nhỏ trên tiêu đề hoặc nhãn biểu đồ."),
            ("Chỉ rà soát riêng trang bìa và trang kết luận vì phần thân bài đã được viết rất cẩn thận", "Sai. Vì lỗi gõ phím thường xuất hiện rải rác ở nhãn biểu đồ hoặc gạch đầu dòng trong phần thân bài, cần kiểm tra đủ mọi trang."),
            ("Chuyển toàn bộ văn bản trên slide sang chữ in hoa để dễ nhận ra các từ bị sai dấu thanh", "Sai. Vì viết in hoa toàn bộ làm giảm khả năng phân biệt hình dáng chữ và còn gây khó đọc hơn khi trình chiếu."),
        ],
    ),
    (
        10,
        "Để tự kiểm tra tính dễ đọc từ xa của bộ slide trên máy tính cá nhân trước khi quay video, sinh viên nên áp dụng thao tác kiểm chứng nhanh nào?",
        "Đứng lùi cách màn hình máy tính 2 mét hoặc thu nhỏ giao diện slide về mức Zoom 50% để đọc thử",
        "Đúng. Vì đứng lùi 2 mét hoặc thu nhỏ về 50% mô phỏng khoảng nhìn thực tế của người xem, giúp xác định ngay chữ cỡ 20–24pt có đủ rõ hay chưa.",
        [
            ("Phóng to giao diện slide lên mức Zoom 200% rồi soi sát màn hình từng dòng chú thích nhỏ", "Sai. Vì phóng to 200% tạo cảm giác chữ rất lớn trên máy thiết kế nhưng thực tế sẽ quá nhỏ và mờ nhòe khi xuất ra video."),
            ("In toàn bộ các trang chiếu ra giấy khổ A4 rồi đọc ở khoảng cách gần 25 centimet như đọc sách", "Sai. Vì tiêu chuẩn đọc trên giấy in gần mắt khác hẳn tiêu chuẩn nhìn màn hình trình chiếu hoặc khung video."),
            ("Tăng độ sáng màn hình máy tính lên mức tối đa 100% để kiểm tra xem các dòng chữ có sáng rõ không", "Sai. Vì độ sáng màn hình không khắc phục được lỗi cỡ chữ quá nhỏ hoặc mật độ chữ vượt quá 6 dòng trên một trang."),
        ],
    ),
    (
        10,
        "Làm thế nào để sinh viên kiểm tra nhanh tính logic của mạch bài thuyết trình trước khi bước vào giai đoạn diễn tập bấm giờ?",
        "Đọc lướt riêng các dòng tiêu đề hành động từ trang 1 đến trang cuối xem có đủ mạch Bối cảnh – Vấn đề – Giải pháp – Kết quả",
        "Đúng. Vì khi chuỗi tiêu đề hành động tự tạo thành một câu chuyện liền mạch theo 4 chặng, cấu trúc logic của bài nói đã đạt chuẩn.",
        [
            ("Đếm tổng số trang chiếu để bảo đảm mỗi phần Mở đầu, Thân bài và Kết bài có số lượng trang bằng nhau", "Sai. Vì tỷ trọng chuẩn là 20% – 60% – 20%, phần Thân bài luôn cần nhiều trang và thời lượng hơn hai phần còn lại."),
            ("Kiểm tra xem tất cả các trang chiếu đã có số lượng biểu đồ và hình minh họa giống hệt nhau chưa", "Sai. Vì số lượng hình ảnh đồng đều không chứng minh được các luận điểm đang liên kết chặt chẽ theo trình tự logic."),
            ("So sánh thứ tự các trang chiếu với mục lục của bản báo cáo Word xem có giữ nguyên từng đề mục nhỏ không", "Sai. Vì slide cần đi theo mạch dẫn dắt thuyết phục người nghe chứ không chép nguyên cấu trúc liệt kê của báo cáo đọc."),
        ],
    ),
    (
        10,
        "Khi quay video thuyết trình có lồng khung hình webcam diễn giả ở góc màn hình, hạng mục Khoảng trắng thở và Lề an toàn trong Checklist 6 điểm yêu cầu bố trí slide như thế nào?",
        "Giữ tối thiểu 30% diện tích trống và tránh đặt chữ hay số liệu sát mép dưới hoặc góc phải bên dưới",
        "Đúng. Vì góc phải bên dưới là vị trí phổ biến đặt khung webcam người nói, nên chừa lề an toàn và 30% khoảng trắng giúp không bị che nội dung.",
        [
            ("Đặt toàn bộ tiêu đề và số liệu quan trọng dồn sát về góc phải bên dưới để tạo điểm tựa cho khung hình", "Sai. Vì dồn thông tin về góc phải bên dưới sẽ khiến khung webcam che khuất trực tiếp các dữ liệu trọng tâm."),
            ("Lấp kín ít nhất 90% diện tích trang chiếu bằng chữ và biểu đồ để tận dụng hết khung hình ngang 16:9", "Sai. Vì không chừa tối thiểu 30% khoảng trắng sẽ làm trang chiếu chật chội, rối mắt và giảm khả năng tiếp thu."),
            ("Chỉ chừa khoảng trắng ở trang bìa đầu tiên còn các trang phân tích số liệu thì tận dụng sát bốn mép viền", "Sai. Vì khung webcam hiển thị xuyên suốt nhiều trang trong video, nên mọi trang chiếu đều cần giữ lề an toàn."),
        ],
    ),
    (
        10,
        "Trong lúc rà soát độ tương phản màu sắc cho slide chuẩn bị quay video, sinh viên phát hiện trang chiếu số 5 dùng chữ màu vàng chanh trên nền trắng. Cách xử lý chuẩn mực nhất là gì?",
        "Đổi chữ sang màu tối tương phản mạnh như xanh navy đậm và tuân thủ tỷ lệ phối màu 60 – 30 – 10",
        "Đúng. Vì chữ tối trên nền sáng giúp hình ảnh rõ nét khi nén video, còn tỷ lệ 60 – 30 – 10 giữ sự hài hòa và làm nổi bật điểm nhấn.",
        [
            ("Giữ nguyên chữ màu vàng chanh nhưng tăng độ dày viền chữ màu đen thật đậm xung quanh từng ký tự", "Sai. Vì viền chữ dày trên màu nhạt khiến nét chữ bị lem và rối mắt khi hiển thị ở độ phân giải video."),
            ("Đổi màu nền trắng sang nền xanh lá nhạt để tạo sự tương đồng dịu mắt với dòng chữ vàng chanh", "Sai. Vì hai màu cùng tông sáng đặt cạnh nhau làm độ tương phản giảm thấp hơn nữa và gây chói mờ chữ."),
            ("Chuyển toàn bộ trang chiếu sang 5 màu chữ sặc sỡ khác nhau để bù lại phần chữ màu vàng bị nhạt", "Sai. Vì dùng quá nhiều màu sặc sỡ phá vỡ quy tắc phối màu 60 – 30 – 10 và làm phân tán sự chú ý của người xem."),
        ],
    ),
    (
        10,
        "Một sinh viên chuẩn bị bài thuyết trình dài đúng 4 phút (240 giây) với tốc độ nói chuẩn khoảng 130 từ/phút. Độ dài kịch bản lời nói phù hợp nhất nằm trong khoảng nào?",
        "Khoảng 500 đến 550 từ, kết hợp đọc thành tiếng và bấm giờ điện thoại để tinh chỉnh nhịp độ",
        "Đúng. Vì với tốc độ nói chuẩn 130–150 từ/phút, bài 4 phút tương ứng khoảng 500–550 từ để người nói đủ nhịp ngắt nghỉ và nhấn giọng.",
        [
            ("Khoảng 1.000 đến 1.200 từ để bảo đảm đầy đủ mọi số liệu và câu dẫn giải thích chi tiết nhất", "Sai. Vì 1.000–1.200 từ cho 4 phút đòi hỏi tốc độ 250–300 từ/phút, khiến diễn giả nói liến thoắng và khó nghe."),
            ("Khoảng 180 đến 220 từ để người thuyết trình có thể nói thật chậm và kéo dài thời gian nghỉ giữa câu", "Sai. Vì chỉ khoảng 200 từ cho 4 phút sẽ tạo ra nhiều khoảng lặng trống trải và thiếu hụt thông tin cốt lõi."),
            ("Khoảng 800 đến 900 từ rồi cố gắng đọc nhanh liên tục không ngắt nghỉ để kịp kết thúc đúng 4 phút", "Sai. Vì đọc nhanh không ngắt nghỉ làm mất ngữ điệu tự nhiên và khiến khán giả không kịp tiếp nhận luận điểm."),
        ],
    ),
    (
        10,
        "Khi lập kế hoạch phân bổ thời gian cho bài thuyết trình tiêu chuẩn dài 4 phút (240 giây) theo tỷ lệ 20% – 60% – 20%, khung thời lượng khuyến nghị cho từng phần là bao nhiêu?",
        "Mở đầu 35–45 giây (Slide 1–2), Thân bài 150–160 giây (Slide 3–6) và Kết bài 35–45 giây (Slide 7–8)",
        "Đúng. Vì cấu trúc 15–20% Mở đầu, 60–70% Thân bài và 15–20% Kết bài giúp dẫn nhập gọn, đào sâu luận điểm và chốt CTA rõ ràng.",
        [
            ("Mở đầu 90 giây (Slide 1–3), Thân bài 90 giây (Slide 4–6) và Kết bài 60 giây (Slide 7–8) cho cân đối", "Sai. Vì dành 90 giây cho Mở đầu chiếm gần 40% bài nói, làm phần Thân bài bị nén ngắn và thiếu chiều sâu minh chứng."),
            ("Mở đầu 15 giây (Slide 1), Thân bài 210 giây (Slide 2–7) và Kết bài 15 giây (Slide 8) để dồn nội dung", "Sai. Vì Mở đầu và Kết bài chỉ 15 giây quá gấp gáp, không đủ triển khai Hook, cầu nối, tóm tắt và lời kêu gọi hành động."),
            ("Mở đầu 60 giây (Slide 1–2), Thân bài 120 giây (Slide 3–5) và Kết bài 60 giây (Slide 6–8) theo tỷ lệ 25–50–25", "Sai. Vì tỷ lệ này làm phần Mở đầu và Kết bài dài hơn chuẩn 15–20%, giảm không gian phân tích 2–3 luận điểm chính."),
        ],
    ),
    (
        10,
        "Cách trình bày kịch bản phân cảnh thuyết trình nào giúp sinh viên giữ giọng nói tự nhiên, linh hoạt và khớp nhịp chuyển trang chiếu khi ghi hình?",
        "In đậm các từ khóa trọng tâm, ghi chú điểm nhấn giọng và đánh dấu vị trí [Bấm chuyển Slide X]",
        "Đúng. Vì dùng từ khóa in đậm kèm mốc chuyển slide giúp diễn giả làm chủ mạch ý, nói tự nhiên bằng ngôn ngữ giao tiếp mà không bị lệ thuộc câu chữ.",
        [
            ("Viết thành đoạn văn viết học thuật dài liền mạch rồi học thuộc lòng từng chữ để đọc lại không sai từ nào", "Sai. Vì học thuộc lòng văn viết dài dễ khiến giọng nói đều đều vô hồn và dễ bị khựng nếu lỡ quên một câu."),
            ("Chép nguyên toàn bộ lời thoại vào các ô chữ trên trang chiếu để vừa chiếu slide vừa nhìn màn hình đọc", "Sai. Vì đưa nguyên văn lời thoại lên slide tạo ra trang chiếu dày chữ và gây xung đột giữa đọc và nghe."),
            ("Chỉ ghi nhớ duy nhất tiêu đề bài thuyết trình trong đầu, không cần chuẩn bị dàn ý hay mốc chuyển slide", "Sai. Vì thiếu kịch bản từ khóa và mốc thời gian dễ dẫn đến nói lan man, quá giờ hoặc bấm slide lệch nhịp."),
        ],
    ),
    (
        10,
        "Trong bảng đối chiếu Chuẩn đầu ra (CLO) và Rubric học phần SKL104, hai tiêu chí nào chiếm tỷ trọng điểm lớn nhất (mỗi tiêu chí 25%, tổng cộng 50% tổng điểm)?",
        "CLO 1 về thiết kế slide, trực quan hóa thông tin và CLO 2 về cấu trúc logic 3 phần có Hook và CTA",
        "Đúng. Vì theo bảng Rubric SKL104, CLO 1 (25%) và CLO 2 (25%) là hai trụ cột có trọng số cao nhất, tiếp theo là CLO 3 (20%), CLO 4 (15%) và CLO 5 (15%).",
        [
            ("CLO 4 về kỹ thuật giọng nói, ngôn ngữ cơ thể và CLO 5 về quay video rõ nét, đăng tải hợp lệ lên YouTube", "Sai. Vì CLO 4 và CLO 5 mỗi tiêu chí chiếm 15% trọng số (tổng 30%), thấp hơn hai tiêu chí nền tảng là CLO 1 và CLO 2."),
            ("CLO 3 về vận dụng công thức thuyết trình PREP và CLO 4 về quản lý thời gian thuyết trình đúng quy định", "Sai. Vì CLO 3 chiếm 20% và CLO 4 chiếm 15% (tổng 35%), chưa phải cặp tiêu chí chiếm 50% trọng số cao nhất."),
            ("CLO 1 về thiết kế slide trực quan và CLO 5 về hoàn thiện sản phẩm video đăng tải công khai trên YouTube", "Sai. Vì CLO 1 chiếm 25% nhưng CLO 5 chỉ chiếm 15% (tổng 40%), còn CLO 2 mới là tiêu chí cùng đạt mức 25%."),
        ],
    ),
    (
        10,
        "Khi thiết lập trường quay tại nhà bằng điện thoại hoặc laptop, sinh viên nên bố trí nguồn sáng chính (đèn bàn học hoặc cửa sổ) ở vị trí nào để khuôn mặt sáng rõ?",
        "Đặt nguồn sáng ở phía trước mặt người nói, chiếu thẳng hoặc chếch góc 45 độ hướng về khuôn mặt",
        "Đúng. Vì nguồn sáng đặt phía trước mặt hoặc chếch 45 độ giúp ánh sáng phủ đều khuôn mặt, tạo hình ảnh sắc nét và tránh hiện tượng ngược sáng.",
        [
            ("Ngồi quay lưng trực tiếp vào cửa sổ có ánh nắng mạnh để tận dụng ánh sáng tự nhiên chiếu từ phía sau", "Sai. Vì nguồn sáng mạnh phía sau lưng chiếu thẳng vào ống kính sẽ gây ngược sáng, khiến khuôn mặt tối sầm."),
            ("Chỉ bật một bóng đèn trần chiếu thẳng đứng từ trên đỉnh đầu xuống để làm nổi bật đường nét gương mặt", "Sai. Vì đèn chiếu thẳng từ đỉnh đầu tạo bóng tối đậm dưới hốc mắt và mũi, làm gương mặt kém sắc nét."),
            ("Đặt đèn bàn sát ngay dưới cằm hắt ngược lên trên trần nhà để tạo hiệu ứng ánh sáng nổi bật trong phòng tối", "Sai. Vì ánh sáng hắt ngược từ dưới cằm tạo bóng đổ kỳ lạ trên khuôn mặt, làm giảm tính chuyên nghiệp của video."),
        ],
    ),
    (
        10,
        "Để thu được giọng nói ấm, rõ ràng và hạn chế tiếng vang khi quay video thuyết trình tại phòng học hoặc phòng trọ, sinh viên nên áp dụng cách thiết lập âm thanh nào?",
        "Đóng kín cửa, tắt quạt máy gây tiếng gió và dùng micro cài áo hoặc tai nghe có micro cách miệng 10–15cm",
        "Đúng. Vì triệt tiêu tiếng ồn nguồn quạt và đưa micro lại gần miệng 10–15cm giúp thu giọng nói trong trẻo, giảm rõ rệt tiếng vang phòng.",
        [
            ("Đặt laptop cách người nói 1,5 mét để lấy khung hình rộng và thu âm trực tiếp bằng micro mặc định của máy", "Sai. Vì micro mặc định ở khoảng cách xa sẽ thu lẫn nhiều tiếng vang phòng và tạp âm môi trường xung quanh."),
            ("Mở to cửa sổ cho thoáng phòng, bật quạt ở tốc độ trung bình và nói thật to để giọng nói át tiếng ồn", "Sai. Vì tiếng gió quạt và tạp âm ngoài đường sẽ lọt trực tiếp vào bản thu, gây rè và làm người nghe mệt mỏi."),
            ("Đặt micro sát chạm hẳn vào môi khi nói để tăng mức âm lượng thu vào mà không cần tắt các thiết bị xung quanh", "Sai. Vì đặt micro quá sát môi gây hiện tượng bụp hơi ở các âm bật và vẫn không chặn được tiếng ồn nền từ quạt."),
        ],
    ),
    (
        10,
        "Khi quay video thuyết trình cá nhân bằng điện thoại thông minh để ghép trình chiếu cùng bộ slide ngang, tỷ lệ khung hình và độ phân giải chuẩn cần thiết lập là gì?",
        "Đặt điện thoại nằm ngang theo tỷ lệ 16:9, độ phân giải tối thiểu Full HD 1080p và cố định trên giá đỡ",
        "Đúng. Vì khung hình ngang 16:9 ở độ phân giải 1080p đồng bộ với tỷ lệ màn hình YouTube và slide ngang, giữ chữ và biểu đồ sắc nét.",
        [
            ("Đặt điện thoại dựng đứng theo tỷ lệ 9:16 giống video ngắn mạng xã hội để người xem dễ xem trên điện thoại", "Sai. Vì khung dọc 9:16 khi ghép với slide ngang và đăng lên YouTube sẽ tạo hai viền đen lớn hai bên và làm nhỏ chữ."),
            ("Quay ở độ phân giải thấp 480p để dung lượng tệp video thật nhẹ và rút ngắn thời gian tải lên YouTube", "Sai. Vì độ phân giải 480p khiến các con số, nhãn biểu đồ và văn bản trên trang chiếu bị mờ nhòe, khó đọc."),
            ("Cầm điện thoại bằng một tay ở tư thế nằm ngang trong suốt 5 phút để linh hoạt điều chỉnh góc quay theo ý muốn", "Sai. Vì cầm tay suốt nhiều phút gây rung lắc hình ảnh và làm người nói mất một tay để thực hiện cử chỉ giao tiếp."),
        ],
    ),
    (
        10,
        "Trong thực hành thiết lập góc quay chuẩn tại lớp, sinh viên cần căn chỉnh vị trí ống kính camera và bố cục khung hình theo quy chuẩn nào?",
        "Kê camera cao ngang tầm mắt và áp dụng quy tắc 1/3 sao cho đầu và mắt nằm ở vùng 1/3 phía trên khung hình",
        "Đúng. Vì ống kính ngang tầm mắt tạo cảm giác giao tiếp ngang hàng tự nhiên, còn quy tắc 1/3 giúp bố cục cân đối và chuyên nghiệp.",
        [
            ("Đặt laptop trực tiếp trên mặt bàn thấp và nghiêng màn hình ngửa lên để camera nhìn từ dưới cằm lên", "Sai. Vì góc máy thấp hất từ dưới cằm lên làm biến dạng tỷ lệ gương mặt và tạo cảm giác thiếu tự nhiên cho người xem."),
            ("Đặt đầu và mắt nằm sát đáy dưới cùng của khung hình để chừa thật nhiều khoảng trống phía trên đỉnh đầu", "Sai. Vì khoảng trống thừa phía trên đỉnh đầu quá lớn làm mất cân đối bố cục và cắt mất phần cử chỉ tay của diễn giả."),
            ("Kê camera cao hơn đỉnh đầu 40 centimet nhìn chéo xuống bàn để bao quát được cả sổ tay và bàn phím máy tính", "Sai. Vì góc máy chúc từ trên cao xuống khiến người nói phải ngước mắt lên, làm giảm sự tự tin và kết nối thị giác."),
        ],
    ),
    (
        10,
        "Khi ghi hình bài thuyết trình cá nhân, khung hình tiêu chuẩn từ ngang thắt lưng (hoặc ngang ngực) trở lên mang lại lợi ích trực tiếp nào cho người thuyết trình?",
        "Giúp hội đồng quan sát rõ cả biểu cảm gương mặt lẫn cử chỉ mở của hai bàn tay trong hộp cử chỉ",
        "Đúng. Vì khung hình từ ngang thắt lưng trở lên chừa khoảng trống nhỏ trên đỉnh đầu cho phép thể hiện trọn vẹn nét mặt và ngôn ngữ cơ thể.",
        [
            ("Giúp che khuất toàn bộ phần phông nền phía sau để sinh viên không cần dọn dẹp không gian phòng quay", "Sai. Vì khung hình trung cảnh vẫn hiển thị rõ phông nền phía sau, nên phòng quay vẫn cần gọn gàng và sáng sủa."),
            ("Giúp phóng đại sát gương mặt để hội đồng chỉ tập trung quan sát khẩu hình miệng mà bỏ qua tư thế vai", "Sai. Vì lấy quá cận chỉ thấy khuôn mặt sẽ làm mất hoàn toàn phần cử chỉ bàn tay và dáng đứng tự tin."),
            ("Giúp người nói có thể đặt tài liệu giấy trên đùi và cúi xuống đọc mà ống kính camera không thu được", "Sai. Vì khi cúi xuống đọc giấy trên đùi, hướng ánh mắt bị lệch khỏi ống kính sẽ lộ rất rõ trước camera."),
        ],
    ),
    (
        10,
        "Trước khi bấm máy quay toàn bộ bài thuyết trình chính thức dài 4–5 phút, bước quay thử 20–30 giây (Test Shot) cần được thực hiện như thế nào cho đúng quy trình?",
        "Quay thử đoạn Mở đầu kèm thao tác chuyển từ Slide 1 sang Slide 2 rồi cắm tai nghe xem lại đủ 4 hạng mục",
        "Đúng. Vì quay thử 20–30 giây có kèm chuyển slide và nghe lại bằng tai nghe giúp kiểm chứng thực tế âm thanh, ánh mắt, vị trí webcam và độ nét chữ.",
        [
            ("Chỉ đứng trước gương tập nói thầm trong 30 giây rồi bấm quay chính thức luôn mà không cần ghi hình thử", "Sai. Vì tập trước gương không kiểm tra được lỗi kỹ thuật thực tế của micro, ánh sáng camera hay khung webcam che slide."),
            ("Quay thử 5 giây không bật tiếng và không bật slide, chỉ xem gương mặt có nằm giữa màn hình hay không", "Sai. Vì không thử thu âm và không chiếu slide sẽ bỏ lọt lỗi tiếng quạt rè, âm lượng nhỏ hoặc chữ bị mờ."),
            ("Quay luôn một mạch trọn vẹn 5 phút từ đầu đến cuối rồi mới mở loa ngoài kiểm tra lại một lần duy nhất", "Sai. Vì nếu phát hiện mất tiếng hoặc ngược sáng sau 5 phút quay sẽ gây tốn thời gian và mất năng lượng phải quay lại toàn bộ."),
        ],
    ),
    (
        10,
        "Sau khi chọn được lượt quay tốt nhất, sinh viên nên thực hiện các thao tác biên tập video ở mức cần thiết nào trước khi đăng tải lên YouTube?",
        "Cắt bỏ 2–3 giây thao tác bấm máy ở đầu và cuối, cân chỉnh âm lượng đồng đều và xuất tệp MP4 chuẩn 1080p",
        "Đúng. Vì cắt gọn phần thừa đầu cuối, chuẩn hóa âm lượng và xuất tệp MP4 1080p giúp video mở đầu dứt khoát, dễ nghe và giữ nét chữ trên slide.",
        [
            ("Chèn thêm nhạc nền sôi động âm lượng lớn xuyên suốt 5 phút và gắn nhiều hiệu ứng chuyển cảnh lấp lánh", "Sai. Vì nhạc nền lớn và hiệu ứng rườm rà làm át giọng nói chính và gây phân tâm khỏi nội dung thuyết trình."),
            ("Giữ nguyên 10 giây chỉnh ghế và bấm nút quay ở đầu video để chứng minh bài nói không hề qua chỉnh sửa", "Sai. Vì để thừa động tác rướn tay bấm tắt máy tạo cảm giác thiếu chỉn chu ở phần mở đầu và kết thúc sản phẩm."),
            ("Xuất tệp video dưới định dạng độ phân giải 360p để rút ngắn thời gian xử lý trên phần mềm biên tập", "Sai. Vì xuất ở 360p làm vỡ nét toàn bộ biểu đồ và văn bản trên slide, không đạt yêu cầu hiển thị rõ nét."),
        ],
    ),
    (
        10,
        "Khi tải video bài thi cuối kỳ SKL104 lên YouTube Studio, sinh viên cần thiết lập tiêu đề và chế độ hiển thị (Visibility) như thế nào để đúng quy chuẩn học phần?",
        "Đặt tiêu đề theo cú pháp [SKL104] - [Mã SV] - [Họ và tên] - [Tên chủ đề] và chọn Công khai (Public) hoặc Không công khai (Unlisted)",
        "Đúng. Vì tiêu đề chuẩn giúp định danh nhanh bài nộp, còn chế độ Public (khuyến nghị CLO 5) hoặc Unlisted bảo đảm giảng viên mở xem được ngay.",
        [
            ("Đặt tiêu đề ngắn gọn là 'Bai thuyet trinh cuoi ky' và chọn chế độ Riêng tư (Private) để tránh người lạ xem", "Sai. Vì tiêu đề thiếu thông tin định danh sinh viên và chế độ Private sẽ chặn quyền truy cập của giảng viên khi chấm bài."),
            ("Đặt tiêu đề đúng cú pháp học phần nhưng chọn chế độ Lên lịch (Schedule) vào tuần sau khi đã qua hạn nộp", "Sai. Vì video ở trạng thái chờ lên lịch chưa hiển thị với người xem vào thời điểm giảng viên mở link chấm điểm."),
            ("Để nguyên tên tệp mặc định 'VID_20261015.mp4' làm tiêu đề và chỉ lưu ở dạng Bản nháp (Draft) trên YouTube Studio", "Sai. Vì video ở dạng Bản nháp chưa được xuất bản nên không có đường dẫn công khai hợp lệ để nộp lên LMS."),
        ],
    ),
    (
        10,
        "Sau khi xuất bản video lên YouTube, bước kiểm định bắt buộc cuối cùng sinh viên phải làm trước khi dán đường dẫn vào bài nộp trên hệ thống LMS là gì?",
        "Lấy đường dẫn từ nút Chia sẻ (Share) và dán vào Cửa sổ Ẩn danh (Ctrl + Shift + N hoặc Cmd + Shift + N) để kiểm tra phát video",
        "Đúng. Vì Cửa sổ Ẩn danh không lưu phiên đăng nhập chủ kênh, giúp mô phỏng chính xác góc nhìn của giảng viên khi mở đường dẫn chấm bài.",
        [
            ("Sao chép trực tiếp đường dẫn trên thanh địa chỉ của trang quản trị YouTube Studio rồi dán ngay vào ô nộp bài", "Sai. Vì đường dẫn dạng studio.youtube.com/video/.../edit chỉ chủ kênh mới mở được, giảng viên sẽ không xem được bài."),
            ("Nhấn phát lại video ngay trong giao diện quản trị YouTube Studio khi đang đăng nhập tài khoản cá nhân", "Sai. Vì chủ kênh luôn xem được video của chính mình kể cả khi video đang bị khóa ở chế độ Riêng tư (Private)."),
            ("Chụp ảnh màn hình thông báo 'Đã tải lên 100%' trên YouTube Studio để nộp thay cho việc kiểm tra đường dẫn", "Sai. Vì thông báo tải lên thành công không bảo đảm video đã chọn đúng chế độ hiển thị hay đường dẫn đã hoạt động."),
        ],
    ),

    # ==========================================================================
    # PHẦN 2: 15 CÂU PHÂN TÍCH (difficulty = 11)
    # ==========================================================================
    (
        11,
        "Bạn Minh tự rà soát bộ slide 8 trang của mình hai lần liên tiếp theo thứ tự từ trang 1 đến trang 8 nhưng khi chiếu thử vẫn để sót lỗi gõ phím 'Quy trình đặt nịch' ngay trên tiêu đề lớn trang 3. Nguyên nhân nhận thức phổ biến nhất của lỗi này là gì?",
        "Người soạn đã quá quen nội dung nên mắt có xu hướng đọc lướt theo trí nhớ và tự điền đúng chữ thay vì soi từng ký tự",
        "Đúng. Vì khi đọc xuôi theo mạch quen thuộc, não bộ tự động dự đoán từ đúng dựa trên ngữ cảnh, do đó cần đọc ngược từ trang cuối về đầu hoặc soát chéo.",
        [
            ("Phông chữ không chân cỡ 36pt trên tiêu đề quá lớn khiến mắt không thể nhận diện sự khác biệt giữa chữ 'l' và chữ 'n'", "Sai. Vì chữ cỡ 36pt rất dễ nhìn rõ nét; nguyên nhân nằm ở thói quen đọc lướt theo trí nhớ chứ không phải do kích thước chữ."),
            ("Phần mềm PowerPoint không hỗ trợ hiển thị tiếng Việt có dấu ở vùng tiêu đề nên tự động biến đổi ký tự khi lưu", "Sai. Vì phần mềm trình chiếu hỗ trợ đầy đủ Unicode tiếng Việt; lỗi 'đặt nịch' là lỗi đánh máy phát sinh trong quá trình gõ."),
            ("Bộ slide có số lượng 8 trang là quá dài đối với một bài thuyết trình nên người soạn bị suy giảm thị lực khi đọc đến trang 3", "Sai. Vì 8 trang là số lượng khuyến nghị chuẩn cho bài 4 phút và trang 3 nằm ngay phần đầu, lỗi xuất phát từ cách đọc soát thiếu kỹ thuật."),
        ],
    ),
    (
        11,
        "Khi xem lại bản ghi hình thử của một nhóm sinh viên, giảng viên ghi nhận hai lỗi: slide 4 hiển thị biểu đồ 'Giảm 65% thời gian chờ' nhưng lời nói lại đọc 'giảm khoảng 50%', đồng thời miệng đã chuyển sang nói giải pháp nhưng màn hình vẫn giữ nguyên slide bối cảnh. Hai lỗi này vi phạm trực tiếp nguyên tắc rà soát nào?",
        "Vi phạm sự chính xác của dữ liệu và sự ăn khớp đồng bộ giữa thông điệp, lời nói và hình ảnh hiển thị",
        "Đúng. Vì số liệu phát âm phải khớp 100% với số liệu trên slide và thời điểm chuyển slide phải đồng bộ chặt chẽ với mạch lời nói của diễn giả.",
        [
            ("Vi phạm quy chuẩn về hướng ánh sáng chiếu góc 45 độ và quy tắc lấy khung hình ngang 16:9 khi quay", "Sai. Vì hai lỗi trên liên quan đến nội dung số liệu và nhịp bấm chuyển slide, không thuộc nhóm thiết lập ánh sáng hay khung hình."),
            ("Vi phạm giới hạn tối đa hai phông chữ không chân và tỷ lệ khoảng trắng thở tối thiểu 30% trên trang chiếu", "Sai. Vì đây là lỗi sai lệch dữ liệu và lệch nhịp lời – hình, không phải lỗi thẩm mỹ về phông chữ hay mật độ khoảng trắng."),
            ("Vi phạm quy định đặt tiêu đề video trên YouTube Studio và lỗi chọn sai chế độ hiển thị Riêng tư", "Sai. Vì sự cố xảy ra ngay trong quá trình trình bày nội dung khi quay thử, chưa liên quan đến bước xuất bản YouTube."),
        ],
    ),
    (
        11,
        "Bấm giờ diễn tập cho bài thuyết trình quy định 4 phút (240 giây), bạn Linh ghi nhận kết quả: Mở đầu mất 135 giây (2 phút 15 giây), Thân bài mất 90 giây và Kết bài chỉ còn 15 giây nên phải bỏ qua lời kêu gọi hành động (CTA). Đối chiếu với chuẩn phân bổ thời lượng, sai lệch cốt lõi của bài nói là gì?",
        "Phần Mở đầu chiếm tới 56% thời lượng (vượt xa chuẩn 15–20%), làm thu hẹp Thân bài xuống 37,5% và cắt cụt phần Kết bài",
        "Đúng. Vì chuẩn 20%–60%–20% yêu cầu Mở đầu chỉ 35–45 giây để dành 150–160 giây cho Thân bài và 35–45 giây chốt thông điệp cùng CTA.",
        [
            ("Tổng thời lượng 240 giây đang bị ngắn hơn quy định nên cần kéo dài bài nói lên 6 phút để có thêm thời gian cho CTA", "Sai. Vì 4 phút nằm gọn trong khung chuẩn 3–5 phút; vấn đề không nằm ở tổng thời lượng mà ở cơ cấu phân bổ giữa 3 phần bị lệch."),
            ("Phần Kết bài 15 giây đã đạt chuẩn tối giản, chỉ cần tăng phần Thân bài thêm 15 giây bằng cách nói nhanh hơn", "Sai. Vì Kết bài chuẩn cần 35–45 giây để tóm tắt ý chính, cô đọng thông điệp và nêu CTA rõ ràng, còn nói nhanh sẽ giảm chất lượng truyền đạt."),
            ("Phần Mở đầu 135 giây là hợp lý để tạo ấn tượng ban đầu, chỉ cần lược bỏ một luận điểm trong Thân bài là đủ", "Sai. Vì Mở đầu dài hơn một nửa bài nói sẽ khiến khán giả mất kiên nhẫn và làm suy yếu phần chứng minh giải pháp ở Thân bài."),
        ],
    ),
    (
        11,
        "Bạn Tuấn viết kịch bản toàn văn dài 1.150 từ cho bài thuyết trình yêu cầu thời lượng 4 phút. Khi bấm máy quay, Tuấn phải đọc liên tục không kịp lấy hơi và kết thúc ở phút thứ 5 giây 20. Phân tích định lượng nào giải thích chính xác nguyên nhân tình trạng này?",
        "Với tốc độ chuẩn 130–150 từ/phút, kịch bản 1.150 từ cần khoảng 7,5–9 phút nên chắc chắn vượt giờ hoặc phải nói liến thoắng",
        "Đúng. Vì bài 4 phút chỉ tương ứng khoảng 500–550 từ; viết gấp đôi dung lượng chuẩn khiến diễn giả vừa vượt khung giờ vừa mất nhịp ngắt nghỉ.",
        [
            ("Tốc độ đọc của Tuấn quá chậm so với tiêu chuẩn 300 từ/phút nên mới không kịp hoàn thành 1.150 từ trong 4 phút", "Sai. Vì tốc độ thuyết trình chuẩn là 130–150 từ/phút, tốc độ 300 từ/phút vượt quá khả năng tiếp nhận tự nhiên của người nghe."),
            ("Số lượng slide của Tuấn quá ít nên không đủ thời gian nghỉ giữa các trang chiếu để hoàn tất kịch bản 1.150 từ", "Sai. Vì thêm số lượng slide không làm giảm tổng số từ cần phát âm; gốc rễ là độ dài văn bản kịch bản vượt quá giới hạn thời gian."),
            ("Tuấn chưa sử dụng máy nhắc chữ Teleprompter tốc độ cao để hỗ trợ đọc hết 1.150 từ trong đúng 240 giây", "Sai. Vì dùng máy nhắc chữ chạy nhanh để ép 1.150 từ vào 4 phút vẫn gây nói quá nhanh, thiếu cảm xúc và khó nghe."),
        ],
    ),
    (
        11,
        "Một bộ slide dùng 4 phông chữ khác nhau trên cùng trang, các hộp văn bản đặt lệch hàng không căn theo lưới và chèn nguyên bảng Excel 7 cột dữ liệu thô. Khi quay video xuất bản ở độ phân giải 1080p, tổ hợp lỗi này gây ra hệ quả nhận thức nào rõ nhất đối với người chấm?",
        "Phá vỡ tính nhất quán thị giác, gây nhiễu mắt và khiến người xem không xác định được con số trọng tâm trong thời gian ngắn",
        "Đúng. Vì dùng quá 2 phông chữ, thiếu căn lề Align và giữ bảng Excel thô buộc người xem phải tự dò tìm dữ liệu thay vì nhìn thấy ngay kết luận.",
        [
            ("Làm tệp video MP4 sau khi xuất bị mất hoàn toàn kênh âm thanh do phần mềm không đọc được định dạng bảng Excel", "Sai. Vì lỗi thiết kế slide không ảnh hưởng đến kênh thu âm của video, mà ảnh hưởng trực tiếp đến khả năng đọc hiểu thị giác."),
            ("Khiến trình duyệt ẩn danh không thể phát được video trên YouTube vì vượt quá giới hạn ký tự trên mỗi trang chiếu", "Sai. Vì YouTube chỉ phát hình ảnh video đã xuất, không kiểm duyệt số lượng phông chữ hay bảng biểu trong slide."),
            ("Chỉ ảnh hưởng đến tiêu chí CLO 5 về kỹ thuật đăng tải YouTube mà không tác động tới điểm thiết kế slide CLO 1", "Sai. Vì đồng nhất phông chữ, căn lề và trực quan hóa bảng biểu là các hạng mục cốt lõi quyết định trực tiếp điểm CLO 1 (25%)."),
        ],
    ),
    (
        11,
        "Tự chấm bài theo Rubric SKL104 trước khi nộp, bạn Hà nhận xét sản phẩm của mình: giọng nói truyền cảm, quản lý thời gian đúng 4 phút (đạt tốt CLO 4 – 15%) và quay video rõ nét (đạt tốt CLO 5 – 15%), nhưng slide còn nhiều đoạn văn dài chưa vẽ sơ đồ (yếu CLO 1 – 25%) và thiếu Hook lẫn CTA (yếu CLO 2 – 25%). Nhận định nào phản ánh đúng rủi ro điểm số của Hà?",
        "Hà đang đối mặt nguy cơ mất điểm nặng vì hai hạng mục yếu nhất chiếm tới 50% tổng trọng số đánh giá của học phần",
        "Đúng. Vì CLO 1 (25%) và CLO 2 (25%) chiếm một nửa tổng điểm; chỉ làm tốt phần kỹ thuật trình bày và quay dựng (30%) không thể bù đắp thiếu hụt cấu trúc và trực quan.",
        [
            ("Hà vẫn chắc chắn đạt điểm Xuất sắc vì bài thi nộp dưới dạng video nên chất lượng quay và giọng nói quyết định 70% điểm", "Sai. Vì trong Rubric SKL104, CLO 4 và CLO 5 chỉ chiếm tổng cộng 30% trọng số, không phải 70%."),
            ("Rủi ro điểm số không đáng kể vì chỉ cần thêm câu chuyển ý ở CLO 3 là có thể thay thế hoàn toàn yêu cầu của CLO 1 và CLO 2", "Sai. Vì mỗi CLO được đánh giá độc lập theo tiêu chí riêng; công thức thuyết trình không thay thế được lỗi slide nhiều chữ hay thiếu CTA."),
            ("Hà chỉ cần tập trung chỉnh sửa lại tiêu đề video YouTube cho đúng cú pháp để kéo điểm tổng lên mức tối đa", "Sai. Vì tiêu đề YouTube thuộc phần xuất bản của CLO 5 (15%), không khắc phục được điểm yếu ở hai tiêu chí 25% là CLO 1 và CLO 2."),
        ],
    ),
    (
        11,
        "Bạn Khoa học thuộc lòng nguyên văn 520 từ kịch bản lời nói. Khi quay video, chỉ vì quên một tính từ ở giữa Slide 4, Khoa bị khựng lại 6 giây, ánh mắt đảo lên trần nhà cố nhớ câu chữ và giọng nói ở các câu sau trở nên gượng gạo. Nguyên nhân sâu xa của sự cố này là gì?",
        "Cách chuẩn bị phụ thuộc vào trí nhớ thuộc lòng từng chữ thay vì nắm vững mạch ý thông qua từ khóa trọng tâm",
        "Đúng. Vì khi học thuộc từng chữ như trả bài, chỉ một mắt xích bị đứt sẽ làm gián đoạn toàn bộ luồng nói; dùng kịch bản từ khóa giúp diễn đạt linh hoạt hơn.",
        [
            ("Độ dài kịch bản 520 từ là quá ngắn đối với bài thuyết trình 4 phút nên Khoa thiếu dữ liệu để ứng biến khi quên lời", "Sai. Vì 520 từ là độ dài rất chuẩn cho bài 4 phút; vấn đề không nằm ở số từ mà ở phương pháp ghi nhớ máy móc."),
            ("Khoa chưa mở khung hình góc rộng toàn thân nên không thể dùng bước đi trên sân khấu để che giấu khoảng lặng 6 giây", "Sai. Vì khung hình thuyết trình cá nhân chuẩn là từ ngang thắt lưng trở lên, và bước đi không giải quyết được việc quên mạch nói."),
            ("Khoa chưa chép nguyên văn cả 520 từ lên bề mặt 8 trang chiếu để vừa chiếu slide vừa đọc theo từng câu cho an toàn", "Sai. Vì đưa nguyên văn lời thoại lên slide vi phạm nguyên tắc trực quan hóa và biến buổi thuyết trình thành buổi đọc văn bản."),
        ],
    ),
    (
        11,
        "Khi mở xem lại đoạn quay thử ban ngày tại phòng trọ, bạn Lan thấy khuôn mặt mình bị tối sầm, khó nhìn rõ biểu cảm dù cửa sổ phía sau lưng đang mở rộng đón nắng, đồng thời có bóng đen đậm dưới hai hốc mắt do bật thêm đèn trần. Cặp lỗi ánh sáng nào đang xảy ra đồng thời?",
        "Hiện tượng ngược sáng do nguồn sáng mạnh nằm sau lưng kết hợp bóng đổ hốc mắt do đèn trần chiếu thẳng từ đỉnh đầu",
        "Đúng. Vì ánh nắng sau lưng chiếu thẳng vào ống kính làm cảm biến camera dìm tối khuôn mặt, còn đèn trần chiếu đứng từ trên cao tạo bóng tối dưới mắt.",
        [
            ("Hiện tượng thiếu sáng môi trường do mở cửa sổ ban ngày kết hợp lỗi chọn sai màu trang phục tương phản với tường", "Sai. Vì phòng không hề thiếu ánh sáng tổng thể mà đang đặt sai hướng ánh sáng so với mặt người nói và ống kính camera."),
            ("Hiện tượng cháy sáng do ánh nắng chiếu chéo 45 độ phía trước mặt kết hợp lỗi camera đặt cao ngang tầm mắt", "Sai. Vì chiếu chéo 45 độ phía trước mặt và đặt camera ngang tầm mắt là thiết lập chuẩn, không gây tối sầm khuôn mặt."),
            ("Hiện tượng nhiễu hạt hình ảnh do xuất tệp MP4 ở chuẩn 1080p kết hợp lỗi quay ở tỷ lệ khung hình ngang 16:9", "Sai. Vì MP4 1080p và tỷ lệ 16:9 là chuẩn chất lượng cao giúp hình ảnh sắc nét, không phải nguyên nhân gây tối mặt hay bóng hốc mắt."),
        ],
    ),
    (
        11,
        "Trong hai bản quay thử của cùng một bài thuyết trình, bản A có hình ảnh 4K rất sắc nét nhưng giọng nói bị vang lớn và lẫn tiếng quạt gió ù ù do thu bằng micro laptop cách 1 mét; bản B có hình ảnh Full HD 1080p vừa đủ rõ nhưng giọng nói trong trẻo nhờ đeo tai nghe có micro. Vì sao bản B được đánh giá cao hơn hẳn trong thuyết trình video?",
        "Vì trong video thuyết trình, âm thanh rõ ràng quan trọng hơn độ phân giải 4K; tiếng vang và tiếng ồn làm người nghe mệt mỏi",
        "Đúng. Vì khán giả có thể chấp nhận hình ảnh Full HD 1080p chuẩn mực nhưng rất khó chịu và nhanh chóng mất tập trung khi âm thanh bị rè, vang hoặc lẫn tiếng gió.",
        [
            ("Vì YouTube không hỗ trợ phát video độ phân giải 4K nên bản A sẽ tự động bị khóa ở chế độ Riêng tư khi đăng tải", "Sai. Vì YouTube hỗ trợ tốt độ phân giải 4K và độ phân giải không liên quan đến chế độ hiển thị Public hay Private."),
            ("Vì micro laptop ở khoảng cách 1 mét chỉ thu được âm thanh một chiều nên không thể đồng bộ với hiệu ứng chuyển slide", "Sai. Vì vấn đề của micro laptop đặt xa là thu lẫn tiếng vang phòng và tạp âm môi trường, không phải lỗi đồng bộ chuyển slide."),
            ("Vì độ phân giải 1080p luôn làm chữ trên slide lớn gấp đôi so với độ phân giải 4K trên mọi màn hình máy tính", "Sai. Vì kích thước chữ phụ thuộc vào cỡ chữ thiết kế trên slide, không phải do độ phân giải 1080p phóng to chữ hơn 4K."),
        ],
    ),
    (
        11,
        "Xem lại đoạn ghi hình thử 90 giây tại lớp, bạn học góp ý cho Nam hai điểm: góc quay đang nhìn từ dưới cằm hất lên khiến gương mặt thiếu tự nhiên và khung hình chỉ lấy sát từ cổ trở lên nên không thấy được cử chỉ tay. Nguyên nhân kỹ thuật trực tiếp của hai lỗi này là gì?",
        "Đặt thiết bị thấp dưới bàn chưa ngang tầm mắt và ngồi quá gần ống kính thay vì lấy từ ngang thắt lưng trở lên",
        "Đúng. Vì đặt laptop/điện thoại thấp hơn tầm mắt tạo góc hất từ dưới lên, còn ngồi quá sát ống kính làm khung hình bị hẹp và cắt mất hộp cử chỉ tay.",
        [
            ("Đặt nguồn sáng chếch góc 45 độ phía trước mặt và xoay điện thoại nằm ngang theo tỷ lệ chuẩn 16:9", "Sai. Vì ánh sáng chếch 45 độ phía trước và khung ngang 16:9 là các thiết lập đúng chuẩn, không tạo góc hất cằm hay cắt mất tay."),
            ("Đặt cửa sổ ghi chú từ khóa ngay sát dưới mắt camera và sử dụng micro cài áo cách miệng 12 centimet", "Sai. Vì đặt ghi chú sát mắt camera giúp giữ giao tiếp mắt, còn micro cài áo giúp lọc âm, không làm sai lệch góc máy."),
            ("Chừa khoảng trống nhỏ phía trên đỉnh đầu theo quy tắc 1/3 và chọn phông nền tường trơn gọn gàng phía sau", "Sai. Vì áp dụng quy tắc 1/3 và chọn nền gọn gàng giúp bố cục hài hòa, không gây lỗi góc hất dưới cằm."),
        ],
    ),
    (
        11,
        "Bạn Thảo dùng điện thoại đặt dựng đứng (9:16) quay phần trình bày của mình rồi ghép lên phần mềm biên tập cùng bộ slide thiết kế theo khung ngang 16:9 để đăng lên YouTube. Hệ quả kỹ thuật dễ thấy nhất trên màn hình phát video là gì?",
        "Xuất hiện hai dải viền đen lớn hai bên khung hình hoặc buộc phải thu nhỏ slide làm chữ và số liệu trở nên mờ khó đọc",
        "Đúng. Vì tỷ lệ dọc 9:16 xung đột với tỷ lệ ngang 16:9 của slide và trình phát YouTube, gây lãng phí diện tích hiển thị và làm giảm tính dễ đọc.",
        [
            ("Video tự động bị xoay ngược 180 độ khi mở bằng Cửa sổ Ẩn danh trên trình duyệt máy tính", "Sai. Vì quay dọc 9:16 không làm video bị xoay ngược 180 độ mà chỉ làm lệch tỷ lệ khung hình so với khung ngang 16:9."),
            ("Âm thanh giọng nói bị trễ 3 giây so với khẩu hình miệng do điện thoại không thu âm được ở tư thế dựng đứng", "Sai. Vì micro điện thoại vẫn hoạt động bình thường ở tư thế dọc; lỗi 9:16 là lỗi về tỷ lệ bố cục hình ảnh."),
            ("YouTube Studio từ chối cho phép đặt tiêu đề có dấu ngoặc vuông đối với các video quay theo tỷ lệ dọc", "Sai. Vì quy định đặt tiêu đề trên YouTube không phụ thuộc vào việc video được quay dọc hay quay ngang."),
        ],
    ),
    (
        11,
        "Trong buổi thực hành quay thử 90 giây có hỗ trợ máy nhắc chữ (Teleprompter), bạn Dũng đặt cửa sổ văn bản kịch bản trải rộng ở nửa dưới màn hình máy tính và đọc từng dòng chữ chạy ngang. Khi xem lại, giảng viên nhận xét ánh mắt Dũng thiếu kết nối với người xem. Dấu hiệu hành vi nào đã làm lộ điều này?",
        "Ánh mắt liên tục cụp xuống góc dưới màn hình và đảo lia ngang theo dòng chữ chạy, khiến giọng nói cứng và không nhìn vào ống kính",
        "Đúng. Vì đặt chữ xa vị trí ống kính và đọc nguyên văn theo chữ chạy làm lộ chuyển động đảo mắt liên tục, mất giao tiếp trực diện với camera.",
        [
            ("Dũng nhìn thẳng vào thấu kính camera quá lâu nên người xem cảm thấy áp lực và thiếu tự nhiên khi theo dõi", "Sai. Vì nhìn thẳng vào thấu kính camera là chuẩn mực tạo kết nối tự nhiên như đang trò chuyện với một người nghe cụ thể."),
            ("Dũng chỉ ghi các từ khóa ngắn sát ngay dưới viền trên màn hình nên ánh mắt bị giữ cố định ở một điểm cao", "Sai. Vì thu nhỏ cửa sổ từ khóa sát ngay dưới mắt camera mới là giải pháp đúng giúp ánh mắt luôn hướng gần ống kính."),
            ("Dũng mỉm cười thân thiện và kết hợp cử chỉ tay mở nên làm phân tán sự chú ý khỏi phần nội dung trên slide", "Sai. Vì nụ cười thân thiện và cử chỉ tay mở trong khung hình là kỹ thuật diễn xuất tốt được khuyến khích trong BTTH."),
        ],
    ),
    (
        11,
        "Vì muốn tiết kiệm thời gian, bạn Hùng bỏ qua bước quay thử 30 giây và bấm quay liền một mạch 4 phút 45 giây. Đến khi xem lại mới phát hiện khung webcam ở góc phải dưới che kín cột số liệu quan trọng nhất của Slide 5 và tiếng quạt trần lẫn rất rõ. Bài học phân tích nào đúng nhất từ tình huống này?",
        "Bỏ qua quay thử 20–30 giây tưởng tiết kiệm thời gian nhưng lại tốn công quay lại vì không phát hiện sớm lỗi bố cục và tiếng ồn",
        "Đúng. Vì bước quay thử ngắn kèm kiểm tra 4 điểm bằng tai nghe giúp chặn đứng mọi lỗi kỹ thuật (âm thanh, ánh mắt, webcam che chữ, độ nét) trước khi quay thật.",
        [
            ("Hùng chỉ cần dùng phần mềm biên tập cắt bỏ riêng Slide 5 khỏi video để giữ nguyên lượt quay 4 phút 45 giây mà không cần quay lại", "Sai. Vì cắt bỏ Slide 5 sẽ làm đứt mạch logic của bài nói và vẫn không xử lý được tiếng quạt trần lẫn suốt toàn bộ video."),
            ("Lỗi webcam che số liệu là do phần mềm ghi hình bị hỏng, không thể phát hiện được ngay cả khi có quay thử 30 giây", "Sai. Vì khi quay thử và xem lại có chiếu slide, người quay nhìn thấy ngay khung webcam đang nằm ở vị trí nào trên màn hình."),
            ("Hùng nên giữ nguyên bản quay có tiếng quạt nhưng chèn phụ đề toàn bộ lời nói lên màn hình để giảng viên tự đọc", "Sai. Vì phụ đề không thay thế được yêu cầu âm thanh rõ ràng và còn làm tăng mật độ chữ gây rối trên khung hình slide."),
        ],
    ),
    (
        11,
        "Đến hạn chấm bài, giảng viên báo không mở được video của hai sinh viên: đường link của sinh viên A hiện thông báo 'Video này là video riêng tư', còn đường link của sinh viên B có dạng 'https://studio.youtube.com/video/abc123/edit' và yêu cầu đăng nhập tài khoản quản trị. Hai sinh viên này đã mắc cặp lỗi xuất bản nào?",
        "Sinh viên A chọn sai chế độ hiển thị Riêng tư (Private), còn sinh viên B sao chép nhầm đường dẫn quản trị thay vì lấy link từ nút Chia sẻ (Share)",
        "Đúng. Vì Private chặn mọi người ngoài chủ kênh, còn link studio.youtube.com là giao diện chỉnh sửa nội bộ; link hợp lệ phải là youtu.be/... hoặc youtube.com/watch?v=... ở chế độ Public/Unlisted.",
        [
            ("Cả hai sinh viên đều quên đặt tiêu đề theo đúng cú pháp [SKL104] nên hệ thống YouTube tự động chặn quyền truy cập", "Sai. Vì cú pháp tiêu đề là quy chuẩn quản lý của học phần, không phải nguyên nhân kỹ thuật khiến YouTube khóa link."),
            ("Sinh viên A quên xuất định dạng MP4 1080p, còn sinh viên B chọn nhầm chế độ Không công khai (Unlisted) thay vì Công khai", "Sai. Vì chế độ Unlisted vẫn cho phép bất kỳ ai có đường dẫn xem bình thường mà không cần đăng nhập tài khoản."),
            ("Cả hai sinh viên đều quay video ở tỷ lệ khung dọc 9:16 nên hệ thống LMS không nhận diện được định dạng đường dẫn YouTube", "Sai. Vì lỗi bị chặn quyền xem phát sinh từ thiết lập Visibility và đường dẫn quản trị trên YouTube, không phải do tỷ lệ khung hình."),
        ],
    ),
    (
        11,
        "Trước khi nộp link YouTube lên LMS, bạn Phong mở một tab mới trên chính trình duyệt Chrome đang đăng nhập Gmail cá nhân để bấm thử link; thấy video chạy bình thường nên Phong yên tâm nộp bài. Tuy nhiên hôm sau giảng viên vẫn báo link bị khóa Private. Vì sao thao tác kiểm tra của Phong không phát hiện được lỗi?",
        "Vì trình duyệt thường vẫn đang lưu phiên đăng nhập chủ kênh YouTube của Phong nên cho phép xem được cả video đang đặt ở chế độ Riêng tư",
        "Đúng. Vì tài khoản chủ kênh luôn có quyền mở video Private của chính mình; chỉ khi kiểm tra bằng Cửa sổ Ẩn danh (không đăng nhập) mới phát hiện được lỗi khóa quyền.",
        [
            ("Vì YouTube có cơ chế tự động chuyển tất cả video bài tập của sinh viên về chế độ Private sau 24 giờ kể từ lúc đăng tải", "Sai. Vì YouTube không tự động đổi chế độ hiển thị từ Public/Unlisted sang Private sau 24 giờ nếu chủ kênh không thao tác."),
            ("Vì hệ thống LMS tự động làm hỏng đường dẫn https://youtu.be/... nếu sinh viên không kèm thêm tệp MP4 gốc lên hệ thống", "Sai. Vì LMS lưu nguyên văn đường dẫn văn bản sinh viên dán vào, không làm thay đổi trạng thái Private trên YouTube."),
            ("Vì trình duyệt Chrome không hỗ trợ kiểm tra quyền truy cập video YouTube nên bắt buộc phải đổi sang trình duyệt khác", "Sai. Vì ngay trên Chrome chỉ cần mở Cửa sổ Ẩn danh (Ctrl + Shift + N) là kiểm tra chính xác quyền truy cập của người ngoài."),
        ],
    ),

    # ==========================================================================
    # PHẦN 3: 12 CÂU SÁNG TẠO (difficulty = 6)
    # ==========================================================================
    (
        6,
        "Bản nháp bài thuyết trình dự án 'Ứng dụng đặt lịch khám bệnh trực tuyến' hiện dài 6 phút 30 giây (850 từ), trong đó phần Mở đầu kể dài dòng mất 2 phút 30 giây. Hãy chọn phương án tái cấu trúc tối ưu nhất để đưa bài nói về đúng chuẩn 4 phút 15 giây mà vẫn đủ 3 phần và CTA.",
        "Rút gọn Mở đầu xuống 45 giây bằng một Problem Hook sắc nét, giữ Thân bài 2 phút 45 giây cho 2 luận điểm có minh chứng và dành 45 giây cuối chốt thông điệp kèm mã QR CTA",
        "Đúng. Vì phương án này đưa bài nói về đúng tỷ lệ 20%–60%–20% (45s – 165s – 45s = 255s), giữ trọn 2 luận điểm cốt lõi và hoàn thiện phần kết có CTA cụ thể.",
        [
            ("Giữ nguyên toàn bộ kịch bản 850 từ nhưng đẩy tốc độ nói lên 210 từ/phút và bỏ hẳn các khoảng dừng chuyển slide để kết thúc trong 4 phút", "Sai. Vì ép 850 từ vào 4 phút vượt xa tốc độ chuẩn 130–150 từ/phút, khiến người nói hụt hơi và người nghe không kịp tiếp thu."),
            ("Giữ nguyên 2 phút 30 giây phần Mở đầu để tạo cảm xúc, cắt giảm phần Thân bài xuống còn 1 phút 30 giây và chỉ nói lời cảm ơn trong 15 giây cuối", "Sai. Vì cách cắt này làm mất cân đối cấu trúc, thu hẹp phần luận điểm giải pháp ở Thân bài và bỏ mất lời kêu gọi hành động."),
            ("Xóa bỏ hoàn toàn phần Mở đầu và Kết bài để dành trọn 4 phút 15 giây trình bày chi tiết toàn bộ bảng tính năng kỹ thuật của ứng dụng", "Sai. Vì bỏ Mở đầu và Kết bài vi phạm nghiêm trọng tiêu chí cấu trúc logic 3 phần (CLO 2 chiếm 25% tổng điểm)."),
        ],
    ),
    (
        6,
        "Một trang chiếu báo cáo hiệu quả dự án đang có bảng Excel thô 6 cột, dùng chữ vàng nhạt trên nền trắng và đặt ô kết luận 'Giảm 65% thời gian chờ' ở sát góc phải bên dưới. Để trang chiếu đạt chuẩn trước khi quay lồng khung webcam góc phải dưới, phương án thiết kế lại nào chuẩn mực nhất?",
        "Đổi bảng thành biểu đồ cột có đơn vị, dùng chữ xanh navy đậm, nhấn màu cam cho số 65% ở giữa và chừa trống góc phải dưới cho webcam",
        "Đúng. Vì phương án này xử lý đồng bộ cả 4 lỗi: trực quan hóa dữ liệu, tăng tương phản màu 60–30–10, làm nổi bật kết luận và giải phóng góc phải dưới cho khung webcam.",
        [
            ("Giữ nguyên bảng Excel 6 cột nhưng thu nhỏ cỡ chữ xuống 12pt và đẩy toàn bộ bảng lên sát viền trên để tránh góc phải dưới", "Sai. Vì giữ bảng thô và thu nhỏ chữ xuống 12pt vi phạm tiêu chuẩn trực quan hóa và tiêu chuẩn cỡ chữ tối thiểu 20–24pt."),
            ("Đổi nền slide sang màu vàng đậm, giữ nguyên ô kết luận ở góc phải dưới và tắt hẳn khung hình webcam riêng ở trang chiếu này", "Sai. Vì nền vàng đậm gây chói mắt, tắt bật webcam đột ngột làm gián đoạn tính liền mạch và vẫn chưa trực quan hóa bảng Excel thô."),
            ("Tách bảng Excel thành 3 trang chiếu vẫn giữ nguyên dạng bảng số liệu thô và dùng chữ xanh lá nhạt trên nền trắng cho dịu mắt", "Sai. Vì vẫn giữ bảng số liệu thô không biểu đồ và chữ xanh lá nhạt trên nền trắng tiếp tục mắc lỗi tương phản kém khi quay video."),
        ],
    ),
    (
        6,
        "Một sinh viên thường xuyên mắc cùng lúc ba vấn đề khi chuẩn bị bài nói: hay sót lỗi chính tả trên slide, hay bấm chuyển slide chậm hơn lời nói và hay quên câu chuyển ý giữa các luận điểm. Quy trình hoàn thiện 3 bước nào giải quyết triệt để nhất cả ba vấn đề trước khi bấm máy?",
        "Đọc ngược từ slide cuối về đầu để sửa sạch chính tả; biên soạn kịch bản từ khóa có đánh dấu [Bấm chuyển Slide X] và câu chuyển ý; diễn tập đọc thành tiếng kèm bấm giờ",
        "Đúng. Vì mỗi bước đánh trúng một nguyên nhân gốc: đọc ngược bắt lỗi chính tả, mốc [Bấm chuyển Slide X] + câu chuyển ý đồng bộ nhịp nói – hình, bấm giờ ổn định thời lượng.",
        [
            ("Chạy công cụ kiểm tra chính tả tiếng Anh tự động; chép toàn bộ câu chuyển ý lên tiêu đề slide; mở xem video mẫu trên mạng thay cho diễn tập", "Sai. Vì kiểm tra chính tả tiếng Anh không bắt lỗi tiếng Việt, đưa câu chuyển ý lên tiêu đề làm loãng thông điệp và thiếu diễn tập thực tế."),
            ("Nhờ bạn học thiết kế lại toàn bộ màu sắc slide; tăng thời lượng bài nói lên 7 phút để nói chậm lại; học thuộc lòng nguyên văn từng câu", "Sai. Vì đổi màu không sửa lỗi chính tả hay nhịp chuyển slide, tăng lên 7 phút vượt khung 3–5 phút và học thuộc lòng dễ gây khựng."),
            ("Giảm số lượng trang chiếu xuống chỉ còn 2 slide duy nhất để không phải bấm chuyển nhiều lần và không cần viết câu chuyển ý giữa các phần", "Sai. Vì dồn toàn bộ bài 4 phút vào 2 slide sẽ phá vỡ nguyên tắc 1 slide – 1 thông điệp và làm trang chiếu quá tải thông tin."),
        ],
    ),
    (
        6,
        "Bạn An đang có một bản kịch bản văn viết chi tiết dài 1.100 từ cho bài thuyết trình 4 phút 15 giây. Phương án chuyển hóa nào giúp biến bản văn viết này thành kịch bản phân cảnh thuyết trình thực chiến vừa đúng giờ vừa giữ giọng tự nhiên?",
        "Rút gọn nội dung xuống khoảng 520–550 từ theo khung 20–60–20, chuyển từng ý thành cụm từ khóa in đậm kèm ký hiệu nhấn giọng và mốc chuyển từng slide",
        "Đúng. Vì rút gọn về đúng dung lượng tốc độ chuẩn (~130 từ/phút) và chuyển sang định dạng từ khóa phân cảnh giúp nói đúng giờ, tự nhiên và khớp slide.",
        [
            ("Chia đều 1.100 từ thành 8 đoạn dài rồi dán từng đoạn vào khung nội dung chính của 8 slide để đọc trực tiếp từ màn hình khi quay", "Sai. Vì giữ nguyên 1.100 từ vẫn gây quá giờ và dán toàn văn lên slide phá hủy hoàn toàn tính trực quan của bài thuyết trình."),
            ("Giữ nguyên 1.100 từ trong tệp Word, chỉ bôi đỏ 10 từ quan trọng nhất và cố gắng luyện đọc thật nhanh để khớp 4 phút 15 giây", "Sai. Vì không cắt gọn dung lượng từ thì tốc độ đọc sẽ lên tới hơn 250 từ/phút, làm mất sự rõ ràng và ngữ điệu tự nhiên."),
            ("Xóa ngẫu nhiên một nửa số câu ở phần Thân bài để còn 550 từ nhưng giữ nguyên toàn bộ phần Mở đầu dài 400 từ có sẵn", "Sai. Vì xóa ngẫu nhiên ở Thân bài sẽ làm đứt gãy minh chứng giải pháp trong khi Mở đầu 400 từ (hơn 3 phút) lại quá dài."),
        ],
    ),
    (
        6,
        "Chỉ còn đúng 2 giờ trước hạn nộp bài cuối kỳ SKL104, một sinh viên rà soát Rubric và thấy 4 lỗi cần sửa: (1) hai slide thân bài vẫn là đoạn văn dài chưa vẽ sơ đồ, (2) bài nói thiếu hẳn Hook mở đầu và CTA kết bài, (3) nền phòng có vài cuốn sách hơi lệch, (4) video chưa thêm nhạc nền chuyển cảnh. Thứ tự ưu tiên chỉnh sửa nào tối ưu điểm số nhất theo trọng số CLO?",
        "Ưu tiên số 1 trực quan hóa 2 slide thân bài (CLO 1 – 25%) và bổ sung Hook cùng CTA (CLO 2 – 25%), sau đó dọn nhanh phông nền trong 2 phút và bỏ qua nhạc nền rườm rà",
        "Đúng. Vì CLO 1 và CLO 2 chiếm 50% tổng điểm nên phải ưu tiên xử lý trước tiên; dọn nền tốn rất ít thời gian, còn nhạc nền chuyển cảnh không cần thiết và dễ gây nhiễu.",
        [
            ("Dành 1 giờ tìm nhạc nền và dựng hiệu ứng chuyển cảnh thật bắt mắt trước, sau đó mới sửa nhanh phần Hook và giữ nguyên hai slide đoạn văn dài", "Sai. Vì dành phần lớn thời gian cho yếu tố không nằm trong Rubric mà bỏ qua CLO 1 (25%) sẽ gây thiệt hại lớn về điểm số."),
            ("Dành toàn bộ 2 giờ trang trí lại kệ sách phông nền và quay đi quay lại nhiều lần để giọng nói thật hay, chấp nhận thiếu CTA và giữ slide nhiều chữ", "Sai. Vì tập trung vào chi tiết phụ trong khi bỏ lỡ 50% trọng số của CLO 1 và CLO 2 là quyết định phân bổ nguồn lực kém hiệu quả."),
            ("Chỉ tập trung bổ sung CTA ở trang cuối trong 5 phút rồi đăng ngay lên YouTube cho sớm, không cần sửa slide nhiều chữ vì lời nói đã giải thích đủ", "Sai. Vì vẫn để trống Hook mở đầu và slide đoạn văn dài sẽ bị trừ điểm nặng ở cả CLO 1 lẫn CLO 2 dù còn đủ 2 giờ chỉnh sửa."),
        ],
    ),
    (
        6,
        "Để bảo đảm sản phẩm thuyết trình cá nhân đạt mức Xuất sắc ngay từ lần ghi hình chính thức, bộ tiêu chí tự nghiệm thu tích hợp nào bao quát đúng và đủ cả Checklist thiết kế lẫn 5 CLO của Lesson 01?",
        "0 lỗi chính tả, cỡ chữ >=20pt, tương phản 60–30–10, 30% khoảng trắng + lề webcam; mạch 3 phần có Hook và CTA theo chuẩn 20–60–20; đủ công thức PREP/minh chứng và bấm giờ gọn 3–5 phút",
        "Đúng. Vì bộ tiêu chí này tích hợp đầy đủ 6 hạng mục thiết kế – chính tả, cơ cấu thời lượng 20–60–20 và các yêu cầu cốt lõi từ CLO 1 đến CLO 5.",
        [
            ("Đủ ít nhất 15 slide; mỗi slide có 150 chữ giải thích chi tiết; sử dụng 4 phông chữ phân biệt các mục và kịch bản dài trên 1.000 từ đọc liên tục", "Sai. Vì mật độ 150 chữ/slide, 4 phông chữ và kịch bản trên 1.000 từ vi phạm đồng loạt các chuẩn mực của Lesson 01."),
            ("Chỉ cần kiểm tra tiêu đề có đúng tên chủ đề sản phẩm số, không lỗi chính tả trang bìa và thời lượng video dài tối thiểu 10 phút trở lên", "Sai. Vì kiểm tra quá sơ sài ở trang bìa và kéo dài 10 phút vượt gấp đôi khung thời lượng tiêu chuẩn 3–5 phút."),
            ("Ưu tiên chèn thật nhiều hiệu ứng hoạt hình trên slide, thuộc lòng nguyên văn toàn bộ lời thoại và chia đều thời gian 33% cho mỗi phần Mở – Thân – Kết", "Sai. Vì hiệu ứng rườm rà, thuộc lòng máy móc và chia đều 33% làm sai lệch cấu trúc chuẩn 20%–60%–20%."),
        ],
    ),
    (
        6,
        "Một sinh viên ở phòng trọ nhỏ chỉ có các vật dụng sẵn có: bàn học đặt quay lưng ra cửa sổ, một đèn bàn học, laptop, một chồng sách giáo trình và tai nghe điện thoại có dây có micro. Phương án thiết lập trường quay không tốn chi phí nào đạt chuẩn kỹ thuật tốt nhất?",
        "Xoay hướng mặt về đèn bàn chiếu chếch 45 độ, kê laptop lên chồng sách ngang tầm mắt, tắt quạt, đóng cửa và đeo tai nghe micro cách miệng 10–15cm",
        "Đúng. Vì cách bố trí này tận dụng đúng đồ sẵn có để giải quyết trọn vẹn 4 quy chuẩn: ánh sáng thuận phía trước, góc máy ngang tầm mắt, thu âm gần lọc vang và không ngược sáng.",
        [
            ("Giữ nguyên bàn quay lưng ra cửa sổ để tận dụng nắng sáng rực phía sau, đặt laptop thấp trên mặt bàn và bật loa ngoài laptop để nghe rõ giọng mình", "Sai. Vì quay lưng ra cửa sổ gây ngược sáng tối mặt, laptop thấp gây góc hất cằm và loa ngoài dễ gây vọng âm."),
            ("Kéo kín rèm tắt hết đèn để tránh ngược sáng, chỉ dùng ánh sáng màn hình laptop chiếu vào mặt và thu âm bằng micro tích hợp của laptop", "Sai. Vì ánh sáng màn hình laptop rất yếu gây tối nhiễu hình, còn micro laptop dễ thu tiếng vang phòng."),
            ("Đặt đèn bàn ngay phía sau lưng chiếu thẳng vào camera để tạo viền sáng, kê laptop cao hơn đầu 30cm và mở cửa sổ lấy gió mát khi quay", "Sai. Vì đèn sau lưng gây ngược sáng, camera cao hơn đầu làm lệch tầm mắt và mở cửa sổ gây lọt tạp âm bên ngoài."),
        ],
    ),
    (
        6,
        "Khi quay video thuyết trình bằng laptop vừa chia sẻ slide, vừa bật khung webcam, vừa cần nhìn từ khóa kịch bản để không quên ý, giải pháp sắp xếp màn hình nào giúp giữ ánh mắt tự nhiên hướng thẳng camera và không che nội dung slide?",
        "Thu nhỏ cửa sổ ghi chú từ khóa đặt sát ngay dưới viền trên màn hình (ngay dưới mắt webcam) và đặt khung webcam vào vùng lề an toàn đã chừa trống ở góc slide",
        "Đúng. Vì đặt từ khóa ngay dưới mắt webcam giữ hướng nhìn gần như thẳng vào ống kính, còn đặt webcam vào vùng lề an toàn bảo đảm không che khuất chữ hay biểu đồ.",
        [
            ("Đặt cửa sổ văn bản kịch bản toàn màn hình ở nửa dưới màn hình và phóng to khung webcam chiếm 50% diện tích giữa slide", "Sai. Vì nhìn xuống nửa dưới màn hình làm lộ ánh mắt cụp xuống, còn webcam quá lớn che mất phần nội dung chính của slide."),
            ("In kịch bản ra giấy đặt ở bên trái bàn học cách laptop 40cm để quay mặt sang trái đọc từng ý rồi quay lại nhìn màn hình", "Sai. Vì quay mặt sang bên đọc giấy làm ngắt quãng liên tục giao tiếp ánh mắt với ống kính camera."),
            ("Tắt hoàn toàn hình ảnh webcam trong suốt bài thuyết trình để sinh viên thoải mái cúi xuống đọc kịch bản trên điện thoại đặt dưới bàn", "Sai. Vì tắt webcam làm mất kênh quan sát biểu cảm gương mặt và ngôn ngữ cơ thể vốn là yêu cầu đánh giá của CLO 4 và CLO 5."),
        ],
    ),
    (
        6,
        "Sau lượt quay thử 30 giây đầu tiên, sinh viên phát hiện cùng lúc 3 lỗi: tiếng quạt máy ù nhẹ, bóng tối dưới hốc mắt do đèn trần và bấm chuyển từ Slide 1 sang Slide 2 bị trễ 2 giây. Kế hoạch điều chỉnh và kiểm chứng lại nào đúng quy trình chuẩn?",
        "Tắt quạt và đeo tai nghe micro, tắt đèn trần bật đèn bàn chiếu trước 45 độ, đánh dấu [Bấm chuyển Slide 2] rồi quay thử lại 30 giây kiểm tra trước khi quay thật",
        "Đúng. Vì kế hoạch này khắc phục đúng gốc từng lỗi và thực hiện vòng lặp kiểm chứng quay thử lại cho đến khi đạt chuẩn 100% rồi mới bấm quay chính thức.",
        [
            ("Tiếp tục bấm quay luôn bản chính thức 5 phút vì 3 lỗi trên khá nhỏ, dự định sau khi quay xong sẽ dùng bộ lọc làm sáng mặt trên CapCut", "Sai. Vì bộ lọc hậu kỳ không xóa sạch được tiếng quạt lẫn trong giọng nói hay sửa được lỗi bấm chuyển slide lệch nhịp."),
            ("Chỉ tắt quạt máy để xử lý phần âm thanh, giữ nguyên đèn trần và bỏ qua bước quay thử lại lần hai để tiết kiệm thời gian", "Sai. Vì không sửa hướng đèn vẫn còn bóng tối hốc mắt và không quay thử lại sẽ không chắc chắn lỗi nhịp chuyển slide đã khắc phục."),
            ("Đổi sang quay bằng điện thoại dựng đứng 9:16 trong phòng tối chỉ bật đèn flash điện thoại rồi ghép âm thanh thu riêng sau đó", "Sai. Vì quay dọc 9:16 sai chuẩn khung hình ngang, đèn flash gây chói gắt và tách riêng hình – tiếng dễ gây lệch khẩu hình."),
        ],
    ),
    (
        6,
        "Bản ghi hình chính thức dài 4 phút 30 giây có nội dung và ánh mắt đạt yêu cầu, nhưng còn 4 giây chỉnh ghế ở đầu, 3 giây rướn tay tắt máy ở cuối và âm lượng giọng nói hơi nhỏ khi nghe trên loa laptop. Phương án biên tập hậu kỳ gọn nhẹ (dưới 15 phút) nào hiệu quả nhất?",
        "Đưa vào Canva Video hoặc CapCut cắt gọn 4 giây đầu và 3 giây cuối, nâng mức âm lượng giọng nói đồng đều lên chuẩn rõ nghe và xuất tệp MP4 độ phân giải 1080p",
        "Đúng. Vì biên tập ở mức cần thiết (cắt thừa đầu cuối, chuẩn hóa âm lượng, xuất MP4 1080p) vừa nhanh gọn vừa giữ nguyên chất lượng trình bày sắc nét.",
        [
            ("Quay lại toàn bộ bài nói 5 lần nữa cho đến khi không còn bất kỳ giây thừa nào ở đầu cuối để không phải dùng phần mềm cắt ghép", "Sai. Vì thao tác cắt 3–4 giây thừa đầu cuối rất nhanh trên công cụ cơ bản; quay lại nhiều lần dễ làm tụt năng lượng và hỏng bản quay tốt."),
            ("Giữ nguyên 7 giây thừa đầu cuối nhưng chèn thêm đoạn giới thiệu chữ chạy 20 giây và nhạc nền lớn để che cảm giác giọng nói bị nhỏ", "Sai. Vì nhạc nền lớn càng làm chìm giọng nói nhỏ hơn và đoạn chữ chạy dài làm loãng tính chuyên nghiệp của bài thuyết trình."),
            ("Nén tệp video xuống chuẩn 480p để tăng tốc độ xuất tệp và tăng âm lượng lên mức cực đại 400% bất chấp tiếng bị vỡ rè", "Sai. Vì hạ xuống 480p làm mờ chữ trên slide và kéo âm lượng quá ngưỡng gây vỡ tiếng (clipping), rất khó nghe."),
        ],
    ),
    (
        6,
        "Lớp trưởng muốn soạn một hướng dẫn 4 bước chống rủi ro lỗi đường dẫn YouTube cho cả lớp trước hạn nộp bài cuối kỳ trên LMS. Chuỗi 4 bước chuẩn xác và đầy đủ nhất là chuỗi nào?",
        "1. Tải MP4 1080p lên YouTube Studio đúng tiêu đề SKL104; 2. Chọn Public hoặc Unlisted; 3. Lấy link từ nút Chia sẻ; 4. Kiểm tra hình tiếng trên Cửa sổ Ẩn danh trước khi nộp LMS",
        "Đúng. Vì quy trình 4 bước này tuân thủ chặt chẽ hướng dẫn xuất bản và kiểm định đường dẫn, triệt tiêu hoàn toàn nguy cơ giảng viên không mở được bài.",
        [
            ("1. Tải bản quay thô lên YouTube; 2. Chọn chế độ Private để bảo mật; 3. Sao chép đường dẫn thanh địa chỉ YouTube Studio; 4. Mở xem lại trên tab thường đang đăng nhập Gmail", "Sai. Vì cả chế độ Private, link quản trị Studio và việc kiểm tra trên tab thường đều là những lỗi nghiêm trọng khiến giảng viên không chấm được bài."),
            ("1. Tải video dạng 9:16 lên YouTube Shorts; 2. Để ở trạng thái Bản nháp; 3. Chụp ảnh màn hình kênh YouTube; 4. Nộp ảnh màn hình kèm tệp Word lên LMS", "Sai. Vì bài thuyết trình 3–5 phút khung ngang không phù hợp Shorts, trạng thái Bản nháp không xem được và ảnh màn hình không thay thế link video."),
            ("1. Chia sẻ tệp MP4 qua tin nhắn nhóm rồi tải lại để giảm dung lượng; 2. Đặt tiêu đề tùy ý không cần mã sinh viên; 3. Chọn chế độ Lên lịch sau hạn nộp; 4. Nhờ bạn cùng phòng mở xem trên máy của mình", "Sai. Vì gửi qua tin nhắn làm giảm độ nét video, thiếu cú pháp tiêu đề gây khó chấm và chế độ Lên lịch khiến link bị khóa khi giảng viên mở."),
        ],
    ),
    (
        6,
        "Để tổng kết toàn bộ Session 04, hãy chọn bảng kiểm (Checklist) đóng gói và xuất bản sản phẩm thuyết trình cá nhân đầy đủ, đúng chuẩn nhất từ khâu hoàn thiện slide đến khi nộp link lên hệ thống LMS.",
        "Rà soát slide 6 điểm (0 lỗi chính tả, >=20pt, 60–30–10, lề webcam) + kịch bản từ khóa 20–60–20 + đối chiếu 5 CLO; thiết lập ánh sáng trước 45 độ, micro gần, camera ngang mắt 16:9 + quay thử 30s; hậu kỳ MP4 1080p + đăng YouTube Public/Unlisted + kiểm tra Cửa sổ Ẩn danh",
        "Đúng. Vì bảng kiểm này tích hợp trọn vẹn cả hai trụ cột của Session 04: hoàn thiện sản phẩm thuyết trình (L01) và quy trình ghi hình, hậu kỳ, xuất bản kiểm định (L02 & BTTH).",
        [
            ("Chép nguyên văn báo cáo Word lên 12 slide cỡ chữ 14pt + học thuộc lòng 1.000 từ kịch bản; đặt laptop thấp trên bàn quay lưng ra cửa sổ ở khung 9:16; đăng chế độ Private và kiểm tra bằng tab trình duyệt thường", "Sai. Vì tổ hợp này vi phạm đồng loạt các tiêu chuẩn cốt lõi từ mật độ chữ, tốc độ nói, ánh sáng ngược sáng, góc máy đến chế độ hiển thị YouTube."),
            ("Chỉ kiểm tra chính tả trang bìa + chia đều 33% thời lượng cho 3 phần; bỏ qua bước quay thử 30 giây để quay liền 5 phút bằng micro laptop xa 1 mét; giữ nguyên đoạn thừa đầu cuối rồi copy link quản trị Studio nộp LMS", "Sai. Vì thiếu rà soát toàn bộ slide, lệch tỷ trọng 20–60–20, bỏ qua Test Shot gây rủi ro kỹ thuật và nộp nhầm link quản trị Studio."),
            ("Dùng 4 phông chữ nghệ thuật trên nền tối + đọc trực tiếp toàn văn từ màn hình đặt thấp; chèn nhạc nền lớn át tiếng quạt trần; xuất tệp 480p cho nhẹ rồi gửi đường dẫn lưu trữ nội bộ chưa mở quyền chia sẻ", "Sai. Vì lạm dụng phông chữ, đọc màn hình mất giao tiếp mắt, nhạc nền át giọng nói và độ phân giải 480p đều không đạt chuẩn xuất bản."),
        ],
    ),
]


def check_text_clean(txt: str, label: str):
    low = txt.lower()
    for fw in FORBIDDEN_WORDS:
        if re.search(r"\b" + re.escape(fw) + r"\b", low):
            raise ValueError(f"[{label}] Forbidden word '{fw}' in: {txt}")
    if re.search(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", txt):
        raise ValueError(f"[{label}] Emoji found in: {txt}")
    if re.search(r"\([^()]*\([^()]*\)", txt):
        raise ValueError(f"[{label}] Nested parentheses found in: {txt}")
    if "sai. đúng." in low or "đúng. sai." in low:
        raise ValueError(f"[{label}] Double prefix found in: {txt}")


def generate_balanced_positions(n: int = 45, seed: int = 20261044) -> list[int]:
    """Tạo chuỗi 45 vị trí đáp án đúng (1..4) phân bổ tự nhiên 11/11/12/11 và không 3 câu liên tiếp trùng nhau."""
    rng = random.Random(seed)
    pool = [1] * 11 + [2] * 11 + [3] * 12 + [4] * 11
    for _ in range(5000):
        rng.shuffle(pool)
        ok = True
        for i in range(2, len(pool)):
            if pool[i] == pool[i - 1] == pool[i - 2]:
                ok = False
                break
        if ok:
            return list(pool)
    raise RuntimeError("Could not generate non-consecutive balanced positions")


def verify_output_xlsx(path: str):
    """Tự kiểm định file .xlsx đã lưu cả qua openpyxl lẫn kiểm tra trực tiếp xl/styles.xml."""
    wb = openpyxl.load_workbook(path)
    assert wb.sheetnames == ["Template Import Quiz", "Huong dan"], f"Unexpected sheets: {wb.sheetnames}"
    ws = wb["Template Import Quiz"]
    assert ws.max_row == 46, f"Expected 46 rows, got {ws.max_row}"
    assert ws.max_column == 14, f"Expected 14 cols, got {ws.max_column}"

    diffs = collections.Counter()
    ans_pos = collections.Counter()
    pos_seq = []
    max_ratio = 0.0
    seen_stems = set()

    for r in range(2, 47):
        stem = ws.cell(r, 1).value
        qtype = ws.cell(r, 2).value
        pts = ws.cell(r, 3).value
        cat = ws.cell(r, 4).value
        diff = ws.cell(r, 5).value
        opts = [ws.cell(r, c).value for c in range(6, 10)]
        is_corr = ws.cell(r, 10).value
        exps = [ws.cell(r, c).value for c in range(11, 15)]

        assert stem not in seen_stems, f"Row {r}: duplicate stem"
        seen_stems.add(stem)
        assert qtype == "SINGLE_CHOICE", f"Row {r}: bad type {qtype}"
        assert isinstance(pts, int) and pts == 1, f"Row {r}: bad points {pts!r}"
        assert cat == "BAI_MOI", f"Row {r}: bad category {cat}"
        assert isinstance(diff, int) and diff in (10, 11, 6), f"Row {r}: bad difficulty {diff!r}"
        assert isinstance(is_corr, int) and is_corr in (1, 2, 3, 4), f"Row {r}: bad isCorrect {is_corr!r}"

        for col_idx in (3, 5, 10):
            nf = ws.cell(r, col_idx).number_format
            assert nf == "0.00", f"Row {r} col {col_idx}: expected number_format '0.00', got {nf!r}"

        lens = [len(str(o).strip()) for o in opts]
        ratio = max(lens) / min(lens)
        max_ratio = max(max_ratio, ratio)
        assert ratio <= 1.35, f"Row {r}: ratio {ratio:.2f} > 1.35"

        # Verify explanations match is_corr
        wrong_exps = set()
        for idx_o in range(4):
            if idx_o + 1 == is_corr:
                assert exps[idx_o].startswith("Đúng. Vì "), f"Row {r}: correct exp mismatch"
            else:
                assert exps[idx_o].startswith("Sai. Vì "), f"Row {r}: wrong exp mismatch"
                wrong_exps.add(exps[idx_o].strip().lower())
        assert len(wrong_exps) == 3, f"Row {r}: duplicate wrong explanations"

        diffs[diff] += 1
        ans_pos[is_corr] += 1
        pos_seq.append(is_corr)

    for i in range(2, len(pos_seq)):
        assert not (pos_seq[i] == pos_seq[i - 1] == pos_seq[i - 2]), f"3 consecutive identical answers at Q{i+1}"
    assert diffs == {10: 18, 11: 15, 6: 12}, f"Wrong difficulty dist: {diffs}"
    for k in (1, 2, 3, 4):
        assert 10 <= ans_pos[k] <= 13, f"Unbalanced answer position {k}: {ans_pos[k]}"

    # Inspect raw XML in xlsx (xl/styles.xml + xl/worksheets/sheet1.xml)
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path, "r") as zf:
        styles_root = ET.fromstring(zf.read("xl/styles.xml"))
        sheet1_root = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))

    cell_xfs = list(styles_root.find("m:cellXfs", ns))
    used_style_ids = set()
    for cell_el in sheet1_root.findall(".//m:sheetData/m:row/m:c", ns):
        ref = cell_el.attrib.get("r", "")
        m = re.match(r"^([A-Z]+)(\d+)$", ref)
        if m and m.group(1) in ("C", "E", "J") and int(m.group(2)) >= 2:
            s_idx = int(cell_el.attrib["s"])
            used_style_ids.add(s_idx)

    assert used_style_ids, "No style ids found for C, E, J data cells"
    for s_idx in used_style_ids:
        xf = cell_xfs[s_idx]
        num_fmt_id = xf.attrib.get("numFmtId")
        apply_nf = xf.attrib.get("applyNumberFormat")
        assert num_fmt_id == "2", f"Style {s_idx}: expected numFmtId='2', got {num_fmt_id!r}"
        assert apply_nf == "1", f"Style {s_idx}: expected applyNumberFormat='1', got {apply_nf!r}"

    print("[VERIFY PASS 100%]")
    print(f"  - File            : {path}")
    print(f"  - Sheets          : {wb.sheetnames}")
    print(f"  - Rows x Cols     : {ws.max_row} x {ws.max_column} (1 header + 45 questions)")
    print(f"  - Difficulty dist : {dict(sorted(diffs.items()))}")
    print(f"  - Answer pos dist : {dict(sorted(ans_pos.items()))} (no 3 consecutive)")
    print(f"  - Max length ratio: {max_ratio:.2f} (<= 1.35)")
    print(f"  - XML styles C/E/J: style_ids={sorted(used_style_ids)} -> numFmtId='2', applyNumberFormat='1'")


def main():
    assert len(QUESTIONS) == 45, f"Expected 45 questions, got {len(QUESTIONS)}"
    diff_counts = collections.Counter(q[0] for q in QUESTIONS)
    assert diff_counts == {10: 18, 11: 15, 6: 12}, f"Wrong difficulty distribution: {diff_counts}"

    # 1. Mandatory backup of existing file before overwriting
    if os.path.exists(TARGET_PATH):
        os.makedirs(os.path.dirname(BAK_PATH), exist_ok=True)
        shutil.copy2(TARGET_PATH, BAK_PATH)
        print(f"[BACKUP OK] Saved original to: {BAK_PATH}")

    # 2. Load official 14-column template (preserves 'Template Import Quiz' & 'Huong dan')
    wb = openpyxl.load_workbook(TEMPLATE_PATH)
    assert "Template Import Quiz" in wb.sheetnames and "Huong dan" in wb.sheetnames
    ws = wb["Template Import Quiz"]

    # Capture template row 2 styles
    row2_styles = []
    for c in range(1, 15):
        cell = ws.cell(2, c)
        row2_styles.append({
            "font": copy.copy(cell.font),
            "fill": copy.copy(cell.fill),
            "border": copy.copy(cell.border),
            "alignment": copy.copy(cell.alignment),
        })

    # Clear template sample rows
    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row - 1)

    positions = generate_balanced_positions(45, seed=20261044)
    rng = random.Random(20261044)

    for idx, (diff, stem, corr_opt, corr_exp, wrongs) in enumerate(QUESTIONS, 1):
        assert len(wrongs) == 3, f"Q{idx}: expected 3 distractors"
        check_text_clean(stem, f"Q{idx} stem")
        check_text_clean(corr_opt, f"Q{idx} corr_opt")
        check_text_clean(corr_exp, f"Q{idx} corr_exp")
        assert corr_exp.startswith("Đúng. Vì "), f"Q{idx} corr_exp prefix"

        wrong_exps = set()
        for wi, (wo, we) in enumerate(wrongs, 1):
            check_text_clean(wo, f"Q{idx} wrong_opt {wi}")
            check_text_clean(we, f"Q{idx} wrong_exp {wi}")
            assert we.startswith("Sai. Vì "), f"Q{idx} wrong_exp {wi} prefix"
            wrong_exps.add(we.strip().lower())
        assert len(wrong_exps) == 3, f"Q{idx}: duplicate wrong explanations!"

        # Check length ratio <= 1.35
        all_opts_raw = [corr_opt] + [w[0] for w in wrongs]
        lens = [len(o.strip()) for o in all_opts_raw]
        ratio = max(lens) / min(lens)
        if ratio > 1.35:
            raise ValueError(f"Q{idx} length ratio {ratio:.2f} > 1.35 | lens={lens} | opts={all_opts_raw}")

        # Place correct option at target position (1..4) and shuffle distractors
        target_pos = positions[idx - 1]
        wrongs_shuffled = list(wrongs)
        rng.shuffle(wrongs_shuffled)

        ordered_pairs = []
        w_iter = iter(wrongs_shuffled)
        for p in range(1, 5):
            if p == target_pos:
                ordered_pairs.append((corr_opt.strip(), corr_exp.strip()))
            else:
                ordered_pairs.append(next(w_iter))

        r = idx + 1
        row_vals = [
            stem.strip(),
            "SINGLE_CHOICE",
            1,
            "BAI_MOI",
            int(diff),
            ordered_pairs[0][0],
            ordered_pairs[1][0],
            ordered_pairs[2][0],
            ordered_pairs[3][0],
            int(target_pos),
            ordered_pairs[0][1],
            ordered_pairs[1][1],
            ordered_pairs[2][1],
            ordered_pairs[3][1],
        ]

        for c_idx, val in enumerate(row_vals, 1):
            cell = ws.cell(r, c_idx, value=val)
            st = row2_styles[c_idx - 1]
            cell.font = copy.copy(st["font"])
            cell.fill = copy.copy(st["fill"])
            cell.border = copy.copy(st["border"])
            cell.alignment = copy.copy(st["alignment"])
            if c_idx in (3, 5, 10):
                cell.number_format = "0.00"

    for col_letter in ("C", "E", "J"):
        ws.column_dimensions[col_letter].number_format = "0.00"

    os.makedirs(os.path.dirname(TARGET_PATH), exist_ok=True)
    wb.save(TARGET_PATH)

    # Patch xl/styles.xml in-memory (no temp files in output directory) so Excel Ribbon
    # recognizes numFmtId="2" ('0.00' - Number) with applyNumberFormat="1".
    buf = io.BytesIO()
    ET.register_namespace("", "http://schemas.openxmlformats.org/spreadsheetml/2006/main")
    with zipfile.ZipFile(TARGET_PATH, "r") as zin, zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "xl/styles.xml":
                sroot = ET.fromstring(data)
                ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
                xfs = sroot.find("m:cellXfs", ns)
                if xfs is not None:
                    for xf in xfs:
                        if xf.attrib.get("numFmtId") and xf.attrib.get("numFmtId") != "0":
                            xf.set("applyNumberFormat", "1")
                data = ET.tostring(sroot, encoding="utf-8", xml_declaration=True)
            zout.writestr(item, data)
    with open(TARGET_PATH, "wb") as fout:
        fout.write(buf.getvalue())

    verify_output_xlsx(TARGET_PATH)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
build_s02_exit_quiz_45q.py
================================================================================
Xây dựng ngân hàng 45 câu Exit Quiz (Session Quiz) chuẩn LMS K26 (14 cột phẳng
+ sheet 'Huong dan' từ learning_material/resources/Exit quiz template.xlsx)
cho SKL104 - Kỹ năng thuyết trình - Session 02: Kỹ thuật mở đầu thu hút và triển khai thân bài.

Cơ cấu chuẩn:
- 18 câu Vận dụng (difficulty = 10)
- 15 câu Phân tích & chẩn đoán lỗi (difficulty = 11)
- 12 câu Sáng tạo & thiết kế giải pháp (difficulty = 6)
- Tất cả 45 câu độc lập 100%, bám sát L01, L02 & BTTH Session 02,
  tỷ lệ độ dài 4 phương án <= 1.35, 4 giải thích riêng biệt, 0 từ cấm, 0 emoji,
  0 ngoặc lồng nhau, cột points/difficulty/isCorrect định dạng Number ('0.00' / numFmtId="2")
  và patch applyNumberFormat="1" trong xl/styles.xml.
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import collections
import copy
import os
import random
import re
import shutil
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
TEMPLATE_PATH = os.path.join(ROOT, "learning_material/resources/Exit quiz template.xlsx")
TARGET_PATH = os.path.join(
    ROOT,
    "Học liệu đầu ra/QTKD K25/SKL104 - Kỹ năng thuyết trình/Session 02 - Kỹ thuật mở đầu thu hút và triển khai thân bài/Quiz/SKL104_S02_Exit_Quiz.xlsx",
)
BAK_PATH = os.path.join(
    ROOT,
    "backups/output_bak/learning_material/output/pms/QTKD K25/SKL104 - Kỹ năng thuyết trình/Session 02 - Kỹ thuật mở đầu thu hút và triển khai thân bài/Quiz/SKL104_S02_Exit_Quiz.xlsx",
)

FORBIDDEN_WORDS = [
    "nhồi nhét", "một cách", "vô cùng", "cực kỳ", "hoàn hảo", "tuyệt đối",
    "chìa khóa vàng", "tối ưu hóa", "đột phá", "toàn diện", "thần kỳ",
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát", "tàn khốc", "đẫm máu",
    "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát", "đốt tiền",
    "toang", "siêu nhanh", "mới toanh", "trong tích tắc", "mổ xẻ", "giải phẫu",
    "nhức nhối", "rơi rụng", "ép khách", "ép mua", "ảo tưởng", "học vẹt",
    "sống còn", "sinh tử", "tê liệt", "bỏ bê", "thần tốc", "chắp vá",
    "xả kho", "chợ rao vặt", "sao chép nguyên xi", "chăm chăm", "viển vông",
    "bơm thêm tiền", "hóc búa", "vụng về", "tối thượng", "bùng nổ",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U0001F1E0-\U0001F1FF"
    "]+",
    flags=re.UNICODE,
)

NESTED_PAREN_RE = re.compile(r"\([^()]*\([^()]*\)[^()]*\)")


def check_text_clean(text: str, label: str) -> None:
    low = text.lower()
    for fw in FORBIDDEN_WORDS:
        if fw in low:
            raise ValueError(f"[{label}] Contains forbidden word '{fw}': {text}")
    if EMOJI_RE.search(text):
        raise ValueError(f"[{label}] Contains emoji: {text}")
    if NESTED_PAREN_RE.search(text):
        raise ValueError(f"[{label}] Contains nested parentheses: {text}")
    if "sai. đúng." in low or "đúng. sai." in low:
        raise ValueError(f"[{label}] Contains double prefix: {text}")


# Mỗi phần tử: (difficulty, stem, correct_opt, correct_exp, [(wrong_opt, wrong_exp), ...3])
QUESTIONS = [
    # ==========================================================================
    # PHẦN 1: 18 CÂU VẬN DỤNG (difficulty = 10)
    # ==========================================================================
    (
        10,
        "Trước khi trình bày đề tài ứng dụng tìm phòng trọ an toàn cho tân sinh viên trong 5 phút, Minh muốn đánh trúng nỗi lo lắng thường nhật của khán giả ngay từ câu đầu tiên. Kỹ thuật mở đầu nào phù hợp nhất?",
        "Problem Hook: gọi thẳng nỗi bất an bị lừa tiền cọc và gặp phòng trọ kém an toàn mà tân sinh viên đối mặt",
        "Đúng. Vì Problem Hook đi thẳng vào điểm nghẽn và nỗi lo thực tế của người nghe, khiến họ lập tức chú ý để tìm lời giải.",
        [
            ("Data Hook: đọc danh sách dài các nghị định quản lý nhà ở để chứng minh nền tảng pháp lý của đề tài", "Sai. Vì Data Hook cần một con số thống kê ngắn gọn, tương phản mạnh chứ không phải liệt kê văn bản pháp lý khô khan."),
            ("Story Hook: kể tường tận quá trình bốn thành viên quen nhau và thống nhất chọn tên ứng dụng trong hai tuần", "Sai. Vì câu chuyện hậu trường lập nhóm không chạm tới nỗi lo thực tế của tân sinh viên khi đi thuê trọ."),
            ("Question Hook: hỏi khán phòng xem mọi người có muốn nghe bài thuyết trình dài năm phút của nhóm hay không", "Sai. Vì câu hỏi mang tính thủ tục xã giao này không kích thích tư duy hay đánh trúng vấn đề thiết thực của người nghe."),
        ],
    ),
    (
        10,
        "Một nhóm sinh viên chuẩn bị bảo vệ dự án học thuật về ứng dụng cảnh báo tin nhắn lừa đảo trước hội đồng giám khảo cần bằng chứng khách quan. Cách mở đầu nào vận dụng đúng kỹ thuật Data Hook?",
        "Đưa ra một con số thống kê bất ngờ, xác thực và gắn trực tiếp với tỷ lệ sinh viên từng gặp cuộc gọi lừa đảo",
        "Đúng. Vì Data Hook tạo cú hích nhận thức bằng con số tương phản mạnh, có nguồn rõ ràng và kết nối thẳng tới vấn đề hội đồng quan tâm.",
        [
            ("Đưa ra bảng số liệu gồm hai mươi chỉ số kỹ thuật của hệ thống máy chủ ngay trên trang chiếu đầu tiên", "Sai. Vì bảng hai mươi chỉ số gây quá tải thông tin ngay phút đầu và không tạo được một điểm nhấn nhận thức sắc nét."),
            ("Ước lượng cảm tính rằng hầu hết mọi người trong hội trường đều từng nghe nói về công nghệ trí tuệ nhân tạo", "Sai. Vì nhận định ước lượng chung chung thiếu con số xác thực và không tạo ra độ tương phản mạnh cho người nghe."),
            ("Trích dẫn số liệu doanh thu toàn cầu của ngành điện thoại di động dù không liên quan tới hành vi lừa đảo", "Sai. Vì số liệu trong Data Hook phải gắn trực tiếp với chủ đề bài nói; con số lệch trọng tâm sẽ khiến khán giả hụt hẫng."),
        ],
    ),
    (
        10,
        "Tại buổi sinh hoạt câu lạc bộ có 80 sinh viên khá trầm lắng vào cuối chiều, Lan muốn chuyển trạng thái khán giả từ nghe thụ động sang tư duy chủ động ngay trong 20 giây đầu. Phương án nào vận dụng đúng Question Hook?",
        "Đặt câu hỏi tình huống gần gũi buộc khán giả tự suy nghĩ cách phản ứng trong mười giây trước khi nghe giải pháp",
        "Đúng. Vì Question Hook kích hoạt phản xạ tự trả lời trong não bộ người nghe, kéo họ tham gia tương tác tư duy ngay từ giây đầu.",
        [
            ("Đọc câu hỏi định nghĩa lý thuyết từ giáo trình rồi tự trả lời ngay lập tức mà không dừng lại tương tác", "Sai. Vì câu hỏi định nghĩa sách giáo khoa khô khan và tự trả lời ngay không khơi gợi sự tò mò hay tương tác chủ động."),
            ("Đặt liên tiếp năm câu hỏi kiểm tra kiến thức chuyên sâu khiến sinh viên ngại phát biểu vì sợ trả lời sai", "Sai. Vì hỏi dồn dập mang tính khảo bài sẽ tạo áp lực tâm lý phòng vệ thay vì khuấy động hứng thú của khán phòng."),
            ("Hỏi khán giả xem âm thanh micro đã rõ chưa và kích thước chữ trên màn chiếu có đủ lớn để đọc hay không", "Sai. Vì đây chỉ là câu hỏi kiểm tra kỹ thuật hậu cần trước giờ nói, không phải móc câu dẫn nhập vào nội dung chính."),
        ],
    ),
    (
        10,
        "Khi giới thiệu dự án cộng đồng hỗ trợ sinh viên năm nhất hòa nhập môi trường đại học, Nam chọn mở đầu bằng Story Hook. Cách triển khai nào đáp ứng đúng chuẩn mực của kỹ thuật này?",
        "Kể tình huống ngắn khoảng 35 giây về một tân sinh viên suýt bỏ học vì áp lực, có nhân vật và xung đột rõ ràng",
        "Đúng. Vì Story Hook chuẩn mực cần ngắn gọn trong 30–45 giây, có nhân vật cụ thể và xung đột cảm xúc để tạo sự đồng cảm nhanh.",
        [
            ("Kể chi tiết toàn bộ hành trình bốn năm đại học của bản thân kéo dài ba phút để tạo sự gần gũi với lớp", "Sai. Vì kể chuyện dài ba phút vi phạm giới hạn 30–45 giây của Story Hook và làm hụt thời gian cho phần giải pháp phía sau."),
            ("Kể một mẩu chuyện hài hước đang thịnh hành trên mạng xã hội để chọc cười rồi mới chuyển sang chủ đề chính", "Sai. Vì câu chuyện hài không gắn với xung đột của dự án sẽ gây cảm giác lạc đề và đứt mạch cảm xúc khi vào nội dung."),
            ("Liệt kê tóm tắt tiểu sử của năm thành viên sáng lập dự án kèm thành tích học tập nổi bật ở trường phổ thông", "Sai. Vì liệt kê tiểu sử cá nhân thiếu kịch tính xung đột và không giúp khán giả thấy mình trong câu chuyện được kể."),
        ],
    ),
    (
        10,
        "Trong công thức kết nối 3 nhịp cho 60 giây mở đầu (Hook → Bridge → Thông điệp trung tâm), vai trò cốt lõi của nhịp thứ hai (Bridge – khoảng 20 giây) là gì?",
        "Chỉ rõ mối liên hệ giữa móc câu vừa nêu với lợi ích hoặc rủi ro thiết thực của chính khán giả đang lắng nghe",
        "Đúng. Vì câu cầu nối (Bridge) trả lời câu hỏi ngầm 'Tại sao vấn đề này quan trọng với tôi ngay lúc này?' trước khi chốt thông điệp.",
        [
            ("Giới thiệu đầy đủ họ tên, mã số sinh viên, tên giảng viên hướng dẫn và bố cục bốn chương của bài báo cáo", "Sai. Vì thủ tục hành chính dài dòng làm nguội năng lượng của Hook và không giải thích lý do khán giả cần quan tâm."),
            ("Trình bày toàn bộ quy trình kỹ thuật và các tính năng phụ của sản phẩm để chứng minh năng lực thực hiện", "Sai. Vì chi tiết kỹ thuật thuộc phần Thân bài; đưa quá sớm ở giây thứ 20 sẽ khiến phần mở đầu nặng nề và mất trọng tâm."),
            ("Giải thích lý do nhóm chọn đề tài này và kể lại các khó khăn phát sinh trong quá trình thu thập dữ liệu", "Sai. Vì Bridge phải đặt khán giả làm trung tâm về lợi ích hoặc rủi ro của họ, không xoay quanh câu chuyện nội bộ của nhóm."),
        ],
    ),
    (
        10,
        "Một sinh viên có tổng thời lượng thuyết trình 5 phút trên lớp về chủ đề quản lý thời gian cá nhân. Theo chuẩn mực quản trị thời lượng mở đầu, toàn bộ 3 nhịp (Hook, Bridge, Thông điệp) nên kéo dài bao lâu?",
        "Trong khoảng 45 đến 60 giây, tương đương khoảng 100 đến 120 từ để giữ trọn năng lượng và đủ giờ cho thân bài",
        "Đúng. Vì phần mở đầu cần gọn trong 45–60 giây (tối đa 15–20% bài nói, khoảng 100–120 từ) để tạo ấn tượng mà không cháy giáo án.",
        [
            ("Trong khoảng 2 phút đến 2 phút 30 giây để khán giả có đủ thời gian làm quen với phong cách của người nói", "Sai. Vì dành gần một nửa bài nói 5 phút cho phần mở đầu sẽ làm mất cân đối cấu trúc và buộc phải nói lướt phần giải pháp."),
            ("Chỉ khoảng 5 đến 10 giây gồm một lời chào ngắn gọn rồi lập tức chuyển thẳng sang phân tích bảng số liệu", "Sai. Vì 5–10 giây không đủ triển khai đủ 3 nhịp Hook – Bridge – Thông điệp, khiến người nghe bị đẩy vào số liệu đột ngột."),
            ("Khoảng 3 phút để kể kỹ câu chuyện trải nghiệm cá nhân rồi dùng 2 phút cuối đọc nhanh các gạch đầu dòng", "Sai. Vì chiếm tới 60% thời lượng cho phần dẫn nhập sẽ triệt tiêu không gian lập luận và minh chứng ở phần thân bài."),
        ],
    ),
    (
        10,
        "Ngay trước lượt thuyết trình dự án trên lớp, Hùng gặp sự cố nhỏ về máy chiếu khiến nhóm bắt đầu muộn 2 phút và bản thân khá hồi hộp. Cách bắt đầu nào giữ vững uy tín của diễn giả tốt nhất?",
        "Bước lên vị trí, dừng lại hai giây mỉm cười, giao tiếp ánh mắt với khán phòng và đi thẳng vào câu Hook đã luyện",
        "Đúng. Vì giữ bình tĩnh, tạo điểm dừng hai giây và vào thẳng Hook giúp thể hiện phong thái chuyên nghiệp, không tự hạ thấp uy tín.",
        [
            ("Dành một phút xin lỗi thầy cô vì sự cố máy chiếu và thú nhận mình đang rất run nên mong cả lớp thông cảm", "Sai. Vì mở màn bằng lời thanh minh và tự hạ thấp sẽ làm giảm ngay niềm tin của khán giả vào chất lượng bài nói phía sau."),
            ("Giải thích chi tiết nguyên nhân hỏng dây cáp chuyển đổi và phê bình khâu chuẩn bị kỹ thuật của phòng học", "Sai. Vì phàn nàn về thiết bị làm mất thời gian vàng 60 giây đầu tiên và tạo bầu không khí tiêu cực trong khán phòng."),
            ("Bắt đầu bằng câu quen thuộc 'Trong thời đại công nghệ 4.0 hiện nay' trong lúc vẫn cúi xuống chỉnh sửa tài liệu", "Sai. Vì vừa nói câu sáo rỗng vừa cúi mặt chỉnh tài liệu khiến khán giả mất kết nối ánh mắt và giảm hứng thú ngay lập tức."),
        ],
    ),
    (
        10,
        "Trong kịch bản 60 giây mở đầu cho ứng dụng học ngoại ngữ giao tiếp, sinh viên đã nói Hook: '70% sinh viên học tiếng Anh 7 năm vẫn ngại mở lời trong 30 giây phỏng vấn'. Câu nào phù hợp nhất làm nhịp Bridge tiếp theo?",
        "Khoảng trống giao tiếp đó đang khiến chính chúng ta đánh mất nhiều cơ hội thực tập tốt ngay từ năm ba đại học",
        "Đúng. Vì câu này nối trực tiếp con số ở Hook sang rủi ro và quyền lợi sát sườn của chính sinh viên đang ngồi trong khán phòng.",
        [
            ("Nhóm chúng tôi gồm bốn thành viên đã khảo sát hai trăm sinh viên trong hai tuần để thiết kế giao diện ứng dụng", "Sai. Vì câu này nhảy sang kể quy trình làm việc của nhóm thay vì chỉ ra lý do người nghe phải quan tâm tới vấn đề."),
            ("Theo từ điển học thuật, kỹ năng giao tiếp ngoại ngữ bao gồm bốn thành phần nghe, nói, đọc và viết cơ bản", "Sai. Vì đưa định nghĩa sách giáo khoa làm nguội ngay sức hút vừa tạo được từ con số thống kê ở nhịp Hook."),
            ("Phần tiếp theo của bài thuyết trình sẽ gồm ba mục lớn là thực trạng, thiết kế tính năng và kế hoạch triển khai", "Sai. Vì liệt kê mục lục hành chính chưa trả lời được câu hỏi 'Vấn đề này ảnh hưởng gì đến tôi?' trong tâm trí người nghe."),
        ],
    ),
    (
        10,
        "Khi muốn bảo vệ quan điểm rằng 'Việc tự ghi chú tóm tắt bằng lời của mình giúp sinh viên nhớ bài lâu hơn chép nguyên văn slide', cấu trúc lập luận nào phù hợp nhất?",
        "Công thức PREP: khẳng định quan điểm trước, giải thích cơ chế ghi nhớ, đưa dẫn chứng thử nghiệm rồi chốt lại",
        "Đúng. Vì PREP là công thức phù hợp nhất để khẳng định và bảo vệ trực diện một quan điểm, nguyên tắc hành động hoặc lợi thế nổi bật.",
        [
            ("Kể một câu chuyện cảm xúc dài hai phút rồi kết thúc mà không cần nêu rõ quan điểm cốt lõi cho người nghe", "Sai. Vì chỉ kể chuyện mà không chốt quan điểm, lý lẽ và bằng chứng khiến luận điểm thiếu tính chặt chẽ và khó ghi nhớ."),
            ("Liệt kê bảy phương pháp học tập khác nhau với thời lượng ngang nhau để khán giả tự lựa chọn theo sở thích", "Sai. Vì dàn trải quá nhiều phương pháp khiến bài nói thiếu trọng tâm và không bảo vệ sắc nét quan điểm chính đang nêu."),
            ("Đọc nguyên văn ba đoạn trích dài từ sách tâm lý học mà không liên hệ với ví dụ học tập thực tế của sinh viên", "Sai. Vì trích dẫn hàn lâm thiếu lý giải ngắn gọn và ví dụ gần gũi sẽ làm giảm tính thuyết phục trong bài thuyết trình ngắn."),
        ],
    ),
    (
        10,
        "Trong công thức PREP cho luận điểm 'Luyện tập nói trước gương 10 phút mỗi ngày giúp giảm rõ rệt lỗi ậm ừ khi thuyết trình', câu nào đóng vai trò đúng bước E (Example)?",
        "Thử nghiệm trên 30 sinh viên lớp kỹ năng cho thấy nhóm luyện tập 10 phút mỗi ngày giảm 60% từ đệm sau hai tuần",
        "Đúng. Vì đây là minh chứng thực tế có số liệu kiểm chứng cụ thể, chứng minh trực tiếp cho hiệu quả của phương pháp vừa giải thích.",
        [
            ("Luyện tập nói trước gương mười phút mỗi ngày là thói quen đơn giản nhưng mang lại cải thiện rõ rệt nhất", "Sai. Vì đây là câu khẳng định luận điểm cốt lõi (Point), chưa phải ví dụ hay số liệu minh chứng thực tế."),
            ("Quan sát trực tiếp khẩu hình và nhịp thở giúp não bộ sớm phát hiện thói quen ngập ngừng để tự điều chỉnh", "Sai. Vì đây là phần phân tích cơ chế và lý do (Reason) giải thích tại sao việc luyện tập lại có tác dụng."),
            ("Do đó, mỗi sinh viên nên duy trì khung giờ luyện nói ngắn cố định trước gương ngay từ tuần học đầu tiên", "Sai. Vì đây là câu chốt lại kết luận và kêu gọi hành động (Point cuối), không phải dữ kiện minh họa."),
        ],
    ),
    (
        10,
        "Một nhóm sinh viên trình bày dự án giải quyết tình trạng ùn tắc thang máy tại tòa nhà giảng đường vào giờ chuyển tiết. Mô hình phát triển luận điểm nào giúp chứng minh phương án xử lý tận gốc nhất?",
        "Mô hình Vấn đề → Nguyên nhân → Giải pháp → Minh chứng để bóc tách gốc rễ trước khi đề xuất phương án điều phối",
        "Đúng. Vì mô hình này chuyên dùng để tháo gỡ bất cập vận hành thực tiễn, bảo đảm giải pháp đánh đúng vào nguyên nhân gốc rễ.",
        [
            ("Liệt kê trực tiếp năm biện pháp xử phạt sinh viên đi thang máy mà không cần phân tích vì sao xảy ra ùn tắc", "Sai. Vì nhảy thẳng sang giải pháp mà bỏ qua bước phân tích nguyên nhân sẽ khiến đề xuất mang tính áp đặt và dễ xử lý phần ngọn."),
            ("Trình bày lịch sử phát triển của hệ thống thang máy trong các tòa nhà cao tầng từ trước đến nay theo năm", "Sai. Vì thông tin lịch sử chung chung không giúp giải quyết điểm nghẽn vận hành cụ thể tại tòa nhà giảng đường."),
            ("Chỉ nêu một khẩu hiệu kêu gọi sinh viên tự giác đi thang bộ kèm hình ảnh minh họa mà không có số liệu thử nghiệm", "Sai. Vì thiếu phân tích nguyên nhân và thiếu minh chứng kiểm nghiệm sẽ khiến người nghe nghi ngờ tính khả thi của đề xuất."),
        ],
    ),
    (
        10,
        "Khi triển khai luận điểm theo mô hình Vấn đề → Nguyên nhân → Giải pháp → Minh chứng cho dự án cải thiện tỷ lệ đọc tài liệu trước giờ học, phát biểu nào thuộc đúng bước Nguyên nhân?",
        "Khảo sát 180 sinh viên cho thấy 72% bỏ đọc vì tài liệu quá dài và không có câu hỏi định hướng trọng tâm",
        "Đúng. Vì dữ kiện này chỉ rõ căn nguyên hành vi dẫn tới tình trạng sinh viên không đọc bài trước khi lên lớp.",
        [
            ("Hiện có tới 68% sinh viên đến lớp chưa từng mở bài đọc chuẩn bị, khiến giờ thảo luận nhóm diễn ra trầm lắng", "Sai. Vì đây là mô tả thực trạng và hệ quả đang diễn ra, thuộc bước Vấn đề của mô hình."),
            ("Nhóm đề xuất tóm tắt mỗi bài đọc thành bản đồ ý chính dài một trang kèm ba câu hỏi gợi mở trước buổi học", "Sai. Vì đây là phương án can thiệp cụ thể nhằm xử lý điểm nghẽn, thuộc bước Giải pháp."),
            ("Sau ba tuần áp dụng thử ở hai lớp học phần, tỷ lệ sinh viên đọc trước tài liệu đã tăng từ 32% lên 79%", "Sai. Vì đây là kết quả đo lường thực tế chứng minh hiệu quả can thiệp, thuộc bước Minh chứng."),
        ],
    ),
    (
        10,
        "Trong bài thuyết trình 6 phút về kế hoạch tổ chức Ngày hội Hướng nghiệp của khoa theo ba chặng chuẩn bị (Trước sự kiện → Trong ngày diễn ra → Sau sự kiện), cách sắp xếp luận điểm nào phù hợp nhất?",
        "Sắp xếp theo trình tự thời gian qua ba giai đoạn nối tiếp để khán giả dễ theo dõi lộ trình triển khai thực tế",
        "Đúng. Vì trình tự thời gian (Giai đoạn 1 → Giai đoạn 2 → Giai đoạn 3) là lựa chọn tự nhiên và rõ ràng nhất cho lộ trình tổ chức dự án.",
        [
            ("Sắp xếp ngẫu nhiên các đầu việc theo thứ tự bảng chữ cái tên thành viên phụ trách để bảo đảm công bằng", "Sai. Vì sắp xếp theo tên thành viên làm xáo trộn tiến trình sự kiện, khiến người nghe khó hình dung mạch triển khai."),
            ("Đưa hoạt động tổng kết sau sự kiện lên nói đầu tiên, sau đó quay lại khâu truyền thông rồi mới nêu kịch bản ngày hội", "Sai. Vì đảo ngược trình tự thời gian không cần thiết sẽ gây rối mạch tư duy khi khán giả theo dõi một kế hoạch vận hành."),
            ("Gộp tất cả mười lăm đầu việc nhỏ của cả ba chặng thành một danh sách dài duy nhất không phân tách giai đoạn", "Sai. Vì liệt kê dàn trải quá nhiều đầu việc không phân nhóm sẽ làm khán giả quá tải và không nắm được cột mốc chính."),
        ],
    ),
    (
        10,
        "Một sinh viên trình bày dự án xây dựng phòng tự học thông minh trước hội đồng trường theo 3 luận điểm độc lập: Thiết kế không gian, Chi phí vận hành và Trải nghiệm sinh viên. Đây là cách sắp xếp theo trình tự nào?",
        "Trình tự theo từng khía cạnh độc lập, không trùng lắp để bao quát rõ các góc nhìn đánh giá của hội đồng",
        "Đúng. Vì ba luận điểm tách bạch rõ ràng theo ba khía cạnh (không gian, chi phí, trải nghiệm), giúp hội đồng dễ theo dõi và đánh giá.",
        [
            ("Trình tự thời gian từ quá khứ đến hiện tại và tương lai nhằm mô tả lịch sử hình thành thư viện của nhà trường", "Sai. Vì ba luận điểm này không đại diện cho các mốc thời gian nối tiếp mà là các phương diện song song của dự án."),
            ("Trình tự kể chuyện cảm xúc gồm mở đầu, cao trào xung đột và kết thúc có hậu theo cấu trúc phim ngắn", "Sai. Vì cấu trúc này phân tách các khía cạnh đánh giá logic, không đi theo tuyến diễn biến kịch tính của một câu chuyện."),
            ("Trình tự ngẫu hứng tùy theo câu hỏi phát sinh của khán giả trong suốt quá trình trình bày phần thân bài", "Sai. Vì bài thuyết trình đã thiết kế sẵn ba trục khía cạnh rõ ràng trước khi lên nói, không phải ứng biến ngẫu hứng."),
        ],
    ),
    (
        10,
        "Sau khi trình bày xong Luận điểm 1 về tính năng tiết kiệm thời gian của ứng dụng ghi chú bài giảng, Thảo muốn chuyển sang Luận điểm 2 về khả năng đồng bộ học nhóm bằng kỹ thuật chuyển ý bổ sung tăng tiến. Câu nào chuẩn nhất?",
        "Không chỉ giúp mỗi cá nhân ghi chú nhanh hơn, ứng dụng còn giải quyết bài toán chia sẻ tài liệu học nhóm đồng bộ",
        "Đúng. Vì câu chuyển ý gồm đủ hai vế: chốt lại giá trị của ý cũ (ghi chú nhanh) và mở rộng tăng tiến sang ý mới (chia sẻ học nhóm).",
        [
            ("Phần trình bày về tính năng ghi chú của mình đến đây là hết, sau đây xin chuyển sang phần hai về học nhóm", "Sai. Vì đây là lối chuyển ý máy móc, cụt lủn theo kiểu đọc mục lục, không tạo được sự liên kết tư duy giữa hai luận điểm."),
            ("Tiếp theo trên màn chiếu là trang số sáu nói về tính năng đồng bộ nhóm mà đội kỹ thuật mới cập nhật hôm qua", "Sai. Vì chỉ thông báo số trang chiếu và chi tiết hậu trường, thiếu vế chốt giá trị ý cũ để dẫn dắt mượt mà sang ý mới."),
            ("Như vậy ứng dụng ghi chú rất tiện lợi, còn bây giờ chúng ta hãy tạm quên phần vừa rồi để xem tính năng khác", "Sai. Vì cụm từ 'tạm quên phần vừa rồi' tự cắt đứt mạch liên kết logic giữa hai luận điểm trong cùng một bài nói."),
        ],
    ),
    (
        10,
        "Trong bài thuyết trình nhóm, Minh vừa hoàn thành phần phân tích các rào cản khiến sinh viên bỏ dở khóa học trực tuyến. Để chuyển sang phần giải pháp của bạn Hoa bằng kiểu chuyển ý nhân – quả, Minh nên nói câu nào?",
        "Chính từ ba rào cản thiếu lộ trình và thiếu phản hồi vừa nêu, nhóm xây dựng mô hình cố vấn học tập mà Hoa sẽ trình bày",
        "Đúng. Vì câu này tóm gọn nguyên nhân ở phần cũ và chỉ rõ quan hệ nhân – quả dẫn thẳng sang giải pháp của thành viên kế tiếp.",
        [
            ("Phần một của Minh đã xong rồi, bây giờ xin nhường micro lại cho bạn Hoa lên trình bày phần hai của nhóm", "Sai. Vì lối bàn giao cụt lủn này làm bài thuyết trình nhóm bị chia cắt rời rạc thành từng mảng cá nhân không ăn khớp."),
            ("Các bạn vừa nghe xong phần thực trạng, còn tính khả thi thế nào thì lát nữa bạn Hoa sẽ giải thích thêm", "Sai. Vì không tóm lược giá trị cốt lõi của phần vừa nói và thiếu cầu nối nhân – quả dẫn sang giải pháp tiếp theo."),
            ("Thực trạng học trực tuyến hiện nay khá phức tạp, sau đây mời mọi người cùng xem các trang chiếu tiếp theo của Hoa", "Sai. Vì nhận xét chung chung và không liên kết trực tiếp những rào cản vừa phân tích với giải pháp sắp giới thiệu."),
        ],
    ),
    (
        10,
        "Để minh chứng cho luận điểm 'Giảm ánh sáng xanh trước khi ngủ giúp sinh viên cải thiện chất lượng giấc ngủ', sinh viên cần chọn ví dụ đạt cả 3 tiêu chí kiểm định (Đúng trọng tâm, Đáng tin cậy, Gần gũi). Lựa chọn nào tốt nhất?",
        "Trích kết quả khảo sát có nguồn rõ ràng trên 120 sinh viên ký túc xá và quy đổi mức cải thiện ra thêm 45 phút ngủ sâu mỗi đêm",
        "Đúng. Vì minh chứng này bám đúng luận điểm, có nguồn khảo sát minh bạch và quy đổi thành con số 45 phút ngủ sâu rất dễ hình dung.",
        [
            ("Kể rằng bản thân nghe một người bạn nói tắt điện thoại sớm sẽ giúp tỉnh táo hơn mà không có số liệu kiểm chứng", "Sai. Vì lời kể truyền miệng thiếu nguồn kiểm chứng nên không đạt tiêu chí đáng tin cậy trước người nghe."),
            ("Đưa biểu đồ sản lượng tiêu thụ điện thoại thông minh toàn cầu giai đoạn 2015–2024 với nhiều thuật ngữ kỹ thuật màn hình", "Sai. Vì số liệu sản lượng bán điện thoại không chứng minh trực tiếp cho chất lượng giấc ngủ, vi phạm tiêu chí đúng trọng tâm."),
            ("Nêu hàng loạt chỉ số biến thiên bước sóng nanomet và nồng độ hormone dạng thập phân phức tạp không có hình ảnh so sánh", "Sai. Vì dữ liệu quá hàn lâm và khô khan khiến khán giả sinh viên khó hình dung ý nghĩa thực tế đối với đời sống."),
        ],
    ),
    (
        10,
        "Trong hoạt động diễn tập tại lớp (BTTH Session 02), mỗi sinh viên trình bày đoạn Mở đầu (45–60 giây) và 01 luận điểm PREP (60–90 giây) trước nhóm. Khi đóng vai bạn học nhận xét chéo, cách góp ý nào đúng chuẩn?",
        "Đánh giá riêng hai tiêu chí: lực hút và cầu nối của Mở đầu, và độ chặt chẽ bốn bước cùng minh chứng của luận điểm PREP",
        "Đúng. Vì BTTH Session 02 yêu cầu nhận xét chéo theo đúng 2 tiêu chí độc lập để bạn học biết chính xác cần chỉnh sửa ở khâu nào.",
        [
            ("Chỉ nhận xét chung rằng bạn nói tự tin, giọng to rõ và trang phục lịch sự để động viên tinh thần là đủ", "Sai. Vì nhận xét cảm tính chung chung không chỉ ra được chất lượng kỹ thuật của câu Hook, Bridge hay bốn bước PREP."),
            ("Chỉ tập trung chấm lỗi chính tả trên bộ slide Session 01 mà không cần ghi chép nhận xét về kịch bản lời nói", "Sai. Vì trọng tâm thực hành Session 02 là kịch bản lời nói mở đầu và lập luận PREP, không phải rà soát lại slide cũ."),
            ("Góp ý ngắn gọn bằng cách cho một điểm số tổng quát mà không tách riêng nhận xét cho phần mở đầu và thân bài", "Sai. Vì gộp chung thành một điểm tổng không giúp người trình bày phân biệt được lỗi nằm ở phần Hook hay phần lập luận."),
        ],
    ),

    # ==========================================================================
    # PHẦN 2: 15 CÂU PHÂN TÍCH & CHẨN ĐOÁN LỖI (difficulty = 11)
    # ==========================================================================
    (
        11,
        "Trong buổi thi ý tưởng sinh viên, Tuấn bước lên sân khấu và nói: 'Em xin chào ban giám khảo, hôm nay trời mưa nên nhóm đến hơi trễ, slide cũng vừa sửa đêm qua nên có gì sai sót mong thầy cô bỏ qua. Phần 1 là khái niệm an ninh mạng...'. Sau 45 giây, nửa khán phòng bấm điện thoại. Nguyên nhân cốt lõi nhất là gì?",
        "Mở đầu bằng lời chào công thức, lời thanh minh tự hạ thấp uy tín và định nghĩa khô khan làm đánh mất 60 giây vàng",
        "Đúng. Vì lời xin lỗi làm sụt giảm độ tin cậy ngay lập tức, còn định nghĩa sách giáo khoa không kích hoạt được hứng thú trong 60 giây đầu.",
        [
            ("Chủ đề an ninh mạng quá khó hiểu nên sinh viên trong hội trường không thể quan tâm dù diễn giả mở đầu ra sao", "Sai. Vì chính chủ đề này hoàn toàn có thể thu hút mạnh nếu mở đầu bằng tình huống mất tiền do lừa đảo cuộc gọi Deepfake."),
            ("Thời gian 45 giây mở đầu của Tuấn quá ngắn nên khán phòng chưa kịp ổn định trật tự để bắt đầu lắng nghe", "Sai. Vì 45–60 giây chính là khung thời lượng vàng của phần mở đầu; vấn đề nằm ở nội dung thanh minh và định nghĩa khô khan."),
            ("Tuấn chưa giới thiệu đầy đủ tên từng thành viên trong nhóm và giảng viên hướng dẫn trước khi vào phần một", "Sai. Vì đọc danh sách hành chính dài dòng ở đầu bài càng làm tăng sự nhàm chán và lãng phí cửa sổ chú ý ban đầu."),
        ],
    ),
    (
        11,
        "Một sinh viên mở đầu bài thuyết trình 5 phút về ứng dụng tiết kiệm điện ký túc xá bằng câu: 'Trong thời đại công nghệ 4.0 hiện nay, năng lượng đóng vai trò rất quan trọng đối với sự phát triển của nhân loại'. Lỗi nhận thức nào thể hiện rõ nhất ở câu mở đầu này?",
        "Dùng lối mở đầu chung chung, sáo rỗng theo thói quen văn mẫu mà bất kỳ bài thuyết trình nào cũng lắp vào được",
        "Đúng. Vì câu đại ngôn vô thưởng vô phạt không tạo được điểm cắt thực tế hay sự liên kết cảm xúc cụ thể với người nghe.",
        [
            ("Dùng quá nhiều số liệu thống kê chuyên sâu khiến người nghe bị choáng ngợp ngay trong hai mươi giây đầu tiên", "Sai. Vì câu mở đầu trên hoàn toàn không chứa con số thống kê nào mà chỉ là một phát biểu lý thuyết chung chung."),
            ("Kể một câu chuyện cá nhân quá dài chiếm gần nửa thời lượng khiến phần thân bài bị thiếu thời gian trình bày", "Sai. Vì đây chỉ là một câu đại ngôn ngắn sáo rỗng chứ không phải lỗi sa đà kể chuyện dài dòng."),
            ("Đưa ra một câu hỏi tu từ quá khó khiến khán giả trong phòng cảm thấy bị khảo bài và ngại tương tác", "Sai. Vì câu mở đầu này là câu trần thuật chung chung, không sử dụng kỹ thuật đặt câu hỏi tương tác."),
        ],
    ),
    (
        11,
        "Trong bài thuyết trình 5 phút về giải pháp phân loại rác tại trường, Mai kể một câu chuyện cá nhân rất cảm động nhưng kéo dài tới 2 phút 15 giây (chiếm 45% bài nói), khiến phần giải pháp phía sau phải nói lướt vội vàng. Mai đã mắc lỗi nào?",
        "Sa đà vào chi tiết phụ làm phần mở đầu quá dài, phá vỡ giới hạn 45–60 giây (tối đa 15–20% tổng bài nói)",
        "Đúng. Vì phần mở đầu dù hấp dẫn cũng chỉ nên gọn trong 45–60 giây để bảo toàn thời lượng trọng tâm cho lập luận và giải pháp.",
        [
            ("Chọn sai hoàn toàn kỹ thuật Story Hook vì chủ đề môi trường chỉ được phép dùng số liệu thống kê Data Hook", "Sai. Vì Story Hook vẫn rất hiệu quả cho dự án cộng đồng nếu được kiểm soát gọn trong 30–45 giây và đi thẳng vào xung đột."),
            ("Thiếu lời chào hỏi lễ phép và phần tự giới thiệu bản thân trước khi bắt đầu kể câu chuyện trải nghiệm cá nhân", "Sai. Vì thêm lời chào dài dòng càng kéo giãn thời lượng mở đầu, làm trầm trọng hơn tình trạng cháy giáo án."),
            ("Kể câu chuyện có yếu tố cảm xúc trong khi thuyết trình học thuật chỉ nên trình bày thuần túy định nghĩa khô khan", "Sai. Vì kết nối cảm xúc là ưu điểm của Story Hook; sai lầm của Mai nằm ở việc không kiểm soát dung lượng thời gian."),
        ],
    ),
    (
        11,
        "Khi mở đầu bài thuyết trình về phương pháp ghi chép Cornell cho sinh viên, Đức kể một chuyện cười về trận bóng đá tối qua khiến cả lớp cười ồ lên, sau đó nói ngay: 'Còn bây giờ mình xin trình bày cách ghi chép Cornell'. Hạn chế lớn nhất của cách mở đầu này là gì?",
        "Móc câu không liên quan đến chủ đề và thiếu câu cầu nối (Bridge), khiến khán giả bị hẫng khi chuyển sang nội dung chính",
        "Đúng. Vì Hook lệch chủ đề không dẫn được tới vấn đề trung tâm, tạo cảm giác bị đánh lừa cảm xúc và gãy mạch tư duy.",
        [
            ("Tạo ra tiếng cười đầu giờ trong lớp học đại học là điều không phù hợp với môi trường thuyết trình học thuật", "Sai. Vì sự hài hước tự nhiên hoàn toàn có ích nếu gắn trực tiếp với nỗi đau hoặc trải nghiệm liên quan tới chủ đề bài nói."),
            ("Đức đã dành quá nhiều thời gian cho bước chốt thông điệp trung tâm nên không còn thời gian giới thiệu tác giả Cornell", "Sai. Vì Đức chuyển thẳng sang tên đề tài mà thiếu cầu nối logic từ câu chuyện ban đầu, chứ không phải nói dài về thông điệp."),
            ("Câu chuyện bóng đá chưa kèm theo bảng số liệu tỷ số chi tiết để tăng độ tin cậy theo tiêu chuẩn Data Hook", "Sai. Vì vấn đề cốt lõi là câu chuyện không ăn nhập với chủ đề ghi chép học tập, thêm số liệu bóng đá càng làm lạc đề hơn."),
        ],
    ),
    (
        11,
        "So sánh hai câu mở đầu cho cùng dự án ứng dụng học nhóm: Câu A nêu '82% sinh viên thú nhận từng mất tập trung sau 15 phút tự học một mình ở phòng trọ'; Câu B nêu 'Bạn sẽ làm gì nếu còn 48 giờ nữa thi cuối kỳ mà vẫn chưa ôn nổi chương đầu tiên?'. Nhận định nào phân tích đúng nhất?",
        "Câu A là Data Hook đánh vào nhận thức bằng con số tương phản; Câu B là Question Hook kích hoạt phản xạ tự trả lời",
        "Đúng. Vì Câu A sử dụng con số khảo sát cụ thể tạo cú hích logic, còn Câu B đặt câu hỏi tình huống buộc người nghe tự tư duy.",
        [
            ("Câu A là Story Hook kể về hoàn cảnh sinh viên ở trọ; Câu B là Data Hook vì có chứa con số 48 giờ trước kỳ thi", "Sai. Vì Câu A dùng tỷ lệ thống kê (Data Hook) không có nhân vật kể chuyện, còn Câu B dùng câu hỏi tương tác (Question Hook)."),
            ("Cả Câu A và Câu B đều là lối mở đầu chung chung sáo rỗng vì chưa giới thiệu tên ứng dụng ngay trong câu đầu tiên", "Sai. Vì cả hai câu đều sắc nét, đánh trúng trải nghiệm sinh viên; tên ứng dụng sẽ được chốt tự nhiên ở nhịp Thông điệp sau Bridge."),
            ("Câu A chỉ phù hợp với khán giả là học sinh phổ thông; Câu B chỉ được phép dùng khi báo cáo trước hội đồng đầu tư", "Sai. Vì Data Hook rất mạnh trước hội đồng cần bằng chứng, còn Question Hook phù hợp khuấy động tương tác ở nhiều nhóm khán giả."),
        ],
    ),
    (
        11,
        "Trong tâm lý học nhận thức ứng dụng vào thuyết trình, vì sao 30 đến 60 giây đầu tiên lại có sức ảnh hưởng lớn đến toàn bộ buổi nói chuyện phía sau?",
        "Hiệu ứng ấn tượng ban đầu định hình thái độ tiếp nhận và quyết định việc não bộ tiết Dopamine để tập trung chú ý",
        "Đúng. Vì ấn tượng trong 30–60 giây đầu quyết định mức độ tin cậy và sự tập trung nhận thức mà khán giả dành cho phần thân bài.",
        [
            ("Khán giả thường chỉ nhớ duy nhất phần mở đầu và quên sạch toàn bộ giải pháp trình bày trong phần thân bài", "Sai. Vì phần thân bài mới là trọng tâm thuyết phục; mở đầu tốt giúp giữ khán giả ở lại trạng thái tập trung để tiếp thu thân bài."),
            ("Quy định thuyết trình buộc diễn giả phải đọc xong toàn bộ số liệu minh chứng của dự án ngay trong phút đầu tiên", "Sai. Vì phút đầu tiên chỉ gồm Hook – Bridge – Thông điệp cốt lõi, còn minh chứng chi tiết được triển khai ở phần thân bài."),
            ("Não bộ người nghe chỉ hoạt động tối đa trong một phút đầu rồi tự động ngừng tiếp nhận mọi thông tin kế tiếp", "Sai. Vì người nghe vẫn tiếp thu tốt ở phần sau nếu diễn giả giữ được mạch lập luận chặt chẽ và chuyển ý mượt mà."),
        ],
    ),
    (
        11,
        "Một diễn giả mở đầu bằng Data Hook rất ấn tượng về tỷ lệ sinh viên thiếu ngủ do thức khuya lướt mạng, nhưng ngay câu sau lại nói: 'Đó là lý do nhóm chọn đề tài đồng hồ báo thức thông minh', bỏ qua bước giải thích ảnh hưởng đến người nghe. Diễn giả đã làm suy yếu mắt xích nào trong công thức 3 nhịp?",
        "Làm suy yếu nhịp Bridge (Cầu nối) vì chưa chỉ rõ vấn đề đó tác động trực tiếp thế nào tới hiệu suất học tập của khán giả",
        "Đúng. Vì thiếu nhịp Bridge gắn con số với lợi ích hoặc rủi ro của chính người nghe, thông điệp giải pháp phía sau bị xuất hiện đột ngột.",
        [
            ("Làm suy yếu nhịp Hook vì con số thống kê về giấc ngủ không đủ sức gây chú ý đối với đối tượng sinh viên đại học", "Sai. Vì đề bài đã nêu Data Hook rất ấn tượng; điểm hụt nằm ở bước kết nối giữa số liệu đó với sản phẩm giải pháp."),
            ("Làm suy yếu nhịp Thông điệp trung tâm vì diễn giả đã tiết lộ tên sản phẩm quá sớm trước khi sang phần kết luận", "Sai. Vì công thức 3 nhịp yêu cầu chốt Thông điệp trung tâm ngay ở cuối 60 giây đầu để định hướng toàn bài nói."),
            ("Làm suy yếu phần tài liệu tham khảo vì diễn giả chưa đọc đầy đủ tên tác giả và năm xuất bản ngay trong câu mở đầu", "Sai. Vì dẫn nguồn chi tiết kiểu danh mục tham khảo đặt cuối bài hoặc chú thích nhỏ, không phải nguyên nhân hụt mạch ở giây 20."),
        ],
    ),
    (
        11,
        "Trong buổi thuyết trình nhóm về giảm rác thải nhựa, thành viên thứ nhất chỉ nói: 'Chúng ta cần ngừng dùng cốc nhựa dùng một lần để bảo vệ môi trường xanh sạch đẹp' rồi dừng lại chuyển slide. Lỗi lập luận nào đang xảy ra ở phần thân bài?",
        "Nêu luận điểm suông dạng khẩu hiệu, thiếu hoàn toàn lý lẽ giải thích (Reason) và minh chứng thực tế (Example)",
        "Đúng. Vì chỉ hô khẩu hiệu mà không giải thích vì sao và không có số liệu/ví dụ kiểm chứng khiến luận điểm hoàn toàn thiếu sức nặng.",
        [
            ("Dùng sai mô hình lập luận vì đề tài môi trường bắt buộc phải kể chuyện cảm động thay vì nêu quan điểm trực diện", "Sai. Vì một quan điểm về môi trường hoàn toàn có thể trình bày sắc bén bằng công thức PREP nếu có đủ lý lẽ và dẫn chứng."),
            ("Chưa sử dụng nhiều thuật ngữ hóa học phức tạp về cấu trúc nhựa để thể hiện trình độ nghiên cứu của nhóm", "Sai. Vì thêm thuật ngữ khó hiểu không thay thế được cấu trúc lập luận có lý do rõ ràng và dẫn chứng cụ thể."),
            ("Trình bày quá nhiều luận điểm trong một trang chiếu khiến khán giả không theo kịp tốc độ chuyển nội dung", "Sai. Vì người nói mới chỉ nêu duy nhất một câu khẩu hiệu đơn lẻ chứ không phải nhồi quá nhiều luận điểm."),
        ],
    ),
    (
        11,
        "Nhóm của Hùng thấy tỷ lệ phân loại rác đúng tại hành lang giảng đường chỉ đạt 15%, nên lập tức đề xuất mua thêm 30 thùng rác mới đắt tiền mà không khảo sát xem vì sao sinh viên vứt nhầm. Sai lầm tư duy cốt lõi của nhóm là gì?",
        "Nhảy cóc từ hiện tượng (Vấn đề) sang Giải pháp theo cảm tính, bỏ qua bước phân tích Nguyên nhân gốc rễ",
        "Đúng. Vì nếu nguyên nhân gốc nằm ở nhãn dán khó đọc trong 3 giây ra chơi chứ không phải thiếu thùng, mua thêm thùng sẽ chỉ xử lý phần ngọn.",
        [
            ("Chưa đưa phần Minh chứng lên trình bày trước phần Vấn đề để tạo sự tò mò ngay từ đầu phần thân bài", "Sai. Vì trong mô hình giải quyết bài toán, Minh chứng đi sau Giải pháp để chứng minh hiệu quả can thiệp, không đặt trước Vấn đề."),
            ("Không áp dụng kỹ thuật Question Hook vào giữa phần thân bài để kiểm tra mức độ tập trung của giảng viên", "Sai. Vì thiếu hụt ở đây là lỗ hổng logic trong cấu trúc lập luận (thiếu Nguyên nhân), không phải thiếu câu hỏi khuấy động."),
            ("Đưa ra mức tỷ lệ 15% quá thấp khiến ban giám khảo cảm thấy thực trạng nhà trường bị mô tả tiêu cực", "Sai. Vì nêu đúng thực trạng 15% là bước Vấn đề cần thiết; sai lầm là không bóc tách căn nguyên trước khi chọn giải pháp."),
        ],
    ),
    (
        11,
        "Trong bài thuyết trình nhóm 3 người, thành viên A kết thúc phần của mình bằng câu: 'Phần của mình đến đây là hết rồi, tiếp theo mời bạn B lên nói phần 2 nhé'. Tác động tiêu cực rõ nhất của câu nói này là gì?",
        "Gây đứt gãy dòng chảy tư duy, bộc lộ sự chia việc rời rạc và khiến khán giả mất liên kết giữa hai luận điểm",
        "Đúng. Vì câu bàn giao cụt lủn thiếu cả vế chốt giá trị ý cũ lẫn vế mở đường ý mới, biến bài nói thành các mảnh ghép rời rạc.",
        [
            ("Vi phạm quy định thời lượng vì câu bàn giao này kéo dài hơn hai mươi giây làm chậm tiến độ của bạn B", "Sai. Vì câu nói này rất ngắn, vấn đề của nó không phải do dài mà do thiếu tính liên kết logic hai chiều."),
            ("Làm lộ trước toàn bộ nội dung bí mật mà bạn B chuẩn bị trình bày ở phần thứ hai trước ban giám khảo", "Sai. Vì câu nói thậm chí không hề đề cập đến mối liên hệ hay nội dung trọng tâm nào của phần thứ hai."),
            ("Thể hiện sự thiếu tôn trọng vì thành viên A chưa đọc đầy đủ họ tên và mã số sinh viên của bạn B", "Sai. Vì đọc tên hành chính không tạo nên mạch chuyển ý; điều cần thiết là câu cầu nối liên kết nội dung giữa hai phần."),
        ],
    ),
    (
        11,
        "Một bài thuyết trình dài 5 phút về chủ đề 'Ứng dụng AI hỗ trợ sinh viên ôn thi' được thiết kế gồm 7 luận điểm lớn ở phần thân bài, mỗi luận điểm nói khoảng 30 giây. Hệ quả dễ thấy nhất của cấu trúc này là gì?",
        "Nội dung bị dàn trải nông cạn, không đủ thời gian phân tích lý lẽ hay minh chứng khiến người nghe không nhớ ý chính",
        "Đúng. Vì bài 5–7 phút chỉ nên có tối đa 2–3 luận điểm trọng tâm; ôm 7 luận điểm buộc người nói liệt kê lướt qua mà thiếu chiều sâu.",
        [
            ("Khán giả sẽ đánh giá cao sự chuẩn bị công phu vì bài nói đề cập được nhiều khía cạnh hơn các nhóm khác", "Sai. Vì liệt kê 7 ý trong 5 phút gây quá tải nhận thức và khiến không có luận điểm nào đủ sức thuyết phục."),
            ("Diễn giả sẽ dư thừa nhiều thời gian ở cuối bài nên phải kéo dài phần hỏi đáp để lấp đầy khung năm phút", "Sai. Vì nhồi 7 luận điểm thường gây nói vội hoặc cháy giờ thay vì dư thời gian."),
            ("Bài thuyết trình đạt chuẩn cấu trúc PREP vì mỗi luận điểm chỉ cần ba mươi giây là đủ bốn bước lập luận", "Sai. Vì một luận điểm PREP chuẩn có đủ lý lẽ và minh chứng thực tế cần khoảng 60–90 giây, không thể nén đủ trong 30 giây."),
        ],
    ),
    (
        11,
        "Để chứng minh hiệu quả của chương trình 'Đổi vỏ chai lấy cây xanh', diễn giả đưa ra minh chứng: 'Mình tin chắc chương trình này sẽ thay đổi hoàn toàn nhận thức của toàn bộ sinh viên trong trường vì ai cũng thích cây xanh'. Minh chứng này vi phạm tiêu chí kiểm định nào rõ rệt nhất?",
        "Vi phạm tiêu chí Đáng tin cậy vì chỉ là suy đoán cảm tính phóng đại, không có số liệu khảo sát hay kết quả thử nghiệm",
        "Đúng. Vì minh chứng tin cậy đòi hỏi dữ liệu có nguồn gốc rõ ràng hoặc kết quả thử nghiệm minh bạch, không thể dựa trên niềm tin chủ quan.",
        [
            ("Vi phạm tiêu chí Gần gũi vì hình ảnh cây xanh và vỏ chai nhựa quá xa lạ với đời sống sinh viên đại học", "Sai. Vì cây xanh và vỏ chai nhựa rất quen thuộc; lỗ hổng lớn nhất là phát biểu hoàn toàn thiếu bằng chứng kiểm chứng."),
            ("Vi phạm tiêu chí Đúng trọng tâm vì câu nói đang đề cập sang một lĩnh vực tài chính không liên quan tới dự án", "Sai. Vì câu nói vẫn xoay quanh chương trình đổi vỏ chai lấy cây xanh, nhưng thiếu cơ sở dữ liệu xác thực."),
            ("Vi phạm quy định về thời lượng vì minh chứng này quá dài, chiếm quá một nửa thời gian của luận điểm PREP", "Sai. Vì câu nói rất ngắn gọn, lỗi của nó nằm ở việc phóng đại cảm tính thay vì đưa ra bằng chứng khách quan."),
        ],
    ),
    (
        11,
        "Khi trình bày luận điểm về lợi ích tài chính của việc tự nấu ăn cho sinh viên, diễn giả lại kể dài dòng câu chuyện đi du lịch Đà Lạt cùng gia đình và khen ẩm thực địa phương rất ngon. Minh chứng này mắc lỗi nào trong 3 tiêu chí kiểm định?",
        "Vi phạm tiêu chí Đúng trọng tâm vì câu chuyện lan man sang trải nghiệm du lịch, không chứng minh cho lợi ích tiết kiệm chi phí",
        "Đúng. Vì mọi ví dụ trong thân bài phải phục vụ trực tiếp cho luận điểm đang bảo vệ; kể chuyện lạc đề sẽ làm loãng sức thuyết phục.",
        [
            ("Vi phạm tiêu chí Gần gũi vì sinh viên đại học không có hứng thú với các câu chuyện về du lịch và ẩm thực", "Sai. Vì chủ đề du lịch khá gần gũi, nhưng nó hoàn toàn không chứng minh được việc tự nấu ăn giúp tiết kiệm chi phí."),
            ("Vi phạm quy định không được dùng ví dụ từ trải nghiệm cá nhân trong phần thân bài thuyết trình kỹ năng mềm", "Sai. Vì trải nghiệm cá nhân vẫn dùng rất tốt nếu chứng minh trực tiếp cho luận điểm đang nói (ví dụ sổ chi tiêu tự nấu ăn 1 tháng)."),
            ("Vi phạm bước chốt lại luận điểm (Point cuối) vì diễn giả quên đặt câu hỏi tu từ cho cả lớp cùng trả lời", "Sai. Vì lỗi cốt lõi ở đây là chọn ví dụ lệch trọng tâm ở bước Example, không phải thiếu câu hỏi tu từ."),
        ],
    ),
    (
        11,
        "So sánh trọng tâm tư duy giữa công thức PREP và mô hình Vấn đề → Nguyên nhân → Giải pháp → Minh chứng trong phần thân bài, nhận định nào chính xác nhất?",
        "PREP đi thẳng từ kết luận rồi giải thích và minh họa; mô hình kia đi từ bất cập hiện hữu, truy tìm gốc rễ rồi mới đưa giải pháp",
        "Đúng. Vì PREP phù hợp bảo vệ quan điểm/lợi thế bằng cách chốt Point ngay đầu, còn mô hình 4 bước kia tập trung giải mã và tháo gỡ bài toán thực tiễn.",
        [
            ("PREP chỉ dùng cho phần mở đầu 60 giây của bài thuyết trình; mô hình bốn bước kia chỉ dùng cho phần kết luận", "Sai. Vì cả hai đều là công thức phát triển luận điểm cho phần Thân bài, không phải cấu trúc của Mở đầu hay Kết luận."),
            ("PREP không cần sử dụng ví dụ hay số liệu thực tế; mô hình bốn bước kia bắt buộc phải có số liệu tài chính doanh nghiệp", "Sai. Vì bước E trong PREP chính là Example (ví dụ, số liệu thực tế), và mô hình kia cũng dùng minh chứng thực tiễn đa dạng."),
            ("Hai mô hình thực chất là một và chỉ khác nhau ở tên gọi tiếng Anh với tiếng Việt nên có thể thay thế tùy ý mọi lúc", "Sai. Vì hai mô hình có điểm xuất phát tư duy khác nhau (từ Kết luận vs từ Hiện trạng bất cập) nên phù hợp với mục tiêu lập luận khác nhau."),
        ],
    ),
    (
        11,
        "Trong một buổi bảo vệ dự án cải tiến căng-tin trường, diễn giả nói: 'Giải pháp đặt món trước qua mã QR đã giúp rút ngắn một nửa thời gian xếp hàng. Vậy chi phí vận hành hệ thống này lấy từ đâu và có làm tăng giá suất ăn không? Hãy cùng xem phần tiếp theo'. Kỹ thuật chuyển ý nào vừa được áp dụng và tác dụng của nó là gì?",
        "Chuyển ý bằng câu hỏi dẫn dắt: vừa chốt gọn giá trị ý cũ vừa kích thích sự tò mò tự nhiên để mở sang bài toán chi phí",
        "Đúng. Vì câu chuyển ý kết hợp vế tóm lược hiệu quả (rút ngắn thời gian) với câu hỏi đúng mối bận tâm kế tiếp của người nghe (chi phí, giá bán).",
        [
            ("Chuyển ý bổ sung tăng tiến: dùng để nhắc lại lời cảm ơn khán giả và kết thúc toàn bộ bài thuyết trình tại đây", "Sai. Vì đây là câu hỏi dẫn dắt sang luận điểm mới về chi phí ngay trong phần thân bài, không phải lời kết thúc bài nói."),
            ("Chuyển ý nhân – quả: chứng minh rằng việc rút ngắn thời gian xếp hàng là nguyên nhân trực tiếp làm tăng giá suất ăn", "Sai. Vì câu hỏi không khẳng định tăng giá mà nêu lên băn khoăn phổ biến của khán giả để dẫn sang phần phân tích chi phí."),
            ("Chuyển ý cụt lủn: vì diễn giả đặt câu hỏi cho khán giả mà không tự trả lời ngay lập tức ở cùng một trang chiếu", "Sai. Vì đặt câu hỏi dẫn dắt rồi mở sang phần tiếp theo để giải đáp chính là kỹ thuật tạo dòng chảy liên kết rất chuyên nghiệp."),
        ],
    ),

    # ==========================================================================
    # PHẦN 3: 12 CÂU SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6)
    # ==========================================================================
    (
        6,
        "Bạn cần thiết kế lại 60 giây mở đầu cho dự án 'Ứng dụng ghép xe đi học an toàn cho sinh viên' thay cho câu mở đầu cũ 'Hôm nay nhóm em xin trình bày về ứng dụng ghép xe'. Phương án thiết kế 3 nhịp (Hook → Bridge → Thông điệp) nào sắc bén nhất?",
        "Nêu con số 65% sinh viên tốn hơn 1 giờ kẹt xe mỗi ngày → Chỉ ra áp lực chi phí và an toàn khi đi một mình → Chốt giải pháp ghép xe xác thực thẻ sinh viên",
        "Đúng. Vì kịch bản đi đủ 3 nhịp liên hoàn: Data Hook sắc nét → Bridge chạm đúng nỗi đau chi phí/an toàn của khán giả → Core Message rõ giải pháp.",
        [
            ("Chào hỏi từng giảng viên trong hội đồng → Giới thiệu quê quán từng thành viên nhóm → Đọc tên ứng dụng và mục lục bốn chương", "Sai. Vì kịch bản này thuần thủ tục hành chính, thiếu móc câu thu hút và không nêu được lý do khán giả cần quan tâm."),
            ("Kể chuyện ba phút về lịch sử ngành giao thông công cộng → Nêu định nghĩa kinh tế chia sẻ → Mời hội đồng xem giao diện đăng nhập", "Sai. Vì phần dẫn quá dài, nặng lý thuyết định nghĩa và không tạo được cầu nối trực tiếp đến lợi ích của người nghe."),
            ("Đặt câu hỏi vui về giá xăng tuần này → Kể chuyện hài về việc đi học muộn → Hẹn đến phần cuối mới tiết lộ tên và chức năng ứng dụng", "Sai. Vì thiếu nhịp chốt thông điệp trung tâm trong 60 giây đầu khiến khán giả không rõ mục tiêu cốt lõi của bài nói."),
        ],
    ),
    (
        6,
        "Khi chuẩn bị thuyết trình trước hội đồng giám khảo khó tính về dự án 'Trạm đổi bình nước cá nhân giảm cốc nhựa', bạn có một con số thô: 'Mỗi năm trường thải ra 180.000 chiếc cốc nhựa'. Cách thiết kế nào biến con số này thành Data Hook gần gũi và dễ hình dung nhất?",
        "Quy đổi 180.000 cốc nhựa thành hình ảnh xếp nối tiếp cao gấp hàng chục lần tòa nhà giảng đường chính của chính trường mình",
        "Đúng. Vì quy đổi con số khô khan sang vật chuẩn quen thuộc ngay trước mắt khán giả giúp tạo cú hích thị giác và cảm xúc mạnh mẽ.",
        [
            ("Giữ nguyên con số 180.000 rồi liệt kê thêm mười hai con số thập phân về trọng lượng nhựa theo từng tháng trong năm", "Sai. Vì đưa quá nhiều con số lẻ ngay phút mở đầu làm giảm độ sắc nét của điểm nhấn nhận thức và gây khó nhớ."),
            ("Bỏ con số 180.000 đi và thay bằng nhận định chung rằng lượng rác thải nhựa trong trường hiện nay đang ở mức khá cao", "Sai. Vì thay số liệu cụ thể bằng tính từ định tính chung chung sẽ làm mất hoàn toàn sức nặng thuyết phục của Data Hook."),
            ("So sánh 180.000 cốc nhựa với sản lượng nhựa công nghiệp toàn cầu tính theo đơn vị triệu tấn để tăng tính vĩ mô", "Sai. Vì so sánh với đơn vị triệu tấn toàn cầu khiến con số tại trường trở nên nhỏ bé và xa rời cảm nhận trực tiếp của khán giả."),
        ],
    ),
    (
        6,
        "Bạn có 45 giây để tạo Story Hook cho bài thuyết trình về 'Kỹ năng quản lý áp lực thi cử cho sinh viên năm nhất'. Kịch bản nào được thiết kế tối ưu về độ dài, xung đột và khả năng nối sang thông điệp?",
        "Kể gọn 35 giây về tân sinh viên trắng đêm ôn thi rồi quên bài trong phòng thi, sau đó nối ngay sang cách quản lý áp lực",
        "Đúng. Vì kịch bản kiểm soát chuẩn 35 giây, có nhân vật và cao trào xung đột chạm đúng trải nghiệm sinh viên, đồng thời dẫn mượt sang giải pháp.",
        [
            ("Kể chi tiết lịch học bận rộn suốt học kỳ một từ tháng chín đến tháng mười hai kèm tên từng môn học kéo dài hai phút rưỡi", "Sai. Vì câu chuyện quá dài, nhiều chi tiết phụ làm mất nhịp kịch tính và vượt xa giới hạn 30–45 giây của Story Hook."),
            ("Kể một câu chuyện ngụ ngôn cổ đại về con rùa và con thỏ rồi chuyển đột ngột sang giới thiệu lịch ôn thi đại học", "Sai. Vì câu chuyện quá quen thuộc kiểu sách giáo khoa và thiếu cầu nối cảm xúc sát thực với áp lực thi cử của sinh viên."),
            ("Đọc bản thống kê điểm trung bình của năm khóa sinh viên gần nhất rồi kết luận rằng áp lực thi cử là điều tất yếu", "Sai. Vì đây là cách trình bày dữ liệu khô khan chứ không phải thiết kế một câu chuyện có nhân vật và xung đột."),
        ],
    ),
    (
        6,
        "Ngay khi bước lên thuyết trình dự án cá nhân, bạn nhận thấy khán phòng vừa trải qua hai bài báo cáo dài đầy số liệu nên sinh viên đang khá mệt mỏi và mất tập trung. Phương án thiết kế 60 giây mở đầu nào phá băng hiệu quả nhất?",
        "Bắt đầu bằng Question Hook ngắn yêu cầu khán giả giơ tay phản hồi nhanh về một trải nghiệm chung, rồi bắc cầu sang thông điệp",
        "Đúng. Vì Question Hook kèm tương tác giơ tay nhẹ nhàng lập tức kéo khán giả ra khỏi trạng thái thụ động mệt mỏi và tập trung vào bài nói.",
        [
            ("Đọc chậm rãi bản định nghĩa khoa học dài một trăm chữ về khái niệm dự án để tạo không khí nghiêm túc trở lại", "Sai. Vì đọc định nghĩa dài trong lúc khán giả đang mệt sẽ khiến sự mất tập trung càng trầm trọng hơn."),
            ("Xin phép giảm âm lượng nói nhỏ lại để không làm phiền những sinh viên đang mệt mỏi hoặc cần nghỉ ngơi ở hàng ghế cuối", "Sai. Vì nói nhỏ và thiếu năng lượng sẽ đánh mất quyền kiểm soát sân khấu ngay từ những giây đầu tiên."),
            ("Chiếu ngay bảng tổng hợp năm mươi dòng số liệu khảo sát để chứng minh bài của mình có chiều sâu hơn hai bài trước", "Sai. Vì dồn thêm bảng số liệu dày đặc sau hai bài nặng số liệu sẽ gây quá tải thị giác và làm khán giả ngừng lắng nghe."),
        ],
    ),
    (
        6,
        "Một sinh viên viết nháp câu mở đầu: 'Hôm nay em rất run nhưng sẽ cố gắng trình bày đề tài Giảm lãng phí thực phẩm tại căng-tin. Thực phẩm rất quan trọng với đời sống con người'. Nếu biên tập lại thành Problem Hook chuẩn trong 60 giây, phương án nào tốt nhất?",
        "Bỏ lời tự nhận run và câu sáo rỗng; nêu cảnh khay cơm thừa bị đổ bỏ, nối tới chi phí sinh viên rồi chốt giải pháp khẩu phần",
        "Đúng. Vì phương án này loại bỏ cả hai lỗi (thanh minh + sáo rỗng) và tái cấu trúc thành trọn bộ 3 nhịp Problem Hook → Bridge → Core Message.",
        [
            ("Giữ nguyên lời mở đầu chân thành về việc bị run để tạo thiện cảm, chỉ thay câu thứ hai bằng một câu hỏi chào buổi sáng", "Sai. Vì giữ lời tự hạ thấp bản thân làm giảm độ tin cậy của diễn giả và câu hỏi chào xã giao vẫn không phải móc câu nội dung."),
            ("Xóa cả hai câu cũ và thay bằng việc đọc to tên đề tài cùng danh sách năm nguồn tài liệu tham khảo uy tín của bài", "Sai. Vì đọc tên đề tài và nguồn tham khảo không tạo được điểm chạm cảm xúc hay lý do cấp thiết khiến khán giả quan tâm."),
            ("Giữ câu thực phẩm quan trọng với con người rồi bổ sung thêm ba định nghĩa về dinh dưỡng học để bài nói thêm hàn lâm", "Sai. Vì mở rộng câu sáo rỗng bằng định nghĩa sách giáo khoa càng làm phần mở đầu dài dòng và xa rời vấn đề tại căng-tin."),
        ],
    ),
    (
        6,
        "Bạn phải thiết kế một kịch bản mở đầu dài đúng 110 từ (khoảng 50 giây) cho dự án 'Cố vấn học tập 1-1 cho sinh viên năm nhất' trước hai đối tượng khác nhau ở hai buổi: Buổi 1 gặp Hội đồng nhà trường, Buổi 2 gặp Tân sinh viên. Cách tùy biến Hook nào tối ưu nhất?",
        "Buổi 1 dùng Data Hook về tỷ lệ sinh viên năm nhất bị cảnh báo học vụ; Buổi 2 dùng Story Hook gần gũi về nỗi bỡ ngỡ kỳ thi đầu tiên",
        "Đúng. Vì hội đồng trường cần bằng chứng khách quan định lượng (Data Hook), còn tân sinh viên dễ đồng cảm nhất qua câu chuyện thực tế (Story Hook).",
        [
            ("Dùng chung một kịch bản chứa dày đặc chỉ số ngân sách đào tạo cho cả hai buổi để bảo đảm tính thống nhất văn bản", "Sai. Vì chỉ số ngân sách đào tạo không chạm tới nỗi lo trực tiếp của tân sinh viên, làm giảm sức hút ở Buổi 2."),
            ("Buổi 1 dùng câu chuyện hài hước đời thường không số liệu; Buổi 2 dùng bảng thống kê tỷ lệ thôi học năm năm liên tiếp", "Sai. Vì cách ghép này bị đảo ngược nhu cầu tiếp nhận của hai nhóm khán giả mục tiêu."),
            ("Cả hai buổi đều bỏ qua Hook để đi thẳng vào lịch phân công trực tư vấn hàng tuần nhằm tiết kiệm thời gian trình bày", "Sai. Vì bỏ qua Hook khiến cả hai nhóm khán giả thiếu động lực lắng nghe ngay trong 60 giây vàng ban đầu."),
        ],
    ),
    (
        6,
        "Trong phần thực hành viết 01 luận điểm PREP dài 75 giây cho đề tài 'Học nhóm 3–4 người hiệu quả hơn học nhóm 8–10 người', thiết kế nào thể hiện đầy đủ và chặt chẽ nhất 4 bước P → R → E → P?",
        "Chốt quy mô 3–4 người giúp ai cũng có vai trò (P) → Giải thích nhóm đông dễ ỷ lại (R) → Dẫn khảo sát 40 nhóm đồ án (E) → Chốt quy tắc (P)",
        "Đúng. Vì cấu trúc đi trọn 4 bước mạch lạc, bảo vệ trực diện quan điểm bằng cơ chế tâm lý rõ ràng và dẫn chứng sát thực tế sinh viên.",
        [
            ("Kể kỷ niệm một lần làm việc nhóm thất bại (E) → Than phiền về bạn cùng nhóm thiếu trách nhiệm (R) → Không đưa ra quy mô khuyến nghị cụ thể", "Sai. Vì thiếu câu khẳng định luận điểm cốt lõi ở đầu và cuối, biến lập luận thành lời phàn nàn cảm tính thiếu giải pháp."),
            ("Nêu quy mô 3–4 người là tốt nhất (P) → Lặp lại câu khẳng định đó ba lần bằng các từ đồng nghĩa khác nhau mà không đưa ví dụ thực tế", "Sai. Vì chỉ lặp lại khẳng định mà thiếu lý giải cơ chế (Reason) và bằng chứng kiểm chứng (Example) nên không thuyết phục."),
            ("Đưa ra bảng phân tích tám mô hình làm việc nhóm của các tập đoàn đa quốc gia rồi kết thúc khi hết 75 giây mà chưa chốt lại ý chính", "Sai. Vì dàn trải tám mô hình trong 75 giây làm vỡ cấu trúc PREP và bỏ quên bước tái khẳng định luận điểm cuối."),
        ],
    ),
    (
        6,
        "Nhóm bạn muốn đề xuất dự án 'Tủ sách trao đổi giáo trình cũ trực tuyến' giải quyết tình trạng sinh viên tốn nhiều tiền mua sách mới nhưng ít dùng lại. Thiết kế thân bài theo mô hình Vấn đề → Nguyên nhân → Giải pháp → Minh chứng nào có sức thuyết phục cao nhất?",
        "Nêu mức chi 1,2 triệu/năm cho sách ít dùng → Thiếu kênh trao đổi tin cậy → Nền tảng xác thực email trường → Thí điểm 150 giao dịch thành công",
        "Đúng. Vì giải pháp xác thực email trường đánh thẳng vào nguyên nhân thiếu kênh tin cậy, và có kết quả thí điểm định lượng kiểm chứng.",
        [
            ("Nêu giá sách hiện nay đắt → Kêu gọi nhà sách giảm giá 50% cho sinh viên → Chụp ảnh một kệ sách thư viện làm minh chứng cho bài nói", "Sai. Vì không phân tích nguyên nhân gốc rễ, giải pháp kêu gọi giảm giá thiếu tính khả thi và ảnh kệ sách không chứng minh hiệu quả."),
            ("Giới thiệu giao diện ứng dụng màu xanh bắt mắt → Liệt kê bảy chức năng phụ → Sau đó mới quay lại hỏi khán giả xem mua sách có đắt không", "Sai. Vì đảo ngược trình tự logic khi nói giải pháp trước khi xác lập vấn đề và nguyên nhân, làm giảm động lực tiếp nhận."),
            ("Chỉ nêu thực trạng sinh viên ngại mua sách → Trích dẫn hai câu danh ngôn về văn hóa đọc → Kết thúc mà chưa đề xuất cơ chế trao đổi cụ thể", "Sai. Vì thiếu cả giải pháp vận hành cụ thể lẫn minh chứng thử nghiệm thực tế để thuyết phục người nghe."),
        ],
    ),
    (
        6,
        "Trong bài thuyết trình nhóm 3 thành viên về dự án 'Bản đồ quán ăn an toàn quanh ký túc xá', thành viên 1 vừa xong phần Vấn đề & Nguyên nhân (sinh viên khó kiểm chứng vệ sinh qua đánh giá ảo), thành viên 2 chuẩn bị nói về Giải pháp (hệ thống đánh giá xác thực hóa đơn). Câu chuyển ý bắc cầu nào thiết kế tốt nhất để thành viên 1 bàn giao cho thành viên 2?",
        "Chính vì đánh giá ảo gây mất niềm tin như vừa phân tích, làm sao kiểm chứng quán ăn minh bạch? Bạn Minh sẽ nêu cơ chế xác thực hóa đơn ngay sau đây",
        "Đúng. Vì câu chuyển ý kết hợp mượt mà vế chốt ý cũ, câu hỏi dẫn dắt theo quan hệ nhân – quả và giới thiệu tự nhiên phần giải pháp của thành viên kế tiếp.",
        [
            ("Phần thực trạng của mình đến đây là kết thúc, cảm ơn các bạn đã lắng nghe, tiếp theo xin mời bạn Minh lên nói tiếp phần giải pháp", "Sai. Vì đây là lời bàn giao rập khuôn rời rạc, không tóm tắt giá trị phần cũ và không tạo mạch nối logic sang phần của Minh."),
            ("Như vậy quán ăn quanh ký túc xá rất nhiều vấn đề phức tạp, nhưng mọi thứ sẽ được bạn Minh giải quyết hết trong năm phút tiếp theo", "Sai. Vì cách nói phóng đại chung chung, không chốt đúng nguyên nhân cốt lõi (đánh giá ảo) để mở sang cơ chế xác thực."),
            ("Cảm ơn các bạn đã xem bốn trang chiếu của mình, bây giờ bạn Minh sẽ mở trang chiếu số năm để nói về tính năng kỹ thuật của ứng dụng", "Sai. Vì chỉ mô tả thao tác chuyển số trang chiếu, thiếu hoàn toàn cầu nối nội dung giữa hai phần của bài thuyết trình."),
        ],
    ),
    (
        6,
        "Bạn nhận được bản nháp bài thuyết trình 6 phút của một nhóm sinh viên gồm 6 ý rời rạc: (1) Lịch sử câu lạc bộ, (2) Chi phí tổ chức hội thảo, (3) Khảo sát nhu cầu sinh viên, (4) Danh sách diễn giả dự kiến, (5) Thiết kế poster truyền thông, (6) Phương án đo lường hiệu quả sau sự kiện. Cách tái cấu trúc nào tối ưu nhất để còn 3 luận điểm gọn gàng, dễ theo dõi?",
        "Gom thành 3 luận điểm: Nhu cầu từ khảo sát → Kế hoạch triển khai cốt lõi (diễn giả, truyền thông, chi phí) → Đo lường hiệu quả; bỏ phần lịch sử",
        "Đúng. Vì tái cấu trúc về đúng 3 luận điểm trọng tâm không trùng lắp, loại bỏ chi tiết nền thừa và sắp xếp theo mạch logic mạch lạc cho bài 6 phút.",
        [
            ("Giữ nguyên cả 6 ý nhưng yêu cầu các thành viên tăng tốc độ nói nhanh gấp đôi để kịp trình bày hết trong đúng sáu phút", "Sai. Vì nói quá nhanh khi giữ 6 ý rời rạc vẫn khiến khán giả quá tải và không đọng lại thông điệp chính."),
            ("Cắt bỏ hoàn toàn phần khảo sát nhu cầu và đo lường hiệu quả, chỉ giữ lại lịch sử câu lạc bộ và mẫu thiết kế poster truyền thông", "Sai. Vì bỏ đi hai phần chứng minh giá trị cốt lõi (nhu cầu và hiệu quả) để giữ phần nền phụ sẽ làm bài thuyết trình mất sức thuyết phục."),
            ("Đưa tất cả 6 ý vào chung một trang chiếu duy nhất dạng bảng sáu cột rồi giải thích đồng thời để khán giả tự đối chiếu", "Sai. Vì dồn 6 ý vào một trang chiếu phá vỡ cả cấu trúc thân bài lẫn khả năng tiếp nhận thị giác của người nghe."),
        ],
    ),
    (
        6,
        "Bạn cần thiết kế lại một minh chứng thuyết phục cho luận điểm 'Luyện nói thành tiếng giúp kiểm soát thời lượng tốt hơn đọc nhẩm trong đầu'. Hiện bạn chỉ có dữ liệu khô: 'Tốc độ đọc thầm nhanh hơn tốc độ nói ra tiếng trung bình 1,8 lần'. Cách chuyển hóa minh chứng nào đạt đủ 3 tiêu chí kiểm định?",
        "Dẫn nguồn độ chênh 1,8 lần và quy đổi trực quan: bài đọc nhẩm 3 phút thường kéo dài hơn 5 phút khi nói thật, kèm số liệu tự đo của nhóm",
        "Đúng. Vì minh chứng vừa đúng trọng tâm kiểm soát giờ, vừa có nguồn rõ ràng và quy đổi thành con số 3 phút – 5 phút rất gần gũi với sinh viên.",
        [
            ("Bỏ con số 1,8 lần và chỉ nói rằng theo kinh nghiệm cá nhân thì sinh viên nào đọc nhẩm cũng sẽ bị cháy giờ khi lên bục", "Sai. Vì bỏ dữ liệu khách quan để thay bằng nhận định chủ quan sẽ làm giảm tiêu chí đáng tin cậy của minh chứng."),
            ("Giữ nguyên con số 1,8 lần và bổ sung thêm công thức tính số âm tiết trên giây theo chuẩn ngôn ngữ học mà không ví dụ cụ thể", "Sai. Vì thêm công thức hàn lâm không giúp khán giả sinh viên hình dung ngay tác động thực tế lên bài nói 5 phút của họ."),
            ("Chuyển sang kể câu chuyện một diễn giả nổi tiếng thế giới luyện tập suốt 100 giờ trước khi phát biểu tại hội nghị quốc tế", "Sai. Vì câu chuyện luyện tập 100 giờ không chứng minh trực tiếp cho sự chênh lệch thời lượng giữa đọc nhẩm và nói thành tiếng."),
        ],
    ),
    (
        6,
        "Trong bước hoàn thiện kịch bản toàn văn (700–900 từ) sau giờ thực hành Session 02 để chuẩn bị cho Session 03, cách tổ chức tổng thể nào tích hợp chặt chẽ nhất toàn bộ kỹ thuật của Session 02?",
        "Mở đầu 100–120 từ theo 3 nhịp Hook–Bridge–Thông điệp; Thân bài 2–3 luận điểm triển khai bằng PREP hoặc Vấn đề–Nguyên nhân–Giải pháp–Minh chứng nối bằng câu chuyển ý 2 chiều",
        "Đúng. Vì phương án này kết nối trọn vẹn toàn bộ kiến thức Session 02: độ dài mở đầu chuẩn, số lượng luận điểm hợp lý, công thức lập luận và chuyển ý mượt mà.",
        [
            ("Dành 400 từ đầu cho phần lời chào, giới thiệu thành viên và bối cảnh chung; 400 từ sau liệt kê nhanh sáu ý tưởng không cần ví dụ minh họa", "Sai. Vì mở đầu chiếm tới một nửa bài nói và thân bài liệt kê 6 ý thiếu minh chứng, vi phạm toàn bộ nguyên tắc Session 02."),
            ("Bỏ hoàn toàn câu chuyển ý giữa các đoạn để tiết kiệm số từ, dành toàn bộ 800 từ chép nguyên văn bảng số liệu và định nghĩa lý thuyết", "Sai. Vì thiếu câu chuyển ý gây đứt gãy mạch nói, còn chép bảng số liệu khô khan không tạo được kịch bản lời nói tự nhiên."),
            ("Sử dụng liên tiếp cả bốn loại Hook ở đầu bài kéo dài 350 từ rồi kết thúc nhanh bằng một khẩu hiệu chung mà không cần phân tích nguyên nhân", "Sai. Vì ghép cả bốn Hook làm phần mở đầu quá dài, loãng thông điệp và bỏ trống chiều sâu lập luận ở phần thân bài."),
        ],
    ),
]


def generate_balanced_positions(n: int, seed: int = 20261042):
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


def verify_saved_xlsx(path: str) -> None:
    wb = openpyxl.load_workbook(path)
    assert wb.sheetnames == ["Template Import Quiz", "Huong dan"], f"Unexpected sheets: {wb.sheetnames}"
    ws = wb["Template Import Quiz"]
    assert ws.max_row == 46, f"Expected 46 rows, got {ws.max_row}"
    assert ws.max_column == 14, f"Expected 14 cols, got {ws.max_column}"

    diffs = collections.Counter()
    ans_pos = collections.Counter()
    prev_pos = []
    max_ratio = 0.0

    for r in range(2, 47):
        pts = ws.cell(r, 3).value
        diff = ws.cell(r, 5).value
        corr = ws.cell(r, 10).value
        assert isinstance(pts, int) and pts == 1, f"Row {r} points={pts!r}"
        assert isinstance(diff, int) and diff in (10, 11, 6), f"Row {r} diff={diff!r}"
        assert isinstance(corr, int) and corr in (1, 2, 3, 4), f"Row {r} isCorrect={corr!r}"
        for col_idx in (3, 5, 10):
            nf = ws.cell(r, col_idx).number_format
            assert nf == "0.00", f"Row {r} col {col_idx} number_format={nf!r} != '0.00'"
        diffs[diff] += 1
        ans_pos[corr] += 1
        prev_pos.append(corr)
        if len(prev_pos) >= 3 and prev_pos[-1] == prev_pos[-2] == prev_pos[-3]:
            raise AssertionError(f"Row {r}: 3 consecutive same answer positions ({corr})")

        opts = [str(ws.cell(r, c).value).strip() for c in range(6, 10)]
        exps = [str(ws.cell(r, c).value).strip() for c in range(11, 15)]
        lens = [len(o) for o in opts]
        ratio = max(lens) / min(lens)
        max_ratio = max(max_ratio, ratio)
        assert ratio <= 1.35, f"Row {r} ratio {ratio:.2f} > 1.35"
        assert len(set(e.lower() for e in exps)) == 4, f"Row {r} duplicate explanations"

    assert diffs == {10: 18, 11: 15, 6: 12}, f"Wrong difficulty counts: {diffs}"
    for k in (1, 2, 3, 4):
        assert 10 <= ans_pos[k] <= 13, f"Unbalanced answer position {k}: {ans_pos}"

    # Verify xl/styles.xml and sheet XML for numFmtId="2" and applyNumberFormat="1" on C, E, J
    with zipfile.ZipFile(path, "r") as zf:
        styles_root = ET.fromstring(zf.read("xl/styles.xml"))
        sheet_root = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))

    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    xfs = list(styles_root.find("m:cellXfs", ns))
    for xf in xfs:
        nf_id = xf.attrib.get("numFmtId", "0")
        if nf_id != "0":
            assert xf.attrib.get("applyNumberFormat") == "1", f"Missing applyNumberFormat=1 on xf numFmtId={nf_id}"

    checked_cells = 0
    for c_el in sheet_root.findall(".//m:sheetData/m:row/m:c", ns):
        ref = c_el.attrib.get("r", "")
        m = re.match(r"^([A-Z]+)(\d+)$", ref)
        if not m:
            continue
        col_let, row_num = m.group(1), int(m.group(2))
        if col_let in ("C", "E", "J") and 2 <= row_num <= 46:
            s_idx = int(c_el.attrib.get("s", "0"))
            xf = xfs[s_idx]
            assert xf.attrib.get("numFmtId") == "2", f"Cell {ref} numFmtId={xf.attrib.get('numFmtId')} != '2'"
            assert xf.attrib.get("applyNumberFormat") == "1", f"Cell {ref} missing applyNumberFormat='1'"
            checked_cells += 1

    assert checked_cells == 135, f"Expected 135 numeric cells checked (45x3), got {checked_cells}"
    print(f"[AUDIT PASS] 100% verified: 45q, diffs={dict(sorted(diffs.items()))}, pos={dict(sorted(ans_pos.items()))}, max_ratio={max_ratio:.2f}, styles_checked={checked_cells}/135 (numFmtId='2', applyNumberFormat='1')")


def main():
    assert len(QUESTIONS) == 45, f"Expected 45 questions, got {len(QUESTIONS)}"
    diff_counts = collections.Counter(q[0] for q in QUESTIONS)
    assert diff_counts == {10: 18, 11: 15, 6: 12}, f"Wrong difficulty distribution: {diff_counts}"

    # Check stem uniqueness
    stems = [q[1].strip().lower() for q in QUESTIONS]
    assert len(set(stems)) == 45, "Duplicate stems detected!"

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

    positions = generate_balanced_positions(45, seed=20261042)
    rng = random.Random(20261042)
    max_ratio_seen = 0.0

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
        if ratio > max_ratio_seen:
            max_ratio_seen = ratio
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

    wb.save(TARGET_PATH)

    # Patch xl/styles.xml via tempfile.mkstemp (never create temp files in Học liệu đầu ra/)
    tmp_fd, tmp_zip = tempfile.mkstemp(suffix=".xlsx")
    os.close(tmp_fd)
    ET.register_namespace("", "http://schemas.openxmlformats.org/spreadsheetml/2006/main")
    with zipfile.ZipFile(TARGET_PATH, "r") as zin, zipfile.ZipFile(tmp_zip, "w", zipfile.ZIP_DEFLATED) as zout:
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
    shutil.move(tmp_zip, TARGET_PATH)

    print(f"[SUCCESS] Saved 45-question Exit Quiz to: {TARGET_PATH}")
    print(f"  - Sheets          : {wb.sheetnames}")
    print(f"  - Rows x Cols     : {ws.max_row} x {ws.max_column} (1 header + 45 questions)")
    print(f"  - Difficulty dist : {dict(sorted(diff_counts.items()))} (int, format='0.00')")
    print(f"  - Answer pos dist : {dict(sorted(collections.Counter(positions).items()))}")
    print(f"  - Max length ratio: {max_ratio_seen:.2f} (<= 1.35)")

    verify_saved_xlsx(TARGET_PATH)


if __name__ == "__main__":
    main()

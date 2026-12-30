# -*- coding: utf-8 -*-
"""
build_s03_exit_quiz_45q.py
================================================================================
Xây dựng ngân hàng 45 câu Exit Quiz (Session Quiz) chuẩn LMS K26 (14 cột phẳng
+ sheet 'Huong dan' từ learning_material/resources/Exit quiz template.xlsx)
cho SKL104 - Kỹ năng thuyết trình - Session 03: Kỹ thuật trình bày thuyết phục và kết bài.

Cơ cấu chuẩn:
- 18 câu Vận dụng (difficulty = 10)
- 15 câu Phân tích & chẩn đoán lỗi (difficulty = 11)
- 12 câu Sáng tạo & thiết kế giải pháp (difficulty = 6)
- Tất cả 45 câu độc lập, bám sát 100% nội dung L01, L02 & Practical Lab Session 03,
  tỷ lệ độ dài 4 phương án <= 1.35, 4 giải thích riêng biệt, 0 từ cấm, 0 emoji,
  cột C (points), E (difficulty), J (isCorrect) định dạng Excel Number ('0.00' / numFmtId="2")
  và patch xl/styles.xml gắn applyNumberFormat="1".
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
    "Học liệu đầu ra/QTKD K25/SKL104 - Kỹ năng thuyết trình/Session 03 - Kỹ thuật trình bày thuyết phục và kết bài/Quiz/SKL104_S03_Exit_Quiz.xlsx",
)
BAK_PATH = os.path.join(
    ROOT,
    "backups/output_bak/learning_material/output/pms/QTKD K25/SKL104 - Kỹ năng thuyết trình/Session 03 - Kỹ thuật trình bày thuyết phục và kết bài/Quiz/SKL104_S03_Exit_Quiz.xlsx",
)

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát", "tàn khốc", "đẫm máu",
    "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát", "đốt tiền",
    "toang", "siêu nhanh", "mới toanh", "trong tích tắc", "mổ xẻ", "giải phẫu",
    "nhức nhối", "rơi rụng", "ép khách", "ép mua", "nhồi nhét", "ảo tưởng",
    "học vẹt", "sống còn", "sinh tử", "tê liệt", "bỏ bê", "thần tốc", "chắp vá",
    "xả kho", "chợ rao vặt", "sao chép nguyên xi", "chăm chăm", "viển vông",
    "bơm thêm tiền", "hóc búa", "vụng về", "đột phá", "tối thượng", "bùng nổ",
    "một cách", "vô cùng", "cực kỳ", "hoàn hảo", "tuyệt đối", "chìa khóa vàng",
    "tối ưu hóa", "toàn diện", "thần kỳ",
]

# Mỗi phần tử: (difficulty, stem, correct_opt, correct_exp, [(wrong_opt, wrong_exp), ...3])
QUESTIONS = [
    # ==========================================================================
    # PHẦN 1: 18 CÂU VẬN DỤNG (difficulty = 10)
    # ==========================================================================
    (
        10,
        "Trong buổi bảo vệ đồ án trước hội đồng, sinh viên cần điều chỉnh tốc độ nói như thế nào để khán giả tiếp nhận trọn vẹn phần trình bày và ghi nhớ số liệu cốt lõi?",
        "Duy trì tốc độ trung bình 130 đến 150 từ/phút, tăng nhịp khi kể chuyện và nói chậm lại ở con số trọng tâm",
        "Đúng. Vì tốc độ 130–150 từ/phút vừa đủ rõ ràng, đồng thời việc giảm chậm nhịp ở thông điệp và số liệu quan trọng giúp khán giả kịp thẩm thấu.",
        [
            ("Giữ tốc độ cố định trên 210 từ/phút từ đầu đến cuối để kịp truyền tải nhiều thông tin nhất trong thời gian ngắn", "Sai. Vì nói quá nhanh vượt ngưỡng 150 từ/phút khiến người nghe khó theo kịp mạch lập luận và dễ bỏ sót các điểm mấu chốt."),
            ("Nói thật chậm dưới 80 từ/phút xuyên suốt toàn bài để đảm bảo mọi từ ngữ đều được phát âm tách rời nhau", "Sai. Vì tốc độ quá chậm và đều đều dễ làm mạch bài nói rời rạc, kéo dài thời lượng và gây cảm giác buồn ngủ cho hội đồng."),
            ("Tăng tốc độ nhanh nhất ở đoạn công bố kết quả khảo sát để tạo không khí gấp gáp và dồn dập cho người nghe", "Sai. Vì số liệu kết quả và thông điệp cốt lõi cần được giảm tốc độ và nhấn rõ thay vì lướt nhanh qua khiến khán giả không kịp nhớ."),
        ],
    ),
    (
        10,
        "Khi thuyết trình trong hội trường 80 chỗ ngồi không có micro cầm tay, cách sử dụng âm lượng nào giúp sinh viên truyền đạt rõ ràng đến hàng ghế cuối?",
        "Phát âm tròn vành rõ chữ, lấy hơi sâu từ cơ hoành để đẩy giọng vang đều mà không gây chói tai",
        "Đúng. Vì dùng hơi từ cơ hoành kết hợp phát âm rõ chữ tạo độ vang ổn định đến cuối khán phòng mà vẫn giữ được sắc thái dễ chịu.",
        [
            ("Cố gắng hét thật lớn bằng giọng cổ họng ở mức cao nhất từ câu mở đầu cho đến khi kết thúc bài nói", "Sai. Vì hét bằng cổ họng vừa gây chói tai khó chịu cho người ngồi gần vừa khiến diễn giả nhanh khản giọng, hụt hơi giữa chừng."),
            ("Giữ âm lượng nhỏ nhẹ như nói chuyện đôi lứa để thể hiện thái độ khiêm tốn và lịch sự trước giảng viên", "Sai. Vì âm lượng quá nhỏ khiến người ngồi ở nửa sau hội trường không nghe rõ nội dung, dẫn đến mất tập trung nhanh chóng."),
            ("Đứng sát vào bàn đầu tiên và chỉ nói đủ nghe cho giảng viên chấm điểm mà không cần quan tâm hàng ghế sau", "Sai. Vì người thuyết trình có trách nhiệm kết nối với cả khán phòng, bỏ qua hàng ghế sau làm giảm sức thuyết phục của buổi trình bày."),
        ],
    ),
    (
        10,
        "Khi trình bày câu: 'Ứng dụng giúp sinh viên tiết kiệm 40% thời gian tra cứu tài liệu học phần', diễn giả nên nhấn giọng vào nhóm từ nào để tăng lực thuyết phục?",
        "Nhấn âm lượng và độ cao vào động từ 'tiết kiệm', con số '40%' và từ khóa trung tâm 'thời gian tra cứu'",
        "Đúng. Vì kỹ thuật nhấn từ khóa yêu cầu tăng âm lượng và độ cao giọng ở động từ hành động, con số nổi bật và từ khóa trung tâm của câu.",
        [
            ("Nhấn giọng đều vào tất cả mọi âm tiết trong câu với cùng một âm lượng lớn để không từ nào bị mờ nhạt", "Sai. Vì nhấn tất cả mọi từ sẽ triệt tiêu độ tương phản âm học, biến câu nói trở lại trạng thái đều đều thiếu điểm nhấn."),
            ("Nhấn mạnh vào các từ nối và hư từ như 'giúp', 'của', 'cho' rồi hạ thấp giọng khi đọc đến con số 40%", "Sai. Vì hạ giọng ở con số định lượng và nhấn vào từ nối làm chìm mất giá trị cốt lõi mà người nghe cần ghi nhớ."),
            ("Đọc lướt nhanh cả câu với một tông giọng trầm bằng phẳng để giữ phong thái điềm tĩnh trước hội đồng", "Sai. Vì đọc lướt bằng phẳng một tông giọng khiến con số 40% trôi qua mờ nhạt, không tạo được ấn tượng nhận thức."),
        ],
    ),
    (
        10,
        "Trước khi công bố kết luận quan trọng nhất của dự án trong buổi thuyết trình trên lớp, diễn giả nên áp dụng nghệ thuật ngắt nghỉ như thế nào?",
        "Chủ động tạo khoảng lặng 2 đến 3 giây ngay trước hoặc sau thông điệp quan trọng để khán giả kịp thẩm thấu",
        "Đúng. Vì khoảng lặng chủ động 2–3 giây vừa tạo sự hồi hộp thu hút sự chú ý vừa cho não bộ người nghe thời gian xử lý ý nghĩa thông điệp.",
        [
            ("Nói liên tục không ngắt hơi giữa các câu nhằm thể hiện sự trôi chảy và tránh làm gián đoạn không khí lớp học", "Sai. Vì nói liền mạch không có khoảng nghỉ khiến người nghe bị quá tải thông tin và không nhận ra đâu là thông điệp then chốt."),
            ("Dừng im lặng kéo dài khoảng 15 giây rồi nhìn xuống tờ giấy ghi chú để khán giả tự suy đoán kết luận bài nói", "Sai. Vì dừng im lặng tới 15 giây kết hợp nhìn xuống giấy tạo cảm giác diễn giả đang quên bài hoặc mất kiểm soát sân khấu."),
            ("Chèn các tiếng đệm như 'ừm', 'à', 'thì là' vào giữa câu để lấp đầy khoảng trống trong lúc lấy hơi chuyển ý", "Sai. Vì các tiếng đệm thừa làm giảm tính chuyên nghiệp và độ tin cậy của diễn giả so với một khoảng lặng chủ động dứt khoát."),
        ],
    ),
    (
        10,
        "Khi trình bày trước lớp học có 45 sinh viên ngồi theo 3 dãy bàn, cách sử dụng ánh mắt nào tuân thủ đúng chuẩn mực giao tiếp sân khấu?",
        "Áp dụng quy tắc ánh mắt 3 đến 5 giây cho từng cụm khán giả và quét đều theo hình chữ Z hoặc chữ M",
        "Đúng. Vì giữ ánh mắt 3–5 giây trọn vẹn một ý câu nói rồi quét hình chữ Z/M giúp mọi khu vực khán phòng đều cảm thấy được kết nối.",
        [
            ("Chỉ nhìn tập trung vào duy nhất người bạn thân ngồi bàn đầu để giữ tâm lý thoải mái suốt buổi trình bày", "Sai. Vì chỉ nhìn một người quen khiến phần lớn khán giả còn lại cảm thấy bị bỏ rơi và làm giảm sự tự tin chuyên nghiệp."),
            ("Đảo mắt thật nhanh liên tục từ trái sang phải mỗi nửa giây để bao quát được nhiều gương mặt nhất có thể", "Sai. Vì đảo mắt quá nhanh dưới 1 giây tạo cảm giác bất an, thiếu chân thành và không thiết lập được kết nối thực sự với ai."),
            ("Hướng mắt nhìn lên khoảng trống phía trên đầu khán giả hoặc trần nhà để tránh bị phân tâm bởi biểu cảm lớp học", "Sai. Vì nhìn lên trần nhà hoặc tránh giao tiếp mắt trực tiếp khiến diễn giả trông thiếu bản lĩnh và đánh mất thiện cảm của người nghe."),
        ],
    ),
    (
        10,
        "Tư thế đứng và cử chỉ tay nào thể hiện phong thái đĩnh đạc, đáng tin cậy nhất khi sinh viên đứng thuyết trình giữa bục giảng?",
        "Đứng thẳng lưng, hai chân mở rộng bằng vai, bàn tay mở tự nhiên di chuyển trong vùng từ thắt lưng đến ngực",
        "Đúng. Vì chân mở rộng bằng vai tạo trụ vững chãi, còn bàn tay mở trong vùng cử chỉ chuẩn (thắt lưng đến ngực) thể hiện sự cởi mở và tự tin.",
        [
            ("Đứng vắt chéo hai chân, một tay chống lên bục giảng và tay còn lại đút vào túi quần để tạo dáng phóng khoáng", "Sai. Vì đứng vắt chéo chân và đút tay túi quần tạo cảm giác thiếu nghiêm túc, kém vững chãi trước hội đồng đánh giá."),
            ("Khoanh chặt hai tay trước ngực kết hợp đung đưa nhẹ thân người qua lại để giảm bớt cảm giác căng thẳng sân khấu", "Sai. Vì khoanh tay là tín hiệu phòng vệ khép kín, còn đung đưa thân người liên tục gây phân tán sự tập trung của khán giả."),
            ("Chắp hai tay ra sau lưng suốt bài nói và chỉ gật đầu nhẹ mỗi khi chuyển sang trang chiếu tiếp theo", "Sai. Vì chắp tay sau lưng làm cơ thể cứng nhắc, hạn chế khả năng minh họa ý tưởng bằng ngôn ngữ hình thể tự nhiên."),
        ],
    ),
    (
        10,
        "Khi muốn tận dụng không gian sân khấu trong bài thuyết trình có 3 luận điểm lớn, cách di chuyển nào mang lại hiệu quả dẫn dắt cao nhất?",
        "Bước có chủ đích sang một vị trí mới mỗi khi chuyển sang luận điểm lớn tiếp theo, sau đó đứng trụ vững trình bày",
        "Đúng. Vì di chuyển gắn với bước chuyển luận điểm tạo tín hiệu không gian rõ ràng cho khán giả, còn đứng trụ vững giúp lời nói có trọng lượng.",
        [
            ("Đi qua đi lại liên tục không ngừng từ đầu bục bên này sang đầu bục bên kia suốt 5 phút để tạo năng lượng sôi nổi", "Sai. Vì đi lại vô định liên tục khiến khán giả hoa mắt, cảm nhận được sự bồn chồn của diễn giả và mất tập trung vào lời nói."),
            ("Đứng bất động tại một góc sát máy chiếu từ lúc bắt đầu cho đến khi kết thúc để tránh chắn tầm nhìn bảng trắng", "Sai. Vì đứng co cụm một góc quá lâu làm giảm sự hiện diện trên sân khấu và khó bao quát kết nối với toàn bộ khán phòng."),
            ("Bước lùi sát về phía tường chiếu mỗi khi nhấn mạnh số liệu quan trọng rồi lại tiến sát bàn giám khảo khi chuyển ý", "Sai. Vì bước lùi khi nhấn mạnh số liệu làm giảm uy lực thông điệp, ngược lại cần đứng vững hoặc tiến nhẹ về phía khán giả."),
        ],
    ),
    (
        10,
        "Để chấm dứt thói quen quay lưng đọc chữ trên màn chiếu lớn, sinh viên cần thực hiện đúng trình tự 3 bước của kỹ thuật 'Nhìn – Xoay – Nói' như thế nào?",
        "Liếc nhanh 1 giây vào màn hình laptop trước mặt, xoay thẳng thân và ánh mắt về khán giả rồi phân tích bằng lời tự nhiên",
        "Đúng. Vì kỹ thuật Nhìn – Xoay – Nói giúp diễn giả chỉ mượn từ khóa trong 1 giây, giữ 100% hướng giao tiếp với khán giả và diễn giải sinh động.",
        [
            ("Quay lưng nhìn toàn bộ trang chiếu trong 5 giây để đọc thầm, xoay nửa người sang bên rồi đọc nguyên văn các dòng chữ", "Sai. Vì quay lưng nhìn lâu và đọc nguyên văn nội dung slide làm đứt gãy giao tiếp mắt và khiến buổi nói chuyện trở nên khô khan."),
            ("Vừa nói vừa ngoái đầu liên tục về phía màn chiếu phía sau để kiểm tra xem lời mình nói có khớp từng chữ hay không", "Sai. Vì vừa nói vừa ngoái đầu ra sau làm âm thanh bị phân tán khỏi hướng khán giả và thể hiện sự lệ thuộc vào trang chiếu."),
            ("Tắt hẳn màn chiếu lớn trong suốt phần thân bài để buộc khán giả chỉ nhìn vào diễn giả mà không cần xem biểu đồ", "Sai. Vì slide là phông nền trực quan hỗ trợ khán giả hiểu số liệu và sơ đồ; mục tiêu là kết nối tự nhiên chứ không loại bỏ slide."),
        ],
    ),
    (
        10,
        "Với một bài thuyết trình dự án có tổng thời lượng quy định đúng 10 phút, cách phân bổ 3 mốc thời gian chuẩn mực cho Mở bài – Thân bài – Kết bài là phương án nào?",
        "Mở bài khoảng 1 phút 30 giây (15%), Thân bài khoảng 7 phút (70%) và Kết bài khoảng 1 phút 30 giây (15%)",
        "Đúng. Vì tỷ lệ chuẩn quản lý thời gian là Mở bài 15% – Thân bài 70% – Kết bài 15%, giúp đảm bảo đủ dung lượng cho cả 3 phần và kết đúng giờ.",
        [
            ("Mở bài khoảng 4 phút (40%), Thân bài khoảng 5 phút (50%) và Kết bài gói gọn trong 1 phút (10%) cuối giờ", "Sai. Vì dành tới 40% thời lượng cho Mở bài làm bài nói dài dòng, thu hẹp không gian chứng minh của Thân bài và dễ gây cháy giờ."),
            ("Mở bài khoảng 30 giây (5%), Thân bài khoảng 9 phút 15 giây (92,5%) và Kết bài chỉ cần 15 giây (2,5%) cảm ơn", "Sai. Vì để 15 giây cho Kết bài không đủ thời gian tóm tắt, chốt thông điệp và kêu gọi hành động, làm lãng phí hiệu ứng ghi nhớ cuối."),
            ("Chia đều 3 phút 20 giây cho mỗi phần Mở bài, Thân bài và Kết bài để tạo sự cân xứng hình thức cho bài nói", "Sai. Vì Thân bài chứa các luận điểm và minh chứng trọng tâm nên cần 70% thời lượng, không thể chia đều bằng Mở bài và Kết bài."),
        ],
    ),
    (
        10,
        "Trong phần hỏi đáp (Q&A), ngay sau khi lắng nghe xong câu hỏi phản biện từ giám khảo, sinh viên nên thực hiện Bước 2 nào trước khi đưa ra câu trả lời chính?",
        "Cảm ơn người hỏi và tóm tắt lại trọng tâm câu hỏi trong một câu ngắn để xác nhận đúng ý và sắp xếp tư duy",
        "Đúng. Vì Bước 2 (Ghi nhận và làm rõ) giúp thể hiện thái độ cầu thị, tránh trả lời lạc đề và cho diễn giả thêm khoảng 5 giây hệ thống ý.",
        [
            ("Phản bác ngay lập tức bằng giọng lớn để khẳng định quan điểm của nhóm là đúng và không cần điều chỉnh thêm", "Sai. Vì phản bác vội vàng tạo ấn tượng bảo thủ, đối đầu với giám khảo và dễ khiến diễn giả bỏ sót ý định thực sự của câu hỏi."),
            ("Xin phép hội đồng chờ hai phút để cả nhóm bàn bạc nhỏ với nhau và mở lại toàn bộ báo cáo tìm câu trả lời", "Sai. Vì dừng hội đồng quá lâu để bàn bạc thể hiện sự thiếu chuẩn bị và làm gián đoạn nhịp chuyên nghiệp của phiên phản biện."),
            ("Chuyển ngay câu hỏi sang một thành viên khác mà không cần ghi nhận hay xác nhận lại nội dung câu hỏi vừa nghe", "Sai. Vì đùn đẩy câu hỏi thiếu bước ghi nhận cho thấy sự lúng túng; dù ai trả lời cũng cần cảm ơn và xác nhận trọng tâm trước."),
        ],
    ),
    (
        10,
        "Ở Bước 3 của quy trình Q&A, khi áp dụng cấu trúc PREP để trả lời câu hỏi về chi phí duy trì ứng dụng, câu đầu tiên sinh viên nói ra nên là nội dung gì?",
        "Đưa ra kết luận trực diện ngay câu đầu tiên (có/không hoặc con số chi phí cụ thể) trước khi giải thích lý do",
        "Đúng. Vì chữ P đầu tiên (Point) trong PREP yêu cầu trả lời thẳng vào trọng tâm ngay câu mở đầu, sau đó mới nêu lý do (R) và dẫn chứng (E).",
        [
            ("Kể lại toàn bộ quá trình nhóm đi khảo sát nhà cung cấp máy chủ trong ba tuần qua rồi mới chốt chi phí ở câu cuối", "Sai. Vì kể vòng vo bối cảnh trước khi trả lời dễ khiến giám khảo mất kiên nhẫn và tưởng rằng diễn giả đang né tránh câu hỏi."),
            ("Đọc lại toàn bộ danh sách các tính năng lập trình nổi bật của ứng dụng để chứng tỏ dự án xứng đáng với chi phí đó", "Sai. Vì chuyển hướng sang liệt kê tính năng là lỗi lạc đề khi câu hỏi đang nhắm trực tiếp vào con số chi phí vận hành."),
            ("Đặt ngược lại một câu hỏi cho giám khảo về mức ngân sách tối đa mà hội đồng sẵn sàng chi trả cho nhóm sinh viên", "Sai. Vì hỏi ngược lại ngay khi chưa cung cấp con số dự toán của mình thể hiện sự thiếu trách nhiệm với dữ liệu dự án."),
        ],
    ),
    (
        10,
        "Theo tâm lý học nhận thức về hiệu ứng ghi nhớ cuối cùng, khoảng thời gian 30 đến 60 giây cuối của bài thuyết trình có vai trò quyết định như thế nào?",
        "Quyết định tới 70% dư âm thông điệp đọng lại trong tâm trí khán giả và thúc đẩy hành động thực tế sau buổi nghe",
        "Đúng. Vì não bộ ghi nhớ rõ nét và lâu dài nhất những thông tin, cảm xúc xuất hiện ở thời điểm cuối cùng của một trải nghiệm.",
        [
            ("Chỉ mang ý nghĩa thủ tục lịch sự để thông báo cho ban tổ chức biết diễn giả đã nói xong và nhường micro", "Sai. Vì coi phần kết là thủ tục dừng nói sẽ đánh mất cơ hội vàng khắc sâu thông điệp cốt lõi vào trí nhớ dài hạn của khán giả."),
            ("Là thời điểm thích hợp nhất để bổ sung nhanh những luận điểm mới và số liệu chi tiết mà phần thân bài bị quên", "Sai. Vì đưa thêm luận điểm mới vào 60 giây cuối sẽ làm loãng thông điệp chính và khiến người nghe bối rối vì ý bỏ lửng."),
            ("Không ảnh hưởng nhiều đến đánh giá chung nếu phần mở đầu và các biểu đồ ở thân bài đã được thiết kế bắt mắt", "Sai. Vì một cái kết buông xuôi có thể khiến cả bài thuyết trình ấn tượng trước đó nhanh chóng bị quên lãng và không tạo hành động."),
        ],
    ),
    (
        10,
        "Trong công thức kết bài chuẩn 'Tóm tắt → Thông điệp → Hành động' cho bài bảo vệ dự án, bước cuối cùng (Hành động - CTA) cần đảm bảo yêu cầu nào?",
        "Đưa ra một đề nghị cụ thể, đo lường được và khán giả có thể thực hiện ngay lập tức trong vòng 30 giây",
        "Đúng. Vì CTA hiệu quả phải cụ thể, rõ ràng và khả thi ngay tại chỗ (như quét mã QR dùng thử, đăng ký hoặc phê duyệt bước 1).",
        [
            ("Dùng lời chúc chung chung như 'Mong mọi người luôn quan tâm và ủng hộ tinh thần cho dự án của nhóm em'", "Sai. Vì lời kêu gọi chung chung không chỉ rõ bước hành động cụ thể nào, khiến khán giả rời khán phòng mà không làm gì tiếp theo."),
            ("Đề nghị khán giả tự lên mạng tìm kiếm tên dự án vào cuối tuần và viết bài nhận xét dài hai trang gửi qua email", "Sai. Vì yêu cầu phức tạp và trì hoãn sang cuối tuần có rào cản thực hiện quá cao, làm tỷ lệ chuyển đổi hành động giảm mạnh."),
            ("Kết thúc bằng câu 'Bài thuyết trình của nhóm em đến đây là hết, cảm ơn thầy cô' để nhanh chóng bước vào phần hỏi đáp", "Sai. Vì đây là câu kết thụ động, bỏ trống hoàn toàn bước chuyển hóa sự đồng tình của người nghe thành hành động thực tế."),
        ],
    ),
    (
        10,
        "Một sinh viên mở đầu bài thuyết trình bằng câu hỏi: 'Liệu sinh viên năm nhất có thể quản lý chi tiêu hiệu quả chỉ với 2 phút mỗi ngày?'. Khi dùng kỹ thuật Kết vòng tròn, phần kết nên triển khai thế nào?",
        "Nhắc lại chính câu hỏi mở đầu đó và đưa ra câu trả lời khẳng định đanh thép dựa trên giải pháp vừa chứng minh",
        "Đúng. Vì kỹ thuật Kết vòng tròn với Question Hook đòi hỏi quay lại đúng câu hỏi ban đầu nhưng dưới góc nhìn đã có lời giải thuyết phục.",
        [
            ("Đặt thêm ba câu hỏi mới hoàn toàn về tình hình lạm phát kinh tế vĩ mô để mở rộng phạm vi suy ngẫm cho khán giả", "Sai. Vì đặt thêm câu hỏi mới ngoài phạm vi bài nói phá vỡ tính khép kín của cấu trúc và làm phân tán thông điệp cốt lõi."),
            ("Bỏ qua câu hỏi ban đầu và chuyển sang đọc danh mục các tài liệu tham khảo sách báo mà nhóm đã sử dụng", "Sai. Vì bỏ lửng câu hỏi đã gieo ở phần mở đầu tạo cảm giác hụt hẫng, không khép lại được mạch tư duy của người nghe."),
            ("Hỏi ngược lại xem còn bao nhiêu bạn trong lớp vẫn nhớ nguyên văn câu hỏi mà diễn giả đã nêu ở phút thứ nhất", "Sai. Vì kiểm tra trí nhớ khán giả theo kiểu đố vui làm mất mạch cảm xúc, thay vào đó diễn giả cần tự nhắc lại và chốt lời giải."),
        ],
    ),
    (
        10,
        "Nếu mở đầu bài thuyết trình dự án cộng đồng bằng câu chuyện một học sinh vùng cao phải đi bộ 6 km mượn sách, cách áp dụng kỹ thuật Kết vòng tròn chuẩn mực nhất là gì?",
        "Kể tiếp cái kết tươi sáng của chính học sinh đó khi được tiếp cận thư viện số của dự án để khép lại mạch cảm xúc",
        "Đúng. Vì Kết vòng tròn với Story Hook quay trở lại chính nhân vật mở đầu sau khi áp dụng giải pháp, tạo dư âm cảm xúc trọn vẹn.",
        [
            ("Giới thiệu thêm một nhân vật mới hoàn toàn ở tỉnh khác kèm một câu chuyện buồn tương tự để tăng tính thương cảm", "Sai. Vì đưa nhân vật mới vào phút cuối làm đứt mạch câu chuyện đã gieo từ đầu và gây cảm giác dàn trải, thiếu kết nối."),
            ("Tóm tắt lại lịch sử thành lập của tổ chức tình nguyện qua các năm kèm bảng thống kê chi phí in ấn sách giấy", "Sai. Vì số liệu hành chính ở phút cuối không khép lại câu chuyện nhân vật ban đầu và không phát huy tác dụng của Kết vòng tròn."),
            ("Giải thích rõ rằng câu chuyện học sinh ở đầu bài chỉ là tình huống minh họa ngắn để khán giả không hiểu lầm", "Sai. Vì phá vỡ khung câu chuyện bằng lời giải thích khô cứng sẽ làm tụt cảm xúc và mất đi sức nặng biểu tượng của phần kết."),
        ],
    ),
    (
        10,
        "Khi chế tác một câu thông điệp then chốt cô đọng cho phần kết bài, tiêu chí hình thức nào giúp khán giả dễ dàng ghi nhớ và trích dẫn lại sau 24 giờ?",
        "Ngắn gọn dưới 15 đến 20 từ, bỏ từ đệm rườm rà và có thể dùng cấu trúc đối xứng hoặc nhịp điệu ba vế",
        "Đúng. Vì câu dưới 15–20 từ giàu hình ảnh, đối xứng hoặc nhịp 3 vế giúp não bộ lưu giữ dễ dàng ngay cả khi đã quên phần lớn số liệu chi tiết.",
        [
            ("Viết thành một đoạn văn đầy đủ dài khoảng 70 đến 80 từ để gói gọn toàn bộ mọi số liệu và dẫn chứng trong bài", "Sai. Vì đoạn văn 70–80 từ quá dài để khán giả ghi nhớ nhanh hay trích dẫn lại, làm mất tính cô đọng của thông điệp then chốt."),
            ("Sử dụng càng nhiều thuật ngữ chuyên ngành tiếng Anh phức tạp càng tốt để thể hiện trình độ học thuật của người nói", "Sai. Vì lạm dụng thuật ngữ khó hiểu làm giảm khả năng tiếp nhận tức thì và khiến người nghe khó truyền đạt lại cho người khác."),
            ("Thay đổi hoàn toàn nội dung so với các luận điểm ở thân bài để tạo yếu tố bất ngờ mới lạ ở giây cuối cùng", "Sai. Vì thông điệp cuối phải là sự chưng cất tinh túy của toàn bộ thân bài, không được tách rời hay mâu thuẫn với nội dung đã chứng minh."),
        ],
    ),
    (
        10,
        "Thay vì chiếu trang slide cuối chỉ có dòng chữ 'Thank You for Listening!' trong suốt thời gian hỏi đáp (Q&A), sinh viên nên hiển thị nội dung nào trên màn hình?",
        "Câu thông điệp then chốt cô đọng, lời kêu gọi hành động kèm mã QR trải nghiệm và thông tin liên hệ của nhóm",
        "Đúng. Vì slide cuối lưu lại trên màn hình suốt phần Q&A là điểm nhìn vàng để khắc sâu thông điệp cốt lõi và tạo điều kiện cho khán giả hành động ngay.",
        [
            ("Một bức ảnh động vui nhộn cỡ lớn kèm dòng chữ 'Cảm ơn thầy cô và các bạn đã lắng nghe' đặt giữa màn hình", "Sai. Vì ảnh động và lời cảm ơn đơn thuần gây lãng phí điểm nhìn quan trọng nhất trên sân khấu mà không củng cố giá trị bài nói."),
            ("Chuyển màn hình sang chế độ nền đen trống trơn để giảm độ sáng máy chiếu trong lúc chờ ban giám khảo đặt câu hỏi", "Sai. Vì tắt trắng hoặc để nền đen khiến khán giả mất điểm neo thị giác về thông điệp chính và không có mã QR để tương tác."),
            ("Quay ngược lại chiếu trang bìa chứa danh sách họ tên đầy đủ và mã số sinh viên của toàn bộ thành viên nhóm", "Sai. Vì trang bìa chỉ có thông tin hành chính, không nhắc lại giá trị cốt lõi của dự án hay lời kêu gọi hành động cho người nghe."),
        ],
    ),
    (
        10,
        "Khi sắp kết thúc bài nói, sinh viên bỗng nhớ ra một tính năng phụ thú vị của dự án nhưng chưa kịp trình bày ở thân bài. Quyết định đúng nguyên tắc kỷ luật kết bài là gì?",
        "Cắt bỏ không nhắc đến ở phần kết để giữ trọn sự tập trung vào thông điệp cốt lõi, chỉ nêu nếu được hỏi ở Q&A",
        "Đúng. Vì nguyên tắc kỷ luật kết bài là không đưa thêm luận điểm hay tính năng mới vào phút chót nhằm tránh làm loãng thông điệp chính.",
        [
            ("Chèn nhanh thêm hai phút nói bổ sung ngay giữa phần kết bài với câu dẫn 'À, ngoài ra nhóm em còn một ý nữa'", "Sai. Vì đưa thêm ý mới vào phần kết sẽ phá vỡ nhịp chốt bài, xóa nhòa các luận điểm đã chứng minh và dễ làm cháy thời lượng."),
            ("Đọc lướt thật nhanh tên tính năng đó trong năm giây cuối cùng rồi bấm sang slide cảm ơn để tránh bị mất điểm", "Sai. Vì nhắc vội một tính năng chưa được chứng minh khiến khán giả bối rối vì ý tưởng bỏ lửng và thấy bài nói thiếu chuẩn bị."),
            ("Xin phép hội đồng quay ngược slide về giữa phần thân bài để giảng lại từ đầu rồi mới quay lại đọc lời kết bài", "Sai. Vì quay ngược slide giữa chừng khi đang kết bài phá hỏng hoàn toàn cấu trúc mạch lạc và hiệu ứng ghi nhớ cuối cùng."),
        ],
    ),

    # ==========================================================================
    # PHẦN 2: 15 CÂU PHÂN TÍCH & CHẨN ĐOÁN LỖI (difficulty = 11)
    # ==========================================================================
    (
        11,
        "Trong buổi báo cáo giữa kỳ, Nam nói liên tục với tốc độ hơn 190 từ/phút, giữ nguyên một tông giọng đều đều và không có bất kỳ khoảng nghỉ nào suốt 4 phút. Nguyên nhân nhận thức và tâm lý gốc rễ của lỗi này là gì?",
        "Căng thẳng thần kinh khiến nhịp thở gấp gáp và tâm lý muốn nói nhanh cho mau xong mà chưa đánh dấu điểm nhấn, khoảng nghỉ",
        "Đúng. Vì áp lực sân khấu làm nhịp thở ngắn lại, kết hợp việc không chuẩn bị trước điểm nhấn từ khóa và dấu nghỉ 2 giây khiến giọng nói đều và gấp.",
        [
            ("Nam đã thuộc quá kỹ nội dung bài thuyết trình nên não bộ tự động đẩy tốc độ phát âm lên mức cao nhất có thể", "Sai. Vì người thuộc kỹ và làm chủ bài nói sẽ chủ động điều tiết tốc độ 130–150 từ/phút cùng các khoảng lặng đắt giá, không nói dồn dập."),
            ("Khán phòng lớp học có không gian nhỏ nên diễn giả cần nói nhanh và đều giọng để tránh tạo tiếng vang âm thanh", "Sai. Vì nói nhanh không giải quyết vấn đề âm học phòng nhỏ; ngược lại, phát âm tròn chữ và có ngắt nghỉ mới giúp người nghe dễ tiếp thu."),
            ("Tốc độ 190 từ/phút là chuẩn mực giúp tăng năng lượng, lỗi duy nhất của Nam là chưa đứng sát hơn về phía bàn đầu", "Sai. Vì 190 từ/phút đã vượt xa ngưỡng chuẩn 130–150 từ/phút và thiếu khoảng nghỉ 2–3 giây làm người nghe bị ngộp thông tin."),
        ],
    ),
    (
        11,
        "Lan có bộ slide thiết kế đẹp mắt nhưng suốt 6 phút bảo vệ đồ án, bạn quay hẳn lưng về phía hội đồng, mắt dán chặt vào màn chiếu lớn và đọc từng dòng chữ. Sai lầm nhận thức cốt lõi nào dẫn đến hành vi này?",
        "Lan chưa thuộc cấu trúc bài nói và đang xem slide là tờ giấy nhắc bài thay vì phông nền minh họa trực quan",
        "Đúng. Vì khi lệ thuộc slide làm bản nhắc bài, diễn giả buộc phải quay lưng nhìn màn chiếu, làm đứt hoàn toàn kết nối ánh mắt và giọng nói với hội đồng.",
        [
            ("Lan muốn hướng sự chú ý của ban giám khảo lên bộ slide đẹp nên chủ động quay người theo hướng nhìn của hội đồng", "Sai. Vì muốn dẫn hướng người xem vào slide, diễn giả vẫn phải đứng xoay mặt về khán giả và dùng cử chỉ tay chỉ nhẹ, không quay lưng đọc chữ."),
            ("Màn chiếu trong phòng bảo vệ được đặt ở vị trí quá cao khiến người thuyết trình không thể đứng xoay mặt về phía dưới", "Sai. Vì diễn giả có thể xem nhanh từ khóa trên màn hình laptop trước mặt (Presenter View) hoặc thẻ ghi chú thay vì quay lưng nhìn màn chiếu lớn."),
            ("Đọc nguyên văn từng chữ trên trang chiếu giúp đảm bảo độ chính xác cao hơn so với việc diễn giải bằng lời tự nhiên", "Sai. Vì đọc nguyên văn khiến bài thuyết trình trở nên cứng nhắc, đơn điệu và làm mất đi giá trị phân tích trực tiếp của người trình bày."),
        ],
    ),
    (
        11,
        "Quan sát bài trình bày của Minh: trong suốt 5 phút, Minh đứng tựa một bên hông vào bục giảng, hai tay khoanh chặt trước ngực và liên tục nhìn xuống mũi giày khi nêu số liệu. Nhóm tín hiệu ngôn ngữ cơ thể này gây tác động gì tới khán giả?",
        "Truyền tải tín hiệu phòng vệ, thiếu tự tin và làm giảm độ tin cậy của chính những số liệu Minh đang trình bày",
        "Đúng. Vì tựa bục thiếu trụ vững, khoanh tay thể hiện tâm thế phòng vệ khép kín và nhìn xuống sàn né tránh ánh mắt làm xói mòn uy tín diễn giả.",
        [
            ("Tạo phong thái điềm tĩnh, tập trung cao độ vào nội dung chuyên môn mà không bị chi phối bởi biểu cảm khán giả", "Sai. Vì sự điềm tĩnh thể hiện qua lưng thẳng, chân mở bằng vai, tay mở tự nhiên và ánh mắt trực diện 3–5 giây, không phải né tránh ánh nhìn."),
            ("Giúp khán giả dồn toàn bộ sự chú ý vào âm thanh giọng nói vì không bị phân tâm bởi các chuyển động tay chân", "Sai. Vì ngôn ngữ cơ thể thiếu tự tin gửi tín hiệu mâu thuẫn trực tiếp với lời nói, khiến khán giả nghi ngờ mức độ am hiểu của người nói."),
            ("Chỉ ảnh hưởng nhỏ đến điểm hình thức, không tác động tới mức độ thuyết phục nếu số liệu trên slide đã chính xác", "Sai. Vì ấn tượng trực quan từ ánh mắt, tư thế và cử chỉ quyết định lớn đến niềm tin của người nghe đối với thông điệp và số liệu."),
        ],
    ),
    (
        11,
        "Trong cuộc thi ý tưởng sinh viên quy định 5 phút trình bày, nhóm của Huy nói rất kỹ phần bối cảnh và sa đà kể thêm hai ví dụ phụ ở giữa thân bài. Khi chuông báo hết giờ vang lên, nhóm bị cắt ngang lúc chưa kịp nêu giải pháp và kết bài. Nguyên nhân trực tiếp nào gây ra sự cố này?",
        "Thiếu luyện tập bấm giờ theo mốc thời gian cứng và không chủ động lược bớt ví dụ phụ khi thấy quỹ giờ bị co hẹp",
        "Đúng. Vì quản lý thời gian yêu cầu diễn tập ít nhất 3 lần với đồng hồ bấm giờ, thiết lập mốc cứng 15–70–15 và biết cắt ví dụ phụ để bảo vệ phần kết.",
        [
            ("Quy định 5 phút của ban tổ chức quá ngắn nên không thể trình bày trọn vẹn cả Mở bài, Thân bài và Kết bài", "Sai. Vì 5 phút hoàn toàn đủ cho cấu trúc chuẩn (45 giây Mở bài – 3 phút 30 giây Thân bài – 45 giây Kết bài) nếu kiểm soát tốt mốc giờ."),
            ("Huy đã dành quá nhiều thời gian cho việc tương tác mời khán giả giơ tay ở đầu giờ nên bị thiếu thời gian cuối", "Sai. Vì dữ kiện tình huống chỉ rõ lỗi nằm ở việc sa đà vào phần bối cảnh và hai ví dụ phụ ở giữa thân bài chứ không phải tương tác mở đầu."),
            ("Nhóm chưa tăng tốc độ nói lên mức 200 từ/phút ngay từ phút đầu tiên để dư ra hai phút dự phòng cho phần cuối", "Sai. Vì tăng tốc độ nói quá nhanh làm giảm chất lượng tiếp thu; giải pháp đúng là tinh giản ví dụ phụ và bám sát mốc thời gian đã luyện tập."),
        ],
    ),
    (
        11,
        "Vào phút thứ 7 của bài báo cáo 12 phút trong lớp học buổi chiều, diễn giả nhận thấy nhiều sinh viên bắt đầu cúi xuống xem điện thoại và ngáp dài, dù bài nói vẫn đúng nội dung giáo trình. Điểm thiếu hụt lớn nhất trong kỹ thuật dẫn dắt là gì?",
        "Thiếu hoạt động tái kích hoạt sự chú ý mỗi 2 đến 3 phút như đổi nhịp giọng, bước gần lại hoặc đặt câu hỏi tương tác",
        "Đúng. Vì sức tập trung của người nghe giảm nhanh sau 2–3 phút độc thoại một chiều; diễn giả cần chủ động tạo điểm chạm tương tác và thay đổi nhịp điệu.",
        [
            ("Diễn giả chưa chiếu thêm nhiều trang văn bản dài hơn để sinh viên bận rộn ghi chép và không có thời gian xem điện thoại", "Sai. Vì chiếu thêm văn bản dài khiến lớp học càng mệt mỏi hơn; sự tập trung được khơi lại bằng tương tác hai chiều chứ không phải chép bài."),
            ("Thời lượng bài báo cáo 12 phút vượt quá giới hạn chịu đựng tự nhiên của sinh viên đại học trong khung giờ buổi chiều", "Sai. Vì bài nói 12 phút vẫn rất cuốn hút nếu diễn giả xen kẽ câu hỏi ngắn, biểu quyết giơ tay và điều biến giọng nói mỗi 2–3 phút."),
            ("Diễn giả chưa nhắc nhở nghiêm khắc và yêu cầu giảng viên trừ điểm chuyên cần đối với những bạn không chú ý nghe", "Sai. Vì dùng biện pháp kỷ luật hành chính không giải quyết nguyên nhân gốc rễ là cách trình bày đơn điệu, thiếu tương tác thu hút."),
        ],
    ),
    (
        11,
        "Ở phần Q&A, khi giám khảo mới nêu được nửa câu hỏi về tính khả thi tài chính, sinh viên vội cắt ngang: 'Dạ em hiểu ý thầy rồi, thực ra nhóm em dùng công nghệ mới nên rất tiết kiệm...'. Phản xạ này vi phạm cùng lúc hai bước nào trong quy trình Q&A chuẩn?",
        "Vi phạm Bước 1 (ngắt lời không lắng nghe trọn vẹn) và Bước 2 (không ghi nhận, làm rõ trọng tâm câu hỏi của giám khảo)",
        "Đúng. Vì cắt ngang nửa câu thể hiện sự thiếu tôn trọng người hỏi (lỗi Bước 1) và dễ trả lời lệch ý thực sự vì chưa nghe hết, chưa tóm tắt xác nhận (lỗi Bước 2).",
        [
            ("Vi phạm Bước 3 (không dùng câu tiếng Anh) và Bước 4 (quên gửi email cảm ơn hội đồng ngay sau khi rời phòng)", "Sai. Vì Bước 3 yêu cầu trả lời thẳng trọng tâm bằng tiếng Việt rõ ràng theo PREP, còn Bước 4 là hỏi xác nhận sự hài lòng ngay tại chỗ."),
            ("Vi phạm kỹ thuật Nhìn – Xoay – Nói và vi phạm tỷ lệ phân bổ thời lượng 15% cho phần mở bài thuyết trình", "Sai. Vì đây là tình huống trong phiên hỏi đáp Q&A, không liên quan đến tỷ lệ thời lượng mở bài hay kỹ thuật xoay người với slide."),
            ("Chỉ vi phạm nhẹ về âm lượng giọng nói, còn việc đoán trước ý giám khảo giúp tiết kiệm thời gian cho cả hội đồng", "Sai. Vì đoán trước và ngắt lời giám khảo là lỗi giao tiếp nghiêm trọng, thường dẫn đến hiểu sai câu hỏi và tạo ấn tượng bảo thủ."),
        ],
    ),
    (
        11,
        "Khi giám khảo hỏi: 'Nếu lượng người dùng tăng gấp 5 lần, máy chủ của nhóm chịu tải được không?', sinh viên trả lời suốt 2 phút về quá trình lập trình giao diện, ngôn ngữ viết mã và khó khăn khi làm việc nhóm mà vẫn chưa nói rõ có chịu tải được hay không. Lỗi phân tích chính ở đây là gì?",
        "Trả lời vòng vo lạc trọng tâm, thiếu câu kết luận trực diện (Point) ngay đầu câu trả lời theo cấu trúc PREP",
        "Đúng. Vì khi không mở đầu bằng kết luận trực diện (Có/Không/Mức chịu tải cụ thể) và sa đà vào chi tiết không liên quan, hội đồng đánh giá diễn giả né tránh vấn đề.",
        [
            ("Sinh viên đã trả lời quá ngắn gọn khiến ban giám khảo chưa thấy được công sức lập trình vất vả của cả nhóm", "Sai. Vì câu trả lời kéo dài 2 phút là quá dài và lan man; điều giám khảo cần là câu trả lời trực diện kèm lý do kỹ thuật và dẫn chứng ngắn."),
            ("Sinh viên quên quay lại trang chiếu mở đầu để chiếu lại tiêu đề đề tài trong lúc đang giải thích về mã nguồn", "Sai. Vì chiếu lại trang bìa không giải quyết được việc trả lời sai trọng tâm câu hỏi về khả năng chịu tải máy chủ."),
            ("Câu hỏi của giám khảo mang tính chuyên sâu kỹ thuật nên sinh viên bắt buộc phải trình bày lại từ đầu quy trình làm việc", "Sai. Vì câu hỏi chuyên sâu càng đòi hỏi trả lời đi thẳng vào cơ chế chịu tải và dẫn chứng thử tải thực tế thay vì kể chuyện hậu trường."),
        ],
    ),
    (
        11,
        "Trong phiên phản biện dự án cộng đồng, một giảng viên hỏi về tỷ lệ tái sử dụng sản phẩm sau 6 tháng — dữ liệu mà nhóm chưa từng khảo sát. Sinh viên lúng túng tự ước đoán bừa một con số 'khoảng 85%' để tránh bị đánh giá yếu. Vì sao cách xử lý này lại gây rủi ro lớn nhất?",
        "Đánh mất sự trung thực học thuật và dễ bị phát hiện thiếu căn cứ khi hội đồng hỏi sâu thêm về phương pháp đo lường",
        "Đúng. Vì với câu hỏi ngoài dữ liệu hiện có, chuẩn mực Q&A là thẳng thắn thừa nhận, nêu phạm vi dữ liệu đã có và cam kết gửi bổ sung kiểm chứng sau.",
        [
            ("Con số 85% là mức tỷ lệ quá cao so với mặt bằng chung, nếu sinh viên tự ước đoán thấp hơn khoảng 50% thì sẽ hợp lý", "Sai. Vì dù ước đoán 50% hay 85%, việc bịa đặt số liệu không có cơ sở kiểm chứng đều vi phạm tính trung thực và phá hủy niềm tin hội đồng."),
            ("Sinh viên không nhấn giọng và ngắt nghỉ 2 giây trước khi đọc con số 85% nên thiếu sức thuyết phục đối với giảng viên", "Sai. Vì kỹ thuật giọng nói không thể che lấp hay hợp thức hóa một con số không tồn tại trong dữ liệu nghiên cứu của nhóm."),
            ("Hội đồng chỉ đánh giá cao những nhóm nhớ thuộc lòng mọi con số thống kê mà không cần phải kiểm chứng nguồn dữ liệu", "Sai. Vì hội đồng chuyên môn đánh giá cao tư duy phản biện trung thực và thái độ cầu thị hơn là việc chống chế bằng số liệu giả."),
        ],
    ),
    (
        11,
        "Sau khi trình bày xong biểu đồ cuối cùng của dự án gia sư tình nguyện, bạn Trang bấm sang trang 'Thank You!' và nói vội: 'Bài thuyết trình của nhóm em đến đây là hết ạ, cảm ơn thầy cô đã lắng nghe'. Hệ quả nhận thức lớn nhất của cái kết này là gì?",
        "Cắt cụt mạch cảm xúc đột ngột, bỏ lỡ hiệu ứng ghi nhớ cuối cùng và khiến khán giả không biết cần hành động gì tiếp theo",
        "Đúng. Vì kết bài cụt lủn biến 45 giây đắt giá nhất thành lời thông báo dừng nói, khiến thông điệp chính bị mờ nhạt và không tạo ra chuyển đổi hành động.",
        [
            ("Giúp bài thuyết trình trở nên gọn gàng, lịch sự và tạo điều kiện để phần hỏi đáp Q&A bắt đầu sớm hơn dự kiến", "Sai. Vì sự gọn gàng chuyên nghiệp đến từ 45 giây kết bài có chủ đích (Tóm tắt – Thông điệp – Hành động), không phải việc bỏ trống phần kết."),
            ("Chỉ gây ảnh hưởng nhẹ về mặt thẩm mỹ slide, còn toàn bộ lập luận ở thân bài vẫn giữ nguyên 100% sức ảnh hưởng", "Sai. Vì 30–60 giây cuối quyết định tới 70% dư âm đọng lại; cái kết buông xuôi làm giảm mạnh hiệu quả ghi nhớ của cả phần thân bài trước đó."),
            ("Thể hiện sự khiêm tốn của sinh viên vì không gây áp lực buộc ban giám khảo phải thực hiện lời kêu gọi hành động", "Sai. Vì lời kêu gọi hành động (CTA) phù hợp là bước dẫn dắt tự nhiên giúp khán giả biết cách đồng hành, không phải hành vi ép buộc."),
        ],
    ),
    (
        11,
        "Trong 30 giây cuối cùng của buổi thuyết trình ứng dụng học từ vựng, diễn giả bất ngờ nói thêm: 'À ngoài ra nhóm em cũng đang định làm thêm tính năng luyện phát âm tiếng Nhật và bán sách in nữa nhưng chưa kịp thiết kế'. Hai hậu quả trực tiếp của lỗi này là gì?",
        "Làm loãng các luận điểm cốt lõi đã chứng minh ở thân bài và gây cảm giác bài nói thiếu chuẩn bị vì ý tưởng bỏ lửng",
        "Đúng. Vì việc đưa thêm tính năng mới chưa chứng minh vào phút chót làm phân tán sự tập trung của khán giả và giảm tính thuyết phục của toàn bài.",
        [
            ("Kéo dài bài nói thêm đúng 10 giây và buộc ban giám khảo phải đặt thêm câu hỏi về thị trường sách in tiếng Nhật", "Sai. Vì tác hại cốt lõi không chỉ là kéo dài vài giây mà là phá hủy sự cô đọng của thông điệp chính và lộ sự thiếu kiểm soát kịch bản."),
            ("Giúp hội đồng thấy được tầm nhìn mở rộng phong phú của nhóm, chỉ tiếc là diễn giả chưa chuẩn bị thêm slide minh họa", "Sai. Vì tầm nhìn mở rộng nếu cần phải được đưa vào lộ trình phát triển ở thân bài có minh chứng, không được chèn ngẫu hứng vào phần kết."),
            ("Làm tăng kỳ vọng của người nghe về giá trị ứng dụng và giúp che lấp những hạn chế nhỏ ở phần phân tích dữ liệu trước đó", "Sai. Vì một ý tưởng bỏ lửng chưa thiết kế ở phút cuối không thể che lấp hạn chế mà ngược lại càng làm lộ sự thiếu chặt chẽ."),
        ],
    ),
    (
        11,
        "So sánh hai lời kêu gọi hành động (CTA) ở cuối bài thuyết trình chiến dịch hiến máu: CTA 1 'Rất mong các bạn sinh viên sẽ tích cực hưởng ứng phong trào thiện nguyện ý nghĩa này' và CTA 2 'Hãy quét mã QR trên màn hình ngay lúc này để đăng ký khung giờ hiến máu sáng Chủ nhật trong 30 giây'. Nhận định phân tích nào chính xác nhất?",
        "CTA 2 hiệu quả hơn vì chỉ rõ một hành động cụ thể, đo lường được và dễ thực hiện ngay tại chỗ trong 30 giây",
        "Đúng. Vì CTA 1 còn chung chung mơ hồ khiến khán giả dễ quên sau khi rời phòng, còn CTA 2 hạ thấp rào cản hành động xuống thao tác quét mã tức thì.",
        [
            ("CTA 1 hiệu quả hơn vì sử dụng ngôn từ trang trọng, truyền cảm hứng rộng mở và không tạo cảm giác vội vàng cho người nghe", "Sai. Vì ngôn từ chung chung thiếu bước hành động cụ thể thường dẫn đến tỷ lệ tham gia thực tế rất thấp sau buổi thuyết trình."),
            ("Cả hai CTA đều đạt hiệu quả ngang nhau miễn là diễn giả nói với âm lượng lớn và nhìn bao quát toàn bộ hội trường", "Sai. Vì dù giọng nói và ánh mắt tốt, một CTA mơ hồ không định hướng bước đi đầu tiên vẫn khó chuyển hóa cảm xúc thành hành động."),
            ("CTA 2 kém tinh tế hơn vì yêu cầu khán giả dùng điện thoại ngay trong hội trường sẽ làm mất trật tự buổi thuyết trình", "Sai. Vì mời khán giả quét mã QR đăng ký ngay trên slide cuối là kỹ thuật chuyển đổi hành động chuẩn mực và rất hiệu quả trong thuyết trình."),
        ],
    ),
    (
        11,
        "Một sinh viên viết câu thông điệp kết bài dài 42 từ: 'Tóm lại, qua tất cả các phân tích và khảo sát thực tế rất chi tiết ở trên, chúng ta có thể thấy rằng nền tảng của nhóm em không chỉ tiết kiệm chi phí mà còn giúp tối giản quy trình và mang lại nhiều lợi ích cho sinh viên'. Lỗi lớn nhất của câu thông điệp này là gì?",
        "Quá dài (42 từ) và chứa nhiều cụm từ đệm rườm rà nên mất tính cô đọng, khó ghi nhớ và không tạo được nhịp điệu đọng lại",
        "Đúng. Vì thông điệp then chốt chuẩn cần dưới 15–20 từ, loại bỏ hết từ đệm ('tóm lại, qua tất cả...') và giữ lại những từ khóa đắt giá nhất.",
        [
            ("Chưa đưa thêm ít nhất ba con số phần trăm chi tiết từ bảng khảo sát vào ngay trong câu thông điệp kết bài", "Sai. Vì nhồi thêm nhiều số liệu vào câu thông điệp cuối càng làm câu dài và khó nhớ; số liệu chi tiết đã được chứng minh ở thân bài."),
            ("Thiếu câu cảm ơn hội đồng và thiếu lời giới thiệu lại tên đầy đủ của từng thành viên thực hiện dự án", "Sai. Vì tên thành viên không nằm trong câu thông điệp cốt lõi; thông điệp chỉ cần gói gọn giá trị tinh túy nhất của bài nói."),
            ("Sử dụng từ 'sinh viên' ở cuối câu làm thu hẹp phạm vi áp dụng của dự án đối với các đối tượng khán giả khác", "Sai. Vì xác định rõ đối tượng thụ hưởng là sinh viên là điểm tốt; lỗi cốt lõi nằm ở độ dài 42 từ quá rườm rà và thiếu sức nặng nhịp điệu."),
        ],
    ),
    (
        11,
        "Trong buổi bảo vệ đồ án kỹ thuật có thời lượng 8 phút trước hội đồng giảng viên, nhóm của Khoa thiết kế phần kết bài chỉ gồm một câu chuyện cảm động dài 2 phút về tuổi thơ nhưng không tóm tắt lại 3 kết quả kỹ thuật chính và không có đề xuất hành động cụ thể. Phân tích nào chỉ ra đúng điểm chưa phù hợp?",
        "Lệch mục tiêu bối cảnh bảo vệ đồ án và chiếm quá nhiều thời lượng kết bài, thiếu bước tóm tắt ý chính lẫn đề xuất cụ thể",
        "Đúng. Vì với báo cáo học thuật/bảo vệ đồ án, công thức Tóm tắt → Thông điệp → Hành động trong khoảng 15% thời lượng (khoảng 1 phút) mới là lựa chọn phù hợp nhất.",
        [
            ("Kỹ thuật kể chuyện ở phần kết bị cấm sử dụng trong mọi bài thuyết trình có sự tham gia của giảng viên đại học", "Sai. Vì kể chuyện (như Kết vòng tròn) vẫn dùng tốt trong thuyết trình truyền cảm hứng hoặc sản phẩm xã hội nếu ngắn gọn và gắn liền mở đầu."),
            ("Câu chuyện 2 phút là quá ngắn để tạo được cảm xúc mạnh mẽ nên chưa đủ sức thuyết phục hội đồng chấm điểm", "Sai. Vì trong bài 8 phút, phần kết chuẩn chỉ khoảng 1 phút 10 giây (15%); kéo dài 2 phút khiến phần kết lấn sang thời lượng thân bài."),
            ("Nhóm của Khoa đã làm đúng vì cảm xúc ở phần kết luôn quan trọng hơn việc hệ thống hóa lại các kết quả đã chứng minh", "Sai. Vì trong bảo vệ đồ án, hội đồng cần sự hệ thống hóa ngắn gọn các kết quả cốt lõi và đề xuất ứng dụng rõ ràng thay vì câu chuyện tách rời."),
        ],
    ),
    (
        11,
        "Khi kết thúc câu trả lời phản biện dài 40 giây theo đúng cấu trúc PREP, sinh viên lập tức cúi đầu im lặng và quay mắt sang hướng khác mà bỏ qua Bước 4 của quy trình Q&A. Điểm hụt đáng tiếc của hành động này là gì?",
        "Thiếu bước hỏi xác nhận lại với người hỏi để kiểm tra xem câu trả lời đã tháo gỡ trọn vẹn băn khoăn của họ hay chưa",
        "Đúng. Vì Bước 4 (Xác nhận lại bằng câu hỏi lịch sự) giúp khép lại vòng giao tiếp chuyên nghiệp, thể hiện thái độ cầu thị và tránh bỏ sót ý cần làm rõ.",
        [
            ("Làm mất cơ hội đọc lại toàn bộ phần tóm tắt của bài thuyết trình thêm một lần nữa trước khi sang câu hỏi tiếp theo", "Sai. Vì Bước 4 không phải là lặp lại phần tóm tắt bài nói mà là một câu hỏi ngắn kiểm tra sự hài lòng của người đặt câu hỏi."),
            ("Khiến người hỏi hiểu lầm rằng diễn giả không muốn tiếp nhận thêm bất kỳ câu hỏi nào từ các thành viên khác", "Sai. Vì việc quay sang hướng khác có thể hiểu là chờ câu hỏi mới, nhưng điểm thiếu chính xác nhất là chưa xác nhận với người vừa hỏi."),
            ("Vi phạm nguyên tắc không được phép giữ im lặng quá 2 giây trong bất kỳ giai đoạn nào của phiên bảo vệ đồ án", "Sai. Vì khoảng lặng 2–3 giây là kỹ thuật tốt trong trình bày; lỗi ở đây là bỏ qua bước giao tiếp xác nhận ở cuối quy trình Q&A."),
        ],
    ),
    (
        11,
        "Trong buổi thực hành đóng vai tại lớp (Practical Lab), sau khi nhận góp ý từ bạn cặp rằng mình đang nói quá nhanh và chưa có CTA rõ ràng, một sinh viên chỉ ghi chú vào vở rồi ngồi nghỉ mà bỏ qua vòng thực hành lại (Re-pitching Loop). Sinh viên này đã đánh mất lợi ích cốt lõi nào?",
        "Đánh mất cơ hội sửa lỗi tức thì bằng hành động thực tế để chuyển hóa phản hồi lý thuyết thành phản xạ cơ thể và giọng nói",
        "Đúng. Vì vòng Re-pitching Loop giúp sinh viên áp dụng ngay góp ý vào lần nói thứ hai, biến nhận thức trên giấy thành tiến bộ đo được ngay tại lớp.",
        [
            ("Đánh mất cơ hội thiết kế lại toàn bộ màu sắc và phông chữ của bộ slide đã hoàn thiện từ buổi học trước", "Sai. Vì vòng Re-pitching Loop ở Session 03 tập trung vào chỉnh sửa ngay lập tức phần kết bài, giọng nói, hình thể và phản xạ Q&A."),
            ("Không thể hoàn thành bài kiểm tra trắc nghiệm cuối giờ vì đề thi chỉ hỏi về các tình huống diễn ra trong vòng nói lại", "Sai. Vì bài trắc nghiệm bao quát cả lý thuyết giọng nói, ngôn ngữ cơ thể, quản lý giờ, Q&A và kết bài; thiệt hại thực tế là mất phản xạ thực hành."),
            ("Không có dữ liệu số liệu khảo sát mới để đưa thêm vào trang slide kết bài trong tuần học tiếp theo", "Sai. Vì vòng thực hành lại không nhằm tạo thêm số liệu khảo sát mà nhằm rèn kỹ năng diễn đạt và kiểm chứng tiến bộ ngay sau góp ý."),
        ],
    ),

    # ==========================================================================
    # PHẦN 3: 12 CÂU SÁNG TẠO & THIẾT KẾ GIẢI PHÁP (difficulty = 6)
    # ==========================================================================
    (
        6,
        "Bạn cần chuẩn bị kịch bản đọc cho câu chốt phần thân bài: 'Chỉ sau 30 ngày thử nghiệm, ứng dụng đã giúp 500 sinh viên giảm 25% chi tiêu lãng phí mỗi tháng'. Cách đánh dấu kịch bản điều phối giọng nói nào giúp tạo sức nặng cao nhất?",
        "Đánh dấu nhấn giọng ở '30 ngày', '500 sinh viên', 'giảm 25%'; giảm chậm tốc độ ở vế sau và chèn dấu nghỉ '//' 2 giây sau câu",
        "Đúng. Vì cách đánh dấu này kết hợp chuẩn xác cả ba kỹ thuật âm học: nhấn từ khóa/số liệu, giảm tốc độ ở kết quả cốt lõi và ngắt nghỉ 2 giây tạo dư âm.",
        [
            ("Đánh dấu tăng tốc độ nhanh dần về cuối câu, đọc liền mạch không nghỉ để nối gấp sang trang slide kết bài ngay lập tức", "Sai. Vì tăng tốc ở con số kết quả 25% và không có khoảng nghỉ sẽ khiến điểm sáng lớn nhất của thân bài trôi qua mờ nhạt."),
            ("Đánh dấu gạch chân nhấn mạnh vào các từ 'chỉ sau', 'đã', 'của', 'mỗi' và giữ nguyên âm lượng nhỏ đều cho các con số", "Sai. Vì nhấn vào từ phụ và hạ nhỏ các con số định lượng đi ngược lại hoàn toàn quy tắc nhấn từ khóa trong kỹ thuật giọng nói."),
            ("Đánh dấu ngừng nghỉ 3 giây sau từng từ một trong suốt cả câu để tạo cảm giác trang trọng và kịch tính cho người nghe", "Sai. Vì ngắt nghỉ sau mọi từ sẽ phá vỡ nhịp điệu tự nhiên của câu tiếng Việt, tạo cảm giác rời rạc và gượng gạo."),
        ],
    ),
    (
        6,
        "Trong bài thuyết trình quy định 5 phút, khi đang trình bày ở phút thứ 3:45 (còn 1 phút 15 giây), bạn nhận ra mình vẫn còn 2 ví dụ phụ ở phần thân bài và toàn bộ phần kết bài chưa nói. Phương án xử lý thời gian linh hoạt nào chuyên nghiệp nhất?",
        "Chủ động lược bỏ hai ví dụ phụ, chốt gọn luận điểm thân bài trong 30 giây và giữ trọn 45 giây cho phần kết bài chuẩn",
        "Đúng. Vì khi thiếu giờ, nguyên tắc quản lý thời gian là cắt bớt chi tiết/ví dụ phụ ở thân bài để bảo toàn trọn vẹn phần Kết bài và kết thúc đúng giờ.",
        [
            ("Cố gắng nói nhanh gấp đôi qua cả hai ví dụ phụ rồi cắt bỏ hoàn toàn phần kết bài bằng câu 'Em xin hết' ngay phút 5:00", "Sai. Vì hy sinh phần kết bài để giữ hai ví dụ phụ làm mất đi 70% dư âm ghi nhớ cuối cùng và không còn CTA cho người nghe."),
            ("Giữ nguyên tốc độ và nói đủ cả hai ví dụ phụ lẫn phần kết bài dù biết chắc sẽ bị lố giờ khoảng 2 phút so với quy định", "Sai. Vì để cháy giờ thể hiện sự thiếu chuyên nghiệp và có nguy cơ bị hội đồng ngắt lời giữa chừng trước khi kịp chốt thông điệp."),
            ("Dừng lại xin phép hội đồng cộng thêm 3 phút vì các ví dụ phụ rất hay và nhóm đã mất nhiều công sức chuẩn bị ở nhà", "Sai. Vì xin thêm giờ phá vỡ kỷ luật thời gian chung của buổi bảo vệ; diễn giả bản lĩnh phải tự điều tiết nội dung gọn trong khung giờ cho phép."),
        ],
    ),
    (
        6,
        "Bạn chuẩn bị thuyết trình 10 phút về chủ đề 'Quản lý thời gian cho sinh viên' vào tiết cuối buổi chiều trước 90 sinh viên đang có dấu hiệu uể oải. Kế hoạch phối hợp tương tác và hình thể nào giúp duy trì sự tập trung xuyên suốt bài nói?",
        "Mở đầu bằng câu hỏi giơ tay biểu quyết, cứ 3 phút đổi nhịp giọng kết hợp bước gần khán giả và đặt câu hỏi ngắn gọi tên vấn đề",
        "Đúng. Vì kế hoạch này chủ động tái kích hoạt sự chú ý theo chu kỳ 2–3 phút bằng câu hỏi ngắn, biểu quyết, chuyển động sân khấu và điều biến giọng nói.",
        [
            ("Đứng yên sau bục giảng giữ giọng đều trầm ấm, chiếu liên tục 18 slide nhiều chữ và chỉ đặt duy nhất một câu hỏi ở phút thứ 10", "Sai. Vì độc thoại một chiều suốt 10 phút không có điểm tương tác giữa giờ sẽ khiến khán phòng buổi chiều nhanh chóng mất tập trung."),
            ("Mời từng sinh viên ở cả ba dãy bàn đứng dậy tự giới thiệu bản thân trong 5 phút đầu rồi mới bắt đầu trình bày nội dung chính", "Sai. Vì mất tới 50% thời lượng cho phần giới thiệu rời rạc làm hỏng cấu trúc 15–70–15 và không đủ thời gian giải quyết trọng tâm bài học."),
            ("Tắt toàn bộ đèn hội trường cho tối hẳn để màn chiếu sáng rõ hơn và yêu cầu cả lớp giữ im lặng ghi chép theo từng slide", "Sai. Vì tắt đèn tối trong tiết cuối buổi chiều dễ gây buồn ngủ và hạn chế hoàn toàn giao tiếp bằng ánh mắt giữa diễn giả với khán giả."),
        ],
    ),
    (
        6,
        "Trong vòng chung kết cuộc thi khởi nghiệp, giám khảo chất vấn: 'Chi phí vận hành máy chủ có làm dự án lỗ nặng khi số người dùng tăng lên 5.000 bạn không?'. Kịch bản trả lời nào áp dụng trọn vẹn quy trình 4 bước Q&A và cấu trúc PREP?",
        "Nghe hết câu; cảm ơn và xác nhận ý về chi phí mở rộng; chốt mức 1.200đ/người dùng kèm lý do đám mây co giãn, dẫn chứng chạy thử; rồi hỏi xác nhận",
        "Đúng. Vì kịch bản này tuân thủ đủ 4 bước (Lắng nghe → Ghi nhận/Làm rõ → Trả lời thẳng trọng tâm theo PREP có số liệu dẫn chứng → Xác nhận lại).",
        [
            ("Mỉm cười ngắt lời nhẹ để trấn an giám khảo; kể quá trình chọn nhà cung cấp trong 1 phút; cuối cùng hứa sẽ giảm giá gói dịch vụ nếu lỗ", "Sai. Vì ngắt lời vi phạm Bước 1, kể vòng vo thiếu kết luận ngay đầu câu vi phạm PREP và lời hứa chung chung thiếu căn cứ thuyết phục."),
            ("Lắng nghe hết câu; nói ngay 'Dạ chắc chắn không lỗ đâu ạ' rồi chuyển nhanh sang giải thích giao diện đẹp mắt của ứng dụng để đổi chủ đề", "Sai. Vì trả lời khẳng định suông thiếu lý do (R) và dẫn chứng (E), đồng thời lái sang giao diện là lỗi lạc đề và thiếu Bước 4 xác nhận."),
            ("Cảm ơn giám khảo; xin phép mở bảng tính Excel 20 cột lên màn chiếu lớn để đọc lần lượt từng khoản chi phí nhỏ trong 3 phút liên tục", "Sai. Vì sa đà vào bảng chi tiết 20 cột trong 3 phút làm loãng câu trả lời và vi phạm tính ngắn gọn, đúng trọng tâm của phần Q&A."),
        ],
    ),
    (
        6,
        "Tại buổi bảo vệ đồ án, giám khảo đặt một câu hỏi sâu về quy định pháp lý thuế cho mô hình kinh doanh mới — phần nằm ngoài phạm vi nhóm đã khảo sát. Kịch bản ứng xử nào vừa giữ vững bản lĩnh vừa ghi điểm cầu thị với hội đồng?",
        "Lắng nghe trọn vẹn, cảm ơn câu hỏi, thẳng thắn nhận chưa có số liệu kiểm chứng phần này và hẹn gửi bổ sung sau buổi bảo vệ",
        "Đúng. Vì cách ứng xử này đúng chuẩn Bước 1–2–3 cho câu hỏi ngoài dữ liệu: giữ sự trung thực, điềm tĩnh, không bịa đặt và có cam kết hành động cụ thể sau đó.",
        [
            ("Im lặng cúi đầu trong 10 giây rồi trả lời ngắn gọn 'Phần này không nằm trong yêu cầu đề bài nên nhóm em không cần tìm hiểu ạ'", "Sai. Vì thái độ né tránh và đổ lỗi cho đề bài tạo cảm giác thiếu cầu thị, làm giảm mạnh thiện cảm của hội đồng chấm điểm."),
            ("Chủ động suy đoán một mức thuế suất hợp lý theo cảm tính cá nhân và trình bày thật tự tin để hội đồng tin rằng nhóm đã nghiên cứu kỹ", "Sai. Vì tự suy đoán số liệu pháp lý không có căn cứ là rủi ro nghiêm trọng, dễ bị phản biện ngược và làm mất uy tín học thuật."),
            ("Cười xòa nhận lỗi rồi lập tức chuyển sang mời giám khảo khác đặt câu hỏi về phần kỹ thuật mà nhóm mình tự tin nhất", "Sai. Vì lảng tránh nhanh mà không ghi nhận giá trị câu hỏi và không có cam kết kiểm chứng bổ sung thể hiện sự thiếu chuyên nghiệp."),
        ],
    ),
    (
        6,
        "Bạn có 48 giờ trước buổi thuyết trình cá nhân dài 5 phút (chấm điểm giọng nói, ngôn ngữ cơ thể, quản lý giờ và kết bài). Lộ trình luyện tập nào giúp giảm tối đa rủi ro quay lưng đọc slide và cháy giờ?",
        "Lập thẻ từ khóa hoặc Presenter View; diễn tập tối thiểu 3 lần có bấm giờ mốc 0:45–4:15–5:00; quay video tự rà lỗi mắt/tay và chạy Re-pitching Loop",
        "Đúng. Vì lộ trình này kết hợp đủ công cụ thoát lệ thuộc slide, kỷ luật 3 lần bấm giờ theo mốc cứng 15–70–15 và vòng sửa lỗi trực tiếp qua phản hồi.",
        [
            ("Viết thêm lời giải thích chi tiết lên toàn bộ các trang slide để lên bục đọc cho chắc chắn, sau đó nhẩm thầm một lần trong đầu trước khi ngủ", "Sai. Vì đưa thêm chữ lên slide làm tăng thói quen đọc màn chiếu, còn chỉ nhẩm thầm không giúp rèn giọng nói, hơi thở và kiểm soát thời gian thực."),
            ("Chỉ tập trung chỉnh sửa màu sắc và hiệu ứng chuyển trang slide suốt 46 giờ, còn 2 giờ cuối mới xem qua lời thoại mở bài và kết bài", "Sai. Vì không dành thời gian diễn tập thành tiếng với đồng hồ bấm giờ là nguyên nhân hàng đầu gây nói quá nhanh hoặc cháy giờ trên sân khấu."),
            ("Học thuộc lòng từng dấu chấm phẩy của kịch bản dài 1.000 từ để lên sân khấu đọc một mạch đúng tốc độ 200 từ/phút cho tròn 5 phút", "Sai. Vì 1.000 từ trong 5 phút tương đương 200 từ/phút (vượt chuẩn 130–150 từ/phút) và học thuộc cứng từng chữ dễ gây vấp váp, mất tự nhiên."),
        ],
    ),
    (
        6,
        "Bạn cần soạn kịch bản 45 giây kết bài theo công thức 'Tóm tắt → Thông điệp → Hành động' cho dự án 'Ứng dụng đặt lịch học nhóm StudyMate'. Phương án lời thoại nào đảm bảo đủ cả 3 bước và đúng thời lượng?",
        "Điểm lại 2 lợi ích (ghép nhóm 30 giây, nhắc lịch tự động) → Chốt thông điệp 'Học nhóm đúng người, bứt phá đúng nhịp' → Mời quét mã QR dùng thử ngay",
        "Đúng. Vì lời thoại tuần tự đi qua Tóm tắt (15s) → Thông điệp ngắn gọn dưới 15 từ (15s) → Lời kêu gọi hành động cụ thể thực hiện ngay tại chỗ (15s).",
        [
            ("Chào tạm biệt hội đồng → Nêu thêm ý tưởng mở rộng sang ứng dụng tìm việc làm thêm → Mời thầy cô gửi nhận xét vào cuối tuần sau", "Sai. Vì kịch bản này thiếu bước tóm tắt, phạm lỗi đưa thêm ý mới vào phần kết và CTA bị trì hoãn thiếu tính tức thì."),
            ("Đọc lại chi tiết toàn bộ 4 biểu đồ khảo sát ở thân bài → Nêu tên 5 thành viên nhóm → Kết thúc bằng câu 'Xin chân thành cảm ơn ạ'", "Sai. Vì đọc lại chi tiết 4 biểu đồ làm cháy thời lượng 45 giây, đồng thời thiếu cả thông điệp cô đọng lẫn lời kêu gọi hành động cụ thể."),
            ("Nêu câu hỏi 'Mọi người có thấy học nhóm quan trọng không?' → Dừng lại chờ lớp thảo luận 2 phút → Bấm sang trang slide 'Thank You!'", "Sai. Vì mở thảo luận tự do kéo dài 2 phút ở phần kết làm mất nhịp chốt bài và để slide cuối trống rỗng thông điệp."),
        ],
    ),
    (
        6,
        "Ở đầu bài thuyết trình dự án 'Trạm nước uống miễn phí giảm chai nhựa tại ký túc xá', bạn đã kể chuyện một sinh viên thải ra hơn 300 vỏ chai mỗi năm. Cách kết bài nào kết hợp nhuần nhuyễn giữa 'Kết vòng tròn' và 'CTA hành động'?",
        "Quay lại hình ảnh 300 vỏ chai đầu bài, khẳng định chỉ cần một bình cá nhân tại trạm nước sẽ xóa bỏ con số đó, rồi mời quét QR đăng ký nhận bình ưu đãi",
        "Đúng. Vì phương án này khép trọn vòng tròn câu chuyện mở đầu bằng lời giải cụ thể, đồng thời chuyển hóa cảm xúc thành hành động quét QR ngay lập tức.",
        [
            ("Kể một câu chuyện hoàn toàn mới về ô nhiễm đại dương ở châu Âu, sau đó chúc mọi người có một ngày học tập vui vẻ và thành công", "Sai. Vì chuyển sang câu chuyện mới tách rời mở đầu không tạo được Kết vòng tròn, còn lời chúc chung chung không phải CTA."),
            ("Nhắc lại con số 300 vỏ chai đầu bài rồi phân tích thêm quy trình hóa học tái chế nhựa PET trong 2 phút cuối để tăng chiều sâu khoa học", "Sai. Vì đưa thêm kiến thức kỹ thuật mới vào phần kết làm loãng cảm xúc và thiếu hoàn toàn lời kêu gọi hành động cụ thể."),
            ("Chỉ chiếu lại bức ảnh đống chai nhựa ở đầu bài, giữ im lặng 10 giây rồi nói 'Mong các bạn hãy tự ý thức bảo vệ môi trường xanh sạch đẹp'", "Sai. Vì thiếu lời giải tích cực cho câu chuyện ban đầu và lời kêu gọi chung chung không có bước hành động khả thi ngay tại chỗ."),
        ],
    ),
    (
        6,
        "Từ đoạn nháp kết bài rườm rà: 'Hệ thống chấm công nhận diện mới của nhóm giúp thao tác nhanh hơn trước, giảm sai sót khi tổng hợp bảng công và đảm bảo minh bạch quyền lợi cho nhân viên', cách cô đọng thành câu thông điệp then chốt nào sắc nét nhất?",
        "'Nhanh hơn trong thao tác – Chuẩn hơn trong dữ liệu – Minh bạch hơn trong quyền lợi' (16 từ, nhịp điệu 3 vế đối xứng)",
        "Đúng. Vì câu thông điệp dài đúng 16 từ (dưới ngưỡng 20 từ), loại bỏ sạch từ đệm thừa và sử dụng cấu trúc đối xứng 3 vế dễ ghi nhớ sâu.",
        [
            ("'Như vậy có thể khẳng định rằng hệ thống chấm công nhận diện của nhóm chúng em vừa nhanh vừa chuẩn lại vừa minh bạch hơn trước rất nhiều'", "Sai. Vì câu dài tới 29 từ, chứa nhiều từ đệm thừa ('như vậy có thể khẳng định rằng...') làm mất lực nén và nhịp điệu cô đọng."),
            ("'Hệ thống chấm công công nghệ mới áp dụng thuật toán trí tuệ nhân tạo cho doanh nghiệp vừa và nhỏ tại Việt Nam năm nay'", "Sai. Vì câu này chỉ mô tả tên sản phẩm và phạm vi áp dụng, chưa đúc kết được ba giá trị lợi ích cốt lõi đã chứng minh."),
            ("'Nhanh chóng – Chính xác – Minh bạch – Tiết kiệm – Hiện đại – An toàn – Tiện lợi cho mọi phòng nhân sự doanh nghiệp'", "Sai. Vì liệt kê dàn trải tới 7 tính từ khiến người nghe bị nhiễu, không còn một điểm neo nhịp điệu 3 vế sắc gọn dễ thuộc."),
        ],
    ),
    (
        6,
        "Khi thiết kế trang slide cuối cùng cho buổi pitching dự án 'Nền tảng kết nối gia sư tình nguyện vùng cao' (trang này sẽ giữ trên màn hình suốt 5 phút Q&A), bố cục nội dung nào mang lại hiệu quả truyền thông cao nhất?",
        "Đặt câu thông điệp then chốt 16 từ ở trung tâm cỡ lớn, bên phải đặt mã QR đăng ký gia sư kèm dòng CTA rõ ràng và chân trang ghi thông tin liên hệ",
        "Đúng. Vì thiết kế này tận dụng tối đa 5 phút Q&A để khắc sâu thông điệp cốt lõi, cung cấp điểm chạm hành động tức thì qua mã QR và thuận tiện kết nối sau buổi nói.",
        [
            ("Đặt dòng chữ nghệ thuật 'Thank You for Listening!' chiếm 70% diện tích màn hình kèm ảnh động bông hoa nở rộ ở hai góc dưới", "Sai. Vì trang chiếu 'Thank You!' đơn thuần lãng phí 5 phút hiển thị quý giá mà không nhắc lại thông điệp hay tạo cơ hội hành động."),
            ("Thu nhỏ toàn bộ 10 trang chiếu trước đó thành 10 ô ảnh mini ghép kín màn hình để hội đồng tự nhìn lại trong lúc đặt câu hỏi", "Sai. Vì ghép 10 trang thu nhỏ gây rối mắt, chữ quá nhỏ không đọc được và làm mất hoàn toàn tiêu điểm thị giác của thông điệp cuối."),
            ("Liệt kê 15 dòng tài liệu tham khảo sách báo theo chuẩn học thuật cỡ chữ 12pt trải kín từ mép trên xuống mép dưới màn chiếu", "Sai. Vì danh mục tài liệu tham khảo nên đặt ở phụ lục báo cáo, không dùng thay cho thông điệp cốt lõi và mã QR hành động ở slide kết."),
        ],
    ),
    (
        6,
        "Một bản nháp kết bài của bạn học đang mắc 3 lỗi: (1) mở đầu bằng 'Bài em đến đây là hết', (2) chèn thêm 'À nhóm còn định làm app iOS nữa', (3) kết bằng 'Mong thầy cô ủng hộ'. Thứ tự 3 thao tác biên tập lại chuẩn xác nhất là gì?",
        "Xóa câu kết thụ động và ý app iOS phát sinh; bổ sung 1 câu tóm tắt + 1 thông điệp dưới 20 từ; thay lời chúc mơ hồ bằng 1 CTA cụ thể",
        "Đúng. Vì quy trình biên tập này xử lý dứt điểm cả 3 lỗi (bỏ câu buông xuôi, bỏ ý mới phút chót, bỏ CTA mơ hồ) và khôi phục trọn vẹn công thức 3 bước.",
        [
            ("Giữ lại ý app iOS nhưng viết thêm một đoạn giải thích dài 100 từ; giữ nguyên 'Mong thầy cô ủng hộ' và chỉ bỏ câu 'Bài em đến đây là hết'", "Sai. Vì viết thêm 100 từ cho ý mới ở phần kết càng làm loãng bài và cháy giờ, còn CTA mơ hồ vẫn chưa được chuyển thành hành động cụ thể."),
            ("Giữ nguyên câu mở 'Bài em đến đây là hết' cho lịch sự; xóa phần thân bài bớt 2 ý để lấy chỗ nói kỹ hơn về dự định làm app iOS", "Sai. Vì giữ câu kết thụ động làm tụt năng lượng cuối bài, còn việc cắt thân bài để nói về tính năng chưa làm làm yếu trọng tâm hiện tại."),
            ("Xóa toàn bộ phần kết bài hiện có và chỉ để lại duy nhất câu 'Cảm ơn thầy cô đã lắng nghe' nhằm tránh mắc mọi lỗi diễn đạt", "Sai. Vì xóa sạch phần kết bài đồng nghĩa với việc từ bỏ hoàn toàn hiệu ứng ghi nhớ cuối cùng, thông điệp cốt lõi và lời kêu gọi hành động."),
        ],
    ),
    (
        6,
        "Trước khi bước lên sân khấu bảo vệ dự án cá nhân cuối kỳ, bộ tiêu chí tự kiểm tra nhanh (Checklist) nào bao quát đầy đủ nhất cả hai trụ cột của Session 03 (Trình bày thuyết phục & Kết bài ấn tượng)?",
        "Giọng 130–150 từ/phút có nhấn và nghỉ 2–3s; mắt 3–5s, tay vùng thắt lưng–ngực; Nhìn–Xoay–Nói; mốc giờ 15–70–15; Q&A 4 bước PREP; kết bài 3 bước/vòng tròn có CTA và không thêm ý mới",
        "Đúng. Vì bộ tiêu chí này tổng hợp trọn vẹn các kỹ thuật cốt lõi của Lesson 01 (giọng nói, hình thể, slide, thời gian, Q&A) và Lesson 02 (kết bài có chủ đích, cô đọng thông điệp, CTA).",
        [
            ("Tốc độ nhanh trên 190 từ/phút; đọc chính xác từng chữ trên màn chiếu lớn; chia đều 33% thời gian cho 3 phần; trả lời Q&A dài 3 phút; kết bằng slide 'Thank You!'", "Sai. Vì các thông số này đều đi ngược chuẩn mực Session 03: tốc độ quá nhanh, lệ thuộc slide, sai tỷ lệ thời lượng và kết bài thụ động."),
            ("Đứng yên một chỗ sau bục giảng; chỉ nhìn vào giảng viên chấm điểm; để sẵn 2 ý mới hấp dẫn cho phần kết bài; và giữ bí mật số liệu đến phần hỏi đáp", "Sai. Vì đứng cứng nhắc một góc, chỉ nhìn một người và đưa thêm ý mới vào phần kết đều là những lỗi nghiêm trọng làm giảm sức thuyết phục."),
            ("Tắt chế độ Presenter View trên laptop; nói liền mạch không tạo khoảng lặng; dùng lời kêu gọi hành động chung chung; và tự ước lượng số liệu khi gặp câu hỏi khó", "Sai. Vì thiếu khoảng lặng làm bài nói đều đều, CTA chung chung không tạo hành động và tự ước lượng số liệu thiếu căn cứ sẽ làm mất uy tín."),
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


def generate_balanced_positions(n: int = 45, seed: int = 20261043) -> list[int]:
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


def patch_styles_xml_in_memory(xlsx_path: str):
    """Patch xl/styles.xml trong bộ nhớ (không tạo file tạm trong output) để gắn applyNumberFormat='1' cho mọi xf có numFmtId != '0'."""
    ET.register_namespace("", "http://schemas.openxmlformats.org/spreadsheetml/2006/main")
    with open(xlsx_path, "rb") as f:
        raw_bytes = f.read()

    in_buf = io.BytesIO(raw_bytes)
    out_buf = io.BytesIO()
    with zipfile.ZipFile(in_buf, "r") as zin, zipfile.ZipFile(out_buf, "w", zipfile.ZIP_DEFLATED) as zout:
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

    with open(xlsx_path, "wb") as f:
        f.write(out_buf.getvalue())


def verify_excel_number_format(xlsx_path: str):
    """Kiểm định trực tiếp workbook và xl/styles.xml để xác nhận C, E, J có numFmtId='2' ('0.00') và applyNumberFormat='1'."""
    wb = openpyxl.load_workbook(xlsx_path)
    assert "Template Import Quiz" in wb.sheetnames and "Huong dan" in wb.sheetnames, "Missing sheets!"
    ws = wb["Template Import Quiz"]
    assert ws.max_row == 46 and ws.max_column == 14, f"Expected 46x14, got {ws.max_row}x{ws.max_column}"

    for r in range(2, 47):
        for col_idx, col_name in ((3, "C"), (5, "E"), (10, "J")):
            c = ws.cell(r, col_idx)
            assert isinstance(c.value, int), f"Row {r} Col {col_name} is not int: {type(c.value)}"
            assert c.number_format == "0.00", f"Row {r} Col {col_name} format is {c.number_format}, expected 0.00"

    with zipfile.ZipFile(xlsx_path, "r") as z:
        sroot = ET.fromstring(z.read("xl/styles.xml"))
        ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
        xfs = sroot.find("m:cellXfs", ns)
        numfmt2_xfs = [
            idx for idx, xf in enumerate(xfs)
            if xf.attrib.get("numFmtId") == "2" and xf.attrib.get("applyNumberFormat") == "1"
        ]
        assert len(numfmt2_xfs) > 0, "No cellXfs with numFmtId='2' and applyNumberFormat='1' found!"

        sheet_xml = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
        checked_cells = 0
        for row_el in sheet_xml.findall(".//m:sheetData/m:row", ns):
            r_num = int(row_el.attrib.get("r", "0"))
            if 2 <= r_num <= 46:
                for c_el in row_el.findall("m:c", ns):
                    ref = c_el.attrib.get("r", "")
                    if re.match(r"^(C|E|J)\d+$", ref):
                        s_idx = int(c_el.attrib.get("s", "0"))
                        assert s_idx in numfmt2_xfs, f"Cell {ref} style {s_idx} not in numFmtId=2 xfs {numfmt2_xfs}"
                        checked_cells += 1
        assert checked_cells == 45 * 3, f"Expected 135 numeric cells verified, got {checked_cells}"

    print(f"[VERIFY XML OK] All {checked_cells} cells in C, E, J use numFmtId='2' ('0.00') with applyNumberFormat='1'.")


def main():
    assert len(QUESTIONS) == 45, f"Expected 45 questions, got {len(QUESTIONS)}"
    diff_counts = collections.Counter(q[0] for q in QUESTIONS)
    assert diff_counts == {10: 18, 11: 15, 6: 12}, f"Wrong difficulty distribution: {diff_counts}"

    # Check unique stems
    stems_set = set()
    for idx, q in enumerate(QUESTIONS, 1):
        s_norm = q[1].strip().lower()
        assert s_norm not in stems_set, f"Duplicate stem at Q{idx}"
        stems_set.add(s_norm)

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

    positions = generate_balanced_positions(45, seed=20261043)
    rng = random.Random(20261043)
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

    os.makedirs(os.path.dirname(TARGET_PATH), exist_ok=True)
    wb.save(TARGET_PATH)

    # Patch xl/styles.xml in memory so Excel Ribbon displays preset Number (numFmtId="2")
    patch_styles_xml_in_memory(TARGET_PATH)

    # Run full XML & content verification
    verify_excel_number_format(TARGET_PATH)

    print(f"[SUCCESS] Saved 45-question Exit Quiz to: {TARGET_PATH}")
    print(f"  - Sheets          : {wb.sheetnames}")
    print(f"  - Rows x Cols     : {ws.max_row} x {ws.max_column} (1 header + 45 questions)")
    print(f"  - Difficulty dist : {dict(sorted(diff_counts.items()))} (int, format='0.00')")
    print(f"  - Answer pos dist : {dict(sorted(collections.Counter(positions).items()))}")
    print(f"  - Max length ratio: {max_ratio_seen:.2f} (<= 1.35)")


if __name__ == "__main__":
    main()

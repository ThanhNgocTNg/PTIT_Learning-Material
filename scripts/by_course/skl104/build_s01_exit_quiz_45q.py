# -*- coding: utf-8 -*-
"""
build_s01_exit_quiz_45q.py
================================================================================
Xây dựng ngân hàng 45 câu Exit Quiz (Session Quiz) chuẩn LMS K26 (14 cột phẳng
+ sheet 'Huong dan' từ learning_material/resources/Exit quiz template.xlsx)
cho SKL104 - Kỹ năng thuyết trình - Session 01: Tư duy thuyết trình và thiết kế slide.

Cơ cấu chuẩn:
- 18 câu Vận dụng (difficulty = 10)
- 15 câu Phân tích & chẩn đoán lỗi (difficulty = 11)
- 12 câu Sáng tạo & thiết kế giải pháp tối ưu (difficulty = 6)
- Tất cả 45 câu độc lập, bám sát 100% nội dung L01 & L02 Session 01,
  tỷ lệ độ dài 4 phương án <= 1.35, 4 giải thích riêng biệt, 0 từ cấm, 0 emoji,
  cột points/difficulty/isCorrect định dạng số nguyên ('0').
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
import xml.etree.ElementTree as ET
import zipfile
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

ROOT = str(REPO_ROOT)
TEMPLATE_PATH = os.path.join(ROOT, "learning_material/resources/Exit quiz template.xlsx")
TARGET_PATH = os.path.join(
    ROOT,
    "Học liệu đầu ra/QTKD K25/SKL104 - Kỹ năng thuyết trình/Session 01 - Tư duy thuyết trình và thiết kế slide/Quiz/SKL104_S01_Exit_Quiz.xlsx",
)
BAK_PATH = os.path.join(
    ROOT,
    "backups/output_bak/learning_material/output/pms/QTKD K25/SKL104 - Kỹ năng thuyết trình/Session 01 - Tư duy thuyết trình và thiết kế slide/Quiz/SKL104_S01_Exit_Quiz.xlsx",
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
]

# Mỗi phần tử: (difficulty, stem, correct_opt, correct_exp, [(wrong_opt, wrong_exp), ...3])
QUESTIONS = [
    # ==========================================================================
    # PHẦN 1: 18 CÂU VẬN DỤNG (difficulty = 10)
    # ==========================================================================
    (
        10,
        "Trước khi mở PowerPoint thiết kế bài thuyết trình đồ án môn học dài 5 phút trước hội đồng giảng viên, bước khởi đầu hợp lý nhất sinh viên cần thực hiện là gì?",
        "Khảo sát chân dung hội đồng, xác định mục tiêu bài nói và chốt một thông điệp cốt lõi",
        "Đúng. Vì mọi bài thuyết trình hiệu quả đều bắt đầu từ việc phân tích người nghe, mục tiêu và thông điệp cốt lõi trước khi thiết kế slide.",
        [
            ("Tìm sẵn mẫu trang chiếu đẹp mắt trên mạng rồi chép toàn bộ văn bản báo cáo vào đó", "Sai. Vì chọn mẫu trước khi định vị người nghe và thông điệp dễ tạo ra bộ slide đẹp hình thức nhưng lệch trọng tâm cần truyền đạt."),
            ("Chọn sẵn hiệu ứng chuyển trang sinh động và phối hợp nhiều tông màu rực rỡ nổi bật", "Sai. Vì hiệu ứng và màu sắc chỉ là yếu tố hỗ trợ ở giai đoạn sau, không thể thay thế cho nền tảng cấu trúc nội dung và người nghe."),
            ("Viết trước toàn văn kịch bản lời nói dài nhiều trang rồi chia đều chữ lên từng trang chiếu", "Sai. Vì việc viết kịch bản rồi chia đều chữ lên slide dễ dẫn đến tình trạng trang chiếu dày đặc văn bản mà chưa căn theo nhu cầu khán giả."),
        ],
    ),
    (
        10,
        "Một nhóm sinh viên chuẩn bị trình bày ứng dụng quản lý chi tiêu trước hội đồng nhà đầu tư bận rộn trong 6 phút. Cách điều chỉnh nội dung nào phù hợp nhất với nhóm khán giả này?",
        "Đi thẳng vào nỗi đau người dùng, quy mô thị trường, lợi thế cạnh tranh và hiệu quả tài chính",
        "Đúng. Vì nhà đầu tư có tư duy chiến lược và ít thời gian, nên mối quan tâm trọng tâm là quy mô thị trường, nỗi đau khách hàng và hiệu quả đầu tư.",
        [
            ("Trình bày chi tiết cấu trúc bảng cơ sở dữ liệu, mã nguồn giao diện và quá trình chia việc nhóm", "Sai. Vì chi tiết kỹ thuật lập trình và phân công nội bộ không phải là trọng tâm ra quyết định của nhà đầu tư trong phiên trình bày ngắn."),
            ("Dành nửa đầu thời lượng giải thích các khái niệm cơ bản về tài chính cá nhân cho hội đồng", "Sai. Vì nhà đầu tư đã có nền tảng kinh doanh vững chắc, giải thích khái niệm cơ bản sẽ gây lãng phí thời gian và làm giảm sự tập trung."),
            ("Kể tường tận các khó khăn hậu trường khi nhóm tìm nguồn tài liệu và chỉnh sửa báo cáo", "Sai. Vì quá trình chuẩn bị nội bộ không chứng minh được tiềm năng thương mại hay giá trị sản phẩm đối với nhà đầu tư."),
        ],
    ),
    (
        10,
        "Khi trình bày cùng một dự án ứng dụng học từ vựng trước nhóm người dùng cuối là học sinh phổ thông, diễn giả nên ưu tiên phong cách diễn đạt nào?",
        "Dùng câu chuyện thực tế gần gũi, hình ảnh minh họa trực quan và ngôn ngữ đời thường dễ hiểu",
        "Đúng. Vì người dùng cuối quan tâm trực tiếp đến trải nghiệm cá nhân và sự tiện lợi, nên cần ngôn ngữ đời thường kèm hình ảnh minh họa sinh động.",
        [
            ("Sử dụng dày đặc thuật ngữ khoa học giáo dục và các bảng chỉ số tài chính dự phóng năm năm", "Sai. Vì thuật ngữ hàn lâm và bảng dự phóng tài chính vượt quá mối quan tâm trực tiếp của người dùng phổ thông."),
            ("Tập trung chứng minh mức độ đáp ứng các chuẩn đầu ra môn học và phương pháp luận nghiên cứu", "Sai. Vì chuẩn đầu ra và phương pháp luận là mối quan tâm của hội đồng giảng viên chuyên môn, không phải của người dùng cuối."),
            ("Trình chiếu toàn bộ sơ đồ kiến trúc hệ thống máy chủ để khẳng định năng lực kỹ thuật của nhóm", "Sai. Vì người dùng cuối quan tâm ứng dụng giúp họ học dễ hơn ra sao chứ không cần tìm hiểu cấu trúc hạ tầng máy chủ."),
        ],
    ),
    (
        10,
        "Câu nào dưới đây đáp ứng tốt nhất cả ba tiêu chí của một thông điệp cốt lõi chuẩn mực cho bài thuyết trình sản phẩm số?",
        "Ứng dụng SmartSpend quét hóa đơn trong 3 giây, giúp sinh viên giảm 15% chi tiêu bốc đồng mỗi tháng",
        "Đúng. Vì câu này cô đọng dưới 25 từ, hướng thẳng tới lợi ích người nghe và có điểm tựa định lượng rõ ràng (3 giây, giảm 15%).",
        [
            ("Bài thuyết trình hôm nay giới thiệu ứng dụng quản lý chi tiêu cá nhân do nhóm sinh viên phát triển", "Sai. Vì câu này mới chỉ nêu tên chủ đề buổi nói chuyện, chưa thể hiện lợi ích cụ thể hay điểm tựa định lượng cho người nghe."),
            ("Chúng tôi đã dành hai tháng nghiên cứu khảo sát và lập trình nhiều tính năng hữu ích cho sinh viên", "Sai. Vì câu này đang lấy công sức của người làm làm trung tâm thay vì nêu giá trị và kết quả cụ thể mà người dùng nhận được."),
            ("Ứng dụng hỗ trợ ghi chép thu chi, lập ngân sách, cảnh báo vượt mức, chia tiền nhóm và báo cáo tuần", "Sai. Vì câu này chỉ liệt kê dàn trải các tính năng mà thiếu kết luận về lợi ích thay đổi định lượng mà sản phẩm mang lại."),
        ],
    ),
    (
        10,
        "Trong buổi bảo vệ đề án, giảng viên yêu cầu nộp bản báo cáo chi tiết 10 trang Word và trình bày bằng slide trong 7 phút. Cách tổ chức nào thể hiện đúng sự tách biệt giữa tài liệu đọc và trang chiếu?",
        "Gửi báo cáo Word chi tiết trước cho hội đồng, còn slide chỉ giữ từ khóa, con số chính và biểu đồ",
        "Đúng. Vì báo cáo Word phục vụ tra cứu chi tiết độc lập, còn trang chiếu là điểm tựa thị giác cô đọng (25–35 chữ/slide) đồng hành cùng lời nói.",
        [
            ("Chép toàn bộ nội dung 10 trang Word chia đều vào 10 slide để hội đồng không bỏ sót chi tiết nào", "Sai. Vì chép nguyên văn báo cáo lên slide sẽ tạo ra trang chiếu dày đặc chữ, gây quá tải thị giác và khiến khán giả ngừng nghe diễn giả."),
            ("Cắt bỏ hoàn toàn số liệu và sơ đồ khỏi báo cáo Word để giữ bí mật đến lúc chiếu trên slide", "Sai. Vì báo cáo văn bản cần đầy đủ thông tin và dữ liệu để hội đồng đọc nghiên cứu độc lập trước và sau buổi bảo vệ."),
            ("Đưa nguyên văn lời thuyết minh dự kiến lên từng trang chiếu để người nói đọc theo cho chính xác", "Sai. Vì lời thuyết minh chi tiết nên đặt trong phần ghi chú người nói (Presenter Notes), không đặt nguyên văn lên màn hình trình chiếu."),
        ],
    ),
    (
        10,
        "Khi xây dựng dàn ý bài thuyết trình 10 phút theo mạch logic 4 chặng Bối cảnh – Vấn đề – Giải pháp – Kết quả, tỷ trọng thời lượng hợp lý nhất cho chặng Giải pháp là khoảng bao nhiêu?",
        "Khoảng 45% đến 50% tổng thời lượng bài nói để làm rõ cơ chế xử lý nguyên nhân gốc rễ",
        "Đúng. Vì chặng Giải pháp là trọng tâm thuyết phục của bài nói, cần chiếm khoảng 45–50% thời lượng (khoảng 4,5–5 phút trong bài 10 phút).",
        [
            ("Khoảng 10% đến 15% tổng thời lượng vì phần lớn thời gian nên dành để kể kỹ bối cảnh thị trường", "Sai. Vì 10–15% là tỷ trọng phù hợp của chặng Bối cảnh, nếu dành quá ít thời gian cho Giải pháp sẽ khiến bài nói thiếu sức nặng."),
            ("Khoảng 80% đến 85% tổng thời lượng, lướt qua bối cảnh và bỏ hẳn phần chứng minh kết quả", "Sai. Vì bỏ qua phần chứng minh kết quả và đi quá nhanh qua vấn đề sẽ khiến khán giả chưa thấy lý do cấp thiết để tin vào giải pháp."),
            ("Chia đều chính xác 25% thời lượng cho mỗi chặng trong cả bốn phần để tạo sự cân bằng hình thức", "Sai. Vì bốn chặng có vai trò nhận thức khác nhau; Bối cảnh cần đi gọn (10–15%) để dồn trọng tâm cho Giải pháp (45–50%)."),
        ],
    ),
    (
        10,
        "Trong mạch cấu trúc 4 chặng Bối cảnh – Vấn đề – Giải pháp – Kết quả của một dự án tái chế chai nhựa trong ký túc xá, thông tin nào thuộc đúng chặng Bối cảnh?",
        "Mỗi ngày khu ký túc xá có hơn 3.000 sinh viên sinh hoạt và tiêu thụ lượng lớn đồ uống đóng chai",
        "Đúng. Vì đây là thực trạng chung quen thuộc mà người nghe dễ dàng đồng thuận, đóng vai trò thiết lập điểm chạm ban đầu cho câu chuyện.",
        [
            ("Hơn 78% vỏ chai bị vứt lẫn rác sinh hoạt làm tăng chi phí thu gom và gây lãng phí tài nguyên", "Sai. Vì đây là điểm nghẽn và tổn thất hiện hữu, thuộc chặng Vấn đề nhằm khơi gợi nhu cầu thay đổi."),
            ("Lắp đặt 4 máy thu gom tự động tích điểm đổi phiếu nước uống ngay tại sảnh các tòa nhà nội trú", "Sai. Vì đây là phương án hành động can thiệp cụ thể, thuộc chặng Giải pháp trọng tâm của dự án."),
            ("Sau một tháng thí điểm đã thu hồi 12.000 vỏ chai và giảm 35% lượng rác nhựa hỗn hợp mỗi tuần", "Sai. Vì đây là chỉ số đo lường hiệu quả trước – sau can thiệp, thuộc chặng Kết quả của mạch nội dung."),
        ],
    ),
    (
        10,
        "Một sinh viên cần trình bày 3 lợi ích lớn của chương trình cố vấn học tập gồm: nâng điểm trung bình, mở rộng kết nối nghề nghiệp và giảm áp lực tâm lý. Vận dụng nguyên tắc 'Một slide – Một thông điệp', cách thiết kế nào chuẩn nhất?",
        "Tách thành 3 trang chiếu riêng biệt, mỗi trang tập trung làm rõ một lợi ích kèm minh chứng trực quan",
        "Đúng. Vì nguyên tắc Một slide – Một thông điệp quy định mỗi trang chiếu chỉ truyền tải duy nhất một luận điểm trung tâm để não bộ tiếp thu trọn vẹn.",
        [
            ("Gộp cả 3 lợi ích thành ba đoạn văn dài trên một trang chiếu duy nhất để giảm số lượng trang", "Sai. Vì dồn nhiều luận điểm và đoạn văn dài vào một trang sẽ gây quá tải nhận thức và làm loãng điểm nhấn thị giác."),
            ("Đưa 2 lợi ích lên tiêu đề chính và đặt lợi ích còn lại trong dòng chú thích nhỏ ở chân trang", "Sai. Vì cách bố trí này phá vỡ phân cấp thông tin thị giác và khiến lợi ích thứ ba dễ bị khán giả bỏ sót hoàn toàn."),
            ("Thu nhỏ cỡ chữ xuống 12pt để hiển thị đủ 3 lợi ích cùng bảng khảo sát chi tiết trên cùng một trang", "Sai. Vì cỡ chữ dưới 16pt khiến người ngồi xa không thể đọc được và vi phạm nguyên tắc tối giản hóa nội dung trình chiếu."),
        ],
    ),
    (
        10,
        "Khi thiết kế phân cấp thông tin thị giác cho một trang chiếu báo cáo kết quả chiến dịch tình nguyện, cách thiết lập cỡ chữ nào tuân thủ đúng chuẩn mực khuyến nghị?",
        "Tiêu đề kết luận 36pt in đậm, luận điểm bổ trợ 22pt và chú thích nguồn dữ liệu 14pt màu nhạt",
        "Đúng. Vì cấu trúc này tuân thủ đúng 3 cấp thị giác: Cấp 1 (32–40pt đậm), Cấp 2 (20–24pt) và Cấp 3 (14–16pt màu trung tính nhạt).",
        [
            ("Tiêu đề 20pt in thường, nội dung bổ trợ 20pt in đậm và chú thích nguồn dữ liệu 18pt cùng màu đậm", "Sai. Vì các cấp thông tin có kích thước gần bằng nhau và thiếu tương phản đậm nhạt nên mắt người xem không biết nhìn vào đâu trước."),
            ("Tiêu đề 48pt màu nhạt, nội dung bổ trợ 12pt trải dài toàn trang và nguồn dữ liệu 10pt in nghiêng", "Sai. Vì nội dung bổ trợ 12pt và nguồn 10pt quá nhỏ để đọc từ xa, còn tiêu đề màu nhạt làm giảm khả năng định hướng ánh nhìn."),
            ("Tiêu đề 28pt dùng phông thư pháp, nội dung bổ trợ 16pt dùng phông có chân và nguồn 14pt màu đỏ", "Sai. Vì phông thư pháp khó đọc nhanh trên màn chiếu và dùng màu đỏ cho nguồn dữ liệu làm nhiễu trọng tâm của trang chiếu."),
        ],
    ),
    (
        10,
        "Để thay thế tiêu đề chung chung 'Kết quả khảo sát thói quen học nhóm' thành một Tiêu đề hành động nêu kết luận (Cấp 1), phương án nào tốt nhất?",
        "74% sinh viên học nhóm hiệu quả hơn khi có người điều phối và mục tiêu rõ ràng trước buổi học",
        "Đúng. Vì tiêu đề này nêu thẳng kết luận định lượng trọng tâm, giúp khán giả nắm bắt ngay thông điệp chính chỉ trong 3 giây đầu tiên.",
        [
            ("Phần 2: Trình bày chi tiết kết quả phiếu khảo sát 200 sinh viên về thói quen học nhóm kỳ vừa qua", "Sai. Vì đây vẫn là tiêu đề mô tả đề mục hành chính, chưa bật ra kết luận hay phát hiện cốt lõi từ dữ liệu khảo sát."),
            ("Tổng quan tình hình và các con số đáng chú ý xoay quanh hoạt động tự học nhóm tại trường đại học", "Sai. Vì cách diễn đạt này còn chung chung, buộc người nghe phải tự đọc bảng số liệu bên dưới mới hiểu thông điệp chính."),
            ("Khảo sát thực trạng học nhóm, những thuận lợi cơ bản và các khó khăn thường gặp của sinh viên", "Sai. Vì tiêu đề đang liệt kê ba nội dung dàn trải thay vì chốt lại một kết luận sắc nét duy nhất cho trang chiếu."),
        ],
    ),
    (
        10,
        "Nhóm phông chữ nào dưới đây phù hợp nhất cho phần nội dung văn bản trên slide thuyết trình vì đảm bảo độ rõ nét, hiện đại và dễ đọc từ hàng ghế cuối?",
        "Nhóm phông chữ không chân (Sans-serif) như Inter, Montserrat, Roboto hoặc Arial, tối đa 2 phông",
        "Đúng. Vì phông không chân có đường nét gọn gàng, dễ quét nhanh trên màn hình chiếu và giới hạn tối đa 2 phông giúp giữ tính đồng bộ.",
        [
            ("Nhóm phông chữ nghệ thuật uốn lượn kết hợp mỗi trang chiếu một kiểu chữ khác nhau để tạo sự mới mẻ", "Sai. Vì phông uốn lượn rất khó đọc từ xa và thay đổi phông chữ liên tục giữa các trang gây rối mắt, thiếu chuyên nghiệp."),
            ("Nhóm phông chữ có chân mảnh cổ điển cỡ 12pt giống như bố cục trình bày của sách giáo trình in", "Sai. Vì cỡ chữ 12pt quá nhỏ cho màn hình trình chiếu và nét mảnh của phông có chân dễ bị nhòe khi chiếu trên máy chiếu."),
            ("Kết hợp 4 đến 5 phông chữ khác nhau trên cùng một trang để phân biệt từng gạch đầu dòng riêng lẻ", "Sai. Vì dùng quá 2 phông chữ trên một bộ slide phá vỡ sự thống nhất thị giác và làm phân tán sự chú ý của khán giả."),
        ],
    ),
    (
        10,
        "Khi vận dụng công thức phối màu gợi ý 60 – 30 – 10 cho một trang chiếu báo cáo tỷ lệ tiết kiệm chi phí của dự án cá nhân, phần 10% màu nhấn tương phản mạnh (như cam hoặc đỏ san hô) nên dùng vào đâu?",
        "Dùng độc quyền để làm nổi bật con số kết quả quan trọng nhất hoặc cột dữ liệu cần khán giả ghi nhớ",
        "Đúng. Vì 10% màu nhấn tương phản chỉ nên dành riêng cho điểm số liệu hoặc thông điệp trọng tâm nhất để thu hút ánh nhìn ngay lập tức.",
        [
            ("Phủ toàn bộ màu nền của tất cả các trang chiếu để tạo không khí sôi động và gây ấn tượng mạnh", "Sai. Vì phủ màu tương phản mạnh làm nền sẽ gây chói mắt, mệt mỏi thị giác và triệt tiêu tác dụng tạo điểm nhấn."),
            ("Tô màu cho toàn bộ khung viền, số trang, logo chân trang và các dòng chú thích nguồn tham khảo", "Sai. Vì tô màu nhấn cho các chi tiết phụ sẽ kéo ánh nhìn của khán giả lệch khỏi nội dung chính ở trung tâm trang chiếu."),
            ("Dùng để tô xen kẽ cho tất cả các dòng chữ trong phần thân bài nhằm tránh cảm giác đơn điệu", "Sai. Vì khi quá nhiều dòng chữ cùng mang màu nhấn, trang chiếu sẽ mất hoàn toàn thứ tự ưu tiên thị giác."),
        ],
    ),
    (
        10,
        "Một sinh viên cần trực quan hóa quy trình 4 bước đăng ký câu lạc bộ (Điền đơn trực tuyến → Phỏng vấn ngắn → Thử việc 2 tuần → Kết nạp chính thức) lên slide. Dạng thể hiện nào phù hợp nhất?",
        "Sơ đồ quy trình từng bước dạng mũi tên ngang kèm biểu tượng định danh ngắn gọn cho từng chặng",
        "Đúng. Vì với thông tin mang bản chất quy trình theo trình tự, sơ đồ mũi tên ngang kết hợp biểu tượng giúp khán giả nắm bắt luồng đi ngay lập tức.",
        [
            ("Biểu đồ tròn chia bốn phần bằng nhau với nhãn phần trăm 25% đặt cho mỗi bước của quy trình", "Sai. Vì biểu đồ tròn dùng để thể hiện tỷ trọng cơ cấu của một tổng thể 100%, không dùng để mô tả trình tự các bước."),
            ("Biểu đồ đường nối bốn điểm liên tiếp theo trục thời gian để minh họa biến động tăng giảm", "Sai. Vì biểu đồ đường dùng cho xu hướng số liệu định lượng theo thời gian, không phù hợp cho các bước định tính của quy trình."),
            ("Đoạn văn bản hoàn chỉnh dài bốn câu miêu tả chi tiết từng điều kiện của bốn bước liên tiếp", "Sai. Vì trình bày bằng đoạn văn dài buộc khán giả phải đọc nhiều chữ thay vì quan sát trực quan luồng xử lý."),
        ],
    ),
    (
        10,
        "Để trình bày bảng đối chiếu ưu điểm và hạn chế giữa hai phương án tổ chức hội thảo (Trực tiếp tại hội trường và Trực tuyến qua Zoom), dạng trực quan hóa nào giúp người nghe dễ so sánh nhất?",
        "Bảng hoặc hai thẻ so sánh đặt song song theo hai cột có mã màu phân biệt rõ từng tiêu chí đối chiếu",
        "Đúng. Vì thẻ hoặc bảng so sánh hai cột song song với màu sắc tương phản nhẹ giúp mắt người đối chiếu trực tiếp từng tiêu chí một cách nhanh chóng.",
        [
            ("Danh sách tám gạch đầu dòng viết nối tiếp nhau từ trên xuống dưới pha trộn cả hai phương án", "Sai. Vì liệt kê nối tiếp pha trộn khiến khán giả khó đối chiếu ngang giữa hai phương án trên cùng một tiêu chí."),
            ("Biểu đồ đường hai nét biểu diễn mức độ ưu điểm và nhược điểm của từng phương án theo trục ngang", "Sai. Vì ưu điểm và nhược điểm là nhận định so sánh định tính theo tiêu chí, không phải chuỗi dữ liệu xu hướng theo thời gian."),
            ("Chèn hai ảnh chụp màn hình phòng họp và phần mềm Zoom kích thước lớn mà không có bảng tiêu chí", "Sai. Vì chỉ chèn ảnh minh họa chung chung không truyền tải được các tiêu chí so sánh cốt lõi để hỗ trợ ra quyết định."),
        ],
    ),
    (
        10,
        "Khi muốn thể hiện cơ cấu tỷ trọng thời gian sử dụng trong một ngày của sinh viên gồm 4 nhóm hoạt động (Học tập 35%, Ngủ nghỉ 30%, Làm thêm 20%, Giải trí 15%), dạng biểu đồ nào phù hợp nhất?",
        "Biểu đồ tròn hoặc thanh tỷ trọng xếp chồng gọn gàng gồm đúng 4 phần có nhãn phần trăm rõ ràng",
        "Đúng. Vì dữ liệu là cơ cấu tỷ trọng cộng đủ 100% với 4 phần (nằm trong ngưỡng tối đa 4–5 phần), rất phù hợp với biểu đồ tròn hoặc thanh xếp chồng.",
        [
            ("Sơ đồ quy trình mũi tên bốn bước từ Học tập chuyển sang Ngủ nghỉ rồi đến Làm thêm và Giải trí", "Sai. Vì đây là cơ cấu phân bổ tỷ trọng trong tổng thể 100%, không phải quy trình diễn ra nối tiếp một chiều."),
            ("Bảng tính chi tiết quy đổi từng hoạt động ra số phút, số giây và tỷ lệ thập phân gồm sáu cột", "Sai. Vì bảng nhiều cột số lẻ tạo gánh nặng đọc hiểu không cần thiết khi mục tiêu chỉ là nhìn nhanh tỷ trọng 4 nhóm."),
            ("Biểu đồ đường gãy khúc nối bốn điểm phần trăm từ trái sang phải để nhấn mạnh tốc độ giảm dần", "Sai. Vì biểu đồ đường chỉ dùng cho biến số liên tục theo thời gian, nối 4 nhóm hoạt động độc lập bằng đường thẳng sẽ gây hiểu sai."),
        ],
    ),
    (
        10,
        "Để trình bày biến động số lượt sinh viên tham gia câu lạc bộ tiếng Anh qua 6 tháng liên tiếp từ tháng 1 đến tháng 6, cách trực quan hóa nào hiệu quả nhất trên trang chiếu?",
        "Biểu đồ đường hoặc biểu đồ cột theo trục thời gian, dùng màu nhấn làm nổi bật tháng đạt đỉnh và đáy",
        "Đúng. Vì dữ liệu mang bản chất xu hướng tăng trưởng theo thời gian, nên biểu đồ đường hoặc cột kèm màu nhấn đỉnh/đáy giúp đọc ngay quỹ đạo biến động.",
        [
            ("Biểu đồ tròn chia sáu lát cắt tương ứng với sáu tháng để so sánh phần trăm đóng góp từng tháng", "Sai. Vì biểu đồ tròn không thể hiện được chiều hướng tăng giảm liên tục theo trục thời gian và quá 5 lát cắt dễ gây rối mắt."),
            ("Chụp nguyên màn hình bảng điểm danh Excel gồm sáu cột tháng và danh sách đầy đủ các thành viên", "Sai. Vì chụp nguyên bảng thô chi tiết nhiều hàng cột làm chữ quá nhỏ và che khuất hoàn toàn xu hướng tổng thể."),
            ("Liệt kê sáu câu văn mô tả lần lượt con số của từng tháng bằng gạch đầu dòng đặt giữa trang chiếu", "Sai. Vì đọc sáu dòng chữ rời rạc khiến người nghe khó hình dung nhanh độ dốc tăng giảm bằng một biểu đồ trực quan."),
        ],
    ),
    (
        10,
        "Khi chọn hình ảnh đưa vào trang chiếu giới thiệu dự án nông sản sạch địa phương, lựa chọn nào đáp ứng đầy đủ 3 nguyên tắc sử dụng hình ảnh trên slide?",
        "Ảnh chụp thực tế vườn nông sản sắc nét, giữ nguyên tỷ lệ khung hình và đồng nhất tông màu toàn bài",
        "Đúng. Vì hình ảnh này bổ trợ trực tiếp cho thông điệp, có độ phân giải cao không méo tỷ lệ và thống nhất phong cách đồ họa xuyên suốt.",
        [
            ("Ảnh tải nhanh từ mạng có độ phân giải thấp rồi kéo giãn ngang cho vừa kín toàn bộ khung trang chiếu", "Sai. Vì ảnh độ phân giải thấp bị vỡ hạt và kéo giãn sai tỷ lệ khung hình sẽ làm biến dạng vật thể, gây mất thẩm mỹ."),
            ("Ảnh trang trí phong cảnh trừu tượng bắt mắt dù không liên quan đến nội dung nông sản trên trang", "Sai. Vì hình ảnh trên slide phải bổ trợ trực tiếp cho thông điệp, tránh dùng ảnh trang trí vô nghĩa gây phân tán sự chú ý."),
            ("Kết hợp ảnh chụp thật ở trang đầu, tranh vẽ hoạt hình ở trang giữa và biểu tượng 3D ở trang cuối", "Sai. Vì pha trộn nhiều phong cách đồ họa rời rạc phá vỡ tính nhất quán thị giác của toàn bộ bài thuyết trình."),
        ],
    ),
    (
        10,
        "Trong hoạt động thực hành lập Storyboard nháp trên giấy cho 3 đến 5 trang chiếu trọng tâm trước khi mở phần mềm thiết kế, lợi ích cốt lõi nhất của bước này là gì?",
        "Kiểm tra nhanh tính liền mạch của thông điệp, bố cục thị giác và khoảng trắng trước khi tốn công chỉnh sửa",
        "Đúng. Vì phác thảo Storyboard giúp chốt nhanh mạch logic 4 chặng và bố cục trực quan từng trang, tránh mất thời gian dàn trang lại nhiều lần trên máy.",
        [
            ("Hoàn thiện sẵn hiệu ứng hoạt hình chuyển động và mã màu chi tiết để sao chép trực tiếp vào máy", "Sai. Vì Storyboard nháp trên giấy tập trung vào cấu trúc thông điệp và phân bổ không gian, chưa đi vào hiệu ứng hoạt hình."),
            ("Viết sẵn toàn bộ lời thuyết minh từng chữ cho bài nói dài 5 phút để cầm tờ giấy đọc khi trình bày", "Sai. Vì Storyboard là bản phác thảo bố cục thị giác và ý chính từng slide, không phải văn bản kịch bản đọc nguyên văn."),
            ("Thay thế hoàn toàn bước phân tích chân dung khán giả và xác định mục tiêu thuyết trình ban đầu", "Sai. Vì Storyboard chỉ thực hiện hiệu quả sau khi đã xác định rõ người nghe, mục tiêu và thông điệp cốt lõi."),
        ],
    ),

    # ==========================================================================
    # PHẦN 2: 15 CÂU PHÂN TÍCH & CHẨN ĐOÁN LỖI (difficulty = 11)
    # ==========================================================================
    (
        11,
        "Trong buổi bảo vệ dự án dài 7 phút, nhóm trưởng dành 4 phút 30 giây kể lịch sử lập nhóm, định nghĩa thuật ngữ nền và đọc báo cáo dán trên slide, khiến giám khảo ngắt lời ở phút thứ 5. Nguyên nhân gốc rễ nào giải thích chính xác nhất sự cố này?",
        "Nhóm đang thuyết trình theo góc nhìn 'nói những gì mình có', lệch phân bổ thời lượng và biến slide thành tài liệu đọc",
        "Đúng. Vì nhóm đã không lấy nhu cầu hội đồng làm trung tâm, dành hơn 60% thời lượng cho phần nền và sao chép văn bản báo cáo lên màn chiếu.",
        [
            ("Thời lượng 7 phút của hội đồng quá ngắn nên không một dự án sinh viên nào có thể trình bày đủ ý", "Sai. Vì 7 phút là khung thời gian tiêu chuẩn hoàn toàn đủ nếu đi gọn qua Bối cảnh – Vấn đề (30%) và tập trung Giải pháp – Kết quả (70%)."),
            ("Nhóm thiếu các hiệu ứng hoạt hình xuất hiện từng dòng chữ để giữ sự tò mò cho ban giám khảo", "Sai. Vì hiệu ứng hoạt hình không giải quyết được vấn đề cốt lõi là cấu trúc nội dung lan man và sai trọng tâm người nghe."),
            ("Ban giám khảo chưa đọc trước báo cáo Word nên không nắm được bối cảnh lịch sử hình thành nhóm", "Sai. Vì hội đồng đã có báo cáo chi tiết trên bàn và chỉ cần nghe ngắn gọn vấn đề, giải pháp cốt lõi cùng kết quả thử nghiệm."),
        ],
    ),
    (
        11,
        "Khi trình chiếu một slide chứa đoạn văn 180 chữ giải thích cơ chế hoạt động sản phẩm, diễn giả nhận thấy khán giả cúi xuống nhìn màn hình im lặng và bỏ lỡ hoàn toàn lời giải thích bổ sung của mình. Cơ chế nhận thức nào gây ra hiện tượng này?",
        "Vùng xử lý ngôn ngữ của não bộ bị chiếm dụng khi đọc chữ trên slide nên không thể đồng thời lắng nghe diễn giả",
        "Đúng. Vì não bộ khó xử lý song song hai luồng ngôn ngữ (đọc văn bản dài và nghe lời nói), dẫn đến xung đột nhận thức và giảm khả năng tiếp thu.",
        [
            ("Khán giả không quan tâm đến cơ chế hoạt động sản phẩm mà chỉ muốn xem phần kết luận cuối cùng", "Sai. Vì khán giả vẫn đang cố gắng đọc đoạn văn trên màn hình; vấn đề nằm ở mật độ chữ quá cao gây xung đột kênh đọc – nghe."),
            ("Âm lượng micro trong phòng hội thảo quá nhỏ khiến người ngồi phía sau buộc phải nhìn lên màn hình", "Sai. Vì ngay cả khi âm thanh rõ ràng, slide nhồi 180 chữ vẫn kích hoạt phản xạ đọc tự động làm phân tán khả năng lắng nghe."),
            ("Phông chữ trên trang chiếu có độ tương phản quá cao khiến mắt người xem bị hút chặt vào văn bản", "Sai. Vì độ tương phản tốt là ưu điểm hỗ trợ đọc nhanh, nguyên nhân thực sự là mật độ 180 chữ vượt xa ngưỡng 25–35 chữ/slide."),
        ],
    ),
    (
        11,
        "Một sinh viên thiết kế slide báo cáo với nền xanh dương đậm, khung nội dung màu vàng chanh, tiêu đề màu đỏ tươi và 4 màu khác nhau cho 4 gạch đầu dòng. Sai lầm thiết kế lớn nhất của trang chiếu này là gì?",
        "Phá vỡ tỷ lệ phối màu 60–30–10 và lạm dụng quá nhiều màu tương phản mạnh làm mất hoàn toàn điểm nhấn thị giác",
        "Đúng. Vì khi nền, khung và chữ đều dùng màu chói và có tới hơn 6 màu cạnh tranh nhau, mắt người xem bị mỏi và không phân biệt được thông tin ưu tiên.",
        [
            ("Không chèn thêm hình ảnh minh họa chụp thực tế vào bốn góc của trang chiếu để cân bằng màu sắc", "Sai. Vì chèn thêm ảnh lên nền đã quá nhiều màu chói chỉ làm trang chiếu thêm rối mắt thay vì khắc phục lỗi bảng màu."),
            ("Chỉ sử dụng màu vàng chanh cho khung nội dung mà chưa dùng hiệu ứng chuyển sắc cầu vồng nổi bật", "Sai. Vì hiệu ứng chuyển sắc cầu vồng càng làm tăng độ nhiễu thị giác và vi phạm nguyên tắc tối giản trong thiết kế slide."),
            ("Chưa tăng cỡ chữ của bốn gạch đầu dòng lên bằng đúng kích thước tiêu đề để tạo sự cân xứng", "Sai. Vì tăng cỡ chữ nội dung bằng tiêu đề sẽ làm mất luôn phân cấp thị giác giữa Cấp 1 và Cấp 2."),
        ],
    ),
    (
        11,
        "Quan sát một slide giới thiệu dự án: diện tích chữ và hình ảnh phủ kín 95% khung hình, sát tận bốn mép màn chiếu, khoảng trống giữa các khối chỉ vài milimet. Hậu quả trực tiếp nhất của cách bố trí này là gì?",
        "Thiếu khoảng trắng thở (dưới mức khuyến nghị 30%) gây cảm giác ngột ngạt và làm giảm khả năng quét thông tin nhanh",
        "Đúng. Vì khoảng trắng thở (khoảng 30% diện tích) giúp mắt người xem nghỉ ngơi, phân tách ranh giới giữa các khối ý và làm nổi bật nội dung trung tâm.",
        [
            ("Tăng dung lượng tệp trình chiếu quá lớn khiến phần mềm mở trang chiếu chậm hơn bình thường", "Sai. Vì dung lượng tệp phụ thuộc chủ yếu vào độ phân giải ảnh/video nhúng, không phải do tỷ lệ khoảng trắng bố cục."),
            ("Làm giảm số lượng thông tin truyền tải được trong cùng một khoảng thời gian thuyết trình 5 phút", "Sai. Vì nhồi kín 95% diện tích thực ra chứa quá nhiều thông tin nhưng lại khiến người xem không tiếp nhận được ý trọng tâm."),
            ("Khiến người thuyết trình buộc phải đứng che mất một phần nội dung khi di chuyển trước màn hình", "Sai. Vì vị trí đứng của diễn giả là yếu tố kỹ thuật sân khấu, còn lỗi bố cục sát mép gây ngột ngạt thị giác ngay cả khi xem trực tuyến."),
        ],
    ),
    (
        11,
        "Một trang chiếu có tiêu đề 'Phân tích hiệu quả chương trình', bên dưới là bảng sao chép từ Excel gồm 8 cột và 12 hàng số liệu cỡ chữ 11pt. Nếu đánh giá theo chuẩn thiết kế slide, trang chiếu này đồng thời mắc hai lỗi cốt lõi nào?",
        "Tiêu đề chung chung không nêu kết luận và bảng dữ liệu thô quá nhiều hàng cột với cỡ chữ dưới mức đọc tối thiểu",
        "Đúng. Vì tiêu đề chưa là Tiêu đề hành động nêu kết luận (Cấp 1), đồng thời bảng 8×12 cỡ 11pt vi phạm quy tắc tối giản (3–5 chỉ số, cỡ chữ >= 16pt).",
        [
            ("Tiêu đề quá dài vượt quá 25 từ và thiếu màu nền đậm để làm nổi bật các đường kẻ lưới của bảng Excel", "Sai. Vì tiêu đề trên chỉ có 5 từ (không dài nhưng thiếu kết luận), còn màu nền đậm cho bảng Excel lại càng làm khó đọc hơn."),
            ("Thiếu đoạn văn giải thích 200 chữ bên cạnh bảng và chưa in nghiêng toàn bộ các con số phần trăm", "Sai. Vì thêm 200 chữ sẽ làm trang chiếu quá tải văn bản, còn in nghiêng hàng loạt số liệu làm giảm tốc độ đọc trên màn hình."),
            ("Chưa dùng phông chữ có chân cổ điển cho tiêu đề và thiếu hiệu ứng phóng to từng ô số liệu khi bấm chuột", "Sai. Vì slide ưu tiên phông không chân hiện đại, và giải pháp đúng là tinh giản/chuyển sang biểu đồ chứ không dùng hiệu ứng phóng to bảng thô."),
        ],
    ),
    (
        11,
        "Một nhóm trình bày cơ cấu chi tiêu sinh viên bằng biểu đồ tròn gồm 9 lát cắt nhỏ từ 2% đến 18% với 9 màu khác nhau và không có nhãn số liệu trực tiếp. Điểm yếu phân tích lớn nhất của biểu đồ này là gì?",
        "Vượt xa ngưỡng tối đa 4–5 phần của biểu đồ tròn khiến các lát cắt nhỏ khó so sánh tỷ trọng chính xác bằng mắt thường",
        "Đúng. Vì biểu đồ tròn chỉ hiệu quả với tối đa 4–5 phần rõ rệt; 9 lát cắt thiếu nhãn số khiến khán giả không phân biệt được chênh lệch giữa các nhóm nhỏ.",
        [
            ("Biểu đồ tròn không thể biểu diễn các con số phần trăm mà chỉ dùng để hiển thị giá trị tuyệt đối", "Sai. Vì biểu đồ tròn vốn sinh ra để biểu diễn tỷ trọng phần trăm của một tổng thể 100%, vấn đề ở đây là quá nhiều lát cắt (9 phần)."),
            ("Màu sắc của chín lát cắt chưa được thiết lập theo hiệu ứng 3D nổi khối để dễ nhìn góc nghiêng hơn", "Sai. Vì hiệu ứng 3D nghiêng trên biểu đồ tròn làm méo nhận thức diện tích các lát cắt, khiến việc so sánh tỷ trọng càng sai lệch."),
            ("Cần chuyển sang sơ đồ quy trình mũi tên chín bước để người nghe đọc lần lượt từng khoản chi tiêu", "Sai. Vì các khoản chi tiêu là cơ cấu song song trong ngân sách chứ không phải một quy trình diễn ra theo trình tự thời gian."),
        ],
    ),
    (
        11,
        "So sánh hai câu thông điệp cốt lõi cho cùng một đề án: Câu A 'Dự án truyền thông bảo vệ môi trường xanh cho sinh viên' (11 từ) và Câu B 'Chiến dịch Đổi Pin Lấy Cây giúp giảm 40% pin thải sai quy định tại ký túc xá trong 1 học kỳ' (22 từ). Nhận định phân tích nào chính xác nhất?",
        "Câu B đạt chuẩn hơn vì vẫn dưới 25 từ nhưng thể hiện rõ giải pháp, lợi ích thay đổi và điểm tựa định lượng cụ thể",
        "Đúng. Vì một thông điệp cốt lõi chuẩn không chỉ cần ngắn dưới 25 từ mà còn phải hướng tới lợi ích người nghe và có cam kết định lượng rõ ràng.",
        [
            ("Câu A đạt chuẩn hơn vì số lượng từ ít hơn một nửa nên khán giả chắc chắn sẽ nhớ lâu và dễ thuyết phục hơn", "Sai. Vì Câu A chỉ là tên chủ đề chung chung, không cho người nghe biết dự án mang lại kết quả hay giá trị thay đổi gì cụ thể."),
            ("Cả hai câu đều chưa đạt chuẩn vì thông điệp cốt lõi bắt buộc phải nêu đầy đủ cả 4 chặng Bối cảnh đến Kết quả", "Sai. Vì thông điệp cốt lõi là một câu kết luận cô đọng dưới 25 từ, còn 4 chặng B–V–G–K là cấu trúc dàn ý của toàn bài thuyết trình."),
            ("Câu B quá dài và chứa con số phần trăm nên dễ gây áp lực ghi nhớ hơn là dùng từ ngữ khái quát như Câu A", "Sai. Vì 22 từ nằm trong giới hạn chuẩn 15–25 từ và con số định lượng 40% chính là điểm neo giúp khán giả ghi nhớ và tin tưởng."),
        ],
    ),
    (
        11,
        "Trong một bài thuyết trình kéo dài 8 phút về giải pháp giảm thời gian xếp hàng ở căng-tin, sinh viên dùng 3 phút mô tả kiến trúc tòa nhà căng-tin, 2 phút kể trải nghiệm cá nhân, 2 phút nêu giải pháp đặt món trước và 1 phút kết thúc. Phân bổ này mắc lỗi cấu trúc nào?",
        "Dành hơn 60% thời lượng cho phần nền rời rạc khiến chặng Giải pháp bị co hẹp còn 25%, chưa đủ sức thuyết phục",
        "Đúng. Vì chuẩn mạch 4 chặng khuyến nghị đi nhanh qua Bối cảnh & Vấn đề (khoảng 30–35%) để dành trọng tâm 45–50% thời lượng cho Giải pháp.",
        [
            ("Chặng Kết quả chiếm 12,5% thời lượng là quá dài so với mức khuyến nghị tiêu chuẩn của bài thuyết trình", "Sai. Vì 1 phút trong 8 phút (12,5%) là khá ngắn so với mức 15–20% khuyến nghị cho chặng Kết quả; lỗi chính nằm ở phần nền quá dài."),
            ("Bài thuyết trình đã bỏ hoàn toàn chặng Bối cảnh nên khán giả không hiểu địa điểm triển khai giải pháp", "Sai. Vì sinh viên đã dành tới 3 phút mô tả kiến trúc căng-tin — tức là kéo dài quá mức phần bối cảnh không trọng tâm."),
            ("Thời lượng 2 phút cho giải pháp đặt món trước là thừa vì khán giả chỉ cần nghe tên tính năng trong 30 giây", "Sai. Vì Giải pháp là trái tim của bài thuyết trình, cần đủ thời lượng (45–50%) để chứng minh tính khả thi và cơ chế vận hành."),
        ],
    ),
    (
        11,
        "Một slide trình bày tiến trình 3 bước của dự án bằng 3 khung màu xanh đậm giống hệt nhau, cỡ chữ tiêu đề các bước 20pt và phần mô tả bên dưới mỗi bước cũng 20pt in đậm. Lỗi phân cấp thị giác cốt lõi ở đây là gì?",
        "Thiếu sự chênh lệch kích thước và độ đậm nhạt giữa tiêu đề bước với nội dung mô tả nên mắt không tách được lớp thông tin",
        "Đúng. Vì phân cấp thị giác đòi hỏi sự phân biệt rõ từ lớn đến nhỏ, từ đậm đến nhạt giữa Cấp 1, Cấp 2 và Cấp 3 để dẫn hướng ánh nhìn.",
        [
            ("Ba khung cùng sử dụng một tông màu xanh đậm nên vi phạm nguyên tắc đồng nhất phong cách đồ họa", "Sai. Vì dùng chung một màu bổ trợ cho các khối ngang hàng là đúng nguyên tắc đồng nhất; lỗi nằm ở việc thiếu tương phản cỡ chữ/độ đậm."),
            ("Cỡ chữ 20pt quá nhỏ so với quy chuẩn tối thiểu cho phần văn bản bổ trợ trên màn hình trình chiếu", "Sai. Vì 20–24pt là kích thước đạt chuẩn cho luận điểm bổ trợ (Cấp 2); vấn đề là mô tả chi tiết lại để cùng 20pt đậm ngang tiêu đề bước."),
            ("Thiếu mũi tên cong nhiều màu sắc nối chéo giữa ba khung để tạo cảm giác chuyển động liên tục", "Sai. Vì thêm nhiều màu sắc và mũi tên chéo không khắc phục được lỗi đồng hạng cỡ chữ mà còn làm rối bố cục."),
        ],
    ),
    (
        11,
        "Khi thuyết trình trước Hội đồng giảng viên chuyên môn chấm đồ án học phần, nhóm sinh viên chỉ kể câu chuyện cảm xúc cá nhân, dùng ngôn ngữ mạng xã hội và bỏ qua nguồn dẫn dữ liệu khảo sát. Vì sao bài nói bị đánh giá thấp?",
        "Chưa điều chỉnh ngôn ngữ và bằng chứng theo mối quan tâm của hội đồng chuyên môn là tính logic và dữ liệu",
        "Đúng. Vì hội đồng chuyên môn đánh giá dựa trên tính logic của cấu trúc, căn cứ dữ liệu có nguồn dẫn rõ ràng và mức độ đáp ứng chuẩn đầu ra.",
        [
            ("Hội đồng giảng viên không bao giờ chấp nhận bất kỳ câu chuyện thực tế nào trong bài thuyết trình", "Sai. Vì câu chuyện ngắn làm dẫn nhập vẫn có giá trị nếu đi kèm cấu trúc lập luận chặt chẽ và dữ liệu kiểm chứng rõ ràng."),
            ("Nhóm chưa dành đủ thời gian giới thiệu kỹ tiểu sử cá nhân của từng thành viên trước khi vào đề tài", "Sai. Vì giới thiệu dài dòng tiểu sử thành viên không phải tiêu chí chấm điểm chuyên môn của hội đồng đồ án."),
            ("Ngôn ngữ gần gũi chỉ được phép sử dụng khi bài thuyết trình có thời lượng ngắn dưới 3 phút", "Sai. Vì mức độ trang trọng của ngôn ngữ phụ thuộc vào chân dung đối tượng người nghe, không phụ thuộc vào mốc 3 phút."),
        ],
    ),
    (
        11,
        "Một sinh viên đặt 40% diện tích slide là màu cam rực (màu nhấn) cho các hình khối trang trí, 40% là màu xanh navy và chỉ còn 20% nền trắng. Cách phối màu này gây tác động gì tới trải nghiệm người xem?",
        "Màu nhấn chiếm tỷ lệ quá lớn làm mất tính độc quyền của điểm nhấn 10% và thu hẹp không gian nền sáng trung tính",
        "Đúng. Vì theo gợi ý 60–30–10, nền sáng trung tính cần chiếm khoảng 60% để tạo khoảng thở, còn màu nhấn chỉ khoảng 10% để thực sự tạo sự tương phản.",
        [
            ("Tăng gấp bốn lần tốc độ ghi nhớ của khán giả vì màu cam rực có bước sóng nổi bật nhất trên màn hình", "Sai. Vì khi màu nhấn chiếm tới 40%, mọi vùng đều tranh giành sự chú ý dẫn đến mỏi mắt và không còn điểm neo thị giác duy nhất."),
            ("Đạt chuẩn tối ưu vì tổng ba tỷ lệ màu cộng lại vẫn bằng đúng 100% diện tích toàn trang chiếu", "Sai. Vì tổng bằng 100% chỉ là điều kiện hiển nhiên; tỷ lệ phân bổ 40–40–20 làm mất sự thông thoáng và đảo lộn vai trò màu sắc."),
            ("Chỉ gây ảnh hưởng nhẹ nếu bài thuyết trình được in ra giấy đen trắng làm tài liệu phát tay", "Sai. Vì trên màn chiếu màu, tỷ lệ nền trắng quá ít (20%) và màu nhấn quá nhiều (40%) trực tiếp làm giảm khả năng đọc ngay tại buổi trình bày."),
        ],
    ),
    (
        11,
        "Sinh viên A sợ quên lời khi lên bục nên chép toàn bộ 140 từ kịch bản nói vào phần thân của mỗi trang chiếu, còn Sinh viên B chỉ để 25 từ khóa + 1 sơ đồ trên slide và đặt 140 từ kịch bản vào Presenter Notes. Nhận xét phân tích nào đúng nhất?",
        "Sinh viên B vận dụng đúng vai trò hỗ trợ thị giác của slide, vừa đảm bảo không quên ý vừa giữ trọn sự tập trung của khán giả",
        "Đúng. Vì Presenter Notes là nơi lưu trữ kịch bản chi tiết cho riêng người nói, giúp màn hình chiếu luôn tinh gọn (25–35 chữ) để khán giả lắng nghe.",
        [
            ("Sinh viên A an toàn hơn vì nếu máy chiếu hỏng chế độ ghi chú thì khán giả vẫn tự đọc được toàn bộ bài nói", "Sai. Vì biến slide thành trang đọc hộ phá vỡ bản chất của thuyết trình và làm mất tương tác trực tiếp với người nghe."),
            ("Cả hai cách đều tương đương nhau miễn là phông chữ trên màn chiếu của Sinh viên A được chỉnh lớn trên 20pt", "Sai. Vì 140 từ cỡ 20pt sẽ phủ kín toàn bộ trang chiếu, mất sạch khoảng trắng thở và vẫn gây xung đột đọc – nghe."),
            ("Sinh viên B gặp bất lợi lớn vì chỉ để 25 từ khóa khiến hội đồng đánh giá nhóm chuẩn bị nội dung sơ sài", "Sai. Vì độ sâu nội dung thể hiện qua lời phân tích của diễn giả, sơ đồ trực quan và tài liệu báo cáo chi tiết gửi kèm, không đo bằng số chữ trên slide."),
        ],
    ),
    (
        11,
        "Trên một trang chiếu trình bày kết quả thử nghiệm ứng dụng, sinh viên đặt 1 biểu đồ cột ở giữa, chèn 1 ảnh chụp màn hình điện thoại ở góc trái, thêm 1 bảng 4 cột ở góc phải và 5 dòng kết luận phía dưới. Trang chiếu này vi phạm nguyên tắc nào rõ nhất?",
        "Vi phạm nguyên tắc Một slide – Một thông điệp và quá tải thành phần thị giác khiến khán giả không nắm bắt được trong 3 giây",
        "Đúng. Vì dồn đồng thời biểu đồ, ảnh giao diện, bảng số liệu và 5 dòng chữ vào cùng một trang khiến người xem bị phân tán ánh nhìn, không rõ thông điệp trọng tâm.",
        [
            ("Vi phạm quy tắc chỉ được dùng duy nhất một màu trung tính cho toàn bộ biểu đồ và ảnh chụp sản phẩm", "Sai. Vì biểu đồ vẫn cần màu nhấn 10% cho cột quan trọng; vấn đề chính ở đây là nhồi quá nhiều khối nội dung độc lập lên cùng một trang."),
            ("Vi phạm nguyên tắc không được phép kết hợp hình ảnh giao diện sản phẩm trong cùng một bài thuyết trình có biểu đồ", "Sai. Vì hoàn toàn có thể dùng cả ảnh giao diện lẫn biểu đồ trong cùng bài nói, nhưng cần tách thành các trang chiếu riêng theo từng thông điệp."),
            ("Vi phạm quy chuẩn bắt buộc phải đặt bảng số liệu ở phía trên cùng và đẩy biểu đồ xuống góc dưới bên phải", "Sai. Vì không có quy chuẩn cứng bắt buộc đặt bảng ở trên; giải pháp đúng là lược bỏ phần trùng lặp và chỉ giữ 1 phương tiện trực quan đắt giá nhất."),
        ],
    ),
    (
        11,
        "Một sinh viên thiết kế bộ slide 8 trang về khởi nghiệp: trang 1 dùng ảnh chụp thật, trang 2 dùng biểu tượng nét mảnh, trang 3 dùng tranh hoạt hình tô màu, trang 4 dùng hình khối 3D bóng bẩy. Điểm trừ lớn nhất về mặt hình ảnh của bộ slide này là gì?",
        "Thiếu sự đồng nhất phong cách đồ họa xuyên suốt toàn bộ bài thuyết trình làm giảm tính chuyên nghiệp của sản phẩm",
        "Đúng. Vì một trong ba nguyên tắc chọn hình ảnh là đồng nhất phong cách đồ họa (cùng tông màu hoặc cùng bộ biểu tượng phẳng) trên toàn bộ bài nói.",
        [
            ("Không sử dụng thêm ảnh động chuyển nhấp nháy ở các trang cuối để kết nối các phong cách lại với nhau", "Sai. Vì thêm ảnh động chỉ càng làm tăng sự lộn xộn và gây phân tán chú ý của người nghe."),
            ("Tổng số trang của bộ slide là 8 trang nên quá ít để trình bày một đề án khởi nghiệp hoàn chỉnh", "Sai. Vì 7–10 trang là quy mô gọn đẹp chuẩn mực cho bài thuyết trình 5–7 phút; lỗi thực sự là sự chắp nối nhiều phong cách hình ảnh."),
            ("Ảnh chụp thật ở trang đầu không được phép xuất hiện trong cùng một bộ slide với biểu tượng vector phẳng", "Sai. Vì có thể dùng ảnh chụp thật sắc nét kết hợp nhất quán với một bộ biểu tượng phẳng cùng tông màu, nhưng không pha trộn thêm hoạt hình và 3D rời rạc."),
        ],
    ),
    (
        11,
        "Khi phân tích rào cản của khán giả trước khi trình bày đề xuất chuyển đổi sổ điểm danh giấy sang ứng dụng quét mã QR cho phòng đào tạo, câu hỏi nào giúp diễn giả chạm đúng vào 'sự hoài nghi' của người nghe nhất?",
        "Điều gì khiến cán bộ quản lý lo ngại nhất: chi phí vận hành, nguy cơ quét hộ hay khó thao tác?",
        "Đúng. Vì câu hỏi thứ ba trong bộ 3 câu hỏi định vị người nghe tập trung thẳng vào các rào cản và sự hoài nghi khiến họ chưa sẵn sàng đồng thuận.",
        [
            ("Phòng đào tạo hiện có bao nhiêu nhân sự và lịch sử thành lập của đơn vị bắt đầu từ năm nào?", "Sai. Vì thông tin hành chính và lịch sử thành lập không chỉ ra được rào cản tâm lý hay nỗi lo vận hành khiến họ từ chối đề xuất."),
            ("Màu sắc nhận diện trên trang chủ của nhà trường là mã màu nào để thiết kế nền slide cho phù hợp?", "Sai. Vì chọn màu nhận diện là kỹ thuật trình bày hình thức, không giúp làm rõ rào cản chuyên môn cần thuyết phục."),
            ("Nên chèn bao nhiêu biểu đồ tròn và hiệu ứng chuyển trang để bài trình bày đạt thời lượng đúng 10 phút?", "Sai. Vì số lượng biểu đồ và hiệu ứng không trả lời được nguyên nhân hoài nghi thực tế của phòng đào tạo."),
        ],
    ),

    # ==========================================================================
    # PHẦN 3: 12 CÂU SÁNG TẠO & THIẾT KẾ GIẢI PHÁP TỐI ƯU (difficulty = 6)
    # ==========================================================================
    (
        6,
        "Nhóm bạn có 5 phút bảo vệ đề xuất dự án ứng dụng tìm phòng trọ trước hội đồng khởi nghiệp, nhưng hiện có tới 6 trang báo cáo Word phân tích kỹ thuật và 15 slide dày đặc chữ. Phương án tái cấu trúc tổng thể nào tối ưu nhất?",
        "Chuyển 6 trang kỹ thuật thành phụ lục Word gửi trước; rút gọn còn 7–8 slide theo mạch B–V–G–K với 1 thông điệp cốt lõi dưới 25 từ",
        "Đúng. Vì phương án này tách bạch trọn vẹn Tài liệu đọc với Slide, bám sát mạch 4 chặng và bảo đảm mật độ cô đọng vừa khít khung 5 phút.",
        [
            ("Giữ nguyên cả 15 slide nhưng tăng tốc độ nói gấp đôi để đảm bảo đọc hết mọi thông tin kỹ thuật trong 5 phút", "Sai. Vì nói quá nhanh qua 15 slide đầy chữ khiến hội đồng không kịp tiếp nhận và bỏ lỡ hoàn toàn giá trị cốt lõi của dự án."),
            ("Xóa bỏ toàn bộ báo cáo Word phụ lục và chỉ giữ lại 3 slide trình chiếu hình ảnh giao diện không kèm số liệu", "Sai. Vì hội đồng vẫn cần hồ sơ phụ lục để tra cứu sâu và cần các con số minh chứng kết quả/tính khả thi trên slide."),
            ("Gộp nội dung 15 slide vào 5 slide bằng cách thu nhỏ phông chữ xuống 11pt và bỏ toàn bộ khoảng trắng viền", "Sai. Vì dồn chữ cỡ 11pt làm mất khả năng đọc từ xa và tạo ra trang chiếu dày đặc gây ngột ngạt thị giác."),
        ],
    ),
    (
        6,
        "Bạn cần thiết kế 1 trang chiếu duy nhất để thuyết phục hội đồng rằng ứng dụng ôn tập từ vựng giúp học sinh tăng 35% hiệu quả ghi nhớ, dựa trên bảng Excel 10 cột so sánh hai nhóm học thử nghiệm. Bố cục thiết kế nào hiệu quả nhất?",
        "Đặt tiêu đề kết luận tăng 35% (36pt) ở trên; chia trái 40% nêu chỉ số nổi bật bằng màu nhấn 10%, phải 60% đặt biểu đồ cột đôi và giữ 30% khoảng trắng",
        "Đúng. Vì thiết kế này kết hợp đồng bộ Tiêu đề hành động Cấp 1, bố cục 40/60 trực quan, chuyển bảng Excel thành biểu đồ cột đôi và bảo toàn khoảng trắng thở.",
        [
            ("Đặt tiêu đề 'Kết quả thử nghiệm' ở trên, dán bảng Excel 10 cột chiếm 85% màn hình và tô màu vàng cho toàn bộ hàng cuối", "Sai. Vì tiêu đề thiếu kết luận và dán nguyên bảng 10 cột làm người xem không đọc nhanh được điểm chênh lệch 35% trong 3 giây."),
            ("Chia màn hình thành 4 khung chữ bằng nhau cỡ 16pt mô tả quy trình thí nghiệm và đặt con số 35% ở dòng chú thích chân trang", "Sai. Vì chôn con số đắt giá nhất ở chân trang và chia 4 khung chữ làm mất hoàn toàn phân cấp thị giác và tính trực quan."),
            ("Dùng ảnh chụp lớp học làm nền toàn màn hình và viết đè đoạn văn phân tích dài 120 từ màu trắng lên trực tiếp nền ảnh", "Sai. Vì viết văn bản dài 120 từ đè lên ảnh chụp nền gây tương phản kém, rất khó đọc và không thể hiện được biểu đồ so sánh."),
        ],
    ),
    (
        6,
        "Cùng một dự án 'Hệ thống phân loại rác thông minh tại trường đại học', bạn phải trình bày 3 lần riêng biệt cho: (1) Ban Giám hiệu duyệt kinh phí, (2) Giảng viên chấm học phần và (3) Sinh viên sử dụng hằng ngày. Cách thiết kế bộ nội dung nào thông minh nhất?",
        "Giữ nguyên nền tảng dự án nhưng tùy biến trọng tâm: chi phí cho lãnh đạo, logic cho giảng viên, tiện ích cho sinh viên",
        "Đúng. Vì đây là cách vận dụng xuất sắc kỹ thuật phân tích đối tượng người nghe để điều chỉnh ngôn ngữ, bằng chứng và góc tiếp cận đúng kỳ vọng từng nhóm.",
        [
            ("Dùng duy nhất một bộ slide y hệt nhau cho cả ba buổi để tiết kiệm công sức và đảm bảo tính nhất quán tuyệt đối", "Sai. Vì ba nhóm khán giả có kiến thức nền và mối quan tâm hoàn toàn khác nhau, dùng chung một cách trình bày sẽ làm giảm sức thuyết phục."),
            ("Thay đổi hoàn toàn tên dự án và sáng tạo ra ba bộ số liệu kết quả khác nhau để chiều lòng từng nhóm khán giả", "Sai. Vì dữ liệu và bản chất dự án phải trung thực, nhất quán; điều cần điều chỉnh là góc nhìn, ngôn ngữ và trọng tâm thông tin."),
            ("Chỉ thay đổi màu nền slide giữa ba buổi còn giữ nguyên toàn bộ thuật ngữ kỹ thuật chuyên sâu cho mọi đối tượng", "Sai. Vì đổi màu nền không giải quyết sự khác biệt về nhu cầu thông tin, còn thuật ngữ kỹ thuật sâu sẽ làm khó người dùng phổ thông."),
        ],
    ),
    (
        6,
        "Một đoạn văn bản 150 từ mô tả 4 bước vận hành của mô hình tủ sách chia sẻ (Đóng góp sách → Gắn mã theo dõi → Mượn sách không phí → Đánh giá lan tỏa) cần chuyển hóa lên 1 slide. Thiết kế trực quan nào đạt chuẩn tối ưu nhất?",
        "Chuyển thành sơ đồ 4 khối mũi tên ngang kèm từ khóa ngắn, biểu tượng phẳng đồng nhất và tiêu đề kết luận",
        "Đúng. Vì sơ đồ mũi tên ngang kết hợp từ khóa cô đọng và bộ biểu tượng phẳng đồng nhất chuyển hóa triệt để văn bản 150 từ thành hình ảnh biết nói.",
        [
            ("Giữ nguyên 150 từ nhưng chia thành 4 ô văn bản màu sắc khác nhau và đặt dấu mũi tên nhỏ giữa các ô", "Sai. Vì giữ nguyên 150 từ vẫn vượt quá mật độ chuẩn 25–35 chữ/slide, khiến khán giả vẫn phải căng mắt đọc văn bản."),
            ("Vẽ biểu đồ tròn 4 phần bằng nhau cho 4 bước rồi chèn thêm 4 ảnh chụp sách tải từ nhiều nguồn khác nhau", "Sai. Vì biểu đồ tròn sai bản chất đối với quy trình từng bước, còn ảnh tải nhiều nguồn dễ lệch phong cách đồ họa."),
            ("Lược bỏ hoàn toàn chữ viết trên trang chiếu và chỉ để 4 biểu tượng hình vẽ không có nhãn chú thích nào", "Sai. Vì 4 biểu tượng không kèm từ khóa định danh dễ gây hiểu nhầm ý nghĩa bước và không tạo được điểm neo trí nhớ cho người nghe."),
        ],
    ),
    (
        6,
        "Khi lập Storyboard 5 slide trọng tâm cho bài thuyết trình 5 phút về dự án 'Cổng kết nối gia sư sinh viên', thứ tự cấu trúc 5 trang nào thể hiện trọn vẹn mạch Bối cảnh – Vấn đề – Giải pháp – Kết quả và nguyên tắc Một slide – Một thông điệp?",
        "Trang 1: Thông điệp chính; Trang 2: Bối cảnh & nỗi đau; Trang 3: Cơ chế nền tảng; Trang 4: Điểm khác biệt; Trang 5: Kết quả thử nghiệm",
        "Đúng. Vì cấu trúc 5 trang này bám chặt mạch B–V–G–K (dành 2 trang trọng tâm cho Giải pháp), mỗi trang đảm nhận đúng một luận điểm độc lập.",
        [
            ("Trang 1: Danh sách thành viên; Trang 2: Lịch sử giáo dục; Trang 3: Khái niệm gia sư; Trang 4: Tất cả tính năng & kết quả; Trang 5: Lời cảm ơn", "Sai. Vì 3 trang đầu sa đà vào thông tin nền không trọng tâm, còn trang 4 bị dồn nén quá nhiều thông điệp cùng lúc."),
            ("Trang 1: Bảng tài chính 10 năm; Trang 2: Mã nguồn hệ thống; Trang 3: Nỗi đau phụ huynh; Trang 4: Bối cảnh thị trường; Trang 5: Danh mục tài liệu", "Sai. Vì trình tự bị đảo ngược (đưa tài chính và mã nguồn trước khi nêu bối cảnh và nỗi đau), phá vỡ mạch dẫn dắt tự nhiên của người nghe."),
            ("Trang 1 đến Trang 4 đều trình bày chi tiết từng màn hình giao diện ứng dụng; Trang 5 mới nhắc ngắn gọn vấn đề cần giải quyết", "Sai. Vì nếu không nêu Bối cảnh và Vấn đề ở đầu bài, khán giả sẽ không hiểu vì sao cần tới các màn hình giao diện sản phẩm."),
        ],
    ),
    (
        6,
        "Bạn có một bảng dữ liệu gồm 14 chỉ số đánh giá hiệu quả hoạt động câu lạc bộ trong năm qua và cần trình bày trên 1 trang chiếu cho buổi tổng kết. Chiến lược tinh giản nào vừa trung thực vừa tối ưu nhận thức người xem?",
        "Chọn lọc 3 đến 5 chỉ số then chốt phục vụ trực tiếp thông điệp chính đưa lên slide bằng biểu đồ/thẻ số lớn, phần còn lại đặt vào phụ lục báo cáo",
        "Đúng. Vì slide chỉ nên giữ 3–5 chỉ số cốt lõi để khán giả nắm bắt nhanh, đồng thời vẫn bảo toàn sự đầy đủ và minh bạch thông qua bản phụ lục báo cáo.",
        [
            ("Giữ đủ 14 chỉ số trên cùng một trang chiếu bằng cách chia làm 2 bảng song song với cỡ chữ 11pt và bỏ tiêu đề cột", "Sai. Vì 14 chỉ số cỡ 11pt và bỏ tiêu đề cột khiến người nghe hoàn toàn không đọc và không hiểu được ý nghĩa từng con số."),
            ("Chỉ chọn giữ lại 3 chỉ số tăng đẹp nhất và xóa vĩnh viễn 11 chỉ số còn lại khỏi cả báo cáo tổng kết lẫn phụ lục", "Sai. Vì tinh giản trên slide là để tập trung thị giác chứ không phải che giấu số liệu; báo cáo tổng kết vẫn cần đầy đủ thông tin."),
            ("Tạo 14 trang chiếu liên tiếp, mỗi trang chỉ viết một con số đơn lẻ mà không có tiêu đề kết luận hay ngữ cảnh so sánh", "Sai. Vì 14 trang rời rạc thiếu ngữ cảnh so sánh sẽ kéo dài bài nói một cách dàn trải và làm loãng thông điệp cốt lõi."),
        ],
    ),
    (
        6,
        "Một dự án cá nhân muốn thiết kế bảng màu chuẩn 60 – 30 – 10 cho bộ slide công nghệ giáo dục nhằm tạo cảm giác tin cậy, hiện đại và dễ nhìn trong hội trường nhiều ánh sáng. Tổ hợp phối màu nào tối ưu nhất?",
        "60% nền trắng hoặc xám rất nhạt, 30% xanh navy cho tiêu đề và thẻ nội dung, 10% cam san hô dành riêng cho con số kết quả cốt lõi",
        "Đúng. Vì nền sáng trung tính (60%) giúp rõ nét trong hội trường sáng, xanh navy (30%) tạo sự tin cậy và cam san hô (10%) tạo độ tương phản cao cho điểm nhấn.",
        [
            ("60% nền đen tuyền, 30% tím đậm cho khối hình và 10% xanh dương tối cho phần chữ nội dung và biểu đồ", "Sai. Vì nền tối kết hợp chữ xanh dương tối tạo độ tương phản rất thấp, cực kỳ khó đọc trong hội trường có ánh sáng mạnh."),
            ("60% nền đỏ tươi nổi bật, 30% vàng chói cho các khung chữ và 10% trắng cho dòng chú thích chân trang", "Sai. Vì nền đỏ và khung vàng chói gây căng thẳng thị giác nhanh chóng và đảo ngược hoàn toàn vai trò của màu nền trung tính."),
            ("60% nền hoa văn gradient nhiều màu, 30% chữ xám nhạt và 10% xanh lá nhạt cho tất cả đường viền bảng", "Sai. Vì nền hoa văn nhiều màu làm chữ xám nhạt bị chìm, phá vỡ độ rõ nét và thiếu điểm nhấn cho số liệu quan trọng."),
        ],
    ),
    (
        6,
        "Trong bài thuyết trình kêu gọi sinh viên tham gia chiến dịch hiến máu nhân đạo, bạn muốn thiết kế slide mở đầu vấn đề sao cho chạm đúng nhận thức chỉ trong 3 giây. Phương án kết hợp nào sắc sảo nhất?",
        "Tiêu đề hành động 36pt nêu thực trạng thiếu máu, 1 con số lớn dùng màu nhấn 10%, 1 ảnh chụp thật và nhiều khoảng trắng",
        "Đúng. Vì sự kết hợp giữa Tiêu đề kết luận Cấp 1, một con số định lượng nổi bật bằng màu nhấn, ảnh thật đúng thông điệp và khoảng trắng tạo sức tác động tức thì.",
        [
            ("Tiêu đề 'Thực trạng hiến máu' cỡ 22pt kèm 3 đoạn văn trích dẫn luật y tế và bảng thống kê 10 bệnh viện cỡ 12pt", "Sai. Vì tiêu đề chung chung cùng 3 đoạn văn và bảng cỡ 12pt đòi hỏi người xem đọc lâu, không tạo được điểm chạm trong 3 giây."),
            ("Dùng 6 ảnh minh họa ghép kín màn hình kèm 4 phông chữ nghệ thuật khác nhau để thể hiện tinh thần nhiệt huyết", "Sai. Vì ghép 6 ảnh kín màn hình làm mất khoảng trắng thở, còn dùng 4 phông chữ nghệ thuật phá vỡ tính chuyên nghiệp."),
            ("Chiếu nguyên trang văn bản thư kêu gọi dài 250 từ của ban tổ chức để đảm bảo truyền đạt đầy đủ từng câu chữ", "Sai. Vì 250 từ là mật độ của tài liệu đọc (Word/PDF), không phù hợp với nguyên tắc tối giản của trang chiếu mở đầu."),
        ],
    ),
    (
        6,
        "Nhóm bạn cần thuyết phục hội đồng duyệt đề xuất nâng cấp thư viện trường trong 6 phút, nhưng biết trước rào cản lớn nhất của hội đồng là lo ngại chi phí đầu tư ban đầu cao. Cách lồng ghép xử lý rào cản nào vào mạch 4 chặng B–V–G–K là khéo léo nhất?",
        "Nêu bằng chứng lãng phí ở chặng Vấn đề, chia pha tối ưu chi phí ở chặng Giải pháp và chứng minh hiệu quả ở chặng Kết quả",
        "Đúng. Vì cách cấu trúc này chủ động hóa giải sự hoài nghi của người nghe ngay trong mạch logic 4 chặng bằng dữ liệu và giải pháp khả thi.",
        [
            ("Tránh hoàn toàn việc nhắc đến chi phí đầu tư trong suốt 6 phút để không khơi gợi sự lo ngại của ban giám khảo", "Sai. Vì né tránh mối quan tâm lớn nhất của người nghe sẽ khiến hội đồng càng hoài nghi và chất vấn gay gắt hơn ở cuối buổi."),
            ("Dành 4 phút đầu tranh luận bảo vệ quan điểm rằng chi phí cao không quan trọng bằng giá trị tinh thần của sinh viên", "Sai. Vì tranh luận cảm tính và chiếm mất 2/3 thời lượng phá vỡ cấu trúc 4 chặng và không giải quyết bài toán thực tế của hội đồng."),
            ("Chèn bảng dự toán 30 hạng mục mua sắm cỡ 10pt lên ngay trang đầu tiên để chứng tỏ nhóm đã tính toán rất chi tiết", "Sai. Vì đưa bảng 30 dòng cỡ 10pt lên ngay trang mở đầu vừa sai mạch B–V–G–K vừa vi phạm nghiêm trọng nguyên tắc thiết kế slide."),
        ],
    ),
    (
        6,
        "Khi kiểm tra lại bộ slide dự án cá nhân trước buổi thuyết trình chính thức, bạn phát hiện 3 slide thân bài vẫn còn 80–100 chữ mỗi trang dạng gạch đầu dòng dài. Quy trình biên tập lại tối ưu nhất là gì?",
        "Chốt 1 tiêu đề hành động mỗi trang, rút gọn còn dưới 35 từ khóa hoặc sơ đồ và đưa lời giải thích xuống Presenter Notes",
        "Đúng. Vì quy trình này giữ trọn vẹn chiều sâu nội dung thông qua lời nói (Presenter Notes) đồng thời đưa slide về đúng chuẩn tối giản 25–35 chữ và trực quan hóa.",
        [
            ("Giữ nguyên 80–100 chữ trên mỗi trang nhưng giảm cỡ chữ xuống 14pt và tăng khoảng cách lề để nhìn có vẻ thoáng hơn", "Sai. Vì thu nhỏ chữ xuống 14pt không giảm tải lượng đọc cho não bộ khán giả mà còn khiến người ngồi xa khó đọc hơn."),
            ("Cắt bỏ ngẫu nhiên một nửa số câu chữ trên slide mà không lưu lại phần giải thích nào cho kịch bản nói", "Sai. Vì cắt bỏ cơ học mà không chuyển sang kịch bản nói có thể làm mất các lập luận và dẫn chứng quan trọng của bài thuyết trình."),
            ("Gộp cả 3 slide thân bài thành 1 bảng tổng hợp lớn duy nhất để rút ngắn tổng số trang chiếu của bài nói", "Sai. Vì dồn 3 ý lớn vào 1 trang sẽ vi phạm nguyên tắc Một slide – Một thông điệp và tạo ra bảng dữ liệu quá tải."),
        ],
    ),
    (
        6,
        "Bạn cần thiết kế 1 slide so sánh xu hướng tỷ lệ sinh viên đăng ký 2 câu lạc bộ (Kỹ năng và Công nghệ) qua 4 học kỳ gần nhất, đồng thời chỉ ra điểm vượt lên của câu lạc bộ Công nghệ ở học kỳ 4. Phương án thiết kế nào thuyết phục nhất?",
        "Dùng biểu đồ đường 2 nét (xám cho Kỹ năng, màu nhấn 10% cho Công nghệ), gắn nhãn học kỳ 4 và viết tiêu đề kết luận",
        "Đúng. Vì biểu đồ đường 2 nét thể hiện rõ xu hướng qua 4 kỳ, màu nhấn 10% dẫn ánh nhìn vào đường trọng tâm và tiêu đề hành động chốt ngay thông điệp.",
        [
            ("Dùng 4 biểu đồ tròn đặt cạnh nhau cho 4 học kỳ, mỗi biểu đồ dùng 2 tông màu sặc sỡ khác nhau để tạo sự đa dạng", "Sai. Vì 4 biểu đồ tròn rời rạc khiến mắt phải quét qua lại khó thấy độ dốc xu hướng, còn đổi màu liên tục làm rối nhận diện."),
            ("Dùng bảng chữ nhật 5 cột với 4 hàng số liệu chi tiết và tô nền cam rực cho toàn bộ phần thân của bảng", "Sai. Vì bảng số không trực quan hóa được quỹ đạo vượt lên nhanh như biểu đồ đường, còn tô nền cam toàn bảng gây chói mắt."),
            ("Dùng sơ đồ quy trình 4 bước mũi tên ngang từ Học kỳ 1 đến Học kỳ 4 và ghi chú tỷ lệ đăng ký bên trong từng mũi tên", "Sai. Vì sơ đồ quy trình dùng cho các bước thực hiện công việc, không thể hiện được sự đối chiếu xu hướng định lượng giữa hai chuỗi số liệu."),
        ],
    ),
    (
        6,
        "Một sinh viên năm nhất chuẩn bị thiết kế bộ slide 8 trang cho dự án cá nhân trong môn Kỹ năng thuyết trình. Bộ nguyên tắc kiểm tra nhanh (Checklist) nào bao quát đầy đủ nhất cả tư duy nội dung lẫn thiết kế trực quan của Session 01?",
        "Đúng chân dung khán giả & 1 thông điệp <=25 từ; đủ mạch 4 chặng B–V–G–K; mỗi slide 1 ý <=35 chữ; phân cấp 3 mức; màu 60–30–10, 30% khoảng trắng & biểu đồ đúng bản chất",
        "Đúng. Vì bộ tiêu chí này tổng hợp trọn vẹn cả hai trụ cột cốt lõi của Session 01: tư duy cấu trúc thuyết trình lấy người nghe làm trung tâm và thiết kế trực quan tối giản.",
        [
            ("Đủ 15 trang trở lên; mỗi trang có ít nhất 200 chữ giải thích đầy đủ; mỗi trang dùng một phông chữ và bảng màu riêng để tránh nhàm chán", "Sai. Vì mật độ 200 chữ/trang là chuẩn của tài liệu đọc Word, còn đổi phông chữ và màu sắc liên tục làm hỏng tính nhất quán thị giác."),
            ("Tập trung 70% thời lượng vào bối cảnh lịch sử; ưu tiên chèn nguyên bảng Excel chi tiết và dùng hiệu ứng hoạt hình cho từng ký tự xuất hiện", "Sai. Vì dành 70% cho bối cảnh làm mất trọng tâm Giải pháp – Kết quả, còn bảng Excel thô và hiệu ứng rườm rà làm giảm khả năng tiếp thu."),
            ("Đưa toàn bộ lời thoại kịch bản lên màn hình; đặt cỡ chữ đồng đều 18pt cho mọi dòng và dùng biểu đồ tròn cho mọi loại số liệu trong bài", "Sai. Vì đưa kịch bản lên slide gây xung đột đọc – nghe, cỡ chữ đồng đều làm mất phân cấp thị giác và biểu đồ tròn chỉ hợp với cơ cấu <= 5 phần."),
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


def generate_balanced_positions(n: int = 45, seed: int = 20261041) -> list[int]:
    """Tạo chuỗi 45 vị trí đáp án đúng (1..4) phân bổ tự nhiên 11/12/11/11 và không 3 câu liên tiếp trùng nhau."""
    rng = random.Random(seed)
    pool = [1] * 11 + [2] * 12 + [3] * 11 + [4] * 11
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

    positions = generate_balanced_positions(45, seed=20261041)
    rng = random.Random(20261041)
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
                cell.number_format = "0"

    for col_letter in ("C", "E", "J"):
        ws.column_dimensions[col_letter].number_format = "0"

    wb.save(TARGET_PATH)

    # Ensure Excel Ribbon recognizes numFmtId=1 ('0' - Number) by setting applyNumberFormat="1" in xl/styles.xml
    tmp_zip = TARGET_PATH + ".tmp"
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
    print(f"  - Rows × Cols     : {ws.max_row} × {ws.max_column} (1 header + 45 questions)")
    print(f"  - Difficulty dist : {dict(sorted(diff_counts.items()))} (int, format='0')")
    print(f"  - Answer pos dist : {dict(sorted(collections.Counter(positions).items()))}")
    print(f"  - Max length ratio: {max_ratio_seen:.2f} (<= 1.35)")


if __name__ == "__main__":
    main()

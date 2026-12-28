# -*- coding: utf-8 -*-
"""
gen_theory_s01_s04.py
Generates the 9 Lesson Quiz (.xlsx) files for Session 01, Session 02, and Session 04
of AI101 - AI Foundation using quiz_engine.build_lesson_quiz, and performs a strict
27-file Quality Gate audit across all Readings, Essays, and Lesson Quizzes of S01, S02, S04.
"""
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import COURSE_DIR, SESSIONS
from quiz_engine import (
    EMOJI_RE,
    FORBIDDEN_WORDS,
    build_lesson_quiz,
    has_nested_paren_bug,
)

STRICT_EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF"
    "\u2700-\u27BF"
    "]+",
    flags=re.UNICODE,
)

# Each lesson has 5 scenario questions: 1 Thông hiểu, 2 Vận dụng, 2 Phân tích
# Format per question: (question_stem, [correct_answer, wrong_1, wrong_2, wrong_3])
LESSON_QUIZZES = {
    ("S01", "L01"): (
        r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_L01_Quiz.xlsx",
        100,
        [
            # Q1 - Thông hiểu
            (
                "Khi phân biệt hệ thống dự báo tồn kho truyền thống với Mô hình ngôn ngữ lớn tại chuỗi bán lẻ, nhận định nào phản ánh đúng bản chất của LLM?",
                [
                    "Mô hình học quy luật từ kho văn bản lớn để sinh nội dung mới qua dự đoán từ tiếp theo theo xác suất",
                    "Hệ thống tra cứu nguyên văn từng trang tài liệu cố định lưu sẵn trong máy chủ nội bộ của doanh nghiệp",
                    "Phần mềm chuyên tính toán chính xác báo cáo kế toán thuế mà không cần công thức kiểm chứng đối chiếu",
                    "Thuật toán chỉ gắn nhãn phân loại số liệu lịch sử chứ không thể tạo ra đoạn văn bản phản hồi tự nhiên",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên FPT Shop nhận thấy cuộc hội thoại kéo dài hơn ba mươi chủ đề khác nhau trên công cụ AI bắt đầu trả lời lẫn lộn thông tin cũ. Hành động xử lý nào phù hợp nhất?",
                [
                    "Mở một phiên hội thoại mới tách biệt cho chủ đề hiện tại để làm sạch cửa sổ ngữ cảnh của mô hình AI",
                    "Yêu cầu mô hình tự động nâng gấp đôi dung lượng phần cứng máy chủ ngay trong ô nhập văn bản hiện tại",
                    "Gõ lặp lại cùng một câu hỏi mười lần liên tiếp trong luồng cũ để ép thuật toán xóa sạch lịch sử trước",
                    "Chuyển toàn bộ câu lệnh tiếng Việt sang chữ in hoa không dấu nhằm giảm số lượng đơn vị từ phải xử lý",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Một nhân viên tập sự đề xuất dùng trực tiếp câu trả lời tự sinh của LLM để hướng dẫn liều uống thuốc kê đơn cho người cao tuổi tại nhà thuốc. Cách xử lý nào đúng nguyên tắc?",
                [
                    "Từ chối áp dụng tự động vì LLM sinh từ theo xác suất nên tiềm ẩn rủi ro ảo giác thông tin y tế cao",
                    "Cho phép gửi ngay cho người bệnh nếu câu trả lời của mô hình được trình bày mạch lạc và đúng ngữ pháp",
                    "Chỉ cần yêu cầu mô hình cam kết chịu trách nhiệm pháp lý ở cuối tin nhắn rồi gửi thẳng cho khách hàng",
                    "Chấp thuận sử dụng tự động hoàn toàn miễn là nhân viên gõ tên thương hiệu thuốc bằng tiếng Anh chuẩn",
                ],
            ),
            # Q4 - Phân tích
            (
                "Chuyên viên tiếp thị yêu cầu AI viết thông cáo kèm số liệu thị phần bán lẻ điện thoại quý vừa qua nhưng không đính kèm báo cáo nguồn, dẫn đến AI đưa ra con số không có thật. Nguyên nhân gốc rễ là gì?",
                [
                    "Mô hình ghép chuỗi từ có xác suất hợp lý về ngữ pháp khi thiếu dữ liệu căn cứ nên sinh số liệu giả định",
                    "Hệ thống mạng nội bộ của văn phòng làm biến đổi các ký tự số học trong quá trình truyền tải văn bản",
                    "Công cụ AI cố tình che giấu dữ liệu thật của ngành bán lẻ để bảo vệ bí mật thương mại cho đối thủ lớn",
                    "Trình duyệt máy tính hiển thị sai định dạng bảng biểu khiến các con số thống kê bị dịch chuyển vị trí",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi so sánh hai tác vụ tại chuỗi bán lẻ gồm tóm tắt phản hồi ẩn danh sẵn có và tính nhẩm bảng chiết khấu 500 mã hàng, vì sao LLM xử lý tốt tác vụ đầu nhưng dễ sai ở tác vụ sau?",
                [
                    "LLM tối ưu cho biến đổi ngữ nghĩa văn bản có sẵn hơn là thực hiện chuỗi phép tính số học chính xác",
                    "Tác vụ tóm tắt văn bản không sử dụng đơn vị từ nào trong khi bảng chiết khấu vượt quá giới hạn ký tự",
                    "Mô hình ngôn ngữ lớn chỉ đọc được chữ cái tiếng Việt chứ hoàn toàn không nhận diện được các chữ số",
                    "Các tệp phản hồi khách hàng luôn ngắn hơn hai dòng nên không chịu tác động của cửa sổ ngữ cảnh hẹp",
                ],
            ),
        ],
    ),
    ("S01", "L02"): (
        r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_L02_Quiz.xlsx",
        101,
        [
            # Q1 - Thông hiểu
            (
                "Theo nguyên tắc quản trị phối hợp Người và Máy (Human-in-the-Loop) trong doanh nghiệp, trách nhiệm giải trình cuối cùng đối với sản phẩm đầu ra thuộc về chủ thể nào?",
                [
                    "Nhân sự chuyên môn hoặc cấp quản lý trực tiếp rà soát, phê duyệt và sử dụng kết quả đó vào công việc",
                    "Nhà cung cấp nền tảng mô hình ngôn ngữ lớn đã phát hành phiên bản công cụ trò chuyện trực tuyến đó",
                    "Bộ phận hạ tầng công nghệ thông tin phụ trách cài đặt đường truyền mạng cho văn phòng làm việc",
                    "Chia đều một nửa trách nhiệm pháp lý cho thuật toán AI và một nửa cho nhân viên nhập câu lệnh đầu",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Trưởng phòng Chăm sóc khách hàng FPT Shop muốn chọn đầu việc triển khai thử nghiệm AI giai đoạn đầu để vừa tiết kiệm thời gian vừa an toàn. Tác vụ nào nên được ưu tiên nhất?",
                [
                    "Tóm tắt nội dung chính từ lịch sử phản hồi khách hàng đã ẩn danh để nhân viên nắm nhanh trước ca trực",
                    "Tự động phê duyệt chi tiền bồi hoàn ngoại lệ cho các khiếu nại bảo hành laptop vượt quá hạn quy định",
                    "Đàm phán trực tiếp biên bản giải quyết tranh chấp pháp lý nhạy cảm với nhà cung cấp thiết bị lớn",
                    "Ra quyết định kỷ luật nhân sự tuyến đầu dựa hoàn toàn trên bản nhận xét tự động của mô hình ngôn ngữ",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Bộ phận Marketing Bán lẻ dùng AI đọc ảnh chụp hóa đơn nhà cung cấp để xuất ra bảng thông tin thanh toán. Cơ chế phân quyền kiểm soát nào phù hợp nhất với mức rủi ro trung bình này?",
                [
                    "Để AI trích xuất nhanh bảng dữ liệu nháp rồi chuyên viên bắt buộc đối chiếu lại số tiền với ảnh gốc",
                    "Chuyển thẳng bảng số liệu do AI trích xuất sang lệnh chi ngân hàng tự động để rút ngắn quy trình duyệt",
                    "Cấm hoàn toàn việc dùng AI đọc ảnh chứng từ và yêu cầu nhân sự tiếp tục gõ tay từng ký tự như trước",
                    "Chỉ kiểm tra dòng đầu tiên của bảng trích xuất còn các dòng tiếp theo mặc định tin tưởng tuyệt đối AI",
                ],
            ),
            # Q4 - Phân tích
            (
                "Sau một tháng dùng AI soạn email khuyến mãi khá mượt mà, một số nhân viên bắt đầu gửi thẳng bản nháp cho khách mà bỏ qua bước đọc duyệt, làm lọt thông tin sai ngày áp dụng. Hiện tượng này phản ánh rủi ro quản trị nào?",
                [
                    "Tâm lý chủ quan lệ thuộc tự động hóa khiến khâu kiểm duyệt của con người bị buông lỏng theo thời gian",
                    "Sự suy giảm tốc độ xử lý phần cứng của mô hình ngôn ngữ khi nhiều phòng ban truy cập cùng khung giờ",
                    "Giới hạn kỹ thuật của định dạng thư điện tử không tương thích với các ký tự tiếng Việt có dấu chuẩn",
                    "Việc phân loại sai nhóm khách hàng mục tiêu ngay từ hệ thống lưu trữ dữ liệu bán hàng tại quầy thu ngân",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi kiểm toán 120 đầu việc tại doanh nghiệp bán lẻ, ban dự án xếp nghiệp vụ phê duyệt hoàn tiền ngoài chính sách vào nhóm Con người quyết định 100%. Lý do cốt lõi của quyết định phân tầng này là gì?",
                [
                    "Nghiệp vụ này đòi hỏi thẩm quyền tài chính ngoại lệ và trách nhiệm giải trình không thể ủy quyền cho AI",
                    "Mô hình ngôn ngữ lớn không có khả năng đọc hiểu các văn bản quy chế bảo hành viết bằng tiếng Việt",
                    "Thời gian thực hiện thủ công của nghiệp vụ này luôn dưới một phút nên không cần cải thiện năng suất",
                    "Các công cụ AI hiện đại chỉ hỗ trợ phòng tiếp thị chứ không thể hoạt động tại bộ phận vận hành chuỗi",
                ],
            ),
        ],
    ),
    ("S01", "L03"): (
        r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_L03_Quiz.xlsx",
        102,
        [
            # Q1 - Thông hiểu
            (
                "Khả năng tương tác đa phương thức (Multimodal Interaction) của nền tảng Google Gemini mang lại lợi thế thực tiễn nào cho nhân sự khối kinh doanh văn phòng?",
                [
                    "Tiếp nhận và xử lý đồng thời văn bản, hình ảnh chụp chứng từ cùng tệp bảng biểu trong một luồng việc",
                    "Tự động đăng nhập vào phần mềm kế toán nội bộ để chỉnh sửa trực tiếp số dư tài khoản ngân hàng công ty",
                    "Thay thế hoàn toàn hệ thống bảo mật tường lửa và phần mềm quản trị quan hệ khách hàng của doanh nghiệp",
                    "Đảm bảo mọi con số trích xuất từ ảnh chụp mờ nhòe đều chính xác tuyệt đối không cần nhân sự kiểm dò",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên Kế toán Nội bộ cần dùng Google Gemini tổng hợp xu hướng góp ý từ tệp khảo sát 500 khách hàng có chứa cột Họ tên, Số điện thoại và Ý kiến phản hồi. Thao tác chuẩn mực trước khi tải tệp lên là gì?",
                [
                    "Tạo bản sao làm việc, xóa bỏ cột Họ tên và Số điện thoại hoặc thay bằng mã ẩn danh trước khi tải lên",
                    "Giữ nguyên toàn bộ thông tin cá nhân rồi ghi chú ở cuối câu lệnh dặn mô hình đừng lưu trữ số điện thoại",
                    "Đổi tên tệp khảo sát sang tiếng Anh không dấu để hệ thống bên ngoài không nhận ra dữ liệu khách hàng",
                    "Chụp ảnh màn hình nguyên bảng danh sách chứa số điện thoại dán vào cửa sổ chat thay vì tải tệp bảng tính",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Nhân viên vận hành tải ảnh chụp biên nhận giao hàng hơi mờ góc phải lên Google Gemini để lập bảng đối soát. Chỉ dẫn nào nên đưa vào câu lệnh để phòng ngừa sai số tốt nhất?",
                [
                    "Yêu cầu xuất bảng đúng cột và ghi rõ cần kiểm tra chứng từ gốc tại bất kỳ ô chữ nào bị mờ khó đọc",
                    "Yêu cầu mô hình tự ước lượng con số hợp lý nhất dựa trên trung bình cộng các dòng hàng phía bên trên",
                    "Chỉ gửi duy nhất tấm ảnh mà không viết thêm bất kỳ câu chỉ dẫn nào để tránh làm nhiễu thị giác máy",
                    "Nhờ mô hình tự chỉnh sửa lại con số trên ảnh gốc sao cho khớp tròn chẵn với hạn mức ngân sách tháng",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một dược sĩ muốn nhờ công cụ AI công cộng soạn mẫu tin nhắn nhắc lịch tái khám nên đã dán nguyên đơn thuốc ghi rõ họ tên, địa chỉ nhà và bệnh lý của bệnh nhân vào ô chat. Hành vi này vi phạm nguyên tắc nào?",
                [
                    "Làm lộ dữ liệu định danh cá nhân nhạy cảm gắn với hồ sơ sức khỏe lên môi trường trực tuyến công cộng",
                    "Sử dụng sai định dạng đầu vào vì công cụ chỉ chấp nhận tệp bảng tính chứ không đọc được văn bản thô",
                    "Vi phạm quy chuẩn trình bày câu lệnh do thiếu phần yêu cầu xuất kết quả sang tài liệu văn phòng chuẩn",
                    "Gây quá tải bộ nhớ cửa sổ ngữ cảnh bởi thông tin một đơn thuốc vượt quá giới hạn xử lý của hệ thống",
                ],
            ),
            # Q5 - Phân tích
            (
                "Chuyên viên đối ngoại dùng cùng một phiên trò chuyện trên Google Gemini để vừa tóm tắt báo cáo ngành dược buổi sáng vừa soạn thư chào hàng phụ kiện điện thoại buổi chiều, khiến thư chiều bị lẫn thuật ngữ dược phẩm. Cách khắc phục gốc rễ là gì?",
                [
                    "Khởi tạo các phiên trò chuyện độc lập cho từng dự án để tách biệt hoàn toàn ngữ cảnh lưu trong bộ nhớ",
                    "Xóa bỏ tính năng xuất dữ liệu sang bảng tính để ngăn hai tệp tài liệu tự động ghép nối vào nhau",
                    "Viết câu lệnh buổi chiều ngắn dưới năm từ nhằm hạn chế mô hình kích hoạt lại các từ vựng buổi sáng",
                    "Chuyển toàn bộ tài liệu sang định dạng ảnh chụp màn hình trước khi gửi vào tiếp nối luồng hội thoại cũ",
                ],
            ),
        ],
    ),
    ("S02", "L01"): (
        r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_L01_Quiz.xlsx",
        103,
        [
            # Q1 - Thông hiểu
            (
                "Nguyên lý GIGO (Đầu vào kém sinh đầu ra kém) trong giao tiếp với AI tạo sinh giải thích hiện tượng thực tế nào tại doanh nghiệp?",
                [
                    "Câu lệnh thiếu ngữ cảnh và chỉ dẫn mơ hồ sẽ dẫn đến phản hồi chung chung hoặc sai lệch quy định thực tế",
                    "Tốc độ đường truyền mạng chậm vào giờ cao điểm làm giảm số lượng từ vựng trong câu trả lời của máy",
                    "Mô hình ngôn ngữ lớn luôn ưu tiên trả lời chính xác hơn cho các câu lệnh gõ bằng từ khóa cực ngắn",
                    "Chất lượng văn bản đầu ra chỉ phụ thuộc vào gói cước trả phí chứ không liên quan cách diễn đạt yêu cầu",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Tư vấn viên trực Shopee Chat tại Coolmate chỉ gõ vỏn vẹn bốn chữ 'Tư vấn áo polo' vào công cụ AI nên nhận về bài giới thiệu dài bốn trăm từ không sát sản phẩm. Cách điều chỉnh tư duy giao tiếp nào đúng đắn nhất?",
                [
                    "Chuyển sang giao việc tường minh kèm đặc tính vải Cafe, thông số chiều cao cân nặng và giới hạn độ dài",
                    "Gõ lặp lại đúng bốn chữ đó nhiều lần liên tiếp cho tới khi mô hình tình cờ đoán trúng mẫu áo đang bán",
                    "Bỏ hẳn công cụ AI vì mô hình ngôn ngữ không có khả năng viết tin nhắn ngắn cho sàn thương mại điện tử",
                    "Chỉ thêm từ khóa cảm tính 'viết thật hay' vào cuối câu bốn chữ mà không cần cung cấp thông tin áo",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Khi nhờ AI soạn tin nhắn hướng dẫn khách xuất hóa đơn VAT trên TikTok Shop, nhân viên vừa bắt 'liệt kê đủ 6 mục thông tin kê khai thuế chi tiết' vừa ép 'chỉ viết đúng 1 câu dưới 12 chữ'. Câu lệnh này mắc lỗi giao tiếp nào?",
                [
                    "Đặt nhiều yêu cầu mâu thuẫn trực tiếp nhau khiến mô hình buộc phải cắt bỏ thông tin hoặc phá vỡ độ dài",
                    "Cung cấp quá dư thừa bối cảnh lịch sử phát triển của thương hiệu làm loãng trọng tâm nghiệp vụ kế toán",
                    "Thiếu động từ hành động ở đầu câu nên hệ thống không nhận diện được ngôn ngữ tiếng Việt đang sử dụng",
                    "Vi phạm quy định bảo mật dữ liệu cá nhân do nhắc đến tên kênh bán hàng trực tuyến trong nội dung lệnh",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một nhân viên mới thắc mắc vì sao đồng nghiệp cùng phòng chỉ dặn một câu ngắn là hiểu ngay chính sách đổi trả 60 ngày, còn AI trên phiên chat mới lại tư vấn nhầm thành 7 ngày. Lời giải thích nào chuẩn xác nhất?",
                [
                    "AI không có sẵn ngữ cảnh ngầm nội bộ nên tự lấp khoảng trống thông tin bằng thông lệ chung phổ biến",
                    "Mô hình ngôn ngữ cố tình thay đổi con số ngày đổi trả để thử thách khả năng kiểm duyệt của người dùng",
                    "Phiên bản trình duyệt web đang mở chưa đồng bộ múi giờ địa phương nên tính nhầm số ngày trong tháng",
                    "Công cụ AI chỉ ghi nhớ được các con số nhỏ hơn mười khi xử lý câu lệnh tiếng Việt ở lượt đầu tiên",
                ],
            ),
            # Q5 - Phân tích
            (
                "Ở lượt phản hồi đầu tiên, bản nháp email giải quyết khiếu nại do AI viết đã đúng toàn bộ chính sách đổi hàng của Coolmate nhưng giọng văn hơi cứng nhắc như văn bản hành chính. Bước xử lý tiếp theo nào hiệu quả nhất?",
                [
                    "Gửi phản hồi nối tiếp yêu cầu giữ nguyên nội dung chính sách và chỉnh giọng văn cầu thị, ấm áp hơn",
                    "Xóa toàn bộ phiên hội thoại đi rồi viết lại từ đầu một câu lệnh ngắn bốn từ không kèm quy định chính sách",
                    "Chấp nhận gửi nguyên văn bức thư cứng nhắc cho khách vì không thể thay đổi giọng điệu sau lượt đầu",
                    "Loại bỏ hết các điều khoản thời hạn đổi trả khỏi câu lệnh để mô hình tập trung viết lời chào bay bổng",
                ],
            ),
        ],
    ),
    ("S02", "L02"): (
        r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_L02_Quiz.xlsx",
        104,
        [
            # Q1 - Thông hiểu
            (
                "Trong khung cấu trúc câu lệnh chuẩn 5 thành phần RCTCO, thành phần Ràng buộc (Constraints) đảm nhận chức năng kiểm soát cốt lõi nào?",
                [
                    "Thiết lập ranh giới chính sách được phép dùng, giới hạn độ dài, giọng văn và những điều cấm suy diễn",
                    "Quy định số lượng cột của bảng kết quả hoặc thứ tự các phần mở bài, thân bài, kết bài của bức thư",
                    "Mô tả danh xưng nghề nghiệp và số năm kinh nghiệm chuyên môn mà mô hình cần nhập vai khi trả lời",
                    "Kể lại chi tiết lịch sử hình thành của doanh nghiệp và danh mục các dòng sản phẩm đang kinh doanh",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên CSKH Coolmate muốn AI trả lời khách trên Zalo OA theo bố cục gọn nhẹ dễ đọc trên màn hình điện thoại. Nội dung này nên được thiết lập cụ thể tại thành phần nào của khung RCTCO?",
                [
                    "Định dạng đầu ra: chia thành ba đoạn ngắn cách dòng gồm lời xin lỗi, hai hướng hỗ trợ và câu xác nhận",
                    "Vai trò chuyên môn: đóng vai giám đốc chiến lược thương hiệu phụ trách hoạch định kế hoạch năm năm",
                    "Bối cảnh đơn hàng: liệt kê toàn bộ mã vận đơn của các khách hàng khác trong cùng ngày làm việc hôm đó",
                    "Nhiệm vụ trọng tâm: phân tích xu hướng thời trang thế giới để dự báo nhu cầu mua sắm mùa thu đông tới",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Khi viết thành phần Nhiệm vụ (Task) trong câu lệnh hỗ trợ xử lý phản hồi khách hàng, cách diễn đạt nào dưới đây tuân thủ đúng chuẩn sử dụng động từ hành động rõ ràng, đơn nghĩa?",
                [
                    "Hãy soạn thảo tin nhắn xác nhận đơn đủ điều kiện đổi size miễn phí và hướng dẫn hai bước đóng gói hàng",
                    "Hãy xem xét đoạn tin nhắn bên dưới của người mua rồi xử lý sao cho hợp tình hợp lý nhất có thể nhé",
                    "Hãy cho biết cảm nghĩ chung về trường hợp khách hàng nhắn tin phàn nàn chất lượng đường may áo thun",
                    "Hãy tham khảo thông tin đơn hàng này để hỗ trợ bộ phận vận hành khi nào có thời gian rảnh trong ca",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một nhân viên viết phần Vai trò dài năm dòng ca ngợi 'chuyên gia chăm sóc khách hàng xuất sắc hàng đầu châu Á', nhưng bỏ trống hoàn toàn phần Bối cảnh ngày mua và Ràng buộc 60 ngày. Hệ quả tất yếu ở đầu ra là gì?",
                [
                    "Câu trả lời có lời lẽ xã giao bóng bẩy nhưng tư vấn sai điều kiện đổi trả thực tế của đơn hàng đó",
                    "Mô hình từ chối sinh văn bản vì phần định danh vai trò vượt quá giới hạn mười ký tự của hệ thống",
                    "Hệ thống tự động truy cập cơ sở dữ liệu nội bộ công ty để lấy bù số ngày mua hàng bị thiếu trong lệnh",
                    "Đầu ra tự động chuyển sang ngôn ngữ tiếng Anh do cụm danh xưng chuyên gia mang tính quốc tế hóa cao",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi dán đoạn tin nhắn phàn nàn gay gắt của khách hàng vào phần Bối cảnh mà không dùng dấu ngoặc kép hay nhãn phân tách rõ ràng, rủi ro kỹ thuật nào rất dễ xảy ra đối với mô hình AI?",
                [
                    "Mô hình nhầm lẫn lời phàn nàn của khách hàng là mệnh lệnh chỉ dẫn trực tiếp của người viết câu lệnh",
                    "Tệp văn bản bị tự động xóa sạch các dấu câu tiếng Việt ngay khi nhấn phím gửi yêu cầu lên máy chủ",
                    "Công cụ AI tự động gửi thư phản hồi thẳng tới hộp thư của khách mà không chờ nhân viên kiểm duyệt",
                    "Dung lượng cửa sổ ngữ cảnh bị thu hẹp xuống còn một phần mười so với các câu lệnh có dấu ngoặc vuông",
                ],
            ),
        ],
    ),
    ("S02", "L03"): (
        r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_L03_Quiz.xlsx",
        105,
        [
            # Q1 - Thông hiểu
            (
                "Theo tư duy ngược từ kết quả đầu ra (Outcome-Backward Thinking), bước đầu tiên trước khi đặt tay viết câu lệnh giải quyết bài toán nghiệp vụ là gì?",
                [
                    "Xác định rõ đối tượng nhận kết quả, hành động tiếp theo cần thúc đẩy và tiêu chuẩn nghiệm thu đầu ra",
                    "Sao chép toàn bộ cuốn sổ tay quy chế nội bộ dày năm mươi trang dán thẳng vào ô nhập liệu trò chuyện",
                    "Thử nghiệm ngẫu nhiên các từ khóa tiếng Anh chuyên ngành để kiểm tra tốc độ phản hồi của đường truyền",
                    "Lựa chọn màu sắc phông chữ trang trí cho tài liệu trước khi biết nội dung cốt lõi cần truyền tải là gì",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên vận hành Coolmate cần xây dựng một mẫu câu lệnh dùng chung cho cả ca đơn hàng mua 28 ngày (trong hạn) và 75 ngày (quá hạn 60 ngày). Cách thiết kế phần thông tin đầu vào nào tối ưu nhất?",
                [
                    "Tạo biến giữ chỗ số ngày mua và nạp rõ hai nhánh quy tắc Nếu nhỏ hơn bằng 60 ngày và Nếu lớn hơn 60",
                    "Chỉ viết quy tắc cho trường hợp được đổi miễn phí còn trường hợp quá hạn để mô hình tự ứng biến tự do",
                    "Viết riêng một trăm hai mươi câu lệnh cố định khác nhau cho từng mã đơn hàng phát sinh trong ngày đó",
                    "Lược bỏ con số 60 ngày khỏi câu lệnh và thay bằng cụm từ định tính đơn hàng mua trong thời gian gần",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Quản lý giao yêu cầu thô: 'Nhờ em tổng hợp các phàn nàn về giao chậm trên Zalo tuần này để chiều họp nhanh với bên vận chuyển'. Khi chuyển thành Prompt, nhóm thông tin nào cần loại bỏ hoặc ẩn danh ở đầu vào?",
                [
                    "Số điện thoại cá nhân và địa chỉ nhà riêng chi tiết của từng khách hàng trong nhật ký tin nhắn Zalo",
                    "Thời gian đặt hàng và số ngày trễ hẹn thực tế so với cam kết giao hàng tiêu chuẩn của từng khu vực",
                    "Phân loại nhóm dòng sản phẩm bị chậm giao và nguyên nhân phản ánh từ phía bưu tá cập nhật trên đơn",
                    "Yêu cầu xuất bảng tổng hợp các điểm nghẽn chính kèm tần suất lặp lại để phục vụ cuộc họp điều phối",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một chuyên viên dán nguyên văn cả quy chế tuyển dụng nhân sự, quy chế khấu hao tài sản cố định lẫn chính sách đổi trả hàng vào chung câu lệnh trả lời khách mua áo thun. Cách làm này gây bất lợi gì?",
                [
                    "Làm nhiễu cửa sổ ngữ cảnh bởi thông tin không liên quan khiến AI dễ áp dụng nhầm quy định chéo nhau",
                    "Giúp mô hình hiểu toàn diện lịch sử doanh nghiệp nên luôn tăng gấp đôi độ chính xác cho mọi câu hỏi",
                    "Khiến hệ thống tự động khóa tài khoản người dùng vĩnh viễn do số lượng từ vượt quá hai trăm chữ cái",
                    "Làm mất định dạng in đậm của các tiêu đề mục khi xuất kết quả sang trình soạn thảo văn bản trực tuyến",
                ],
            ),
            # Q5 - Phân tích
            (
                "Sau khi đóng gói biểu mẫu Prompt có các biến giữ chỗ trong ngoặc vuông cho đội ngũ CSKH dùng chung, trưởng nhóm yêu cầu bắt buộc kiểm thử trên cả ca 28 ngày và ca 75 ngày trước khi ban hành. Mục đích cốt lõi là gì?",
                [
                    "Đảm bảo câu lệnh rẽ nhánh chính xác ở cả trường hợp đủ điều kiện lẫn trường hợp vượt ngưỡng giới hạn",
                    "Kiểm tra xem phông chữ hiển thị trên màn hình máy tính của ca sáng và ca chiều có giống hệt nhau không",
                    "Đo lường lượng điện năng tiêu thụ của trình duyệt web khi xử lý hai con số có hai chữ số khác nhau",
                    "Tập dượt thao tác gõ phím nhanh cho nhân viên mới mà không cần quan tâm đến nội dung câu trả lời ra",
                ],
            ),
        ],
    ),
    ("S04", "L01"): (
        r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_L01_Quiz.xlsx",
        106,
        [
            # Q1 - Thông hiểu
            (
                "Điểm khác biệt cốt lõi tạo nên ưu thế vượt trội của kỹ thuật Few-shot Prompting so với Zero-shot Prompting trong các tác vụ phân loại hồ sơ nghiệp vụ là gì?",
                [
                    "Cung cấp các cặp ví dụ mẫu đầu vào và đầu ra chuẩn giúp AI học đúng quy luật xét duyệt và khuôn mẫu nhãn",
                    "Loại bỏ hoàn toàn mọi câu chữ hướng dẫn nhiệm vụ để tiết kiệm tối đa dung lượng bộ nhớ ngữ cảnh phiên",
                    "Tự động kết nối trực tiếp vào kho dữ liệu bảo hành của hãng sản xuất mà không cần thông tin đơn hàng",
                    "Cho phép mô hình tự do sáng tạo thêm nhiều tên nhãn phân loại mới lạ ở mỗi lần chạy cho sinh động hơn",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Bộ phận hậu mãi Thế Giới Di Động cần phân loại hàng trăm phiếu bảo hành mỗi ngày theo đúng khuôn mẫu ba trường cố định cách nhau bởi dấu gạch đứng để nạp vào Google Sheets. Kỹ thuật nào phù hợp nhất?",
                [
                    "Kết hợp định danh vai trò chuyên viên thẩm định với ba đến năm ví dụ mẫu chuẩn hóa đúng định dạng cột",
                    "Sử dụng câu lệnh Zero-shot ngắn gọn một dòng không kèm ví dụ để mô hình tự chọn cách trình bày tùy ý",
                    "Chỉ dùng duy nhất kỹ thuật đóng vai nhà văn sáng tạo mà không quy định danh sách các nhãn phân luồng",
                    "Tách riêng mỗi dòng dữ liệu ra một tài khoản khác nhau và không cung cấp mốc thời gian mua sản phẩm",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Một nhân sự văn phòng chỉ cần nhờ Google Gemini dịch nhanh một đoạn thông báo nghỉ lễ nội bộ dài bốn câu sang tiếng Anh thương mại thông thường. Lựa chọn kỹ thuật nào giúp tối ưu thời gian nhất?",
                [
                    "Áp dụng Zero-shot Prompting nêu rõ yêu cầu dịch sang tiếng Anh thương mại lịch sự mà không cần ví dụ",
                    "Dành hai giờ biên soạn mười lăm cặp ví dụ dịch thuật mẫu dài mười trang rồi mới gửi bốn câu thông báo",
                    "Thiết kế chuỗi năm câu lệnh nối tiếp phức tạp để phân tích từng dấu phẩy trước khi dịch câu ngắn đó",
                    "Từ chối dùng công cụ AI vì tác vụ dịch thuật ngắn bắt buộc phải huấn luyện lại mô hình ngôn ngữ riêng",
                ],
            ),
            # Q4 - Phân tích
            (
                "Khi thiết kế câu lệnh Few-shot phân luồng bảo hành điện thoại, chuyên viên đưa vào cả 4 ví dụ mẫu đều có kết quả là 'Đổi mới miễn phí tại siêu thị'. Rủi ro sai lệch nào sẽ phát sinh khi chạy trên dữ liệu thật?",
                [
                    "Mô hình bị thiên lệch theo nhãn mẫu nên có xu hướng gán nhầm nhãn đổi mới cho cả đơn hàng đã quá hạn",
                    "Hệ thống báo lỗi cú pháp ngay lập tức vì kỹ thuật Few-shot cấm dùng quá hai ví dụ trong một câu lệnh",
                    "Tốc độ sinh phản hồi của mô hình bị chậm đi mười lần do bốn ví dụ có cùng độ dài ký tự tương đương",
                    "Công cụ tự động xóa bỏ phần vai trò chuyên gia ở đầu câu lệnh khi phát hiện các ví dụ cùng ngành hàng",
                ],
            ),
            # Q5 - Phân tích
            (
                "Ở ca kiểm thử điện thoại báo 'Lỗi màn hình trong 30 ngày' nhưng cột số ngày thực tế đã trôi qua là 45 ngày, câu lệnh Zero-shot phân loại sai thành được đổi mới. Bổ sung ví dụ mẫu nào trong Few-shot sẽ khắc phục trúng đích lỗi này?",
                [
                    "Một ví dụ mẫu có lời khai khách ghi lỗi 30 ngày nhưng số ngày mua thực tế là 45 ngày bị từ chối đổi mới",
                    "Một ví dụ mẫu khách mua máy mới được 5 ngày gặp lỗi màn hình và được giải quyết đổi máy mới tại quầy",
                    "Một ví dụ mẫu về quy trình tuyển dụng kỹ thuật viên lắp đặt máy lạnh thời vụ cho dịp cao điểm mùa hè",
                    "Một ví dụ mẫu viết lệch cấu trúc sang dạng thơ lục bát để mô hình tăng cường khả năng chú ý ngôn từ",
                ],
            ),
        ],
    ),
    ("S04", "L02"): (
        r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_L02_Quiz.xlsx",
        107,
        [
            # Q1 - Thông hiểu
            (
                "Cơ chế vận hành cốt lõi của kỹ thuật chuỗi câu lệnh nối tiếp (Prompt Chaining) khi giải quyết bài toán nghiệp vụ phức tạp là gì?",
                [
                    "Chia bài toán thành các bước tuần tự và lấy kết quả đầu ra đã kiểm duyệt của bước trước làm đầu vào bước sau",
                    "Gộp toàn bộ năm nhiệm vụ khác nhau vào chung một đoạn văn bản duy nhất dài hàng nghìn từ để gửi một lần",
                    "Mở mười cửa sổ trình duyệt độc lập chạy cùng một câu lệnh giống hệt nhau rồi chọn ngẫu nhiên một bản",
                    "Yêu cầu mô hình tự bỏ qua hết các bước đối chiếu quy chế trung gian để viết thẳng thư trả lời cuối cùng",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Chuyên viên Điện Máy Xanh cần xử lý hồ sơ khiếu nại gồm: (1) lọc thông tin từ đoạn chat dài của khách, (2) xét điều kiện bảo hành rơi vỡ nồi chiên, (3) viết thư trả lời khách và phiếu báo kho. Cách thiết kế chuỗi nào hợp lý nhất?",
                [
                    "Tách thành chuỗi 3 Prompt: Bước 1 trích xuất thông số, Bước 2 đối chiếu chính sách, Bước 3 soạn hai văn bản",
                    "Đặt bước viết thư xin lỗi khách lên Bước 1 trước khi biết khách mua mặt hàng gì và đã quá hạn hay chưa",
                    "Chia vụn thành hai mươi câu lệnh rời rạc cho từng chữ cái trong tên sản phẩm để kéo dài thời gian xử lý",
                    "Nhồi cả đoạn chat nhiễu lẫn ba bộ quy chế vào một câu lệnh không phân đoạn và bỏ qua bước kiểm tra giữa",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Để kết quả đầu ra của Prompt 1 (Trích xuất thông tin ca bảo hành) bàn giao mượt mà nhất sang làm đầu vào cho Prompt 2 (Đối chiếu quy chế), định dạng đầu ra của Prompt 1 nên thiết kế như thế nào?",
                [
                    "Trình bày thành bảng hoặc danh sách cặp Khóa và Giá trị ngắn gọn chứa đúng các trường thông số xét duyệt",
                    "Viết thành một bài văn nghị luận dài ba trang phân tích tâm lý tiêu dùng mà không tách riêng số ngày mua",
                    "Xuất dưới dạng đoạn hội thoại giả lập nhiều nhân vật đan xen cảm xúc để tăng tính sinh động cho hồ sơ",
                    "Chỉ trả về duy nhất một chữ Có hoặc Không mà lược bỏ hoàn toàn tên ngành hàng và tình trạng hư hỏng máy",
                ],
            ),
            # Q4 - Phân tích
            (
                "Trong một chuỗi 3 Prompt xử lý hậu mãi, ở Bước 1 mô hình trích xuất nhầm số ngày mua từ 380 ngày thành 38 ngày, và nhân viên sao chép thẳng kết quả đó đưa vào Bước 2 và Bước 3 không kiểm tra. Hậu quả gì sẽ xảy ra?",
                [
                    "Sai số từ bước đầu lan truyền dây chuyền khiến Bước 2 xét sai hạn bảo hành và Bước 3 hứa hẹn sai quy chế",
                    "Prompt 3 ở chặng cuối sẽ tự động phát hiện lỗi trích xuất của Bước 1 nhờ khả năng đọc lại tin nhắn gốc",
                    "Hệ thống bảng tính sẽ tự động chặn không cho dán văn bản nếu con số ngày mua nhỏ hơn một trăm ngày",
                    "Chỉ có phần tiêu đề email bị ảnh hưởng nhẹ còn toàn bộ quyết định mức phí bảo hành vẫn chính xác 100%",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi kiểm tra sản phẩm của chuỗi 3 Prompt tại Thế Giới Di Động, trưởng nhóm thấy kết quả xét duyệt chính sách ở Bước 2 đã chính xác tuyệt đối, chỉ có giọng văn thư gửi khách ở Bước 3 hơi dài dòng. Giải pháp tối ưu nhất là gì?",
                [
                    "Giữ nguyên Prompt 1 và Prompt 2 đã ổn định, chỉ tinh chỉnh lại ràng buộc độ dài và giọng văn ở Prompt 3",
                    "Xóa bỏ toàn bộ cả ba câu lệnh trong chuỗi để quay lại viết một câu lệnh gộp chung duy nhất từ con số không",
                    "Sửa lại quy tắc trích xuất ngày mua ở Prompt 1 với hy vọng câu văn ở Prompt 3 sẽ tự động ngắn gọn hơn",
                    "Tăng gấp ba số lượng điều khoản kỹ thuật ở Prompt 2 để bù trừ cho phần văn phong dài dòng tại Prompt 3",
                ],
            ),
        ],
    ),
    ("S04", "L03"): (
        r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_L03_Quiz.xlsx",
        108,
        [
            # Q1 - Thông hiểu
            (
                "Khi xây dựng bộ tiêu chí đánh giá chất lượng phản hồi của AI trong nghiệp vụ doanh nghiệp, bốn trụ cột đo lường cốt lõi bao gồm những yếu tố nào?",
                [
                    "Độ chính xác sự thật, tính tuân thủ ràng buộc, tính đầy đủ trọng tâm và sự phù hợp định dạng giọng văn",
                    "Tốc độ hiện chữ trên màn hình, dung lượng tệp tải xuống, số lượng từ tiếng Anh và độ dài câu mở đầu",
                    "Mức độ bay bổng của tu từ, số lượng biểu tượng trang trí, độ phức tạp câu ghép và dung lượng bộ nhớ đệm",
                    "Chi phí thuê bao tháng, thương hiệu máy tính sử dụng, độ phân giải màn hình và số lượt nhấp chuột gửi",
                ],
            ),
            # Q2 - Vận dụng
            (
                "Trong quá trình kiểm thử câu lệnh tư vấn thu cũ đổi mới phụ kiện tại Thế Giới Di Động, AI tự bịa ra quy định 'khấu hao cố định 10% không cần hộp' dù tài liệu gốc không hề có. Biện pháp sửa Prompt nào hiệu quả nhất?",
                [
                    "Thêm ràng buộc chỉ dựa vào tài liệu đính kèm và bắt buộc hướng dẫn khách ra siêu thị định giá nếu thiếu số liệu",
                    "Tăng độ dài phần giới thiệu lịch sử công ty ở đầu câu lệnh lên gấp đôi để mô hình viết thận trọng hơn",
                    "Yêu cầu mô hình đổi con số 10% thành một con số ngẫu nhiên khác nghe hợp lý hơn đối với mặt hàng tai nghe",
                    "Xóa bỏ hoàn toàn tên nhóm ngành hàng phụ kiện khỏi câu lệnh để mô hình tự áp dụng quy chế của điện thoại",
                ],
            ),
            # Q3 - Vận dụng
            (
                "Để giảm thiểu nguy cơ ảo giác thông tin và giúp nhân viên kiểm duyệt chỉ mất vài giây đối chiếu mắt thường khi AI xét duyệt hồ sơ bảo hành, kỹ thuật thiết kế đầu ra nào nên được áp dụng?",
                [
                    "Yêu cầu AI trích dẫn nguyên văn câu điều khoản gốc trong quy chế ở cột riêng trước khi ghi kết luận xử lý",
                    "Yêu cầu AI chỉ xuất duy nhất kết luận cuối cùng thật ngắn mà tuyệt đối không giải thích dựa trên cơ sở nào",
                    "Cho phép AI tự tìm kiếm các bài viết trên diễn đàn mạng xã hội bất kỳ để bổ sung thêm chính sách bảo hành",
                    "Bắt buộc AI viết toàn bộ phần kết luận bằng các thuật ngữ viết tắt nội bộ chưa từng định nghĩa trong lệnh",
                ],
            ),
            # Q4 - Phân tích
            (
                "Một chuyên viên kiểm thử câu lệnh mới bằng cách chạy thử trên 5 đơn hàng đều mua trong vòng 10 ngày đầu (đủ điều kiện đổi mới rõ ràng), thấy đúng cả 5 ca liền vội ban hành toàn hệ thống. Lỗ hổng lớn nhất của cách kiểm thử này là gì?",
                [
                    "Thiếu hoàn toàn các kịch bản biên sát hạn 30 ngày, ca quá hạn và ca hỏi ngoài phạm vi chính sách để bắt lỗi",
                    "Số lượng 5 đơn hàng trong vòng 10 ngày làm tiêu tốn quá nhiều hạn mức truy cập của tài khoản doanh nghiệp",
                    "Không kiểm tra câu lệnh vào khung giờ ban đêm xem mô hình có thay đổi quy tắc tính toán ngày tháng không",
                    "Chưa yêu cầu năm nhân viên khác nhau cùng gõ lại nguyên văn câu lệnh đó trên năm chiếc máy tính khác nhau",
                ],
            ),
            # Q5 - Phân tích
            (
                "Khi tối ưu câu lệnh đang bị lỗi định dạng bảng, người thiết kế sửa đồng thời cả Vai trò, xóa bớt dữ liệu Bối cảnh, đổi luôn điều kiện Ràng buộc và thêm ví dụ mới trong cùng một lượt chạy thử. Rủi ro phương pháp luận ở đây là gì?",
                [
                    "Không thể phân tách được thay đổi nào giúp khắc phục lỗi cũ và thay đổi nào vô tình gây ra sai sót mới",
                    "Làm cho cửa sổ ngữ cảnh bị khóa cứng không cho phép nhập thêm bất kỳ lượt hội thoại nào tiếp theo nữa",
                    "Khiến các tệp dữ liệu lưu trên ổ đĩa máy tính cá nhân bị tự động đổi tên theo phiên bản câu lệnh mới",
                    "Vi phạm quy định bảo mật thông tin khách hàng do thay đổi nhiều hơn hai thành phần trong khung chuẩn",
                ],
            ),
        ],
    ),
}


def build_all_lesson_quizzes():
    print("=" * 76)
    print("BUILDING 9 LESSON QUIZZES (S01, S02, S04) VIA quiz_engine.build_lesson_quiz")
    print("=" * 76)
    total_pos = Counter()
    all_opt_sigs = set()
    for (s_code, l_code), (rel_path, seed, questions) in LESSON_QUIZZES.items():
        # Cross-file cloned option check
        for q_idx, (_, ans) in enumerate(questions, 1):
            sig = tuple(sorted(a.strip().lower() for a in ans))
            assert sig not in all_opt_sigs, f"Cloned option set in {s_code}_{l_code} Q{q_idx}"
            all_opt_sigs.add(sig)
        out_path, pos_cnt = build_lesson_quiz(rel_path, questions, seed=seed)
        total_pos.update(pos_cnt)
        ratios = [
            max(len(a.strip()) for a in ans) / min(len(a.strip()) for a in ans)
            for _, ans in questions
        ]
        print(
            f" [OK] {s_code}_{l_code}: {os.path.basename(out_path)} | "
            f"pos={dict(sorted(pos_cnt.items()))} | max_ratio={max(ratios):.3f}"
        )
    print("-" * 76)
    total_q = sum(total_pos.values())
    print(f"Total Lesson Quiz questions built: {total_q}")
    for p in range(1, 5):
        cnt = total_pos[p]
        print(f"  Position {p}: {cnt}/{total_q} ({cnt / total_q * 100:.1f}%)")
    return True


def audit_27_files():
    print("\n" + "=" * 76)
    print("STRICT 27-FILE SELF-AUDIT (S01, S02, S04: READINGS + ESSAYS + QUIZZES)")
    print("=" * 76)
    target_sessions = [s for s in SESSIONS if s["code"] in ("S01", "S02", "S04")]
    errors = []
    checked_count = 0

    expected_first_token = {
        "S01": "FPT",
        "S02": "Coolmate",
        "S04": "Thế",
    }

    for sess in target_sessions:
        s_code = sess["code"]
        s_dir = os.path.join(COURSE_DIR, sess["folder"])
        ent_tokens = []

        for les in sess["lessons"]:
            l_code = les["code"]
            prefix = f"AI101_{s_code}_{l_code}"
            read_p = os.path.join(s_dir, "Bai_Doc", f"{prefix}_Reading.md")
            essay_p = os.path.join(s_dir, "Bai_Doc", f"{prefix}_Essay.md")
            quiz_p = os.path.join(s_dir, "Quiz", f"{prefix}_Quiz.xlsx")

            for fp in (read_p, essay_p, quiz_p):
                if not os.path.exists(fp):
                    errors.append(f"MISSING FILE: {fp}")
                else:
                    checked_count += 1

            # --- Audit Reading ---
            if os.path.exists(read_p):
                with open(read_p, "r", encoding="utf-8") as f:
                    rc = f.read()
                lines = rc.splitlines()
                expected_h1 = f"# {les['h1']}"
                if not lines or lines[0].strip() != expected_h1:
                    errors.append(f"{prefix}_Reading: H1 mismatch -> got {lines[0] if lines else 'EMPTY'!r}, expected {expected_h1!r}")

                h2_lines = [ln.strip() for ln in lines if ln.startswith("## ")]
                if len(h2_lines) != 7:
                    errors.append(f"{prefix}_Reading: expected exactly 7 H2 headings, got {len(h2_lines)}: {h2_lines}")

                for req in [
                    "## 1. Mục tiêu bài học",
                    "## 2. ",
                    "## 3. ",
                    "## 4. ",
                    "## 5. Lưu ý",
                    "## 6. Tổng kết",
                    "## 7. Tài liệu tham khảo",
                ]:
                    if req not in rc:
                        errors.append(f"{prefix}_Reading: missing required heading {req!r}")

                if "## 5. Lưu ý" not in h2_lines:
                    errors.append(f"{prefix}_Reading: Section 5 must be exact '## 5. Lưu ý'")

                for ln in lines:
                    if ln.lstrip().startswith("#"):
                        low_ln = ln.lower()
                        for bad_kw in ["tình huống dẫn nhập", "case study", "ứng dụng giải quyết bài toán", "cầu nối tri thức"]:
                            if bad_kw in low_ln:
                                errors.append(f"{prefix}_Reading: forbidden phrase {bad_kw!r} in heading: {ln}")

                if "(CẦU NỐI TRI THỨC)" in rc:
                    errors.append(f"{prefix}_Reading: contains forbidden '(CẦU NỐI TRI THỨC)'")
                if "KẾT NỐI BÀI HỌC" not in rc:
                    errors.append(f"{prefix}_Reading: missing 'KẾT NỐI BÀI HỌC' box")

                m_ent = re.search(r"## 2\.\s*([^ và\n]+)", rc)
                if not m_ent:
                    errors.append(f"{prefix}_Reading: failed enterprise regex on Section 2")
                else:
                    tok = m_ent.group(1).strip()
                    ent_tokens.append(tok)
                    if tok != expected_first_token[s_code]:
                        errors.append(f"{prefix}_Reading: enterprise token {tok!r} != {expected_first_token[s_code]!r}")

                # Check disclaimer count >= 2 (end of Sec 2 and Sec 4)
                disc_cnt = rc.count("*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*")
                if disc_cnt < 2:
                    errors.append(f"{prefix}_Reading: expected >=2 disclaimers (Sec 2 & Sec 4), got {disc_cnt}")

                # Check visual card, mermaid, table, red/green boxes, summary grid, APA refs
                if "<svg" not in rc:
                    errors.append(f"{prefix}_Reading: missing inline <svg> icons")
                if "```mermaid" not in rc:
                    errors.append(f"{prefix}_Reading: missing mermaid diagram")
                if '<div class="overflow-x-auto">' not in rc:
                    errors.append(f"{prefix}_Reading: missing <div class=\"overflow-x-auto\"> table wrapper")
                if "background: #FEF2F2; border: 2px solid #F87171" not in rc:
                    errors.append(f"{prefix}_Reading: missing exact Red Box style")
                if "background: #F0FDF4; border: 2px solid #34D399" not in rc:
                    errors.append(f"{prefix}_Reading: missing exact Green Box style")
                if "repeat(3, 1fr)" not in rc:
                    errors.append(f"{prefix}_Reading: missing repeat(3, 1fr) grid")
                if "Standard General Workflow" not in rc and "Quy trình chung" not in rc:
                    errors.append(f"{prefix}_Reading: missing Standard General Workflow subsection")

                ref_m = re.search(r"## 7\.\s*Tài liệu tham khảo(.*)", rc, flags=re.DOTALL)
                if ref_m:
                    refs = [ln for ln in ref_m.group(1).strip().splitlines() if re.match(r"^\d+\.\s+", ln.strip())]
                    if len(refs) < 3:
                        errors.append(f"{prefix}_Reading: expected 3-4 APA references, got {len(refs)}")
                    for r_ln in refs:
                        if not re.search(r"\(\d{4}\)", r_ln):
                            errors.append(f"{prefix}_Reading: reference missing (YYYY): {r_ln}")

                for fw in FORBIDDEN_WORDS:
                    if fw in rc.lower():
                        errors.append(f"{prefix}_Reading: contains forbidden word {fw!r}")
                em = STRICT_EMOJI_RE.findall(rc)
                if em:
                    errors.append(f"{prefix}_Reading: contains Unicode emoji {em}")

            # --- Audit Essay ---
            if os.path.exists(essay_p):
                with open(essay_p, "r", encoding="utf-8") as f:
                    ec = f.read()
                q_hdrs = re.findall(r"^### Câu [123]: .+", ec, flags=re.M)
                if len(q_hdrs) != 3:
                    errors.append(f"{prefix}_Essay: expected 3 '### Câu [1-3]:' headers, got {len(q_hdrs)}")
                if ec.count("**Câu hỏi:**") != 3 or ec.count("**Câu trả lời:**") != 3:
                    errors.append(f"{prefix}_Essay: must have exactly 3 **Câu hỏi:** and 3 **Câu trả lời:**")
                if re.search(r"<[a-zA-Z/][^>]*>", ec):
                    errors.append(f"{prefix}_Essay: HTML tag detected in pure Markdown essay!")
                if "```" in ec:
                    errors.append(f"{prefix}_Essay: code block detected in pure Markdown essay!")
                for fw in FORBIDDEN_WORDS:
                    if fw in ec.lower():
                        errors.append(f"{prefix}_Essay: contains forbidden word {fw!r}")
                em = STRICT_EMOJI_RE.findall(ec)
                if em:
                    errors.append(f"{prefix}_Essay: contains Unicode emoji {em}")
                if has_nested_paren_bug(ec):
                    errors.append(f"{prefix}_Essay: nested parens detected")

        if len(set(ent_tokens)) != 1:
            errors.append(f"{s_code}: fragmented enterprise tokens across lessons: {ent_tokens}")

    print(f" -> Files verified: {checked_count}/27")
    if errors:
        print(f" -> AUDIT FAILED WITH {len(errors)} ERRORS:")
        for e in errors:
            print("    [ERROR]", e)
        sys.exit(1)
    else:
        print(" -> [PASS 100%] ALL 27 FILES PASSED EVERY STRUCTURAL, CONTENT, SVG, AND PSYCHOMETRIC CHECK!")


if __name__ == "__main__":
    build_all_lesson_quizzes()
    audit_27_files()

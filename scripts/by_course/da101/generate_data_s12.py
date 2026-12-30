# -*- coding: utf-8 -*-
"""
generate_data_s12.py
Authoring full 45 questions for Session 12 Exit Quiz (The Coffee House - Data Storytelling).
Strict adherence to:
- 18 diff 10, 15 diff 11, 12 diff 6
- max(lens)/min(lens) <= 1.25
- 180 unique options, no distractor cloning
- Distinct explanations starting with "Đúng. Vì " and "Sai. Vì "
- Zero forbidden words, zero emojis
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
        "Trong phương pháp Kể chuyện với dữ liệu (Data Storytelling) tại The Coffee House, ba trụ cột nào kết hợp tạo nên sức mạnh thuyết phục người nghe hành động?",
        [
            "Dữ liệu chính xác (Data), Trực quan hóa chuẩn mực (Visuals) và Mạch truyện dẫn dắt hấp dẫn (Narrative)",
            "Phần mềm đồ họa đắt tiền, Giao diện bắt mắt nhiều màu sắc và Thời gian thuyết trình kéo dài liên tục nhiều giờ",
            "Ý kiến cá nhân chủ quan của diễn giả, Những câu chuyện đùa giải trí và Bảng số liệu thô chưa qua xử lý",
            "Các thuật toán trí tuệ nhân tạo bí truyền, Mã nguồn lập trình phức tạp và Biểu đồ không gian ba chiều nổi bật"
        ],
        [
            "Đúng. Vì mô hình Data Storytelling chuẩn mực của Brent Dykes chỉ ra rằng sự giao thoa giữa Data (Dữ liệu) + Visuals (Trực quan) + Narrative (Lời kể) là chìa khóa duy nhất thúc đẩy người nghe đi đến hành động.",
            "Sai. Vì phần mềm đắt tiền và nói dài dòng không tạo ra giá trị thuyết phục trong kinh doanh.",
            "Sai. Vì cảm tính chủ quan và số liệu thô lộn xộn đi ngược lại bản chất của phân tích dữ liệu chuyên nghiệp.",
            "Sai. Vì thuật toán phức tạp và biểu đồ 3D gây nhiễu nhận thức, cản trở việc truyền tải thông điệp."
        ]
    ),
    (
        10,
        "Phát biểu nào sau đây thể hiện một Quan sát bề mặt (Observation) thuần túy trong báo cáo The Coffee House, chưa đạt tới mức Phát hiện sâu sắc (Insight)?",
        [
            "Doanh thu bán hàng tại khu vực Miền Trung trong tháng 9 đã sụt giảm 18% so với tháng 8 trước đó",
            "Doanh thu giảm 18% do đối thủ tung chương trình mua 1 tặng 1 hút mất 30% khách hàng trẻ vào khung giờ chiều",
            "Cần điều chỉnh ngân sách tiếp thị số tập trung vào gói combo đồ uống kèm bánh ngọt để kéo lại lượng khách sụt giảm",
            "Hội viên Kim cương giảm tần suất đến quán vì chính sách tích điểm mới làm giảm một nửa giá trị quy đổi voucher"
        ],
        [
            "Đúng. Vì 'Doanh thu giảm 18%' chỉ đơn thuần là mô tả một sự việc đã xảy ra trên số liệu (Observation - Cái gì), chưa trả lời được câu hỏi 'Tại sao lại giảm' (Insight) và 'Cần làm gì' (Recommendation).",
            "Sai. Vì câu này đã chỉ ra nguyên nhân gốc rễ và cơ chế tác động cạnh tranh, đây là một Insight sâu sắc.",
            "Sai. Vì câu này là một Đề xuất hành động kinh doanh cụ thể (Recommendation).",
            "Sai. Vì câu này đã bóc tách được nguyên nhân hành vi khách hàng do thay đổi chính sách tích điểm."
        ]
    ),
    (
        10,
        "Để biến một quan sát bề mặt 'Tỷ lệ khách hàng rời bỏ app The Coffee House tăng lên 12%' thành một Insight có giá trị, câu hỏi phân tích nào cần được đào sâu?",
        [
            "Tại sao nhóm khách hàng đó lại rời bỏ app, họ rời bỏ sau sự kiện nào và hành vi tiêu dùng của họ đã dịch chuyển đi đâu?",
            "Làm thế nào để xóa bỏ con số 12% này khỏi bảng tính để ban giám đốc không nhìn thấy tỷ lệ rời bỏ đó nữa?",
            "Có bao nhiêu dòng code lập trình đã được sử dụng để xây dựng nên ứng dụng di động The Coffee House?",
            "Thời tiết tại thành phố Hồ Chí Minh ngày hôm nay có nhiệt độ bao nhiêu độ C và có mưa rào hay không?"
        ],
        [
            "Đúng. Vì Insight đòi hỏi phải trả lời câu hỏi căn nguyên 'Tại sao' (Root Cause) và cơ chế hành vi khách hàng đằng sau con số bề mặt 12%.",
            "Sai. Vì xóa số liệu để che giấu thực tế là vi phạm nghiêm trọng đạo đức nghề nghiệp phân tích.",
            "Sai. Vì số dòng code là thông số kỹ thuật phần mềm, không giải thích nguyên nhân khách hàng rời bỏ dịch vụ.",
            "Sai. Vì nhiệt độ hôm nay không giải thích được xu hướng khách rời bỏ ứng dụng trong dài hạn."
        ]
    ),
    (
        10,
        "Cấu trúc kể chuyện kinh doanh chuẩn mực gồm 3 phần (Storytelling Arc) được áp dụng tại The Coffee House lần lượt theo trình tự nào?",
        [
            "Bối cảnh nền tảng (Context) -> Xung đột hoặc Vấn đề nan giải (Conflict/Tension) -> Giải pháp hành động thực tế (Resolution)",
            "Đề xuất xin tăng ngân sách ngay từ đầu -> Đọc toàn bộ bảng số liệu chi tiết -> Đặt câu hỏi cho người nghe tự trả lời",
            "Khen ngợi toàn bộ các chi nhánh -> Trình bày 50 biểu đồ tròn khác nhau -> Kết thúc bằng một lời cảm ơn chung chung",
            "Chỉ trích bộ phận tiếp thị làm việc kém -> Kể một câu chuyện tiếu lâm giải trí -> Tuyên bố kết thúc buổi thuyết trình"
        ],
        [
            "Đúng. Vì cấu trúc kinh điển Context (Bối cảnh ổn định) -> Conflict (Xung đột/Vấn đề sụt giảm doanh số đe dọa mục tiêu) -> Resolution (Giải pháp dữ liệu chứng minh tháo gỡ vấn đề) tạo ra lực hút tâm lý mạnh mẽ.",
            "Sai. Vì đòi ngân sách khi chưa chứng minh vấn đề và cơ sở dữ liệu sẽ bị ban điều hành từ chối ngay lập tức.",
            "Sai. Vì khen ngợi sáo rỗng và nhồi 50 biểu đồ tròn phá vỡ hoàn toàn mạch dẫn truyện.",
            "Sai. Vì chỉ trích cá nhân và chuyện phiếm phá hủy tính xây dựng của buổi báo cáo phân tích."
        ]
    ),
    (
        10,
        "Khi đặt tiêu đề cho biểu đồ đường thể hiện doanh thu món Trà đào cam sả của The Coffee House bị giảm mạnh trong Quý 3, tiêu đề hành động (Action Title) nào chuẩn nhất?",
        [
            "Doanh thu Trà đào cam sả giảm 35% trong Q3 do thiếu hụt nguồn cung nguyên liệu đào ngâm đóng hộp",
            "Biểu đồ đường thể hiện tình hình kinh doanh của một số món đồ uống giải khát trong các tháng vừa qua",
            "Món Trà đào cam sả là một thức uống vô cùng thơm ngon và bổ dưỡng được rất nhiều bạn trẻ yêu thích",
            "Doanh thu món nước số 01 qua các quý trong năm tài chính với trục tung hiển thị đơn vị triệu đồng"
        ],
        [
            "Đúng. Vì Action Title nêu bật ngay thông điệp chính và nguyên nhân cốt lõi ('Giảm 35% do thiếu nguồn cung đào ngâm') giúp người xem nắm được kết luận trong 3 giây.",
            "Sai. Vì tiêu đề mô tả chung chung không cung cấp thông điệp kinh doanh nào cho người đọc.",
            "Sai. Vì nhận xét cảm tính về độ ngon của món ăn không phải là tiêu đề báo cáo phân tích dữ liệu.",
            "Sai. Vì tiêu đề kỹ thuật thô ('Món số 01', 'trục tung') không truyền tải được giá trị nghiệp vụ."
        ]
    ),
    (
        10,
        "Để làm giảm tải gánh nặng nhận thức (Cognitive Load) cho Ban Giám đốc The Coffee House khi nhìn vào một slide thuyết trình, nguyên tắc thiết kế nào cần tuân thủ?",
        [
            "Loại bỏ tối đa các yếu tố nhiễu thị giác không cần thiết (Chart Junk như viền đậm, lưới dày, hiệu ứng bóng mờ 3D)",
            "Chèn thêm thật nhiều hình ảnh động dạng GIF nhấp nháy liên tục vào các góc của slide để giữ sự tỉnh táo cho người xem",
            "Sử dụng đồng thời ít nhất 10 kiểu phông chữ nghệ thuật khác nhau trên cùng một trang slide báo cáo kết quả",
            "Ghi toàn bộ nội dung của bài thuyết trình thành một đoạn văn bản dài 50 dòng chữ nhỏ để người nghe tự đọc"
        ],
        [
            "Đúng. Vì loại bỏ Chart Junk (theo nguyên lý của Edward Tufte) giúp tối ưu hóa tỷ lệ Data-to-Ink ratio, hướng toàn bộ sự chú ý của người xem vào thông điệp số liệu quan trọng nhất.",
            "Sai. Vì ảnh GIF nhấp nháy gây phân tâm cực độ và làm mất tính trang nghiêm của báo cáo quản trị.",
            "Sai. Vì lạm dụng nhiều phông chữ làm slide lộn xộn, mất tính nhất quán thương hiệu.",
            "Sai. Vì nhồi nhét đoạn văn dài 50 dòng vi phạm nguyên tắc trực quan hóa, biến slide thành trang sách khó đọc."
        ]
    ),
    (
        10,
        "Khi chuẩn bị bài trình bày số liệu cho hai nhóm đối tượng: (A) Tổng Giám đốc và (B) Quản lý cửa hàng The Coffee House, sự khác biệt trọng tâm nào là đúng?",
        [
            "Tổng Giám đốc cần bức tranh tổng thể, tác động tài chính và đề xuất chiến lược; Quản lý cửa hàng cần chi tiết vận hành cụ thể",
            "Tổng Giám đốc cần xem từng hóa đơn bán lẻ chi tiết còn Quản lý cửa hàng chỉ cần xem một con số doanh thu toàn quốc",
            "Hai nhóm đối tượng này hoàn toàn giống hệt nhau về nhu cầu thông tin nên bắt buộc phải dùng chung một slide duy nhất",
            "Không cần trình bày số liệu cho Tổng Giám đốc mà chỉ cần gửi báo cáo qua ứng dụng tin nhắn ngắn trên điện thoại"
        ],
        [
            "Đúng. Vì nguyên tắc 'Biết rõ khán giả' (Know Your Audience): C-level cần bức tranh vĩ mô (Bottom line, ROI, Strategic Impact); còn cấp vận hành cần dữ liệu vi mô (thao tác ca làm, tồn kho nguyên liệu, tốc độ pha chế).",
            "Sai. Vì Tổng giám đốc không có thời gian xem từng hóa đơn lẻ, quản lý cửa hàng lại cần số liệu chi tiết của chính quán mình.",
            "Sai. Vì mỗi nhóm đối tượng có góc nhìn và thẩm quyền ra quyết định khác nhau, dùng chung 1 slide sẽ không hiệu quả.",
            "Sai. Vì Tổng giám đốc là người phê duyệt ngân sách và chiến lược, bắt buộc phải có báo cáo tóm tắt điều hành trang trọng."
        ]
    ),
    (
        10,
        "Một slide của The Coffee House hiển thị biểu đồ doanh thu theo giờ trong ngày. Kỹ thuật thị giác nào giúp người xem nhận ra ngay khung giờ vàng từ 14h đến 16h?",
        [
            "Tô màu cam thương hiệu nổi bật cho hai cột 14h–16h, các cột giờ còn lại làm chìm bằng màu xám nhạt kèm ghi chú ngắn",
            "Tô cho mỗi cột giờ một màu sắc cầu vồng khác nhau hoàn toàn để toàn bộ biểu đồ trông thật đa dạng và rực rỡ sắc màu",
            "Vẽ một mũi tên nhấp nháy khổng lồ chỉ thẳng vào giữa màn hình máy chiếu và phát ra âm thanh báo động còi hú",
            "Xóa bỏ hoàn toàn toàn bộ các cột giờ khác trong ngày và chỉ giữ lại duy nhất hai cột của khung giờ 14h và 16h"
        ],
        [
            "Đúng. Vì kỹ thuật sử dụng thuộc tính tiền chú ý (Preattentive Attributes): dùng màu nhấn (Accent color) trên nền màu trung tính (Muted gray) dẫn dắt mắt người nhìn thẳng vào vùng trọng tâm trong 1 giây.",
            "Sai. Vì dùng màu cầu vồng khiến mọi cột đều tranh giành sự chú ý, triệt tiêu hoàn toàn điểm nhấn thị giác.",
            "Sai. Vì âm thanh còi hú và mũi tên khổng lồ làm buổi thuyết trình trở nên lố bịch, thiếu tính chuyên nghiệp.",
            "Sai. Vì xóa các giờ khác làm mất đi bối cảnh so sánh để chứng minh tại sao 14h–16h lại là khung giờ vàng."
        ]
    ),
    (
        10,
        "Trong phân tích The Coffee House, mối quan hệ giữa 'Nhiệt độ ngoài trời tăng cao' và 'Doanh số món Cà phê đá xay tăng mạnh' là mối quan hệ thuộc dạng nào?",
        [
            "Mối quan hệ nhân quả có cơ chế hợp lý (Causation): thời tiết nóng nực thúc đẩy nhu cầu giải khát bằng đồ uống lạnh",
            "Mối quan hệ ngẫu nhiên vô nghĩa hoàn toàn do sự trùng hợp tình cờ của thuật toán thu thập số liệu trên máy tính",
            "Do nhân viên pha chế của quán tự ý hạ giá bán món đá xay xuống còn 0 đồng mỗi khi nhìn thấy trời có nắng gắt",
            "Mối quan hệ ngược chiều vì thời tiết càng nóng thì khách hàng càng có xu hướng uống nhiều cà phê nóng nguyên chất"
        ],
        [
            "Đúng. Vì có cơ chế sinh học và tâm lý học hành vi trực tiếp: nhiệt độ cao làm cơ thể khát nước và có nhu cầu hạ nhiệt, dẫn tới việc gọi đồ uống đá xay giải khát mát lạnh (Quan hệ nhân quả thật).",
            "Sai. Vì đây là hành vi tiêu dùng có quy luật rõ ràng trong ngành F&B, không phải trùng hợp ngẫu nhiên.",
            "Sai. Vì giá bán niêm yết cố định, nhân viên không tự hạ giá về 0 đồng.",
            "Sai. Vì thời tiết nóng làm giảm nhu cầu đồ uống nóng, không có chuyện uống nhiều cà phê nóng hơn."
        ]
    ),
    (
        10,
        "Khi trình bày đề xuất 'Triển khai chương trình Đăng ký hội viên tháng (Subscription Pass) cho The Coffee House', yếu tố định lượng nào bắt buộc phải có để thuyết phục Giám đốc Tài chính?",
        [
            "Dự báo tác động tài chính rõ ràng: Doanh thu định kỳ tăng thêm, Chi phí chiết khấu phát sinh và Thời gian hoàn vốn dự án",
            "Danh sách các bài hát acoustic đang thịnh hành nhất được bật tại các quán cà phê của The Coffee House trong tuần qua",
            "Lời cam kết chắc chắn bằng miệng rằng chương trình này sẽ giúp công ty trở thành thương hiệu số một thế giới trong 1 tháng",
            "Bộ sưu tập các mẫu thiết kế áo thun đồng phục mới của nhân viên pha chế được may bằng chất liệu vải thun thoáng mát"
        ],
        [
            "Đúng. Vì Giám đốc Tài chính (CFO) luôn quan tâm tới bài toán hiệu quả vốn: Dòng tiền tăng thêm (Incremental Revenue), Chi phí biên (Marginal Cost), Tỷ suất lợi nhuận ròng và Điểm hoàn vốn (Payback Period).",
            "Sai. Vì danh sách bài hát là thông tin giải trí, không trả lời bài toán tài chính của dự án thẻ hội viên.",
            "Sai. Vì hứa suông bằng miệng không có số liệu mô hình hóa tài chính sẽ bị từ chối ngay lập tức.",
            "Sai. Vì mẫu áo thun là việc của phòng nhân sự/vận hành, không chứng minh được tính khả thi kinh tế của gói Subscription."
        ]
    ),
    (
        10,
        "Để nhấn mạnh mức độ khẩn cấp của việc tỷ lệ khách quay lại (Retention) tại The Coffee House giảm từ 40% xuống 22%, cách diễn đạt nào tạo động lực hành động mạnh mẽ nhất?",
        [
            "Chúng ta đang mất đi 18.000 khách quen mỗi tháng, tương đương thiệt hại 1,2 tỷ đồng doanh thu định kỳ nếu không can thiệp ngay",
            "Tỷ lệ quay lại của khách hàng có chút biến động giảm nhẹ theo quy luật tự nhiên của vũ trụ bao la và không đáng lo ngại",
            "Tất cả các con số thống kê này đều là số liệu ảo do phần mềm máy tính tự tạo ra nên chúng ta cứ bình tĩnh không cần làm gì",
            "Thực tế khách hàng không hề giảm đi mà họ chỉ đang tạm thời đi du lịch nước ngoài trong vài tháng rồi sẽ quay trở lại quán"
        ],
        [
            "Đúng. Vì quy đổi tỷ lệ phần trăm trừu tượng (18%) sang số lượng khách cụ thể (18.000 người) và tổn thất tiền mặt định kỳ (1,2 tỷ/tháng) lượng hóa trực diện nỗi đau tài chính, thúc đẩy hành động tức thì.",
            "Sai. Vì nói giảm nói tránh xem nhẹ vấn đề sẽ làm mất đi tính khẩn cấp của việc sửa đổi chính sách giữ chân khách.",
            "Sai. Vì phủ nhận số liệu thực tế là thái độ vô trách nhiệm trong quản trị.",
            "Sai. Vì suy diễn khách đi du lịch nước ngoài là ngụy biện phi lý, trốn tránh thực trạng khách chuyển sang đối thủ."
        ]
    ),
    (
        10,
        "Khi thiết kế biểu đồ so sánh doanh số 6 dòng đồ uống tại The Coffee House, tại sao việc sắp xếp các thanh ngang theo thứ tự Doanh thu giảm dần lại tốt hơn để thứ tự chữ cái?",
        [
            "Giúp mắt người đọc quét ngay từ trên xuống dưới nhận diện tức thì đâu là món bán chạy nhất và đâu là món bán chậm nhất",
            "Vì thứ tự chữ cái trong tiếng Việt bị cấm sử dụng trong các báo cáo kinh doanh của ngành dịch vụ ăn uống và nhà hàng",
            "Vì sắp xếp giảm dần sẽ làm cho doanh số thực tế của các món bán chậm tự động tăng thêm hai mươi phần trăm trong tháng sau",
            "Vì nếu sắp xếp theo thứ tự chữ cái thì phần mềm Google Sheets sẽ tự động xóa mất tên của các món có chữ cái bắt đầu bằng chữ T"
        ],
        [
            "Đúng. Vì sắp xếp giảm dần (Rank-ordered) tối ưu hóa tốc độ nhận thức thị giác, người đọc không phải tự dò tìm và so sánh độ dài từng thanh ngang lộn xộn để xác định thứ bậc.",
            "Sai. Vì không có quy định nào cấm sắp xếp theo chữ cái, chỉ là sắp xếp chữ cái kém hiệu quả phân tích hơn.",
            "Sai. Vì cách sắp xếp trên biểu đồ không làm thay đổi doanh số bán hàng ngoài đời thực.",
            "Sai. Vì phần mềm không tự ý xóa dữ liệu của các từ bắt đầu bằng chữ T."
        ]
    ),
    (
        10,
        "Nguyên tắc 'Một biểu đồ - Một thông điệp chính' (One Chart, One Key Takeaway) mang lại lợi ích cốt lõi nào cho buổi thuyết trình dữ liệu tại The Coffee House?",
        [
            "Giúp người nghe không bị phân tâm, hiểu ngay luận điểm trọng tâm mà diễn giả muốn truyền tải và dễ dàng thảo luận giải pháp",
            "Làm cho buổi thuyết trình kéo dài thêm được nhiều tiếng đồng hồ để chứng minh người thuyết trình đã làm việc rất chăm chỉ",
            "Giúp người thuyết trình không cần phải chuẩn bị bài trước vì chỉ cần đọc to từng con số có trên màn hình máy chiếu là đủ",
            "Bắt buộc toàn bộ người tham gia cuộc họp phải đồng ý một trăm phần trăm với mọi ý kiến đề xuất của người phân tích dữ liệu"
        ],
        [
            "Đúng. Vì một biểu đồ tập trung vào một thông điệp cốt lõi giúp thông điệp sắc bén, khán giả nắm bắt ngay trọng tâm mà không phải tự giải mã một mớ thông tin hỗn độn.",
            "Sai. Vì mục tiêu thuyết trình là cô đọng, súc tích và tiết kiệm thời gian của các cấp quản lý, không phải nói kéo dài giờ.",
            "Sai. Vì thông điệp sắc nét đòi hỏi người thuyết trình phải chuẩn bị và gọt giũa kỹ lưỡng hơn rất nhiều.",
            "Sai. Vì mục đích là tạo cơ sở dữ liệu minh bạch để thảo luận, không thể ép buộc người khác đồng ý vô điều kiện."
        ]
    ),
    (
        10,
        "Khi đưa một bảng số liệu thô gồm 15 cột và 50 dòng lên slide trình bày cho lãnh đạo The Coffee House, phản ứng thường gặp nhất của người nghe là gì?",
        [
            "Bị quá tải thị giác (Eye glaze), ngừng lắng nghe người nói để cố gắng đọc các con số li ti hoặc bỏ qua hoàn toàn nội dung slide",
            "Tất cả mọi người sẽ đồng loạt đứng dậy vỗ tay khen ngợi vì bảng số liệu thể hiện khối lượng công việc vô cùng khổng lồ",
            "Lãnh đạo sẽ lập tức ký duyệt giải ngân toàn bộ số tiền đề xuất mà không cần hỏi thêm bất kỳ một câu hỏi chất vấn nào",
            "Người nghe sẽ tự động hiểu hết toàn bộ ý đồ phân tích chỉ trong vòng đúng một giây đầu tiên nhìn lên màn hình máy chiếu"
        ],
        [
            "Đúng. Vì bảng ma trận dày đặc số nhỏ (Spreadsheet on a slide) gây tê liệt thị giác; người nghe không biết nhìn vào đâu và mắt mải đọc số sẽ ngắt kết nối với lời nói của diễn giả.",
            "Sai. Vì người nghe sẽ cảm thấy mệt mỏi và thất vọng trước cách trình bày thiếu chọn lọc, không có chuyện vỗ tay khen ngợi.",
            "Sai. Vì khi chưa hiểu rõ bản chất vấn đề, lãnh đạo không bao giờ mạo hiểm ký duyệt ngân sách.",
            "Sai. Vì bảng số liệu phức tạp không thể hiểu được trong 1 giây nếu không có biểu đồ trực quan dẫn đường."
        ]
    ),
    (
        10,
        "Để dẫn dắt người nghe từ bối cảnh đến hành động trong báo cáo The Coffee House, cách chuyển tiếp (Transition) nào giữa hai slide tạo sự liền mạch mượt mà nhất?",
        [
            "Nhắc lại phát hiện cốt lõi ở slide trước và đặt ra câu hỏi mở đầu làm tiền đề dẫn vào nội dung giải pháp của slide tiếp theo",
            "Bấm chuyển slide thật nhanh và yêu cầu người nghe không được hỏi lại các nội dung vừa hiển thị ở các slide trước đó",
            "Tắt phụt màn hình máy chiếu trong 2 phút để người nghe nhắm mắt suy ngẫm về những con số vừa được nhìn thấy trên màn hình",
            "Chèn một slide trắng tinh hoàn toàn ở giữa hai slide và yêu cầu cả phòng họp cùng nhau hát một bài hát tập thể"
        ],
        [
            "Đúng. Vì kỹ thuật cầu nối chuyển tiếp (Verbal & Conceptual Bridge): 'Chúng ta vừa thấy khách rời bỏ app vì chính sách tích điểm bị giảm; vậy chúng ta có thể làm gì để đảo ngược xu hướng này? Mời anh chị cùng xem giải pháp ở slide tiếp theo'.",
            "Sai. Vì cấm người nghe hỏi làm mất tính tương tác và tạo cảm giác che giấu thông tin.",
            "Sai. Vì tắt máy chiếu làm đứt gãy nhịp độ cảm xúc của buổi thuyết trình chuyên nghiệp.",
            "Sai. Vì slide trắng và hát tập thể hoàn toàn không phù hợp trong bối cảnh cuộc họp kinh doanh nghiêm túc."
        ]
    ),
    (
        10,
        "Một slide thuyết trình The Coffee House có biểu đồ đường doanh thu kèm một khung ghi chú (Callout Box) trích dẫn: *'Chiến dịch Trà Xanh thất bại do hương vị quá đắng'*. Khung ghi chú này đóng vai trò gì?",
        [
            "Cung cấp bối cảnh định tính (Contextual Annotation) giải thích căn nguyên trực tiếp cho điểm rơi sụt giảm trên biểu đồ",
            "Trang trí cho màn hình bớt trống trải và chứng minh rằng người thuyết trình biết cách chèn thêm các hình vẽ khung chữ",
            "Đánh lạc hướng người xem khỏi việc doanh thu của chi nhánh đang bị sụt giảm để né tránh các câu hỏi chất vấn của cấp trên",
            "Đây là lỗi kỹ thuật do phần mềm tự động chèn các câu văn ngẫu nhiên từ mạng internet vào tệp tin trình bày bài giảng"
        ],
        [
            "Đúng. Vì chú thích bối cảnh (Callout Annotation) kết nối dữ liệu định lượng (điểm rơi doanh thu) với dữ kiện định tính (feedback hương vị), giúp biểu đồ tự mang sức mạnh kể chuyện mà không cần giải thích dài dòng.",
            "Sai. Vì chú thích phục vụ mục đích truyền tải thông tin, không phải để trang trí chống trống.",
            "Sai. Vì chú thích trung thực làm rõ nguyên nhân chứ không đánh lạc hướng.",
            "Sai. Vì đây là chủ đích thiết kế của người phân tích, không phải lỗi phần mềm."
        ]
    ),
    (
        10,
        "Khi kết thúc bài thuyết trình Kể chuyện với dữ liệu tại The Coffee House, slide cuối cùng (Closing Slide) chuẩn mực nhất nên hiển thị nội dung gì?",
        [
            "Tóm tắt 3 Đề xuất hành động trọng tâm (Action Plan) kèm Người phụ trách (Owner) và Mốc thời gian hoàn thành (Timeline)",
            "Một bức tranh hoạt hình vui nhộn kèm dòng chữ 'Cảm ơn đã chú ý lắng nghe' to tướng chiếm trọn toàn bộ màn hình trình chiếu",
            "Danh sách họ và tên của toàn bộ bạn bè thân thiết của người thuyết trình kèm lời chúc mừng sinh nhật vui vẻ ấm áp",
            "Để một màn hình đen tuyền hoàn toàn và không nói thêm bất kỳ lời nào rồi lẳng lặng rời khỏi phòng họp của ban giám đốc"
        ],
        [
            "Đúng. Vì slide kết thúc kinh doanh (Call to Action Slide) phải đọng lại việc cần làm tiếp theo: Ai làm gì, Khi nào xong (Action Items with Owners & Deadlines) để biến dữ liệu thành kết quả thực tế.",
            "Sai. Vì slide 'Cảm ơn đã chú ý lắng nghe' là cơ hội bị lãng phí nhất trong thuyết trình kinh doanh (Lost Opportunity for Action).",
            "Sai. Vì thông tin bạn bè và sinh nhật hoàn toàn lạc quẻ, phi học thuật trong cuộc họp công ty.",
            "Sai. Vì màn hình đen và rời đi im lặng là hành vi thiếu lịch sự, thiếu tính chuyên nghiệp."
        ]
    ),
    (
        10,
        "Để đảm bảo tính trung thực học thuật trong bài trình bày The Coffee House, cách thức nào cần được thực hiện khi đưa ra các con số thống kê?",
        [
            "Ghi rõ nguồn dữ liệu (Data Source), Phạm vi thời gian thu thập và Kích thước mẫu khảo sát ở góc nhỏ chân trang (Footnote)",
            "Chỉ trích dẫn các con số có lợi cho ý kiến cá nhân của mình và giấu kín toàn bộ các con số phản ánh mặt tiêu cực yếu kém",
            "Làm tròn toàn bộ các con số lên gấp đôi để bài thuyết trình có sức hút mạnh mẽ và tạo cảm giác ấn tượng hơn cho người nghe",
            "Không bao giờ ghi nguồn dữ liệu vì người nghe chỉ cần tin tưởng tuyệt đối vào uy tín cá nhân của người thuyết trình là đủ"
        ],
        [
            "Đúng. Vì chú thích chân trang (Footnote: Source, Sample Size, Timeframe) tạo lập nền tảng tin cậy học thuật vững chắc, giúp người nghe có thể kiểm chứng và bảo vệ độ tin cậy của bài phân tích.",
            "Sai. Vì chọn lọc số liệu thiên lệch (Cherry-picking) là vi phạm nghiêm trọng đạo đức phân tích dữ liệu.",
            "Sai. Vì phóng đại số liệu là hành vi gian lận thông tin doanh nghiệp.",
            "Sai. Vì thiếu nguồn dữ liệu khiến báo cáo mất đi tính khách quan và khoa học."
        ]
    ),

    # ==================== 15 CÂU PHÂN TÍCH (difficulty = 11) ====================
    (
        11,
        "Số liệu The Coffee House cho thấy: Doanh số bán bánh ngọt tăng mạnh đồng thời với số lượng phàn nàn về thái độ phục vụ của nhân viên tăng lên. Nhận định nào cảnh báo bẫy ngụy biện?",
        [
            "Tương quan không đồng nghĩa với Nhân quả (Correlation does not imply Causation): Cả hai cùng tăng do lượng khách vào quán quá đông gây quá tải",
            "Khách hàng ăn nhiều bánh ngọt có lượng đường trong máu tăng cao khiến họ trở nên cáu kỉnh và hay phàn nàn nhân viên vô cớ",
            "Cần cấm bán toàn bộ các sản phẩm bánh ngọt ngay lập tức để chấm dứt triệt để tình trạng khách hàng phàn nàn về thái độ nhân viên",
            "Nhân viên bán bánh ngọt luôn cố tình phục vụ chậm chạp để buộc khách hàng phải đứng chờ đợi lâu hơn trước quầy thanh toán"
        ],
        [
            "Đúng. Vì đây là bẫy ngụy biện yếu tố thứ ba (Confounding Variable / Lurking Factor): Giờ cao điểm đông khách làm tăng doanh số bán bánh, đồng thời sự quá tải khiến nhân viên phục vụ chậm dẫn tới nhiều phàn nàn, chứ bánh ngọt không gây ra phàn nàn.",
            "Sai. Vì suy diễn lượng đường làm cáu kỉnh là suy đoán thiếu căn cứ khoa học hành vi tiêu dùng.",
            "Sai. Vì cấm bán bánh ngọt sẽ làm mất doanh thu mà không giải quyết được vấn đề thiếu nhân sự giờ cao điểm.",
            "Sai. Vì nhân viên không có động cơ cố tình phục vụ chậm để bị khách phàn nàn."
        ]
    ),
    (
        11,
        "Một báo cáo The Coffee House sử dụng biểu đồ cột nhưng cắt cụt trục tung (trục Y bắt đầu từ mốc 80 thay vì mốc 0) để phóng đại mức chênh lệch nhỏ giữa hai quý. Phân tích tác hại đạo đức dữ liệu?",
        [
            "Bóp méo nhận thức thị giác (Visual Distortion): đánh lừa mắt người xem rằng mức chênh lệch nhỏ như một sự tăng trưởng vượt bậc",
            "Đây là kỹ thuật đồ họa tiêu chuẩn bắt buộc phải áp dụng trong mọi bài thuyết trình để tạo sự hào hứng cho ban lãnh đạo công ty",
            "Giúp tiết kiệm 90% diện tích màn hình máy chiếu và làm cho hình ảnh hiển thị có độ phân giải sắc nét hơn bình thường gấp 10 lần",
            "Không gây ra bất kỳ tác hại nào vì người nghe chỉ cần đọc con số ghi trên nhãn là có thể tự điều chỉnh lại nhận thức của mình"
        ],
        [
            "Đúng. Vì mắt người so sánh biểu đồ cột dựa trên chiều dài thanh (Bar length); cắt cụt trục Y làm một cột dài gấp đôi cột kia dù số liệu thực tế chỉ chênh nhau vài phần trăm, đây là thủ thuật thao túng thị giác (Misleading Chart) phi đạo đức.",
            "Sai. Vì chuẩn mực quốc tế cấm cắt cụt trục tung của biểu đồ cột (Bar chart baseline must be zero).",
            "Sai. Vì cắt trục Y không tiết kiệm diện tích và không làm tăng độ phân giải hình ảnh.",
            "Sai. Vì trực giác thị giác tác động mạnh hơn nhãn số, người xem sẽ bị ấn tượng sai lệch trước khi kịp đọc số."
        ]
    ),
    (
        11,
        "Tại The Coffee House, khi phân tích nhóm khách hàng rời bỏ (Churned Customers), chuyên viên phát hiện 70% khách rời bỏ chỉ đến quán vào buổi tối. Insight sâu sắc nào giúp định hình giải pháp?",
        [
            "Buổi tối quán quá đông, không gian ồn ào và thiếu ổ cắm sạc điện thoại làm mất đi trải nghiệm làm việc/gặp gỡ của nhóm khách này",
            "Nhóm khách hàng này sợ bóng tối nên khi mặt trời lặn họ không muốn tiếp tục ngồi tại quán cà phê để thưởng thức đồ uống nữa",
            "Cần đóng cửa toàn bộ các quán cà phê The Coffee House từ 18 giờ tối mỗi ngày để không còn khách hàng nào rời bỏ vào buổi tối",
            "Do ban đêm nhân viên pha chế của quán đã sử dụng nguyên liệu cà phê giả khiến cho chất lượng đồ uống bị suy giảm nghiêm trọng"
        ],
        [
            "Đúng. Vì khảo sát thực tế cho thấy khách buổi tối cần không gian yên tĩnh và tiện ích (wifi mạnh, ổ cắm làm việc); việc quá tải và ồn ào vào ban đêm khiến họ chuyển sang các quán cà phê khác có không gian phù hợp hơn.",
            "Sai. Vì lý do sợ bóng tối là suy diễn ngô nghê, phi thực tế.",
            "Sai. Vì đóng cửa buổi tối làm mất đi một trong hai khung giờ doanh thu lớn nhất của quán.",
            "Sai. Vì chuỗi sử dụng nguyên liệu chuẩn đồng nhất, không có chuyện dùng cà phê giả vào ban đêm."
        ]
    ),
    (
        11,
        "Một nhà phân tích trình bày trước Ban Giám đốc The Coffee House với 40 trang slide ngập tràn công thức hồi quy tuyến tính và kiểm định giả thuyết p-value. Tại sao bài trình bày bị coi là thất bại?",
        [
            "Mắc bẫy 'Kể câu chuyện về công cụ thay vì kể câu chuyện về kinh doanh': khán giả C-level chỉ quan tâm đến giá trị hành động, không quan tâm công thức",
            "Vì các công thức toán học và giá trị p-value chỉ được phép sử dụng trong các cơ quan nghiên cứu y tế chứ không dùng trong kinh tế",
            "Vì phần mềm Google Slides không hỗ trợ tính năng hiển thị các công thức toán học trên màn hình máy chiếu của phòng họp công ty",
            "Vì bài thuyết trình chưa đủ dài, đáng lẽ chuyên viên phải chuẩn bị ít nhất 100 trang slide thì ban giám đốc mới đánh giá cao"
        ],
        [
            "Đúng. Vì lãnh đạo cấp cao cần nghe: 'Vấn đề là gì? Thiệt hại bao nhiêu? Đề xuất giải pháp gì? ROI thế nào?'; phơi bày chi tiết kỹ thuật hàn lâm (Model architecture, p-value) là sai lệch đối tượng người nghe.",
            "Sai. Vì thống kê ứng dụng rộng rãi trong kinh tế học, nhưng phải được chuyển hóa thành ngôn ngữ kinh doanh khi báo cáo lãnh đạo.",
            "Sai. Vì vấn đề không nằm ở phần mềm mà nằm ở tư duy định hướng người nghe.",
            "Sai. Vì 40 slide đã quá tải, tăng lên 100 slide càng làm thất bại nặng nề hơn."
        ]
    ),
    (
        11,
        "Trong một câu chuyện dữ liệu, vai trò của phần 'Xung đột / Mâu thuẫn' (Conflict/Tension) đóng vai trò quyết định như thế nào đối với tâm lý người nghe?",
        [
            "Tạo ra cảm giác cấp bách (Sense of Urgency) và làm nổi bật khoảng trống giữa Hiện trạng thực tế với Mục tiêu mong muốn của tổ chức",
            "Làm cho người nghe cảm thấy lo lắng sợ hãi tột cùng để họ lập tức bỏ chạy ra khỏi phòng họp của ban giám đốc công ty",
            "Gây chia rẽ nội bộ và kích động sự thù hằn tranh cãi giữa các phòng ban trong toàn thể nhân viên của The Coffee House",
            "Phần xung đột chỉ có tác dụng kéo dài thời gian thuyết trình cho đủ số phút được ban tổ chức cuộc thi quy định trước đó"
        ],
        [
            "Đúng. Vì Tension/Conflict chính là động lực thúc đẩy hành động: nó chỉ ra nguy cơ sụt giảm, sự thụt lùi so với đối thủ hoặc khoảng cách so với KPI, tạo ra động lực tâm lý bức thiết đòi hỏi phải có giải pháp tháo gỡ.",
            "Sai. Vì mục đích là tạo động lực giải quyết vấn đề có tính xây dựng, không phải gây hoảng loạn phi lý.",
            "Sai. Vì câu chuyện dữ liệu gắn kết đội ngũ cùng giải bài toán chung, không kích động thù hằn nội bộ.",
            "Sai. Vì Conflict là thành tố cấu trúc cốt lõi, không phải công cụ câu giờ."
        ]
    ),
    (
        11,
        "Để chứng minh giải pháp 'Nâng cấp chính sách Hội viên' thực sự có hiệu quả chứ không phải do biến động ngẫu nhiên, phương pháp phân tích thực nghiệm nào có sức nặng nhất?",
        [
            "Thực hiện thử nghiệm A/B Testing trên 2 nhóm cửa hàng tương đồng: Nhóm A áp dụng chính sách mới, Nhóm B giữ chính sách cũ làm nhóm đối chứng",
            "Hỏi ý kiến của 3 người bạn thân của chuyên viên phân tích xem họ có cảm thấy chính sách mới của The Coffee House hấp dẫn hay không",
            "Tự động gửi email chúc mừng tới toàn bộ khách hàng và khẳng định rằng chính sách mới chắc chắn sẽ thành công rực rỡ một trăm phần trăm",
            "Chỉ áp dụng chính sách mới tại duy nhất một quán cà phê trong vòng đúng 2 giờ đồng hồ rồi vội vã đưa ra kết luận cho toàn chuỗi"
        ],
        [
            "Đúng. Vì thử nghiệm A/B Testing có nhóm đối chứng (Control Group vs Treatment Group) giúp loại trừ các biến số ngoại cảnh (như thời tiết, mùa vụ, kinh tế vĩ mô), chứng minh mối quan hệ nhân quả thực sự của chính sách.",
            "Sai. Vì hỏi 3 người bạn thân là mẫu quá nhỏ và mang tính thiên vị cá nhân (Selection Bias).",
            "Sai. Vì gửi email chúc mừng suông không chứng minh được hiệu quả định lượng.",
            "Sai. Vì thử nghiệm 2 giờ ở 1 quán có cỡ mẫu quá nhỏ và khung giờ không đại diện, không có ý nghĩa thống kê."
        ]
    ),
    (
        11,
        "Một slide báo cáo hiển thị biểu đồ tròn có tới 14 lát cắt với các gam màu gần giống nhau. Phân tích điểm nghẽn nhận thức thị giác của thiết kế này?",
        [
            "Vi phạm giới hạn bộ nhớ ngắn hạn của con người (7±2 đơn vị thông tin), buộc mắt phải liên tục nhảy qua lại giữa biểu đồ và chú giải màu sắc",
            "Biểu đồ tròn 14 lát cắt là chuẩn mực thiết kế tối ưu nhất được khuyến khích sử dụng trong toàn bộ các báo cáo tài chính quốc tế",
            "Giúp người xem rèn luyện thị lực và khả năng phân biệt các sắc độ màu sắc tinh vi trong điều kiện ánh sáng phòng họp yếu",
            "Không có điểm nghẽn nào vì số lượng lát cắt càng nhiều thì càng chứng minh dữ liệu kinh doanh của quán phong phú và đa dạng"
        ],
        [
            "Đúng. Vì định luật Miller (7±2) chỉ ra rằng não người chỉ xử lý tốt 5–7 nhóm thông tin cùng lúc; 14 lát cắt gây quá tải nhận thức, khó so sánh góc/diện tích và buộc mắt tra cứu Legend mệt mỏi.",
            "Sai. Vì chuẩn mực quốc tế khuyến cáo biểu đồ tròn chỉ nên có tối đa 4–5 lát cắt.",
            "Sai. Vì phòng họp kinh doanh không phải nơi kiểm tra thị lực mắt.",
            "Sai. Vì nhiều lát cắt li ti làm giảm mạnh khả năng truyền đạt thông tin của biểu đồ."
        ]
    ),
    (
        11,
        "Khi diễn giải chỉ số NPS (Net Promoter Score) của The Coffee House tăng từ +15 lên +35, phân tích kinh doanh nào kết nối chỉ số này với sức khỏe tài chính?",
        [
            "Số lượng khách hàng ủng hộ trung thành (Promoters) tăng lên sẽ tự nhiên giới thiệu thêm bạn bè (Word-of-Mouth), giúp giảm CAC và tăng LTV bền vững",
            "Chỉ số NPS tăng chứng minh rằng nhân viên pha chế của quán đã được nhận đầy đủ một trăm phần trăm tiền thưởng lương tháng thứ 13",
            "NPS tăng là dấu hiệu cho thấy các đối thủ cạnh tranh trên thị trường đã đồng loạt phá sản và đóng cửa toàn bộ các quán cà phê",
            "Không có mối liên hệ nào vì NPS chỉ là con số điểm số ảo để khen thưởng tinh thần chứ không tác động đến dòng tiền của doanh nghiệp"
        ],
        [
            "Đúng. Vì nhóm Promoters (chấm 9–10 điểm) có tỷ lệ mua lại cao hơn, chi tiêu giỏ hàng lớn hơn và đóng vai trò đại sứ thương hiệu miễn phí qua truyền miệng (Organic Referral), kéo chi phí CAC giảm và tăng trưởng doanh thu tự nhiên.",
            "Sai. Vì NPS đo lường sự hài lòng của khách hàng, không đo lường lương thưởng nhân viên.",
            "Sai. Vì NPS của quán tăng không đồng nghĩa đối thủ phá sản.",
            "Sai. Vì NPS liên kết trực tiếp với tỷ lệ giữ chân khách hàng và tăng trưởng dòng tiền doanh nghiệp."
        ]
    ),
    (
        11,
        "Một đồ thị The Coffee House cho thấy lượng khách mua mang đi (Take-away) tăng vọt vào ngày mưa bão. Nếu chuyên viên kết luận 'Mưa bão là thời cơ vàng để mở thêm nhiều quán mới', ngụy biện ở đâu?",
        [
            "Ngụy biện ngoại suy phi lý: Nhu cầu đặt đồ giao tận nơi tăng đột biến ngắn hạn khi thời tiết xấu không phản ánh nhu cầu bền vững để đầu tư mặt bằng cố định",
            "Kết luận hoàn toàn chính xác vì mưa bão là hiện tượng thời tiết diễn ra liên tục 365 ngày trong năm tại tất cả các tỉnh thành Việt Nam",
            "Do khách hàng thích tắm mưa nên họ sẽ rủ nhau đến trực tiếp quán cà phê để ngồi ngắm mưa bão qua cửa sổ kính của quán",
            "Do phần mềm dự báo thời tiết đã bí mật tài trợ tiền mặt cho chuỗi The Coffee House mỗi khi có áp thấp nhiệt đới xuất hiện"
        ],
        [
            "Đúng. Vì đây là hiện tượng xung đột giữa đột biến ngắn hạn (Spike due to bad weather) và quyết định đầu tư vốn dài hạn (CapEx for new stores); mở quán vật lý đòi hỏi lưu lượng khách ổn định dài hạn, không thể dựa vào vài ngày mưa.",
            "Sai. Vì thời tiết mưa bão mang tính mùa vụ cục bộ, không kéo dài quanh năm.",
            "Sai. Vì mưa bão khách đặt giao hàng tận nhà (Delivery), không phải rủ nhau ra đường tắm mưa.",
            "Sai. Vì suy diễn cơ quan thời tiết tài trợ tiền là bịa đặt phi lý."
        ]
    ),
    (
        11,
        "Để kể câu chuyện về việc tối ưu hóa thực đơn (Menu Engineering) The Coffee House, cách phân loại 4 nhóm món ăn/nước uống nào dựa trên Doanh số và Biên lãi gộp là chuẩn xác?",
        [
            "Nhóm Ngôi sao (Stars: Bán chạy, Lãi cao), Bò sữa (Lãi thấp), Câu đố (Lãi cao), Chó mực (Bán chậm, Lãi thấp)",
            "Nhóm Món ngọt, Nhóm Món mặn, Nhóm Món chua và Nhóm Món cay theo quy chuẩn hương vị ẩm thực dân gian truyền thống",
            "Nhóm Món dành cho người già, Nhóm Món dành cho trẻ em, Nhóm Món dành cho phụ nữ và Nhóm Món dành cho thú cưng",
            "Nhóm Món có màu đỏ, Nhóm Món có màu xanh, Nhóm Món có màu vàng và Nhóm Món có màu sắc trắng trong suốt"
        ],
        [
            "Đúng. Vì ma trận Menu Engineering kinh điển của Kasavana & Smith phân loại dựa trên 2 trục: Mức độ phổ biến (Sales Volume) và Khả năng sinh lời (Contribution Margin), tạo ra 4 góc phần tư chiến lược rõ ràng.",
            "Sai. Vì phân loại theo vị giác không phản ánh hiệu quả kinh doanh tài chính của thực đơn.",
            "Sai. Vì phân loại theo nhân khẩu học tùy tiện không gắn với biên lợi nhuận của từng món.",
            "Sai. Vì phân loại theo màu sắc không có giá trị quản trị doanh thu F&B."
        ]
    ),
    (
        11,
        "Khi trình bày với Hội đồng Quản trị, chuyên viên nhận thấy các thành viên đang tranh cãi gay gắt về con số tỷ lệ khách rời bỏ 15% là cao hay thấp. Kỹ thuật Data Storytelling nào tháo gỡ điểm nghẽn này?",
        [
            "Đưa ra dữ liệu so chuẩn ngành (Industry Benchmark: chuẩn ngành cà phê chuỗi là 8%) để xác lập hệ quy chiếu khách quan chung cho toàn bộ hội đồng",
            "Tuyên bố cuộc họp bị hủy bỏ ngay lập tức và đề nghị các thành viên hội đồng tự về nhà tìm kiếm thông tin trên mạng xã hội",
            "Sửa con số 15% thành con số 8% ngay trên màn hình máy chiếu để làm vừa lòng tất cả các thành viên đang có mặt trong phòng họp",
            "Yêu cầu các thành viên trong hội đồng bỏ phiếu biểu quyết dân chủ xem con số 15% là cao hay thấp theo cảm tính cá nhân"
        ],
        [
            "Đúng. Vì một con số đơn lẻ không có ý nghĩa nếu thiếu hệ quy chiếu (Benchmark); đặt con số 15% cạnh mức trung bình ngành (8%) chứng minh ngay lập tức rằng mức rời bỏ của quán đang cao gần gấp đôi chuẩn thị trường.",
            "Sai. Vì hủy cuộc họp là hành vi thiếu chuyên nghiệp và trốn tránh trách nhiệm.",
            "Sai. Vì sửa số liệu để làm đẹp là gian lận dữ liệu nghiêm trọng.",
            "Sai. Vì sự thật số liệu cần được đối chuẩn khoa học, không thể biểu quyết cảm tính."
        ]
    ),
    (
        11,
        "Trong một slide trình bày về chi phí vận hành The Coffee House, diễn giả sử dụng bảng màu đỏ cho chi phí vượt định mức và màu xanh cho chi phí tiết kiệm được. Nguyên tắc tâm lý học nào được khai thác?",
        [
            "Quy ước văn hóa và liên tưởng trực giác tự nhiên (Cultural Conventions): Màu đỏ gắn liền với cảnh báo nguy hiểm/lỗ, màu xanh gắn liền với an toàn/lãi",
            "Vì màu đỏ là màu sắc yêu thích của toàn bộ các nhà đầu tư mạo hiểm quốc tế khi rót vốn vào các công ty khởi nghiệp",
            "Vì màu xanh lá cây sẽ làm cho bóng đèn máy chiếu hoạt động bền bỉ hơn và tiết kiệm được tiền điện thắp sáng cho văn phòng",
            "Không có nguyên tắc nào vì việc chọn màu sắc hoàn toàn là do sở thích ngẫu nhiên của người thiết kế bài thuyết trình"
        ],
        [
            "Đúng. Vì quy ước thị giác (Visual Semantics / Semiotic Associations): trong kinh doanh, đỏ là cảnh báo/thâm hụt/nguy cơ, xanh lá là tăng trưởng/đạt chuẩn/an toàn; sử dụng đúng quy ước giúp khán giả hiểu ngay mà không cần giải mã.",
            "Sai. Vì đây là quy chuẩn tâm lý học nhận thức thị giác chung, không riêng nhà đầu tư mạo hiểm.",
            "Sai. Vì màu sắc trên màn hình không làm thay đổi đáng kể tuổi thọ bóng đèn máy chiếu.",
            "Sai. Vì màu sắc trong Data Storytelling phải có chủ đích chiến lược, không được chọn ngẫu nhiên."
        ]
    ),
    (
        11,
        "Một bài thuyết trình số liệu của The Coffee House có phần trình bày dữ liệu rất chuẩn xác nhưng người nghe kết thúc buổi họp bằng câu hỏi *'Vậy thì sao? Bây giờ chúng tôi phải làm gì?' (So What? Now What?)*. Sai sót cốt tử ở đâu?",
        [
            "Thiếu mắt xích Đề xuất hành động (Missing Call to Action / Recommendation): bài báo cáo chỉ dừng lại ở mô tả quá khứ mà không mở ra hướng đi tương lai",
            "Do người nghe trong phòng họp chưa uống đủ lượng cà phê cần thiết vào buổi sáng nên chưa có đủ sự tỉnh táo để hiểu bài trình bày",
            "Do chuyên viên phân tích đã quên không bật hiệu ứng âm thanh vỗ tay chúc mừng khi slide cuối cùng được hiển thị lên màn hình",
            "Do tệp bài thuyết trình chưa được đính kèm bản sao chụp căn cước công dân có công chứng của người thuyết trình vào trang cuối"
        ],
        [
            "Đúng. Vì sai lầm kinh điển của người làm dữ liệu là chỉ dừng lại ở 'What' (Chuyện gì xảy ra) mà thiếu 'So What' (Tại sao phải quan tâm) và 'Now What' (Cần hành động cụ thể gì), khiến báo cáo trở nên vô dụng đối với việc ra quyết định.",
            "Sai. Vì quy trách nhiệm cho việc người nghe chưa uống cà phê là ngụy biện lố bịch.",
            "Sai. Vì hiệu ứng âm thanh vỗ tay không tạo ra giá trị hành động cho báo cáo.",
            "Sai. Vì căn cước công dân không liên quan đến cấu trúc bài thuyết trình kinh doanh."
        ]
    ),
    (
        11,
        "Khi trình bày về chiến lược mở rộng chuỗi The Coffee House tại các tỉnh ven, chuyên viên đưa ra 3 phương án: Bảo thủ (Mở 5 quán), Trung bình (Mở 12 quán) và Đột phá (Mở 25 quán). Kỹ thuật thuyết phục nào đang được sử dụng?",
        [
            "Kỹ thuật hiệu ứng mỏ neo và đóng khung lựa chọn (Anchoring & Framing): dẫn dắt người ra quyết định cân nhắc dựa trên các kịch bản đánh đổi rõ ràng",
            "Kỹ thuật tung hỏa mù làm rối loạn tâm lý ban giám đốc để họ không thể nhận ra phương án nào là phương án thực sự hiệu quả",
            "Kỹ thuật ép buộc ban lãnh đạo phải chọn đồng thời cả 3 phương án để tối đa hóa số lượng cửa hàng mở mới trong năm",
            "Đây là lỗi lập kế hoạch do chuyên viên không thể tự quyết định được một con số duy nhất nên phải đưa ra nhiều con số ngẫu nhiên"
        ],
        [
            "Đúng. Vì cung cấp các kịch bản (Scenario Planning: Conservative, Base, Aggressive) kèm giả định tài chính và rủi ro tương ứng giúp người ra quyết định có không gian lựa chọn chiến lược phù hợp với khẩu vị rủi ro của doanh nghiệp.",
            "Sai. Vì đây là phương pháp lập kế hoạch chuyên nghiệp, không phải tung hỏa mù.",
            "Sai. Vì các phương án mang tính loại trừ lẫn nhau (mutually exclusive) trong cùng 1 kế hoạch phân bổ vốn.",
            "Sai. Vì đưa kịch bản là chuẩn mực tư vấn chiến lược, không phải do thiếu năng lực quyết định."
        ]
    ),
    (
        11,
        "Tại sao trong Data Storytelling, việc chia sẻ thẳng thắn cả những con số chưa đạt kế hoạch và những chiến dịch thất bại của The Coffee House lại gia tăng sức mạnh thuyết phục?",
        [
            "Xây dựng sự tin cậy học thuật và lòng tin của lãnh đạo (Authenticity & Credibility), chứng minh phân tích khách quan và rút ra bài học kinh nghiệm sâu sắc",
            "Để ban giám đốc có đầy đủ chứng cứ bằng văn bản để tiến hành sa thải ngay lập tức toàn bộ các nhân sự thuộc phòng phân tích dữ liệu",
            "Để chứng minh với toàn thế giới rằng mô hình kinh doanh quán cà phê chuỗi tại Việt Nam đã hoàn toàn hết thời và không còn cơ hội phát triển",
            "Vì các con số thất bại luôn có kích thước phông chữ hiển thị trên màn hình máy chiếu to hơn và rõ nét hơn các con số thành công"
        ],
        [
            "Đúng. Vì sự minh bạch và trung thực (Intellectual Honesty): dám nhìn thẳng vào số liệu chưa tốt và chỉ ra bài học sửa sai tạo dựng uy tín tuyệt đối cho người phân tích; một bài báo cáo chỉ toàn màu hồng sẽ bị nghi ngờ là thiên vị và bóp méo.",
            "Sai. Vì phân tích trung thực để cải tiến là phẩm chất được ban điều hành trân trọng, không phải để tự nộp bằng chứng sa thải.",
            "Sai. Vì một vài thất bại cục bộ không đại diện cho toàn bộ ngành F&B.",
            "Sai. Vì kích thước phông chữ do người soạn định dạng, không phụ thuộc vào thành công hay thất bại."
        ]
    ),

    # ==================== 12 CÂU SÁNG TẠO (difficulty = 6) ====================
    (
        6,
        "Bạn được giao thiết kế kịch bản Kể chuyện với dữ liệu (Data Storyboard) 5 màn cho buổi báo cáo chiến lược cứu vãn tỷ lệ rời bỏ hội viên The Coffee House. Cấu trúc mạch dẫn nào chạm tới cảm xúc ra quyết định nhất?",
        [
            "Màn 1: Nguy cơ khách rời đi -> Màn 2: Căn nguyên chính sách -> Màn 3: Lượng hóa thiệt hại -> Màn 4: Thử nghiệm A/B -> Màn 5: Lộ trình 90 ngày",
            "Màn 1: Chiếu ảnh phong cảnh quán -> Màn 2: Đọc số thô -> Màn 3: Kể chuyện tiếu lâm -> Màn 4: Khen ngợi -> Màn 5: Yêu cầu tăng lương",
            "Màn 1: Đòi duyệt ngân sách -> Màn 2: Đọc danh sách 10.000 khách -> Màn 3: Biểu đồ tròn 3D -> Màn 4: Slide trắng -> Màn 5: Tắt máy chiếu",
            "Màn 1: Tuyên bố đóng cửa quán -> Màn 2: Trách đối thủ chơi xấu -> Màn 3: Đổ lỗi thời tiết -> Màn 4: Không nhận lỗi -> Màn 5: Ra về"
        ],
        [
            "Đúng. Vì kịch bản 5 màn kinh điển: Nhận diện nguy cơ (The Hook) -> Nguyên nhân gốc rễ (Root Cause) -> Tổn thất kinh tế (The Stakes) -> Bằng chứng giải pháp khả thi (Validation) -> Bản kế hoạch thực thi rõ ràng (Call to Action).",
            "Sai. Vì ảnh phong cảnh và chuyện cười không tạo ra động lực kinh doanh nghiêm túc.",
            "Sai. Vì đòi tiền ngay từ đầu khi chưa chứng minh bài toán sẽ bị bác bỏ ngay lập tức.",
            "Sai. Vì đổ lỗi cho hoàn cảnh và trách móc đối thủ là thái độ phi chuyên nghiệp."
        ]
    ),
    (
        6,
        "Để chuyển đổi một bảng dữ liệu khô khan 50 dòng thành một 'Hình tượng ẩn dụ trực quan' (Visual Metaphor) ấn tượng cho The Coffee House, ẩn dụ nào mô tả chính xác nhất hiện tượng khách rời bỏ?",
        [
            "Ẩn dụ 'Chiếc phễu bị rò rỉ' (The Leaky Funnel): Rót rất nhiều ngân sách quảng cáo hút khách mới ở miệng phễu nhưng đáy phễu bị thủng làm khách quen rơi ra ngoài",
            "Ẩn dụ 'Cây cầu bắc qua sông': Mô tả toàn bộ khách hàng như những chiếc xe ô tô tải đang di chuyển chở cát sỏi đi qua trạm thu phí đường bộ",
            "Ẩn dụ 'Đĩa bay của người ngoài hành tinh': Mô tả các khách hàng thân thiết như những sinh vật vũ trụ đang đáp xuống nóc nhà của quán cà phê",
            "Ẩn dụ 'Đồng hồ cát phong thủy': Mô tả các con số doanh thu như những hạt cát đang rơi tự do theo các quy luật tâm linh bí ẩn"
        ],
        [
            "Đúng. Vì ẩn dụ 'Chiếc phễu rò rỉ' (hoặc Chiếc xô thủng đáy) là phép ẩn dụ kinh điển trong kinh doanh, giúp khán giả hình dung ngay lập tức sự lãng phí khi chi tiền kéo khách mới vào đầu phễu trong khi khách cũ liên tục chảy ra ngoài qua lỗ thủng chính sách.",
            "Sai. Vì xe chở cát sỏi không liên quan đến hành vi tiêu dùng cà phê.",
            "Sai. Vì người ngoài hành tinh là hình ảnh viễn tưởng kỳ quái, không phù hợp báo cáo kinh doanh.",
            "Sai. Vì cát phong thủy tâm linh đi ngược lại nguyên lý khoa học dữ liệu khách quan."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế một Slide tóm tắt điều hành 1 trang (One-Page Executive Brief) cho Tổng Giám đốc The Coffee House trả lời trọn vẹn trong 60 giây. Cấu trúc 3 khối nào là chuẩn mực vàng?",
        [
            "Khối 1: Vấn đề cốt lõi & Tổn thất lượng hóa; Khối 2: Bằng chứng trực quan & Nguyên nhân; Khối 3: 3 Hành động cụ thể kèm ROI",
            "Khối 1: Danh sách tên nhân viên pha chế; Khối 2: Biểu đồ đường không ghi chú thích; Khối 3: Lời cảm ơn ban tổ chức cuộc thi",
            "Khối 1: Ảnh chân dung chuyên viên phân tích; Khối 2: Danh sách 20 công thức Excel; Khối 3: Để trống hoàn toàn không ghi gì",
            "Khối 1: Bản sao hợp đồng thuê nhà; Khối 2: Bảng giá cà phê hạt Luân Đôn; Khối 3: Dự báo thời tiết 30 ngày tiếp theo tại quán"
        ],
        [
            "Đúng. Vì cấu trúc Executive Brief vàng: Headline Issue & Impact (Cái gì và thiệt hại bao nhiêu) -> Proven Cause (Bằng chứng số liệu vì sao xảy ra) -> Recommended Actions with Expected ROI (Đề xuất giải pháp và lợi tức dự kiến), giúp lãnh đạo ra quyết định trong 1 phút.",
            "Sai. Vì danh sách tên nhân viên pha chế không giải quyết được bài toán điều hành vĩ mô.",
            "Sai. Vì ảnh chân dung và công thức hàm mang tính cá nhân, không cung cấp giá trị kinh doanh.",
            "Sai. Vì hợp đồng thuê nhà và giá sàn Luân Đôn không trả lời bài toán hội viên của chuỗi."
        ]
    ),
    (
        6,
        "Khi đối mặt với sự phản đối gay gắt của Giám đốc Marketing: *'Dữ liệu của bạn sai rồi, chiến dịch của tôi thành công rực rỡ'*, cách ứng xử theo chuẩn mực Data Storyteller là gì?",
        [
            "Bình tĩnh công nhận thành tích kéo traffic của Marketing, sau đó nhã nhặn mời đối soát dữ liệu phễu chuyển đổi sâu để cùng tìm điểm nghẽn ở chặng thanh toán",
            "Lập tức đập bàn lớn tiếng quát tháo và yêu cầu Giám đốc Marketing phải xin lỗi vì dám nghi ngờ năng lực chuyên môn của người làm dữ liệu",
            "Bật khóc nức nở ngay giữa cuộc họp và chạy ra khỏi phòng để ban giám đốc cảm thấy thương xót và đồng ý với ý kiến của mình",
            "Nhanh chóng nhận lỗi sai về mình ngay lập tức và đồng ý sửa lại toàn bộ số liệu báo cáo thành công rực rỡ theo đúng ý của Giám đốc Marketing"
        ],
        [
            "Đúng. Vì nghệ thuật kể chuyện dựa trên dữ liệu là tìm kiếm sự thật khách quan (Non-defensive Collaboration): thừa nhận mặt tích cực của đối phương (Yes, and...), sau đó dẫn dắt họ nhìn vào số liệu phễu sâu hơn để cùng tháo gỡ điểm nghẽn.",
            "Sai. Vì tức giận quát tháo là hành vi phá vỡ văn hóa doanh nghiệp và mất kiểm soát cảm xúc.",
            "Sai. Vì khóc lóc thể hiện sự yếu kém về bản lĩnh nghề nghiệp.",
            "Sai. Vì thỏa hiệp bóp méo số liệu là hành vi vi phạm đạo đức nghiêm trọng."
        ]
    ),
    (
        6,
        "Để kể một câu chuyện dữ liệu có sức truyền cảm hứng thay đổi văn hóa phục vụ tại The Coffee House, cách kết hợp giữa **Dữ liệu lớn (Big Data)** và **Dữ liệu vi mô (Thick Data)** nào sâu sắc nhất?",
        [
            "Kết hợp số liệu tổng thể (Big Data: 18.000 khách rời bỏ) với câu chuyện trải nghiệm chân thực của 1 khách cụ thể (Thick Data)",
            "Chỉ trình bày duy nhất một câu chuyện cá nhân của một người bạn quen bè mà bỏ qua hoàn toàn toàn bộ số liệu thống kê chung",
            "Chỉ chiếu các bảng tính chứa hàng triệu con số thô khổng lồ mà không bao giờ nhắc đến bất kỳ một con người hay khách hàng nào",
            "Tự bịa ra câu chuyện hư cấu cảm động về một chú gấu bông đi uống cà phê để làm cho người nghe rơi nước mắt xúc động trong phòng"
        ],
        [
            "Đúng. Vì sự kết hợp hoàn hảo giữa Cái đầu (Big Data cho thấy quy mô và độ tin cậy thống kê) và Trái tim (Thick Data mang lại sự đồng cảm nhân văn sâu sắc qua trải nghiệm con người thật), biến số liệu khô khan thành mệnh lệnh hành động đạo đức.",
            "Sai. Vì chỉ dựa vào 1 câu chuyện cá nhân dễ mắc lỗi thiên kiến giai thoại (Anecdotal Fallacy), thiếu tính đại diện.",
            "Sai. Vì chỉ có số liệu khô khan thiếu yếu tố con người sẽ khó chạm tới cảm xúc để thúc đẩy hành động.",
            "Sai. Vì bịa chuyện hư cấu phá hủy hoàn toàn tính trung thực của phân tích dữ liệu."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế công thức viết Tiêu đề hành động (Action Title) 3 phần chuẩn quốc tế áp dụng cho toàn bộ hệ thống slide phân tích The Coffee House?",
        [
            "Cấu trúc 3 thành phần: [Chủ đề & Chỉ số chính] + [Xu hướng & Biên độ định lượng] + [Nguyên nhân cốt lõi hoặc Đề xuất giải pháp ngắn gọn]",
            "Cấu trúc 3 thành phần: [Tên bài hát yêu thích] + [Số điện thoại cá nhân] + [Lời chào hỏi thân ái gửi tới toàn thể người nghe]",
            "Cấu trúc 3 thành phần: [Chữ số ngẫu nhiên] + [Dấu gạch ngang] + [Chữ viết hoa in đậm không có bất kỳ ý nghĩa nghiệp vụ nào]",
            "Cấu trúc 3 thành phần: [Tên phần mềm đồ họa] + [Độ phân giải màn hình máy tính] + [Tên loại dây cáp kết nối máy chiếu]"
        ],
        [
            "Đúng. Vì công thức Action Title chuẩn mực: Who/What (Chỉ số) + What happened (Tăng/giảm bao nhiêu %) + Why/So What (Nguyên nhân/Ý nghĩa), ví dụ: 'Hội viên Kim cương giảm 20% do chính sách tích điểm mới làm giảm quyền lợi voucher'.",
            "Sai. Vì tên bài hát và số điện thoại không phải là thành tố của tiêu đề báo cáo kinh doanh.",
            "Sai. Vì chữ số ngẫu nhiên không có ý nghĩa phân tích.",
            "Sai. Vì thông số kỹ thuật màn hình máy chiếu là thông tin phần cứng, không phải tiêu đề phân tích."
        ]
    ),
    (
        6,
        "Khi trình bày biểu đồ so sánh xu hướng khách hàng giữa The Coffee House và đối thủ Highlands Coffee, kỹ thuật chọn màu sắc nào thể hiện đạo đức và sự tinh tế?",
        [
            "Dùng màu cam thương hiệu cho The Coffee House, màu đỏ thương hiệu của đối thủ (hoặc màu xám trung tính), giữ thang đo trục Y đồng nhất 100%",
            "Tô màu xanh lá cây rực rỡ cho The Coffee House và tô màu đen xì có hình đầu lâu xương chéo cho biểu đồ của đối thủ cạnh tranh",
            "Kéo dãn biểu đồ của The Coffee House lên cao gấp 5 lần và bóp dẹp biểu đồ của đối thủ xuống sát đáy màn hình để tạo cảm giác áp đảo",
            "Xóa bỏ hoàn toàn đường số liệu của đối thủ khỏi biểu đồ và tự khẳng định rằng đối thủ không có bất kỳ khách hàng nào trên thị trường"
        ],
        [
            "Đúng. Vì sự chuyên nghiệp và đạo đức dữ liệu: dùng đúng màu nhận diện thương hiệu hoặc màu xám trung tính, giữ nguyên gốc trục Y = 0 và tỷ lệ trục đồng nhất để so sánh công bằng, khách quan.",
            "Sai. Vì dùng hình đầu lâu xương chéo là hành vi bôi nhọ trẻ con, phi đạo đức nghề nghiệp.",
            "Sai. Vì bóp méo tỷ lệ khung hình trục tung là thủ thuật gian lận thị giác.",
            "Sai. Vì xóa số liệu đối thủ và nói dối phá hủy tính trung thực khoa học của báo cáo cạnh tranh."
        ]
    ),
    (
        6,
        "Để giúp Hội đồng Quản trị The Coffee House thấu hiểu 'Hành trình trải nghiệm khách hàng' (Customer Journey Map) bị đứt gãy ở đâu, cách trực quan hóa nào là sáng tạo nhất?",
        [
            "Sơ đồ luồng 5 chặng (Mở app -> Chọn món -> Tích điểm -> Trả tiền -> Nhận đồ) kèm biểu đồ nhịp tim cảm xúc chỉ rõ điểm tụt đáy",
            "Vẽ một mê cung hình tròn phức tạp không có lối ra để thử thách khả năng định hướng không gian của các thành viên trong hội đồng",
            "Chèn 50 bức ảnh chụp các chiếc cốc cà phê nằm rải rác khắp màn hình mà không có bất kỳ mũi tên chỉ hướng hay dòng chữ chú thích",
            "Vẽ một đường thẳng tắp hoàn hảo từ đầu đến cuối và khẳng định rằng khách hàng không bao giờ gặp bất kỳ một khó khăn nào khi mua"
        ],
        [
            "Đúng. Vì Sơ đồ hành trình kết hợp đường cong cảm xúc (Journey Map with Emotional Sentiment Dip) chỉ đích danh 'khoảnh khắc thất vọng' (Pain point: khách ngỡ ngàng khi điểm tích lũy bị tụt giá trị lúc thanh toán), tạo sự thấu cảm trực diện cho lãnh đạo.",
            "Sai. Vì mê cung rắc rối làm mất phương hướng và gây bực bội cho người xem.",
            "Sai. Vì ảnh cốc cà phê rải rác không thể hiện được luồng quy trình trải nghiệm khách hàng.",
            "Sai. Vì phủ nhận khó khăn của khách hàng đi ngược lại mục tiêu tìm kiếm điểm nghẽn để cải tiến."
        ]
    ),
    (
        6,
        "Bạn hãy thiết kế cơ chế 'Tương tác trực tiếp' (Audience Live Engagement) trong buổi thuyết trình để Ban Giám đốc tự khám phá kịch bản kinh doanh The Coffee House?",
        [
            "Tích hợp Slicer hoặc công cụ Parameter Scenarios trên Dashboard cho phép lãnh đạo tự kéo thanh trượt tỷ lệ tích điểm (5%..10%) để nhìn thấy doanh thu dự phóng thay đổi tức thì",
            "Yêu cầu các thành viên trong ban giám đốc phải trực tiếp vào quầy pha chế tự pha một cốc cà phê thì mới tiếp tục buổi thuyết trình",
            "Phát cho mỗi người một tờ giấy trắng và yêu cầu mọi người tự dùng bút chì vẽ lại toàn bộ các biểu đồ đang hiển thị trên màn hình máy chiếu",
            "Tắt toàn bộ đèn trong phòng họp và bắt buộc mọi người phải ngồi im lặng tuyệt đối không được phát ra bất kỳ tiếng động nào trong 1 tiếng"
        ],
        [
            "Đúng. Vì mô hình Dashboard tương tác trực tiếp (Interactive What-If Dashboard) biến người nghe từ thế bị động thụ động sang thế chủ động làm chủ dữ liệu (Co-exploring Data), giúp họ tự thuyết phục chính mình trước các con số kịch bản.",
            "Sai. Vì bắt lãnh đạo vào pha chế là làm gián đoạn cuộc họp chiến lược quan trọng.",
            "Sai. Vì vẽ lại biểu đồ bằng tay là yêu cầu vô lý, lãng phí thời gian của hội nghị.",
            "Sai. Vì tắt đèn ngồi im lặng phá vỡ hoàn toàn sự tương tác giao tiếp cần có."
        ]
    ),
    (
        6,
        "Để kết thúc bài trình bày The Coffee House bằng một thông điệp ghi nhớ sâu sắc (Memorable Sticky Takeaway), câu kết luận nào đọng lại sức nặng chiến lược nhất?",
        [
            "'Khách hàng không rời bỏ ly cà phê của chúng ta, họ rời bỏ cảm giác không còn được trân trọng; phục hồi đặc quyền hội viên hôm nay là bảo vệ dòng tiền ngày mai'",
            "'Cảm ơn tất cả mọi người đã mất thời gian ngồi nghe bài thuyết trình này và hy vọng rằng mọi người sẽ không đặt ra bất kỳ câu hỏi nào khó'",
            "'Chúng tôi đã hoàn thành xong bài báo cáo theo đúng số trang quy định và bây giờ chúng tôi xin phép được đi về nhà nghỉ ngơi'",
            "'Mọi con số trong bài thuyết trình này chỉ mang tính chất tham khảo vui vẻ và doanh nghiệp không nên áp dụng vào thực tế làm gì'"
        ],
        [
            "Đúng. Vì câu thông điệp đúc kết (Sticky Strategic Takeaway) vừa đánh trúng tâm lý nhân văn, vừa chỉ rõ bản chất kinh doanh và thúc đẩy hành động bảo vệ giá trị doanh nghiệp, đọng lại lâu bền trong tâm trí lãnh đạo.",
            "Sai. Vì nói 'mất thời gian' và sợ câu hỏi khó bộc lộ sự tự ti, thiếu bản lĩnh chuyên môn.",
            "Sai. Vì nói làm cho xong để về nghỉ thể hiện thái độ làm việc qua loa, vô trách nhiệm.",
            "Sai. Vì nói số liệu tham khảo cho vui tự tay phủ nhận toàn bộ công sức và giá trị của công trình phân tích."
        ]
    ),
    (
        6,
        "Khi chuẩn bị tài liệu phát tay (Handout Document) đi kèm bài thuyết trình The Coffee House cho Ban Giám đốc, nguyên tắc phân định giữa **Slide chiếu** và **Tài liệu đọc** là gì?",
        [
            "Slide chiếu chỉ chứa thông điệp cô đọng và hình ảnh; Tài liệu phát tay (Slidoc) chứa đầy đủ phụ lục, số liệu chi tiết và phương pháp",
            "Slide chiếu và tài liệu phát tay bắt buộc phải in sao chép giống hệt nhau một trăm phần trăm từng chữ từng dấu chấm phẩy trong tệp",
            "Không bao giờ được chuẩn bị tài liệu phát tay vì sẽ làm cho người nghe chỉ mải cúi đầu đọc tài liệu mà không nhìn lên diễn giả nói",
            "Tài liệu phát tay chỉ được in ảnh chụp phong cảnh của các quán cà phê mà không được chứa bất kỳ con số thống kê hay công thức nào"
        ],
        [
            "Đúng. Vì nguyên lý Slidoc của Nancy Duarte: Slide trình chiếu trên màn hình cần thoáng đãng (Display for presentation), còn tài liệu phát tay (Document for reading) cung cấp đầy đủ bảng số chi tiết và tài liệu tham khảo cho những ai muốn đào sâu.",
            "Sai. Vì in nguyên văn slide dày đặc chữ lên màn hình gây nhàm chán và người thuyết trình có xu hướng đọc lại slide.",
            "Sai. Vì tài liệu phát tay chi tiết là công cụ tham chiếu cực kỳ quan trọng cho lãnh đạo sau buổi họp.",
            "Sai. Vì tài liệu phát tay phải chứa nội dung dữ liệu chuyên sâu, không chỉ in ảnh phong cảnh."
        ]
    ),
    (
        6,
        "Tiêu chuẩn đánh giá cao nhất cho một buổi trình bày Kể chuyện với dữ liệu thành công trọn vẹn tại The Coffee House được đo lường bằng kết quả nào?",
        [
            "Ban lãnh đạo thông qua quyết định hành động cụ thể dựa trên số liệu và các phòng ban liên quan thống nhất được kế hoạch triển khai",
            "Diễn giả nhận được nhiều lời khen ngợi rằng giọng nói truyền cảm và có ngoại hình ưa nhìn khi đứng trên bục thuyết trình",
            "Buổi thuyết trình kết thúc sớm hơn dự kiến ba mươi phút để tất cả mọi người có thể ra về ăn trưa sớm hơn bình thường",
            "Không có bất kỳ ai trong phòng họp đặt ra bất kỳ câu hỏi phản biện nào vì mọi người đều cảm thấy bài thuyết trình quá khó hiểu"
        ],
        [
            "Đúng. Vì thước đo tối thượng của Data Storytelling trong doanh nghiệp là **Hành động (Action & Decision)**: câu chuyện dữ liệu thành công khi nó dẫn đến một quyết định kinh doanh đúng đắn và thúc đẩy tổ chức chuyển động.",
            "Sai. Vì khen giọng nói hay ngoại hình là yếu tố phụ hình thức, không phải mục tiêu cốt lõi của phân tích dữ liệu.",
            "Sai. Vì về sớm ăn trưa không đo lường được giá trị kinh doanh mang lại cho doanh nghiệp.",
            "Sai. Vì không ai hỏi do khó hiểu là biểu hiện của một bài thuyết trình thất bại toàn diện."
        ]
    )
]

print(f"Total questions generated for S12: {len(questions)}")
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

# Save to data_s12.py
with open(str(REPO_ROOT / "scripts/by_course/da101/data_s12.py"), "w", encoding="utf-8") as f:
    f.write("# -*- coding: utf-8 -*-\n")
    f.write('"""\nS12 Exit Quiz Dataset (The Coffee House - Data Storytelling)\n45 scenario-grounded questions with 180 unique options.\n"""\n\n')
    f.write("S12_EXIT_QUESTIONS = " + pprint.pformat(questions, width=120, sort_dicts=False) + "\n")

print("Saved to scripts/by_course/da101/data_s12.py successfully!")

# Build Excel Exit Quiz
p, c = build_exit_quiz(
    "Session 12 - Kỹ năng kể chuyện với dữ liệu/Quiz/DA101_S12_Exit_Quiz.xlsx",
    questions,
    counts=(11, 11, 11, 12),
    seed=12129
)
print(f"SUCCESS BUILD S12 EXIT QUIZ: {dict(c)}")

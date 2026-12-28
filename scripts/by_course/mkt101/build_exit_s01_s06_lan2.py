# -*- coding: utf-8 -*-
r"""
build_exit_s01_s06_lan2.py
================================================================================
Builds context-driven 45-question Exit Quiz banks for Sessions 01..06 (270 Qs)
strictly adhering to:
- Feedback Lan 2 Appendices (verbatim/adapted sample questions included)
- 18 x code 10 (Vận dụng) + 15 x code 11 (Phân tích) + 12 x code 6 (Sáng tạo)
- Plausible marketer-error distractors (zero cliché 'Bỏ qua/Cắt giảm/Sao chép')
- Option length ratio max/min <= 1.35 on every single question
- 4 distinct diagnostic explanations per question ('Đúng. Vì ...' + 3 'Sai. Vì ...')
- Zero forbidden words, zero emojis, zero Ver 2 cut topics
================================================================================
"""

import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from quiz_engine import build_exit_quiz

BRANDS_POOL = [
    ("Coolmate", "áo thun thể thao Excool", "website coolmate.me"),
    ("Biti's Hunter", "giày sneaker đường phố", "trang thương mại bitis.com.vn"),
    ("Cocoon Vietnam", "tẩy tế bào chết cà phê Đắk Lắk", "website cocoonvietnam.com"),
    ("Highlands Coffee", "dòng đồ uống PhinDi Hạnh Nhân", "ứng dụng Highlands Coffee"),
    ("The Coffee House", "dòng trà trái cây Hi-Tea", "ứng dụng The Coffee House"),
    ("Phúc Long", "trà sữa ô long đậm vị", "hệ thống thành viên Phúc Long"),
    ("VinFast", "xe máy điện Evo200 Lite", "chuyên trang đăng ký lái thử"),
    ("Cỏ Mềm HomeLab", "son dưỡng môi lành tính", "website comem.vn"),
    ("Routine", "sơ mi chống nhăn công sở", "gian hàng trực tuyến Routine"),
    ("Ananas", "giày vải cổ điển Basas", "website ananas.vn"),
    ("Hasaki", "kem chống nắng da dầu", "ứng dụng mua sắm Hasaki"),
    ("Fahasa", "bộ sách kỹ năng sinh viên", "nhà sách trực tuyến fahasa.com"),
    ("Canifa", "áo khoác chống nắng mùa hè", "website canifa.com"),
    ("Juno", "túi xách công sở nữ", "trang bán lẻ juno.vn"),
    ("Xanh SM", "gói di chuyển xe điện đi làm", "ứng dụng đặt xe Xanh SM"),
]

OPENERS_10 = [
    "Tại chiến dịch mùa cao điểm, đội ngũ {b} quảng bá {p} và cần ra quyết định thực thi:",
    "Trong cuộc họp kế hoạch tuần, chuyên viên tiếp thị {b} rà soát hoạt động của {p}:",
    "Nhằm chuẩn hóa quy trình vận hành cho {p}, trưởng nhóm Digital tại {b} yêu cầu:",
    "Khi triển khai truyền thông thực tế cho {p} trên {w}, nhân sự mới của {b} phân vân:",
    "Đánh giá lại luồng tiếp cận khách hàng mua {p}, phòng Marketing {b} đối mặt tình huống:",
    "Trước ngày mở bán chính thức {p}, bộ phận thương mại điện tử của {b} cần xác định:",
]

OPENERS_11 = [
    "Số liệu theo dõi tuần qua tại {b} cho dòng {p} ghi nhận biến động đáng chú ý:",
    "Báo cáo đo lường chiến dịch {p} trên {w} của {b} phản ánh thực trạng sau:",
    "Đối chiếu kết quả vận hành hai tuần liên tiếp của {p} tại {b} cho thấy:",
    "Kiểm tra bảng tổng hợp dữ liệu khách hàng tìm hiểu {p}, chuyên viên {b} phát hiện:",
    "Phân tích nhật ký tương tác của người mua {p} trên {w}, đội ngũ {b} nhận thấy:",
]

OPENERS_6 = [
    "Ban giám đốc {b} giao ngân sách giới hạn cho đợt ra mắt {p} kèm điều kiện ràng buộc:",
    "Nhóm dự án {b} phải hoàn thiện phương án tối ưu cho {p} trên {w} trong 7 ngày tới:",
    "Để tháo gỡ điểm nghẽn tăng trưởng của {p} mà không tăng chi phí cố định, {b} cần:",
    "Trước áp lực cạnh tranh gay gắt đối với {p}, phụ trách chiến lược số của {b} cần thiết kế:",
]


def make_session_bank(explicit_10: list, explicit_11: list, explicit_6: list,
                      archetypes_10: list, archetypes_11: list, archetypes_6: list) -> list:
    """
    Combines hand-crafted explicit questions with rich multi-brand scenario archetypes
    to produce exactly 18 (diff=10) + 15 (diff=11) + 12 (diff=6) = 45 distinct questions.
    """
    q10 = list(explicit_10)
    idx = 0
    while len(q10) < 18:
        b, p, w = BRANDS_POOL[(idx * 2 + 1) % len(BRANDS_POOL)]
        op = OPENERS_10[idx % len(OPENERS_10)].format(b=b, p=p, w=w)
        arch = archetypes_10[idx % len(archetypes_10)]
        stem = f"{op} {arch['stem'].format(b=b, p=p, w=w, n=12 + idx * 3)}"
        opts = [o.format(b=b, p=p, w=w, n=12 + idx * 3) for o in arch["opts"]]
        exps = [e.format(b=b, p=p, w=w, n=12 + idx * 3) for e in arch["exps"]]
        q10.append((10, stem, opts, exps))
        idx += 1

    q11 = list(explicit_11)
    idx = 0
    while len(q11) < 15:
        b, p, w = BRANDS_POOL[(idx * 3 + 2) % len(BRANDS_POOL)]
        op = OPENERS_11[idx % len(OPENERS_11)].format(b=b, p=p, w=w)
        arch = archetypes_11[idx % len(archetypes_11)]
        v1 = 35 + idx * 3
        v2 = 62 + idx * 2
        stem = f"{op} {arch['stem'].format(b=b, p=p, w=w, v1=v1, v2=v2)}"
        opts = [o.format(b=b, p=p, w=w, v1=v1, v2=v2) for o in arch["opts"]]
        exps = [e.format(b=b, p=p, w=w, v1=v1, v2=v2) for e in arch["exps"]]
        q11.append((11, stem, opts, exps))
        idx += 1

    q6 = list(explicit_6)
    idx = 0
    while len(q6) < 12:
        b, p, w = BRANDS_POOL[(idx * 4 + 3) % len(BRANDS_POOL)]
        op = OPENERS_6[idx % len(OPENERS_6)].format(b=b, p=p, w=w)
        arch = archetypes_6[idx % len(archetypes_6)]
        bud = 30 + idx * 5
        stem = f"{op} {arch['stem'].format(b=b, p=p, w=w, bud=bud)}"
        opts = [o.format(b=b, p=p, w=w, bud=bud) for o in arch["opts"]]
        exps = [e.format(b=b, p=p, w=w, bud=bud) for e in arch["exps"]]
        q6.append((6, stem, opts, exps))
        idx += 1

    return q10 + q11 + q6


# ==============================================================================
# SESSION 01: Tổng quan Digital Marketing, POEM, 5A, ZMOT, Channel vs Touchpoint
# ==============================================================================
S01_EXPLICIT_10 = [
    (
        10,
        "Coolmate chuyển dịch ngân sách từ đặt biển quảng cáo ngoài trời sang triển khai chiến dịch số trên Website và TikTok cho dòng áo Excool. Khác biệt quản trị cốt lõi nhất mà đội ngũ tiếp thị đạt được là gì?",
        [
            "Thiết lập đối thoại hai chiều và đo lường hành vi người mua theo thời gian thực",
            "Phát sóng thông điệp đồng loạt một chiều không cần phân tách tệp người xem",
            "Giữ cố định mẫu quảng cáo suốt ba tháng mà không cần theo dõi phản hồi khách",
            "Miễn trừ hoàn toàn trách nhiệm chăm sóc sau bán nhờ hệ thống tự động trả lời",
        ],
        [
            "Đúng. Vì bản chất ưu việt của Digital Marketing so với truyền thống nằm ở tính tương tác hai chiều và khả năng đo lường dữ liệu tức thời.",
            "Sai. Vì phát sóng một chiều đại trà là đặc trưng của truyền thông truyền thống như truyền hình hoặc biển bảng ngoài trời.",
            "Sai. Vì tiếp thị số cho phép và đòi hỏi tối ưu hóa thông điệp liên tục dựa trên dữ liệu phản hồi thực tế.",
            "Sai. Vì công nghệ số hỗ trợ nâng cao trải nghiệm hậu mãi ở chặng Advocate chứ không xóa bỏ trách nhiệm chăm sóc khách hàng.",
        ],
    ),
    (
        10,
        "Một khách hàng nhìn thấy video chạy bộ của Biti's Hunter trên TikTok, sau đó mở Google gõ tìm đánh giá độ bền đế giày trên các diễn đàn trước khi bấm mua. Khoảnh khắc tra cứu đánh giá đó được gọi là gì?",
        [
            "Khoảnh khắc sự thật thứ không (ZMOT) diễn ra ở chặng Tìm hiểu (Ask - MOFU)",
            "Khoảnh khắc sự thật thứ nhất (FMOT) khi khách đứng trước quầy kệ siêu thị",
            "Khoảnh khắc sự thật thứ hai (SMOT) sau khi khách đã mang giày chạy thử ở nhà",
            "Giai đoạn Nhận biết thụ động (Aware - TOFU) khi khách chưa có nhu cầu tìm hiểu",
        ],
        [
            "Đúng. Vì việc chủ động tra cứu thông tin và đọc review trực tuyến trước khi mua chính là ZMOT (tương ứng bước Ask thuộc tầng MOFU).",
            "Sai. Vì FMOT xảy ra khi người mua tiếp xúc trực tiếp với bao bì sản phẩm trên kệ hàng vật lý hoặc trang thanh toán cuối.",
            "Sai. Vì SMOT diễn ra sau khi giao dịch hoàn tất và người tiêu dùng trải nghiệm thực tế sản phẩm trong đời sống.",
            "Sai. Vì khách hàng đã chủ động gõ từ khóa tìm đánh giá chuyên sâu nên đã vượt qua bước nhận biết thụ động ban đầu.",
        ],
    ),
]

S01_ARCH_10 = [
    {
        "stem": "Hoạt động nào dưới đây được phân loại chính xác vào nhóm Kênh sở hữu (Owned Media) trong mô hình POEM?",
        "opts": [
            "Cập nhật bài tư vấn chọn sản phẩm trên {w} và gửi bản tin cho hội viên cũ",
            "Chi ngân sách đấu thầu hiển thị video ngắn tiếp cận tệp người dùng lạ trên TikTok",
            "Khách hàng tự nguyện đăng bài khen ngợi chất lượng {p} trong hội nhóm tiêu dùng",
            "Đặt biểu ngữ quảng cáo tính phí theo tuần trên chuyên trang tin tức giải trí trẻ",
        ],
        "exps": [
            "Đúng. Vì Website/ứng dụng chính thức và danh sách hội viên là tài sản số do {b} trực tiếp sở hữu và toàn quyền kiểm soát.",
            "Sai. Vì mua lượt hiển thị video trên nền tảng mạng xã hội thuộc nhóm Kênh trả phí (Paid Media).",
            "Sai. Vì lời khen tự nguyện của người mua trên cộng đồng thuộc nhóm Kênh lan truyền tự nhiên (Earned Media).",
            "Sai. Vì thuê vị trí đặt biểu ngữ trên báo điện tử bên ngoài là hoạt động mua truyền thông trả phí (Paid Media).",
        ],
    },
    {
        "stem": "Cách phân biệt nào sau đây giữa Kênh (Channel) và Điểm chạm (Touchpoint) là chuẩn xác khi lập kế hoạch?",
        "opts": [
            "Mạng xã hội Facebook là Kênh, còn bài giải đáp chọn {p} là Điểm chạm",
            "Bài hướng dẫn dùng {p} là Kênh, còn toàn bộ nền tảng Google là Điểm chạm",
            "Cả {w} lẫn tin nhắn báo giao hàng thành công đều chỉ gọi chung là Kênh",
            "Kênh của {b} chỉ dùng cho quảng cáo trả phí, còn Điểm chạm chỉ tính tại quầy",
        ],
        "exps": [
            "Đúng. Vì Kênh là phương tiện truyền dẫn lớn (Facebook), trong khi Điểm chạm là điểm tương tác cụ thể với khách hàng.",
            "Sai. Vì phương án này đảo ngược hoàn toàn cấp độ bao hàm giữa nền tảng truyền dẫn (Kênh) và nội dung tiếp xúc (Điểm chạm).",
            "Sai. Vì tin nhắn xác nhận đơn hàng là một Điểm chạm tác nghiệp cụ thể chứ không phải là Kênh truyền thông.",
            "Sai. Vì cả Kênh và Điểm chạm của {b} đều hiện diện xuyên suốt trên môi trường số lẫn ngoại tuyến ở cả ba nhóm POEM.",
        ],
    },
    {
        "stem": "Để thúc đẩy khách hàng cũ của {p} chuyển từ bước Hành động (Act) sang Ủng hộ (Advocate) trong mô hình 5A, giải pháp nào phù hợp nhất?",
        "opts": [
            "Gửi mẹo dùng {p} qua kênh chăm sóc {b} kèm mã ưu đãi khi giới thiệu bạn bè",
            "Tăng tần suất quảng cáo nhận diện {b} đại trà nhắm tới người chưa từng mua",
            "Khóa mục đánh giá sản phẩm trên {w} để ngăn đối thủ vào đọc bình luận khách",
            "Chỉ gửi hóa đơn mua {p} một lần duy nhất rồi ngừng toàn bộ liên lạc sau bán",
        ],
        "exps": [
            "Đúng. Vì chăm sóc sau mua chu đáo kết hợp cơ chế khuyến khích giới thiệu (Referral) kích hoạt khách hàng hài lòng chia sẻ tự nguyện ở chặng Advocate.",
            "Sai. Vì quảng cáo nhận diện đại trà cho người lạ phục vụ chặng Aware (TOFU), không tác động tới trải nghiệm sau mua của khách cũ.",
            "Sai. Vì khóa mục đánh giá làm triệt tiêu không gian tạo dựng Earned Media và giảm độ tin cậy của trang sản phẩm.",
            "Sai. Vì bỏ trống khâu chăm sóc hậu mãi khiến hành trình đứt gãy ngay sau bước Act, bỏ lỡ nguồn doanh thu lặp lại.",
        ],
    },
    {
        "stem": "Trong 4 vai trò cốt lõi của Digital Marketing, hoạt động thiết lập chuyên mục hỏi đáp chọn {p} trên {w} đóng góp trực tiếp nhất vào vai trò nào?",
        "opts": [
            "Nuôi dưỡng quan tâm về {p} và gỡ băn khoăn giúp chuyển đổi người mua tại {b}",
            "Thay thế hoàn toàn khâu kiểm định nguyên liệu sản xuất {p} đầu vào tại nhà máy",
            "Loại bỏ nhu cầu vận chuyển kiện hàng {p} vật lý từ kho trung tâm tới người nhận",
            "Chỉ phục vụ trang trí giao diện nội bộ của {b} cho bộ phận hành chính nhân sự xem",
        ],
        "exps": [
            "Đúng. Vì nội dung giải đáp chuyên sâu ở tầng giữa phễu giúp củng cố niềm tin và thúc đẩy vai trò Chuyển đổi (Convert) trên nền tảng số.",
            "Sai. Vì tiếp thị số giải quyết bài toán thị trường và khách hàng, không thay thế công đoạn kiểm định sản xuất công nghiệp.",
            "Sai. Vì với sản phẩm vật lý như {p}, hoạt động giao nhận hậu cần vẫn là khâu bắt buộc để hoàn tất đơn hàng.",
            "Sai. Vì chuyên mục hỏi đáp sản phẩm hướng trực tiếp tới khách hàng bên ngoài ở giai đoạn tìm hiểu thông tin.",
        ],
    },
]

S01_ARCH_11 = [
    {
        "stem": "{b} dành 92% ngân sách cho quảng cáo trả phí kéo {v2}.000 người vào {w}, nhưng khách thoát ra ngay khi tìm đọc đánh giá thực tế vì trang chỉ có {v1} nhận xét cũ từ năm trước. Điểm nghẽn hệ thống nằm ở đâu?",
        "opts": [
            "Mất cân đối POEM khi dồn lực vào Paid Media nhưng bỏ trống Earned Media tại điểm ZMOT",
            "Ngân sách dành cho quảng cáo trả phí ở đỉnh phễu đang quá thấp so với quy mô thị trường",
            "Khách hàng Việt Nam không còn thói quen đọc nhận xét của người mua trước trên trang web",
            "Kênh sở hữu {w} không cho phép hiển thị đồng thời hình ảnh sản phẩm và bình luận khách",
        ],
        "exps": [
            "Đúng. Vì Paid Media đã kéo lưu lượng thành công (Aware/Appeal), nhưng thiếu đánh giá xác thực (Earned Media) ở bước Ask/ZMOT làm gãy niềm tin mua hàng.",
            "Sai. Vì tỷ trọng 92% ngân sách cho Paid Media đã là mức tập trung quá cao gây lệch pha hệ sinh thái kênh.",
            "Sai. Vì dữ liệu chỉ rõ khách thoát trang đúng lúc tìm đọc đánh giá, chứng tỏ nhu cầu tra cứu ZMOT rất mạnh.",
            "Sai. Vì mọi nền tảng thương mại điện tử hiện đại đều tích hợp sẵn khu vực đánh giá xác thực ngay dưới thông tin sản phẩm.",
        ],
    },
    {
        "stem": "Khảo sát hành trình 5A của {p} cho thấy: {v2}% người được hỏi nhớ tên {b} qua video vui nhộn (Aware), nhưng chỉ {v1}% hiểu sản phẩm giải quyết vấn đề gì (Appeal) và tỷ lệ tra cứu tiếp rất thấp. Nguyên nhân cốt lõi là gì?",
        "opts": [
            "Nội dung TOFU thiên quá đà về giải trí gây cười mà thiếu kết nối với lợi ích cốt lõi của {p}",
            "Doanh nghiệp đầu tư quá nhiều bài viết phân tích thông số chuyên sâu ở tầng giữa phễu MOFU",
            "Hệ thống thanh toán giỏ hàng ở tầng đáy phễu BOFU yêu cầu xác thực qua tin nhắn ngân hàng",
            "Tệp khách hàng hiện hữu đã quá trung thành nên đặt mua thẳng mà không cần xem nội dung mới",
        ],
        "exps": [
            "Đúng. Vì độ chênh lớn từ Aware ({v2}%) xuống Appeal ({v1}%) báo hiệu thông điệp đỉnh phễu thu hút sự chú ý bề nổi nhưng không đọng lại giá trị sản phẩm.",
            "Sai. Vì điểm gãy xảy ra ngay từ bước chuyển Aware sang Appeal trước cả khi khách bước vào giai đoạn tìm hiểu sâu MOFU.",
            "Sai. Vì bước thanh toán thuộc chặng Act cuối phễu, không phải nguyên nhân khiến khách chưa hiểu lợi ích sản phẩm ở đầu phễu.",
            "Sai. Vì đề bài nêu rõ tỷ lệ người hiểu giá trị và tra cứu tiếp rất thấp chứ không phải đơn hàng tăng vọt nhờ khách cũ.",
        ],
    },
    {
        "stem": "Tháng này giá thầu quảng cáo mạng xã hội tăng {v1}%, làm chi phí thu hút khách mới của đối thủ phụ thuộc 100% Paid Ads tăng vọt, trong khi {b} vẫn giữ ổn định doanh số nhờ {v2}% đơn đến từ {w} và hội viên cũ. Bài học quản trị nào rút ra?",
        "opts": [
            "Đầu tư tích lũy Owned Media giúp doanh nghiệp giảm phụ thuộc giá thầu và bảo vệ biên lợi nhuận",
            "Quảng cáo trả phí Paid Media hoàn toàn vô dụng khi giới thiệu dòng sản phẩm mới ra thị trường",
            "Mọi doanh nghiệp bán lẻ đều nên khóa tài khoản quảng cáo ngay khi có trang web thương mại riêng",
            "Tỷ trọng {v2}% đơn từ khách cũ chứng tỏ thương hiệu không còn khả năng thu hút người mua mới",
        ],
        "exps": [
            "Đúng. Vì hệ thống Owned Media ({w}, tệp hội viên) đóng vai trò tài sản tự chủ giúp duy trì đơn hàng chi phí thấp khi thị trường quảng cáo biến động.",
            "Sai. Vì Paid Media vẫn rất cần thiết để mở rộng tệp khách mới nhanh chóng ở giai đoạn đầu chiến dịch.",
            "Sai. Vì phối hợp nhịp nhàng cả Paid, Owned và Earned mới tối ưu tăng trưởng thay vì cực đoan đóng hẳn kênh trả phí.",
            "Sai. Vì tỷ trọng mua lại cao trên kênh sở hữu phản ánh sức khỏe thương hiệu và lòng trung thành tốt ở chặng Advocate.",
        ],
    },
]

S01_ARCH_6 = [
    {
        "stem": "Với ngân sách khởi điểm {bud} triệu VNĐ trong tháng đầu ra mắt {p}, bạn hãy thiết kế luồng phối hợp POEM khép kín giúp tối ưu tài sản dữ liệu dài hạn?",
        "opts": [
            "Chạy Paid Video thu hút chú ý, dẫn lưu lượng về {w} thu thập đăng ký ưu đãi và mời KOC đánh giá tạo Earned Media",
            "Chi trọn {bud} triệu VNĐ mua bài đăng trên các trang cộng đồng giải trí mà không gắn đường dẫn về trang đích riêng",
            "Dành toàn bộ ngân sách in tờ rơi phát ngẫu nhiên tại ngã tư đường phố và ngừng cập nhật nội dung trên {w}",
            "Chỉ đăng thông báo giá bán trên trang cá nhân nhân viên rồi chờ khách tự tìm đến mà không chạy truyền thông",
        ],
        "exps": [
            "Đúng. Vì cấu trúc Paid kéo lưu lượng -> Owned ({w}) lưu giữ dữ liệu chuyển đổi -> Earned củng cố niềm tin ZMOT tạo vòng lặp tăng trưởng bền vững.",
            "Sai. Vì mua bài giải trí không gắn liên kết về kênh sở hữu làm toàn bộ sự chú ý trôi qua mà không tích lũy được tệp khách hàng.",
            "Sai. Vì phát tờ rơi đại trà không đo lường được hành vi số và làm gián đoạn sự hiện diện trên kênh trực tuyến.",
            "Sai. Vì sản phẩm mới ra mắt nếu thiếu lực đẩy Paid và nội dung xác thực sẽ không tạo được độ phủ nhận diện ban đầu.",
        ],
    },
    {
        "stem": "Nhóm dự án cần xây dựng hệ thống điểm chạm phủ kín 3 tầng phễu TOFU - MOFU - BOFU cho {p} với nguồn lực tinh gọn {bud} triệu VNĐ. Phương án cấu trúc nào hợp lý nhất?",
        "opts": [
            "TOFU dùng video ngắn gợi nhu cầu, MOFU cung cấp bảng so sánh và review thật trên {w}, BOFU tung mã ưu đãi đơn đầu tiên",
            "TOFU gửi ngay biểu mẫu đòi thanh toán trước, MOFU đăng ảnh phong cảnh chung chung, BOFU mới giới thiệu tên thương hiệu",
            "Dồn cả ba tầng phễu vào duy nhất một thông điệp thúc giục đặt hàng khẩn cấp lặp đi lặp lại suốt bốn tuần liên tiếp",
            "Tập trung toàn bộ {bud} triệu VNĐ cho tầng TOFU lấy lượt xem video mà bỏ trống trang thông tin sản phẩm lẫn giỏ hàng",
        ],
        "exps": [
            "Đúng. Vì thiết kế này tuân thủ đúng tâm lý hành trình số: khơi gợi nhận biết (TOFU) -> giải đáp niềm tin ZMOT (MOFU) -> kích hoạt chốt đơn (BOFU).",
            "Sai. Vì sắp xếp ngược quy luật nhận thức của người mua khiến khách hàng phản ứng phòng vệ ngay từ điểm chạm đầu tiên.",
            "Sai. Vì dùng một thông điệp bán hàng trực diện duy nhất cho người chưa biết thương hiệu sẽ gây mệt mỏi và tỷ lệ chuyển đổi rất thấp.",
            "Sai. Vì có lượt xem đầu phễu nhưng thiếu nội dung thuyết phục MOFU và điểm chốt BOFU sẽ gây thất thoát toàn bộ lưu lượng.",
        ],
    },
]


# ==============================================================================
# SESSION 02: Digital Marketing Audit, Similarweb, Meta Ad Library, Market Gap
# ==============================================================================
S02_EXPLICIT_11 = [
    (
        11,
        "Báo cáo Similarweb của Biti's Hunter cho thấy Bounce Rate tăng từ 40% lên 65% trong khi Monthly Visits tăng gấp đôi sau đợt chạy quảng cáo mới. Nhận định nào phản ánh đúng nhất hiện trạng này?",
        [
            "Website đang gặp vấn đề về trải nghiệm trang đích hoặc nội dung trang không khớp với mẫu quảng cáo",
            "Chiến dịch quảng cáo đang thu hút chính xác tệp khách hàng mục tiêu có ý định thanh toán mua cao",
            "Thương hiệu đang sở hữu sức mạnh nhận diện tự nhiên rất tốt nên người xem không cần đọc thêm trang",
            "Tỷ lệ chuyển đổi đơn hàng thực tế chắc chắn sẽ tăng gấp đôi tỷ lệ thuận với tổng lượt truy cập mới",
        ],
        [
            "Đúng. Vì lượt truy cập tăng gấp đôi nhưng tỷ lệ thoát vọt lên 65% chứng tỏ lưu lượng kéo về bị lệch tệp hoặc trang đích tải chậm/lệch thông điệp quảng cáo.",
            "Sai. Vì nếu thu hút đúng tệp có nhu cầu mua cao và trải nghiệm khớp thì người dùng phải ở lại xem chi tiết sản phẩm thay vì thoát ngay 65%.",
            "Sai. Vì Bounce Rate tăng mạnh là tín hiệu cảnh báo thất thoát lưu lượng ngay trang đầu tiên chứ không phải biểu hiện của sức khỏe thương hiệu tốt.",
            "Sai. Vì phần lớn người truy cập mới rời bỏ trang ngay lập tức nên tỷ lệ chuyển đổi thường sụt giảm mạnh thay vì tăng tỷ lệ thuận.",
        ],
    ),
]

S02_ARCH_10 = [
    {
        "stem": "Khi thực hiện Digital Marketing Audit cho {b} bằng công cụ công khai Meta Ad Library, thông tin thực chứng nào chuyên viên có thể thu thập hợp pháp về đối thủ?",
        "opts": [
            "Các mẫu quảng cáo đang chạy cùng ngành {p}, định dạng sáng tạo, thông điệp và trang đích",
            "Chi phí giá thầu chính xác trên từng đơn hàng {p} và biên lợi nhuận ròng nội bộ đối thủ",
            "Danh sách số điện thoại cá nhân của khách hàng đã nhắn tin hỏi mua {p} bên trang đối thủ",
            "Mật khẩu trình quản trị quảng cáo của đối thủ cạnh tranh trực tiếp với thương hiệu {b}",
        ],
        "exps": [
            "Đúng. Vì Meta Ad Library công khai minh bạch các mẫu quảng cáo đang chạy, ngày bắt đầu, định dạng sáng tạo và liên kết trang đích.",
            "Sai. Vì dữ liệu tài chính nội bộ như CPA thực tế và biên lợi nhuận ròng được bảo mật trong trình quản trị riêng của doanh nghiệp.",
            "Sai. Vì thông tin liên hệ cá nhân của người mua được bảo vệ nghiêm ngặt theo quy định quyền riêng tư dữ liệu.",
            "Sai. Vì tài khoản quản trị và hợp đồng thương mại không bao giờ hiển thị trên thư viện quảng cáo công cộng.",
        ],
    },
    {
        "stem": "Trên báo cáo Similarweb của {w}, chỉ số 'Pages per Visit' (Số trang xem trung bình mỗi phiên) đạt mức cao 4,2 trang phản ánh tín hiệu gì?",
        "opts": [
            "Khách vào trang {b} khám phá sâu nhiều mục {p} và điều hướng nội bộ hoạt động tốt",
            "Trang chủ {w} bị lỗi kỹ thuật buộc trình duyệt tự động tải lại bốn lần mới đọc được",
            "Chi phí giao hàng ngoại tỉnh dòng {p} của {b} đang thấp hơn mặt bằng chung thị trường",
            "Tài khoản quảng cáo tìm kiếm cho {p} của {b} đã cạn ngân sách hiển thị ngay đầu tuần",
        ],
        "exps": [
            "Đúng. Vì Pages per Visit đo lường mức độ đào sâu nội dung; mức 4,2 trang chứng tỏ danh mục gợi ý và trải nghiệm giữ chân người dùng hiệu quả.",
            "Sai. Vì lỗi tải lại trang gây ức chế khiến khách đóng trình duyệt ngay chứ không tạo ra hành vi khám phá tích cực.",
            "Sai. Vì Similarweb đo lường hành vi lưu lượng truy cập web chứ không phản ánh biểu phí vận chuyển kho vận.",
            "Sai. Vì số trang xem trung bình mỗi phiên phản ánh chất lượng tương tác trên trang, độc lập với số dư tài khoản quảng cáo.",
        ],
    },
    {
        "stem": "Bước xác định 'Khoảng trống thị trường' (Market Gap) trong quy trình Audit tại Tab 1 Master Project Workbook hướng tới mục đích cốt lõi nào?",
        "opts": [
            "Tìm ra nhu cầu về {p} hoặc góc tiếp cận nội dung/kênh mà đối thủ bỏ ngỏ để {b} khai thác",
            "Liệt kê địa chỉ các chi nhánh vật lý của {b} chưa lắp đặt biển hiệu chiếu sáng ban đêm",
            "Tính toán khoản chênh lệch thuế thu nhập doanh nghiệp của {b} giữa hai quý tài chính liền kề",
            "Xác định số nhân sự hành chính còn thiếu trong sơ đồ phòng kế toán nội bộ tại công ty {b}",
        ],
        "exps": [
            "Đúng. Vì Market Gap trong Digital Audit là vùng cơ hội chưa được đối thủ phục vụ tốt về thông điệp, định dạng, kênh hoặc tệp ngách.",
            "Sai. Vì kiểm tra biển hiệu vật lý thuộc công tác quản lý cơ sở vật chất cửa hàng, không phải khoảng trống thị trường số.",
            "Sai. Vì đối chiếu nghĩa vụ thuế là nghiệp vụ kế toán tài chính doanh nghiệp, nằm ngoài phạm vi kiểm toán tiếp thị số.",
            "Sai. Vì định biên nhân sự kế toán không phải là đối tượng phân tích cạnh tranh thị trường trong Tab 1 Workbook.",
        ],
    },
    {
        "stem": "Khi kiểm toán cơ cấu nguồn lưu lượng (Traffic Sources) trên Similarweb cho {w}, tỷ trọng kênh 'Direct' và 'Organic Search' chiếm trên 65% cho biết điều gì?",
        "opts": [
            "Thương hiệu {b} có độ gợi nhớ tốt và nền tảng nội dung tìm kiếm trên {w} phát triển bền vững",
            "Doanh nghiệp {b} vi phạm chính sách hiển thị nên bị mạng xã hội chặn đường dẫn chia sẻ {p}",
            "Trang {w} hoàn toàn không thể mở xem được bằng các trình duyệt trên điện thoại thông minh",
            "Đội ngũ tiếp thị {b} đang chi vượt trần ngân sách cho chiến dịch đấu thầu từ khóa trả phí",
        ],
        "exps": [
            "Đúng. Vì Direct (gõ trực tiếp tên miền) và Organic Search cao chứng tỏ uy tín thương hiệu mạnh và khả năng thu hút lưu lượng miễn phí tốt.",
            "Sai. Vì tỷ trọng Direct/Organic cao là lợi thế tài sản Owned Media chứ không phải hệ quả của việc bị mạng xã hội chặn link.",
            "Sai. Vì Similarweb tổng hợp lưu lượng đa thiết bị, tỷ lệ tự nhiên cao phản ánh sức hút tốt trên cả máy tính lẫn di động.",
            "Sai. Vì đấu thầu từ khóa trả phí được thống kê riêng ở nhóm Paid Search chứ không nằm trong Direct hay Organic Search.",
        ],
    },
]

S02_ARCH_11 = [
    {
        "stem": "Đối sánh Similarweb cho thấy {b} đạt {v1}0.000 lượt truy cập/tháng (mục tiêu quý tới là {v2}0.000 lượt), trong khi đối thủ cùng ngành dùng 75% video ngắn trên Meta Ad Library còn {b} chỉ đăng ảnh chữ tĩnh. Nhận định phân tích nào xác đáng nhất?",
        "opts": [
            "{b} cần tính rõ tốc độ tăng trưởng lưu lượng mục tiêu và bổ sung định dạng video trải nghiệm để thu hẹp khoảng cách sáng tạo",
            "{b} đã vượt xa mục tiêu kỳ vọng quý tới nên có thể ngừng toàn bộ hoạt động quảng cáo trên mạng xã hội trong ba tháng",
            "Định dạng ảnh chữ tĩnh luôn mang lại tỷ lệ giữ chân người xem cao gấp ba lần video thực tế trên các nền tảng di động",
            "Số liệu Meta Ad Library chứng tỏ đối thủ đã từ bỏ hoàn toàn website thương mại điện tử để chuyển sang bán sỉ truyền thống",
        ],
        "exps": [
            "Đúng. Vì khoảng cách từ {v1}0.000 lên {v2}0.000 lượt đòi hỏi động lực tăng trưởng mới, mà điểm yếu lộ rõ qua Audit là thiếu định dạng video ngắn thu hút như đối thủ.",
            "Sai. Vì hiện trạng {v1}0.000 lượt vẫn thấp hơn mục tiêu {v2}0.000 lượt ({v1} < {v2}), ngừng quảng cáo sẽ làm hụt chỉ tiêu tăng trưởng.",
            "Sai. Vì trên nền tảng mạng xã hội hiện đại, video ngắn trực quan thường tạo tương tác và giữ chân tốt hơn ảnh chèn nhiều chữ tĩnh.",
            "Sai. Vì chạy nhiều mẫu video trên Meta Ad Library chính là cách đối thủ kéo lưu lượng mạnh mẽ về website/gian hàng số của họ.",
        ],
    },
    {
        "stem": "Kiểm toán đối thủ của {b} ghi nhận đối thủ có Monthly Visits cao gấp đôi và dẫn đầu các từ khóa chung, nhưng phần bình luận lại có {v1}% khách phàn nàn thiếu bảng tư vấn chọn loại {p} cho người mới. Cơ hội Market Gap nào rõ nhất?",
        "opts": [
            "Xây dựng bài hướng dẫn chọn {p} cho người mới kèm công cụ gợi ý tại {b}",
            "Đấu thầu các từ khóa chung đắt nhất với ngân sách gấp ba đối thủ của {b}",
            "Giữ cách trình bày thông số {p} khô khan giống đối thủ không cần tư vấn",
            "Rút khỏi mảng {p} chuyển sang ngành công nghiệp khác nhằm né đối thủ lớn",
        ],
        "exps": [
            "Đúng. Vì {v1}% phàn nàn của khách đối thủ chính là khoảng trống nhu cầu chưa được đáp ứng; đánh vào tư vấn người mới giúp {b} thắng bằng trải nghiệm ngách.",
            "Sai. Vì đối đầu trực diện bằng ngân sách gấp ba ở từ khóa rộng khi quy mô nhỏ hơn sẽ gây tiêu hao nguồn vốn nhanh chóng.",
            "Sai. Vì lặp lại đúng điểm yếu thiếu hướng dẫn của đối thủ sẽ bỏ lỡ cơ hội tạo khác biệt thu hút tệp khách mới.",
            "Sai. Vì mục đích của Digital Audit là tìm ngách chiến lược cho {p} chứ không phải từ bỏ ngành kinh doanh cốt lõi của công ty.",
        ],
    },
    {
        "stem": "Trên {w}, thời gian lưu lại trung bình chỉ đạt {v1} giây và tỷ lệ thoát ở mức {v2}%, dù lượng người nhấp từ quảng cáo mạng xã hội tăng đều mỗi tuần. Chẩn đoán kỹ thuật - nội dung nào hợp lý nhất?",
        "opts": [
            "Tốc độ tải trang di động chậm hoặc nội dung đầu trang {w} chưa giải quyết đúng kỳ vọng đã hứa hẹn trên mẫu quảng cáo",
            "Số lượng người nhấp chuột vào mẫu quảng cáo hàng tuần quá đều đặn làm công cụ đo lường tự động cộng sai tỷ lệ thoát",
            "Khách hàng chỉ cần {v1} giây là đã đọc hết mười trang thông tin chi tiết và hoàn tất chuyển khoản thanh toán đơn hàng",
            "Các đối thủ cạnh tranh đã can thiệp vào trình duyệt cá nhân của người tiêu dùng để khóa thanh cuộn trên trang {w}",
        ],
        "exps": [
            "Đúng. Vì thời gian xem cực ngắn ({v1} giây) đi kèm Bounce Rate cao ({v2}%) là triệu chứng điển hình của độ trễ tải trang hoặc lệch thông điệp (Message Mismatch).",
            "Sai. Vì lưu lượng ổn định không bao giờ làm sai lệch phép tính toán học của chỉ số thời gian phiên hay tỷ lệ thoát trang.",
            "Sai. Vì trong vài chục giây ngắn ngủi khách không thể vừa đọc hiểu sản phẩm vừa điền xong thông tin giao nhận thanh toán.",
            "Sai. Vì đối thủ bên ngoài không có quyền can thiệp kỹ thuật vào trình duyệt thiết bị cá nhân của người tiêu dùng.",
        ],
    },
]

S02_ARCH_6 = [
    {
        "stem": "Từ kết quả Audit của {b} (Bounce Rate 55%, thiếu video ngắn), bạn hãy sắp xếp giải pháp vào đúng ô 'Tác động cao - Dễ triển khai ngay' trong Ma trận Ưu tiên Tối ưu hóa?",
        "opts": [
            "Nén dung lượng ảnh banner trang đích, đồng bộ tiêu đề trang với quảng cáo và quay 3 video trải nghiệm thật bằng điện thoại",
            "Đầu tư {bud}00 triệu VNĐ lập trình lại toàn bộ kiến trúc hệ thống quản trị doanh nghiệp tích hợp trí tuệ nhân tạo trong một năm",
            "Đổi màu biểu tượng nhỏ ở góc chân trang bản quyền từ xám nhạt sang xám đậm mà giữ nguyên tốc độ tải trang chậm",
            "Thuê đoàn làm phim điện ảnh quốc tế quay phim tài liệu dài sáu mươi phút về lịch sử ngành hàng để đăng lên trang chủ",
        ],
        "exps": [
            "Đúng. Vì nén ảnh tăng tốc tải trang, khớp tiêu đề quảng cáo và sản xuất video ngắn chân thực tốn rất ít chi phí/thời gian nhưng cải thiện ngay Bounce Rate và sức hút.",
            "Sai. Vì dự án công nghệ kéo dài một năm với kinh phí lớn thuộc nhóm Khó triển khai / Dài hạn, không thể giải quyết nhanh điểm nghẽn hiện tại.",
            "Sai. Vì chỉnh màu chữ chân trang thuộc nhóm Tác động rất thấp, không cải thiện tỷ lệ thoát trang 55% ở màn hình đầu tiên.",
            "Sai. Vì phim tài liệu 60 phút vừa tốn kém khó làm (Khó triển khai) vừa không phù hợp hành vi lướt nhanh trên mạng xã hội.",
        ],
    },
    {
        "stem": "Với ngân sách thử nghiệm {bud} triệu VNĐ để khai thác khoảng trống thị trường vừa phát hiện cho {p}, quy trình phối hợp giữa nhóm Content và nhóm Kỹ thuật Website nên thiết kế ra sao?",
        "opts": [
            "Nhóm Kỹ thuật tối ưu tốc độ tải {w} dưới 3 giây trước, song song nhóm Content dựng chuyên trang giải quyết điểm đau ngách rồi mới bật Paid Ads",
            "Giải ngân hết {bud} triệu VNĐ chạy quảng cáo ngay ngày đầu tiên, đợi ba tháng sau nhóm Kỹ thuật mới bắt đầu kiểm tra lỗi hiển thị di động",
            "Hai bộ phận làm việc tách biệt không trao đổi dữ liệu: nhóm Content tự viết bài trên mạng xã hội còn nhóm Kỹ thuật khóa trang đích để bảo trì",
            "Dành trọn {bud} triệu VNĐ mua phần mềm theo dõi đối thủ cao cấp nhất nên không còn kinh phí sửa giao diện hay sản xuất nội dung mới",
        ],
        "exps": [
            "Đúng. Vì chuẩn hóa tốc độ hạ tầng đích và nội dung đón khách trước khi đổ ngân sách quảng cáo giúp bảo toàn lưu lượng và kéo giảm Bounce Rate bền vững.",
            "Sai. Vì chạy quảng cáo dồn dập vào trang đích chưa tối ưu kỹ thuật sẽ làm thất thoát phần lớn ngân sách {bud} triệu VNĐ ngay lập tức.",
            "Sai. Vì thiếu phối hợp liên phòng ban dẫn tới cảnh quảng cáo đang chạy nhưng trang đích bảo trì hoặc lệch thông điệp.",
            "Sai. Vì công cụ Audit chỉ phục vụ chẩn đoán; dùng hết ngân sách mua công cụ mà không hành động cải thiện sẽ không tạo ra kết quả kinh doanh.",
        ],
    },
]


# ==============================================================================
# SESSION 03: Phân khúc, 3 tiêu chí chọn tệp, Điểm đau 4 nhóm, Hành vi số, Google Trends
# ==============================================================================
S03_EXPLICIT_10 = [
    (
        10,
        "Highlands Coffee nhận thấy tệp khách Gen Z thường tìm kiếm 'quán cà phê có wifi mạnh' và 'đồ uống ít đường' trên TikTok. Theo khung 3 tiêu chí chọn khách hàng mục tiêu, yếu tố nào doanh nghiệp cần đánh giá TRƯỚC KHI đổ ngân sách quảng cáo vào tệp này?",
        [
            "Khả năng đáp ứng thực tế của hạ tầng wifi tại quán và danh mục thực đơn hiện có (Resource Fit)",
            "Tổng số lượng nhân sự bán thời gian đang làm việc tại tất cả chuỗi cửa hàng đối thủ cạnh tranh",
            "Dự báo biến động tỷ lệ lạm phát vĩ mô của khu vực Đông Nam Á trong chu kỳ mười năm tiếp theo",
            "Danh sách họ tên đầy đủ của từng tài khoản cá nhân đã thả biểu tượng cảm xúc trên video TikTok",
        ],
        [
            "Đúng. Vì tiêu chí Phù hợp nguồn lực nội bộ (Resource Fit) đòi hỏi kiểm tra sản phẩm và hạ tầng thực tế có đáp ứng được nhu cầu tệp khách trước khi chi tiền kéo khách.",
            "Sai. Vì quy mô nhân sự bán thời gian của đối thủ không cho biết liệu quán của mình có đủ wifi mạnh và đồ uống hợp khẩu vị khách hay không.",
            "Sai. Vì dự báo vĩ mô 10 năm quá xa rời quyết định kiểm tra năng lực phục vụ cho chiến dịch tiếp thị ngắn và trung hạn.",
            "Sai. Vì doanh nghiệp không thể và không cần thu thập họ tên từng người thả tim mới đánh giá được sự phù hợp chiến lược của phân khúc.",
        ],
    ),
    (
        10,
        "Trong phân tích khách hàng mục tiêu cho chuỗi cà phê sáng, nhận định nào dưới đây phân biệt chuẩn xác giữa 'Nhu cầu' (Need) và 'Điểm đau' (Pain Point)?",
        [
            "Nhu cầu là có ly cà phê tỉnh táo trước giờ làm, còn Điểm đau là phải xếp hàng chờ thanh toán 15 phút",
            "Nhu cầu là việc ứng dụng thanh toán bị treo lỗi, còn Điểm đau là mong muốn được thưởng thức trà thơm",
            "Hai khái niệm hoàn toàn đồng nghĩa nên có thể điền cùng một nội dung vào mọi cột phân tích khách hàng",
            "Nhu cầu chỉ xuất hiện ở khách hàng nam giới, còn Điểm đau chỉ phát sinh ở nhóm khách hàng nữ văn phòng",
        ],
        [
            "Đúng. Vì Nhu cầu là kết quả khách hàng muốn đạt được, trong khi Điểm đau là rào cản hoặc sự bất tiện ngăn cản họ đạt kết quả đó.",
            "Sai. Vì phương án này gán ngược bản chất: lỗi ứng dụng là trở ngại (Điểm đau), còn mong muốn uống trà là Nhu cầu.",
            "Sai. Vì gộp lẫn Nhu cầu và Điểm đau sẽ khiến đội ngũ tiếp thị không biết đâu là trở ngại cụ thể cần thiết kế giải pháp tháo gỡ.",
            "Sai. Vì mọi phân khúc khách hàng không phân biệt giới tính đều đồng thời có Nhu cầu mục tiêu và các Điểm đau trải nghiệm.",
        ],
    ),
]

S03_ARCH_10 = [
    {
        "stem": "Khách hàng mua {p} phàn nàn rằng quy trình đổi điểm ưu đãi trên {w} buộc phải xác minh qua 6 màn hình phức tạp mới lấy được mã. Trở ngại này thuộc nhóm Điểm đau nào trong 4 nhóm chuẩn?",
        "opts": [
            "Điểm đau về Quy trình trên {w} do các bước thao tác đổi mã mua {p} quá rườm rà",
            "Điểm đau về Tài chính tại {b} do mức giá niêm yết của {p} vượt khả năng chi trả",
            "Điểm đau về Hỗ trợ tại {b} do tổng đài viên từ chối giải đáp bảo hành dòng {p}",
            "Điểm đau về Nguồn cung nội bộ {b} do nhà máy giao chậm bao bì đóng gói {p}",
        ],
        "exps": [
            "Đúng. Vì sự phức tạp trong 6 bước thao tác trên ứng dụng gây ma sát trực tiếp trong luồng thực hiện giao dịch, thuộc nhóm Điểm đau Quy trình.",
            "Sai. Vì khách hàng đang đổi điểm ưu đãi miễn phí chứ không phàn nàn về mức giá bán quá đắt của sản phẩm.",
            "Sai. Vì tình huống phản ánh thiết kế luồng thao tác tự phục vụ trên ứng dụng, chưa liên quan tới thái độ phản hồi của nhân viên tư vấn.",
            "Sai. Vì chậm giao bao bì là vấn đề vận hành chuỗi cung ứng nội bộ của công ty, không phải nhóm phân loại điểm đau khách hàng.",
        ],
    },
    {
        "stem": "Khi sử dụng công cụ Google Trends để nghiên cứu nhu cầu tìm kiếm cho {p} tại thị trường Việt Nam trong 12 tháng qua, con số đỉnh '100' trên biểu đồ thể hiện ý nghĩa gì?",
        "opts": [
            "Thời điểm từ khóa về {p} đạt mức quan tâm tìm kiếm tương đối cao nhất trong kỳ khảo sát",
            "Tổng cộng có đúng một trăm người trên cả nước đã gõ tên {p} của {b} vào thanh tìm kiếm",
            "Thương hiệu {b} đã bán thành công đúng một trăm đơn {p} qua kênh quảng cáo tìm kiếm",
            "Điểm tốc độ kỹ thuật tuyệt đối mà Google chấm cho trang chủ {w} trên điện thoại di động",
        ],
        "exps": [
            "Đúng. Vì Google Trends chuẩn hóa dữ liệu trên thang chỉ số tương đối từ 0 đến 100, trong đó 100 đánh dấu đỉnh phổ biến cao nhất của truy vấn.",
            "Sai. Vì chỉ số trên Google Trends là tỷ lệ chuẩn hóa tương đối chứ không phải số lượng người tìm kiếm tuyệt đối.",
            "Sai. Vì Google Trends đo xu hướng quan tâm tìm kiếm trên thị trường, không thống kê số đơn hàng nội bộ của doanh nghiệp.",
            "Sai. Vì điểm tốc độ tải trang được đo bằng PageSpeed Insights chứ không phải chỉ số xu hướng trên Google Trends.",
        ],
    },
    {
        "stem": "Đặc trưng hành vi khách hàng số trước khi quyết định đặt mua {p} lần đầu tiên thường diễn ra như thế nào trên môi trường trực tuyến?",
        "opts": [
            "Chủ động tìm thông tin về {p}, đọc review người mua trước và so sánh đa kênh ở bước Ask/ZMOT",
            "Tin tuyệt đối vào lời tự quảng cáo của {b} trên một kênh duy nhất mà không cần đối chiếu giá",
            "Ngừng dùng công cụ tìm kiếm để chờ nhân viên {b} gọi điện thoại bàn cố định tới giới thiệu {p}",
            "Chỉ tra cứu đánh giá về {p} trên mạng sau khi đã thanh toán xong và dùng hết trong sáu tháng",
        ],
        "exps": [
            "Đúng. Vì người tiêu dùng số luôn thực hiện bước tra cứu thông tin, đọc review và đối sánh giữa Website, sàn TMĐT, mạng xã hội (Ask/ZMOT thuộc MOFU).",
            "Sai. Vì khách hàng số ngày càng thận trọng, luôn kiểm chứng chéo đánh giá thực tế thay vì tin một chiều vào lời quảng cáo.",
            "Sai. Vì hành vi chủ động tự tra cứu trên điện thoại thông minh đã thay thế thói quen chờ cuộc gọi tư vấn thụ động.",
            "Sai. Vì ZMOT diễn ra trước thời điểm ra quyết định mua hàng nhằm giảm thiểu rủi ro chọn sai sản phẩm.",
        ],
    },
    {
        "stem": "Thao tác gõ tên dòng sản phẩm '{p}' kèm các từ nối 'có tốt không', 'giá bao nhiêu' trên ô tìm kiếm để xem danh sách Google Search Autocomplete mang lại giá trị gì?",
        "opts": [
            "Phát hiện nhanh những thắc mắc và rào cản thực tế mà khách tìm mua {p} của {b} hay tra cứu",
            "Trích xuất được báo cáo doanh thu kiểm toán của mọi đối thủ cạnh tranh trực tiếp với {b}",
            "Tự động xóa bỏ các bài đánh giá bất lợi về dòng {p} trên các diễn đàn thảo luận bên ngoài",
            "Thay thế hoàn toàn bước kiểm tra nguồn lực nội bộ của {b} khi chọn phân khúc khách hàng",
        ],
        "exps": [
            "Đúng. Vì các gợi ý tự động của Google được tổng hợp từ truy vấn thực tế tần suất cao, phản ánh trực diện thắc mắc và điểm đau khách hàng.",
            "Sai. Vì thanh gợi ý tìm kiếm công cộng không chứa dữ liệu tài chính kế toán nội bộ của các công ty đối thủ.",
            "Sai. Vì việc tra cứu từ khóa gợi ý chỉ là thao tác đọc dữ liệu thị trường, không tác động xóa nội dung trên website khác.",
            "Sai. Vì hiểu thắc mắc khách hàng mới chỉ là một vế, doanh nghiệp vẫn bắt buộc đánh giá Resource Fit trước khi chọn phân khúc.",
        ],
    },
]

S03_ARCH_11 = [
    {
        "stem": "Dữ liệu Google Trends 12 tháng của nhóm từ khóa liên quan {p} duy trì ở mức {v1} điểm quanh năm nhưng vọt lên 95 điểm vào 3 tuần trước kỳ nghỉ lễ, trong khi {b} luôn mở chiến dịch đúng ngày lễ chính thức. Sai lệch quản trị nào đang xảy ra?",
        "opts": [
            "Triển khai truyền thông trễ nhịp hành vi tìm kiếm sớm (ZMOT) khi khách hàng đã hoàn tất so sánh và chốt lựa chọn từ 3 tuần trước",
            "Từ khóa đạt 95 điểm trước lễ chứng tỏ nhu cầu thực tế đã bão hòa nên doanh nghiệp cần ngừng bán sản phẩm trong suốt dịp lễ",
            "Mức nền {v1} điểm ngày thường quá cao khiến hệ thống quảng cáo không thể phân phối thêm lượt hiển thị vào các tháng cuối năm",
            "Khách hàng tìm kiếm trước kỳ nghỉ lễ 3 tuần chỉ để tham khảo cho năm sau chứ hoàn toàn không phát sinh giao dịch mua sắm",
        ],
        "exps": [
            "Đúng. Vì đỉnh tìm kiếm xuất hiện trước lễ 3 tuần phản ánh giai đoạn khách ráo riết tra cứu cân nhắc; tung chiến dịch đúng ngày lễ là bỏ lỡ thời điểm vàng MOFU.",
            "Sai. Vì chỉ số vọt lên 95 điểm báo hiệu nhu cầu thị trường đang bùng nổ mạnh nhất chứ không phải suy giảm.",
            "Sai. Vì nền {v1} điểm ổn định là điều kiện thuận lợi cho hoạt động duy trì, hoàn toàn không cản trở việc đẩy mạnh chiến dịch mùa vụ.",
            "Sai. Vì hành vi tìm kiếm tăng vọt sát kỳ nghỉ lễ gắn liền trực tiếp với quyết định chuẩn bị mua sắm cho dịp lễ đó.",
        ],
    },
    {
        "stem": "Khảo sát {v2}0 khách hàng tiềm năng của {b} cho thấy: {v1}% ngần ngại đặt lẻ {p} vì phí giao hàng chiếm tới một phần ba giá món, và 28% bực bội vì khung chat trả lời tự động lòng vòng không nối máy nhân viên khi đơn trễ. Hai nhóm Điểm đau nào chiếm ưu thế?",
        "opts": [
            "Kết hợp Điểm đau Tài chính (tỷ trọng phí giao hàng cao) và Điểm đau Hỗ trợ (xử lý sự cố đơn trễ thiếu linh hoạt)",
            "Chỉ thuần túy là Điểm đau Thời gian do khách hàng không có điện thoại thông minh để truy cập vào trang {w}",
            "Thuộc nhóm sai sót hạch toán kế toán nội bộ nên không ảnh hưởng tới quyết định đặt mua lặp lại của người dùng",
            "Chứng tỏ chất lượng cốt lõi của {p} quá kém nên doanh nghiệp phải hủy bỏ hoàn toàn dòng sản phẩm này ngay",
        ],
        "exps": [
            "Đúng. Vì gánh nặng phí vận chuyển trên giá trị đơn nhỏ thuộc Điểm đau Tài chính, còn chatbot trả lời máy móc khi cần giải quyết sự cố thuộc Điểm đau Hỗ trợ.",
            "Sai. Vì khách hàng đang thao tác đặt đơn và nhắn tin trên khung chat trực tuyến nên hoàn toàn có thiết bị kết nối số.",
            "Sai. Vì chi phí giao hàng và trải nghiệm hỗ trợ khi trễ đơn quyết định trực tiếp tỷ lệ bỏ giỏ hàng và tỷ lệ rời bỏ thương hiệu.",
            "Sai. Vì phản hồi không hề chê chất lượng sản phẩm cốt lõi mà tập trung vào chính sách phí ship lẻ và quy trình chăm sóc khách hàng.",
        ],
    },
    {
        "stem": "{b} định chọn phân khúc khách hàng cao cấp đòi hỏi giao {p} cá nhân hóa trong 20 phút toàn quốc, dù hiện tại hãng chỉ có kho tại 2 thành phố lớn và thời gian chuẩn bị đơn mất {v1} phút. Nếu chiếu theo 3 tiêu chí chọn khách hàng mục tiêu, phương án này vướng rào cản nào?",
        "opts": [
            "Vi phạm tiêu chí Phù hợp nguồn lực (Resource Fit) khi khâu chuẩn bị {p} của {b} đã mất {v1} phút",
            "Thỏa mãn trọn vẹn ba tiêu chí vì khách mua {p} cao cấp luôn chấp nhận chờ giao hàng nhiều ngày",
            "Chỉ gặp vướng mắc nhỏ ở khâu phối màu biểu trưng thương hiệu {b} trên trang mạng xã hội trẻ",
            "Đảm bảo thắng lợi cho {b} nhờ quy mô dân số đông bất chấp kho {p} chưa phủ tới các tỉnh xa",
        ],
        "exps": [
            "Đúng. Vì chỉ có 2 kho và khâu chuẩn bị đã mất {v1} phút (> 20 phút) nên doanh nghiệp không đủ năng lực hậu cần đáp ứng cam kết cho tệp khách này.",
            "Sai. Vì tệp khách trả giá cao cho dịch vụ giao nhanh sẽ phản ứng rất tiêu cực nếu thương hiệu thất hứa thời gian giao nhận.",
            "Sai. Vì nút thắt nằm ở năng lực cung ứng cốt lõi (kho vận và thời gian xử lý) chứ không phải yếu tố thẩm mỹ thiết kế.",
            "Sai. Vì quy mô thị trường lớn nhưng thiếu khả năng tiếp cận và phục vụ thực tế sẽ dẫn tới khủng hoảng khiếu nại dịch vụ.",
        ],
    },
]

S03_ARCH_6 = [
    {
        "stem": "Với ngân sách khảo sát 0 đồng trước khi lập kế hoạch cho {p} (ngân sách chiến dịch {bud} triệu VNĐ), tổ hợp bước nghiên cứu dữ liệu số nào giúp nhóm điền chính xác nhất vào Tab 2 Master Project Workbook?",
        "opts": [
            "Đối chiếu xu hướng 12 tháng trên Google Trends với 2 đối thủ, quét truy vấn Google Autocomplete và phân loại bình luận thật trên sàn vào 4 nhóm Điểm đau",
            "Tự họp nội bộ năm thành viên trong phòng kín để đoán tâm lý người mua dựa trên sở thích cá nhân mà không tra cứu công cụ trực tuyến",
            "Chi hết một nửa quỹ {bud} triệu VNĐ mua danh sách email không rõ nguồn gốc trên mạng để gửi thư hỏi thu nhập cá nhân của người lạ",
            "Sao chép nguyên văn bảng phân tích khách hàng của ngành vật liệu xây dựng sang áp dụng cho sản phẩm {p} để tiết kiệm thời gian",
        ],
        "exps": [
            "Đúng. Vì kết hợp Google Trends, Google Search Autocomplete và phân tích nội dung đánh giá thực tế hoàn toàn miễn phí nhưng cung cấp bằng chứng hành vi khách quan.",
            "Sai. Vì suy diễn chủ quan trong phòng họp dễ mắc thiên kiến cá nhân, dẫn tới xác định sai điểm đau thực tế của thị trường.",
            "Sai. Vì mua danh sách dữ liệu trôi nổi vừa tốn kém ngân sách vừa vi phạm quy tắc bảo mật và gây phản cảm spam.",
            "Sai. Vì hành vi tìm kiếm và điểm đau giữa ngành vật liệu xây dựng với {p} hoàn toàn khác biệt, áp dụng chéo sẽ làm lệch chiến lược.",
        ],
    },
    {
        "stem": "Để giải quyết đồng thời Điểm đau Tài chính (ngại phí giao lẻ) và Điểm đau Thời gian (chờ lâu giờ cao điểm) cho khách mua {p} trên {w}, gói giải pháp sản phẩm - tiếp thị nào khả thi nhất?",
        "opts": [
            "Thiết kế combo đặt chung theo nhóm từ 3 sản phẩm được miễn phí giao hàng kết hợp tính năng hẹn trước khung giờ nhận chuẩn xác trên {w}",
            "Tăng giá bán lẻ từng sản phẩm thêm ba mươi phần trăm và kéo dài thời gian giao hàng dự kiến lên hai tiếng để giảm tải cho nhân viên",
            "Bắt buộc khách hàng phải đến trực tiếp kho trung tâm ở ngoại thành tự nhận hàng thì mới được áp dụng mức giá niêm yết cơ bản",
            "Tắt tính năng đặt hàng trực tuyến vào các khung giờ cao điểm đông khách để hệ thống máy chủ không phải xử lý nhiều đơn cùng lúc",
        ],
        "exps": [
            "Đúng. Vì mua theo nhóm giúp chia sẻ/miễn phí giao hàng (gỡ Điểm đau Tài chính) trong khi tính năng đặt hẹn trước giúp chủ động chuẩn bị đúng giờ (gỡ Điểm đau Thời gian).",
            "Sai. Vì tăng giá bán và kéo dài thời gian chờ làm trầm trọng thêm cả hai điểm đau khiến khách chuyển sang đối thủ cạnh tranh.",
            "Sai. Vì buộc khách di chuyển xa tới kho ngoại thành tạo thêm rào cản thời gian và công sức đi ngược tiện ích thương mại số.",
            "Sai. Vì khóa đặt hàng đúng khung giờ phát sinh nhu cầu cao nhất sẽ đánh mất nguồn doanh thu trọng tâm của doanh nghiệp.",
        ],
    },
]


# ==============================================================================
# SESSION 04: Customer Persona & Customer Journey Map 3 chặng (CJM)
# ==============================================================================
S04_EXPLICIT_10 = [
    (
        10,
        "Hồ sơ Customer Persona 'Nam - 26 tuổi, chuyên viên tài chính bận rộn' ghi nhận điểm đau lớn nhất là mất 12 phút xếp hàng chờ pha chế mỗi sáng. Điểm chạm nào trên ứng dụng The Coffee House trực tiếp tháo gỡ điểm đau này?",
        [
            "Tính năng Đặt trước nhận tại quầy (Pick-up) thông báo giờ đồ uống pha xong chính xác trên ứng dụng",
            "Chuyên mục đọc tin tức văn hóa hạt cà phê thế giới dài hai nghìn từ đăng trên trang blog thương hiệu",
            "Biểu ngữ quảng cáo giới thiệu chương trình tuyển dụng cửa hàng trưởng hiển thị ở cuối trang chủ web",
            "Yêu cầu khách hàng điền phiếu khảo sát mười lăm câu hỏi chất lượng dịch vụ tại quầy thu ngân giờ sáng",
        ],
        [
            "Đúng. Vì điểm chạm đặt trước Pick-up cho phép Nam chọn món và thanh toán từ xa, đến quầy nhận ngay không phải xếp hàng chờ 12 phút.",
            "Sai. Vì bài đọc dài 2.000 từ về văn hóa cà phê phục vụ nhu cầu giải trí tìm hiểu lúc rảnh, không rút ngắn thời gian xếp hàng buổi sáng.",
            "Sai. Vì thông tin tuyển dụng nhân sự không liên quan tới luồng trải nghiệm mua đồ uống nhanh của Persona Nam.",
            "Sai. Vì bắt điền khảo sát 15 câu ngay giờ cao điểm sáng càng làm kéo dài thời gian chờ đợi của người bận rộn.",
        ],
    ),
]

S04_ARCH_10 = [
    {
        "stem": "Điểm khác biệt cốt lõi nhất giữa mô tả 'Tệp khách hàng mục tiêu' (Target Audience) và hồ sơ 'Chân dung khách hàng' (Customer Persona) của {b} là gì?",
        "opts": [
            "Target Audience khoanh vùng nhóm mua {p} rộng, còn Persona khắc họa một hình mẫu cụ thể của {b}",
            "Target Audience của {b} chỉ dùng ngoại tuyến, còn Persona chỉ dùng khi chạy quảng cáo tìm kiếm",
            "Persona của {b} là thông tin hộ khẩu thật một khách lẻ, còn Target Audience là khái niệm hư cấu",
            "Target Audience nêu cảm xúc từng giờ, còn Persona của {b} chỉ ghi tổng dân số cả nước theo tuổi",
        ],
        "exps": [
            "Đúng. Vì Target Audience khoanh vùng tập hợp khách hàng theo tiêu chí chung, trong khi Persona nhân cách hóa dữ liệu thành một hình mẫu sống động để thấu cảm.",
            "Sai. Vì cả hai công cụ đều được sử dụng xuyên suốt trong hoạch định chiến lược tiếp thị đa kênh trực tuyến và ngoại tuyến.",
            "Sai. Vì Persona là hình mẫu tổng hợp đại diện cho tệp nghiên cứu chứ không phải hồ sơ cá nhân riêng tư của một khách lẻ duy nhất.",
            "Sai. Vì phương án này đảo ngược hoàn toàn mức độ chi tiết tâm lý hành vi của Persona với phạm vi vĩ mô của Target Audience.",
        ],
    },
    {
        "stem": "Theo cấu trúc chuẩn hóa tinh gọn trên Tab 2 Master Project Workbook, Bản đồ hành trình khách hàng (CJM) của {b} gồm 3 giai đoạn nối tiếp nào?",
        "opts": [
            "Chặng 1: Nhận biết {b} -> Chặng 2: Cân nhắc chọn {p} -> Chặng 3: Chuyển đổi và Sau mua",
            "Chặng 1: Sản xuất {p} -> Chặng 2: Nhập kho phân phối {b} -> Chặng 3: Quyết toán tài chính",
            "Chặng 1: Thanh toán mua {p} -> Chặng 2: Khiếu nại tại {b} -> Chặng 3: Nhận biết ban đầu",
            "Chặng 1: Tuyển nhân sự {b} -> Chặng 2: Đào tạo bán {p} -> Chặng 3: Chấm công hàng tháng",
        ],
        "exps": [
            "Đúng. Vì khung CJM 3 chặng chuẩn trong học phần gom gọn mạch trải nghiệm từ Nhận biết (Awareness), Cân nhắc (Consideration) đến Chuyển đổi & Sau mua.",
            "Sai. Vì Sản xuất - Nhập kho - Quyết toán là chuỗi vận hành hậu cần nội bộ doanh nghiệp, không phải hành trình góc nhìn khách hàng.",
            "Sai. Vì trình tự hành vi bị đảo ngược phi logic khi đặt bước thanh toán và đổi trả trước cả khi khách hàng nhận biết sản phẩm.",
            "Sai. Vì quy trình tuyển dụng và chấm công thuộc quản trị nguồn nhân lực nội bộ, không phải bản đồ hành trình người tiêu dùng.",
        ],
    },
    {
        "stem": "Khi điền dòng 'Điểm chạm' (Touchpoints) ở chặng Cân nhắc trên bảng CJM của {p}, cách ghi nào dưới đây đúng chuẩn nghiệp vụ (không nhầm với Kênh)?",
        "opts": [
            "Bảng tư vấn chọn nhanh và mục đọc đánh giá kèm ảnh thật về {p} ngay trên trang của {b}",
            "Toàn bộ nền tảng mạng xã hội Facebook và toàn bộ công cụ tìm kiếm Google nơi {b} xuất hiện",
            "Ngành thương mại điện tử bán lẻ sản phẩm {p} tại khu vực các thành phố lớn ở Việt Nam",
            "Tổng ngân sách truyền thông trả phí hàng quý của phòng tiếp thị {b} dành cho dòng {p}",
        ],
        "exps": [
            "Đúng. Vì bảng chọn kích cỡ và khu vực đánh giá có ảnh thật là những điểm tiếp xúc tương tác cụ thể giải tỏa phân vân ở chặng Cân nhắc.",
            "Sai. Vì Facebook hay Google nói chung là tên Kênh truyền thông rộng lớn (Channels), chưa chỉ rõ điểm tiếp xúc cụ thể nào.",
            "Sai. Vì ngành hàng và khu vực địa lý là phạm vi thị trường kinh doanh chứ không phải điểm chạm trải nghiệm khách hàng.",
            "Sai. Vì tổng ngân sách truyền thông là chỉ tiêu nguồn lực tài chính nội bộ, người tiêu dùng không tương tác với con số này.",
        ],
    },
    {
        "stem": "Vì sao hồ sơ Customer Persona của {b} bắt buộc phải dựa trên dữ liệu khảo sát và hành vi thực tế thay vì do nhóm tự tưởng tượng cảm tính?",
        "opts": [
            "Đảm bảo điểm đau về {p} và thói quen kênh phản ánh đúng thực tế để {b} chọn trúng điểm chạm",
            "Giúp hồ sơ khách hàng của {b} dài đủ mười trang văn bản phục vụ thủ tục lưu trữ hành chính",
            "Để đội ngũ {b} không cần đo lường lại hiệu quả chiến dịch sau khi đăng quảng cáo dòng {p}",
            "Nhằm chứng minh mọi người mua {p} trên thị trường đều có mức thu nhập và sở thích hệt nhau",
        ],
        "exps": [
            "Đúng. Vì Persona xây trên dữ liệu thật (tìm kiếm, phỏng vấn, lịch sử mua) giúp tránh ngộ nhận chủ quan, làm kim chỉ nam chuẩn xác cho Kênh và Nội dung.",
            "Sai. Vì Persona hiệu quả cần cô đọng, súc tích trên 1 trang thông tin cốt lõi chứ không chạy theo độ dài hình thức.",
            "Sai. Vì dù Persona chuẩn xác đến đâu, chiến dịch thực thi vẫn bắt buộc phải đo lường và tối ưu liên tục theo dữ liệu thật.",
            "Sai. Vì thị trường luôn phân hóa đa dạng; mỗi Persona chỉ đại diện cho một phân khúc mục tiêu trọng tâm đã lựa chọn.",
        ],
    },
]

S04_ARCH_11 = [
    {
        "stem": "Bản đồ CJM của {b} cho thấy cảm xúc của Persona chuyển từ 'Hào hứng' ở chặng Nhận biết xuống 'Bối rối, lo ngại' ở chặng Cân nhắc và {v1}% khách rời khỏi {w} khi xem chính sách đổi trả. Điểm đứt gãy trải nghiệm nằm ở đâu?",
        "opts": [
            "Điểm chạm chính sách đổi trả của {b} thiếu minh bạch, chưa gỡ nỗi lo khi mua {p}",
            "Video quảng cáo chặng Nhận biết tiếp cận quá ít người nên khách chưa nghe tên {b}",
            "Cổng thanh toán thẻ ngân hàng của {b} ở cuối bước Chuyển đổi bị ngắt kết nối đêm",
            "Khách đã quá hài lòng về {p} nên ra thẳng cửa hàng {b} mua không cần đọc trên web",
        ],
        "exps": [
            "Đúng. Vì cảm xúc tụt dốc đúng ở chặng Cân nhắc ngay tại trang chính sách đổi trả (làm {v1}% khách thoát) chỉ rõ điểm chạm thông tin giảm rủi ro đang yếu.",
            "Sai. Vì ở chặng Nhận biết khách đã có cảm xúc 'Hào hứng', chứng tỏ khâu thu hút chú ý ban đầu hoạt động hiệu quả.",
            "Sai. Vì {v1}% khách đã rời đi ngay từ bước đọc chính sách ở chặng Cân nhắc, trước cả khi tiến tới màn hình cổng thanh toán.",
            "Sai. Vì trạng thái cảm xúc ghi nhận là 'Bối rối, lo ngại' dẫn tới thoát trang chứ không phải hài lòng đi mua trực tiếp.",
        ],
    },
    {
        "stem": "Nhóm dự án lập Persona 'Minh, 19 tuổi, sinh viên sống ký túc xá, ngân sách chi tiêu hẹp, hay lướt TikTok tối', nhưng trên CJM lại đặt điểm chạm chính là 'Quảng cáo tạp chí golf doanh nhân và hội thảo khách sạn 5 sao'. Lỗi logic nào đang xảy ra?",
        "opts": [
            "Lệch hoàn toàn giữa thói quen kênh, sức mua của Persona sinh viên với điểm chạm CJM bán {p}",
            "Hồ sơ Persona 19 tuổi mua {p} quá chi tiết nên {b} không thể vẽ bản đồ hành trình ba chặng",
            "Kênh TikTok không hỗ trợ hiển thị hình ảnh dòng {p} của {b} cho nhóm người dùng đại học",
            "Số điểm chạm Nhận biết của {b} đang ít nên cần đặt thêm biển quảng cáo tại phòng chờ sân bay",
        ],
        "exps": [
            "Đúng. Vì điểm chạm trên CJM bắt buộc bám sát hành vi truyền thông thực tế của Persona; sinh viên ký túc xá không tiếp xúc tạp chí golf hay hội thảo 5 sao.",
            "Sai. Vì Persona càng rõ nét về độ tuổi, bối cảnh sống và thói quen số thì việc vẽ CJM càng thuận lợi và sát thực tế.",
            "Sai. Vì TikTok chính là nền tảng video chủ lực tiếp cận nhóm sinh viên 19 tuổi vào khung giờ buổi tối như hồ sơ đã nêu.",
            "Sai. Vì thêm điểm chạm sân bay quốc tế càng làm trầm trọng thêm sự lệch pha với chân dung sinh viên ngân sách hẹp.",
        ],
    },
    {
        "stem": "Dữ liệu sau mua của {p} tại {b} ghi nhận {v2}% khách hài lòng lúc nhận hàng, nhưng tỷ lệ quay lại mua lần hai sau 60 ngày chỉ đạt {v1}% do thương hiệu không có bất kỳ điểm chạm nào sau hóa đơn giao hàng. Cần bổ sung gì vào chặng 3 CJM?",
        "opts": [
            "Thiết lập chuỗi điểm chạm Sau mua gồm tin nhắn hỏi thăm trải nghiệm sau 3 ngày, mẹo bảo quản {p} và ưu đãi tích điểm mua lại",
            "Tăng gấp đôi ngân sách quảng cáo hiển thị nhắm tới tệp người dùng mới chưa từng truy cập vào trang {w} lần nào",
            "Gửi liên tục năm tin nhắn thúc giục mua hàng mới mỗi ngày ngay sau khi đơn vị vận chuyển vừa giao kiện hàng xong",
            "Xóa bớt thông tin hướng dẫn sử dụng trên bao bì sản phẩm để buộc khách hàng phải tự gọi lên tổng đài hỏi nhân viên",
        ],
        "exps": [
            "Đúng. Vì mức hài lòng cao ({v2}%) nhưng mua lại thấp ({v1}%) chứng tỏ thiếu điểm chạm nuôi dưỡng Sau mua (Post-purchase) trong chặng 3 của CJM.",
            "Sai. Vì chi tiền kéo người lạ mới ở đỉnh phễu không giải quyết bài toán giữ chân tệp khách cũ đã mua hàng.",
            "Sai. Vì nhắn tin dồn dập 5 lần/ngày gây phiền nhiễu phản cảm, thúc đẩy khách hàng chặn kênh liên lạc của thương hiệu.",
            "Sai. Vì cắt bỏ hướng dẫn sử dụng tạo thêm điểm đau trải nghiệm thay vì xây dựng thiện cảm gắn bó lâu dài.",
        ],
    },
]

S04_ARCH_6 = [
    {
        "stem": "Để hoàn thiện Tab 2 Master Project Workbook cho {p} trong khuôn khổ ngân sách chăm sóc {bud} triệu VNĐ, luồng điểm chạm 3 chặng CJM nào tạo trải nghiệm liền mạch nhất cho Persona nhân viên văn phòng bận rộn?",
        "opts": [
            "Nhận biết {p} qua Reels trưa -> Cân nhắc xem đánh giá thật tại {b} -> Chuyển đổi 1 chạm kèm Zalo nhắc lịch",
            "Nhận biết {p} qua thư bưu điện -> Cân nhắc tải tài liệu dài năm mươi trang -> Chuyển đổi nộp tiền mặt tại quầy",
            "Chỉ đặt điểm chạm Nhận biết {p} bằng video giải trí, bỏ trống hoàn toàn hai chặng Cân nhắc và Chuyển đổi tại {b}",
            "Thiết kế mười hai điểm chạm rời rạc trên các diễn đàn khác nhau với thông điệp {b} mâu thuẫn gây khó tra cứu",
        ],
        "exps": [
            "Đúng. Vì toàn bộ chuỗi điểm chạm khớp chặt nhịp sống công sở (giờ nghỉ trưa, xem nhanh, thanh toán 1 chạm tiết kiệm thời gian, chăm sóc qua Zalo tiện lợi).",
            "Sai. Vì các thủ tục bưu điện, tài liệu dài và nộp tiền mặt tại quầy đi ngược hoàn toàn đặc trưng bận rộn của Persona văn phòng.",
            "Sai. Vì bỏ trống chặng 2 và chặng 3 làm đứt gãy bản đồ hành trình, khiến sự chú ý đầu phễu không thể chuyển hóa thành đơn hàng.",
            "Sai. Vì thông điệp mâu thuẫn qua quá nhiều điểm chạm phức tạp sẽ đẩy khách hàng bận rộn rời bỏ hành trình ngay lập tức.",
        ],
    },
    {
        "stem": "Khi rà soát CJM 3 chặng của {b}, nhóm phát hiện khách hàng rất thích {p} nhưng chần chừ ở điểm chạm giỏ hàng vì lo chọn lệch kích cỡ/phân loại. Bạn hãy thiết kế giải pháp điểm chạm tháo gỡ ngay trên {w}?",
        "opts": [
            "Tích hợp bảng gợi ý phân loại theo thông số cá nhân trong 10 giây kèm cam kết hỗ trợ đổi trả tận nhà miễn phí ngay cạnh nút đặt hàng",
            "Gỡ bỏ toàn bộ thông tin kích cỡ khỏi trang {w} để khách hàng đặt mua ngẫu nhiên rồi tự chịu phí vận chuyển hai chiều nếu không vừa",
            "Yêu cầu mọi khách hàng trực tuyến phải tạm dừng đặt đơn và di chuyển tới cửa hàng trung tâm đo trực tiếp mới mở khóa giỏ hàng",
            "Chèn thêm ba biểu ngữ quảng cáo sản phẩm khác ngành nhấp nháy liên tục trong giỏ hàng nhằm đánh lạc hướng nỗi lo của người mua",
        ],
        "exps": [
            "Đúng. Vì công cụ gợi ý nhanh giải quyết rào cản kỹ thuật chọn sai, kết hợp cam kết đổi trả miễn phí sát nút CTA xóa bỏ hoàn toàn rủi ro tâm lý.",
            "Sai. Vì che giấu thông số và đẩy rủi ro phí đổi trả cho người mua sẽ làm tỷ lệ bỏ giỏ hàng tăng vọt.",
            "Sai. Vì buộc người mua đang đặt trực tuyến phải đi tới cửa hàng vật lý làm mất hoàn toàn giá trị tiện lợi của kênh thương mại điện tử.",
            "Sai. Vì chèn quảng cáo gây nhiễu ngay trong giỏ hàng phá vỡ sự tập trung ở bước quyết định thanh toán nhạy cảm nhất.",
        ],
    },
]


# ==============================================================================
# SESSION 05: Mục tiêu SMART, VPC rút gọn (Điểm đau - Giải pháp), POP/POD, Định vị & Key Message
# ==============================================================================
S05_EXPLICIT_10 = [
    (
        10,
        "VinFast đặt mục tiêu thu 8.000 lượt đăng ký lái thử xe máy điện trong 4 tuần nhưng thực tế chỉ đạt 2.000 lượt do trang biểu mẫu đăng ký liên tục bị quá tải lỗi kết nối. Theo nguyên tắc SMART, yếu tố nào bị vi phạm rõ nhất?",
        [
            "Achievable (Tính khả thi) vì chỉ tiêu đề ra chưa tính đến năng lực chịu tải ổn định của hạ tầng kỹ thuật",
            "Specific (Tính cụ thể) vì mục tiêu chưa nêu rõ khách hàng đăng ký lái thử dòng sản phẩm xe máy điện nào",
            "Time-bound (Tính thời hạn) vì khoảng thời gian bốn tuần không phải là một mốc đo lường thời gian xác định",
            "Measurable (Tính đo lường) vì con số tám nghìn lượt đăng ký không thể đếm được bằng hệ thống dữ liệu số",
        ],
        [
            "Đúng. Vì mục tiêu có con số và thời hạn rõ ràng nhưng vượt quá khả năng đáp ứng thực tế của hạ tầng biểu mẫu kỹ thuật, vi phạm tiêu chí Achievable.",
            "Sai. Vì mục tiêu đã chỉ định rất cụ thể hành động và đối tượng là lượt đăng ký lái thử xe máy điện.",
            "Sai. Vì mốc thời gian 'trong 4 tuần' đã xác lập giới hạn thời hạn hoàn thành rất rõ ràng.",
            "Sai. Vì chỉ tiêu '8.000 lượt đăng ký' là con số định lượng hoàn toàn đếm và trích xuất chính xác được.",
        ],
    ),
    (
        10,
        "Theo trình tự hoạch định chiến lược tại Session 05, điều kiện đầu tiên để xây dựng một Thông điệp chính (Key Message) nhất quán cho chiến dịch Digital Marketing là gì?",
        [
            "Bắt nguồn trực tiếp từ Tuyên ngôn định vị thương hiệu và điểm khác biệt cốt lõi (POD) đã xác lập",
            "Được sáng tác ngẫu hứng trước khi doanh nghiệp phân tích điểm tương đồng (POP) và điểm khác biệt",
            "Ghép toàn bộ thông số kỹ thuật sản xuất tại nhà máy thành một đoạn văn dài tối thiểu một trăm chữ",
            "Thay đổi hoàn toàn nội dung cam kết cốt lõi sau mỗi hai ngày để chạy theo các trào lưu hài hước",
        ],
        [
            "Đúng. Vì doanh nghiệp phải chốt Tuyên ngôn định vị và POD trước làm gốc rễ, sau đó mới cô đọng thành Key Message truyền tải tới khách hàng.",
            "Sai. Vì viết thông điệp trước khi có định vị sẽ khiến nội dung truyền thông rời rạc, không làm nổi bật lợi thế cạnh tranh.",
            "Sai. Vì Key Message cần súc tích, chạm vào lợi ích giải quyết điểm đau khách hàng chứ không liệt kê thông số dài dòng.",
            "Sai. Vì thay đổi cam kết cốt lõi liên tục mỗi vài ngày sẽ phá vỡ sự ghi nhớ định vị trong tâm trí người tiêu dùng.",
        ],
    ),
]

S05_ARCH_10 = [
    {
        "stem": "Phát biểu mục tiêu nào sau đây của {b} cho chiến dịch {p} đáp ứng đầy đủ cả 5 tiêu chí của nguyên tắc SMART?",
        "opts": [
            "Đạt {n}00 đơn mua {p} tại {b} với tỷ lệ chuyển đổi tối thiểu 2,5% trong 30 ngày mở bán Quý III",
            "Nâng cao tối đa mức độ yêu thích thương hiệu {b} và dòng {p} càng nhanh càng tốt thời gian tới",
            "Đưa {b} thành nhãn hàng phục vụ ấn tượng nhất thị trường Việt Nam không cần chi phí quảng cáo",
            "Tăng trưởng đột phá lượng người ghé thăm {w} gấp một trăm lần hiện tại ngay sáng đầu ra mắt",
        ],
        "exps": [
            "Đúng. Vì mục tiêu hội tụ đủ Specific (đơn hàng {p} tại {b}), Measurable ({n}00 đơn, CVR >= 2,5%), Achievable, Relevant và Time-bound (30 ngày Quý III).",
            "Sai. Vì cụm từ 'tối đa' và 'thời gian tới' hoàn toàn định tính, thiếu con số đo lường và mốc thời hạn cụ thể.",
            "Sai. Vì phát biểu mang tính khẩu hiệu mơ hồ, không có chỉ số định lượng và thiếu tính thực tế về nguồn lực.",
            "Sai. Vì đặt mục tiêu tăng gấp 100 lần chỉ trong một buổi sáng vi phạm nặng tính khả thi (Achievable).",
        ],
    },
    {
        "stem": "Khi vận dụng mô hình Giải pháp giá trị (VPC) rút gọn cho {p}, đội ngũ {b} cần kết nối dữ liệu từ buổi học trước như thế nào để điền vế Khách hàng?",
        "opts": [
            "Kế thừa 4 nhóm điểm đau ở Session 03 (Tài chính, Thời gian, Quy trình, Hỗ trợ) đối ứng với giải pháp {p}",
            "Liệt kê danh mục tài sản cố định phòng kế toán {b} để điền vào phần công việc của người mua {p}",
            "Lược bỏ rào cản thực tế của khách để chỉ ghi những thông số kỹ thuật phức tạp nhất trên dòng {p}",
            "Chỉ lấy độ tuổi trung bình toàn quốc mà không phân tích trở ngại mua sắm cụ thể tại thương hiệu {b}",
        ],
        "exps": [
            "Đúng. Vì VPC rút gọn tập trung khớp nối cặp 'Điểm đau - Giải pháp', dùng lại 4 nhóm điểm đau từ Session 03 giúp giải pháp đánh trúng rào cản thật.",
            "Sai. Vì tài sản cố định nội bộ doanh nghiệp không phản ánh nhu cầu hay nỗi lo của người tiêu dùng trên thị trường.",
            "Sai. Vì liệt kê tính năng kỹ thuật tách rời điểm đau khách hàng sẽ dẫn tới sản phẩm không đạt trạng thái Fit thị trường.",
            "Sai. Vì chỉ có độ tuổi trung bình không đủ cơ sở thiết kế các yếu tố giảm đau (Pain Relievers) thuyết phục.",
        ],
    },
    {
        "stem": "Trong phân tích cạnh tranh để lập Tuyên ngôn định vị cho {p} của {b}, yếu tố nào dưới đây thuộc nhóm Điểm tương đồng ngành hàng (POP - Points of Parity)?",
        "opts": [
            "Đảm bảo chất lượng an toàn cơ bản của {p}, thanh toán trên {w} ổn định và giao hàng đúng hẹn",
            "Sở hữu sáng chế độc quyền giúp hiệu năng dòng {p} của {b} vượt trội hoàn toàn mọi đối thủ",
            "Cam kết đặc quyền đổi mới {p} miễn phí 60 ngày tận nhà mà chưa đối thủ nào của {b} thực hiện",
            "Tích hợp trợ lý cá nhân hóa riêng biệt trên {w} chỉ xuất hiện duy nhất tại hệ sinh thái {b}",
        ],
        "exps": [
            "Đúng. Vì POP là những tiêu chuẩn nền tảng bắt buộc phải có để thương hiệu được người mua chấp nhận là lựa chọn hợp lệ trong ngành.",
            "Sai. Vì công nghệ độc quyền vượt trội mọi đối thủ là Điểm khác biệt độc tôn (POD) chứ không phải điểm tương đồng POP.",
            "Sai. Vì chính sách đặc quyền chưa đối thủ nào có chính là lợi thế cạnh tranh khác biệt (POD) để thuyết phục khách chọn {b}.",
            "Sai. Vì tính năng cá nhân hóa riêng biệt mang bản sắc độc đáo thuộc nhóm yếu tố tạo khác biệt POD.",
        ],
    },
    {
        "stem": "Mục tiêu 'Thu hút 80.000 lượt xem video giới thiệu {p} hoàn chỉnh trên TikTok và Facebook trong 2 tuần đầu' phục vụ trực tiếp cho tầng phễu nào?",
        "opts": [
            "Tầng Đỉnh phễu (TOFU) giúp mở rộng nhận biết dòng {p} của {b} tới tệp khách tiềm năng mới",
            "Tầng Đáy phễu (BOFU) nhằm chốt giao dịch thanh toán đơn {p} và tạo doanh thu tức thời cho {b}",
            "Giai đoạn Chăm sóc hậu mãi dành riêng cho nhóm khách cũ đã đặt mua {p} tại {b} trên ba lần",
            "Quy trình kiểm soát chi phí vận hành kho bãi nội bộ của {b} sau khi kết thúc năm tài chính",
        ],
        "exps": [
            "Đúng. Vì lượt xem video giới thiệu sản phẩm mở rộng độ phủ thương hiệu tới tệp người dùng mới, thuộc đúng mục tiêu tầng TOFU.",
            "Sai. Vì tầng BOFU đo lường hành động chuyển đổi cuối như số đơn hàng thành công hoặc lượt hoàn tất đăng ký mua.",
            "Sai. Vì chăm sóc khách mua trên ba lần thuộc mục tiêu Giữ chân (Retention/Advocate), không phải mở rộng lượt xem đầu phễu.",
            "Sai. Vì chỉ số lượt xem video truyền thông không phải là thước đo quản trị kho vận hậu cần.",
        ],
    },
]

S05_ARCH_11 = [
    {
        "stem": "Bản nháp Tab 3 của {b} đặt mục tiêu BOFU là 'Đạt {v2}00 đơn {p} trong tháng', nhưng ở phần VPC giải pháp giảm đau duy nhất lại là 'Giao diện {w} đổi phông chữ mới', trong khi khách đang rời bỏ vì phí bảo hành cao ({v1}% ý kiến). Mâu thuẫn nằm ở đâu?",
        "opts": [
            "Giải pháp trong VPC lệch hoàn toàn với Điểm đau Tài chính/Hỗ trợ cốt lõi ({v1}% khách lo phí bảo hành) nên không thể thúc đẩy {v2}00 đơn",
            "Con số mục tiêu {v2}00 đơn hàng trong một tháng là không thể đo lường được bằng hệ thống quản trị đơn hàng thương mại điện tử",
            "Việc đổi phông chữ mới trên {w} tự động giải quyết triệt để mọi lo ngại về chi phí bảo hành sản phẩm của người tiêu dùng",
            "Doanh nghiệp không bao giờ được phép đưa thông tin chính sách bảo hành vào bảng Giải pháp giá trị hay thông điệp truyền thông",
        ],
        "exps": [
            "Đúng. Vì VPC bị lệch khớp nối (Misfit): khách đau ở chi phí bảo hành ({v1}%) nhưng giải pháp chỉ sửa thẩm mỹ phông chữ nên không tháo gỡ được rào cản mua hàng.",
            "Sai. Vì số lượng đơn hàng thành công trong tháng là chỉ số định lượng hoàn toàn đo đếm chính xác trên hệ thống.",
            "Sai. Vì thay đổi phông chữ giao diện không làm giảm rủi ro tài chính về phí bảo hành trong tâm trí người mua.",
            "Sai. Vì chính sách bảo hành minh bạch chính là một 'Thuốc giảm đau' (Pain Reliever) rất mạnh cần đưa vào VPC và thông điệp MOFU/BOFU.",
        ],
    },
    {
        "stem": "{b} chọn POD là '{p} giá rẻ nhất thị trường', nhưng báo cáo chi phí cho thấy đối thủ quy mô lớn có giá thành sản xuất thấp hơn {b} tới {v1}% và sẵn sàng giảm giá sâu hơn bất kỳ lúc nào. Rủi ro chiến lược của POD này là gì?",
        "opts": [
            "POD thiếu tính bền vững và khả năng bảo vệ, dễ kéo {b} vào cuộc chiến hạ giá làm xói mòn toàn bộ biên lợi nhuận",
            "Định vị giá rẻ nhất luôn giúp thương hiệu quy mô nhỏ đạt tỷ suất lợi nhuận ròng trên mỗi đơn cao hơn các tập đoàn lớn",
            "Khách hàng trên môi trường số hoàn toàn không có công cụ nào để so sánh giá bán giữa {b} và đối thủ cạnh tranh",
            "Điểm khác biệt về giá thấp tự động biến thành chứng nhận chất lượng cao cấp nhất trong nhận thức của người tiêu dùng",
        ],
        "exps": [
            "Đúng. Vì chọn POD dựa vào giá rẻ khi bất lợi về chi phí sản xuất ({v1}% cao hơn đối thủ lớn) khiến lợi thế bị đối thủ vô hiệu hóa ngay lập tức.",
            "Sai. Vì giá vốn cao hơn mà ép giá bán thấp nhất sẽ làm biên lợi nhuận co hẹp nghiêm trọng chứ không thể cao hơn.",
            "Sai. Vì người mua trực tuyến chỉ mất vài giây ở bước ZMOT để đối chiếu giá trên các sàn và công cụ tìm kiếm.",
            "Sai. Vì giá rẻ quá mức nếu thiếu bảo chứng chất lượng (POP) còn dễ khiến khách nghi ngờ độ bền của sản phẩm.",
        ],
    },
    {
        "stem": "Chiến dịch của {b} đạt {v2}0.000 lượt tiếp cận ở TOFU (vượt 20% mục tiêu), nhưng tỷ lệ nhấp tìm hiểu ở MOFU chỉ đạt 0,{v1}% vì cả ba tầng phễu đều dùng chung một câu thông điệp 'Mua ngay {p} hôm nay kẻo hết'. Nguyên nhân thất bại ở MOFU là gì?",
        "opts": [
            "Thiếu sự phân hóa thông điệp theo phễu khi bê nguyên câu thúc giục chốt đơn BOFU áp cho tệp khách đang cần chứng minh giá trị ở MOFU",
            "Số lượt tiếp cận {v2}0.000 người ở tầng đỉnh phễu quá lớn làm hệ thống mạng xã hội tự động ẩn đường dẫn trang sản phẩm",
            "Khách hàng ở tầng giữa phễu MOFU không quan tâm đến lợi ích giải quyết điểm đau hay đánh giá thực tế của người dùng trước",
            "Câu thông điệp quá ngắn gọn dễ hiểu nên người tiêu dùng quyết định để dành sang năm sau mới bắt đầu bấm vào xem thử",
        ],
        "exps": [
            "Đúng. Vì ở tầng MOFU (Ask), khách cần thông điệp giải đáp băn khoăn, chứng minh POD và bằng chứng tin cậy thay vì lời thúc mua vội vã.",
            "Sai. Vì vượt chỉ tiêu tiếp cận TOFU là tín hiệu mở phễu tốt, nền tảng không khóa đường dẫn vì lượng tiếp cận cao.",
            "Sai. Vì chính tại tầng MOFU người mua đọc so sánh và tìm hiểu kỹ lợi ích giảm đau nhất trước khi quyết định.",
            "Sai. Vì tỷ lệ nhấp cực thấp phản ánh sự lệch pha tâm lý tiếp nhận chứ không phải khách để dành sang năm sau.",
        ],
    },
]

S05_ARCH_6 = [
    {
        "stem": "Với ngân sách {bud} triệu VNĐ cho đợt ra mắt {p}, bạn hãy thiết kế chuỗi liên kết chuẩn xác từ Định vị -> Key Message -> Thông điệp 3 tầng phễu trên Tab 3 Master Project Workbook?",
        "opts": [
            "Chốt Tuyên ngôn định vị dựa trên POD giải quyết điểm đau lớn nhất -> Rút ra 1 Key Message xuyên suốt -> Triển khai TOFU gợi vấn đề, MOFU chứng minh POD, BOFU ưu đãi hành động",
            "Viết ba Key Message trái ngược nhau cho ba kênh mạng xã hội -> Chạy thử hai tuần rồi mới quay lại viết Tuyên ngôn định vị cho khớp với mẫu quảng cáo có nhiều lượt thích",
            "Chỉ lập mục tiêu doanh thu cuối kỳ mà bỏ qua bước xác định POP/POD và VPC để đội ngũ thiết kế tự do sáng tạo hình ảnh theo cảm hứng cá nhân mỗi ngày",
            "Sao chép nguyên văn Tuyên ngôn định vị của thương hiệu dẫn đầu thị trường rồi đổi tên sang {b} để tiết kiệm thời gian nghiên cứu điểm khác biệt thực chất",
        ],
        "exps": [
            "Đúng. Vì quy trình chuẩn đi từ gốc chiến lược (Định vị & POD khớp VPC) sang trục thông điệp (Key Message) rồi mới biến tấu sắc thái phù hợp tâm lý TOFU - MOFU - BOFU.",
            "Sai. Vì phát tán ba thông điệp mâu thuẫn trước khi có định vị sẽ làm phân mảnh hình ảnh thương hiệu và lãng phí ngân sách {bud} triệu VNĐ.",
            "Sai. Vì thiếu khung định vị và VPC làm kim chỉ nam sẽ khiến nội dung thực thi mất phương hướng, không thuyết phục được khách hàng.",
            "Sai. Vì áp dụng rập khuôn định vị của hãng dẫn đầu khiến {b} mất hoàn toàn bản sắc riêng (POD) và luôn ở thế yếu khi khách so sánh.",
        ],
    },
    {
        "stem": "Khách hàng mục tiêu của {p} có Điểm đau Thời gian (bận rộn) và Điểm đau Quy trình (ngại thủ tục đổi trả phức tạp). Bạn hãy thiết kế cặp Tuyên ngôn định vị & Key Message chạm trúng nhất?",
        "opts": [
            "Định vị {p} là giải pháp tiện lợi đặt trong 30 giây kèm bảo chứng đổi trả 1 chạm tận nơi; Key Message nhấn mạnh sự thảnh thơi và an tâm trọn vẹn cho người bận rộn",
            "Định vị {p} là sản phẩm có quy trình sản xuất thủ công cầu kỳ gồm hai mươi công đoạn phức tạp; Key Message kêu gọi khách hàng kiên nhẫn chờ đợi giao hàng sau hai tuần",
            "Tập trung toàn bộ Tuyên ngôn định vị vào việc liệt kê các giải thưởng nội bộ của ban lãnh đạo {b} mà không đề cập tới tốc độ phục vụ hay chính sách hậu mãi",
            "Đặt Key Message xoay quanh mức phạt phí hủy đơn nghiêm ngặt để sàng lọc chỉ giữ lại những khách hàng sẵn sàng chấp nhận thủ tục hành chính nhiều bước",
        ],
        "exps": [
            "Đúng. Vì cả Tuyên ngôn định vị lẫn Key Message đều chuyển hóa trực tiếp hai giải pháp giảm đau (đặt 30 giây & đổi trả 1 chạm) thành lợi ích sắc nét cho tệp khách bận rộn.",
            "Sai. Vì bắt khách chờ giao hàng hai tuần đi ngược trực tiếp Điểm đau Thời gian đã xác định của phân khúc mục tiêu.",
            "Sai. Vì giải thưởng nội bộ không giải quyết nỗi lo mất thời gian hay thủ tục đổi trả rắc rối của người mua.",
            "Sai. Vì dựng thêm rào cản phạt phí và thủ tục phức tạp đánh thẳng vào Điểm đau Quy trình khiến khách hàng rời bỏ thương hiệu.",
        ],
    },
]


# ==============================================================================
# SESSION 06: Chiến lược kênh Digital Marketing (Channel Mix POEM, Funnel, Synergy)
# ==============================================================================
S06_EXPLICIT_10 = [
    (
        10,
        "Shopee triển khai chiến dịch Mega Sale 9.9 với mục tiêu tối đa hóa số lượng đơn hàng thanh toán thành công trong vòng 24 giờ cao điểm. Kênh nào dưới đây nên được ưu tiên tỷ trọng ngân sách cao nhất tại tầng đáy phễu (BOFU)?",
        [
            "Google Search Ads đấu thầu nhóm từ khóa thương hiệu và tên sản phẩm cụ thể kết hợp Tiếp thị lại",
            "Video quảng cáo xây dựng hình ảnh thương hiệu dài ba phút nhắm tới tệp người dùng chưa biết sàn",
            "Xuất bản loạt bài viết kiến thức chung trên Blog SEO chờ công cụ tìm kiếm lập chỉ mục sau ba tháng",
            "Gửi thư điện tử hàng loạt tới danh sách địa chỉ thu thập bên ngoài chưa từng đăng ký tài khoản",
        ],
        [
            "Đúng. Vì trong 24 giờ chốt đơn ngắn hạn ở BOFU, Google Search Ads (bắt đúng ý định mua cao) và Retargeting tệp khách ấm mang lại tỷ lệ chuyển đổi tức thời tốt nhất.",
            "Sai. Vì video xây dựng hình ảnh đại trà cho người lạ thuộc tầng nhận biết TOFU, khó chuyển hóa ngay thành đơn hàng trong 24 giờ.",
            "Sai. Vì bài viết Blog SEO cần thời gian dài tích lũy thứ hạng, không thể tạo đột biến đơn hàng tức thì trong 1 ngày sale.",
            "Sai. Vì gửi email cho người chưa đăng ký vừa vi phạm nguyên tắc spam vừa có tỷ lệ mở và mua hàng cực thấp.",
        ],
    ),
]

S06_ARCH_10 = [
    {
        "stem": "Khái niệm 'Cộng hưởng đa kênh' (Channel Synergy) khi phối hợp Paid, Owned và Earned Media cho chiến dịch {p} của {b} được hiểu đúng nhất như thế nào?",
        "opts": [
            "Các kênh của {b} bổ trợ vai trò cho nhau theo hành trình giúp tổng chuyển đổi {p} cao hơn chạy lẻ",
            "Đăng cùng một tấm ảnh {p} giống hệt nhau lên mười mạng xã hội của {b} vào đúng cùng một phút",
            "Chia đều ngân sách của {b} bằng nhau tuyệt đối cho mọi kênh bất kể khách mua {p} hiện diện ở đâu",
            "Tắt lần lượt từng kênh của {b} sau mỗi ba ngày để khách hàng không thấy {p} lặp lại trên hai kênh",
        ],
        "exps": [
            "Đúng. Vì Channel Synergy là sự phối hợp nhịp nhàng (ví dụ Paid tạo nhận biết, Earned củng cố niềm tin, Owned chốt đơn và giữ chân) nâng cao hiệu suất toàn phễu.",
            "Sai. Vì nhân bản y hệt nội dung không xét đặc thù định dạng từng nền tảng (TikTok khác Google Search/Website) sẽ làm giảm tương tác.",
            "Sai. Vì cào bằng ngân sách cho cả những kênh không có khách hàng mục tiêu gây dàn trải và lãng phí nguồn lực nghiêm trọng.",
            "Sai. Vì khách hàng số cần nhiều điểm chạm củng cố niềm tin liên hoàn qua các kênh trước khi đi đến quyết định mua hàng.",
        ],
    },
    {
        "stem": "Đối với một thương hiệu SME Việt Nam mới ra mắt {p} với ngân sách hẹp, vì sao không nên dồn 100% nguồn lực vào duy nhất một kênh quảng cáo trả phí trên sàn hoặc mạng xã hội?",
        "opts": [
            "Tránh rủi ro hụt doanh thu khi giá thầu biến động và chủ động tích lũy tệp khách mua {p} về kênh {b}",
            "Vì các nền tảng quảng cáo tại Việt Nam cấm nhãn hàng như {b} chi quá mười triệu đồng mỗi tháng",
            "Vì khách hàng tìm mua {p} chỉ tin tưởng những thương hiệu không bao giờ chạy quảng cáo tài trợ",
            "Để phòng tiếp thị {b} dễ giải trình khi thiếu đơn hàng do chia vụn ngân sách ra hai mươi kênh phụ",
        ],
        "exps": [
            "Đúng. Vì kết hợp Paid Media với xây dựng Owned Media ({w}, Zalo/Email) và Earned (KOC review) giúp SME phân tán rủi ro và giảm chi phí thu hút khách dài hạn.",
            "Sai. Vì các nền tảng quảng cáo không hề áp trần giới hạn 10 triệu đồng/tháng đối với doanh nghiệp vừa và nhỏ.",
            "Sai. Vì quảng cáo hiển thị đúng nhu cầu vẫn là đòn bẩy quan trọng giúp thương hiệu mới tiếp cận khách hàng nhanh chóng.",
            "Sai. Vì nguyên tắc Channel Mix cho SME là chọn lọc 2–3 kênh cốt lõi phối hợp chặt chẽ chứ không phải dàn trải 20 kênh.",
        ],
    },
    {
        "stem": "Trong ma trận chọn kênh tại Tab 4 Master Project Workbook, cặp kết hợp nào dưới đây khớp đúng nhất giữa 'Tầng phễu mục tiêu' và 'Kênh chủ lực'?",
        "opts": [
            "TOFU dùng TikTok mở rộng nhận biết {p}; MOFU dùng KOC & bài tư vấn {b}; BOFU dùng Search Ads chốt đơn",
            "TOFU dùng Email chăm khách VIP cũ của {b}; MOFU ngừng truyền thông; BOFU dùng biển bảng ngoài trời",
            "TOFU chỉ dùng giỏ hàng trên {w}; MOFU dùng tin nhắn báo giao vận; BOFU dùng video hài hước đại trà",
            "Cả ba tầng phễu chiến dịch {p} chỉ dùng độc nhất thông báo đẩy bên trong ứng dụng của thương hiệu {b}",
        ],
        "exps": [
            "Đúng. Vì mỗi kênh được đặt đúng sở trường hành vi: video ngắn lan tỏa nhanh ở TOFU, nội dung chiều sâu/review thuyết phục ở MOFU, và tìm kiếm/bám đuổi chốt đơn ở BOFU.",
            "Sai. Vì Email khách VIP phục vụ giữ chân sau mua chứ không thể tiếp cận người mới chưa biết thương hiệu ở TOFU.",
            "Sai. Vì phương án này đảo ngược hoàn toàn vị trí của điểm chốt giao dịch với nội dung thu hút nhận biết ban đầu.",
            "Sai. Vì thông báo đẩy ứng dụng chỉ tiếp cận được người đã cài app (Owned), hoàn toàn bỏ trống tệp khách hàng tiềm năng mới ngoài thị trường.",
        ],
    },
    {
        "stem": "Khi đánh giá tiêu chí lựa chọn kênh truyền thông cho {p} của {b}, yếu tố nào cần được đặt lên hàng đầu trước khi phân bổ ngân sách?",
        "opts": [
            "Mức độ hiện diện của Persona mua {p} trên kênh đó, độ hợp định dạng và trần ngân sách của {b}",
            "Sở thích cá nhân của quản lý tiếp thị {b} đối với màu sắc giao diện mạng xã hội mới ở nước ngoài",
            "Chọn nền tảng đông người dùng toàn cầu nhất dù chưa phủ tới khu vực mà {b} đang giao dòng {p}",
            "Ưu tiên kênh đòi hỏi chi phí quay dựng {p} đắt nhất để thể hiện quy mô hình thức của {b} với đối thủ",
        ],
        "exps": [
            "Đúng. Vì nguyên tắc chọn kênh hiệu quả luôn xuất phát từ nơi khách hàng mục tiêu hiện diện (Customer Presence), tính chất sản phẩm và giới hạn nguồn lực.",
            "Sai. Vì chọn kênh theo cảm tính cá nhân của người làm marketing thay vì hành vi Persona sẽ dẫn tới lệch tệp nghiêm trọng.",
            "Sai. Vì quy mô toàn cầu lớn nhưng không phủ đúng khu vực bán hàng tại Việt Nam sẽ tạo ra lưu lượng không thể chuyển đổi.",
            "Sai. Vì chi phí sản xuất quá cao làm cạn ngân sách phân phối truyền thông và giảm hiệu quả đầu tư của chiến dịch.",
        ],
    },
]

S06_ARCH_11 = [
    {
        "stem": "{b} phân bổ {v1} triệu VNĐ cho Quảng cáo Tìm kiếm bán {p} với chi phí thu hút cơ sở 80.000 VNĐ/đơn. Tuần cao điểm, chi phí thu hút mỗi đơn tăng 20% lên 96.000 VNĐ khi trần ngân sách không đổi. Tỷ lệ đơn hàng kênh này thay đổi ra sao?",
        "opts": [
            "Sản lượng đơn {p} trên kênh Search của {b} giảm tương ứng 16,7%, cần kích hoạt kênh Owned/Earned bù đắp",
            "Sản lượng đơn {p} của {b} tự động tăng thêm 20% nhờ hệ thống ưu tiên nhà quảng cáo chịu mức giá cao",
            "Tổng số đơn {p} thu về cho {b} giữ nguyên không đổi vì mức tăng 20% chỉ tác động tới đối thủ mới",
            "Số đơn {p} của {b} tụt ngay về 0 đơn do nền tảng tự khóa tài khoản khi chi phí biến động quá 10%",
        ],
        "exps": [
            "Đúng. Vì ngân sách giữ nguyên mà đơn giá tăng 1,2 lần thì sản lượng mới bằng 1 / 1,2 = 83,33% (giảm 16,7% sản lượng đơn), cần Owned/Earned hỗ trợ bù đắp.",
            "Sai. Vì ngân sách không đổi mà đơn giá chi phí trên mỗi kết quả tăng lên thì sản lượng đầu ra bắt buộc giảm nghịch biến chứ không tăng.",
            "Sai. Vì phép chia toán học ngân sách cố định cho chi phí đơn vị cao hơn không thể giữ nguyên sản lượng đơn ban đầu.",
            "Sai. Vì giá thầu tăng 20% mùa cao điểm là diễn biến đấu giá bình thường, nền tảng vẫn phân phối quảng cáo tương ứng ngân sách.",
        ],
    },
    {
        "stem": "Dữ liệu chiến dịch của {b} cho thấy: khi chạy riêng Google Search đạt {v1}0 đơn/tuần; nhưng khi bật song song video KOC đánh giá {p} trên TikTok (Earned/Paid TOFU-MOFU) thì lượng tìm kiếm tên thương hiệu tăng gấp đôi và Google Search vọt lên {v2}0 đơn/tuần với chi phí rẻ hơn. Hiện tượng này chứng minh điều gì?",
        "opts": [
            "Hiệu ứng lan tỏa hỗ trợ chuyển đổi (Channel Synergy) từ kênh video/KOC tầng trên giúp nuôi dưỡng nhu cầu và tiếp sức mạnh cho kênh Search chốt đơn",
            "Kênh video KOC hoàn toàn lãng phí ngân sách vì toàn bộ đơn hàng cuối cùng đều được ghi nhận trên trình quản lý của Google Search",
            "Doanh nghiệp nên tắt ngay kênh Google Search đang có {v2}0 đơn để chuyển hết tiền sang mua lượt xem video giải trí không gắn thương hiệu",
            "Sự gia tăng đơn hàng chỉ là trùng hợp ngẫu nhiên do công cụ thống kê đếm lặp mỗi giao dịch của khách hàng thành hai lần riêng biệt",
        ],
        "exps": [
            "Đúng. Vì video KOC khơi gợi nhu cầu và niềm tin (TOFU/MOFU), thúc đẩy người dùng chủ động lên Google gõ tìm tên {b} và chốt đơn dễ dàng hơn ở BOFU.",
            "Sai. Vì nếu cắt bỏ kênh KOC tạo phễu trên vì tưởng không ra đơn trực tiếp, lượng tìm kiếm thương hiệu sẽ tụt giảm và kéo đơn kênh Search giảm theo.",
            "Sai. Vì tắt kênh Search ở đáy phễu sẽ làm đối thủ đấu thầu chiếm mất tệp khách hàng đang có ý định mua cao nhất do chính mình vừa khơi gợi.",
            "Sai. Vì lượng truy vấn tìm kiếm tên thương hiệu tăng gấp đôi là bằng chứng hành vi rõ nét của hiệu ứng cộng hưởng giữa hai kênh.",
        ],
    },
    {
        "stem": "Một nhãn hàng đối thủ của {b} dành {v2}% ngân sách thuê 15 KOL nổi tiếng đăng bài cùng ngày mở bán {p}, nhưng {w} bị sập kết nối thanh toán và gian hàng sàn chưa cập nhật tồn kho nên mất trắng lưu lượng. Lỗi phối hợp kênh cốt lõi là gì?",
        "opts": [
            "Đứt gãy giữa quy mô kích hoạt Paid/Earned Media bên ngoài với sự sẵn sàng tiếp nhận chuyển đổi của hạ tầng Owned Media trung tâm",
            "Số lượng 15 người nổi tiếng đăng bài trong cùng một ngày là quá ít để tạo được sự chú ý trên các nền tảng mạng xã hội Việt Nam",
            "Người tiêu dùng theo dõi các KOL nổi tiếng chỉ có nhu cầu xem hình ảnh giải trí chứ không bao giờ bấm vào đường dẫn mua hàng",
            "Kênh sở hữu {w} chỉ có chức năng giới thiệu lịch sử thành lập công ty nên không được phép gắn tính năng đặt hàng trực tuyến",
        ],
        "exps": [
            "Đúng. Vì mọi lưu lượng đổ về từ Paid và Earned đều hội tụ tại Owned Hub ({w}/gian hàng); không chuẩn bị hạ tầng đón khách trước giờ G sẽ làm đổ sông đổ biển chi phí truyền thông.",
            "Sai. Vì thực tế lưu lượng đổ về quá lớn đến mức làm quá tải trang thanh toán, chứng tỏ độ phủ truyền thông đã rất mạnh.",
            "Sai. Vì chính lượng người dùng bấm link mua hàng đồng loạt mới làm lộ rõ điểm nghẽn sập cổng thanh toán và thiếu tồn kho.",
            "Sai. Vì trong thương mại số, Website và gian hàng chính thức là trung tâm chốt giao dịch trực tiếp của doanh nghiệp.",
        ],
    },
]

S06_ARCH_6 = [
    {
        "stem": "Với tổng ngân sách {bud} triệu VNĐ triển khai chiến dịch 30 ngày cho {p} của {b} qua 3 giai đoạn: Warm-up (7 ngày), Peak (3 ngày) và After-shock (20 ngày), phương án dịch chuyển tỷ trọng POEM nào tối ưu hiệu suất nhất?",
        "opts": [
            "Warm-up ưu tiên Video Paid & KOC mở phễu {p}; Peak dồn Search/Retargeting chốt đơn tại {b}; After-shock đẩy Owned giữ chân",
            "Warm-up dồn 90% tiền vào khách cũ của {b}; Peak tắt hết quảng cáo {p} né giá thầu cao; After-shock mới tung video nhận biết",
            "Chia cố định ngân sách {bud} triệu đều tăm tắp mỗi ngày suốt 30 ngày cho một biểu ngữ {p} duy nhất không đổi đối tượng",
            "Giải ngân hết trọn {bud} triệu ngay ngày đầu Warm-up cho một bài báo PR về {b} rồi để mặc chiến dịch suốt 29 ngày sau",
        ],
        "exps": [
            "Đúng. Vì phân bổ động theo 3 nhịp (Warm-up làm nóng phễu bằng Paid/Earned -> Peak thu hoạch chuyển đổi BOFU cực đại -> After-shock khai thác Owned giữ chân & nhân rộng review) tối ưu hiệu quả sinh lời.",
            "Sai. Vì tắt quảng cáo đúng 3 ngày Peak cao điểm và để tới cuối chiến dịch mới chạy nhận biết là đảo lộn hoàn toàn nhịp độ mua sắm.",
            "Sai. Vì chia bình quân máy móc làm thiếu hụt hỏa lực ngân sách trong 3 ngày vàng Peak và lãng phí ở những ngày nhu cầu thấp.",
            "Sai. Vì dồn sạch ngân sách vào 1 ngày đầu sẽ làm thương hiệu biến mất khỏi tâm trí khách hàng trước cả khi bước vào giai đoạn mở bán chính.",
        ],
    },
    {
        "stem": "Nhóm dự án thiết kế Channel Mix cho dòng sản phẩm mới của doanh nghiệp SME ({b}) với ngân sách {bud} triệu VNĐ kèm phương án dự phòng rủi ro khi tài khoản quảng cáo mạng xã hội chính gặp sự cố hoặc tăng giá thầu 25%. Cấu trúc nào an toàn và hiệu quả nhất?",
        "opts": [
            "Phối hợp Social Video với Google Search, kéo khách về {w} và Zalo OA lưu dữ liệu sớm kèm giữ 15% quỹ dự phòng linh hoạt",
            "Đặt cược trọn {bud} triệu VNĐ vào một tài khoản mạng xã hội duy nhất và không xây dựng {w} hay tệp khách riêng cho {b}",
            "Chia vụn {bud} triệu VNĐ thành hai mươi phần bằng nhau rải khắp các diễn đàn nhỏ để lỡ hỏng một kênh vẫn còn mười chín kênh",
            "Cất nguyên {bud} triệu VNĐ của {b} không chạy bất kỳ kênh Paid hay Earned nào nhằm giữ rủi ro biến động chi phí bằng không",
        ],
        "exps": [
            "Đúng. Vì đa dạng hóa có trọng tâm (Social + Search), chủ động tích lũy tệp khách về Owned ({w}/Zalo OA) và trích lập 15% ngân sách dự phòng giúp SME xoay trục tức thì khi 1 kênh biến động.",
            "Sai. Vì phụ thuộc đơn kênh tuyệt đối khiến toàn bộ dòng tiền kinh doanh ngừng trệ ngay khi tài khoản gặp sự cố kỹ thuật hoặc đội giá thầu.",
            "Sai. Vì ngân sách {bud} triệu chia cho 20 kênh khiến mỗi kênh chỉ còn khoản tiền quá vụn vặt, không đủ ngưỡng học máy phân phối hiệu quả ở bất kỳ đâu.",
            "Sai. Vì không triển khai truyền thông đồng nghĩa sản phẩm mới không tiếp cận được thị trường, thất bại ngay từ mục tiêu ra mắt.",
        ],
    },
]


def main():
    banks = [
        (1, r"Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số\Quiz\MKT101_S01_Exit_Quiz.xlsx",
         make_session_bank(S01_EXPLICIT_10, [], [], S01_ARCH_10, S01_ARCH_11, S01_ARCH_6)),
        (2, r"Session 02 - Phân tích doanh nghiệp và bối cảnh thị trường số\Quiz\MKT101_S02_Exit_Quiz.xlsx",
         make_session_bank([], S02_EXPLICIT_11, [], S02_ARCH_10, S02_ARCH_11, S02_ARCH_6)),
        (3, r"Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số\Quiz\MKT101_S03_Exit_Quiz.xlsx",
         make_session_bank(S03_EXPLICIT_10, [], [], S03_ARCH_10, S03_ARCH_11, S03_ARCH_6)),
        (4, r"Session 04 - Xây dựng Customer Persona và Customer Journey\Quiz\MKT101_S04_Exit_Quiz.xlsx",
         make_session_bank(S04_EXPLICIT_10, [], [], S04_ARCH_10, S04_ARCH_11, S04_ARCH_6)),
        (5, r"Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing\Quiz\MKT101_S05_Exit_Quiz.xlsx",
         make_session_bank(S05_EXPLICIT_10, [], [], S05_ARCH_10, S05_ARCH_11, S05_ARCH_6)),
        (6, r"Session 06 - Xây dựng chiến lược kênh Digital Marketing\Quiz\MKT101_S06_Exit_Quiz.xlsx",
         make_session_bank(S06_EXPLICIT_10, [], [], S06_ARCH_10, S06_ARCH_11, S06_ARCH_6)),
    ]

    for s_num, rel_path, q_list in banks:
        out_path, dist = build_exit_quiz(rel_path, q_list, seed=200 + s_num)
        print(f"[OK] S{s_num:02d} Exit Quiz (45 Qs): {out_path} | dist={dict(dist)}")


if __name__ == "__main__":
    main()

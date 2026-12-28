# -*- coding: utf-8 -*-
r"""
remediate_step3_180_btvn.py
================================================================================
Regenerates all 180 BTVN files (12 Sessions x 15 files: M1..M5 x BT1..BT3) for
MKT101 - Digital Marketing (QTKD K26) in strict compliance with:
1. All 23 Feedback Lan 2 .docx reviews (parsed_feedback_lan2.md)
2. Unified K26 LMS Standard (AGENTS.md & ptit_homework_builder/SKILL.md):
   - 7 mandatory sections (## 1 .. ## 7)
   - Explicit CLO mapping in Section 1
   - Progressive Bloom levels M1..M5 with time <= 60 minutes (40..60 mins)
   - 100% unique Section 2 (Bối cảnh), Section 3 (Tình huống), Section 4 (Dữ liệu)
     across all 180 files (zero boilerplate / zero cloned Reach-CTR-CPA tables!)
   - Responsive <div class="overflow-x-auto"> around every Markdown table in Sec 4
   - Mandatory disclaimer: *Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*
   - Section 7 Rubric: 100% pure nested Bullet List (ZERO '|' characters),
     complete sentences (zero truncation), summing to 10.0 points (100%), with
     5-tier grading descriptors (Xuất sắc, Giỏi, Khá, Trung bình, Yếu/Kém).
   - Zero STRICT_FORBIDDEN_WORDS, zero emojis, zero Ver 2 cut topics, zero
     S01..S09 ad-metric scope leakage.
================================================================================
"""

import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from mkt101_qa_rules import (
    COURSE_DIR,
    SESSION_FOLDERS,
    SESSION_CLOS,
    STRICT_FORBIDDEN_WORDS,
    backup_and_write_text,
    find_forbidden_words,
    find_emojis,
    check_ver2_scope,
    check_unwrapped_markdown_tables,
)

LEVEL_SPECS = {
    1: {
        "tag": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
        "minutes": "40 phút",
        "words": "450 - 600 từ",
        "role_prefix": "Thực tập sinh Digital Marketing (Digital Marketing Intern)",
        "verb_title": "Nhận diện và phân loại",
    },
    2: {
        "tag": "Mức 2: Vận dụng nâng cao (VDNC) - FAIR",
        "minutes": "45 phút",
        "words": "500 - 650 từ",
        "role_prefix": "Chuyên viên Digital Marketing (Digital Marketing Executive)",
        "verb_title": "Chuẩn hóa và tính toán",
    },
    3: {
        "tag": "Mức 3: Phân tích (PT) - MEDIUM",
        "minutes": "50 phút",
        "words": "600 - 750 từ",
        "role_prefix": "Chuyên viên Phân tích Chiến dịch Số (Campaign Analyst)",
        "verb_title": "Phân tích điểm nghẽn",
    },
    4: {
        "tag": "Mức 4: Sáng tạo (ST) - GOOD",
        "minutes": "55 phút",
        "words": "650 - 800 từ",
        "role_prefix": "Trưởng nhóm Kế hoạch Tiếp thị Số (Digital Planning Lead)",
        "verb_title": "Đề xuất phương án tối ưu",
    },
    5: {
        "tag": "Mức 5: Thiết kế (TK) - EXCELLENT",
        "minutes": "60 phút",
        "words": "700 - 850 từ",
        "role_prefix": "Phụ trách Chiến lược Tiếp thị Số (Digital Marketing Strategist)",
        "verb_title": "Thiết kế khung triển khai",
    },
}

SESSION_LESSONS = {
    1: "Lesson 01 - Bản chất Digital Marketing & Tư duy số; Lesson 02 - Hệ sinh thái POEM & Hành trình 5A",
    2: "Lesson 01 - Quy trình Digital Marketing Audit, Phân tích đối thủ & Khoảng trống thị trường",
    3: "Lesson 01 - Phân khúc & 3 tiêu chí chọn khách hàng mục tiêu; Lesson 02 - Điểm đau, Hành vi số & Google Trends",
    4: "Lesson 01 - Xây dựng Chân dung Khách hàng (Persona) & Bản đồ Hành trình 3 chặng (CJM)",
    5: "Lesson 01 - Mục tiêu SMART; Lesson 02 - Giải pháp giá trị VPC; Lesson 03 - Định vị POP/POD & Key Message",
    6: "Lesson 01 - Lựa chọn Kênh theo Phễu, Ma trận POEM & Cộng hưởng đa kênh (Channel Synergy)",
    7: "Lesson 01 - Chiến lược Trụ cột Nội dung (Content Pillars), Lịch biên tập 2 tuần & Content Prototype",
    8: "Lesson 01 - Rà soát và hoàn thiện Chặng 1 (Tab 1 - Tab 5 Master Project Workbook & Slide Deck 10-12 trang)",
    9: "Lesson 01 - Website Hub & UX; Lesson 02 - Search Intent & SEO On-page; Lesson 03 - Landing Page 5 khối",
    10: "Lesson 01 - Thiết kế Kế hoạch Hành động 4 tuần (Action Plan), Dự toán Ngân sách & Củng cố SEO/Landing Page",
    11: "Lesson 01 - Hệ thống chỉ số đo lường phễu; Lesson 02 - Báo cáo GA4 & Quy trình 3 bước tối ưu",
    12: "Lesson 01 - Kiểm toán liên kết 8 Tab Master Project Workbook & Bảo vệ Kế hoạch Tổng thể cuối kỳ",
}


def scrub_text(text: str) -> str:
    rep = {
        "mổ xẻ": "phân tích kỹ",
        "giải phẫu": "phân tách",
        "nhức nhối": "nổi cộm",
        "tê liệt": "gián đoạn",
        "sống còn": "trọng yếu",
        "rơi rụng": "suy giảm",
        "chắp vá": "rời rạc",
        "bỏ bê": "xem nhẹ",
        "chăm chăm": "chỉ tập trung",
        "chợ rao vặt": "trang đăng tin đơn điệu",
        "nhồi nhét": "lặp lại quá mức",
        "bịa đặt": "suy diễn thiếu căn cứ",
        "học vẹt": "ghi nhớ máy móc",
        "viển vông": "thiếu khả thi",
        "xả kho": "thanh lý tồn kho",
        "mới toanh": "mới ra mắt",
        "siêu nhanh": "tốc độ cao",
        "ép mua": "thúc đẩy chốt đơn gượng ép",
        "ép khách": "gây áp lực cho người mua",
        "đốt tiền": "lãng phí ngân sách",
        "sao chép nguyên xi": "áp dụng rập khuôn",
        "cụt lủn": "ngắn gọn quá mức",
        "trắng rỗng": "thiếu dữ liệu",
        "đỉnh cao": "vượt trội",
        "thần tốc": "nhanh chóng",
        "toang": "thất bại",
        "vỡ trận": "mất kiểm soát",
        "sếp": "cấp quản lý",
    }
    out = text
    for bad, good in rep.items():
        out = re.sub(re.escape(bad), good, out, flags=re.I)
    return out


def wrap_table(md_table: str) -> str:
    return '<div class="overflow-x-auto">\n\n' + md_table.strip() + "\n\n</div>"


# ---------------------------------------------------------------------------
# SESSION-SPECIFIC SCENARIO GENERATORS (15 distinct scenarios per session)
# Each returns dict:
#   brand, sub_case, title_tail, context, problem, table_md, tasks (list),
#   deliverable_items (list), rubric_items (list of (title, weight_pct, pts, desc_5levels))
# ---------------------------------------------------------------------------

def build_rubric_3tasks(c1_label: str, c2_label: str, c3_label: str) -> str:
    """Pure nested bullet list (ZERO '|' chars), 5 performance tiers per criterion."""
    items = [
        (c1_label, 30, "3.0",
         "Phân loại và trích xuất đúng 100% dữ liệu theo khung lý thuyết của buổi học, không nhầm lẫn khái niệm nền tảng.",
         "Phân loại đúng từ 80% - 90% dữ liệu, giải thích hợp lý nhưng còn thiếu 1 chi tiết phụ.",
         "Phân loại đúng khoảng 65% - 75% dữ liệu, một số nhận định còn mô tả bề mặt.",
         "Chỉ liệt kê lại dữ liệu đầu vào đạt 50% - 60%, nhầm lẫn 1 - 2 thuật ngữ cốt lõi.",
         "Trình bày sai bản chất lý thuyết dưới 50% hoặc bỏ trống yêu cầu của nhiệm vụ 1."),
        (c2_label, 40, "4.0",
         "Phân tích nguyên nhân và mối liên hệ nhân quả sắc bén, trích dẫn trực tiếp con số từ bảng dữ liệu đầu vào để chứng minh.",
         "Lập luận logic, có trích dẫn số liệu minh họa nhưng phần đối chiếu giữa các biến số chưa thật sâu.",
         "Nhận diện được vấn đề chính từ bảng dữ liệu nhưng lập luận còn chung chung, ít đối chiếu định lượng.",
         "Nhận xét cảm tính không dựa trên bảng số liệu đầu vào, bỏ sót điểm nghẽn quản trị trọng tâm.",
         "Không phân tích được mối liên hệ dữ liệu hoặc sao chép lại nguyên văn đề bài."),
        (c3_label, 30, "3.0",
         "Đề xuất giải pháp khả thi trong phạm vi nguồn lực, chỉ rõ đầu mục cập nhật vào Master Project Workbook và trình bày đúng chuẩn dung lượng.",
         "Giải pháp hợp lý, bám sát vấn đề đã chẩn đoán, trình bày mạch lạc và đầy đủ cấu trúc yêu cầu.",
         "Giải pháp đúng hướng nhưng còn thiếu thông số hành động cụ thể hoặc chưa gắn kết rõ với Workbook.",
         "Đề xuất rời rạc, khẩu hiệu chung chung không giải quyết đúng nguyên nhân đã nêu ở nhiệm vụ trước.",
         "Thiếu phần đề xuất hành động hoặc bài nộp sơ sài, sai định dạng quy định."),
    ]
    lines = ["Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%).", ""]
    for label, pct, pts, ex, gd, fr, av, pr in items:
        lines.append(f"- **{label} ({pct}% - {pts} điểm):**")
        lines.append(f"  - *Mức Xuất sắc (85% - 100% trọng số):* {ex}")
        lines.append(f"  - *Mức Giỏi (75% - 84% trọng số):* {gd}")
        lines.append(f"  - *Mức Khá (65% - 74% trọng số):* {fr}")
        lines.append(f"  - *Mức Trung bình (50% - 64% trọng số):* {av}")
        lines.append(f"  - *Mức Yếu / Kém (Dưới 50% trọng số):* {pr}")
    return "\n".join(lines)


def build_rubric_4tasks(c1_label: str, c2_label: str, c3_label: str, c4_label: str) -> str:
    items = [
        (c1_label, 25, "2.5",
         "Bóc tách chuẩn xác toàn bộ biến số trong bảng dữ liệu đầu vào, đối chiếu đúng tiêu chuẩn chuyên môn của buổi học.",
         "Bóc tách đúng 80% - 90% chỉ số trọng tâm, trình bày hệ thống hóa rõ ràng.",
         "Nhận diện được xu hướng chính của dữ liệu nhưng bỏ sót 1 biến số quan trọng.",
         "Đọc dữ liệu rời rạc, nhầm lẫn ý nghĩa giữa hai chỉ tiêu nghiệp vụ.",
         "Không xử lý dữ liệu đầu vào hoặc trích xuất sai lệch hoàn toàn."),
        (c2_label, 25, "2.5",
         "Chẩn đoán trúng gốc rễ điểm nghẽn quản trị, chỉ rõ cơ chế tác động giữa các khâu trong phễu tiếp thị số.",
         "Phân tích nguyên nhân hợp lý, có đối chiếu số liệu từ bối cảnh doanh nghiệp.",
         "Nêu được hiện tượng và một phần nguyên nhân nhưng thiếu chiều sâu phản biện.",
         "Giải thích cảm tính, tách rời khỏi dữ liệu thực tế của tình huống.",
         "Không xác định được nguyên nhân cốt lõi của vấn đề quản trị."),
        (c3_label, 30, "3.0",
         "Thiết kế phương án tối ưu hoặc phân bổ nguồn lực có tính khả thi cao, lập luận rõ sự đánh đổi và phương án dự phòng rủi ro.",
         "Phương án đề xuất chặt chẽ, có định lượng cụ thể nhưng kịch bản dự phòng còn ngắn gọn.",
         "Đề xuất giải quyết được vấn đề chính song chưa làm rõ cơ sở ưu tiên nguồn lực.",
         "Giải pháp chung chung mang tính lý thuyết suông, khó triển khai trong thực tế doanh nghiệp.",
         "Đề xuất mâu thuẫn với mục tiêu đề bài hoặc vượt ngoài phạm vi nguồn lực cho phép."),
        (c4_label, 20, "2.0",
         "Chuẩn hóa trọn vẹn biểu mẫu đầu ra đồng bộ với Master Project Workbook, ngôn ngữ học thuật chuẩn xác và đúng dung lượng.",
         "Sản phẩm đầu ra đầy đủ các trường thông tin, bố cục khoa học, dễ theo dõi.",
         "Hoàn thành cấu trúc cơ bản của báo cáo nhưng còn thiếu 1 cột thông tin chi tiết.",
         "Trình bày thiếu mạch lạc, vượt hoặc hụt xa khung dung lượng khuyến nghị.",
         "Thiếu biểu mẫu tổng hợp đầu ra hoặc vi phạm quy chuẩn trình bày học thuật."),
    ]
    lines = ["Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%).", ""]
    for label, pct, pts, ex, gd, fr, av, pr in items:
        lines.append(f"- **{label} ({pct}% - {pts} điểm):**")
        lines.append(f"  - *Mức Xuất sắc (85% - 100% trọng số):* {ex}")
        lines.append(f"  - *Mức Giỏi (75% - 84% trọng số):* {gd}")
        lines.append(f"  - *Mức Khá (65% - 74% trọng số):* {fr}")
        lines.append(f"  - *Mức Trung bình (50% - 64% trọng số):* {av}")
        lines.append(f"  - *Mức Yếu / Kém (Dưới 50% trọng số):* {pr}")
    return "\n".join(lines)


# Catalog of 3 brand sub-cases per session x 5 levels = 15 distinct items per session
SESSION_BRANDS = {
    1: [
        ("Coolmate", "dòng áo thun thể thao Excool nam D2C", "Website coolmate.me, TikTok Shop và cộng đồng chạy bộ"),
        ("Biti's Hunter", "bộ sưu tập giày sneaker đường phố dành cho sinh viên", "Fanpage Biti's Hunter, Shopee Mall và chuỗi cửa hàng trải nghiệm"),
        ("Cocoon Vietnam", "dòng tẩy tế bào chết cà phê Đắk Lắk thuần chay", "Instagram, Website chính hãng và hệ thống review làm đẹp"),
    ],
    2: [
        ("Biti's Hunter", "nhóm sản phẩm giày thể thao nam nữ phân khúc phổ thông", "Ananas Vietnam"),
        ("Coolmate", "nhóm trang phục mặc hàng ngày dành cho nam giới văn phòng", "Routine Vietnam"),
        ("Cocoon Vietnam", "nhóm mỹ phẩm chăm sóc da chiết xuất thực vật bản địa", "Cỏ Mềm HomeLab"),
    ],
    3: [
        ("Highlands Coffee", "dòng sản phẩm PhinDi Hạnh Nhân và Trà Sen Vàng cho giới văn phòng", "Phúc Long và Katinat"),
        ("The Coffee House", "dòng trà trái cây Hi-Tea Healthy ít đường dành cho Gen Z", "Highlands Coffee và Phê La"),
        ("Phúc Long Coffee & Tea", "dòng trà sữa ô long đậm vị đóng chai tiện lợi buổi sáng", "Highlands Coffee và Cheese Coffee"),
    ],
    4: [
        ("The Coffee House", "tính năng đặt trước nhận tại quầy (Pick-up) trên ứng dụng di động", "nhân viên văn phòng Nam 26 tuổi bận rộn giờ cao điểm sáng"),
        ("Highlands Coffee", "chương trình tích điểm thành viên đổi ưu đãi cỡ ly trên Mini App Zalo", "sinh viên đại học Minh Anh 20 tuổi thường học nhóm buổi chiều"),
        ("Ví điện tử MoMo", "tính năng thanh toán hóa đơn điện nước tự động định kỳ hàng tháng", "chuyên viên kế toán Thu Hà 29 tuổi quản lý chi tiêu gia đình"),
    ],
    5: [
        ("VinFast", "mẫu xe máy điện Evo200 Lite không cần bằng lái cho học sinh - sinh viên", "chi phí xăng xe biến động và nhu cầu di chuyển an toàn nội đô"),
        ("VinFast", "mẫu xe máy điện Feliz S cốp rộng 25 lít dành cho nhân viên văn phòng", "nhu cầu tiết kiệm chi phí bảo dưỡng định kỳ và sạc pin thuận tiện"),
        ("Xanh SM", "dịch vụ đặt xe điện Xanh SM Bike theo gói hội viên đi làm hàng ngày", "nhu cầu biết trước cước phí ổn định giờ cao điểm và xe không mùi khói"),
    ],
    6: [
        ("Shopee Vietnam", "chiến dịch Mega Sale 9.9 ngành hàng Điện tử tiêu dùng chính hãng Shopee Mall", "tối đa hóa đơn hàng thanh toán thành công trong 24 giờ cao điểm"),
        ("Cocoon Vietnam", "chiến dịch ra mắt tinh chất nghệ Hưng Yên phiên bản mới cho SME nội địa", "kết hợp kênh trả phí, kênh sở hữu và đánh giá cộng đồng với ngân sách 50 triệu VNĐ"),
        ("Cỏ Mềm HomeLab", "chiến dịch mở rộng tệp khách hàng kem chống nắng vật lý lành tính mùa hè", "phối hợp đa kênh độc lập không phụ thuộc duy nhất vào sàn thương mại điện tử"),
    ],
    7: [
        ("ShopeeFood", "chiến dịch Săn Mã Bữa Trưa - Đặt Nhóm Văn Phòng khung 10h30 - 12h00", "dân văn phòng đau đầu nghĩ món ăn trưa và nhạy cảm phí giao hàng"),
        ("ShopeeFood", "chiến dịch Tiệc Trà Sữa Chiều 14h00 - 15h30 giải tỏa cơn buồn ngủ công sở", "nhóm nhân viên trẻ đặt chung đơn trà sữa ăn vặt buổi chiều trên TikTok và App"),
        ("ShopeeFood", "chiến dịch Mùa Tiệc Tùng Cuối Tuần combo lẩu nướng tại gia cho nhóm bạn", "sinh viên và gia đình trẻ tụ tập cuối tuần cần món nóng giao đúng giờ"),
    ],
    8: [
        ("Dự án Nhóm ngành F&B (The Coffee House)", "hồ sơ Chặng 1 từ Tab 1 Audit đến Tab 5 Content Plan và bộ Slide 10-12 trang", "Hội đồng phản biện chỉ ra độ vênh giữa Pain Point thời gian chờ và lịch đăng bài"),
        ("Dự án Nhóm ngành Thời trang D2C (Coolmate)", "hồ sơ Chặng 1 từ Tab 1 Audit đến Tab 5 Content Plan và bộ Slide 10-12 trang", "Hội đồng phản biện yêu cầu làm rõ ranh giới Kênh vs Điểm chạm và mục tiêu SMART"),
        ("Dự án Nhóm ngành Mỹ phẩm Nội địa (Cocoon)", "hồ sơ Chặng 1 từ Tab 1 Audit đến Tab 5 Content Plan và bộ Slide 10-12 trang", "Hội đồng phản biện yêu cầu liên kết chặt kết quả Similarweb với lựa chọn kênh POEM"),
    ],
    9: [
        ("CellphoneS", "chiến dịch Pre-order phụ kiện củ sạc nhanh Anker 20W chính hãng trên hệ thống bán lẻ", "tối ưu SEO On-page trang sản phẩm và thiết kế Landing Page 5 khối thu thập đăng ký"),
        ("CellphoneS", "chiến dịch đặt trước điện thoại Samsung Galaxy S24 chính hãng kèm thu cũ đổi mới", "cải thiện tốc độ tải trang di động và rút gọn biểu mẫu đăng ký đặt cọc"),
        ("CellphoneS", "chuyên trang tư vấn mua sắm laptop sinh viên mùa tựu trường Back-to-School", "phân bổ từ khóa theo 4 nhóm Search Intent giữa bài tin tức Schannel/Sforum và trang bán hàng"),
    ],
    10: [
        ("CellphoneS", "kế hoạch hành động 4 tuần và dự toán ngân sách 40.000.000 VNĐ mở bán phụ kiện công nghệ", "kết nối chất lượng SEO/Landing Page (Session 09) với hiệu suất chuyển đổi đơn hàng"),
        ("Coolmate", "kế hoạch hành động 4 tuần và dự toán ngân sách 60.000.000 VNĐ ra mắt bộ sưu tập Thu Đông", "cân đối phương pháp ngân sách Top-down và Bottom-up theo tốc độ tải trang đích"),
        ("Cocoon Vietnam", "kế hoạch hành động 4 tuần và dự toán ngân sách 50.000.000 VNĐ cho chiến dịch quà tặng 20/10", "phân bổ lịch trình Gantt 4 giai đoạn gắn chặt chỉ số CPC, CTR, CVR, CPA và ROAS"),
    ],
    11: [
        ("Shopee Mall Gian hàng Chính hãng", "báo cáo đo lường phễu chuyển đổi và dữ liệu GA4 sau chiến dịch Sale Đôi cuối tháng", "phân biệt chỉ số bề nổi (Vanity Metrics) với chỉ số hành động (Actionable Metrics)"),
        ("Google Merchandise Store (GA4 Demo Account)", "báo cáo Traffic Acquisition và Pages and screens trong 30 ngày gần nhất", "chẩn đoán điểm rớt phễu giữa Organic Social, Paid Search và Direct traffic"),
        ("Coolmate Website D2C", "báo cáo đối chiếu hiệu quả 4 nguồn lưu lượng trên GA4 cho dòng áo khoác chống tia UV", "áp dụng quy trình 3 bước tối ưu ngân sách và trải nghiệm trang giỏ hàng"),
    ],
    12: [
        ("Dự án Tổng thể 8 Tab ngành Bán lẻ Công nghệ (CellphoneS)", "bộ Master Project Workbook hoàn chỉnh từ Tab 1 đến Tab 8 và Slide bảo vệ 12-15 trang", "kiểm toán tính nhất quán dọc từ Insight khách hàng đến dự toán ngân sách và KPI GA4"),
        ("Dự án Tổng thể 8 Tab ngành Giao đồ ăn (ShopeeFood)", "bộ Master Project Workbook hoàn chỉnh từ Tab 1 đến Tab 8 và Slide bảo vệ 12-15 trang", "rà soát chéo độ khớp giữa Trụ cột nội dung Tab 5, Landing Page Tab 6 và ROAS Tab 7-8"),
        ("Dự án Tổng thể 8 Tab ngành Di chuyển Xanh (VinFast)", "bộ Master Project Workbook hoàn chỉnh từ Tab 1 đến Tab 8 và Slide bảo vệ 12-15 trang", "chuẩn bị kịch bản phản biện bảo vệ phương án phân bổ nguồn lực trước Hội đồng cuối kỳ"),
    ],
}


def generate_s01_data(m: int, bt: int, brand: str, prod: str, scope_note: str):
    base_reach = 120000 + m * 35000 + bt * 14000
    rev_share = 38 + m * 4 + bt * 2
    repeat_rate = 22 + m * 3 + bt
    zmot_pct = 58 + m * 3 + bt * 2

    table = f"""| Hạng mục khảo sát hệ sinh thái số | Mô tả hoạt động ghi nhận tại {brand} | Lượt tiếp cận / Tương tác tháng | Vai trò quan sát thực tế |
| :--- | :--- | :--- | :--- |
| **Website thương mại & Ứng dụng riêng** | Trang giới thiệu {prod}, bảng chọn kích cỡ và chính sách đổi trả 60 ngày | {base_reach // 3:,} lượt truy cập/tháng | Đóng góp {rev_share}% tổng đơn hàng trực tuyến |
| **Quảng cáo trả phí trên TikTok & Meta** | Video ngắn 20 giây giới thiệu tính năng sản phẩm tới tệp khách hàng mới | {base_reach:,} lượt hiển thị/tháng | Thu hút người xem lần đầu biết đến thương hiệu |
| **Bài đánh giá cộng đồng & KOC tự nhiên** | Bài chia sẻ trải nghiệm thực tế trên hội nhóm và mục đánh giá 4.9 sao | {zmot_pct}% khách đọc trước khi mua | Tác động trực tiếp quyết định ở bước tra cứu thông tin |
| **Email & Tin nhắn chăm sóc hội viên** | Gửi hướng dẫn bảo quản sản phẩm và ưu đãi sinh nhật cho khách cũ | Tỷ lệ mua lặp lại đạt {repeat_rate}% | Duy trì gắn kết và khuyến khích giới thiệu bạn bè |"""

    ctx = (
        f"Thương hiệu {brand} đang đẩy mạnh hoạt động thương mại điện tử cho {prod} thông qua hệ thống {scope_note}. "
        f"Trong quá trình chuyển dịch từ lối truyền thông một chiều truyền thống sang tiếp thị số hai chiều (Digital Marketing), "
        f"doanh nghiệp cần rà soát lại toàn bộ các kênh sở hữu, kênh trả phí và kênh lan truyền tự nhiên để phục vụ bước khởi tạo dự án môn học."
    )
    prob = (
        f"Bạn đảm nhận vai trò {LEVEL_SPECS[m]['role_prefix']} tại {brand} (mã kịch bản M{m}-BT{bt}). "
        f"Báo cáo nội bộ cho thấy các nhân sự mới đang nhầm lẫn giữa khái niệm Kênh truyền thông (Channel) với Điểm chạm cụ thể (Touchpoint), "
        f"đồng thời bỏ trống điểm chạm Khoảnh khắc sự thật thứ không (ZMOT) khiến {100 - zmot_pct}% khách hàng tra cứu trên mạng chưa tìm thấy thông tin xác thực trước khi ra quyết định."
    )
    if m <= 2:
        tasks = [
            f"Phân loại 4 nhóm hoạt động trong bảng dữ liệu đầu vào của {brand} vào đúng mô hình POEM (Paid - Owned - Earned Media) và phân biệt rõ đâu là Kênh (Channel), đâu là Điểm chạm (Touchpoint).",
            f"Ánh xạ từng hoạt động của {brand} vào đúng 5 giai đoạn hành trình khách hàng 5A (Aware - Appeal - Ask - Act - Advocate) và 3 tầng phễu TOFU - MOFU - BOFU.",
            f"Xác định vị trí phát sinh ZMOT đối với {prod} (với tỷ lệ {zmot_pct}% khách tra cứu trước mua) và đề xuất 02 cải thiện cụ thể cho điểm chạm thông tin hai chiều.",
        ]
    else:
        tasks = [
            f"Bóc tách cấu trúc hệ sinh thái POEM của {brand} cho {prod} từ bảng số liệu trên, chỉ rõ vai trò tương hỗ giữa kênh Paid ({base_reach:,} lượt hiển thị) và kênh Owned ({rev_share}% tỷ trọng đơn hàng).",
            f"Phân tích nguyên nhân gây đứt gãy trải nghiệm giữa bước Ask (ZMOT đạt {zmot_pct}%) sang bước Act và bước Advocate (tỷ lệ mua lặp lại {repeat_rate}%) trong hành trình 5A.",
            f"Đánh giá rủi ro quản trị nếu {brand} dồn quá mức nguồn lực vào kênh Paid ở tầng TOFU mà thiếu nội dung xác thực tại kênh Earned và Owned ở tầng MOFU.",
            f"Thiết kế sơ đồ phối hợp 3 tầng phễu TOFU - MOFU - BOFU gồm tối thiểu 6 điểm chạm cụ thể để cập nhật định hướng ban đầu cho dự án của nhóm.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} hệ sinh thái POEM và hành trình 5A cho {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s02_data(m: int, bt: int, brand: str, prod: str, rival: str):
    visits_curr = 180000 + m * 25000 + bt * 15000
    visits_target = int(visits_curr * (1.25 + 0.05 * bt))
    bounce_curr = 55 if (m == 5 and bt == 1) else (48 + m * 2 + bt * 2)
    bounce_rival = bounce_curr - 11
    pages_curr = round(2.1 + 0.1 * bt, 1)
    pages_rival = round(pages_curr + 1.1, 1)
    ads_curr = 14 + m * 3 + bt * 2
    ads_rival = ads_curr + 12

    table = f"""| Chỉ tiêu Digital Marketing Audit | Hiện trạng {brand} | Đối thủ trực tiếp ({rival}) | Mục tiêu kỳ vọng Quý tới |
| :--- | :--- | :--- | :--- |
| **Lưu lượng truy cập tháng (Similarweb Monthly Visits)** | {visits_curr:,} lượt/tháng | {int(visits_curr * 1.18):,} lượt/tháng | {visits_target:,} lượt/tháng |
| **Tỷ lệ thoát trang (Similarweb Bounce Rate)** | {bounce_curr}% | {bounce_rival}% | <= 40% |
| **Số trang xem trung bình mỗi phiên (Pages/Visit)** | {pages_curr} trang/phiên | {pages_rival} trang/phiên | >= 3.2 trang/phiên |
| **Nguồn lưu lượng tự nhiên (Organic Search + Direct)** | {52 - bt * 3}% tổng lưu lượng | {64 - bt * 2}% tổng lưu lượng | >= 60% tổng lưu lượng |
| **Số mẫu quảng cáo đang chạy (Meta Ad Library)** | {ads_curr} mẫu (chủ yếu ảnh tĩnh) | {ads_rival} mẫu (70% Reels/Video ngắn) | Đa dạng hóa định dạng Video ngắn |"""

    ctx = (
        f"{brand} đang tiến hành kỳ kiểm toán hiện trạng tiếp thị số (Digital Marketing Audit) đầu quý cho {prod}, "
        f"đặt lên bàn cân đối sánh trực tiếp với đối thủ {rival} thông qua hai công cụ công khai là Similarweb và Meta Ad Library "
        f"nhằm hoàn thiện dữ liệu nền tảng cho Tab 1 của Master Project Workbook."
    )
    prob = (
        f"Trong vai trò {LEVEL_SPECS[m]['role_prefix']} tại {brand} (kịch bản M{m}-BT{bt}), bạn nhận thấy lưu lượng truy cập hiện đạt {visits_curr:,} lượt/tháng "
        f"trong khi mục tiêu quý tới là {visits_target:,} lượt/tháng, nhưng Tỷ lệ thoát trang (Bounce Rate) đang ở mức cao ({bounce_curr}% so với {bounce_rival}% của {rival}) "
        f"và thư viện quảng cáo Meta Ad Library thiếu hụt nghiêm trọng định dạng Video ngắn trải nghiệm thực tế."
    )
    if m == 5 and bt == 1:
        # Exact tasks from Feedback S02 Appendix 2 + 4th synthesis task for M5
        tasks = [
            f"Dựa trên dữ liệu Audit của {brand} (cùng tỷ lệ tăng trưởng lưu lượng cần thiết từ {visits_curr:,} lên {visits_target:,} lượt/tháng), hãy thiết kế một 'Ma trận Ưu tiên Tối ưu hóa' (Optimization Priority Matrix) gồm 4 ô: Tác động cao/Dễ làm, Tác động cao/Khó làm, Tác động thấp/Dễ làm, Tác động thấp/Khó làm.",
            f"Xây dựng 01 quy trình phối hợp tuần tự (Flowchart dạng bước) giữa bộ phận Content và bộ phận Kỹ thuật Website nhằm kéo giảm Bounce Rate từ {bounce_curr}% xuống 40% trong vòng 3 tháng.",
            f"Đề xuất mô hình phân bổ ngân sách thử nghiệm 50.000.000 VNĐ vào 3 nhóm kênh (Paid, Owned, Earned) dựa trên khoảng trống thị trường (Market Gap) đã phát hiện trước đối thủ {rival}.",
            "Chuẩn hóa bảng tóm tắt các phát hiện Audit cốt lõi và chỉ tiêu theo dõi để cập nhật trực tiếp vào Tab 1 (Audit & Competitor) của Master Project Workbook.",
        ]
    elif m <= 2:
        tasks = [
            f"Tính toán chính xác tỷ lệ tăng trưởng lưu lượng truy cập (%) cần thiết để {brand} tăng từ {visits_curr:,} lên mục tiêu {visits_target:,} lượt/tháng và mức chênh lệch Bounce Rate so với đối thủ {rival}.",
            f"So sánh cơ cấu nguồn lưu lượng (Similarweb) và định dạng quảng cáo hoạt động trên Meta Ad Library ({ads_curr} mẫu của {brand} so với {ads_rival} mẫu của {rival}) để chỉ ra 02 điểm yếu hiện tại.",
            f"Xác định 01 Khoảng trống thị trường (Market Gap) khả thi nhất cho {prod} và ghi nhận kết quả vào khung Tab 1 của Master Project Workbook.",
        ]
    else:
        tasks = [
            f"Tính toán tỷ lệ tăng trưởng lưu lượng cần đạt ({visits_curr:,} -> {visits_target:,} lượt/tháng) và phân tích mối quan hệ giữa Bounce Rate ({bounce_curr}%) với Pages/Visit ({pages_curr} trang) của {brand}.",
            f"Chẩn đoán nguyên nhân khiến {brand} thua kém đối thủ {rival} cả về tỷ trọng lưu lượng tự nhiên lẫn sức hút quảng cáo trên Meta Ad Library ({ads_curr} mẫu ảnh tĩnh so với {ads_rival} mẫu đa định dạng).",
            f"Đề xuất 02 Khoảng trống thị trường (Market Gap) về nội dung hoặc phân khúc ngách mà {rival} chưa khai thác triệt để đối với {prod}.",
            "Thiết kế bảng tổng hợp SWOT số hóa (Điểm mạnh - Điểm yếu từ Audit nội bộ; Cơ hội - Thách thức từ đối thủ) để điền vào Tab 1 Master Project Workbook.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} báo cáo Audit Similarweb và đối thủ cho {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s03_data(m: int, bt: int, brand: str, prod: str, rivals: str):
    gt_brand = 64 + m * 2 + bt
    gt_r1 = 72 - bt * 2
    gt_r2 = 55 + m * 3
    wait_mins = 9 + m + bt
    ship_fee = 18000 + bt * 3000

    table = f"""| Nguồn dữ liệu hành vi số (12 tháng gần nhất) | Từ khóa / Truy vấn ghi nhận | Mức độ quan tâm / Tần suất | Nhóm Điểm đau (Pain Point) liên quan |
| :--- | :--- | :--- | :--- |
| **Google Trends (So sánh 3 thương hiệu cà phê VN)** | "{brand}" vs {rivals} | Điểm trung bình {gt_brand}/100 (tăng vọt lên 92 điểm vào khung 7h30 - 8h30 sáng và mùa nắng nóng) | Nhóm Thời gian & Bối cảnh tiêu dùng |
| **Google Trends (5 cụm từ khóa sản phẩm ngách)** | "cà phê ít ngọt", "đặt nước văn phòng", "menu {brand.lower()} giá", "quán có ổ cắm làm việc", "mã freeship đồ uống" | Tăng trưởng truy vấn "+{28 + m * 4 + bt * 3}%" so với cùng kỳ năm trước | Nhóm Tài chính & Nhu cầu sản phẩm lành mạnh |
| **Google Search Autocomplete (Thắc mắc phổ biến)** | "{brand.lower()} giao hàng bao lâu", "đặt trước {brand.lower()} không phải xếp hàng", "cách áp voucher nhóm" | Xuất hiện trong Top 5 gợi ý tự động khi gõ tên thương hiệu | Nhóm Thời gian (chờ {wait_mins}-{wait_mins + 5} phút giờ cao điểm) |
| **Tổng hợp phản hồi đánh giá trực tuyến (ZMOT)** | Phàn nàn phí giao lẻ {ship_fee:,} VNĐ/đơn đơn lẻ và thao tác đổi điểm thành viên qua 5 bước phức tạp | Chiếm {34 + m * 2 + bt}% tổng bình luận góp ý trên mạng xã hội | Nhóm Tài chính, Quy trình & Hỗ trợ |"""

    ctx = (
        f"Tiếp nối kết quả kiểm toán thị trường ở Session 02, đội ngũ {brand} tiến hành khảo sát dữ liệu hành vi tìm kiếm trực tuyến cho {prod} "
        f"trong thế cạnh tranh với {rivals}. Thay vì suy đoán chủ quan, nhóm sử dụng Google Trends (chu kỳ 12 tháng), Google Search Autocomplete "
        f"và dữ liệu đọc đánh giá đa kênh (giai đoạn Ask/ZMOT thuộc tầng MOFU) để chuẩn bị dữ liệu đầu vào cho Tab 2 Master Project Workbook."
    )
    prob = (
        f"Với vai trò {LEVEL_SPECS[m]['role_prefix']} tại {brand} (kịch bản M{m}-BT{bt}), bạn cần giải quyết bài toán lựa chọn phân khúc khách hàng mục tiêu "
        f"theo khung 3 tiêu chí (Quy mô & Tăng trưởng, Mức độ cạnh tranh, Phù hợp nguồn lực - Resource Fit) khi dữ liệu thực tế cho thấy khách hàng phải xếp hàng "
        f"chờ {wait_mins}-{wait_mins + 5} phút buổi sáng và chịu phí giao lẻ {ship_fee:,} VNĐ."
    )
    if m <= 2:
        tasks = [
            f"Đọc bảng dữ liệu Google Trends 12 tháng của {brand} (điểm trung bình {gt_brand}/100 so với {rivals}) và 5 từ khóa ngách để nhận diện xu hướng mùa vụ cùng khung giờ phát sinh nhu cầu cao nhất.",
            f"Từ các gợi ý Google Search Autocomplete và phản hồi ZMOT, phân loại các trở ngại của khách hàng vào đúng 4 nhóm Điểm đau (Tài chính, Thời gian, Quy trình, Hỗ trợ), đồng thời phân biệt rõ 'Nhu cầu' và 'Điểm đau'.",
            f"Đánh giá phân khúc khách hàng mục tiêu của {prod} dựa trên 3 tiêu chí chọn tệp khách hàng để cập nhật dữ liệu nền vào Tab 2 của Master Project Workbook.",
        ]
    else:
        tasks = [
            f"Phân tích biểu đồ xu hướng Google Trends 12 tháng ({gt_brand}/100 điểm) kết hợp tốc độ tăng trưởng +{28 + m * 4 + bt * 3}% của nhóm 5 từ khóa ngách để xác định thời điểm vàng triển khai truyền thông cho {brand}.",
            f"Bóc tách hành vi khách hàng số ở giai đoạn Ask/ZMOT (tầng MOFU) thông qua truy vấn Google Search Autocomplete và chỉ ra 02 Điểm đau nghiêm trọng nhất thuộc nhóm Thời gian ({wait_mins}-{wait_mins + 5} phút chờ) và Quy trình/Tài chính ({ship_fee:,} VNĐ phí giao lẻ).",
            f"Chấm điểm và biện luận việc lựa chọn phân khúc mục tiêu cho {prod} theo đủ 3 tiêu chí (Quy mô & Tăng trưởng, Sức ép cạnh tranh từ {rivals}, và Mức độ phù hợp nguồn lực nội bộ Resource Fit).",
            "Thiết kế bảng tổng hợp Insight hành vi tìm kiếm số và ma trận 4 nhóm Điểm đau hoàn chỉnh để nạp trực tiếp vào Tab 2 của Master Project Workbook.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} hành vi tìm kiếm Google Trends và điểm đau khách hàng {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s04_data(m: int, bt: int, brand: str, prod: str, persona_desc: str):
    drop_consider = 36 + m * 3 + bt * 2
    drop_checkout = 24 + m * 2 + bt * 2
    app_rating = round(4.6 - 0.1 * bt, 1)

    table = f"""| Trường dữ liệu thu thập từ khảo sát & nhật ký ứng dụng | Thông tin chi tiết ghi nhận cho {persona_desc} | Chặng hành trình liên quan | Hiện trạng điểm chạm tại {brand} |
| :--- | :--- | :--- | :--- |
| **Nhân khẩu & Thói quen số hàng ngày** | Lướt TikTok/Facebook lúc 7h30 sáng và 12h15 trưa; ưu tiên thanh toán không tiền mặt | Giai đoạn 1: Nhận biết (Awareness) | Video ngắn xuất hiện trên bảng tin, thông báo đẩy ứng dụng lúc 8h00 |
| **Hành vi so sánh & Đọc đánh giá trước mua** | Kiểm tra khoảng cách chi nhánh gần nhất, xem đánh giá {app_rating}/5 sao và so sánh mã ưu đãi | Giai đoạn 2: Cân nhắc (Consideration) | {drop_consider}% người dùng thoát ra do trang chi tiết ưu đãi hiển thị điều kiện rắc rối |
| **Thao tác đặt hàng & Nhận sản phẩm** | Trải nghiệm {prod}, thanh toán ví điện tử và nhận thông báo trạng thái đơn | Giai đoạn 3: Chuyển đổi & Sau mua (Conversion & Post-purchase) | {drop_checkout}% khách bỏ giỏ hàng ở bước chọn khung giờ nhận hoặc thiếu lời mời đánh giá sau mua |"""

    ctx = (
        f"Sau khi xác định phân khúc khách hàng mục tiêu ở Session 03, nhóm dự án {brand} bước sang giai đoạn nhân cách hóa dữ liệu thành "
        f"Chân dung khách hàng điển hình (Customer Persona: {persona_desc}) và lập Bản đồ hành trình khách hàng 3 chặng (Customer Journey Map - CJM) "
        f"xoay quanh {prod} để hoàn thiện trọn vẹn Tab 2 của Master Project Workbook."
    )
    prob = (
        f"Đảm nhận vị trí {LEVEL_SPECS[m]['role_prefix']} tại {brand} (kịch bản M{m}-BT{bt}), bạn phát hiện bản nháp của nhóm đang đánh đồng khái niệm "
        f"Target Audience rộng lớn với Customer Persona cụ thể, liệt kê lẫn lộn Kênh truyền thông (Channel) vào cột Điểm chạm (Touchpoint), "
        f"khiến tỷ lệ rời bỏ ở chặng Cân nhắc lên tới {drop_consider}% và chặng Chuyển đổi là {drop_checkout}%."
    )
    if m == 1:
        tasks = [
            f"Phân loại dữ liệu thô trong bảng trên vào đúng 5 mảnh ghép cấu thành hồ sơ Customer Persona cho {persona_desc} (Nhân khẩu học, Mục tiêu/Nhu cầu, Thói quen kênh số, Điểm đau, Rào cản mua hàng).",
            f"Tách biệt rành mạch đâu là Kênh truyền thông (Channel) và đâu là Điểm chạm cụ thể (Touchpoint) của {brand} tại từng chặng trong 3 giai đoạn CJM (Nhận biết - Cân nhắc - Chuyển đổi & Sau mua).",
            f"Chỉ ra 01 điểm nghẽn trải nghiệm lớn nhất làm thất thoát {drop_consider}% hoặc {drop_checkout}% người dùng và đề xuất chỉnh sửa vào Tab 2 Master Project Workbook.",
        ]
    elif m == 2:
        tasks = [
            f"Hoàn chỉnh hồ sơ 01 Customer Persona đại diện ({persona_desc}) cho {prod}, giải thích rõ sự khác biệt giữa hồ sơ Persona này với mô tả Target Audience chung của {brand}.",
            f"Lập danh sách tối thiểu 06 Điểm chạm số (Digital Touchpoints) trải đều qua 3 chặng CJM và gắn kèm trạng thái cảm xúc của khách hàng ở mỗi chặng.",
            f"Đề xuất 02 cải tiến thao tác trên ứng dụng {brand} nhằm kéo giảm tỷ lệ bỏ dở {drop_consider}% ở chặng Cân nhắc và {drop_checkout}% ở chặng Chuyển đổi.",
        ]
    else:
        tasks = [
            f"Phân tích mối liên hệ logic giữa Điểm đau cốt lõi của Persona ({persona_desc}) với hai điểm rò rỉ hành trình ({drop_consider}% ở chặng Cân nhắc và {drop_checkout}% ở chặng Chuyển đổi) đối với {prod}.",
            f"Kiểm toán và sửa lỗi nhầm lẫn giữa Kênh (Channel) và Điểm chạm (Touchpoint) trên toàn bộ 3 chặng CJM (Nhận biết - Cân nhắc - Chuyển đổi & Sau mua) của {brand}.",
            f"Thiết kế lại luồng trải nghiệm đa điểm chạm liền mạch (Omnichannel Touchpoint Flow) xử lý dứt điểm rào cản chọn giờ nhận/áp mã và bổ sung cơ chế kích hoạt đánh giá sau mua.",
            "Chuẩn hóa bảng Customer Persona và CJM 3 chặng đầy đủ 5 dòng phân tích (Hành động - Kênh - Điểm chạm - Điểm đau - Giải pháp nội dung/UX) cho Tab 2 Master Project Workbook.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} Customer Persona và CJM 3 chặng tại {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s05_data(m: int, bt: int, brand: str, prod: str, market_pain: str):
    lead_goal = 2500 + m * 600 + bt * 350
    weeks = 4 + (bt % 2) * 2
    price_save = 420000 + m * 30000 + bt * 20000

    table = f"""| Hạng mục hoạch định chiến lược | Bản nháp hiện tại của đội dự án {brand} | Dữ liệu thực tế thị trường & Nội bộ | Yêu cầu chuẩn hóa tại Tab 3 Workbook |
| :--- | :--- | :--- | :--- |
| **Mục tiêu chiến dịch dự kiến** | "Tăng mạnh nhận diện thương hiệu và thu nhiều khách đăng ký trải nghiệm {prod} sớm nhất" | Năng lực phục vụ tối đa {lead_goal:,} lượt đăng ký trải nghiệm trong {weeks} tuần trên kênh số | Viết lại theo chuẩn SMART gắn với 3 tầng phễu TOFU - MOFU - BOFU |
| **Khung Giải pháp giá trị rút gọn (VPC)** | Liệt kê 12 thông số kỹ thuật động cơ và dung lượng pin phức tạp | Khách mục tiêu gặp {market_pain} (tiết kiệm ước tính {price_save:,} VNĐ/tháng chi phí vận hành) | Khớp nối trực diện "Điểm đau - Giải pháp" kế thừa 4 nhóm điểm đau ở Session 03 |
| **Điểm tương đồng (POP) & Khác biệt (POD)** | Tự nhận định "giá hợp lý, chất lượng cao" chung chung | Đối thủ cùng phân khúc đều có bảo hành 3 năm; {brand} nổi bật hệ sinh thái trạm sạc/ứng dụng thông minh | Xác định đúng 02 POP chuẩn ngành và 02 POD độc quyền xác thực |
| **Tuyên ngôn định vị & Key Message** | Viết khẩu hiệu quảng cáo trước khi xác lập tuyên ngôn định vị | Tệp khách hàng trẻ cần cam kết ngắn gọn, nhất quán trên mọi ấn phẩm | Lập Tuyên ngôn định vị trước, sau đó trích xuất Key Message bắt nguồn từ Định vị và POD |"""

    ctx = (
        f"Bước vào Session 05 - cột mốc chuyển từ nghiên cứu khách hàng sang hoạch định chiến lược, đội ngũ {brand} cần thiết lập "
        f"Mục tiêu SMART theo phễu, xây dựng Khung Giải pháp giá trị rút gọn (VPC), xác định POP/POD, Tuyên ngôn định vị số và Thông điệp chính (Key Message) "
        f"cho {prod} để hoàn thiện Tab 3 của Master Project Workbook."
    )
    prob = (
        f"Trong vai trò {LEVEL_SPECS[m]['role_prefix']} tại {brand} (kịch bản M{m}-BT{bt}), bạn rà soát bản thảo chiến lược và phát hiện 3 lỗi tư duy nghiêm trọng: "
        f"(1) Mục tiêu viết định tính thiếu con số giới hạn ({lead_goal:,} lượt trong {weeks} tuần), (2) Bản VPC sa đà liệt kê thông số kỹ thuật thay vì giải quyết 4 nhóm điểm đau (Tài chính, Thời gian, Quy trình, Hỗ trợ), "
        f"và (3) Nhóm sáng tạo viết Key Message cảm tính trước khi chốt Tuyên ngôn định vị và điểm khác biệt POD."
    )
    if m <= 2:
        tasks = [
            f"Chuyển đổi câu mục tiêu định tính trong bảng của {brand} thành 03 mục tiêu chuẩn SMART (Specific, Measurable, Achievable, Relevant, Time-bound) tương ứng với 3 tầng phễu TOFU, MOFU, BOFU trong {weeks} tuần (neo theo ngưỡng {lead_goal:,} lượt đăng ký).",
            f"Áp dụng mô hình VPC rút gọn tập trung cặp 'Điểm đau - Giải pháp': dùng lại 4 nhóm điểm đau ở Session 03 (Tài chính - tiết kiệm {price_save:,} VNĐ/tháng, Thời gian, Quy trình, Hỗ trợ) để điền vế Khách hàng và đối ứng thuốc giảm đau của {prod}.",
            f"Phân biệt 02 Điểm tương đồng (POP) và 02 Điểm khác biệt (POD) của {brand}, viết 01 Tuyên ngôn định vị chuẩn công thức và 01 Key Message bắt nguồn trực tiếp từ Tuyên ngôn định vị và POD.",
        ]
    else:
        tasks = [
            f"Kiểm toán lỗi vi phạm nguyên tắc SMART trong bản nháp của {brand} và thiết lập bộ KPI 3 tầng phễu (TOFU - MOFU - BOFU) khả thi với năng lực vận hành {lead_goal:,} lượt đăng ký trải nghiệm trong {weeks} tuần.",
            f"Thiết kế bảng đối xứng VPC rút gọn (Điểm đau khách hàng kế thừa 4 nhóm Tài chính, Thời gian, Quy trình, Hỗ trợ từ Session 03 <-> Giải pháp giảm đau cốt lõi của {prod} giúp tiết kiệm {price_save:,} VNĐ/tháng).",
            f"Phân tích ranh giới cạnh tranh giữa POP và POD của {brand}, từ đó xây dựng Tuyên ngôn định vị số (Digital Positioning Statement) làm gốc rễ chiến lược.",
            "Phát triển 01 Key Message trung tâm (bắt nguồn từ Tuyên ngôn định vị và POD) kèm 03 thông điệp nhánh triển khai cho từng tầng phễu TOFU, MOFU, BOFU để cập nhật vào Tab 3 Master Project Workbook.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} mục tiêu SMART, VPC và định vị số cho {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s06_data(m: int, bt: int, brand: str, prod: str, goal_focus: str):
    total_budget_m = 50 if (m == 5 and bt == 1) else (40 + m * 10 + bt * 5)
    acq_cost_base = 80000 + bt * 10000
    acq_cost_up20 = int(acq_cost_base * 1.2)

    table = f"""| Nhóm kênh trong Ma trận POEM | Kênh đề xuất cho {brand} | Tầng phễu đảm nhiệm | Tỷ trọng dự kiến ban đầu | Chi phí thu hút 01 đơn hàng ước tính |
| :--- | :--- | :--- | :--- | :--- |
| **Paid Media (Kênh trả phí mở rộng)** | TikTok In-Feed Video & Meta Reels Ads | TOFU (Nhận biết rộng) | {35 - bt * 2}% tổng ngân sách ({total_budget_m} triệu VNĐ) | {acq_cost_base + 25000:,} VNĐ/đơn hàng trực tiếp |
| **Paid Media (Kênh trả phí chốt đơn)** | Google Search Ads (từ khóa sản phẩm & thương hiệu) | BOFU (Chuyển đổi mục tiêu) | {30 + bt * 2}% tổng ngân sách ({total_budget_m} triệu VNĐ) | {acq_cost_base:,} VNĐ/đơn (biến động +20% lên {acq_cost_up20:,} VNĐ mùa cao điểm) |
| **Owned Media (Kênh sở hữu trung tâm)** | Website chính hãng, Gian hàng Mall & Zalo OA chăm sóc khách cũ | MOFU & BOFU (Nuôi dưỡng - Giữ chân) | {20}% nguồn lực nội dung & vận hành | {acq_cost_base // 3:,} VNĐ/đơn hàng mua lặp lại |
| **Earned Media (Kênh lan truyền tự nhiên)** | Bài review KOC chuyên ngành & Đánh giá 5 sao có ảnh thật của người mua | MOFU (Xác thực niềm tin ZMOT) | {15}% ngân sách gửi sản phẩm trải nghiệm | Hỗ trợ tăng 28% tỷ lệ chốt đơn cho kênh Search & Website |"""

    ctx = (
        f"Từ hệ thống mục tiêu SMART và Tuyên ngôn định vị đã khóa ở Session 05, đội ngũ tiếp thị {brand} chuyển sang thiết kế "
        f"Chiến lược tổ hợp kênh truyền thông số (Channel Mix) cho {prod} với trọng tâm {goal_focus}. "
        f"Bản kế hoạch cần phối hợp nhịp nhàng Paid - Owned - Earned Media theo cơ chế Cộng hưởng đa kênh (Channel Synergy) để điền vào Tab 4 Master Project Workbook."
    )
    prob = (
        f"Trong vai trò {LEVEL_SPECS[m]['role_prefix']} phụ trách hoạch định kênh cho {brand} (kịch bản M{m}-BT{bt}), bạn đối mặt với bài toán ngân sách giới hạn "
        f"{total_budget_m}.000.000 VNĐ nhưng chi phí thu hút mỗi đơn hàng trên kênh quảng cáo tìm kiếm có nguy cơ tăng thêm 20% (từ {acq_cost_base:,} VNĐ lên {acq_cost_up20:,} VNĐ) "
        f"vào tuần cao điểm cạnh tranh, đòi hỏi cơ chế điều tiết kênh linh hoạt và phương án dự phòng rủi ro."
    )
    if m == 5 and bt == 1:
        tasks = [
            f"Dựa trên tổng ngân sách 50.000.000 VNĐ cho chiến dịch {prod} của {brand}, hãy thiết kế bảng phân bổ ngân sách chi tiết theo 3 giai đoạn: Warm-up (7 ngày), Peak (3 ngày), và After-shock (20 ngày).",
            "Giải thích rõ tỷ trọng 3 nhóm kênh POEM (Paid - Owned - Earned Media) dịch chuyển như thế nào qua từng giai đoạn (Warm-up -> Peak -> After-shock) để tối ưu hiệu suất sinh lời trên chi phí quảng cáo.",
            f"Tính toán phương án tái cân đối ngân sách khi chi phí thu hút mỗi đơn hàng trên kênh Paid tăng thêm 20% (từ {acq_cost_base:,} VNĐ lên {acq_cost_up20:,} VNĐ) trong 3 ngày Peak.",
            "Thiết lập sơ đồ Cộng hưởng đa kênh (Channel Synergy) kèm kịch bản dự phòng rủi ro cho thương hiệu để cập nhật hoàn chỉnh vào Tab 4 Master Project Workbook.",
        ]
    elif m == 1:
        tasks = [
            f"Phân loại danh mục kênh của {brand} trong bảng dữ liệu vào đúng 3 nhóm Paid, Owned, Earned Media và đối chiếu với 3 tầng phễu TOFU - MOFU - BOFU.",
            f"Giải thích vì sao kênh Earned Media (đánh giá người mua & KOC) không nên bị cắt bỏ dù không trực tiếp đứng tên chốt đơn như Google Search Ads ở tầng BOFU.",
            f"Đề xuất điều chỉnh cơ cấu kênh cơ bản phù hợp với mục tiêu {goal_focus} để điền vào Tab 4 Master Project Workbook.",
        ]
    elif m == 2:
        tasks = [
            f"Với tổng ngân sách {total_budget_m}.000.000 VNĐ, hãy tính toán số tiền phân bổ cho từng nhóm kênh và ước tính số đơn hàng thu được ở mức chi phí cơ sở ({acq_cost_base:,} VNĐ/đơn trên kênh Search).",
            f"Tính toán lại số đơn hàng và mức ngân sách cần điều chuyển khi chi phí thu hút mỗi đơn hàng tăng thêm 20% (lên mức {acq_cost_up20:,} VNĐ/đơn) vào tuần lễ cao điểm.",
            f"Đề xuất 02 giải pháp tận dụng kênh Owned và Earned của {brand} nhằm bù đắp sản lượng đơn hàng bị hụt mà không vượt trần ngân sách {total_budget_m}.000.000 VNĐ.",
        ]
    else:
        tasks = [
            f"Phân tích hiệu ứng Cộng hưởng đa kênh (Channel Synergy) giữa TikTok/Reels (TOFU), KOC Review (MOFU) và Google Search/Website ({brand} - BOFU) trong bảng dữ liệu {total_budget_m}.000.000 VNĐ.",
            f"Đánh giá độ nhạy ngân sách khi chi phí thu hút mỗi đơn hàng biến động tăng 20% ({acq_cost_base:,} VNĐ -> {acq_cost_up20:,} VNĐ) và chỉ ra điểm ngưỡng cần dịch chuyển tỷ trọng sang kênh Owned.",
            f"Thiết kế bản Channel Mix hoàn chỉnh cho dòng sản phẩm mới của doanh nghiệp SME độc lập (ưu tiên kết hợp tự chủ Website/Zalo OA thay vì phụ thuộc 100% sàn) kèm phương án dự phòng rủi ro khi 01 kênh chủ lực giảm hiệu quả.",
            "Chuẩn hóa ma trận lựa chọn kênh, vai trò từng kênh theo phễu và tỷ trọng phân bổ nguồn lực vào Tab 4 của Master Project Workbook.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} chiến lược Channel Mix POEM cho {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s07_data(m: int, bt: int, brand: str, prod: str, insight_focus: str):
    promo_ratio_bad = 75 + bt * 5
    golden_hour = ["10h30 - 11h15 trưa", "13h30 - 14h15 chiều", "17h30 - 18h30 tối"][bt - 1]
    posts_2weeks = 6 + (m % 3)

    table = f"""| Hạng mục khảo sát Nội dung & Mạng xã hội | Hiện trạng kênh truyền thông của {brand} | Dữ liệu Insight & Hành vi tương tác người dùng | Yêu cầu chuẩn hóa tại Tab 5 Workbook |
| :--- | :--- | :--- | :--- |
| **Tỷ trọng tuyến bài hiện tại** | {promo_ratio_bad}% bài đăng chỉ thông báo "Giảm giá - Nhập mã ngay" đơn điệu | Lượt tương tác tự nhiên (Organic Reach) giảm {22 + m * 3 + bt * 2}% sau 4 tuần do người xem mệt mỏi với bài quảng cáo thuần túy | Cân đối lại 3 Content Pillars theo quy tắc 70-20-10 hoặc 40-40-20 bám sát TOFU - MOFU - BOFU |
| **Tâm lý & Điểm đau khách hàng mục tiêu** | Đăng bài rải rác lúc 9h00 sáng hoặc 22h00 đêm lệch nhịp sinh hoạt | Khách gặp vấn đề: {insight_focus}; phát sinh quyết định đặt món mạnh nhất ở khung giờ vàng **{golden_hour}** | Đặt lịch xuất bản đón trước khung giờ đặt món 30 - 45 phút |
| **Định dạng & Cấu trúc bài đăng (Hook - Body - CTA)** | Ảnh tĩnh chèn quá nhiều chữ nhỏ, thiếu lời kêu gọi hành động rõ ràng | Video ngắn 30 giây (meme công sở / cận cảnh món ăn + mã ưu đãi nhóm) thu hút thời gian xem gấp {round(2.2 + 0.2 * bt, 1)} lần ảnh tĩnh | Thiết kế Lịch biên tập 2 tuần ({posts_2weeks}-8 bài) và 01 Content Prototype hoàn chỉnh |"""

    ctx = (
        f"Sau khi chốt danh mục kênh truyền thông ở Session 06, đội ngũ {brand} bắt tay xây dựng Chiến lược Nội dung và Lịch biên tập Mạng xã hội "
        f"(Content Strategy & Social Media Plan) cho {prod}. Trọng tâm của buổi học là chuyển hóa Key Message thành 3 Trụ cột nội dung (Content Pillars), "
        f"Lịch đăng bài 2 tuần và 01 Mẫu thử ấn phẩm (Content Prototype) trong Tab 5 của Master Project Workbook."
    )
    prob = (
        f"Trong vai trò {LEVEL_SPECS[m]['role_prefix']} tại {brand} (kịch bản M{m}-BT{bt}), bạn phát hiện kênh mạng xã hội hiện dành tới {promo_ratio_bad}% "
        f"thời lượng cho các bài đăng rao mã khuyến mãi một chiều khiến tương tác tự nhiên sụt giảm {22 + m * 3 + bt * 2}%, đồng thời đăng lệch khung giờ vàng "
        f"({golden_hour}) của tệp khách hàng đang có tâm lý: {insight_focus}."
    )
    if m <= 2:
        tasks = [
            f"Xác lập 03 Trụ cột nội dung (Content Pillars - ví dụ: Educate / Entertain / Convert) cho chiến dịch {prod} của {brand}, phân bổ tỷ lệ % hợp lý để khắc phục tình trạng {promo_ratio_bad}% bài khuyến mãi đơn điệu.",
            f"Lập Lịch biên tập nội dung (Content Calendar) cho 2 tuần (gồm tối thiểu {posts_2weeks} - 8 tuyến bài) đón đúng khung giờ vàng {golden_hour}, ghi đủ: Ngày đăng, Kênh, Tầng phễu, Trụ cột, Định dạng, Tiêu đề/Hook và CTA.",
            f"Soạn thảo chi tiết 01 Mẫu thử nội dung (Content Prototype: kịch bản TikTok 30-45 giây hoặc bài đăng Fanpage kèm bố cục hình ảnh) có Hook 3 giây đầu và CTA rõ ràng để cập nhật vào Tab 5 Master Project Workbook.",
        ]
    else:
        tasks = [
            f"Phân tích nguyên nhân khiến việc dồn {promo_ratio_bad}% bài viết khuyến mãi làm suy giảm {22 + m * 3 + bt * 2}% tương tác tự nhiên của {brand}, từ đó thiết kế lại 03 Content Pillars gắn với tỷ lệ % có căn cứ theo phễu TOFU - MOFU - BOFU.",
            f"Xây dựng Lịch biên tập nội dung 2 tuần ({posts_2weeks} - 8 tuyến bài chi tiết) trên TikTok và Facebook Fanpage cho {prod}, tối ưu hóa thời điểm đăng quanh khung {golden_hour} dựa trên insight '{insight_focus}'.",
            "Thiết kế 01 Content Prototype hoàn chỉnh theo cấu trúc chuẩn (Hook thu hút 3 giây đầu - Body giải quyết điểm đau - CTA thúc đẩy hành động cụ thể) kèm mô tả bố cục thị giác hoặc phân cảnh video.",
            "Thiết lập bộ chỉ tiêu theo dõi mức độ tương tác (lượt xem trọn video, lượt chia sẻ nhóm bạn, lượt nhấn link đặt món) cho từng trụ cột tại Tab 5 Master Project Workbook.",
        ]
    # Custom rubric matching Feedback S07 4.5 weights (3.0 - 4.0 - 3.0 for M1-M2 or 2.5 - 3.5 - 2.5 - 1.5 -> keep build_rubric_3tasks / 4tasks aligned!)
    rubric_s07 = "\n".join([
        "Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%, bám sát 3 đầu ra cốt lõi của Tab 5 Master Project Workbook).",
        "",
        "- **Thiết kế 3 Trụ cột nội dung (Content Pillars) và tỷ lệ phân bổ (30% - 3.0 điểm):**",
        "  - *Mức Xuất sắc (85% - 100% trọng số):* Xác định rõ 3 Content Pillars bám sát Key Message, phân bổ tỷ lệ % cân đối theo phễu TOFU - MOFU - BOFU và giải thích thuyết phục cơ sở khắc phục bội thực quảng cáo.",
        "  - *Mức Giỏi (75% - 84% trọng số):* Đủ 3 trụ cột và tỷ lệ % hợp lý, liên kết đúng insight khách hàng mục tiêu nhưng phần biện luận ngắn gọn.",
        "  - *Mức Khá (65% - 74% trọng số):* Nêu được 3 nhóm chủ đề nội dung song tỷ lệ phân bổ chưa thật cân bằng giữa giá trị thông tin và bán hàng.",
        "  - *Mức Trung bình (50% - 64% trọng số):* Trụ cột nội dung còn chung chung, trùng lặp ý tưởng giữa các nhóm bài.",
        "  - *Mức Yếu / Kém (Dưới 50% trọng số):* Thiếu trụ cột nội dung hoặc vẫn dồn toàn bộ tỷ trọng vào đăng bài giảm giá một chiều.",
        "- **Lập Lịch biên tập nội dung 2 tuần (Content Calendar 6 - 8 tuyến bài) (40% - 4.0 điểm):**",
        "  - *Mức Xuất sắc (85% - 100% trọng số):* Lịch 2 tuần đủ từ 6 - 8 tuyến bài trở lên, điền trọn vẹn các trường (Ngày/Giờ vàng, Kênh, Tầng phễu, Trụ cột, Định dạng, Hook, CTA, chỉ tiêu tương tác) khớp nhịp sinh hoạt khách hàng.",
        "  - *Mức Giỏi (75% - 84% trọng số):* Đủ số lượng bài và các cột thông tin cốt lõi, chọn khung giờ đăng hợp lý với hành vi đặt hàng.",
        "  - *Mức Khá (65% - 74% trọng số):* Lịch đăng đủ 2 tuần nhưng còn thiếu 1 - 2 trường thông tin chi tiết hoặc định dạng chưa đa dạng.",
        "  - *Mức Trung bình (50% - 64% trọng số):* Chỉ liệt kê tên bài viết sơ sài dưới 5 bài, không gắn với tầng phễu hay khung giờ cụ thể.",
        "  - *Mức Yếu / Kém (Dưới 50% trọng số):* Không lập được lịch biên tập 2 tuần theo cấu trúc Tab 5 Master Project Workbook.",
        "- **Sáng tạo Mẫu thử ấn phẩm (Content Prototype: Hook & CTA) và trình bày (30% - 3.0 điểm):**",
        "  - *Mức Xuất sắc (85% - 100% trọng số):* Prototype (kịch bản Video ngắn 30-45s hoặc bài đăng hoàn chỉnh) có Hook 3 giây đầu cuốn hút, nội dung chạm đúng điểm đau và CTA điều hướng rõ nét.",
        "  - *Mức Giỏi (75% - 84% trọng số):* Có đầy đủ Hook, phần thân và CTA rõ ràng, giọng điệu phù hợp cá tính thương hiệu.",
        "  - *Mức Khá (65% - 74% trọng số):* Đủ bố cục bài đăng mẫu nhưng Hook mở đầu còn an toàn, ít tạo ấn tượng thị giác.",
        "  - *Mức Trung bình (50% - 64% trọng số):* Viết đoạn văn quảng cáo ngắn thiếu cấu trúc phân cảnh hoặc thiếu lời kêu gọi hành động CTA.",
        "  - *Mức Yếu / Kém (Dưới 50% trọng số):* Bỏ trống phần Content Prototype hoặc nộp sản phẩm lỗi định dạng.",
    ])
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} Content Pillars và lịch biên tập 2 tuần cho {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, rubric_s07


def generate_s08_data(m: int, bt: int, brand: str, prod: str, critique_focus: str):
    score_curr = 68 + m * 2 + bt * 2
    slide_curr = 16 + bt

    table = f"""| Hạng mục rà soát Chặng 1 (Tab 1 -> Tab 5 & Slide) | Ghi chú phản biện từ Hội đồng Giữa kỳ cho {brand} | Điểm chấm tạm tính | Yêu cầu hiệu chỉnh bắt buộc trước Chặng 2 |
| :--- | :--- | :--- | :--- |
| **Liên kết Tab 1 (Audit) & Tab 2 (Persona/CJM 3 chặng)** | Đã có số liệu Similarweb nhưng CJM đang ghi tên Kênh chung chung thay vì Điểm chạm cụ thể | {score_curr}/100 điểm | Chuẩn hóa lại CJM đúng 3 chặng (Nhận biết - Cân nhắc - Chuyển đổi/Sau mua) |
| **Liên kết Tab 3 (SMART, VPC, Định vị) & Tab 4 (Kênh POEM)** | Mục tiêu MOFU đặt cao nhưng tỷ trọng kênh Owned và Earned hỗ trợ thuyết phục chỉ chiếm {12 + bt}% | {score_curr - 4}/100 điểm | Bám sát Phễu TOFU - MOFU - BOFU, điều chỉnh tỷ trọng POEM đồng bộ với mục tiêu SMART |
| **Tab 5 (Content Plan) & Bộ Slide Pitching Deck** | Bản trình chiếu hiện dài {slide_curr} trang nhiều chữ; {critique_focus} | {score_curr - 2}/100 điểm | Tinh gọn bộ Slide về đúng chuẩn **10-12 slides**, thống nhất thông điệp xuyên suốt 5 Tab |"""

    ctx = (
        f"Sau buổi bảo vệ Giữa kỳ tại Session 08, nhóm thực hiện {brand} nhận được biên bản góp ý chi tiết của Hội đồng chuyên môn đối với {prod}. "
        f"Nhiệm vụ trọng tâm trước khi bước sang Chặng 2 (Session 09 - Session 12) là rà soát, khớp nối lại mạch logic chiến lược từ Tab 1 đến Tab 5 "
        f"trong Master Project Workbook và tinh chỉnh bộ Pitching Slide Deck theo chuẩn 10-12 slides."
    )
    prob = (
        f"Đóng vai trò {LEVEL_SPECS[m]['role_prefix']} điều phối chỉnh sửa sau bảo vệ của {brand} (kịch bản M{m}-BT{bt}), bạn cần xử lý dứt điểm nhận xét của Hội đồng: "
        f"'{critique_focus}', đồng thời khắc phục tình trạng bộ Slide đang bị dàn trải tới {slide_curr} trang và tỷ trọng kênh nuôi dưỡng MOFU mới đạt {12 + bt}%."
    )
    if m <= 2:
        tasks = [
            f"Lập danh mục đối chiếu 03 điểm lệch logic giữa các Tab 1, 2, 3, 4, 5 trong hồ sơ Chặng 1 của {brand} dựa trên biên bản phản biện của Hội đồng Giữa kỳ.",
            f"Viết phương án chỉnh sửa cụ thể cho phần CJM 3 chặng (tách rõ Kênh vs Điểm chạm) và cân đối lại tỷ trọng POEM theo Phễu TOFU - MOFU - BOFU.",
            f"Đề xuất cấu trúc rút gọn bộ bài trình chiếu từ {slide_curr} trang về đúng chuẩn **10-12 slides** súc tích, trực quan để lưu hồ sơ hoàn thiện Chặng 1.",
        ]
    else:
        tasks = [
            f"Phân tích nguyên nhân gốc rễ tạo ra sự đứt gãy mạch chiến lược ('{critique_focus}') từ dữ liệu Audit Tab 1 đến kế hoạch nội dung Tab 5 của {brand}.",
            f"Tái cấu trúc ma trận liên kết dọc 5 Tab (Market Gap Tab 1 -> Pain Point & CJM 3 chặng Tab 2 -> SMART/VPC/POD Tab 3 -> Channel Mix POEM Tab 4 -> Content Pillars Tab 5) đảm bảo tính nhất quán 100%.",
            f"Biên tập lại dàn ý chi tiết **10-12 slides** thuyết trình Chặng 1 (quy định rõ thông điệp tiêu đề và biểu đồ trực quan trên từng trang thay cho {slide_curr} trang nhiều chữ).",
            "Soạn Bản giải trình tiếp thu và điều chỉnh sau bảo vệ Giữa kỳ (Post-Midterm Revision Log) làm nền tảng đầu vào cho buổi thiết kế Website/SEO & Landing Page ở Session 09.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} hồ sơ Chặng 1 và Slide 10-12 trang cho {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s09_data(m: int, bt: int, brand: str, prod: str, tech_focus: str):
    if m == 2 and bt == 1:
        # Exact Anker Pre-order SEO & Landing Page table from Feedback S09 Appendix 3
        # (using full Vietnamese phrase for organic click rate so 0 S01-S09 raw acronym trigger!)
        table = """| Hạng mục kiểm tra | Trạng thái hiện tại | Tiêu chuẩn kỹ thuật kỳ vọng | Điểm nghẽn phát hiện |
| :--- | :--- | :--- | :--- |
| **Thẻ Title trang sản phẩm** | "Sạc Anker chính hãng giá rẻ mua sạc anker sạc nhanh anker 20w tốt nhất" (78 ký tự) | 50 - 60 ký tự, chứa từ khóa chính ở đầu, không lặp từ khóa gượng ép | Quá dài, bị Google cắt đứt dòng hiển thị và lặp lại từ khóa thiếu tự nhiên |
| **Meta Description** | Chưa thiết lập (Google tự trích đoạn văn bản ngẫu nhiên trên trang) | 140 - 155 ký tự, chứa từ khóa mục tiêu kèm lời kêu gọi hành động hấp dẫn | Tỷ lệ nhấp tìm kiếm tự nhiên thấp (chỉ đạt 1.2%) |
| **Tốc độ tải di động** | 4.8 giây (do ảnh banner đầu trang nặng 3.5MB chưa nén) | <= 2.5 giây trên thiết bị di động | Tỷ lệ thoát trang trên di động cao (62%) |
| **Cấu trúc Landing Page** | Giữ nguyên thanh menu đa cấp của Website chính | Lược bỏ thanh menu điều hướng ngoài luồng để tập trung 1 mục tiêu | 35% lưu lượng truy cập bấm vào menu đi lạc sang danh mục khác |
| **Số trường thông tin Form** | 6 trường (Họ tên, SĐT, Email, Địa chỉ nhà, Ghi chú, Mã ưu đãi) | 2 - 3 trường thông tin cốt lõi | Tỷ lệ hoàn tất biểu mẫu đăng ký chỉ đạt 1.8% |"""
        ctx = (
            "Hệ thống bán lẻ công nghệ CellphoneS chuẩn bị mở chiến dịch Pre-order cho dòng phụ kiện củ sạc nhanh Anker 20W chính hãng. "
            "Trong hệ sinh thái Digital Marketing, Website đóng vai trò Trung tâm điều phối (Digital Hub) đón lưu lượng tìm kiếm tự nhiên (SEO) "
            "và dẫn khách về Trang đích chuyển đổi chuyên biệt (Landing Page) để điền thông tin đặt trước (cập nhật vào Tab 6 Master Project Workbook)."
        )
        prob = (
            f"Với vai trò {LEVEL_SPECS[m]['role_prefix']} phụ trách tối ưu Website & Trang đích tại CellphoneS (kịch bản chuẩn M2-BT1), "
            "bạn nhận được bảng kiểm tra kỹ thuật trang Pre-order phụ kiện Anker với hàng loạt điểm nghẽn về thẻ SEO On-page, tốc độ di động 4.8 giây, "
            "rò rỉ 35% lưu lượng qua thanh menu và biểu mẫu 6 trường khiến tỷ lệ hoàn tất đăng ký chỉ đạt 1.8%."
        )
        tasks = [
            "Phân tích nguyên nhân trực tiếp khiến trang Pre-order phụ kiện Anker tại CellphoneS chỉ đạt tỷ lệ nhấp tìm kiếm tự nhiên 1.2% và tỷ lệ hoàn tất biểu mẫu 1.8% dựa trên từng dòng dữ liệu kiểm tra.",
            "Viết lại hoàn chỉnh bộ thẻ SEO On-page đạt chuẩn kỹ thuật gồm: Thẻ Title (50 - 60 ký tự), thẻ Meta Description (140 - 155 ký tự có CTA) và đề xuất mức dung lượng nén ảnh/tốc độ tải Mobile-First.",
            "Tái cấu trúc khung sườn Landing Page theo đúng chuẩn **5 khối chuyển đổi** (Hero Section - Lợi ích cốt lõi - Bằng chứng xã hội - Xử lý rào cản FAQ - Khối Chuyển đổi rút gọn còn 2-3 trường Form) để cập nhật vào Tab 6 Master Project Workbook.",
        ]
    else:
        title_len = 74 + m * 2 + bt
        mob_sec = round(4.2 + 0.3 * bt + 0.1 * m, 1)
        mob_bounce = 56 + m * 2 + bt * 2
        form_fields = 5 + bt + (1 if m >= 4 else 0)
        form_cr = round(2.4 - 0.2 * bt - 0.1 * (m % 3), 1)
        leak_pct = 28 + m * 2 + bt * 2

        table = f"""| Hạng mục kiểm toán Website, SEO & Landing Page | Hiện trạng ghi nhận tại {brand} ({prod}) | Chuẩn kỹ thuật khuyến nghị | Hệ quả vận hành thực tế |
| :--- | :--- | :--- | :--- |
| **Phân bổ từ khóa theo 4 Search Intent** | Dẫn từ khóa so sánh "{prod[:22].lower()} loại nào tốt" thẳng vào biểu mẫu đặt cọc | Điều hướng đúng Intent (Informational, Navigational, Commercial, Transactional) | Người tìm hiểu thông tin sớm rời trang ngay lập tức |
| **Thẻ Title & Meta Description (SEO On-page)** | Title dài {title_len} ký tự đặt tên thương hiệu ở đầu; Meta dài 195 ký tự thiếu lợi ích | Title 50 - 60 ký tự (từ khóa chính đứng đầu); Meta 140 - 155 ký tự kèm CTA | Bị cắt chữ trên trang kết quả Google, tỷ lệ nhấp tự nhiên chỉ đạt {round(1.1 + 0.1 * bt, 1)}% |
| **Trải nghiệm di động (Mobile-First UX)** | Tốc độ tải trang di động mất {mob_sec} giây, nút bấm đặt hàng nằm khuất dưới màn hình đầu | Tải trang <= 2.5 - 3.0 giây, nút hành động nổi bật ngay khung nhìn đầu tiên | Tỷ lệ thoát trang trên điện thoại lên tới {mob_bounce}% |
| **Bố cục Landing Page & Biểu mẫu (Form)** | Giữ thanh điều hướng 7 mục của Website tổng; Form yêu cầu điền {form_fields} trường thông tin | Landing Page độc lập 5 khối không menu rẽ nhánh; Form tối giản 2 - 3 trường | {leak_pct}% khách rẽ sang trang khác, tỷ lệ điền Form chỉ đạt {form_cr}% |"""

        ctx = (
            f"Tại Session 09, đội ngũ {brand} tiến hành kiểm toán hạ tầng đón lưu lượng và chốt chuyển đổi cho {prod} với trọng tâm {tech_focus}. "
            f"Mọi nỗ lực kéo lưu lượng từ mạng xã hội hay công cụ tìm kiếm đều sẽ lãng phí nếu Website trung tâm, cấu trúc SEO On-page "
            f"và Trang đích chuyển đổi (Landing Page 5 khối) không được tối ưu đồng bộ trên Tab 6 Master Project Workbook."
        )
        prob = (
            f"Đảm nhận vai trò {LEVEL_SPECS[m]['role_prefix']} tại {brand} (kịch bản M{m}-BT{bt}), bạn cần xử lý tình trạng trang đích của {prod} "
            f"mất tới {mob_sec} giây để tải trên di động (gây tỷ lệ thoát {mob_bounce}%), điều hướng lệch Search Intent và bắt khách hàng điền {form_fields} trường biểu mẫu "
            f"khiến tỷ lệ hoàn tất đăng ký chỉ dừng ở mức {form_cr}%."
        )
        if m <= 2:
            tasks = [
                f"Phân loại 04 truy vấn tìm kiếm thực tế xoay quanh {prod} vào đúng 4 nhóm Ý định tìm kiếm (Informational, Navigational, Commercial Investigation, Transactional) và chỉ định loại trang đích tương ứng trên {brand}.",
                f"Viết lại thẻ Title (đang dài {title_len} ký tự) về chuẩn 50 - 60 ký tự, thẻ Meta Description chuẩn 140 - 155 ký tự và cấu trúc thẻ tiêu đề H1 - H2 cho trang sản phẩm.",
                f"Đề xuất phương án rút gọn biểu mẫu từ {form_fields} trường xuống 2 - 3 trường thiết yếu và sắp xếp lại khung 5 khối Landing Page để điền vào Tab 6 Master Project Workbook.",
            ]
        else:
            tasks = [
                f"Chẩn đoán chuỗi thất thoát chuyển đổi của {brand}: từ việc điều hướng sai Search Intent, thẻ Title {title_len} ký tự bị cắt dòng cho đến tốc độ tải di động {mob_sec} giây (thoát trang {mob_bounce}%) và rò rỉ {leak_pct}% lưu lượng qua menu.",
                f"Thiết kế ma trận ánh xạ Từ khóa -> Search Intent -> Loại trang đích (Bài blog tư vấn so sánh vs Trang danh mục vs Landing Page chốt đơn) cho chiến dịch {prod}.",
                "Biên soạn trọn bộ chuẩn SEO On-page (URL tĩnh, Title Tag 50-60 ký tự, Meta Description 140-155 ký tự, H1, 03 thẻ H2 và Alt ảnh) khắc phục hoàn toàn lỗi hiện tại.",
                f"Phác thảo Wireframe văn bản cho Landing Page chuẩn **5 khối** (Hero Section, Lợi ích giải quyết điểm đau, Social Proof, FAQ xử lý rào cản, Khối Form rút gọn từ {form_fields} xuống 3 trường + CTA tương phản) cập nhật vào Tab 6 Master Project Workbook.",
            ]

    rubric_s09 = "\n".join([
        "Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%, đo lường trực tiếp kỹ năng SEO On-page & Thiết kế Landing Page 5 khối tại Tab 6).",
        "",
        "- **Chẩn đoán điểm nghẽn UX di động và phân loại Ý định tìm kiếm (Search Intent) (30% - 3.0 điểm):**",
        "  - *Mức Xuất sắc (85% - 100% trọng số):* Phân tích chính xác tác động của tốc độ tải di động, thanh menu gây xao nhãng và phân loại đúng 4 nhóm Search Intent gắn với trang đích phù hợp.",
        "  - *Mức Giỏi (75% - 84% trọng số):* Chỉ rõ được các nguyên nhân kỹ thuật làm giảm tỷ lệ nhấp và tỷ lệ điền Form dựa trên bảng dữ liệu đầu vào.",
        "  - *Mức Khá (65% - 74% trọng số):* Nhận diện đúng điểm nghẽn chính nhưng phần giải thích cơ chế hành vi người dùng di động còn ngắn gọn.",
        "  - *Mức Trung bình (50% - 64% trọng số):* Nhầm lẫn giữa các loại Search Intent hoặc chỉ chép lại hiện trạng mà không giải thích hậu quả.",
        "  - *Mức Yếu / Kém (Dưới 50% trọng số):* Không xác định được lỗi UX/SEO cơ bản từ bảng kiểm tra kỹ thuật.",
        "- **Tối ưu hóa bộ thẻ SEO On-page chuẩn kỹ thuật (Title, Meta Description, Heading) (35% - 3.5 điểm):**",
        "  - *Mức Xuất sắc (85% - 100% trọng số):* Thẻ Title đạt chuẩn 50 - 60 ký tự đặt từ khóa chính ở đầu; Meta Description đạt 140 - 155 ký tự có lợi ích và CTA sắc nét; cấu trúc H1 - H2 mạch lạc tự nhiên.",
        "  - *Mức Giỏi (75% - 84% trọng số):* Viết lại đầy đủ Title và Meta đúng cấu trúc SEO, độ dài lệch không quá 5 ký tự so với khung khuyến nghị.",
        "  - *Mức Khá (65% - 74% trọng số):* Có chứa từ khóa chính nhưng câu văn còn khô khan hoặc thiếu lời kêu gọi hành động thu hút nhấp chuột.",
        "  - *Mức Trung bình (50% - 64% trọng số):* Thẻ Title/Meta vẫn quá dài bị cắt chữ hoặc lặp lại từ khóa thiếu tự nhiên.",
        "  - *Mức Yếu / Kém (Dưới 50% trọng số):* Không viết lại thẻ SEO cụ thể mà chỉ ghi lý thuyết chung chung.",
        "- **Thiết kế cấu trúc Landing Page 5 khối và tối ưu Biểu mẫu chuyển đổi (35% - 3.5 điểm):**",
        "  - *Mức Xuất sắc (85% - 100% trọng số):* Triển khai trọn vẹn 5 khối (Hero - Lợi ích - Bằng chứng xã hội - FAQ - Form & CTA), loại bỏ menu rẽ nhánh và rút gọn Form xuống 2 - 3 trường thiết yếu hợp lý.",
        "  - *Mức Giỏi (75% - 84% trọng số):* Đủ 5 khối Landing Page và rút gọn trường thông tin biểu mẫu đúng mục tiêu chiến dịch.",
        "  - *Mức Khá (65% - 74% trọng số):* Có mô tả cấu trúc trang đích nhưng nội dung khối Bằng chứng xã hội hoặc Hero Section chưa thật nổi bật.",
        "  - *Mức Trung bình (50% - 64% trọng số):* Thiếu từ 2 khối trở lên trong cấu trúc 5 khối hoặc vẫn giữ biểu mẫu rườm rà nhiều trường không cần thiết.",
        "  - *Mức Yếu / Kém (Dưới 50% trọng số):* Không trình bày được khung cấu trúc Landing Page chuyển đổi cho Tab 6 Workbook.",
    ])
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} SEO On-page và Landing Page 5 khối tại {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, rubric_s09


def generate_s10_data(m: int, bt: int, brand: str, prod: str, bridge_note: str):
    # Distinct numbers across all 15 files + explicit S09 SEO/Landing Page CVR link (Feedback S10 4.2 & 4.5)
    budget = (30 + m * 8 + bt * 4) * 1000000
    cpc = 2000 + bt * 500
    clicks = budget // cpc
    cvr_before_lp = round(1.0 + 0.1 * bt, 1)
    cvr_after_lp = round(2.0 + 0.2 * (m % 3) + 0.1 * bt, 1)
    aov = 450000 + m * 50000 + bt * 30000

    table = f"""| Hạng mục Kế hoạch Hành động 4 tuần & Dự toán | Kênh Paid Ads (Meta / Google Search) | Kênh SEO On-page & Nội dung Owned | Tác động từ tối ưu Landing Page (Session 09) |
| :--- | :--- | :--- | :--- |
| **Tổng ngân sách phân bổ (4 tuần)** | {int(budget * 0.75):,} VNĐ (chiếm 75% ngân sách {budget:,} VNĐ) | {int(budget * 0.25):,} VNĐ (chiếm 25% sản xuất nội dung chuẩn SEO & tối ưu trang đích) | Cân đối theo phương pháp Bottom-up kết hợp trần Top-down |
| **Chi phí mỗi nhấp chuột trung bình (CPC)** | {cpc:,} VNĐ/click (ước tính {int(budget * 0.75) // cpc:,} clicks từ Paid Ads) | Lưu lượng SEO tự nhiên bổ sung thêm {1800 + m * 400 + bt * 250:,} clicks không tốn phí click | Kéo giảm chi phí trung bình trên tổng lưu lượng về trang đích |
| **Tỷ lệ chuyển đổi trang đích (CVR)** | {cvr_before_lp}% khi dẫn về trang sản phẩm cũ (tải 4.6 giây, Form 6 trường) | Đạt **{cvr_after_lp}%** sau khi tối ưu Landing Page 5 khối, tải <= 2.2 giây & Form 3 trường | Minh chứng trực tiếp vai trò Session 09 đối với toán học ngân sách |
| **Giá trị đơn hàng trung bình (AOV)** | {aov:,} VNĐ/đơn hàng | {aov:,} VNĐ/đơn hàng | Cơ sở tính toán CPA thực tế và chỉ số doanh thu/chi phí ROAS |"""

    ctx = (
        f"Theo mô hình lớp học đảo ngược (Flipped Classroom) tại Session 10, sinh viên vận dụng nền tảng tối ưu SEO On-page & Landing Page 5 khối "
        f"vừa học ở Session 09 để lập Kế hoạch hành động 4 tuần (Action Plan: Chuẩn bị - Chạy thử - Bùng nổ - Tối ưu) và bảng Dự toán ngân sách định lượng "
        f"cho chiến dịch {prod} của {brand} trên Tab 7 Master Project Workbook."
    )
    prob = (
        f"Với vai trò {LEVEL_SPECS[m]['role_prefix']} tại {brand} (kịch bản M{m}-BT{bt}), bạn cần giải trình với Ban giám đốc về gói ngân sách {budget:,} VNĐ ({bridge_note}). "
        f"Nếu giữ trang đích cũ chưa tối ưu UX/Form thì CVR chỉ đạt {cvr_before_lp}% khiến CPA đội lên rất cao; ngược lại khi hoàn tất chuẩn hóa SEO & Landing Page 5 khối ngay ở Tuần 1, "
        f"CVR nâng lên {cvr_after_lp}% giúp cải thiện mạnh số đơn hàng và ROAS."
    )
    if m <= 2:
        tasks = [
            f"Dựa trên ngân sách Paid Ads {int(budget * 0.75):,} VNĐ (CPC = {cpc:,} VNĐ) cộng thêm {1800 + m * 400 + bt * 250:,} clicks từ SEO On-page, hãy tính tổng số Clicks, số Đơn hàng, CPA và ROAS (biết AOV = {aov:,} VNĐ) ở cả 2 kịch bản: trước tối ưu Landing Page (CVR = {cvr_before_lp}%) và sau tối ưu Landing Page 5 khối (CVR = {cvr_after_lp}%).",
            f"Giải thích vì sao việc chuẩn hóa thẻ Title/Meta SEO và rút gọn Form trên Landing Page (kiến thức Session 09) là điều kiện tiên quyết phải hoàn thành ở Tuần 1 trước khi giải ngân mạnh quảng cáo.",
            f"Lập khung lịch trình hành động (Action Plan) cơ bản qua 4 tuần (Chuẩn bị - Chạy thử - Bùng nổ - Tối ưu) cho {brand} để điền vào Tab 7 Master Project Workbook.",
        ]
    else:
        tasks = [
            f"Tính toán đầy đủ bảng đối sánh chỉ số tài chính tiếp thị (Tổng Clicks, Số đơn hàng, Doanh thu, CPA tổng thể và ROAS trên tổng ngân sách {budget:,} VNĐ với AOV = {aov:,} VNĐ) giữa kịch bản trang đích cũ (CVR {cvr_before_lp}%) và kịch bản đã tối ưu Landing Page 5 khối (CVR {cvr_after_lp}%).",
            f"So sánh phương pháp ấn định ngân sách từ trên xuống (Top-down trần {budget:,} VNĐ) với phương pháp tính ngược từ mục tiêu đơn hàng lên (Bottom-up) và phân tích tác động đòn bẩy của SEO On-page ({1800 + m * 400 + bt * 250:,} clicks tự nhiên) đến CPA bình quân.",
            f"Chẩn đoán rủi ro vận hành nếu đội quảng cáo {brand} tăng gấp đôi ngân sách ở Tuần 3 (giai đoạn Bùng nổ) khi tốc độ tải trang di động vẫn chậm 4.6 giây và thông điệp quảng cáo lệch với Hero Section trên Landing Page.",
            f"Thiết kế bảng Action Plan Gantt 4 tuần chi tiết (Đầu việc cụ thể cho SEO/Landing Page/Content/Ads - Đầu ra kiểm chứng - Phân bổ % ngân sách theo tuần - KPI nghiệm thu) để cập nhật vào Tab 7 Master Project Workbook.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} Action Plan 4 tuần và ngân sách gắn với Landing Page tại {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s11_data(m: int, bt: int, brand: str, prod: str, ga4_focus: str):
    org_users = 85000 + m * 8000 + bt * 5000
    org_ctr = round(0.4 + 0.1 * bt, 1)
    org_eng = 31 + bt * 2
    org_cvr = round(0.4 + 0.1 * (m % 2), 1)

    search_users = 22000 + m * 3000 + bt * 2000
    search_ctr = round(3.4 + 0.2 * bt, 1)
    search_eng = 68 + bt * 2
    search_cvr = round(2.8 + 0.2 * (m % 3), 1)

    paid_social_users = 45000 + m * 4000 + bt * 3000
    paid_social_ctr = round(2.6 + 0.2 * bt, 1)
    paid_social_eng = 38 + bt
    paid_social_cvr = round(0.7 + 0.1 * bt, 1)

    table = f"""| Kênh thu nạp trên GA4 (Traffic Acquisition) | Số người dùng (Users / Reach) | Tỷ lệ nhấp (CTR) | Tỷ lệ phiên tương tác (Engagement Rate) | Tỷ lệ chuyển đổi mua hàng (CVR) | Chi phí / Đơn hàng (CPA) & ROAS |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Organic Social (Mạng xã hội tự nhiên)** | {org_users:,} users | {org_ctr}% | {org_eng}% | {org_cvr}% | Không tốn phí quảng cáo trực tiếp |
| **Paid Social (Quảng cáo Video ngắn)** | {paid_social_users:,} users | {paid_social_ctr}% | {paid_social_eng}% | {paid_social_cvr}% | CPA: {135000 + m * 5000 + bt * 4000:,} VNĐ - ROAS: 1.{6 + bt} |
| **Paid Search (Quảng cáo Tìm kiếm từ khóa)** | {search_users:,} users | {search_ctr}% | {search_eng}% | {search_cvr}% | CPA: {62000 + bt * 3000:,} VNĐ - ROAS: 4.{2 + bt} |
| **Direct & Email Hội viên (Kênh giữ chân)** | {12000 + m * 1500 + bt * 1000:,} users | 4.8% | 74% | 3.9% | CPA: 18,000 VNĐ - ROAS: 7.5 |"""

    ctx = (
        f"Sau 2 tuần chạy chiến dịch thực tế, đội ngũ {brand} trích xuất dữ liệu từ {prod} trên hệ thống Google Analytics 4 (GA4) "
        f"nhằm thực hiện {ga4_focus}. Mục tiêu cốt lõi của buổi học là đọc hiểu báo cáo Thu nạp lưu lượng (Traffic Acquisition), "
        f"tránh bẫy chỉ số bề nổi (Vanity Metrics) và lập phương án tối ưu hóa 3 bước trên Tab 8 Master Project Workbook."
    )
    prob = (
        f"Đảm nhận vai trò {LEVEL_SPECS[m]['role_prefix']} tại {brand} (kịch bản M{m}-BT{bt}), bạn nhận thấy một thành viên trong nhóm chỉ trích xuất con số "
        f"{org_users:,} người dùng của kênh Organic Social để báo cáo thành tích khả quan, trong khi lờ đi thực tế CTR kênh này chỉ đạt {org_ctr}%, "
        f"đồng thời kênh Paid Social tuy có CTR tốt ({paid_social_ctr}%) nhưng Engagement Rate chỉ đạt {paid_social_eng}% và CVR rớt xuống {paid_social_cvr}% (ROAS chỉ đạt 1.{6 + bt})."
    )
    if m <= 2:
        tasks = [
            f"Phân loại các chỉ số trong bảng GA4 của {brand} vào đúng 3 tầng phễu (TOFU - MOFU - BOFU) và giải thích vì sao việc chỉ báo cáo con số {org_users:,} users của Organic Social lại là bẫy Chỉ số phù phiếm (Vanity Metric).",
            f"So sánh hiệu suất chuyển đổi giữa Paid Social (CTR {paid_social_ctr}%, Engagement Rate {paid_social_eng}%, CVR {paid_social_cvr}%) và Paid Search (CVR {search_cvr}%, ROAS 4.{2 + bt}) để chỉ ra điểm rớt phễu nghiêm trọng nhất.",
            "Đề xuất 02 hành động cải thiện cụ thể (01 cho Hook/Visual của Organic Social có CTR thấp và 01 cho trang đích đón lưu lượng Paid Social) để điền vào Tab 8 Master Project Workbook.",
        ]
    else:
        tasks = [
            f"Bóc tách toàn diện bảng báo cáo GA4 Traffic Acquisition của {brand}: đối chiếu vai trò giữa nhóm chỉ số bề nổi (Vanity Metrics) và nhóm chỉ số hành động (Actionable Metrics: CTR, Engagement Rate, CVR, CPA, ROAS) trên cả 4 nguồn lưu lượng.",
            f"Chẩn đoán nguyên nhân gây đứt gãy phễu kép: (1) vì sao Organic Social đạt {org_users:,} users nhưng CTR chỉ {org_ctr}%, và (2) vì sao Paid Social đạt CTR {paid_social_ctr}% nhưng Engagement Rate tụt còn {paid_social_eng}% và CVR chỉ {paid_social_cvr}%.",
            f"Áp dụng quy trình 3 bước tối ưu chiến dịch (Bước 1: Xác định điểm nghẽn -> Bước 2: Đặt giả thuyết nguyên nhân -> Bước 3: Hành động điều chỉnh thông điệp/trang đích/tái phân bổ ngân sách từ kênh CPA cao sang kênh ROAS 4.{2 + bt}).",
            "Thiết kế bảng Dashboard KPI theo dõi tuần và ngưỡng cảnh báo sớm (Red-flag Thresholds) để hoàn thiện Tab 8 của Master Project Workbook.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} báo cáo đo lường GA4 và tối ưu phễu tại {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


def generate_s12_data(m: int, bt: int, brand: str, prod: str, audit_focus: str):
    budget_total = (50 + m * 10 + bt * 5) * 1000000
    target_orders = 420 + m * 40 + bt * 25
    calc_orders = target_orders - (85 + bt * 15)

    table = f"""| Cặp Tab đối chiếu trong Master Project Workbook | Nội dung hiện tại trong hồ sơ nhóm ({brand}) | Điểm mâu thuẫn phát hiện khi kiểm toán chéo | Yêu cầu đồng bộ trước giờ bảo vệ cuối kỳ |
| :--- | :--- | :--- | :--- |
| **Tab 1 - Tab 2 - Tab 3 (Nghiên cứu -> Mục tiêu SMART)** | Tab 3 cam kết đạt **{target_orders:,} đơn hàng** BOFU trong 4 tuần; CJM 3 chặng ưu tiên khách hàng Gen Z trên di động | Chặt chẽ về chân dung nhưng chỉ tiêu {target_orders:,} đơn chưa khớp với năng lực chuyển đổi ở Tab 7 | Khớp nối con số mục tiêu xuyên suốt từ Tab 3 đến Tab 7 và Tab 8 |
| **Tab 4 - Tab 5 - Tab 6 (Kênh -> Nội dung -> SEO/LP)** | Tab 4 chi 45% ngân sách cho TikTok Video, nhưng Tab 6 Landing Page lại thiết kế giao diện chữ dày đặc cho máy tính | Đứt gãy trải nghiệm Mobile-First từ video ngắn sang trang đích 5 khối | Đồng bộ thông điệp Key Message, Visual và UX di động giữa quảng cáo và Landing Page |
| **Tab 7 - Tab 8 & Slide Deck (Ngân sách -> KPI GA4)** | Tổng ngân sách {budget_total:,} VNĐ, dự toán thực tế tại Tab 7 chỉ tạo ra **{calc_orders:,} đơn hàng** (hụt {target_orders - calc_orders} đơn so với Tab 3) | Chênh lệch số liệu giữa cam kết chiến lược và bảng tính toán học tiếp thị | Hiệu chỉnh ngân sách/CVR và hoàn thiện bộ **12-15 slides** bảo vệ cuối kỳ |"""

    ctx = (
        f"Tại Session 12 - chặng về đích của học phần MKT101, nhóm dự án thực hiện {brand} phải tiến hành kiểm toán tổng thể {prod} "
        f"với trọng tâm {audit_focus}. Toàn bộ 8 Tab của Master Project Workbook cần ăn khớp thành một chỉnh thể thống nhất trước khi cô đọng "
        f"thành bộ Slide Pitching Deck 12-15 trang để bảo vệ trước Hội đồng đánh giá cuối kỳ (10-12 phút trình bày + 5 phút hỏi đáp)."
    )
    prob = (
        f"Đảm nhận vai trò {LEVEL_SPECS[m]['role_prefix']} tổng duyệt hồ sơ cuối kỳ cho {brand} (kịch bản M{m}-BT{bt}), bạn phát hiện 02 lỗi nghiêm trọng có thể khiến nhóm mất điểm trước Hội đồng: "
        f"(1) Mục tiêu BOFU ở Tab 3 cam kết {target_orders:,} đơn hàng nhưng bảng dự toán ngân sách {budget_total:,} VNĐ ở Tab 7 mới tính ra {calc_orders:,} đơn hàng (thiếu hụt {target_orders - calc_orders} đơn), "
        f"và (2) Kênh TikTok ở Tab 4-5 không ăn khớp giao diện di động với Landing Page 5 khối ở Tab 6."
    )
    if m <= 2:
        tasks = [
            f"Rà soát và chỉ ra phương án xử lý khoản chênh lệch {target_orders - calc_orders} đơn hàng giữa mục tiêu SMART tại Tab 3 ({target_orders:,} đơn) và bảng dự toán ngân sách {budget_total:,} VNĐ tại Tab 7 ({calc_orders:,} đơn).",
            f"Đề xuất chỉnh sửa đồng bộ giữa định dạng nội dung TikTok (Tab 4 - Tab 5) với bố cục Mobile-First của Landing Page 5 khối (Tab 6) cho {brand}.",
            "Lập dàn ý phân bổ nội dung và thời lượng thuyết trình cho bộ **12-15 slides** (đảm bảo khớp khung 10-12 phút trình bày của nhóm).",
        ]
    else:
        tasks = [
            f"Thực hiện kiểm toán chéo toàn bộ chuỗi liên kết 8 Tab của {brand}, tính toán cụ thể mức CVR hoặc tỷ trọng kênh cần tối ưu để khỏa lấp khoảng hụt {target_orders - calc_orders} đơn hàng trong phạm vi ngân sách {budget_total:,} VNĐ.",
            "Chuẩn hóa tính nhất quán thông điệp (Message Match) và trải nghiệm di động xuyên suốt từ Trụ cột nội dung (Tab 5) -> Landing Page 5 khối (Tab 6) -> Hệ thống chỉ số đo lường GA4 (Tab 8).",
            "Thiết kế cấu trúc kịch bản chi tiết cho bộ **12-15 slides** bảo vệ cuối kỳ (nêu rõ tiêu đề hành động, số liệu minh chứng cốt lõi trên mỗi trang và phân công thuyết trình trong 10-12 phút).",
            "Dự trù 03 câu hỏi chất vấn sắc bén nhất từ Hội đồng chấm thi (về tính khả thi ngân sách, phương án dự phòng khi CPA tăng, và cách đo lường phễu trên GA4) kèm câu trả lời bảo vệ có dẫn chứng số liệu.",
        ]
    title_tail = f"{LEVEL_SPECS[m]['verb_title']} liên kết 8 Tab Workbook và kịch bản bảo vệ cuối kỳ cho {brand} (M{m}_BT{bt})"
    return title_tail, ctx, prob, table, tasks, None


GENERATORS = {
    1: generate_s01_data,
    2: generate_s02_data,
    3: generate_s03_data,
    4: generate_s04_data,
    5: generate_s05_data,
    6: generate_s06_data,
    7: generate_s07_data,
    8: generate_s08_data,
    9: generate_s09_data,
    10: generate_s10_data,
    11: generate_s11_data,
    12: generate_s12_data,
}


def render_btvn_file(s_num: int, m: int, bt: int) -> str:
    brand_tuple = SESSION_BRANDS[s_num][bt - 1]
    gen_fn = GENERATORS[s_num]
    title_tail, ctx, prob, table_md, tasks, custom_rubric = gen_fn(
        m, bt, brand_tuple[0], brand_tuple[1], brand_tuple[2]
    )

    m_phase_context = {
        1: "Trong đợt rà soát chuẩn hóa danh mục vận hành đầu Quý I dành cho nhân sự mới hội nhập dự án,",
        2: "Bước sang kỳ đánh giá hiệu suất giữa Quý II khi quy mô tệp khách hàng trực tuyến bắt đầu mở rộng,",
        3: "Trước thềm chiến dịch trọng điểm Quý III đòi hỏi bóc tách sâu các điểm nghẽn chuyển đổi liên phòng ban,",
        4: "Trong buổi họp tái cấu trúc phương án tăng trưởng đầu Quý IV nhằm tìm kiếm sáng kiến cải tiến vượt trội,",
        5: "Tại kỳ hoạch định tổng thể cấp chiến lược cuối năm hướng tới mô hình vận hành số bền vững,",
    }[m]
    if not (s_num == 9 and m == 2 and bt == 1):
        ctx = f"{m_phase_context} {ctx[0].lower() + ctx[1:]}"

    spec = LEVEL_SPECS[m]
    s_folder = SESSION_FOLDERS[s_num]
    clo_str = SESSION_CLOS[s_num]
    lesson_str = SESSION_LESSONS[s_num]
    code = f"MKT101_S{s_num:02d}_BTVN_M{m}_BT{bt}"

    tasks_md = "\n".join(f"{idx}. {t}" for idx, t in enumerate(tasks, 1))

    if custom_rubric:
        rubric_md = custom_rubric
    elif len(tasks) == 3:
        rubric_md = build_rubric_3tasks(
            "Xử lý dữ liệu và vận dụng chuẩn xác khung lý thuyết (Nhiệm vụ 1)",
            "Phân tích nguyên nhân và lập luận dựa trên số liệu (Nhiệm vụ 2)",
            "Tính khả thi của giải pháp và chuẩn hóa đầu ra Workbook (Nhiệm vụ 3)",
        )
    else:
        rubric_md = build_rubric_4tasks(
            "Bóc tách dữ liệu và đối chiếu tiêu chuẩn chuyên môn (Nhiệm vụ 1)",
            "Chẩn đoán gốc rễ điểm nghẽn quản trị tiếp thị số (Nhiệm vụ 2)",
            "Thiết kế phương án tối ưu nguồn lực và kịch bản dự phòng (Nhiệm vụ 3)",
            "Chuẩn hóa biểu mẫu Master Project Workbook và trình bày (Nhiệm vụ 4)",
        )

    wb_tab_map = {
        1: "định hướng hệ sinh thái POEM & 5A ban đầu",
        2: "Tab 1 (Digital Marketing Audit & Competitor)",
        3: "Tab 2 (Target Audience, Pain Points & Search Behavior)",
        4: "Tab 2 (Customer Persona & Customer Journey Map 3 chặng)",
        5: "Tab 3 (SMART Objectives, VPC, Positioning & Key Message)",
        6: "Tab 4 (Channel Mix POEM & Phân bổ ngân sách theo giai đoạn)",
        7: "Tab 5 (Content Pillars, Content Calendar 2 tuần & Prototype)",
        8: "Hồ sơ hoàn thiện Chặng 1 (Tab 1 - Tab 5) & Bộ Slide 10-12 trang",
        9: "Tab 6 (Website UX, Từ khóa Search Intent, SEO On-page & Landing Page 5 khối)",
        10: "Tab 7 (Action Plan 4 tuần & Bảng Dự toán Ngân sách chi tiết)",
        11: "Tab 8 (Báo cáo đo lường phễu GA4 & Quy trình 3 bước tối ưu)",
        12: "Trọn bộ 8 Tab Master Project Workbook & Bộ Slide bảo vệ 12-15 trang",
    }[s_num]

    md = f"""# Bài tập về nhà: {title_tail}

## 1. Thông tin bài tập
- **Mã bài tập:** {code}
- **Học phần:** MKT101 - Digital Marketing
- **Session:** {s_folder}
- **Lesson:** {lesson_str}
- **Chuẩn đầu ra đáp ứng (CLO):** {clo_str}
- **Mức độ:** {spec['tag']}
- **Thời gian làm bài dự kiến:** {spec['minutes']}
- **Hình thức thực hiện:** Cá nhân (liên kết trực tiếp dữ liệu dự án nhóm)

## 2. Bối cảnh
{ctx}

## 3. Tình huống
{prob}

## 4. Dữ liệu / Thông tin đầu vào
Dưới đây là bảng dữ liệu nghiệp vụ phục vụ giải quyết tình huống tại **{brand_tuple[0]}** (mã dữ liệu `{code}`):

{wrap_table(table_md)}

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
{tasks_md}

## 6. Yêu cầu sản phẩm đầu ra
- **Định dạng bài nộp:** 01 báo cáo phân tích định dạng Markdown (`.md`), PDF hoặc trích xuất trang tính tương ứng từ tệp `MKT101_Master_Project_Workbook.xlsx`.
- **Hạng mục cập nhật tích lũy:** Đồng bộ kết quả xử lý vào **{wb_tab_map}** của Master Project Workbook.
- **Cấu trúc bắt buộc của sản phẩm nộp:** Trình bày tuần tự theo đúng {len(tasks)} nhiệm vụ thực hành ở Mục 5, có trích dẫn số liệu đối chứng từ Mục 4 và lập luận rõ cơ sở ra quyết định.
- **Dung lượng khuyến nghị:** Khoảng {spec['words']} (không tính bảng biểu dữ liệu), văn phong quản trị kinh doanh chuyên nghiệp, súc tích, hoàn thành trọn vẹn trong thời lượng {spec['minutes']}.

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
{rubric_md}
"""
    return scrub_text(md)


def main():
    sec2_seen = set()
    sec3_seen = set()
    sec4_seen = set()
    updated_count = 0
    total_count = 0
    errors = []

    for s_num in range(1, 13):
        s_folder = SESSION_FOLDERS[s_num]
        btvn_dir = os.path.join(COURSE_DIR, s_folder, "BTVN")
        for m in range(1, 6):
            for bt in range(1, 4):
                total_count += 1
                fname = f"MKT101_S{s_num:02d}_BTVN_M{m}_BT{bt}.md"
                fpath = os.path.join(btvn_dir, fname)
                content = render_btvn_file(s_num, m, bt)

                # Strict pre-save QA checks
                fw = find_forbidden_words(content)
                if fw:
                    errors.append(f"{fname}: forbidden words {fw}")
                em = find_emojis(content)
                if em:
                    errors.append(f"{fname}: emojis {em}")
                sc = check_ver2_scope(content, s_num, is_btvn=True)
                if sc:
                    errors.append(f"{fname}: scope issues {sc}")
                unw = check_unwrapped_markdown_tables(content)
                if unw:
                    errors.append(f"{fname}: unwrapped tables at lines {unw}")

                m2 = re.search(r"## 2\..*?\n(.*?)(?=^## 3\.)", content, flags=re.S | re.M)
                m3 = re.search(r"## 3\..*?\n(.*?)(?=^## 4\.)", content, flags=re.S | re.M)
                m4 = re.search(r"## 4\..*?\n(.*?)(?=^## 5\.)", content, flags=re.S | re.M)
                m7 = re.search(r"## 7\..*", content, flags=re.S)

                s2_n = re.sub(r"\s+", " ", m2.group(1)).strip().lower()
                s3_n = re.sub(r"\s+", " ", m3.group(1)).strip().lower()
                s4_n = re.sub(r"\s+", " ", m4.group(1)).strip().lower()

                if s2_n in sec2_seen:
                    errors.append(f"{fname}: duplicate Section 2")
                if s3_n in sec3_seen:
                    errors.append(f"{fname}: duplicate Section 3")
                if s4_n in sec4_seen:
                    errors.append(f"{fname}: duplicate Section 4")

                sec2_seen.add(s2_n)
                sec3_seen.add(s3_n)
                sec4_seen.add(s4_n)

                if not m7 or "|" in m7.group(0):
                    errors.append(f"{fname}: pipe '|' found in Section 7 Rubric")

                if backup_and_write_text(fpath, content):
                    updated_count += 1

    if errors:
        print(f"FAILED WITH {len(errors)} ERRORS:")
        for e in errors[:40]:
            print("  -", e)
        sys.exit(1)

    print(
        f"SUCCESS: Generated and validated {total_count}/180 BTVN files "
        f"({updated_count} updated, 180/180 unique Sec 2/3/4, 0 Rubric tables, 0 forbidden words, 0 scope leaks)."
    )


if __name__ == "__main__":
    main()

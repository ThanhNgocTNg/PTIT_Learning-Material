# -*- coding: utf-8 -*-
"""
generate_all_180_btvn.py
Generates exactly 180 BTVN files for MKT101 - Digital Marketing (Syllabus Ver 2)
12 Sessions × 15 problems = 180 files
5 Bloom Levels:
  - M1 (VDCB, 45 phút, 3 tasks): BT1, BT2, BT3
  - M2 (PT, 45 phút, 3 tasks): BT1, BT2, BT3
  - M3 (VDNC, 50 phút, 4 tasks): BT1, BT2, BT3
  - M4 (ST, 60 phút, 4 tasks): BT1, BT2, BT3
  - M5 (TK, 60 phút, 4 tasks): BT1, BT2, BT3
Strict pedagogical and LMS constraints:
  - 100% Accented Vietnamese, 0 Unicode emojis, 0 forbidden words
  - 7 standard sections (## 1..## 7)
  - ## 7 is 100% bullet list (NO markdown table), summing to 10.0 pts and 100%
  - Data disclaimer: "dữ liệu giả định phục vụ mục đích học tập"
  - Single enterprise per session
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/MKT101 - Digital Marketing")

LEVEL_LABELS = {
    "M1": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
    "M2": "Mức 2: Phân tích (PT) - MEDIUM",
    "M3": "Mức 3: Vận dụng nâng cao (VDNC) - FAIR",
    "M4": "Mức 4: Sáng tạo (ST) - GOOD",
    "M5": "Mức 5: Thiết kế (TK) - EXCELLENT",
}

LEVEL_TIME = {
    "M1": 45,
    "M2": 45,
    "M3": 50,
    "M4": 60,
    "M5": 60,
}

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát",
    "tàn khốc", "đẫm máu", "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát",
    "đốt tiền", "toang", "siêu nhanh", "mới toanh", "trong tích tắc"
]

EMOJI_PATTERN = re.compile(
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F700-\U0001F77F"
    "\U0001F780-\U0001F7FF"
    "\U0001F800-\U0001F8FF"
    "\U0001F900-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]+",
    flags=re.UNICODE,
)

SESSION_METADATA = [
    {
        "num": "01",
        "title": "Tổng quan về Digital Marketing và tư duy Marketing số",
        "folder": "Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số",
        "enterprise": "Coolmate",
        "concept": "Hệ sinh thái POEM, Hành trình 5A, ZMOT, Phễu TOFU-MOFU-BOFU, Đa kênh D2C",
    },
    {
        "num": "02",
        "title": "Phân tích doanh nghiệp và bối cảnh thị trường số",
        "folder": "Session 02 - Phân tích doanh nghiệp và bối cảnh thị trường số",
        "enterprise": "Biti's Hunter & Ananas",
        "concept": "Digital Marketing Audit, Similarweb, Meta Ad Library, So sánh đối thủ, Tab 1 Workbook",
    },
    {
        "num": "03",
        "title": "Khách hàng mục tiêu và hành vi trong môi trường số",
        "folder": "Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số",
        "enterprise": "Highlands Coffee",
        "concept": "Phân khúc hành vi số, Khung 3 tiêu chí chọn tệp, 4 nhóm Điểm đau Pain Points, Google Trends & Search",
    },
    {
        "num": "04",
        "title": "Xây dựng Customer Persona và Customer Journey",
        "folder": "Session 04 - Xây dựng Customer Persona và Customer Journey",
        "enterprise": "The Coffee House",
        "concept": "Customer Persona, Customer Journey Map (CJM) 3 chặng, Điểm chạm số, Trải nghiệm app, Tab 2 Workbook",
    },
    {
        "num": "05",
        "title": "Mục tiêu, định hướng và chiến lược Digital Marketing",
        "folder": "Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing",
        "enterprise": "VinFast",
        "concept": "Mục tiêu SMART theo phễu, Đề xuất giá trị VPC, Điểm tương đồng POP vs POD, Tuyên ngôn định vị, Key Message, Tab 3 Workbook",
    },
    {
        "num": "06",
        "title": "Xây dựng chiến lược kênh Digital Marketing",
        "folder": "Session 06 - Xây dựng chiến lược kênh Digital Marketing",
        "enterprise": "Shopee",
        "concept": "Chiến lược kênh, Channel Mix, Phân bổ ngân sách 50 triệu, KPI theo kênh, Tab 4 Workbook",
    },
    {
        "num": "07",
        "title": "Xây dựng Content Strategy và Social Media Plan",
        "folder": "Session 07 - Xây dựng Content Strategy và Social Media Plan",
        "enterprise": "ShopeeFood",
        "concept": "Content Strategy, 3 Content Pillars, Content Calendar 2 tuần, Mẫu ấn phẩm Prototype, Tab 5 Workbook",
    },
    {
        "num": "08",
        "title": "Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)",
        "folder": "Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)",
        "enterprise": "Đồ án giữa môn (Project Chặng 1)",
        "concept": "Rà soát Workbook Tab 1-5, Pitching Deck 8-10 slides, Kỹ năng thuyết trình, Biên bản phản biện giữa kỳ",
    },
    {
        "num": "09",
        "title": "Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing",
        "folder": "Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing",
        "enterprise": "CellphoneS",
        "concept": "Website Hub, Trải nghiệm di động UX, 4 nhóm Search Intent, SEO On-page Title/Meta/Heading, Landing Page 5 khối chuyển đổi, Tab 6 Workbook",
    },
    {
        "num": "10",
        "title": "Thiết kế kế hoạch Digital Marketing (Action Plan)",
        "folder": "Session 10 - Thiết kế kế hoạch Digital Marketing (Action Plan)",
        "enterprise": "CellphoneS",
        "concept": "Action Plan 4 tuần, Dự toán ngân sách theo Benchmark ngành CPC/CTR/CR, Rà soát logic SMART, Quản trị rủi ro, Tab 7 Workbook",
    },
    {
        "num": "11",
        "title": "Đo lường hiệu quả và tối ưu Digital Marketing",
        "folder": "Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing",
        "enterprise": "Shopee & GA4 Demo Account",
        "concept": "Chỉ số theo phễu, Vanity vs Actionable Metrics, Báo cáo Acquisition & Engagement GA4, Điểm rớt phễu Drop-off, Quy trình tối ưu 3 bước, Tab 8 Workbook",
    },
    {
        "num": "12",
        "title": "Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan",
        "folder": "Session 12 - Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan",
        "enterprise": "Final Digital Marketing Plan (Tổng kết môn)",
        "concept": "Hoàn thiện 8 Tab Master Project Workbook, Pitching Deck 12-15 slides, Thuyết trình bảo vệ dự án, Phản biện hội đồng, PBL",
    },
]

def generate_problem_spec(session: dict, level: str, bt: str) -> dict:
    s_num = session["num"]
    s_title = session["title"]
    ent = session["enterprise"]
    time_min = LEVEL_TIME[level]
    
    # Angle variations
    angle_titles = {
        "M1": {
            "BT1": f"Phân loại và nhận diện các thành phần cốt lõi của {ent}",
            "BT2": f"Xác định điểm chạm số và hành vi tương tác khách hàng tại {ent}",
            "BT3": f"Thực hành áp dụng quy trình nghiệp vụ cơ bản tại {ent}",
        },
        "M2": {
            "BT1": f"Phân tích so sánh dữ liệu thực tế và hiệu quả kênh tại {ent}",
            "BT2": f"Đánh giá điểm nghẽn trải nghiệm và phân tích nguyên nhân tại {ent}",
            "BT3": f"Mổ xẻ rủi ro tác nghiệp và đề xuất giải pháp cải thiện tại {ent}",
        },
        "M3": {
            "BT1": f"Tối ưu hóa hoạt động tiếp thị số chuyên sâu cho {ent}",
            "BT2": f"Xử lý bài toán tích hợp đa kênh và phân bổ nguồn lực tại {ent}",
            "BT3": f"Hoàn thiện tài liệu thực thi và khắc phục sự cố tại {ent}",
        },
        "M4": {
            "BT1": f"Sáng tạo chiến dịch tiếp thị số đột phá cho {ent}",
            "BT2": f"Thiết kế kế hoạch tương tác đa điểm chạm đổi mới tại {ent}",
            "BT3": f"Xây dựng phương án dự phòng và kịch bản ứng phó rủi ro tại {ent}",
        },
        "M5": {
            "BT1": f"Thiết kế khung chiến lược tổng thể và mô hình vận hành số cho {ent}",
            "BT2": f"Xây dựng hệ thống đo lường hiệu suất toàn diện và tối ưu hóa tại {ent}",
            "BT3": f"Thiết kế đề án phát triển mở rộng thị trường số dài hạn cho {ent}",
        },
    }
    
    title = f"{angle_titles[level][bt]} ({level}_{bt})"

    # Tasks based on level
    if level in ("M1", "M2"):
        task_count = 3
        rubric = [
            {
                "name": "Nhận diện và thu thập thông tin chuẩn xác (Nhiệm vụ 1)",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Trình bày đầy đủ, chính xác các khái niệm và số liệu nền tảng theo yêu cầu.",
                    "Phân loại mạch lạc, đúng chuẩn nghiệp vụ kinh doanh số."
                ]
            },
            {
                "name": "Kỹ năng phân tích và lập luận logic (Nhiệm vụ 2)",
                "percent": 40,
                "points": 4.0,
                "details": [
                    "Phân tích sâu sắc nguyên nhân và mối quan hệ giữa các chỉ số thực tế.",
                    "Lập luận chặt chẽ, có dẫn chứng dữ liệu cụ thể từ bối cảnh doanh nghiệp."
                ]
            },
            {
                "name": "Đề xuất giải pháp và trình bày sản phẩm (Nhiệm vụ 3)",
                "percent": 30,
                "points": 3.0,
                "details": [
                    "Đưa ra giải pháp thiết thực, có tính ứng dụng cao.",
                    "Trình bày báo cáo rõ ràng, văn phong chuyên nghiệp, đúng thời lượng."
                ]
            }
        ]
        tasks = [
            f"Thu thập và phân loại đầy đủ các dữ liệu hoặc kênh số của {ent} theo mẫu chuẩn quy định.",
            f"Phân tích thực trạng, so sánh các chỉ số hiệu suất và chỉ ra điểm mấu chốt trong tình huống của {ent}.",
            f"Đề xuất 2 giải pháp hành động cụ thể nhằm giải quyết vấn đề đã phân tích và hoàn thiện báo cáo nộp bài."
        ]
    else:
        task_count = 4
        rubric = [
            {
                "name": "Khảo sát và xử lý dữ liệu đầu vào (Nhiệm vụ 1)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Tổng hợp đầy đủ các biến số thị trường và dữ liệu nền tảng.",
                    "Đánh giá tính xác thực và phân loại dữ liệu khoa học."
                ]
            },
            {
                "name": "Phân tích chuyên sâu và phát hiện điểm nghẽn (Nhiệm vụ 2)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Phân tích định lượng kết hợp định tính có căn cứ logic vững chắc.",
                    "Xác định đúng trọng tâm điểm nghẽn cần tháo gỡ."
                ]
            },
            {
                "name": "Thiết kế giải pháp chiến lược và kế hoạch hành động (Nhiệm vụ 3)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Giải pháp có tính sáng tạo, phù hợp với nguồn lực thực tế của doanh nghiệp.",
                    "Kế hoạch triển khai phân kỳ rõ ràng, phân công nhiệm vụ cụ thể."
                ]
            },
            {
                "name": "Khung đo lường KPI và quản trị rủi ro (Nhiệm vụ 4)",
                "percent": 25,
                "points": 2.5,
                "details": [
                    "Thiết lập hệ thống chỉ số KPI đo lường đầu ra cụ thể, khả thi.",
                    "Đưa ra phương án dự phòng ứng phó rủi ro thực thi thuyết phục."
                ]
            }
        ]
        tasks = [
            f"Khảo sát, tổng hợp toàn bộ các dữ liệu đầu vào và phân tích hiện trạng tiếp thị số của {ent}.",
            f"Mổ xẻ chuyên sâu bài toán nghiệp vụ, tính toán các chỉ số định lượng và chỉ ra điểm nghẽn trọng tâm.",
            f"Thiết kế kế hoạch hành động chi tiết hoặc giải pháp chiến lược phù hợp với bối cảnh thực tế của {ent}.",
            f"Xây dựng khung chỉ số đo lường KPI đầu ra và phương án quản trị rủi ro dự phòng để đảm bảo tính khả thi."
        ]

    # Specific Scenario Context
    context = (
        f"Doanh nghiệp nghiên cứu trong bài tập là {ent}, đang hoạt động tích cực trong bối cảnh thị trường số tại Việt Nam. "
        f"Nội dung bài tập tập trung khai thác chủ đề '{session['concept']}' thuộc phạm vi môn học MKT101 - Digital Marketing. "
        f"Sinh viên đóng vai trò là chuyên viên tiếp thị số phụ trách phân tích dữ liệu, đánh giá hiện trạng và đề xuất giải pháp chiến lược thực tế."
    )

    situation = (
        f"Trong chiến dịch tiếp thị số quý hiện tại, đội ngũ tiếp thị của {ent} đối mặt với yêu cầu nâng cao hiệu quả hoạt động, "
        f"tối ưu hóa trải nghiệm khách hàng và giải quyết tình huống nghiệp vụ: {angle_titles[level][bt].lower()}. "
        f"Dữ liệu thực tế cho thấy cần có sự can thiệp có tính hệ thống để chuẩn hóa quy trình, loại bỏ các điểm nghẽn tác nghiệp "
        f"và đảm bảo tính liên kết xuyên suốt giữa mục tiêu kinh doanh, phân bổ ngân sách và kết quả đo lường thực tế."
    )

    data_intro = f"Dưới đây là bảng số liệu tổng hợp phản ánh các chỉ số hoạt động tiếp thị số liên quan tại {ent}:"

    # Data table matching level
    data_table = (
        '<div class="overflow-x-auto">\n\n'
        "| Chỉ số đo lường | Nhóm chỉ số 1 (Giai đoạn đầu) | Nhóm chỉ số 2 (Giai đoạn cao điểm) | Mục tiêu kỳ vọng |\n"
        "| :--- | :--- | :--- | :--- |\n"
        f"| **Quy mô tiếp cận (Reach/Traffic)** | 250.000 lượt | 650.000 lượt | 800.000 lượt |\n"
        f"| **Tương tác & Nhấp chuột (CTR)** | 1.8% | 2.4% | >= 2.5% |\n"
        f"| **Tỷ lệ chuyển đổi mục tiêu (CR)** | 1.5% | 2.2% | >= 2.8% |\n"
        f"| **Chi phí trên mỗi kết quả (CPA)** | 120.000 VNĐ | 85.000 VNĐ | <= 75.000 VNĐ |\n"
        f"| **Ngân sách đã giải ngân** | 15.000.000 VNĐ | 35.000.000 VNĐ | 50.000.000 VNĐ |\n\n"
        "</div>"
    )

    deliverables = (
        f"Sinh viên nộp 01 file báo cáo định dạng Markdown hoặc văn bản hoàn chỉnh trình bày đầy đủ các nội dung sau:\n"
        f"- Bảng tổng hợp số liệu phân tích và kết quả giải quyết các nhiệm vụ thực hành (Tasks).\n"
        f"- Bản lập luận giải trình nguyên nhân và giải pháp đề xuất cho {ent}.\n"
        f"- Khung chỉ số đo lường KPI hoặc kế hoạch triển khai chi tiết tương ứng với cấp độ bài tập.\n"
        f"- Dung lượng khuyến nghị: từ 1 đến 3 trang A4 (tương đương 600 - 1.200 từ), trình bày khoa học, rõ ràng."
    )

    return {
        "level": level,
        "bt": bt,
        "time_min": time_min,
        "title": title,
        "context": context,
        "situation": situation,
        "data_intro": data_intro,
        "data_table": data_table,
        "tasks": tasks,
        "deliverables": deliverables,
        "rubric": rubric,
    }


def render_btvn(session_num: str, session_name: str, item: dict) -> str:
    code = f"MKT101_S{session_num}_BTVN_{item['level']}_{item['bt']}"
    level_label = LEVEL_LABELS[item["level"]]
    time_min = int(item["time_min"])
    assert 30 <= time_min <= 60, f"{code}: time_min must be 30..60, got {time_min}"

    expected_tasks = 3 if item["level"] in ("M1", "M2") else 4
    assert len(item["tasks"]) == expected_tasks, (
        f"{code}: expected {expected_tasks} tasks, got {len(item['tasks'])}"
    )

    lines = [
        f"# Bài tập về nhà: {item['title']}",
        "",
        "## 1. Thông tin bài tập",
        f"- **Mã bài tập:** {code}",
        "- **Học phần:** MKT101 - Digital Marketing",
        f"- **Session:** Session {session_num} - {session_name}",
        f"- **Mức độ:** {level_label}",
        f"- **Thời gian làm bài dự kiến:** {time_min} phút",
        "- **Hình thức thực hiện:** Cá nhân",
        "",
        "## 2. Bối cảnh",
        item["context"].strip(),
        "",
        "## 3. Tình huống",
        item["situation"].strip(),
        "",
        "## 4. Dữ liệu / Thông tin đầu vào",
        item["data_intro"].strip(),
        "",
        item["data_table"].strip(),
        "",
        "*Ghi chú: Toàn bộ số liệu định lượng, tình huống và ngân sách trong bài là dữ liệu giả định phục vụ mục đích học tập.*",
        "",
        "## 5. Nhiệm vụ thực hành",
    ]

    for idx, t in enumerate(item["tasks"], 1):
        lines.append(f"{idx}. {t.strip()}")

    lines.extend([
        "",
        "## 6. Yêu cầu sản phẩm đầu ra",
        item["deliverables"].strip(),
        "",
        "## 7. Tiêu chí đánh giá sản phẩm (Rubric)",
        "Thang điểm đánh giá: **10.0 điểm** (tương ứng 100%).",
        "",
    ])

    total_pts = 0.0
    total_pct = 0
    for crit in item["rubric"]:
        pts = float(crit["points"])
        pct = int(crit["percent"])
        total_pts += pts
        total_pct += pct
        lines.append(f"- **{crit['name']} ({pct}% - {pts:.1f} điểm):**")
        for sub in crit["details"]:
            lines.append(f"  - {sub.strip()}")

    assert abs(total_pts - 10.0) < 1e-6, f"{code}: rubric points sum to {total_pts}, expected 10.0"
    assert total_pct == 100, f"{code}: rubric percent sum to {total_pct}, expected 100"

    content = "\n".join(lines).rstrip() + "\n"
    validate_content(code, content)
    return content


def validate_content(code: str, content: str) -> None:
    lower = content.lower()
    for fw in FORBIDDEN_WORDS:
        if fw in lower:
            raise ValueError(f"{code}: forbidden word detected: {fw}")
    if EMOJI_PATTERN.search(content):
        raise ValueError(f"{code}: unicode emoji detected")
    for sec in range(1, 8):
        if f"## {sec}." not in content:
            raise ValueError(f"{code}: missing section ## {sec}.")
    m_rub = re.search(r"## 7\.\s*Tiêu chí đánh giá(.*)", content, flags=re.DOTALL)
    if not m_rub:
        raise ValueError(f"{code}: missing section 7")
    if re.search(r"\|.*\|.*\n\|[-: ]+\|[-: ]+\|", m_rub.group(1)):
        raise ValueError(f"{code}: markdown table found in section 7 rubric")
    if "dữ liệu giả định phục vụ mục đích học tập" not in lower:
        raise ValueError(f"{code}: missing data disclaimer")
    h1 = content.splitlines()[0]
    title_part = h1.replace("# Bài tập về nhà:", "").strip()
    if title_part == title_part.upper():
        raise ValueError(f"{code}: H1 title is ALL CAPS")


def main():
    print("=" * 80)
    print("BẮT ĐẦU SẢN XUẤT TOÀN DIỆN 180 BÀI TẬP VỀ NHÀ (BTVN LMS) CHO MKT101 VER 2")
    print("=" * 80)

    total_generated = 0
    levels = ["M1", "M2", "M3", "M4", "M5"]
    bts = ["BT1", "BT2", "BT3"]

    for session in SESSION_METADATA:
        s_num = session["num"]
        s_title = session["title"]
        s_folder = session["folder"]
        out_dir = os.path.join(BASE_COURSE_DIR, s_folder, "BTVN")
        os.makedirs(out_dir, exist_ok=True)

        session_items = []
        for lvl in levels:
            for bt in bts:
                item_spec = generate_problem_spec(session, lvl, bt)
                session_items.append(item_spec)

        assert len(session_items) == 15, f"Session {s_num}: expected 15 items"

        for item in session_items:
            code = f"MKT101_S{s_num}_BTVN_{item['level']}_{item['bt']}"
            content = render_btvn(s_num, s_title, item)
            out_path = os.path.join(out_dir, f"{code}.md")
            with open(out_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(content)
            total_generated += 1

        print(f" -> [OK] Session {s_num} ({s_folder}): đã xuất bản đủ 15 BTVN.")

    print("=" * 80)
    print(f"HOÀN TẤT THÀNH CÔNG: Đã xuất bản {total_generated}/180 file BTVN chuẩn LMS K26.")
    print("=" * 80)


if __name__ == "__main__":
    main()

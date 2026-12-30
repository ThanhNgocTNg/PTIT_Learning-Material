# -*- coding: utf-8 -*-
"""
mkt101_qa_rules.py
Shared Single Source of Truth (SSOT) & QA Validation Helpers for MKT101 Remediation:
- Zero-Deletion safe backup & write helpers (backups/output_bak/)
- Full Academic Forbidden Words dictionary (GEMINI.md + QUY_CHUAN_TU_NGU_HOC_THUAT.md + Feedback 6.1)
- Unicode Emoji detector
- Syllabus Ver 2 Scope Leakage & Cut-Topic detector
- Responsive Markdown table wrapper (<div class="overflow-x-auto">) checker
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import shutil

BASE_DIR = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    BASE_DIR, "Học liệu đầu ra", "QTKD K26", "MKT101 - Digital Marketing"
)
BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")

SESSION_FOLDERS = {
    1: "Session 01 - Tổng quan về Digital Marketing và tư duy Marketing số",
    2: "Session 02 - Phân tích doanh nghiệp và bối cảnh thị trường số",
    3: "Session 03 - Khách hàng mục tiêu và hành vi trong môi trường số",
    4: "Session 04 - Xây dựng Customer Persona và Customer Journey",
    5: "Session 05 - Mục tiêu, định hướng và chiến lược Digital Marketing",
    6: "Session 06 - Xây dựng chiến lược kênh Digital Marketing",
    7: "Session 07 - Xây dựng Content Strategy và Social Media Plan",
    8: "Session 08 - Thi giữa môn (Đánh giá và bảo vệ chiến lược chặng 1)",
    9: "Session 09 - Các công cụ Website, Search, SEO và Landing Page trong Digital Marketing",
    10: "Session 10 - Thiết kế kế hoạch Digital Marketing (Action Plan)",
    11: "Session 11 - Đo lường hiệu quả và tối ưu Digital Marketing",
    12: "Session 12 - Hoàn thiện và Chuẩn bị bảo vệ Digital Marketing Plan",
}

SESSION_CLOS = {
    1: "CLO1 (Giải thích được các khái niệm, vai trò, kênh và hoạt động cơ bản của Digital Marketing trong bối cảnh kinh doanh số)",
    2: "CLO2 (Phân tích được khách hàng mục tiêu, hành vi số, hiện trạng Digital Marketing và các điểm chạm trong Customer Journey)",
    3: "CLO2 (Phân tích được khách hàng mục tiêu, hành vi số, hiện trạng Digital Marketing và các điểm chạm trong Customer Journey)",
    4: "CLO2 (Phân tích được khách hàng mục tiêu, hành vi số, hiện trạng Digital Marketing và các điểm chạm trong Customer Journey)",
    5: "CLO3 (Lựa chọn và vận dụng được các framework, công cụ và kiến thức Digital Marketing để xác định mục tiêu, lựa chọn kênh và xây dựng định hướng chiến lược)",
    6: "CLO3 (Lựa chọn và vận dụng được các framework, công cụ và kiến thức Digital Marketing để xác định mục tiêu, lựa chọn kênh và xây dựng định hướng chiến lược)",
    7: "CLO3 (Lựa chọn và vận dụng được các framework, công cụ và kiến thức Digital Marketing để xác định mục tiêu, lựa chọn kênh và xây dựng định hướng chiến lược)",
    8: "CLO2, CLO3, CLO5 (Phân tích hiện trạng và khách hàng; Vận dụng framework chiến lược kênh và nội dung; Đánh giá tính phù hợp của kế hoạch dựa trên dữ liệu)",
    9: "CLO1, CLO4 (Giải thích vai trò Website, Search, SEO, Landing Page và xây dựng cấu phần kế hoạch tối ưu chuyển đổi)",
    10: "CLO4 (Xây dựng được kế hoạch Digital Marketing cơ bản bao gồm mục tiêu, kênh, nội dung, hoạt động, ngân sách, KPI và tiến độ triển khai)",
    11: "CLO1, CLO5 (Giải thích hệ thống chỉ số đo lường phễu và đánh giá hiệu quả, đề xuất điều chỉnh kế hoạch dựa trên dữ liệu GA4)",
    12: "CLO4, CLO5 (Hoàn thiện kế hoạch Digital Marketing tổng thể 8 Tab và bảo vệ, đánh giá điều chỉnh quyết định dựa trên dữ liệu)",
}

STRICT_FORBIDDEN_WORDS = [
    # 2.1 Sensational / exaggerated
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "hủy diệt", "tàn phá", "nghiền nát", "thiêu rụi", "vỡ trận", "bóp nghẹt",
    "nhức nhối", "tê liệt", "thần tốc",
    # 2.2 Violent / extreme
    "chết người", "chết chóc", "chết chìm", "tự sát", "đẫm máu", "tàn khốc",
    "sống còn", "sinh tử",
    # 2.3 Slang / colloquial / informal + Feedback 6.1
    "đốt tiền", "toang", "siêu nhanh", "trong tích tắc", "mới toanh",
    "chiêu trò", "bẫy khách", "móc túi", "lùa gà", "cò mồi", "chém gió",
    "an tâm chặt chẽ", "màn khói", "ép khách", "ép mua", "cháy giáo án",
    "sếp", "hồn nhiên", "ảo tưởng", "học vẹt", "cày cuốc", "thần thánh",
    "đỉnh cao", "trắng rỗng", "có hình hài rõ ràng", "quên sạch",
    "tự huyễn hoặc", "chết lặng", "cụt lủn", "nhồi nhét", "mù quáng",
    "tâm phục khẩu phục", "bịa đặt", "lừa đảo", "mổ xẻ", "giải phẫu",
    "rơi rụng", "chắp vá", "bỏ bê", "chăm chăm", "chợ rao vặt", "xả kho",
    "bơm thêm tiền", "viển vông", "sao chép nguyên xi", "vụng về", "hóc búa",
    "rác đầu vào", "đầu vào rác", "đầu ra rác", "cãi tay đôi", "học lỏm",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF"
    "\U00002B50"
    "\U0000FE0F"
    "]+",
    flags=re.UNICODE,
)

# Topics strictly cut in Syllabus Ver 2 across the entire course
VER2_CUT_PATTERNS = [
    (r"\bkhung\s+(?:chiến\s+lược\s+)?race\b", "Khung RACE (đã bỏ ở Ver 2)"),
    (r"\bmô\s+hình\s+race\b", "Mô hình RACE (đã bỏ ở Ver 2)"),
    (r"google\s+search\s+console", "Google Search Console (đã bỏ ở Ver 2)"),
    (r"funnel\s+exploration", "GA4 Funnel Exploration (đã bỏ ở Ver 2)"),
    (r"first-click|last-click|time-decay|position-based|data-driven\s+attribution", "Attribution Modeling đa điểm (đã bỏ ở Ver 2)"),
    (r"\b(?:clv|ltv)\s*/\s*cac\b", "Tỷ số CLV/CAC (đã bỏ ở Ver 2)"),
    (r"break-even", "Break-even Point (đã bỏ ở Ver 2)"),
    (r"\bma\s+trận\s+raci\b|\bphân\s+công\s+raci\b|\braci\b", "Ma trận RACI (đã bỏ ở Ver 2)"),
    (r"\be-e-a-t\b", "Tiêu chuẩn E-E-A-T (đã bỏ ở Ver 2)"),
]


def backup_if_exists(target_path: str):
    abs_target = os.path.abspath(target_path)
    if os.path.exists(abs_target):
        rel_path = os.path.relpath(abs_target, BASE_DIR)
        bak_path = os.path.join(BACKUP_ROOT, rel_path)
        os.makedirs(os.path.dirname(bak_path), exist_ok=True)
        shutil.copy2(abs_target, bak_path)


def backup_and_write_text(target_path: str, content: str) -> bool:
    norm = content.strip() + "\n"
    abs_target = os.path.abspath(target_path)
    if os.path.exists(abs_target):
        with open(abs_target, "r", encoding="utf-8") as f:
            old = f.read()
        if old == norm:
            return False
        backup_if_exists(abs_target)
    os.makedirs(os.path.dirname(abs_target), exist_ok=True)
    with open(abs_target, "w", encoding="utf-8", newline="\n") as f:
        f.write(norm)
    return True


def find_forbidden_words(text: str) -> list:
    low = text.lower()
    hits = []
    for w in STRICT_FORBIDDEN_WORDS:
        if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low):
            hits.append(w)
    return hits


def find_emojis(text: str) -> list:
    return EMOJI_RE.findall(text)


def check_ver2_scope(text: str, s_num: int, is_btvn: bool = False) -> list:
    issues = []
    low = text.lower()
    for pat, label in VER2_CUT_PATTERNS:
        if re.search(pat, low):
            issues.append(f"Vi phạm phạm vi Ver 2: chứa '{label}'")

    # BTVN S01..S09 must NOT leak S10 budget math or S11 ad performance metrics (CTR, CPA, CPC, CPM, ROAS)
    if is_btvn and 1 <= s_num <= 9:
        for pat, label in [
            (r"\bctr\b", "CTR (thuộc S10-S11)"),
            (r"\bcpa\b", "CPA (thuộc S10-S11)"),
            (r"\bcpc\b", "CPC (thuộc S10-S11)"),
            (r"\bcpm\b", "CPM (thuộc S10-S11)"),
            (r"\broas\b", "ROAS (thuộc S10-S11)"),
            (r"ngân\s+sách\s+đã\s+giải\s+ngân", "Ngân sách giải ngân (thuộc S10)"),
            (r"\bga4\b|google\s+analytics", "GA4 (thuộc S11)"),
        ]:
            if re.search(pat, low):
                issues.append(f"Scope Leakage S{s_num:02d} BTVN: rò rỉ '{label}'")
    return issues


def check_unwrapped_markdown_tables(md_text: str) -> list:
    """
    Returns line numbers of any Markdown table separator row (| :--- |) that is NOT inside <div class="overflow-x-auto">...</div>.
    """
    # Strip fenced code blocks first so ASCII diagrams or mermaid blocks aren't mistaken
    cleaned = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), md_text, flags=re.S)
    # Mask everything inside <div class="overflow-x-auto"> ... </div>
    masked = re.sub(
        r'<div\s+class="overflow-x-auto"\s*>.*?</div>',
        lambda m: "\n" * m.group(0).count("\n"),
        cleaned,
        flags=re.S,
    )
    unwrapped_lines = []
    for line_no, line in enumerate(masked.splitlines(), start=1):
        if re.match(r"^\s*\|[\s:-]+\|", line):
            unwrapped_lines.append(line_no)
    return unwrapped_lines


def plain_word_count(md_text: str) -> int:
    no_code = re.sub(r"```.*?```", " ", md_text, flags=re.S)
    no_html = re.sub(r"<[^>]+>", " ", no_code)
    return len(no_html.split())

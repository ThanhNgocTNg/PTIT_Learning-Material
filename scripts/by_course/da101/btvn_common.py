# -*- coding: utf-8 -*-
"""
btvn_common.py
Shared writer & validator for DA101 BTVN (Session 01 - Session 07).
Enforces 100% compliance with ptit_homework_builder & verify_learning_material.py.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re

BASE_COURSE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

LEVEL_LABELS = {
    "M1": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
    "M2": "Mức 2: Phân tích (PT) - MEDIUM",
    "M3": "Mức 3: Vận dụng nâng cao (VDNC) - FAIR",
    "M4": "Mức 4: Sáng tạo (ST) - GOOD",
    "M5": "Mức 5: Thiết kế (TK) - EXCELLENT",
}

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát",
    "tàn khốc", "đẫm máu", "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát",
    "đốt tiền", "toang", "siêu nhanh", "mới toanh", "trong tích tắc",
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


def render_btvn(session_num: str, session_name: str, item: dict) -> str:
    code = f"DA101_S{session_num}_BTVN_{item['level']}_{item['bt']}"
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
        "- **Học phần:** DA101 - Data Analyst Foundation",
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
        "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*",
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


def write_session_btvn(session_folder: str, session_num: str, session_name: str, items: list) -> int:
    assert len(items) == 15, f"Session {session_num}: expected 15 items, got {len(items)}"
    out_dir = os.path.join(BASE_COURSE_DIR, session_folder, "BTVN")
    os.makedirs(out_dir, exist_ok=True)

    seen_keys = set()
    for item in items:
        key = (item["level"], item["bt"])
        assert key not in seen_keys, f"Duplicate {key} in Session {session_num}"
        seen_keys.add(key)

        code = f"DA101_S{session_num}_BTVN_{item['level']}_{item['bt']}"
        content = render_btvn(session_num, session_name, item)
        out_path = os.path.join(out_dir, f"{code}.md")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)

    print(f"[OK] Session {session_num} ({session_folder}): wrote {len(items)} BTVN files to {out_dir}")
    return len(items)

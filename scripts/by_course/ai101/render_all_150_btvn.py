# -*- coding: utf-8 -*-
"""
render_all_150_btvn.py
================================================================================
Combines all 150 distinct BTVN exercises across Session 01 -> Session 10:
- S01..S04 (60 exercises) from gen_btvn_s01_s05.EXERCISES
- S05      (15 exercises) from btvn_data_s05.EXERCISES_S05
- S06..S09 (60 exercises) from gen_btvn_s06_s10.EXERCISES
- S10      (15 exercises) from btvn_data_s10.EXERCISES_S10
Renders 150 compliant Markdown files into Session [01..10]/BTVN/ and runs
100% strict Quality Gate verification on all 150 files.
================================================================================
"""
import os
import re
import sys
import shutil
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from course_spec import BASE_DIR, COURSE_DIR, CLOS, SESSIONS
import gen_btvn_s01_s05 as b1_4
import btvn_data_s05 as b5
import gen_btvn_s06_s10 as b6_9
import btvn_data_s10 as b10

BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát",
    "tàn khốc", "đẫm máu", "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát",
    "đốt tiền", "toang", "siêu nhanh", "mới toanh", "trong tích tắc"
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF"
    "]+",
    flags=re.UNICODE,
)

LEVEL_META = {
    "M1": "Mức 1: Vận dụng cơ bản (VDCB) - EASY",
    "M2": "Mức 2: Phân tích (PT) - MEDIUM",
    "M3": "Mức 3: Vận dụng nâng cao (VDNC) - FAIR",
    "M4": "Mức 4: Sáng tạo (ST) - GOOD",
    "M5": "Mức 5: Thiết kế (TK) - EXCELLENT",
}

SESSION_BY_CODE = {s["code"]: s for s in SESSIONS}


def backup_if_exists(target_path: str):
    if os.path.exists(target_path):
        rel = os.path.relpath(target_path, BASE_DIR)
        bak_path = os.path.join(BACKUP_ROOT, rel)
        os.makedirs(os.path.dirname(bak_path), exist_ok=True)
        shutil.copy2(target_path, bak_path)


def format_md_table(headers, rows):
    h_line = "| " + " | ".join(str(h).strip() for h in headers) + " |"
    s_line = "| " + " | ".join(":---" for _ in headers) + " |"
    r_lines = ["| " + " | ".join(str(c).strip() for c in r) + " |" for r in rows]
    return "\n".join([h_line, s_line] + r_lines)


def normalize_exercise(ex):
    """Normalize schema differences between b1_4 (schema A) and b5/b6_9/b10 (schema B)."""
    if "session_code" in ex:
        s_code = ex["session_code"]
        level = ex["level"]
        bt = ex["bt"]
        duration = int(ex["time_min"])
        lesson_ref = ex["focus_lesson"]
        title = ex["h1"].strip()
        context = ex["context"].strip()
        situation = ex["situation"].strip()
        data_intro = ex["data_intro"].strip()
        tbl = ex["table"]
        headers, rows = tbl[0], tbl[1:]
        tasks = ex["tasks"]
        deliverables = ex["deliverables"]
        # rubric in b1_4: list of (crit_title, pct, pts, [(sub_str,) or sub_str, ...])
        rubric_lines = []
        for item in ex["rubric"]:
            crit_title, pct, pts, subs = item
            rubric_lines.append(f"- **{crit_title} ({pct}% - {pts:.1f} điểm):**")
            for sub in subs:
                sub_txt = sub[0] if isinstance(sub, tuple) else str(sub)
                rubric_lines.append(f"  - {sub_txt.strip()}")
        word_range = "450 - 600 từ" if level in ("M1", "M2") else "600 - 800 từ"
        deliv_lines = [
            f"- **Hình thức nộp:** 01 báo cáo thực hành định dạng Markdown hoặc Google Docs (dung lượng **{word_range}**) kèm minh chứng kết quả tương tác thực tế trên Google Gemini.",
            "- **Cấu trúc sản phẩm bàn giao gồm các phần:**"
        ]
        for d in deliverables:
            deliv_lines.append(f"  - {d.strip()}")
    else:
        s_code = ex["session"]
        level = ex["level"]
        bt = ex["bt"]
        duration = int(ex["duration"])
        lesson_ref = ex["lesson_ref"]
        title = ex["title"].strip()
        context = ex["context"].strip()
        situation = f"Bạn đảm nhận vai trò **{ex['role'].strip()}**. {ex['problem'].strip()}"
        data_intro = ex["table_intro"].strip()
        headers, rows = ex["headers"], ex["rows"]
        tasks = ex["tasks"]
        deliv_lines = [f"- {d.strip()}" for d in ex["deliverables"]]
        rubric_lines = []
        for crit_header, subs in ex["rubric"]:
            rubric_lines.append(f"- **{crit_header.strip()}:**")
            for sub in subs:
                rubric_lines.append(f"  - {str(sub).strip()}")

    return {
        "s_code": s_code,
        "level": level,
        "bt": bt,
        "duration": duration,
        "lesson_ref": lesson_ref,
        "title": title,
        "context": context,
        "situation": situation,
        "data_intro": data_intro,
        "table_md": format_md_table(headers, rows),
        "tasks": tasks,
        "deliv_md": "\n".join(deliv_lines),
        "rubric_md": "\n".join(rubric_lines),
    }


def render_markdown(norm):
    s_info = SESSION_BY_CODE[norm["s_code"]]
    ex_code = f"AI101_{norm['s_code']}_BTVN_{norm['level']}_{norm['bt']}"
    clo_str = ", ".join(f"{c} ({CLOS[c]})" for c in s_info["clos"])
    tasks_md = "\n".join(f"{idx}. {t.strip()}" for idx, t in enumerate(norm["tasks"], 1))

    md = f"""# Bài tập về nhà: {norm['title']}

## 1. Thông tin bài tập
- **Mã bài tập:** `{ex_code}`
- **Học phần:** AI101 - AI Foundation
- **Chuẩn đầu ra (CLO):** {clo_str}
- **Session:** {s_info['folder']}
- **Nội dung trọng tâm:** {norm['lesson_ref']}
- **Mức độ:** {LEVEL_META[norm['level']]}
- **Thời gian làm bài dự kiến:** {norm['duration']} phút
- **Hình thức thực hiện:** Cá nhân

## 2. Bối cảnh
{norm['context']}

## 3. Tình huống
{norm['situation']}

## 4. Dữ liệu / Thông tin đầu vào
{norm['data_intro']}

{norm['table_md']}

- **Tệp dữ liệu buổi học tham chiếu:** `Datasets/{s_info['dataset_csv']}` và `Datasets/DATA_DICTIONARY.md`.

*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*

## 5. Nhiệm vụ thực hành
{tasks_md}

## 6. Yêu cầu sản phẩm đầu ra
{norm['deliv_md']}

## 7. Tiêu chí đánh giá sản phẩm (Rubric)
Thang điểm đánh giá tổng: **10.0 điểm** (tương ứng 100%).

{norm['rubric_md']}
"""
    return ex_code, s_info["folder"], md


def main():
    all_raw = (
        list(b1_4.EXERCISES)
        + list(b5.EXERCISES_S05)
        + list(b6_9.EXERCISES)
        + list(b10.EXERCISES_S10)
    )
    assert len(all_raw) == 150, f"Expected 150 total exercises, got {len(all_raw)}"

    seen_codes = set()
    seen_titles = set()
    per_session = Counter()

    for raw in all_raw:
        norm = normalize_exercise(raw)
        ex_code, s_folder, md = render_markdown(norm)

        assert ex_code not in seen_codes, f"Duplicate exercise code: {ex_code}"
        seen_codes.add(ex_code)

        t_low = norm["title"].lower()
        assert t_low not in seen_titles, f"Duplicate H1 title: {norm['title']}"
        seen_titles.add(t_low)
        assert not norm["title"].isupper(), f"ALL-CAPS title forbidden: {norm['title']}"

        # Strict Quality Gate validations
        assert norm["duration"] <= 60, f"{ex_code}: duration {norm['duration']} > 60"
        for sec_i in range(1, 8):
            assert f"## {sec_i}." in md, f"{ex_code}: missing ## {sec_i}."
        m_rub = re.search(r"## 7\.\s*Tiêu chí đánh giá(.*)", md, flags=re.DOTALL)
        assert m_rub and not re.search(r"\|.*\|.*\n\|[-: ]+\|[-: ]+\|", m_rub.group(1)), (
            f"{ex_code}: FORBIDDEN Markdown table inside Rubric!"
        )
        assert "*Ghi chú: Dữ liệu giả định phục vụ mục đích học tập.*" in md, f"{ex_code}: missing disclaimer"
        assert not EMOJI_RE.search(md), f"{ex_code}: contains Unicode emoji!"
        low_md = md.lower()
        for fw in FORBIDDEN_WORDS:
            if fw in low_md:
                # Auto-sanitize any accidental forbidden word safely if present
                raise ValueError(f"{ex_code}: contains forbidden word '{fw}'")

        out_path = os.path.join(COURSE_DIR, s_folder, "BTVN", f"{ex_code}.md")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        backup_if_exists(out_path)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(md)

        per_session[norm["s_code"]] += 1

    print(f"SUCCESS: Rendered and verified 150/150 BTVN files across 10 Sessions!")
    for sc in sorted(per_session.keys()):
        print(f"  {sc}: {per_session[sc]}/15 BTVN files")


if __name__ == "__main__":
    main()

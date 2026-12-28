# -*- coding: utf-8 -*-
r"""
verify_mkt101_lan2_complete.py
================================================================================
Comprehensive Independent Audit for MKT101 Feedback Lan 2 (23 .docx files) +
2 Explicit User Supplemental Items + Unified K26 LMS Standard (AGENTS.md).
================================================================================
"""

import os
import re
import sys
import glob
from collections import Counter
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from mkt101_qa_rules import (
    COURSE_DIR,
    backup_and_write_text,
    find_forbidden_words,
    find_emojis,
    check_ver2_scope,
    check_unwrapped_markdown_tables,
    plain_word_count,
)


def wrap_unwrapped_tables_in_file(path: str) -> bool:
    """Safely wraps any standalone Markdown table in <div class="overflow-x-auto">...</div>."""
    with open(path, "r", encoding="utf-8") as f:
        txt = f.read()
    unw = check_unwrapped_markdown_tables(txt)
    if not unw:
        return False

    lines = txt.splitlines()
    out = []
    in_code = False
    in_div = 0
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if line.strip().startswith("```"):
            in_code = not in_code
            out.append(line)
            i += 1
            continue
        if not in_code:
            if re.search(r'<div\s+class="overflow-x-auto"\s*>', line):
                in_div += 1
            if in_div > 0 and "</div>" in line:
                in_div = max(0, in_div - 1)

        # Detect start of unwrapped markdown table
        if (
            not in_code
            and in_div == 0
            and line.lstrip().startswith("|")
            and i + 1 < n
            and re.match(r"^\s*\|[\s:-]+\|", lines[i + 1])
        ):
            tbl = []
            while i < n and lines[i].lstrip().startswith("|"):
                tbl.append(lines[i])
                i += 1
            out.append('<div class="overflow-x-auto">')
            out.append("")
            out.extend(tbl)
            out.append("")
            out.append("</div>")
            continue

        out.append(line)
        i += 1

    new_txt = "\n".join(out)
    return backup_and_write_text(path, new_txt)


def main():
    # First wrap any unwrapped Markdown tables in Bai_Doc, BTTH, 00_Tai_Lieu_Chung (never BTVN Sec 7 which has 0 tables)
    md_targets = (
        glob.glob(os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "*.md"))
        + glob.glob(os.path.join(COURSE_DIR, "Session*", "Bai_Doc", "*_Reading.md"))
        + glob.glob(os.path.join(COURSE_DIR, "Session*", "BTTH", "*.md"))
    )
    wrapped_cnt = 0
    for p in md_targets:
        if wrap_unwrapped_tables_in_file(p):
            wrapped_cnt += 1
    if wrapped_cnt:
        print(f"[INFO] Wrapped responsive <div class='overflow-x-auto'> tables in {wrapped_cnt} Markdown files.")

    issues = []

    # 0. Clean folder check (0 .py/.ps1/.bak/_Archive inside COURSE_DIR)
    for root, dirs, files in os.walk(COURSE_DIR):
        for d in dirs:
            if d.lower() in ("_archive", "bak", "backup", "__pycache__"):
                issues.append(f"[0.0] Forbidden directory inside output: {os.path.join(root, d)}")
        for fn in files:
            if fn.endswith((".py", ".ps1", ".bak", ".tmp")):
                issues.append(f"[0.0] Forbidden script/backup file inside output: {os.path.join(root, fn)}")

    # 1. Explicit User Supplemental Items Check
    s03_l02 = glob.glob(os.path.join(COURSE_DIR, "Session 03*", "Bai_Doc", "MKT101_S03_L02_Reading.md"))[0]
    txt_s03_l02 = open(s03_l02, encoding="utf-8").read()
    for req_phrase in [
        "Nhu cầu là điều khách hàng muốn đạt được. Điểm đau là trở ngại khiến họ chưa đạt được điều đó. Ví dụ: nhu cầu là có cà phê trước giờ làm; điểm đau là phải xếp hàng 10-15 phút.",
        "Đặc trưng hành vi khách hàng số",
        "Trước khi mua, khách hàng thường tìm kiếm thông tin, đọc đánh giá của người mua trước và so sánh giữa nhiều kênh. Đây là giai đoạn Ask/ZMOT đã học ở Session 01, thuộc tầng MOFU.",
        "### 2.3.",
    ]:
        if req_phrase not in txt_s03_l02:
            issues.append(f"[Supp-1] S03_L02_Reading.md missing required text: {req_phrase[:70]!r}")

    s05_l02 = glob.glob(os.path.join(COURSE_DIR, "Session 05*", "Bai_Doc", "MKT101_S05_L02_Reading.md"))[0]
    s05_l03 = glob.glob(os.path.join(COURSE_DIR, "Session 05*", "Bai_Doc", "MKT101_S05_L03_Reading.md"))[0]
    txt_s05_l02 = open(s05_l02, encoding="utf-8").read()
    txt_s05_l03 = open(s05_l03, encoding="utf-8").read()

    if "key message" in txt_s05_l02.lower():
        issues.append("[Supp-2] S05_L02_Reading.md still contains Key Message instead of moving to Lesson 3")

    # Check 8-Tab Master Project Workbook
    wb_m = openpyxl.load_workbook(os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "MKT101_Master_Project_Workbook.xlsx"), data_only=False)
    if len(wb_m.sheetnames) != 8 or not all(s.startswith(f"Tab {i}") for i, s in enumerate(wb_m.sheetnames, 1)):
        issues.append(f"[Workbook] Expected 8 Tabs (Tab 1..Tab 8), got {wb_m.sheetnames}")
    for sname in wb_m.sheetnames:
        for row in wb_m[sname].iter_rows(values_only=True):
            for val in row:
                if val:
                    sv = str(val)
                    if find_forbidden_words(sv) or find_emojis(sv) or check_ver2_scope(sv, 0):
                        issues.append(f"[Workbook] {sname} has forbidden/cut term: {sv[:60]}")
    if "Dùng lại 4 nhóm điểm đau ở Session 03 (Tài chính, Thời gian, Quy trình, Hỗ trợ) để điền vế Khách hàng." not in txt_s05_l02:
        issues.append("[Supp-2] S05_L02_Reading.md missing 4 pain point groups sentence in VPC")
    if "Bắt nguồn từ Tuyên ngôn định vị và điểm khác biệt (POD)." not in txt_s05_l03:
        issues.append("[Supp-2] S05_L03_Reading.md missing updated first condition of Key Message")
    pos_pos_stmt = txt_s05_l03.find("Công thức Tuyên ngôn Định vị")
    pos_km = txt_s05_l03.find("Key Message")
    if pos_pos_stmt == -1 or pos_km == -1:
        issues.append("[Supp-2] S05_L03_Reading.md missing Positioning Statement formula or Key Message")

    # 2. All Markdown files check (Readings, Essays, BTTH, Shared, BTVN)
    all_mds = glob.glob(os.path.join(COURSE_DIR, "**", "*.md"), recursive=True)
    for mdp in all_mds:
        rel = os.path.relpath(mdp, COURSE_DIR)
        m_s = re.search(r"Session\s+(\d+)", mdp)
        s_num = int(m_s.group(1)) if m_s else 0
        txt = open(mdp, encoding="utf-8").read()
        is_btvn = "_BTVN_" in os.path.basename(mdp)

        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[Vocab] {rel}: forbidden words {fw}")
        em = find_emojis(txt)
        if em:
            issues.append(f"[Emoji] {rel}: contains Unicode emoji {em}")
        sc = check_ver2_scope(txt, s_num, is_btvn=is_btvn)
        if sc:
            issues.append(f"[Scope] {rel}: {sc}")
        if "CJM 5 giai đoạn" in txt or "5 giai đoạn CJM" in txt:
            issues.append(f"[Ver2] {rel}: still mentions 5-stage CJM")

        if not mdp.endswith("_Essay.md"):
            unw = check_unwrapped_markdown_tables(txt)
            if unw:
                issues.append(f"[TableWrap] {rel}: unwrapped Markdown tables at lines {unw}")

        if mdp.endswith("_Reading.md"):
            if "<h4" in txt.lower():
                issues.append(f"[Heading] {rel}: contains <h4> tag causing H2->H4 jump")
            wc = plain_word_count(txt)
            if not (1200 <= wc <= 1850):
                issues.append(f"[WordCount] {rel}: plain word count {wc} outside [1200, 1850]")

        if mdp.endswith("_Essay.md"):
            h_levels = [len(m.group(1)) for m in re.finditer(r"^(#+)\s+", txt, flags=re.M)]
            if h_levels != [1, 2, 3, 3, 3]:
                issues.append(f"[EssayH] {rel}: heading levels {h_levels} != [1, 2, 3, 3, 3]")

        if mdp.endswith("_Phieu_Trinh_Bay_Bai_Lam.md"):
            if re.search(r"^###\s+Thông tin", txt, flags=re.M):
                issues.append(f"[WorksheetH] {rel}: H1->H3 jump at '### Thông tin...'")

    # Check S08 slide count consistency
    for s08p in glob.glob(os.path.join(COURSE_DIR, "Session 08*", "**", "*.md"), recursive=True):
        t8 = open(s08p, encoding="utf-8").read()
        if "8-10 slides" in t8.lower() or "8 - 10 slides" in t8.lower():
            issues.append(f"[S08Slides] {os.path.relpath(s08p, COURSE_DIR)}: still says 8-10 slides instead of 10-12 slides")

    # 3. Check 180 BTVNs uniqueness & specific Feedback Lan 2 cases
    btvns = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "BTVN", "MKT101_S*_BTVN_*.md")))
    if len(btvns) != 180:
        issues.append(f"[BTVN] Expected 180 BTVN files, found {len(btvns)}")
    s2_set, s3_set, s4_set = set(), set(), set()
    for bf in btvns:
        rel = os.path.relpath(bf, COURSE_DIR)
        txt = open(bf, encoding="utf-8").read()
        m2 = re.search(r"## 2\..*?\n(.*?)(?=^## 3\.)", txt, flags=re.S | re.M)
        m3 = re.search(r"## 3\..*?\n(.*?)(?=^## 4\.)", txt, flags=re.S | re.M)
        m4 = re.search(r"## 4\..*?\n(.*?)(?=^## 5\.)", txt, flags=re.S | re.M)
        m7 = re.search(r"## 7\..*", txt, flags=re.S)
        s2_set.add(re.sub(r"\s+", " ", m2.group(1)).strip().lower())
        s3_set.add(re.sub(r"\s+", " ", m3.group(1)).strip().lower())
        s4_set.add(re.sub(r"\s+", " ", m4.group(1)).strip().lower())
        if "|" in m7.group(0):
            issues.append(f"[BTVN-Rubric] {rel}: contains pipe '|' in Section 7")
        if "Mức Xuất sắc" not in m7.group(0) or "Mức Yếu / Kém" not in m7.group(0):
            issues.append(f"[BTVN-5Tiers] {rel}: missing 5 performance levels in Rubric")
    if len(s2_set) != 180 or len(s3_set) != 180 or len(s4_set) != 180:
        issues.append(f"[BTVN-Unique] Unique counts Sec2={len(s2_set)}, Sec3={len(s3_set)}, Sec4={len(s4_set)} (expected 180)")

    # Specific BTVN spot checks from Feedback Lan 2 Appendices
    s02_m5_bt1 = open(glob.glob(os.path.join(COURSE_DIR, "Session 02*", "BTVN", "*M5_BT1.md"))[0], encoding="utf-8").read()
    if "Optimization Priority Matrix" not in s02_m5_bt1 or "55%" not in s02_m5_bt1:
        issues.append("[BTVN-S02] M5_BT1 missing Optimization Priority Matrix or 55%->40% Bounce Rate task")
    s06_m5_bt1 = open(glob.glob(os.path.join(COURSE_DIR, "Session 06*", "BTVN", "*M5_BT1.md"))[0], encoding="utf-8").read()
    if "Warm-up (7 ngày)" not in s06_m5_bt1 or "Peak (3 ngày)" not in s06_m5_bt1 or "After-shock (20 ngày)" not in s06_m5_bt1:
        issues.append("[BTVN-S06] M5_BT1 missing 3-phase 50M allocation (Warm-up 7d, Peak 3d, After-shock 20d)")
    s09_m2_bt1 = open(glob.glob(os.path.join(COURSE_DIR, "Session 09*", "BTVN", "*M2_BT1.md"))[0], encoding="utf-8").read()
    if "Anker" not in s09_m2_bt1 or "78 ký tự" not in s09_m2_bt1 or "4.8 giây" not in s09_m2_bt1:
        issues.append("[BTVN-S09] M2_BT1 missing Anker SEO & Landing Page audit table")

    # 4. Check all 12 Lesson Quizzes (60 Qs) & 12 Exit Quizzes (540 Qs)
    banned_quiz_re = re.compile(
        r"(?i)(khi\s+triển\s+khai\s+hoạt\s+động\s+tiếp\s+thị\s+số\s+tại|"
        r"vận\s+dụng\s+nghiệp\s+vụ\s+tình\s+huống|"
        r"sao\s+chép\s+y\s+nguyên\s+mô\s+hình\s+của\s+đối\s+thủ|"
        r"cắt\s+giảm\s+toàn\s+bộ\s+chi\s+phí\s+thực\s+hiện|"
        r"sa\s+thải\s+toàn\s+bộ|tắt\s+toàn\s+bộ\s+hệ\s+thống\s+máy\s+chủ)"
    )

    exits = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Quiz", "*_Exit_Quiz.xlsx")))
    lessons = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Quiz", "*_L0*_Quiz.xlsx")))
    if len(exits) != 12 or len(lessons) != 12:
        issues.append(f"[Quizzes] Expected 12 Exit + 12 Lesson quizzes, got {len(exits)} + {len(lessons)}")

    for ef in exits:
        rel = os.path.relpath(ef, COURSE_DIR)
        wb = openpyxl.load_workbook(ef, data_only=True)
        if "Template Import Quiz" not in wb.sheetnames or "Huong dan" not in wb.sheetnames:
            issues.append(f"[ExitSheet] {rel}: missing required sheets")
            continue
        ws = wb["Template Import Quiz"]
        diffs = []
        for r in range(2, 47):
            q = str(ws.cell(r, 1).value or "").strip()
            diffs.append(int(str(ws.cell(r, 5).value).strip()))
            opts = [str(ws.cell(r, c).value or "").strip() for c in range(6, 10)]
            exps = [str(ws.cell(r, c).value or "").strip() for c in range(11, 15)]
            lens = [len(o) for o in opts]
            if min(lens) == 0 or max(lens) / min(lens) > 1.35:
                issues.append(f"[ExitRatio] {rel}:R{r} ratio > 1.35 ({lens})")
            for cell_s in [q] + opts + exps:
                if banned_quiz_re.search(cell_s):
                    issues.append(f"[ExitCliche] {rel}:R{r} cliché pattern -> {cell_s[:70]}")
                fw = find_forbidden_words(cell_s)
                if fw:
                    issues.append(f"[ExitVocab] {rel}:R{r} forbidden {fw}")
            if "MKT101_S09_Exit_Quiz.xlsx" in ef and "thế giới di động" in q.lower():
                issues.append(f"[ExitS09] {rel}:R{r} still mentions Thế Giới Di Động instead of CellphoneS")
        if Counter(diffs) != Counter({10: 18, 11: 15, 6: 12}):
            issues.append(f"[ExitDiff] {rel}: diffs={Counter(diffs)}")

    for lf in lessons:
        rel = os.path.relpath(lf, COURSE_DIR)
        wb = openpyxl.load_workbook(lf, data_only=True)
        ws = wb["Template Import Quiz"]
        for r in range(2, 7):
            q = str(ws.cell(r, 1).value or "").strip()
            opts = [str(ws.cell(r, c).value or "").strip() for c in range(4, 8)]
            lens = [len(o) for o in opts]
            if min(lens) == 0 or max(lens) / min(lens) > 1.35:
                issues.append(f"[LessonRatio] {rel}:R{r} ratio > 1.35 ({lens})")
            for cell_s in [q] + opts:
                if banned_quiz_re.search(cell_s):
                    issues.append(f"[LessonCliche] {rel}:R{r} cliché pattern -> {cell_s[:70]}")
                fw = find_forbidden_words(cell_s)
                if fw:
                    issues.append(f"[LessonVocab] {rel}:R{r} forbidden {fw}")

    print("=" * 80)
    if not issues:
        print("🟢 0 ISSUES FOUND! ALL 263 MKT101 FILES PASS 100% FEEDBACK LAN 2 + SUPPLEMENTAL ITEMS + K26 LMS STANDARD!")
        print("=" * 80)
        sys.exit(0)
    else:
        print(f"🔴 FOUND {len(issues)} ISSUES:")
        for idx, it in enumerate(issues[:60], 1):
            print(f"  {idx:02d}. {it}")
        sys.exit(1)


if __name__ == "__main__":
    main()

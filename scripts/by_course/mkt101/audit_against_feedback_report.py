# -*- coding: utf-8 -*-
"""
audit_against_feedback_report.py
================================================================================
Independent Deep Auditor verifying 100% remediation of EVERY finding in:
  d:\Tài nguyên học tập\Feedback\MKT101_NHAN_XET_TON_DONG.md (Sections 1..6)
  + d:\Tài nguyên học tập\QUY_CHUAN_TU_NGU_HOC_THUAT.md
  + d:\Tài nguyên học tập\learning_material\documents\MKT101 - Digital Marketing - Syllabus Ver 2.xlsx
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
    find_forbidden_words,
    find_emojis,
    check_ver2_scope,
    check_unwrapped_markdown_tables,
    plain_word_count,
)


def get_session_num(path_str: str) -> int:
    m = re.search(r"Session\s+(\d+)", path_str)
    return int(m.group(1)) if m else 0


def main():
    issues = []

    print("=" * 80)
    print("BẮT ĐẦU KIỂM TOÁN ĐỐI CHIẾU TOÀN DIỆN FEEDBACK MKT101 (MỤC 1 -> MỤC 6)")
    print("=" * 80)

    # ------------------------------------------------------------------
    # MỤC 1: EXIT QUIZ (12 files - 540 câu)
    # ------------------------------------------------------------------
    exit_files = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Quiz", "*_Exit_Quiz.xlsx")))
    if len(exit_files) != 12:
        issues.append(f"[1.0] Expected 12 Exit Quiz files, found {len(exit_files)}")

    banned_exit_re = re.compile(
        r"(?i)(khi\s+triển\s+khai\s+hoạt\s+động\s+tiếp\s+thị\s+số\s+tại|"
        r"tình\s+huống\s+\d+\)|"
        r"để\s+tối\s+ưu\s+hóa\s+hiệu\s+quả\s+hoạt\s+động\s+tiếp\s+thị\s+số\s+của|"
        r"lợi\s+nhuận\s+tài\s+chính\s+ngắn\s*$|"
        r"sao\s+chép\s+y\s+nguyên\s+mô\s+hình\s+của\s+đối\s+thủ|"
        r"chỉ\s+tập\s+trung\s+vào\s+phát\s+sóng\s+thông\s+điệp\s+một\s+chiều)"
    )

    for ef in exit_files:
        rel = os.path.relpath(ef, COURSE_DIR)
        s_num = get_session_num(ef)
        wb = openpyxl.load_workbook(ef, data_only=True)
        if "Template Import Quiz" not in wb.sheetnames or "Huong dan" not in wb.sheetnames:
            issues.append(f"[1.0] {rel}: missing required sheets {wb.sheetnames}")
            continue
        ws = wb["Template Import Quiz"]
        q_cnt = 0
        stem_p4 = Counter()
        diffs = []
        for r in range(2, ws.max_row + 1):
            q = ws.cell(r, 1).value
            if not q:
                continue
            q_cnt += 1
            q_s = str(q).strip()
            diff = int(str(ws.cell(r, 5).value).strip())
            diffs.append(diff)
            opts = [str(ws.cell(r, c).value or "").strip() for c in range(6, 10)]
            exps = [str(ws.cell(r, c).value or "").strip() for c in range(11, 15)]

            stem_p4[" ".join(q_s.lower().split()[:4])] += 1

            for txt_cell in [q_s] + opts + exps:
                if banned_exit_re.search(txt_cell):
                    issues.append(f"[1.1/1.2] {rel}:R{r} mechanical template or truncated text -> {txt_cell[:80]}")
                fw = find_forbidden_words(txt_cell)
                if fw:
                    issues.append(f"[6.1] {rel}:R{r} forbidden words {fw}")
                if find_emojis(txt_cell):
                    issues.append(f"[6.2] {rel}:R{r} contains emoji")
                sc = check_ver2_scope(txt_cell, s_num, is_btvn=False)
                if sc:
                    issues.append(f"[4.1/Scope] {rel}:R{r} {sc}")

            lens = [len(o) for o in opts if o]
            if len(lens) != 4 or (max(lens) / min(lens)) > 1.35:
                issues.append(f"[1.0] {rel}:R{r} option ratio > 1.35 ({lens})")

        if q_cnt != 45:
            issues.append(f"[1.0] {rel}: expected 45 questions, got {q_cnt}")
        if Counter(diffs) != Counter({10: 18, 11: 15, 6: 12}):
            issues.append(f"[1.4] {rel}: invalid Bloom difficulty counts {Counter(diffs)}")
        for pref, cnt in stem_p4.items():
            if cnt > 6:
                issues.append(f"[1.1] {rel}: stem prefix {pref!r} repeated {cnt}/45 times")

    # ------------------------------------------------------------------
    # MỤC 2: BTVN (180 files)
    # ------------------------------------------------------------------
    btvn_files = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "BTVN", "MKT101_S*_BTVN_*.md")))
    if len(btvn_files) != 180:
        issues.append(f"[2.0] Expected 180 BTVN files, found {len(btvn_files)}")

    sec2_set = set()
    sec3_set = set()
    sec4_set = set()

    for bf in btvn_files:
        rel = os.path.relpath(bf, COURSE_DIR)
        s_num = get_session_num(bf)
        txt = open(bf, encoding="utf-8").read()

        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[6.1] {rel}: forbidden words {fw}")
        if find_emojis(txt):
            issues.append(f"[6.2] {rel}: contains emoji")
        sc = check_ver2_scope(txt, s_num, is_btvn=True)
        if sc:
            issues.append(f"[2.4] {rel}: {sc}")
        unw = check_unwrapped_markdown_tables(txt)
        if unw:
            issues.append(f"[6.2] {rel}: unwrapped Markdown tables at lines {unw}")

        # CLO check
        if not re.search(r"\bCLO[1-5]\b", txt):
            issues.append(f"[2.3] {rel}: missing CLO mapping")

        # Bloom level check
        if "_M1_" in bf and "Mức 1: Vận dụng cơ bản (VDCB) - EASY" not in txt:
            issues.append(f"[2.2] {rel}: M1 Bloom mismatch")
        if "_M2_" in bf and "Mức 2: Vận dụng nâng cao (VDNC) - FAIR" not in txt:
            issues.append(f"[2.2] {rel}: M2 must be 'Mức 2: Vận dụng nâng cao (VDNC) - FAIR'")
        if "_M3_" in bf and "Mức 3: Phân tích (PT) - MEDIUM" not in txt:
            issues.append(f"[2.2] {rel}: M3 must be 'Mức 3: Phân tích (PT) - MEDIUM'")
        if "_M4_" in bf and "Mức 4: Sáng tạo (ST) - GOOD" not in txt:
            issues.append(f"[2.2] {rel}: M4 Bloom mismatch")
        if "_M5_" in bf and "Mức 5: Thiết kế (TK) - EXCELLENT" not in txt:
            issues.append(f"[2.2] {rel}: M5 Bloom mismatch")

        # Uniqueness checks across 180 files
        m2 = re.search(r"## 2\..*?\n(.*?)(?=^## 3\.)", txt, flags=re.S | re.M)
        m3 = re.search(r"## 3\..*?\n(.*?)(?=^## 4\.)", txt, flags=re.S | re.M)
        m4 = re.search(r"## 4\..*?\n(.*?)(?=^## 5\.)", txt, flags=re.S | re.M)
        m7 = re.search(r"## 7\..*", txt, flags=re.S)

        if m2:
            s2_norm = re.sub(r"\s+", " ", m2.group(1)).strip().lower()
            if s2_norm in sec2_set:
                issues.append(f"[2.1] {rel}: cloned Section 2 (Bối cảnh)")
            sec2_set.add(s2_norm)
        else:
            issues.append(f"[2.1] {rel}: missing Section 2")

        if m3:
            s3_norm = re.sub(r"\s+", " ", m3.group(1)).strip().lower()
            if s3_norm in sec3_set:
                issues.append(f"[2.1] {rel}: cloned Section 3 (Tình huống)")
            sec3_set.add(s3_norm)
        else:
            issues.append(f"[2.1] {rel}: missing Section 3")

        if m4:
            s4_norm = re.sub(r"\s+", " ", m4.group(1)).strip().lower()
            if s4_norm in sec4_set:
                issues.append(f"[2.1] {rel}: cloned Section 4 (Dữ liệu đầu vào)")
            sec4_set.add(s4_norm)
        else:
            issues.append(f"[2.1] {rel}: missing Section 4")

        if not m7 or "|" in m7.group(0):
            issues.append(f"[2.0] {rel}: Section 7 missing or contains pipe '|'")

    # ------------------------------------------------------------------
    # MỤC 3: READINGS (12) & ESSAYS (12)
    # ------------------------------------------------------------------
    readings = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Bai_Doc", "*_Reading.md")))
    essays = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Bai_Doc", "*_Essay.md")))
    if len(readings) != 12:
        issues.append(f"[3.1] Expected 12 Readings, found {len(readings)}")
    if len(essays) != 12:
        issues.append(f"[3.2] Expected 12 Essays, found {len(essays)}")

    for rf in readings:
        rel = os.path.relpath(rf, COURSE_DIR)
        s_num = get_session_num(rf)
        txt = open(rf, encoding="utf-8").read()

        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[6.1] {rel}: forbidden words {fw}")
        if find_emojis(txt):
            issues.append(f"[6.2] {rel}: contains emoji")
        sc = check_ver2_scope(txt, s_num)
        if sc:
            issues.append(f"[4.1] {rel}: {sc}")
        unw = check_unwrapped_markdown_tables(txt)
        if unw:
            issues.append(f"[3.1.8/6.2] {rel}: unwrapped Markdown tables at lines {unw}")

        # 8-part check & order Tổng kết before Lưu ý
        for h2 in ["## 1. Mục tiêu bài học", "## 2.", "## 3.", "## 4.", "## 5. Tổng kết", "## 6. Lưu ý", "## 7. Tài liệu tham khảo"]:
            if h2 not in txt:
                issues.append(f"[3.1.1/3.1.2] {rel}: missing '{h2}'")
        p5 = txt.find("## 5. Tổng kết")
        p6 = txt.find("## 6. Lưu ý")
        if p5 == -1 or p6 == -1 or p5 > p6:
            issues.append(f"[3.1.2] {rel}: '## 5. Tổng kết' must appear BEFORE '## 6. Lưu ý'")

        # KẾT NỐI BÀI HỌC check + bridging check
        m_kn = re.search(r"KẾT NỐI BÀI HỌC.*?</div>", txt, flags=re.S)
        if not m_kn:
            issues.append(f"[3.1.3] {rel}: missing KẾT NỐI BÀI HỌC box")
        elif "MKT101_S01_L01_Reading.md" not in rf:
            kn_txt = m_kn.group(0).lower()
            if not any(k in kn_txt for k in ["lesson", "session", "bài học trước", "buổi học trước", "ở bài", "ở buổi", "chặng 1"]):
                issues.append(f"[3.1.3] {rel}: KẾT NỐI BÀI HỌC lacks cross-lesson bridge")

        # Section 2: mermaid + ends with '?'
        m_sec2 = re.search(r"## 2\..*?(?=^## 3\.)", txt, flags=re.S | re.M)
        if m_sec2:
            sec2 = m_sec2.group(0)
            if "```mermaid" not in sec2:
                issues.append(f"[3.1.4] {rel}: Section 2 missing mermaid diagram")
            sec2_clean = re.sub(r"\*Ghi chú:.*?\*", "", sec2).strip()
            sec2_clean = re.sub(r"---+\s*$", "", sec2_clean).strip()
            if not sec2_clean.endswith("?"):
                issues.append(f"[3.1.4] {rel}: Section 2 does not end with '?' -> {sec2_clean[-60:]!r}")

        # Plain word count >= 1200
        wc = plain_word_count(txt)
        if not (1200 <= wc <= 1850):
            issues.append(f"[3.1.5] {rel}: plain word count {wc} outside [1200, 1850]")

        # <dfn> tags
        m_sec3 = re.search(r"## 3\..*?(?=^## 4\.)", txt, flags=re.S | re.M)
        total_dfn = len(re.findall(r"<dfn\b", txt))
        sec3_dfn = len(re.findall(r"<dfn\b", m_sec3.group(0))) if m_sec3 else 0
        if total_dfn < 6 or sec3_dfn < 4:
            issues.append(f"[3.1.6] {rel}: insufficient <dfn> tags (total={total_dfn}, sec3={sec3_dfn})")

        # APA references >= 3
        m_sec7 = re.search(r"## 7\.\s*Tài liệu tham khảo(.*)", txt, flags=re.S)
        ref_bullets = re.findall(r"^\s*-\s+.+", m_sec7.group(1), flags=re.M) if m_sec7 else []
        if len(ref_bullets) < 3:
            issues.append(f"[3.1.7] {rel}: only {len(ref_bullets)} APA references (need 3-5)")

    rote_essay_re = re.compile(r"^(?:trình bày định nghĩa|liệt kê\s+\d|nêu tên\s+\d|hãy trình bày khái niệm)", re.I)
    for ef in essays:
        rel = os.path.relpath(ef, COURSE_DIR)
        s_num = get_session_num(ef)
        txt = open(ef, encoding="utf-8").read()
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[6.1] {rel}: forbidden words {fw}")
        if find_emojis(txt):
            issues.append(f"[6.2] {rel}: contains emoji")
        sc = check_ver2_scope(txt, s_num)
        if sc:
            issues.append(f"[4.1] {rel}: {sc}")

        h_levels = [len(m.group(1)) for m in re.finditer(r"^(#+)\s+", txt, flags=re.M)]
        if h_levels != [1, 2, 3, 3, 3]:
            issues.append(f"[3.2.1] {rel}: heading hierarchy {h_levels} != [1, 2, 3, 3, 3]")

        for qm in re.finditer(r"\*\*Câu hỏi:\*\*\s*(.+)", txt):
            if rote_essay_re.search(qm.group(1).strip()):
                issues.append(f"[3.2.2] {rel}: rote question -> {qm.group(1)[:60]}")

        if txt.count("<details>") != 3 or txt.count("</details>") != 3:
            issues.append(f"[3.2.3] {rel}: answers must be collapsed in 3 <details> blocks")
        if "<div" in txt or "<span" in txt or "```" in txt:
            issues.append(f"[3.2] {rel}: contains forbidden HTML div/span or code block")

    # ------------------------------------------------------------------
    # MỤC 4: WORKBOOK, GLOSSARY, 8 BỔ TRỢ CŨ & 3 BỔ TRỢ MỚI
    # ------------------------------------------------------------------
    wb_path = os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "MKT101_Master_Project_Workbook.xlsx")
    if not os.path.exists(wb_path):
        issues.append("[4.1.1] Missing MKT101_Master_Project_Workbook.xlsx")
    else:
        wb_m = openpyxl.load_workbook(wb_path, data_only=False)
        if len(wb_m.sheetnames) != 8 or not all(s.startswith(f"Tab {i}") for i, s in enumerate(wb_m.sheetnames, 1)):
            issues.append(f"[4.1.1] Workbook sheets must be 8 Tabs (Tab 1..Tab 8), got {wb_m.sheetnames}")
        for sname in wb_m.sheetnames:
            ws_m = wb_m[sname]
            for row in ws_m.iter_rows(values_only=True):
                for val in row:
                    if val:
                        s_val = str(val)
                        fw = find_forbidden_words(s_val)
                        if fw:
                            issues.append(f"[6.1] Workbook[{sname}]: forbidden words {fw}")
                        if find_emojis(s_val):
                            issues.append(f"[6.2] Workbook[{sname}]: contains emoji")
                        sc = check_ver2_scope(s_val, 0)
                        if sc:
                            issues.append(f"[4.1.1] Workbook[{sname}]: {sc}")

    # Check 3 new required files in S03, S08, S09
    s03_sops = glob.glob(os.path.join(COURSE_DIR, "Session 03*", "BTTH", "*Google_Trends*.md"))
    s08_decks = glob.glob(os.path.join(COURSE_DIR, "Session 08*", "BTTH", "*Slide*.md")) + glob.glob(os.path.join(COURSE_DIR, "Session 08*", "BTTH", "*Deck*.md"))
    s09_checks = glob.glob(os.path.join(COURSE_DIR, "Session 09*", "BTTH", "*Checklist*.md")) + glob.glob(os.path.join(COURSE_DIR, "Session 09*", "BTTH", "*Wireframe*.md"))
    if not s03_sops:
        issues.append("[4.2.1] Missing Google Trends & Google Search SOP in Session 03/BTTH")
    if not s08_decks:
        issues.append("[4.2.2] Missing Midterm Pitching Slide Deck framework in Session 08/BTTH")
    if not s09_checks:
        issues.append("[4.2.3] Missing Website/SEO Checklist & 5-Block Wireframe in Session 09/BTTH")

    # Check all shared & BTTH supplementary .md files
    supp_mds = glob.glob(os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "*.md")) + [
        p for p in glob.glob(os.path.join(COURSE_DIR, "Session*", "BTTH", "*.md"))
        if not p.endswith("_Practical_Lab.md") and not p.endswith("_Phieu_Trinh_Bay_Bai_Lam.md")
    ]
    for sm in supp_mds:
        rel = os.path.relpath(sm, COURSE_DIR)
        s_num = get_session_num(sm)
        txt = open(sm, encoding="utf-8").read()
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[6.1] {rel}: forbidden words {fw}")
        if find_emojis(txt):
            issues.append(f"[6.2] {rel}: contains emoji")
        sc = check_ver2_scope(txt, s_num)
        if sc:
            issues.append(f"[4.1] {rel}: {sc}")
        unw = check_unwrapped_markdown_tables(txt)
        if unw:
            issues.append(f"[6.2] {rel}: unwrapped Markdown tables at lines {unw}")
        if "```mermaid\npie" in txt.lower() or re.search(r"```mermaid\s+pie\b", txt, re.I):
            issues.append(f"[4.1.6] {rel}: contains unsupported mermaid pie chart")
        if "CJM_Template" in sm and "5 giai đoạn" in txt.lower():
            issues.append(f"[4.1.4] {rel}: still mentions 5-stage CJM")
        if "Content_Calendar" in sm and "4 trụ cột" in txt.lower():
            issues.append(f"[4.1.6] {rel}: still mentions 4 Content Pillars instead of 3")
        if "Rubric_Midterm" in sm and ("25%" not in txt or "30%" not in txt):
            issues.append(f"[4.1.7] {rel}: Midterm Rubric missing 25%-25%-30%-20% weights")
        if "Rubric_Final" in sm and "15 phút thuyết trình" in txt.lower():
            issues.append(f"[4.1.10] {rel}: Final Rubric still uses old 15p+10p timing instead of 10-12p+5p")

    # ------------------------------------------------------------------
    # MỤC 5: PRACTICAL LABS (12), WORKSHEETS (12) & LESSON QUIZZES (12)
    # ------------------------------------------------------------------
    labs = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "BTTH", "*_Practical_Lab.md")))
    wks = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "BTTH", "*_Phieu_Trinh_Bay_Bai_Lam.md")))
    for lf in labs:
        rel = os.path.relpath(lf, COURSE_DIR)
        s_num = get_session_num(lf)
        txt = open(lf, encoding="utf-8").read()
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[6.1] {rel}: forbidden words {fw}")
        if find_emojis(txt):
            issues.append(f"[6.2] {rel}: contains emoji")
        sc = check_ver2_scope(txt, s_num)
        if sc:
            issues.append(f"[4.1] {rel}: {sc}")
        unw = check_unwrapped_markdown_tables(txt)
        if unw:
            issues.append(f"[6.2] {rel}: unwrapped Markdown tables at lines {unw}")

        task_hdrs = re.findall(r"^### (?:Nhiệm vụ|Task)\s+\d+:.*$", txt, flags=re.M)
        if len(task_hdrs) != 4:
            issues.append(f"[5.1.1] {rel}: expected 4 ### Nhiệm vụ headers, got {len(task_hdrs)}")
        for th in task_hdrs:
            if "phút" not in th.lower() or not any(k in th.lower() for k in ("vận dụng", "phân tích", "sáng tạo")):
                issues.append(f"[5.1.1] {rel}: task header missing Bloom level or minutes -> {th}")

    for wf in wks:
        rel = os.path.relpath(wf, COURSE_DIR)
        s_num = get_session_num(wf)
        txt = open(wf, encoding="utf-8").read()
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[6.1] {rel}: forbidden words {fw}")
        if find_emojis(txt):
            issues.append(f"[6.2] {rel}: contains emoji")
        sc = check_ver2_scope(txt, s_num)
        if sc:
            issues.append(f"[4.1] {rel}: {sc}")
        unw = check_unwrapped_markdown_tables(txt)
        if unw:
            issues.append(f"[6.2] {rel}: unwrapped Markdown tables at lines {unw}")

        if re.search(r"###\s*(?:Task|Nhiệm vụ)\s*\d+\s*&\s*\d+", txt, re.I):
            issues.append(f"[5.1.2] {rel}: still merges tasks (e.g. Task X & Y)")
        wk_tasks = re.findall(r"^### (?:Nhiệm vụ|Task)\s+\d+:.*$", txt, flags=re.M)
        if len(wk_tasks) != 4:
            issues.append(f"[5.1.2] {rel}: expected 4 distinct task sections in Worksheet, got {len(wk_tasks)}")

    l_quizzes = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Quiz", "*_L0*_Quiz.xlsx")))
    if len(l_quizzes) != 12:
        issues.append(f"[5.2] Expected 12 Lesson Quizzes, found {len(l_quizzes)}")
    absurd_re = re.compile(
        r"(?i)(phát hiện lỗi chính tả|tự động nâng cấp hạ tầng|sa thải toàn bộ|xóa bỏ toàn bộ nội dung|tắt toàn bộ hệ thống máy chủ)"
    )
    rote_lq_re = re.compile(
        r"(?i)^(?:theo philip kotler|khái niệm khoảnh khắc sự thật thứ không|theo alexander osterwalder|trong mô hình hành trình khách hàng số 5a của philip kotler,\s*giai đoạn)"
    )
    for lqf in l_quizzes:
        rel = os.path.relpath(lqf, COURSE_DIR)
        s_num = get_session_num(lqf)
        wb = openpyxl.load_workbook(lqf, data_only=True)
        ws = wb["Template Import Quiz"]
        for r in range(2, 7):
            q_s = str(ws.cell(r, 1).value or "").strip()
            opts = [str(ws.cell(r, c).value or "").strip() for c in range(4, 8)]
            if rote_lq_re.search(q_s):
                issues.append(f"[5.2.1] {rel}:R{r} rote question stem -> {q_s[:70]}")
            for cell_txt in [q_s] + opts:
                if absurd_re.search(cell_txt):
                    issues.append(f"[5.2.2] {rel}:R{r} absurd distractor -> {cell_txt[:70]}")
                fw = find_forbidden_words(cell_txt)
                if fw:
                    issues.append(f"[6.1] {rel}:R{r} forbidden words {fw}")
                if find_emojis(cell_txt):
                    issues.append(f"[6.2] {rel}:R{r} contains emoji")
                sc = check_ver2_scope(cell_txt, s_num)
                if sc:
                    issues.append(f"[4.1] {rel}:R{r} {sc}")

    print("-" * 80)
    if not issues:
        print("🟢 0 ISSUES FOUND! 100% COMPLIANT WITH MKT101_NHAN_XET_TON_DONG.md & SYLLABUS VER 2!")
        print("=" * 80)
        sys.exit(0)
    else:
        print(f"🔴 PHÁT HIỆN {len(issues)} LỖI CẦN KHẮC PHỤC:")
        for i, it in enumerate(issues[:80], 1):
            print(f"  {i:02d}. {it}")
        if len(issues) > 80:
            print(f"  ... và {len(issues) - 80} lỗi khác.")
        print("=" * 80)
        sys.exit(1)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
audit_against_feedback_report.py
================================================================================
Independent Deep Auditor verifying 100% remediation of every finding in:
  d:\Tài nguyên học tập\Feedback\AI101_NHAN_XET_TON_DONG.md
  + d:\Tài nguyên học tập\QUY_CHUAN_TU_NGU_HOC_THUAT.md
  + d:\Tài nguyên học tập\.agents\AGENTS.md
================================================================================
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import csv
import sys
import glob
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = str(REPO_ROOT)
COURSE_DIR = os.path.join(
    BASE_DIR, "Học liệu đầu ra", "QTKD K26", "AI101 - AI Foundation"
)

# Complete list of forbidden & colloquial words from QUY_CHUAN_TU_NGU_HOC_THUAT.md + Feedback 5.1 & 5.2
STRICT_FORBIDDEN_WORDS = [
    # 2.1 Sensational / exaggerated
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "hủy diệt", "tàn phá", "nghiền nát", "thiêu rụi", "vỡ trận", "bóp nghẹt",
    # 2.2 Violent / extreme
    "chết người", "chết chóc", "chết chìm", "tự sát", "đẫm máu", "tàn khốc",
    # 2.3 Slang / colloquial / non-academic
    "đốt tiền", "toang", "siêu nhanh", "trong tích tắc", "mới toanh",
    "chiêu trò", "bẫy khách", "móc túi", "lùa gà", "cò mồi", "chém gió",
    "an tâm chặt chẽ", "màn khói", "ép khách", "ép mua", "cháy giáo án",
    "sếp", "hồn nhiên", "ảo tưởng", "học vẹt", "cày cuốc", "thần thánh",
    "đỉnh cao", "trắng rỗng", "có hình hài rõ ràng", "quên sạch",
    "tự huyễn hoặc", "chết lặng", "cụt lủn", "nhồi nhét", "mù quáng",
    "tâm phục khẩu phục",
    # Extra colloquialisms flagged in feedback 5.2 & QA
    "rác đầu vào", "đầu vào rác", "đầu ra rác", "bịa đặt", "học lỏm", "cãi tay đôi",
]

ABSURD_QUIZ_DISTRACTOR_PATTERNS = [
    r"con chó", r"con mèo", r"con chim",
    r"mp3", r"loa ngoài",
    r"khóa tài khoản vĩnh viễn", r"tự động khóa tài khoản",
    r"hỏng nặng phần cứng", r"cháy phần cứng", r"nâng gấp đôi dung lượng phần cứng",
    r"quên sạch toàn bộ tiếng việt", r"chỉ đọc được chữ cái",
    r"tự ngắt vào cuối tuần", r"chỉ hoạt động giờ hành chính",
    r"mười lần liên tiếp", r"in hoa không dấu",
    r"tiếng la-tinh", r"lục bát", r"phong thủy", r"sóng 5g",
    r"xóa ổ cứng", r"sổ hộ khẩu", r"giấy khai sinh",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF"
    "]+",
    flags=re.UNICODE,
)


def find_forbidden_words(text: str) -> list:
    low = text.lower()
    hits = []
    for w in STRICT_FORBIDDEN_WORDS:
        if re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", low):
            hits.append(w)
    return hits


def get_session_num(path_str: str) -> int:
    m = re.search(r"Session\s+(\d+)", path_str)
    return int(m.group(1)) if m else 0


def check_scope_leakage(text: str, s_num: int, context_label: str, issues: list):
    low = text.lower()
    if s_num == 0:
        return
    # S01..S06 MUST NOT require Gemini Gems, Gem manager, + New Gem, or uploading Knowledge Base to Gem
    if s_num <= 6:
        for pat, name in [
            (r"gemini\s+gems?", "Gemini Gems"),
            (r"gem\s+manager", "Gem manager"),
            (r"\+\s*new\s+gem", "+ New Gem"),
            (r"trình\s+quản\s+lý\s+gem", "Trình quản lý Gem"),
            (r"knowledge\s+base", "Knowledge Base"),
        ]:
            if re.search(pat, low):
                issues.append(f"[1.1 Scope S{s_num:02d}] {context_label}: leaked '{name}'")

    # S01..S05 MUST NOT require System Instructions 4 khối or Chatbot configuration
    if s_num <= 5:
        for pat, name in [
            (r"instructions\s+4\s+khối", "Instructions 4 khối"),
            (r"system\s+instructions", "System Instructions"),
            (r"ai\s+chatbot", "AI Chatbot"),
            (r"chatbot\s+chuyên\s+biệt", "Chatbot chuyên biệt"),
        ]:
            if re.search(pat, low):
                issues.append(f"[1.1 Scope S{s_num:02d}] {context_label}: leaked '{name}'")

    # S01..S03 MUST NOT require Few-shot or Prompt Chaining
    if s_num <= 3:
        for pat, name in [
            (r"few-shot", "Few-shot"),
            (r"prompt\s+chaining", "Prompt Chaining"),
            (r"task\s+decomposition", "Task Decomposition"),
        ]:
            if re.search(pat, low):
                issues.append(f"[1.1 Scope S{s_num:02d}] {context_label}: leaked '{name}'")

    # S01 MUST NOT require RCTCO, Regex 0[0-9]{9}, COUNTIFS, AVERAGEIF
    if s_num == 1:
        for pat, name in [
            (r"\brctco\b", "RCTCO"),
            (r"regular\s+expressions?", "Regular Expressions"),
            (r"0\[0-9\]\{9\}", "Regex 0[0-9]{9}"),
            (r"\bcountifs\b", "COUNTIFS"),
            (r"\baverageifs?\b", "AVERAGEIF/S"),
        ]:
            if re.search(pat, low):
                issues.append(f"[1.1 Scope S01] {context_label}: leaked '{name}'")


def main():
    issues = []

    # ------------------------------------------------------------------
    # 1. READINGS (15 files) & ESSAYS (15 files)
    # ------------------------------------------------------------------
    readings = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Bai_Doc", "*_Reading.md")))
    essays = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Bai_Doc", "*_Essay.md")))
    if len(readings) != 15:
        issues.append(f"[6.1] Expected 15 Readings, found {len(readings)}")
    if len(essays) != 15:
        issues.append(f"[6.2] Expected 15 Essays, found {len(essays)}")

    for rf in readings:
        rel = os.path.relpath(rf, COURSE_DIR)
        s_num = get_session_num(rf)
        txt = open(rf, encoding="utf-8").read()

        # Forbidden & emoji & scope
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[5.1/5.2] {rel}: forbidden/colloquial words {fw}")
        if EMOJI_RE.search(txt):
            issues.append(f"[UI] {rel}: contains Unicode emoji")
        check_scope_leakage(txt, s_num, rel, issues)

        # 6.1a: Section 2 visual diagram + closing question '?'
        m_sec2 = re.search(r"## 2\..*?(?=^## 3\.)", txt, flags=re.S | re.M)
        if not m_sec2:
            issues.append(f"[6.1] {rel}: missing ## 2. or ## 3.")
        else:
            sec2 = m_sec2.group(0)
            if "```mermaid" not in sec2 and "<svg" not in sec2:
                issues.append(f"[6.1] {rel}: Section 2 missing visual diagram (Mermaid/SVG)")
            # Remove disclaimer line and check if last prose sentence ends with '?'
            sec2_clean = re.sub(r"\*Ghi chú:.*?\*", "", sec2).strip()
            if not sec2_clean.endswith("?"):
                issues.append(f"[6.1] {rel}: Section 2 does not end with lead-in question '?' (ends with: {sec2_clean[-60:]!r})")

        # 6.1b: Plain-text word count strictly 1200..1800
        no_code = re.sub(r"```.*?```", " ", txt, flags=re.S)
        plain = re.sub(r"<[^>]+>", " ", no_code)
        wc = len(plain.split())
        if not (1200 <= wc <= 1800):
            issues.append(f"[6.1] {rel}: plain word count {wc} outside [1200, 1800]")

        # 6.1c: <dfn> tags in Section 3
        m_sec3 = re.search(r"## 3\..*?(?=^## 4\.)", txt, flags=re.S | re.M)
        total_dfn = len(re.findall(r"<dfn\b", txt))
        sec3_dfn = len(re.findall(r"<dfn\b", m_sec3.group(0))) if m_sec3 else 0
        if total_dfn < 6 or sec3_dfn < 4:
            issues.append(f"[6.1] {rel}: insufficient <dfn> tags (total={total_dfn}, sec3={sec3_dfn})")

        # 6.1d: Order ## 5. Tổng kết BEFORE ## 6. Lưu ý
        p5 = txt.find("## 5. Tổng kết")
        p6 = txt.find("## 6. Lưu ý")
        if p5 == -1 or p6 == -1 or p5 > p6:
            issues.append(f"[6.1] {rel}: must have '## 5. Tổng kết' BEFORE '## 6. Lưu ý'")

        # 6.1e: S02_L01 KẾT NỐI BÀI HỌC must mention Session 01
        if "AI101_S02_L01_Reading.md" in rf:
            m_kn = re.search(r"KẾT NỐI BÀI HỌC.*?</div>", txt, flags=re.S)
            if not m_kn or "Session 01" not in m_kn.group(0):
                issues.append(f"[6.1] {rel}: KẾT NỐI BÀI HỌC must recap Session 01")

    for ef in essays:
        rel = os.path.relpath(ef, COURSE_DIR)
        s_num = get_session_num(ef)
        txt = open(ef, encoding="utf-8").read()
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[5.1/5.2] {rel}: forbidden words {fw}")
        check_scope_leakage(txt, s_num, rel, issues)
        # 6.2a: H1 -> H2 -> H3 (no jump)
        h_levels = [len(m.group(1)) for m in re.finditer(r"^(#+)\s+", txt, flags=re.M)]
        if not h_levels or h_levels[:2] != [1, 2] or h_levels.count(3) != 3:
            issues.append(f"[6.2] {rel}: invalid heading hierarchy {h_levels} (expected [1, 2, 3, 3, 3])")
        # 6.2b: Situational questions (no pure 'Hãy trình bày khái niệm')
        for qm in re.finditer(r"\*\*Câu hỏi:\*\*\s*(.+)", txt):
            q_str = qm.group(1).strip()
            if q_str.lower().startswith(("hãy trình bày khái niệm", "mô hình ngôn ngữ lớn (llm) tiếp nhận", "hiện tượng ảo giác thông tin (hallucination) là gì")):
                issues.append(f"[6.2] {rel}: rote question not rewritten -> {q_str[:60]}")

    # ------------------------------------------------------------------
    # 2. BTTH PRACTICAL LABS (10) & WORKSHEETS (10)
    # ------------------------------------------------------------------
    labs = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "BTTH", "*_Practical_Lab.md")))
    worksheets = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "BTTH", "*_Phieu_Trinh_Bay_Bai_Lam.md")))
    for lf in labs:
        rel = os.path.relpath(lf, COURSE_DIR)
        s_num = get_session_num(lf)
        txt = open(lf, encoding="utf-8").read()
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[5.1/5.2] {rel}: forbidden words {fw}")
        check_scope_leakage(txt, s_num, rel, issues)

        # 3.1: Exact 4 tasks (no Task 5 / Chặng 5) with level & time labels
        task_hdrs = re.findall(r"^### (?:Nhiệm vụ|Chặng)\s+\d+:.*$", txt, flags=re.M)
        if len(task_hdrs) != 4:
            issues.append(f"[3.1] {rel}: expected exact 4 tasks, got {len(task_hdrs)}: {task_hdrs}")
        for th in task_hdrs:
            if "phút" not in th.lower() or not any(k in th.lower() for k in ("vận dụng", "phân tích", "sáng tạo")):
                issues.append(f"[3.1] {rel}: task header missing cognitive level or duration -> {th}")

        # 3.2: CSV column count matches real disk CSV & not duplicated with conflicting cols
        s_dir = os.path.dirname(os.path.dirname(lf))
        for cf in glob.glob(os.path.join(s_dir, "Datasets", "*.csv")):
            cname = os.path.basename(cf)
            with open(cf, encoding="utf-8-sig") as f:
                rlist = list(csv.reader(f))
            real_rows, real_cols = len(rlist) - 1, len(rlist[0])
            # Find any `cname ... X cột` mentions
            mentions = re.findall(re.escape(cname) + r"[^\n]*?(\d+)\s*cột", txt)
            for mc in mentions:
                if int(mc) != real_cols:
                    issues.append(f"[3.2] {rel}: {cname} declared as {mc} cols, real CSV has {real_cols} cols")
            if len(mentions) > 1 and len(set(mentions)) > 1:
                issues.append(f"[3.2] {rel}: conflicting column counts for {cname}: {mentions}")

    for wf in worksheets:
        rel = os.path.relpath(wf, COURSE_DIR)
        s_num = get_session_num(wf)
        txt = open(wf, encoding="utf-8").read()
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[5.1/5.2] {rel}: forbidden words {fw}")
        check_scope_leakage(txt, s_num, rel, issues)

    # ------------------------------------------------------------------
    # 3. BTVN (150 files)
    # ------------------------------------------------------------------
    btvns = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "BTVN", "AI101_S*_BTVN_*.md")))
    if len(btvns) != 150:
        issues.append(f"[2.0] Expected 150 BTVN files, found {len(btvns)}")

    for bf in btvns:
        rel = os.path.relpath(bf, COURSE_DIR)
        s_num = get_session_num(bf)
        txt = open(bf, encoding="utf-8").read()

        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[5.1/5.2] {rel}: forbidden words {fw}")
        check_scope_leakage(txt, s_num, rel, issues)

        # 2.1: M2 must be Vận dụng nâng cao (VDNC), M3 must be Phân tích (PT)
        if "_BTVN_M2_" in bf and "Vận dụng nâng cao (VDNC)" not in txt:
            issues.append(f"[2.1] {rel}: M2 must be 'Vận dụng nâng cao (VDNC)'")
        if "_BTVN_M3_" in bf and "Phân tích (PT)" not in txt:
            issues.append(f"[2.1] {rel}: M3 must be 'Phân tích (PT)'")

        # 2.3a: Table in Section 4 wrapped in <div class="overflow-x-auto">
        m_s4 = re.search(r"## 4\..*?(?=^## 5\.)", txt, flags=re.S | re.M)
        if m_s4 and "| :---" in m_s4.group(0) and '<div class="overflow-x-auto">' not in m_s4.group(0):
            issues.append(f"[2.3] {rel}: Markdown table in Section 4 not wrapped in <div class=\"overflow-x-auto\">")

        # 2.2 & 2.3b: Section 7 Rubric checks (no IDs, no '=' answers, no un-scored bullets, no pipe tables)
        m_s7 = re.search(r"## 7\..*", txt, flags=re.S)
        if not m_s7:
            issues.append(f"[2.3] {rel}: missing Section 7")
        else:
            s7 = m_s7.group(0)
            if "|" in s7:
                issues.append(f"[2.3] {rel}: pipe '|' character inside Section 7 Rubric")
            if re.search(r"\b[A-Z]{2,4}_[A-Z0-9_]*\d+\b", s7):
                issues.append(f"[2.2] {rel}: Rubric leaks specific row ID -> {re.findall(r'[A-Z]{2,4}_[A-Z0-9_]*\d+', s7)}")
            if re.search(r"\d{1,3}(?:\.\d{3})+\s*(?:VND|VNĐ|đồng)", s7, flags=re.I):
                issues.append(f"[2.2] {rel}: Rubric leaks exact VND amount")
            for line in s7.splitlines():
                ls = line.strip()
                if ls.startswith("- ") and not ls.startswith("- **") and "điểm)" not in ls:
                    issues.append(f"[2.3] {rel}: un-scored top bullet in Rubric -> {ls[:60]}")
                if line.startswith("  - ") and "điểm)" not in line:
                    issues.append(f"[2.3] {rel}: un-scored sub-bullet in Rubric -> {ls[:60]}")

    # ------------------------------------------------------------------
    # 4. QUIZZES (25 Excel files: 15 Lesson + 10 Exit)
    # ------------------------------------------------------------------
    quizzes = sorted(glob.glob(os.path.join(COURSE_DIR, "Session*", "Quiz", "*.xlsx")))
    if len(quizzes) != 25:
        issues.append(f"[4.0] Expected 25 Quiz files, found {len(quizzes)}")

    for qf in quizzes:
        rel = os.path.relpath(qf, COURSE_DIR)
        s_num = get_session_num(qf)
        wb = openpyxl.load_workbook(qf, data_only=True)
        ws = wb["Template Import Quiz"]
        is_lesson = ws.max_column == 16

        for r in range(2, ws.max_row + 1):
            vals = [ws.cell(r, c).value for c in range(1, ws.max_column + 1)]
            if not any(vals):
                continue
            if is_lesson:
                # 4.1: Check cols 8..15 are strictly None
                extra_vals = [ws.cell(r, c).value for c in range(8, 16) if ws.cell(r, c).value is not None]
                if extra_vals:
                    issues.append(f"[4.1] {rel}:R{r} has non-empty extra columns 8..15 -> {extra_vals}")
            row_joined = " | ".join(str(v or "") for v in vals)
            fw = find_forbidden_words(row_joined)
            if fw:
                issues.append(f"[5.1/5.2] {rel}:R{r} forbidden words {fw}")
            check_scope_leakage(row_joined, s_num, f"{rel}:R{r}", issues)
            for pat in ABSURD_QUIZ_DISTRACTOR_PATTERNS:
                if re.search(pat, row_joined.lower()):
                    issues.append(f"[4.2] {rel}:R{r} suspicious absurd distractor pattern '{pat}'")

    # ------------------------------------------------------------------
    # 5. SHARED DOCS & DATASETS .MD
    # ------------------------------------------------------------------
    other_mds = glob.glob(os.path.join(COURSE_DIR, "00_Tai_Lieu_Chung", "*.md")) + glob.glob(
        os.path.join(COURSE_DIR, "Session*", "Datasets", "*.md")
    )
    for mf in sorted(other_mds):
        rel = os.path.relpath(mf, COURSE_DIR)
        txt = open(mf, encoding="utf-8").read()
        fw = find_forbidden_words(txt)
        if fw:
            issues.append(f"[5.1/5.2] {rel}: forbidden words {fw}")

    print("=" * 80)
    print(f"DEEP FEEDBACK COMPLIANCE AUDIT — AI101 ({len(readings)} Readings, {len(essays)} Essays, {len(labs)} Labs, {len(btvns)} BTVN, {len(quizzes)} Quizzes)")
    print("=" * 80)
    if not issues:
        print("0 ISSUES FOUND! 100% COMPLIANT WITH AI101_NHAN_XET_TON_DONG.md & QUY_CHUAN_TU_NGU_HOC_THUAT.md!")
    else:
        print(f"FOUND {len(issues)} ISSUES:")
        for it in issues[:80]:
            print("  -", it)
        if len(issues) > 80:
            print(f"  ... and {len(issues) - 80} more")
        sys.exit(1)


if __name__ == "__main__":
    main()

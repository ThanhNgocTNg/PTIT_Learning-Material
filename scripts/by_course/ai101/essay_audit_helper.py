import re
from audit_against_feedback_report import find_forbidden_words, check_scope_leakage, EMOJI_RE

def audit_single_essay(txt, rel, s_num):
    issues = []
    fw = find_forbidden_words(txt)
    if fw:
        issues.append(f"forbidden words: {fw}")
    if EMOJI_RE.search(txt):
        issues.append("contains Unicode emoji")
    check_scope_leakage(txt, s_num, rel, issues)

    h_levels = [len(m.group(1)) for m in re.finditer(r"^(#+)\s+", txt, flags=re.M)]
    if not h_levels or h_levels[:2] != [1, 2] or h_levels.count(3) != 3:
        issues.append(f"invalid heading hierarchy {h_levels}")

    for qm in re.finditer(r"\*\*Câu hỏi:\*\*\s*(.+)", txt):
        q_str = qm.group(1).strip()
        if q_str.lower().startswith(("hãy trình bày khái niệm", "mô hình ngôn ngữ lớn (llm) tiếp nhận", "hiện tượng ảo giác thông tin (hallucination) là gì")):
            issues.append(f"rote question: {q_str[:40]}")

    return issues

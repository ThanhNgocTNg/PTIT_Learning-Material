# -*- coding: utf-8 -*-
"""
Unified Master Runner & Deep Psychometric Auditor for ALL 10 AI101 Exit Quizzes (450 Questions)
- Imports exit_s01_s05_data_s01..s05 and exit_s06_s10_s06..s10
- Audits per-session and cross-course uniqueness (450 questions), length ratios <= 1.35,
  clean accented Vietnamese (no CJK/Hangul, no emojis, no forbidden words/patterns, no nested parens),
  per-option distinct explanations ('Đúng. Vì ...' + 3 distinct 'Sai. Vì ...'), no giveaway prefixes.
- Calls build_exit_quiz() from quiz_engine.py to output all 10 official LMS .xlsx banks.
"""
import os
import sys
import re
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from quiz_engine import (
    build_exit_quiz,
    FORBIDDEN_WORDS,
    FORBIDDEN_PATTERNS,
    EMOJI_RE,
    has_nested_paren_bug,
)
from exit_s01_s05_data_s01 import QUESTIONS_S01
from exit_s01_s05_data_s02 import QUESTIONS_S02
from exit_s01_s05_data_s03 import QUESTIONS_S03
from exit_s01_s05_data_s04 import QUESTIONS_S04
from exit_s01_s05_data_s05 import QUESTIONS_S05
from exit_s06_s10_s06 import QUESTIONS_S06
from exit_s06_s10_s07 import QUESTIONS_S07
from exit_s06_s10_s08 import QUESTIONS_S08
from exit_s06_s10_s09 import QUESTIONS_S09
from exit_s06_s10_s10 import QUESTIONS_S10

NON_VI_CHAR_RE = re.compile(r"[\u0400-\u04ff\u0900-\u097f\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af]")

BANKS = [
    ("S01", r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_Exit_Quiz.xlsx", QUESTIONS_S01, (12, 11, 11, 11), 101),
    ("S02", r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_Exit_Quiz.xlsx", QUESTIONS_S02, (11, 12, 11, 11), 202),
    ("S03", r"Session 03 - Thực hành Prompting cơ bản\Quiz\AI101_S03_Exit_Quiz.xlsx", QUESTIONS_S03, (11, 11, 12, 11), 303),
    ("S04", r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_Exit_Quiz.xlsx", QUESTIONS_S04, (11, 11, 11, 12), 404),
    ("S05", r"Session 05 - Thực hành Prompting nâng cao\Quiz\AI101_S05_Exit_Quiz.xlsx", QUESTIONS_S05, (11, 12, 11, 11), 505),
    ("S06", r"Session 06 - Tổng quan và thiết kế AI Chatbot\Quiz\AI101_S06_Exit_Quiz.xlsx", QUESTIONS_S06, (11, 11, 12, 11), 606),
    ("S07", r"Session 07 - Xây dựng AI Chatbot với Gemini Gems\Quiz\AI101_S07_Exit_Quiz.xlsx", QUESTIONS_S07, (11, 11, 11, 12), 707),
    ("S08", r"Session 08 - Thực hành xây dựng AI Chatbot cơ bản\Quiz\AI101_S08_Exit_Quiz.xlsx", QUESTIONS_S08, (12, 11, 11, 11), 808),
    ("S09", r"Session 09 - Thực hành giải quyết bài toán kinh doanh với AI Chatbot\Quiz\AI101_S09_Exit_Quiz.xlsx", QUESTIONS_S09, (11, 12, 11, 11), 909),
    ("S10", r"Session 10 - Thực hành cuối môn\Quiz\AI101_S10_Exit_Quiz.xlsx", QUESTIONS_S10, (11, 11, 12, 11), 1010),
]


def pre_audit_all(dump_details: bool = False):
    all_errors = []
    global_stems = {}
    global_opts = {}

    for s_code, rel_path, questions, counts, seed in BANKS:
        if len(questions) != 45:
            all_errors.append(f"[{s_code}] Expected 45 questions, got {len(questions)}")
            continue
        expected_diffs = [10] * 18 + [11] * 15 + [6] * 12
        for q_idx, (diff, q_text, answers, exps) in enumerate(questions, 1):
            tag = f"{s_code}.Q{q_idx:02d}"
            item_errs = []
            if diff != expected_diffs[q_idx - 1]:
                item_errs.append(f"wrong difficulty {diff} != {expected_diffs[q_idx-1]}")

            q_norm = q_text.strip().lower()
            if q_norm in global_stems:
                item_errs.append(f"duplicate stem with {global_stems[q_norm]}")
            global_stems[q_norm] = tag

            opt_sig = tuple(sorted(a.strip().lower() for a in answers))
            if opt_sig in global_opts:
                item_errs.append(f"cloned options with {global_opts[opt_sig]}")
            global_opts[opt_sig] = tag

            for field_name, txt in [("question", q_text)] + [(f"ans_{i}", a) for i, a in enumerate(answers, 1)] + [(f"exp_{i}", e) for i, e in enumerate(exps, 1)]:
                s = str(txt).strip()
                if NON_VI_CHAR_RE.search(s):
                    item_errs.append(f"{field_name}: CJK/Hangul char -> {s}")
                low = s.lower()
                for fw in FORBIDDEN_WORDS:
                    if fw in low:
                        item_errs.append(f"{field_name}: forbidden word '{fw}' -> {s}")
                if EMOJI_RE.search(s):
                    item_errs.append(f"{field_name}: emoji detected -> {s}")
                if has_nested_paren_bug(s):
                    item_errs.append(f"{field_name}: nested parens -> {s}")
                for pat in FORBIDDEN_PATTERNS:
                    if re.search(pat, s):
                        item_errs.append(f"{field_name}: forbidden pattern {pat!r} -> {s}")

            if answers[0].strip().startswith("Bắt buộc ") or answers[0].strip().startswith("Luôn luôn "):
                item_errs.append(f"ans_1 giveaway prefix -> {answers[0]}")

            lens = [len(a.strip()) for a in answers]
            mn, mx = min(lens), max(lens)
            ratio = mx / mn if mn > 0 else 999
            if ratio > 1.35:
                item_errs.append(
                    f"ratio={ratio:.3f} > 1.35 | lens={lens} (max_allowed={int(mn*1.35)}, min_needed={int(mx/1.35)+1})"
                )

            if not exps[0].strip().startswith("Đúng. Vì "):
                item_errs.append(f"exp_1 must start with 'Đúng. Vì ' -> {exps[0][:60]}")
            w_set = set()
            for wi in range(1, 4):
                we = exps[wi].strip()
                if not we.startswith("Sai. Vì "):
                    item_errs.append(f"exp_{wi+1} must start with 'Sai. Vì ' -> {we[:60]}")
                w_set.add(we.lower())
            if len(w_set) < 3:
                item_errs.append("duplicate wrong explanations")

            if item_errs:
                for ie in item_errs:
                    all_errors.append(f"{tag}: {ie}")
                if dump_details:
                    print(f"\n--- {tag} ---")
                    for ie in item_errs:
                        print(f"  ISSUE: {ie}")
                    print(f"  Q: {q_text}")
                    for ai, a in enumerate(answers, 1):
                        print(f"  A{ai} ({len(a.strip())}c): {a}")

    return all_errors


def main():
    dump_details = "--dump" in sys.argv
    audit_only = "--audit-only" in sys.argv
    errs = pre_audit_all(dump_details=dump_details)
    if errs:
        print(f"\nPRE-AUDIT FOUND {len(errs)} ISSUES ACROSS 450 QUESTIONS:")
        if not dump_details:
            for e in errs:
                print(" -", e)
        sys.exit(1)

    print("PRE-AUDIT PASSED: 0 issues across all 450 questions!")
    if audit_only:
        return

    total_pos = Counter()
    for s_code, rel_path, questions, counts, seed in BANKS:
        out_path, pos_counter = build_exit_quiz(rel_path, questions, counts=counts, seed=seed)
        total_pos.update(pos_counter)
        pos_str = ", ".join(f"Pos {k}: {pos_counter[k]} ({pos_counter[k]/45*100:.1f}%)" for k in [1, 2, 3, 4])
        print(f"[{s_code}] Built -> {out_path}")
        print(f"      Distribution: {pos_str}")

    print("\n=== TOTAL 450 EXIT QUIZ QUESTIONS POSITION SUMMARY ===")
    for k in [1, 2, 3, 4]:
        print(f"  Position {k}: {total_pos[k]}/450 ({total_pos[k]/450*100:.2f}%)")


if __name__ == "__main__":
    main()

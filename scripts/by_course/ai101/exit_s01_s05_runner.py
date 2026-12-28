# -*- coding: utf-8 -*-
"""
Master Runner & Deep Psychometric Auditor for AI101 Exit Quizzes S01 - S05 (225 Questions)
- Imports exit_s01_s05_data_s01 .. s05
- Audits per-session and cross-session uniqueness, length ratios <= 1.35, clean Vietnamese, explanations
- Calls build_exit_quiz() from quiz_engine.py to output all 5 official LMS .xlsx banks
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

NON_VI_CHAR_RE = re.compile(r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af]")

BANKS = [
    (
        "S01",
        r"Session 01 - Tổng quan về AI tạo sinh\Quiz\AI101_S01_Exit_Quiz.xlsx",
        QUESTIONS_S01,
        (12, 11, 11, 11),
        101,
    ),
    (
        "S02",
        r"Session 02 - Tư duy Prompting cơ bản\Quiz\AI101_S02_Exit_Quiz.xlsx",
        QUESTIONS_S02,
        (11, 12, 11, 11),
        202,
    ),
    (
        "S03",
        r"Session 03 - Thực hành Prompting cơ bản\Quiz\AI101_S03_Exit_Quiz.xlsx",
        QUESTIONS_S03,
        (11, 11, 12, 11),
        303,
    ),
    (
        "S04",
        r"Session 04 - Kỹ thuật Prompting nâng cao\Quiz\AI101_S04_Exit_Quiz.xlsx",
        QUESTIONS_S04,
        (11, 11, 11, 12),
        404,
    ),
    (
        "S05",
        r"Session 05 - Thực hành Prompting nâng cao\Quiz\AI101_S05_Exit_Quiz.xlsx",
        QUESTIONS_S05,
        (11, 12, 11, 11),
        505,
    ),
]


def pre_audit_all():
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
            if diff != expected_diffs[q_idx - 1]:
                all_errors.append(f"{tag}: wrong difficulty {diff} != {expected_diffs[q_idx-1]}")

            q_norm = q_text.strip().lower()
            if q_norm in global_stems:
                all_errors.append(f"{tag}: duplicate stem with {global_stems[q_norm]}")
            global_stems[q_norm] = tag

            opt_sig = tuple(sorted(a.strip().lower() for a in answers))
            if opt_sig in global_opts:
                all_errors.append(f"{tag}: cloned options with {global_opts[opt_sig]}")
            global_opts[opt_sig] = tag

            # Check foreign CJK/Hangul scripts accidental slips
            for field_name, txt in [("question", q_text)] + [(f"ans_{i}", a) for i, a in enumerate(answers, 1)] + [(f"exp_{i}", e) for i, e in enumerate(exps, 1)]:
                s = str(txt).strip()
                if NON_VI_CHAR_RE.search(s):
                    all_errors.append(f"{tag}.{field_name}: contains CJK/Hangul char -> {s[:80]}")
                low = s.lower()
                for fw in FORBIDDEN_WORDS:
                    if fw in low:
                        all_errors.append(f"{tag}.{field_name}: forbidden word '{fw}'")
                if EMOJI_RE.search(s):
                    all_errors.append(f"{tag}.{field_name}: emoji detected")
                if has_nested_paren_bug(s):
                    all_errors.append(f"{tag}.{field_name}: nested parens -> {s[:90]}")
                for pat in FORBIDDEN_PATTERNS:
                    if re.search(pat, s):
                        all_errors.append(f"{tag}.{field_name}: forbidden pattern {pat!r}")

            if answers[0].strip().startswith("Bắt buộc ") or answers[0].strip().startswith("Luôn luôn "):
                all_errors.append(f"{tag}.ans_1: giveaway prefix '{answers[0][:25]}'")

            lens = [len(a.strip()) for a in answers]
            mn, mx = min(lens), max(lens)
            ratio = mx / mn if mn > 0 else 999
            if ratio > 1.35:
                all_errors.append(
                    f"{tag}: ratio={ratio:.3f} > 1.35 | lens={lens} (target min>={int(mx/1.34)+1} or max<={int(mn*1.34)})"
                )

            if not exps[0].strip().startswith("Đúng. Vì "):
                all_errors.append(f"{tag}.exp_1: must start with 'Đúng. Vì '")
            w_set = set()
            for wi in range(1, 4):
                we = exps[wi].strip()
                if not we.startswith("Sai. Vì "):
                    all_errors.append(f"{tag}.exp_{wi+1}: must start with 'Sai. Vì '")
                w_set.add(we.lower())
            if len(w_set) < 3:
                all_errors.append(f"{tag}: duplicate wrong explanations")

    return all_errors


def main():
    errs = pre_audit_all()
    if errs:
        print(f"PRE-AUDIT FOUND {len(errs)} ISSUES:")
        for e in errs:
            print(" -", e)
        sys.exit(1)

    print("PRE-AUDIT PASSED: 0 issues across all 225 questions!")
    total_pos = Counter()
    for s_code, rel_path, questions, counts, seed in BANKS:
        out_path, pos_counter = build_exit_quiz(rel_path, questions, counts=counts, seed=seed)
        total_pos.update(pos_counter)
        pos_str = ", ".join(f"Pos {k}: {pos_counter[k]} ({pos_counter[k]/45*100:.1f}%)" for k in [1, 2, 3, 4])
        print(f"[{s_code}] Built -> {out_path}")
        print(f"      Distribution: {pos_str}")

    print("\n=== TOTAL 225 QUESTIONS POSITION SUMMARY ===")
    for k in [1, 2, 3, 4]:
        print(f"  Position {k}: {total_pos[k]}/225 ({total_pos[k]/225*100:.2f}%)")


if __name__ == "__main__":
    main()

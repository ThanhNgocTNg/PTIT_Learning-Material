# -*- coding: utf-8 -*-
"""
Utilities to build and audit DA101 Lesson Quiz (16-col, 5 Qs)
and Exit Quiz (14-col, 45 Qs) Excel files from official K26 LMS templates.
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import random
from copy import copy
from collections import Counter
import openpyxl
from openpyxl.styles import Alignment, Font

LESSON_TEMPLATE = str(REPO_ROOT / "learning_material/resources/Lesson quiz template.xlsx")
EXIT_TEMPLATE = str(REPO_ROOT / "learning_material/resources/Exit quiz template.xlsx")

LESSON_HEADERS = [
    "question_content", "type", "points",
    "answer_1", "answer_2", "answer_3", "answer_4", "answer_5", "answer_6",
    "right_1", "right_2", "right_3", "right_4", "right_5", "right_6",
    "isCorrect"
]

EXIT_HEADERS = [
    "question_content", "type", "points", "category", "difficulty",
    "answer_1", "answer_2", "answer_3", "answer_4", "isCorrect",
    "explanation_1", "explanation_2", "explanation_3", "explanation_4"
]

FORBIDDEN_PATTERNS = [
    r"tất cả đều đúng",
    r"tất cả đều sai",
    r"tất cả các đáp án trên",
    r"cả [a-d] và [a-d]",
    r"theo bài đọc",
    r"theo bài giảng",
    r"trong bài đọc",
    r"trong slide",
    r"theo slide",
    r"theo mục\s+\d",
    r"^câu\s+\d+\s*[:\.]",
    r"chìa khóa vàng",
    r"kim chỉ nam",
    r"không thể phủ nhận",
    r"cách mạng hóa",
    r"bức tranh toàn cảnh",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U0000FE0F"
    "]+",
    flags=re.UNICODE,
)


def _generate_balanced_positions(n, seed, target_counts=None):
    """
    Generate a natural sequence of correct-answer positions in {1, 2, 3, 4}
    with no 3 consecutive identical values.
    For n == 45, each position is guaranteed in [10, 13] (22.2% - 28.9%).
    For n == 5, all 4 positions appear at least once, one appears twice.
    """
    rng = random.Random(seed)
    if target_counts is None:
        if n == 45:
            # Varied natural distributions within 20%-30% (10..13 each, sum=45)
            presets = [
                [11, 12, 11, 11],
                [10, 12, 12, 11],
                [12, 10, 11, 12],
                [11, 10, 13, 11],
                [13, 11, 10, 11],
                [11, 13, 11, 10],
                [10, 11, 12, 12],
            ]
            counts = presets[seed % len(presets)]
        elif n == 5:
            counts = [1, 1, 1, 1]
            counts[seed % 4] += 1
        else:
            base = n // 4
            rem = n % 4
            counts = [base + (1 if i < rem else 0) for i in range(4)]
    else:
        counts = list(target_counts)

    pool = []
    for pos, cnt in enumerate(counts, start=1):
        pool.extend([pos] * cnt)

    for _ in range(5000):
        rng.shuffle(pool)
        ok = True
        for i in range(len(pool) - 2):
            if pool[i] == pool[i + 1] == pool[i + 2]:
                ok = False
                break
        if ok:
            return pool
    raise RuntimeError("Could not generate valid position sequence")


def _place_options(options, explanations, target_pos, rng):
    """
    Given options = [correct, d1, d2, d3] and optional explanations = [e_c, e1, e2, e3],
    place correct at 1-based index target_pos and shuffle distractors into remaining slots.
    """
    correct_opt = options[0].strip()
    distractors = [o.strip() for o in options[1:4]]
    if explanations is not None:
        correct_exp = explanations[0].strip()
        dist_exps = [e.strip() for e in explanations[1:4]]
        dist_pairs = list(zip(distractors, dist_exps))
    else:
        correct_exp = None
        dist_pairs = [(d, None) for d in distractors]

    rng.shuffle(dist_pairs)

    final_opts = []
    final_exps = []
    d_idx = 0
    for slot in range(1, 5):
        if slot == target_pos:
            final_opts.append(correct_opt)
            final_exps.append(correct_exp)
        else:
            final_opts.append(dist_pairs[d_idx][0])
            final_exps.append(dist_pairs[d_idx][1])
            d_idx += 1
    return final_opts, final_exps


def _clear_data_rows(ws):
    if ws.max_row > 1:
        ws.delete_rows(2, ws.max_row - 1)


def _style_data_row(ws, row_idx, num_cols, center_cols):
    data_font = Font(name="Calibri", size=11)
    for c in range(1, num_cols + 1):
        cell = ws.cell(row_idx, c)
        cell.font = data_font
        if c in center_cols:
            cell.alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)
        else:
            cell.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)


def build_lesson_quiz(output_path, questions, seed):
    """
    questions: list of 5 tuples (q_text, [correct, d1, d2, d3])
    """
    assert len(questions) == 5, f"Lesson quiz must have 5 questions, got {len(questions)}"
    wb = openpyxl.load_workbook(LESSON_TEMPLATE)
    ws = wb["Template Import Quiz"]
    _clear_data_rows(ws)

    positions = _generate_balanced_positions(5, seed)
    rng = random.Random(seed * 97 + 13)

    for idx, ((q_text, opts), pos) in enumerate(zip(questions, positions), start=2):
        assert len(opts) == 4, f"Q{idx-1} must have 4 options"
        final_opts, _ = _place_options(opts, None, pos, rng)
        row_vals = [
            q_text.strip(),
            "SINGLE_CHOICE",
            1,
            final_opts[0],
            final_opts[1],
            final_opts[2],
            final_opts[3],
            None, None,
            None, None, None, None, None, None,
            int(pos),
        ]
        for c_idx, val in enumerate(row_vals, start=1):
            ws.cell(idx, c_idx, value=val)
        _style_data_row(ws, idx, 16, center_cols={2, 3, 16})

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    wb.save(output_path)


def build_exit_quiz(output_path, questions, seed):
    """
    questions: list of 45 tuples (difficulty, q_text, [correct, d1, d2, d3], [exp_c, exp_d1, exp_d2, exp_d3])
    difficulty order MUST be: 18x 10 (rows 2-19), 15x 11 (rows 20-34), 12x 6 (rows 35-46).
    """
    assert len(questions) == 45, f"Exit quiz must have 45 questions, got {len(questions)}"
    wb = openpyxl.load_workbook(EXIT_TEMPLATE)
    ws = wb["Template Import Quiz"]
    _clear_data_rows(ws)

    positions = _generate_balanced_positions(45, seed)
    rng = random.Random(seed * 131 + 7)

    for idx, ((diff, q_text, opts, exps), pos) in enumerate(zip(questions, positions), start=2):
        assert len(opts) == 4 and len(exps) == 4, f"Q{idx-1} must have 4 options & 4 explanations"
        final_opts, final_exps = _place_options(opts, exps, pos, rng)
        row_vals = [
            q_text.strip(),
            "SINGLE_CHOICE",
            1,
            "BAI_MOI",
            int(diff),
            final_opts[0],
            final_opts[1],
            final_opts[2],
            final_opts[3],
            int(pos),
            final_exps[0],
            final_exps[1],
            final_exps[2],
            final_exps[3],
        ]
        for c_idx, val in enumerate(row_vals, start=1):
            ws.cell(idx, c_idx, value=val)
        _style_data_row(ws, idx, 14, center_cols={2, 3, 4, 5, 10})

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    wb.save(output_path)


def audit_quiz_file(filepath, kind):
    """
    Audit a single Excel quiz file. kind in {'lesson', 'exit'}.
    Returns (errors: list[str], stats: dict, question_texts: list[str])
    """
    errors = []
    q_texts = []
    wb = openpyxl.load_workbook(filepath)
    fname = os.path.basename(filepath)

    if "Template Import Quiz" not in wb.sheetnames:
        return [f"{fname}: Missing sheet 'Template Import Quiz'"], {}, []

    if kind == "exit" and "Huong dan" not in wb.sheetnames:
        errors.append(f"{fname}: Missing sheet 'Huong dan'")
    if kind == "lesson" and wb.sheetnames != ["Template Import Quiz"]:
        errors.append(f"{fname}: Unexpected sheets {wb.sheetnames}")

    ws = wb["Template Import Quiz"]
    expected_headers = LESSON_HEADERS if kind == "lesson" else EXIT_HEADERS
    actual_headers = [ws.cell(1, c).value for c in range(1, len(expected_headers) + 1)]
    if actual_headers != expected_headers or ws.max_column != len(expected_headers):
        errors.append(f"{fname}: Header mismatch. Got {actual_headers} (cols={ws.max_column})")

    expected_rows = 6 if kind == "lesson" else 46
    if ws.max_row != expected_rows:
        errors.append(f"{fname}: Expected {expected_rows} rows, got {ws.max_row}")

    positions = []
    max_ratio_seen = 0.0
    diff_counts = Counter()

    for r in range(2, ws.max_row + 1):
        q = ws.cell(r, 1).value
        q_type = ws.cell(r, 2).value
        pts = ws.cell(r, 3).value

        if not q or not str(q).strip():
            errors.append(f"{fname} R{r}: Empty question_content")
            continue
        q_str = str(q).strip()
        q_texts.append(q_str)

        if q_type != "SINGLE_CHOICE":
            errors.append(f"{fname} R{r}: type={q_type} != SINGLE_CHOICE")
        if pts != 1:
            errors.append(f"{fname} R{r}: points={pts} != 1")

        if kind == "lesson":
            ans = [ws.cell(r, c).value for c in range(4, 8)]
            unused = [ws.cell(r, c).value for c in range(8, 16)]
            if any(u is not None for u in unused):
                errors.append(f"{fname} R{r}: Unused columns 8..15 must be empty")
            is_corr = ws.cell(r, 16).value
            exps = None
        else:
            cat = ws.cell(r, 4).value
            diff = ws.cell(r, 5).value
            if cat != "BAI_MOI":
                errors.append(f"{fname} R{r}: category={cat} != BAI_MOI")
            expected_diff = 10 if r <= 19 else (11 if r <= 34 else 6)
            if diff != expected_diff:
                errors.append(f"{fname} R{r}: difficulty={diff} != expected {expected_diff}")
            diff_counts[diff] += 1
            ans = [ws.cell(r, c).value for c in range(6, 10)]
            is_corr = ws.cell(r, 10).value
            exps = [ws.cell(r, c).value for c in range(11, 15)]

        if not isinstance(is_corr, int) or is_corr not in (1, 2, 3, 4):
            errors.append(f"{fname} R{r}: isCorrect={is_corr!r} must be int in 1..4")
        else:
            positions.append(is_corr)

        # Check answers
        if any(a is None or not str(a).strip() for a in ans):
            errors.append(f"{fname} R{r}: Empty answer option")
            continue
        ans_clean = [str(a).strip() for a in ans]
        if len(set(ans_clean)) < 4:
            errors.append(f"{fname} R{r}: Duplicate answer options")

        lens = [len(a) for a in ans_clean]
        ratio = max(lens) / min(lens) if min(lens) > 0 else 999
        if ratio > max_ratio_seen:
            max_ratio_seen = ratio
        if ratio > 1.35:
            errors.append(
                f"{fname} R{r}: Length ratio {ratio:.3f} > 1.35 (lens={lens})"
            )

        # Check forbidden patterns & emojis across all text fields
        texts_to_check = [q_str] + ans_clean + ([str(e).strip() for e in exps if e] if exps else [])
        for t in texts_to_check:
            if EMOJI_RE.search(t):
                errors.append(f"{fname} R{r}: Emoji detected in '{t[:50]}'")
            low = t.lower()
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, low):
                    errors.append(f"{fname} R{r}: Forbidden pattern '{pat}' in '{t[:60]}'")

        # Check explanations for exit quiz
        if exps is not None and isinstance(is_corr, int) and is_corr in (1, 2, 3, 4):
            for idx_e, e in enumerate(exps, start=1):
                if not e or not str(e).strip():
                    errors.append(f"{fname} R{r}: Empty explanation_{idx_e}")
                    continue
                es = str(e).strip()
                if idx_e == is_corr:
                    if not es.startswith("Đúng. Vì "):
                        errors.append(f"{fname} R{r}: Correct explanation_{idx_e} must start with 'Đúng. Vì ' -> '{es[:35]}'")
                else:
                    if not es.startswith("Sai. Vì "):
                        errors.append(f"{fname} R{r}: Wrong explanation_{idx_e} must start with 'Sai. Vì ' -> '{es[:35]}'")
                for bad_dbl in ("Sai. Đúng.", "Đúng. Sai.", "Sai. Sai.", "Đúng. Đúng."):
                    if bad_dbl in es:
                        errors.append(f"{fname} R{r}: Double prefix '{bad_dbl}' in explanation_{idx_e}")

    # Position bias checks
    pos_counts = Counter(positions)
    for i in range(len(positions) - 2):
        if positions[i] == positions[i + 1] == positions[i + 2]:
            errors.append(f"{fname}: 3 consecutive identical answers ({positions[i]}) at Q{i+1}-Q{i+3}")

    if kind == "exit" and len(positions) == 45:
        for p in (1, 2, 3, 4):
            pct = pos_counts[p] / 45.0
            if not (0.20 <= pct <= 0.30):
                errors.append(f"{fname}: Position {p} count={pos_counts[p]} ({pct*100:.1f}%) outside 20%-30%")

    # Duplicate questions within file
    norm_qs = [re.sub(r"\s+", " ", t.lower()) for t in q_texts]
    if len(set(norm_qs)) != len(norm_qs):
        errors.append(f"{fname}: Duplicate questions inside file!")

    stats = {
        "rows": ws.max_row - 1,
        "max_ratio": round(max_ratio_seen, 3),
        "pos_dist": {p: pos_counts[p] for p in (1, 2, 3, 4)},
        "diff_dist": dict(diff_counts) if kind == "exit" else None,
    }
    return errors, stats, q_texts

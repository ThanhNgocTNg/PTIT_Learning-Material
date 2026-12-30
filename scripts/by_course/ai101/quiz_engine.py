# -*- coding: utf-8 -*-
"""
AI101 Quiz Builder & Strict Psychometric Auditor
Supports:
- Lesson Quiz (5 questions, 16 flat columns, template: Lesson quiz template.xlsx)
- Exit Quiz (45 questions, 14 flat columns + sheet 'Huong dan', template: Exit quiz template.xlsx)
Enforces 100% compliance with verify_learning_material.py:
- Ratio max(len)/min(len) <= 1.35
- 0 GEMINI.md forbidden words, 0 Unicode emojis, 0 nested parens (...(...))
- 0 cloned option sets, 0 duplicate question stems, <= 20% 'Bắt buộc ' correct answers
- Per-option distinct explanations ('Đúng. Vì ...' and 3 distinct 'Sai. Vì ...')
- Natural position distribution (no 3 consecutive identical positions)
"""

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import re
import random
import shutil
from copy import copy
from collections import Counter
import openpyxl
from openpyxl.styles import Alignment

BASE_DIR = str(REPO_ROOT)
LESSON_TEMPLATE = os.path.join(BASE_DIR, "learning_material", "resources", "Lesson quiz template.xlsx")
EXIT_TEMPLATE = os.path.join(BASE_DIR, "learning_material", "resources", "Exit quiz template.xlsx")
COURSE_DIR = os.path.join(BASE_DIR, "Học liệu đầu ra", "QTKD K26", "AI101 - AI Foundation")
BACKUP_ROOT = os.path.join(BASE_DIR, "backups", "output_bak")

LESSON_HEADERS = [
    "question_content", "type", "points",
    "answer_1", "answer_2", "answer_3", "answer_4", "answer_5", "answer_6",
    "right_1", "right_2", "right_3", "right_4", "right_5", "right_6",
    "isCorrect",
]

EXIT_HEADERS = [
    "question_content", "type", "points", "category", "difficulty",
    "answer_1", "answer_2", "answer_3", "answer_4", "isCorrect",
    "explanation_1", "explanation_2", "explanation_3", "explanation_4",
]

FORBIDDEN_WORDS = [
    "thảm họa", "thảm hoạ", "ác mộng", "kinh hoàng", "kinh khiếp", "khủng khiếp",
    "chết người", "chết chóc", "chết chìm", "tự sát",
    "tàn khốc", "đẫm máu", "hủy diệt", "tàn phá", "vỡ trận", "bóp nghẹt", "nghiền nát",
    "đốt tiền", "toang", "siêu nhanh", "mới toanh", "trong tích tắc"
]

FORBIDDEN_PATTERNS = [
    r"(?i)tất\s+cả\s+(các\s+phương\s+án|các\s+đáp\s+án|đáp\s+án|phương\s+án)?\s*đều\s+(đúng|sai)",
    r"(?i)cả\s+[a-d1-4]\s+và\s+[a-d1-4]",
    r"(?i)không\s+có\s+(phương\s+án|đáp\s+án)\s+nào\s+đúng",
    r"(?i)theo\s+bài\s+(đọc|giảng|học)",
    r"(?i)trong\s+(slide|bài\s+đọc|bài\s+giảng|tài\s+liệu\s+học)",
    r"(?i)theo\s+mục\s+\d",
    r"(?i)^\s*câu\s+\d+\s*[:\.\-]",
]

NESTED_PAREN_RE = re.compile(r"\([^()`]*\s+\([A-Za-z][^()`]*\)[^()`]*\)")
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FAFF"
    "]+",
    flags=re.UNICODE,
)


def has_nested_paren_bug(txt: str) -> bool:
    return bool(NESTED_PAREN_RE.search(re.sub(r"`[^`]+`", "", txt)))


def backup_if_exists(target_path: str):
    if os.path.exists(target_path):
        rel = os.path.relpath(target_path, BASE_DIR)
        bak_path = os.path.join(BACKUP_ROOT, rel)
        os.makedirs(os.path.dirname(bak_path), exist_ok=True)
        shutil.copy2(target_path, bak_path)


def generate_position_sequence(n: int, counts: tuple, seed: int) -> list:
    assert sum(counts) == n, f"Counts {counts} do not sum to {n}"
    rng = random.Random(seed)
    pool = []
    for pos, cnt in enumerate(counts, start=1):
        pool.extend([pos] * cnt)
    for _ in range(20000):
        rng.shuffle(pool)
        if not any(pool[i] == pool[i - 1] == pool[i - 2] for i in range(2, len(pool))):
            return list(pool)
    raise RuntimeError("Could not find valid non-streak sequence")


def copy_row_style(ws, src_row: int, dst_row: int, max_col: int):
    for col in range(1, max_col + 1):
        src = ws.cell(src_row, col)
        dst = ws.cell(dst_row, col)
        if src.has_style:
            dst.font = copy(src.font)
            dst.fill = copy(src.fill)
            dst.border = copy(src.border)
            dst.number_format = src.number_format
            dst.protection = copy(src.protection)
            dst.alignment = Alignment(
                horizontal=src.alignment.horizontal,
                vertical="top",
                wrap_text=True,
            )


def check_text_clean(text: str, label: str, errors: list):
    if not text or not str(text).strip():
        errors.append(f"{label}: empty text")
        return
    s = str(text).strip()
    low = s.lower()
    for fw in FORBIDDEN_WORDS:
        if fw in low:
            errors.append(f"{label}: contains forbidden word '{fw}'")
    if EMOJI_RE.search(s):
        errors.append(f"{label}: contains Unicode emoji")
    if has_nested_paren_bug(s):
        errors.append(f"{label}: nested parens bug -> {s[:90]}")
    for pat in FORBIDDEN_PATTERNS:
        if re.search(pat, s):
            errors.append(f"{label}: matches forbidden pattern {pat!r} -> {s[:80]}")


def validate_item(q_idx: int, q_text: str, answers: list, explanations: list, is_exit: bool, errors: list):
    label = f"Q{q_idx:02d}"
    check_text_clean(q_text, f"{label}.question", errors)
    if len(answers) != 4:
        errors.append(f"{label}: must have 4 answers, got {len(answers)}")
        return
    lens = []
    for i, a in enumerate(answers, 1):
        check_text_clean(a, f"{label}.answer_{i}", errors)
        lens.append(len(str(a).strip()))
    mn, mx = min(lens), max(lens)
    if mn == 0:
        errors.append(f"{label}: zero-length answer")
    else:
        ratio = mx / mn
        if ratio > 1.35:
            errors.append(
                f"{label}: length ratio {ratio:.3f} > 1.35 (lens={lens}) | "
                f"min={min(answers, key=lambda x: len(x.strip()))!r} | "
                f"max={max(answers, key=lambda x: len(x.strip()))!r}"
            )
    if len(set(a.strip().lower() for a in answers)) < 4:
        errors.append(f"{label}: duplicate answers within same question")

    if is_exit:
        if not explanations or len(explanations) != 4:
            errors.append(f"{label}: Exit quiz must have 4 explanations")
            return
        wrong_exps = []
        for i, e in enumerate(explanations):
            check_text_clean(e, f"{label}.exp_{i+1}", errors)
            es = str(e).strip()
            if "Sai. Đúng." in es or "Đúng. Sai." in es:
                errors.append(f"{label}.exp_{i+1}: double prefix -> {es[:60]}")
            if i == 0:
                if not es.startswith("Đúng. Vì "):
                    errors.append(f"{label}.correct_exp must start with 'Đúng. Vì ': {es[:50]}")
            else:
                wrong_exps.append(es.lower())
                if not es.startswith("Sai. Vì "):
                    errors.append(f"{label}.wrong_exp_{i} must start with 'Sai. Vì ': {es[:50]}")
        if len(set(wrong_exps)) < 3:
            errors.append(f"{label}: 3 wrong explanations must be completely distinct!")


def build_lesson_quiz(rel_path: str, questions: list, seed: int = 101):
    """
    questions: list of 5 tuples (q_text, [correct_ans, wrong1, wrong2, wrong3])
    """
    assert len(questions) == 5, f"{rel_path}: expected 5 questions, got {len(questions)}"
    errors = []
    for idx, (q, ans) in enumerate(questions, 1):
        validate_item(idx, q, ans, None, is_exit=False, errors=errors)
    if errors:
        raise ValueError(f"Validation failed for {rel_path}:\n" + "\n".join(errors))

    rng = random.Random(seed)
    extra = seed % 4
    counts = [1, 1, 1, 1]
    counts[extra] = 2
    positions = generate_position_sequence(5, tuple(counts), seed=seed + 7)

    out_path = os.path.join(COURSE_DIR, rel_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    backup_if_exists(out_path)

    wb = openpyxl.load_workbook(LESSON_TEMPLATE)
    ws = wb["Template Import Quiz"]
    hdrs = [ws.cell(1, c).value for c in range(1, 17)]
    assert hdrs == LESSON_HEADERS, f"Template headers mismatch: {hdrs}"

    if ws.max_row > 6:
        ws.delete_rows(7, ws.max_row - 6)

    for idx, ((q_text, ans_list), target_pos) in enumerate(zip(questions, positions), start=1):
        row = idx + 1
        copy_row_style(ws, 2, row, 16)
        correct_ans = ans_list[0].strip()
        wrongs = [a.strip() for a in ans_list[1:]]
        rng.shuffle(wrongs)
        placed = [None] * 4
        placed[target_pos - 1] = correct_ans
        w_iter = iter(wrongs)
        for k in range(4):
            if placed[k] is None:
                placed[k] = next(w_iter)

        ws.cell(row, 1, q_text.strip())
        ws.cell(row, 2, "SINGLE_CHOICE")
        ws.cell(row, 3, 1)
        for k in range(4):
            ws.cell(row, 4 + k, placed[k])
        for c in range(8, 16):
            ws.cell(row, c).value = None
        ws.cell(row, 16, int(target_pos))

    wb.save(out_path)
    return out_path, Counter(positions)


def build_exit_quiz(rel_path: str, questions: list, counts: tuple = (11, 12, 11, 11), seed: int = 202):
    """
    questions: list of 45 tuples:
      (difficulty, q_text, [correct_ans, wrong1, wrong2, wrong3], [exp_correct, exp_w1, exp_w2, exp_w3])
    Order must be: 18 x difficulty=10, 15 x difficulty=11, 12 x difficulty=6.
    """
    assert len(questions) == 45, f"{rel_path}: expected 45 questions, got {len(questions)}"
    expected_diffs = [10] * 18 + [11] * 15 + [6] * 12
    errors = []
    seen_stems = set()
    seen_opt_sets = set()
    bat_buoc_cnt = 0

    for idx, (diff, q, ans, exps) in enumerate(questions, 1):
        if diff != expected_diffs[idx - 1]:
            errors.append(f"Q{idx:02d}: expected difficulty={expected_diffs[idx-1]}, got {diff}")
        q_norm = q.strip().lower()
        if q_norm in seen_stems:
            errors.append(f"Q{idx:02d}: duplicate question stem")
        seen_stems.add(q_norm)

        opt_sig = tuple(sorted(a.strip().lower() for a in ans))
        if opt_sig in seen_opt_sets:
            errors.append(f"Q{idx:02d}: cloned option set from earlier question")
        seen_opt_sets.add(opt_sig)

        if ans[0].strip().startswith("Bắt buộc "):
            bat_buoc_cnt += 1

        validate_item(idx, q, ans, exps, is_exit=True, errors=errors)

    if bat_buoc_cnt > 8:
        errors.append(f"Too many correct answers ({bat_buoc_cnt}/45) starting with 'Bắt buộc '")

    if errors:
        raise ValueError(f"Validation failed for {rel_path}:\n" + "\n".join(errors))

    positions = generate_position_sequence(45, counts, seed=seed + 13)
    rng = random.Random(seed)

    out_path = os.path.join(COURSE_DIR, rel_path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    backup_if_exists(out_path)

    wb = openpyxl.load_workbook(EXIT_TEMPLATE)
    assert "Template Import Quiz" in wb.sheetnames and "Huong dan" in wb.sheetnames
    ws = wb["Template Import Quiz"]

    hdrs = [ws.cell(1, c).value for c in range(1, 15)]
    assert hdrs == EXIT_HEADERS, f"Template headers mismatch: {hdrs}"

    if ws.max_row > 46:
        ws.delete_rows(47, ws.max_row - 46)

    for idx, ((diff, q_text, ans_list, exp_list), target_pos) in enumerate(zip(questions, positions), start=1):
        row = idx + 1
        copy_row_style(ws, 2, row, 14)

        correct_pair = (ans_list[0].strip(), exp_list[0].strip())
        wrong_pairs = [(ans_list[i].strip(), exp_list[i].strip()) for i in range(1, 4)]
        rng.shuffle(wrong_pairs)

        placed = [None] * 4
        placed[target_pos - 1] = correct_pair
        w_iter = iter(wrong_pairs)
        for k in range(4):
            if placed[k] is None:
                placed[k] = next(w_iter)

        ws.cell(row, 1, q_text.strip())
        ws.cell(row, 2, "SINGLE_CHOICE")
        ws.cell(row, 3, 1)
        ws.cell(row, 4, "BAI_MOI")
        ws.cell(row, 5, int(diff))
        for k in range(4):
            ws.cell(row, 6 + k, placed[k][0])
        ws.cell(row, 10, int(target_pos))
        for k in range(4):
            ws.cell(row, 11 + k, placed[k][1])

    wb.save(out_path)
    return out_path, Counter(positions)

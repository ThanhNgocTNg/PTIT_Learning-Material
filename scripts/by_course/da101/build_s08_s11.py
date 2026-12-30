# -*- coding: utf-8 -*-

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import sys
import os

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da101"))
from quiz_engine import build_exit_quiz
import data_s08, data_s09, data_s10, data_s11

sessions = [
    ("Session 08 - Kiểm tra giữa môn", "DA101_S08_Exit_Quiz.xlsx", data_s08.S08_EXIT_QUESTIONS, (11, 12, 11, 11), 8089),
    ("Session 09 - Bảng tổng hợp (Pivot table)", "DA101_S09_Exit_Quiz.xlsx", data_s09.S09_EXIT_QUESTIONS, (12, 11, 11, 11), 9099),
    ("Session 10 - Trực quan hoá dữ liệu", "DA101_S10_Exit_Quiz.xlsx", data_s10.S10_EXIT_QUESTIONS, (11, 11, 12, 11), 10109),
    ("Session 11 - Thực hành trực quan hoá dữ liệu", "DA101_S11_Exit_Quiz.xlsx", data_s11.S11_EXIT_QUESTIONS, (11, 12, 11, 11), 11119)
]

for s_name, fname, q_list, counts, seed in sessions:
    rel_path = os.path.join(s_name, "Quiz", fname)
    print(f"Building {fname}...")
    try:
        p, c = build_exit_quiz(rel_path, q_list, counts=counts, seed=seed)
        print(f"SUCCESS {fname}: {dict(c)}")
    except Exception as e:
        print(f"ERROR {fname}: {e}")

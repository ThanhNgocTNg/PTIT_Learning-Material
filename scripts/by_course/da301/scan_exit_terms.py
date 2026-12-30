# -*- coding: utf-8 -*-

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import sys
import os
import glob
import openpyxl
import re
from collections import Counter

sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/da301"))
from da301_quiz_helper import VN_UNACCENTED, ALLOWED_PROPER_AND_ACRONYMS

bak_dir = str(REPO_ROOT / "backups/output_bak/learning_material/output/pms/QTKD K25/DA301_pre_quiz_vietnamese_k26_20261125")
exit_files = sorted(glob.glob(os.path.join(bak_dir, "**", "*_Exit_Quiz.xlsx"), recursive=True))

eng_findings = Counter()
samples = {}

for ef in exit_files:
    fname = os.path.basename(ef)
    wb = openpyxl.load_workbook(ef, data_only=True)
    ws = wb.active
    for r in range(2, ws.max_row + 1):
        for c in range(1, 10):
            val = str(ws.cell(r, c).value or "").strip()
            # remove parens and backticks
            no_p = re.sub(r"\([^)]*\)", " ", val)
            no_p = re.sub(r"`[^`]+`", " ", no_p)
            tokens = re.findall(r"[A-Za-z0-9À-ỹ]+", no_p)
            for tok in tokens:
                if tok.isdigit() or not re.search(r"[A-Za-z]", tok):
                    continue
                if any(ord(ch) > 127 for ch in tok):
                    continue
                if tok in ALLOWED_PROPER_AND_ACRONYMS:
                    continue
                if tok.lower() in VN_UNACCENTED:
                    continue
                eng_findings[tok] += 1
                if tok not in samples:
                    samples[tok] = (fname, r, val[:100])

print(f"Total distinct English words to translate: {len(eng_findings)}")
for tok, cnt in eng_findings.most_common(120):
    print(f"{cnt:3d}x : {tok:25s} | {samples[tok][0]} R{samples[tok][1]}: {samples[tok][2]}")

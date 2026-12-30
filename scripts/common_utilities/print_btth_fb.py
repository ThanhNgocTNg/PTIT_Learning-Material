# -*- coding: utf-8 -*-

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(str(REPO_ROOT / "Feedback/extracted_sel101/feedback_btth.json"), 'r', encoding='utf-8') as f:
    items = json.load(f)

for it in items:
    print('='*70)
    print('SESSION:', it.get('SESSION'))
    print('='*70)
    print(it.get('FEEDBACK'))
    print()

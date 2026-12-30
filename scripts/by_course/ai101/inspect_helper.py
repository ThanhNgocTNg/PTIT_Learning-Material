# -*- coding: utf-8 -*-

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

with open(str(REPO_ROOT / "scripts/by_course/ai101/remediate_labs_and_worksheets.py"), encoding='utf-8') as f:
    text = f.read()

import re
pos_s01 = text.find('"S01": {')
pos_s02 = text.find('"S02": {')
print("S01 spec snippet:")
print(text[pos_s01:pos_s01+1500])

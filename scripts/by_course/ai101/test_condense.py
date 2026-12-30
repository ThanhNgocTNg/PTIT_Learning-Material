from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import sys
import os
import re

SCRIPT_DIR = str(REPO_ROOT / "scripts/by_course/ai101")
sys.path.insert(0, SCRIPT_DIR)

from remediate_readings_s01_s04 import READINGS_S01_S04, ESSAYS_S01_S04

def get_plain_wc(s):
    no_code = re.sub(r"```.*?```", " ", s, flags=re.S)
    plain = re.sub(r"<[^>]+>", " ", no_code)
    return len(plain.split())

for k in sorted(READINGS_S01_S04.keys()):
    t = READINGS_S01_S04[k]
    fname = k.replace("\\", "/").split("/")[-1]
    print(f"{fname}: wc = {get_plain_wc(t)}")

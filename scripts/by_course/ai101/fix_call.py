from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import sys
sys.path.insert(0, str(REPO_ROOT / "scripts/by_course/ai101"))
from generate_readings_s06_s07 import READINGS_S06_S07, ESSAYS_S06_S07
from test_build_s01_s02 import audit_single_reading
from essay_audit_helper import audit_single_essay

print(f"Total readings in READINGS_S06_S07: {len(READINGS_S06_S07)}")
print(f"Total essays in ESSAYS_S06_S07: {len(ESSAYS_S06_S07)}")

for k in sorted(READINGS_S06_S07.keys()):
    fname = k.replace("\\", "/").split("/")[-1]
    s_num = int(fname.split("_")[1].replace("S", ""))
    wc, issues = audit_single_reading(READINGS_S06_S07[k], fname, s_num)
    print(f"[{fname}] wc={wc}, issues={issues}")

for k in sorted(ESSAYS_S06_S07.keys()):
    fname = k.replace("\\", "/").split("/")[-1]
    s_num = int(fname.split("_")[1].replace("S", ""))
    issues = audit_single_essay(ESSAYS_S06_S07[k], fname, s_num)
    print(f"[{fname}] issues={issues}")

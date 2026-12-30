from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import glob
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

for f in sorted(glob.glob(str(REPO_ROOT / "build_bi301_exit_batch*.py"))):
    with open(f, encoding='utf-8') as fp:
        for idx, line in enumerate(fp, 1):
            s = line.strip()
            if s.startswith('"=') or ': "=' in s or "': '=" in s:
                print(f"{f}:{idx}: {s}")

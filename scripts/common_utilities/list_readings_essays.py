from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
base = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến")
for root, dirs, files in os.walk(base):
    for f in files:
        if any(f.endswith(ext) for ext in [".md", ".html"]):
            if "Reading" in f or "Essay" in f:
                rel = os.path.relpath(os.path.join(root, f), base)
                print(rel)

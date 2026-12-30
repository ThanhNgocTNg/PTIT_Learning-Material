from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import sys

sys.stdout.reconfigure(encoding="utf-8")
p2 = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến/Session 02 - Thấu hiểu khách hàng/BTTH/SEL101_S02_Practical_Lab.md")
with open(p2, encoding="utf-8") as f:
    print(f.read())

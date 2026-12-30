from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import sys

sys.stdout.reconfigure(encoding="utf-8")
p1 = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/SEL101 - Kỹ năng bán hàng thực chiến/Session 01 - Tổng quan hoạt động bán hàng/BTTH/SEL101_S01_Practical_Lab.md")
with open(p1, encoding="utf-8") as f:
    print(f.read())

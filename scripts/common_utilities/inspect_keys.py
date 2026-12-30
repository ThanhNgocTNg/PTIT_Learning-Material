from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[2]

import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
data = json.load(open(str(REPO_ROOT / "Feedback/extracted_sel101/feedback_bai_doc.json"), encoding="utf-8"))
for d in data[:3]:
    print("KEY LIST:", list(d.keys()))
    for k, v in d.items():
        if v:
            print(f"  {k}: {str(v)[:100]}")
    print("-" * 50)

from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json, sys

with open(str(REPO_ROOT / "scripts/by_course/da101/fb1_parsed.json"), 'r', encoding='utf-8') as f:
    data = json.load(f)

mode = sys.argv[1]
start = int(sys.argv[2])
end = int(sys.argv[3])

items = data[mode][start:end]
for i, item in enumerate(items, start=start+1):
    print(f"=== {mode.upper()} #{i}: {item.get('code', '')} ===")
    print(item.get('body', ''))
    print("\n" + "="*60 + "\n")

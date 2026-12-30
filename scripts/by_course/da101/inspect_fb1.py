from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import os
import glob
import csv
from collections import Counter

FB_PATH = str(REPO_ROOT / "scripts/by_course/da101/fb1_parsed.json")
BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

with open(FB_PATH, "r", encoding="utf-8") as f:
    fb = json.load(f)

print("=" * 80)
print("ALL BTTH FEEDBACK")
print("=" * 80)
for item in fb.get("btth", []):
    print(f"[{item.get('session')}] {item.get('scope')}")
    print(f"  ISSUE: {item.get('issue')}")
    print(f"  PROPOSAL: {item.get('proposal')}")
    print("-" * 60)

print("\n" + "=" * 80)
print("BTVN FEEDBACK RELATED TO DATASETS / DATA QUALITY")
print("=" * 80)
kws = [
    "csv", "dataset", "dữ liệu", "control", "cột", "lệch", "ngành",
    "190", "680", "qty", "tiki", "yody", "mwg", "winmart", "bachhoa",
    "fpt", "cellphone", "juno", "routine", "trùng", "âm", "lỗ",
    "định dạng", "kích cỡ", "cửa hàng", "bẫy", "mâu thuẫn", "số dòng",
    "pnj", "highlands", "coolmate", "bitis", "sunhouse", "tch",
    "data_dictionary", "vận đơn", "combo"
]
for item in fb.get("btvn", []):
    txt = (str(item.get("issue", "")) + " " + str(item.get("proposal", ""))).lower()
    if any(k in txt for k in kws):
        print(f"[{item.get('session')}] {item.get('scope')}")
        print(f"  ISSUE: {item.get('issue')}")
        if item.get("proposal"):
            print(f"  PROPOSAL: {item.get('proposal')}")
        print("-" * 40)

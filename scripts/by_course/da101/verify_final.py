from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json
import os

with open(str(REPO_ROOT / "scripts/by_course/da101/da101_control_totals.json"), "r", encoding="utf-8") as f:
    ct = json.load(f)

print("Total CSVs:", ct["total_csv_files"], "| All UTF-8-SIG:", ct["all_utf8_sig_bom"], "| Zero bad-qty+pos-rev:", ct["zero_bad_qty_positive_revenue"])
for sk, items in ct["sessions"].items():
    for it in items:
        if it["role"] == "BTTH_MAIN":
            print(f"{sk} MAIN {it['filename']}: raw={it['raw_rows']}, cols={it['col_count']}, dups={it['exact_dups']}, uniq={it['unique_rows']}, bad_q={it['invalid_qty_or_error_rows']}, valid_ord={it['valid_completed_orders']}, rev={it['valid_net_revenue_vnd']}, gp={it['gross_profit_vnd']}, np={it['net_profit_vnd']}")

base = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")
bad_files = []
for root, _, files in os.walk(base):
    for fn in files:
        if fn.endswith((".py", ".ps1", ".bak")):
            bad_files.append(os.path.join(root, fn))
print("Stray .py/.ps1/.bak files in output:", len(bad_files))

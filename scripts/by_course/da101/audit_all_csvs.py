from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os
import glob
import csv
from collections import Counter

BASE_DIR = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

def parse_num(v):
    if v is None:
        return None
    s = str(v).strip()
    if not s or s.lower() in ("null", "none", "n/a", "na", "-"):
        return None
    s_clean = s.replace("VND", "").replace("vnd", "").replace("đ", "").replace(" ", "")
    # handle comma/dot
    if "," in s_clean and "." in s_clean:
        s_clean = s_clean.replace(",", "")
    elif "," in s_clean:
        parts = s_clean.split(",")
        if len(parts[-1]) == 3:
            s_clean = s_clean.replace(",", "")
        else:
            s_clean = s_clean.replace(",", ".")
    try:
        return float(s_clean)
    except Exception:
        return None

sessions = sorted(glob.glob(os.path.join(BASE_DIR, "Session *")))
for s in sessions:
    sname = os.path.basename(s)
    dpath = os.path.join(s, "Datasets")
    if not os.path.isdir(dpath):
        continue
    print(f"\n==================== {sname} ====================")
    for c in sorted(glob.glob(os.path.join(dpath, "*.csv"))):
        fname = os.path.basename(c)
        with open(c, "r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.reader(f))
        hdr = rows[0] if rows else []
        data = rows[1:]
        raw_n = len(data)
        # exact dups
        seen = set()
        exact_dups = 0
        for r in data:
            t = tuple(r)
            if t in seen:
                exact_dups += 1
            else:
                seen.add(t)
        # id dups
        id_col = 0
        id_counts = Counter(r[id_col] for r in data if r)
        id_dups = sum(v - 1 for v in id_counts.values() if v > 1)

        # check Qty <= 0 vs Revenue > 0
        qty_idx = None
        rev_idx = None
        status_idx = None
        price_idx = None
        for i, h in enumerate(hdr):
            hl = h.lower()
            if hl in ("quantity", "qty", "so_luong"):
                qty_idx = i
            if hl in ("net_revenue_vnd", "revenue_vnd", "revenue_million_vnd"):
                rev_idx = i
            if "status" in hl:
                status_idx = i
            if "unit_price" in hl:
                price_idx = i

        bad_qty = 0
        bad_qty_pos_rev = 0
        statuses = Counter()
        min_p, max_p = None, None
        for r in data:
            if qty_idx is not None and qty_idx < len(r):
                q = parse_num(r[qty_idx])
                if q is not None and q <= 0:
                    bad_qty += 1
                    if rev_idx is not None and rev_idx < len(r):
                        rv = parse_num(r[rev_idx])
                        if rv is not None and rv > 0:
                            bad_qty_pos_rev += 1
            if status_idx is not None and status_idx < len(r):
                statuses[r[status_idx]] += 1
            if price_idx is not None and price_idx < len(r):
                p = parse_num(r[price_idx])
                if p is not None and p > 0:
                    min_p = p if min_p is None else min(min_p, p)
                    max_p = p if max_p is None else max(max_p, p)

        print(f"  {fname}: rows={raw_n}, cols={len(hdr)}, exact_dups={exact_dups}, id_dups={id_dups}, bad_qty={bad_qty} (pos_rev={bad_qty_pos_rev}), price=[{min_p}..{max_p}]")
        if statuses:
            print(f"    statuses: {dict(statuses.most_common(8))}")
        if data:
            print(f"    sample0: {data[0][:8]}")

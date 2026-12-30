from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import csv, json, pathlib

base_course = pathlib.Path(str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation"))
out = []

for i in range(8, 15):
    sess_dirs = [p for p in base_course.iterdir() if p.is_dir() and p.name.startswith(f'Session {i:02d}')]
    if not sess_dirs:
        continue
    ds_dir = sess_dirs[0] / 'Datasets'
    out.append(f'\n=== {sess_dirs[0].name} ===')
    for f in sorted(ds_dir.glob('*.csv')):
        with f.open('r', encoding='utf-8-sig', newline='') as fh:
            reader = csv.DictReader(fh)
            rows = list(reader)
            cols = reader.fieldnames or []
        out.append(f'  FILE: {f.name} ({len(rows)} rows x {len(cols)} cols)')
        out.append(f'    cols: {cols}')
        # check date/quarter/month columns
        for c in cols:
            if any(k in c.lower() for k in ['quarter', 'month', 'region', 'channel', 'product', 'category', 'campaign', 'traffic', 'city', 'cluster', 'slot', 'tier', 'segment', 'status', 'warranty', 'collection']):
                vals = sorted(set(r[c].strip() for r in rows if r.get(c) is not None))
                if len(vals) <= 12:
                    out.append(f'    {c} ({len(vals)}): {vals}')
                else:
                    out.append(f'    {c} ({len(vals)}): {vals[:6]} ... {vals[-2:]}')
        # check date range
        for c in cols:
            if 'date' in c.lower():
                vals = sorted(set(r[c].strip() for r in rows if r.get(c)))
                out.append(f'    {c} sample: {vals[:3]} ... {vals[-3:]}')

pathlib.Path(str(REPO_ROOT / "scripts/by_course/da101/_tmp_csv_details_s08_s14.txt")).write_text('\n'.join(out), encoding='utf-8')
print('Done.')

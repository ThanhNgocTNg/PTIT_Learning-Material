from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import json, pathlib, re

base_scripts = pathlib.Path(str(REPO_ROOT / "scripts/by_course/da101"))
base_course = pathlib.Path(str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation"))

# 1. Inspect fb1_parsed.json for S08-S14
fb = json.loads((base_scripts / 'fb1_parsed.json').read_text(encoding='utf-8'))
btvn = fb.get('btvn', [])
out_lines = []
out_lines.append(f'Total btvn feedback items: {len(btvn)}')

s8_14 = []
for x in btvn:
    s = str(x.get('session', ''))
    c = str(x.get('code', ''))
    if any(f'Session {i:02d}' in s or f'Session_{i:02d}' in c or f'Session {i}' == s for i in range(8, 15)):
        s8_14.append(x)

out_lines.append(f'S08-S14 btvn feedback items: {len(s8_14)}')
by_sess = {}
for x in s8_14:
    by_sess.setdefault(x.get('session', ''), []).append(x)

for s, items in sorted(by_sess.items()):
    out_lines.append(f'\n=== {s} ({len(items)} items) ===')
    for it in items:
        out_lines.append(f"  [{it.get('severity')}] {it.get('scope')} | {it.get('criteria')}")
        out_lines.append(f"    Issue: {it.get('issue')}")
        out_lines.append(f"    Proposal: {it.get('proposal')}")

(base_scripts / '_tmp_btvn_s08_s14_fb.txt').write_text('\n'.join(out_lines), encoding='utf-8')

# 2. Inspect control totals for S08-S14
ct = json.loads((base_scripts / 'da101_control_totals.json').read_text(encoding='utf-8'))
ct_lines = []
for i in range(8, 15):
    k = f'Session_{i:02d}'
    ct_lines.append(f'\n=== {k} ===')
    for item in ct['sessions'].get(k, []):
        ct_lines.append(
            f"  {item['filename']} | role={item['role']} | ent={item['enterprise']} | "
            f"rows={item['raw_rows']}x{item['col_count']} | dups={item['exact_dups']} | "
            f"uniq={item['unique_rows']} | invalid={item['invalid_qty_or_error_rows']} | "
            f"valid_orders={item['valid_completed_orders']} | rev={item['valid_net_revenue_vnd']} | "
            f"gp={item['gross_profit_vnd']} | np={item['net_profit_vnd']}"
        )
        ct_lines.append(f"    cols: {item['columns']}")
        if item.get('status_breakdown_after_dedup'):
            ct_lines.append(f"    status: {item['status_breakdown_after_dedup']}")
        if item.get('extra_metrics'):
            ct_lines.append(f"    extra: {item['extra_metrics']}")
        if item.get('sample_rows'):
            ct_lines.append(f"    sample0: {item['sample_rows'][0]}")

(base_scripts / '_tmp_ct_s08_s14.txt').write_text('\n'.join(ct_lines), encoding='utf-8')

# 3. Audit current 105 BTVN files
audit_lines = []
total_files = 0
for i in range(8, 15):
    sess_dirs = [p for p in base_course.iterdir() if p.is_dir() and p.name.startswith(f'Session {i:02d}')]
    if not sess_dirs:
        continue
    sdir = sess_dirs[0] / 'BTVN'
    files = sorted(sdir.glob('*.md'))
    audit_lines.append(f'\n=== {sess_dirs[0].name} ({len(files)} files) ===')
    for f in files:
        total_files += 1
        txt = f.read_text(encoding='utf-8')
        h1 = txt.splitlines()[0] if txt else ''
        secs = re.findall(r'^## \d+\..*', txt, re.M)
        has_table = bool(re.search(r'^\|---', txt, re.M))
        has_drive = 'drive.google.com' in txt
        has_sparkline = bool(re.search(r'SPARKLINE', txt, re.I))
        has_calc_field = bool(re.search(r'Calculated Field', txt, re.I))
        has_pivot = bool(re.search(r'Pivot\s*Table', txt, re.I))
        has_dash = bool(re.search(r'Dashboard', txt, re.I))
        has_scorecard = bool(re.search(r'KPI Scorecard|Executive Dashboard', txt, re.I))
        has_dup_th = bool(re.search(r'Thực hành thực hành', txt, re.I))
        flags = []
        if len(secs) != 7: flags.append(f'secs={len(secs)}')
        if has_table: flags.append('TABLE')
        if has_drive: flags.append('DRIVE')
        if has_sparkline: flags.append('SPARKLINE')
        if has_calc_field: flags.append('CALC_FIELD')
        if i == 8 and has_pivot: flags.append('S08_PIVOT')
        if i == 8 and has_dash: flags.append('S08_DASH')
        if has_scorecard: flags.append('SCORECARD/EXEC_DASH')
        if has_dup_th: flags.append('DUP_THUC_HANH')
        if flags:
            audit_lines.append(f"  {f.name}: {', '.join(flags)} | H1={h1[:75]}")
        else:
            audit_lines.append(f"  {f.name}: OK | H1={h1[:75]}")

audit_lines.insert(0, f'Total files scanned: {total_files}')
(base_scripts / '_tmp_audit_s08_s14.txt').write_text('\n'.join(audit_lines), encoding='utf-8')
print('Done inspecting. Check _tmp_* files.')

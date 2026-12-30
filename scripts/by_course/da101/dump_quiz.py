from pathlib import Path as _Path

# Thư mục gốc của repo, tính từ vị trí script nên chạy được ở mọi máy
REPO_ROOT = _Path(__file__).resolve().parents[3]

import os, sys, openpyxl

BASE = str(REPO_ROOT / "Học liệu đầu ra/QTKD K26/DA101 - Data Analyst Foundation")

def find_file(pattern):
    for root, _, files in os.walk(BASE):
        for fn in files:
            if pattern in fn and fn.endswith('.xlsx'):
                return os.path.join(root, fn)
    return None

def dump_quiz(pattern, q_nums=None):
    path = find_file(pattern)
    if not path:
        print(f"Not found: {pattern}")
        return
    is_exit = '_Exit_Quiz.xlsx' in path
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb['Template Import Quiz']
    rows = list(ws.iter_rows(values_only=True))
    print(f"=== {os.path.basename(path)} ===")
    for idx, r in enumerate(rows[1:], 1):
        if not any(c is not None and str(c).strip() != '' for c in r):
            continue
        if q_nums and idx not in q_nums:
            continue
        q = str(r[0] or '').strip()
        if is_exit:
            diff = r[4]
            ans = [str(r[5+i] or '').strip() for i in range(4)]
            isc = str(r[9] or '').strip()
            exp = [str(r[10+i] or '').strip() for i in range(4)]
            print(f"Q{idx} (diff={diff}, isC={isc}, lenQ={len(q)}): {q}")
            for i in range(4):
                print(f"  A{i+1} ({len(ans[i])}): {ans[i]}")
                print(f"  E{i+1}: {exp[i]}")
        else:
            ans = [str(r[3+i] or '').strip() for i in range(4)]
            isc = str(r[15] or '').strip()
            print(f"Q{idx} (isC={isc}, lenQ={len(q)}): {q}")
            for i in range(4):
                print(f"  A{i+1} ({len(ans[i])}): {ans[i]}")
        print()

if __name__ == '__main__':
    pat = sys.argv[1]
    qs = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
    dump_quiz(pat, qs)

import glob
import sys

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

for f in sorted(glob.glob(r'd:\Tài nguyên học tập\build_bi301_exit_batch*.py')):
    with open(f, encoding='utf-8') as fp:
        for idx, line in enumerate(fp, 1):
            s = line.strip()
            if s.startswith('"=') or ': "=' in s or "': '=" in s:
                print(f"{f}:{idx}: {s}")
